"""Copie les listes de caméras publiques que le navigateur ne peut pas lire directement (pas de CORS).

Produit un fichier data/trafic/<source>.json par source. Seules les listes sont copiées (nom, position,
adresse de l'image) : les images restent chargées en direct chez l'agence. Aucune clé n'est nécessaire.
Lancé chaque nuit par .github/workflows/copie-nocturne.yml.

Usage (depuis le dossier du projet) :  python3 tools/copier-sources.py [source ...]

Garde-fous :
- une source en panne, ou qui perd plus de la moitié de ses caméras, garde sa dernière bonne copie ;
- un fichier n'est réécrit que si son contenu change, ou s'il a plus de 7 jours (date de copie à jour) ;
- le script sort en erreur si une copie n'a pas pu être rafraîchie depuis plus de 10 jours.

Conditions de réutilisation vérifiées le 12/12/2026, voir docs/recensement-sources.md.
"""
import csv, html, io, json, re, sys, urllib.parse, urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timezone
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "trafic"
REFRESH_DAYS, ALERT_DAYS, MAX_BYTES = 7, 10, 40_000_000


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "webcam-screener (copie nocturne)", "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=90) as r:
        data = r.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("réponse trop volumineuse")
    return data


def clean(s):
    """Texte simple : sans balises HTML ni espaces superflus."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", str(s or "")))).strip()


def cam(id_, title, lat, lon, image="", place="", page="", note=""):
    c = {"id": str(id_), "title": clean(title), "lat": round(float(lat), 5), "lon": round(float(lon), 5)}
    if image: c["image"] = re.sub(r"^http:", "https:", image.strip())
    for k, v in (("place", clean(place)), ("page", page), ("note", clean(note))):
        if v: c[k] = v
    return c


def local(root, name):
    """Éléments portant ce nom, quel que soit l'espace de noms."""
    return [e for e in root.iter() if e.tag.rsplit("}", 1)[-1] == name]


def text(root, name):
    return next((e.text.strip() for e in local(root, name) if e.text and e.text.strip()), "")


def espagne():
    for d in local(ET.fromstring(get("https://nap.dgt.es/datex2/v3/dgt/DevicePublication/camaras_datex2_v37.xml")), "device"):
        if text(d, "typeOfDevice") != "camera" or not text(d, "deviceUrl"): continue
        road, km, dest = text(d, "roadName"), text(d, "kilometerPoint"), text(d, "roadDestination")
        title = " · ".join(x for x in (road, f"km {km}" if km else "") if x) or f"Caméra {d.get('id')}"
        yield cam(d.get("id"), title + (f" → {dest.title()}" if dest else ""), text(d, "latitude"), text(d, "longitude"),
                  text(d, "deviceUrl"), text(d, "province").title())


def oregon():
    for f in json.loads(get("https://www.tripcheck.com/Scripts/map/data/cctvinventory.js").decode("utf-8-sig"))["features"]:
        a = f["attributes"]
        if a.get("filename"):
            yield cam(a["cameraId"], a["title"], a["latitude"], a["longitude"],
                      "https://www.tripcheck.com/RoadCams/cams/" + urllib.parse.quote(a["filename"].strip()))


def colombie():
    url = ("https://catalogue.data.gov.bc.ca/dataset/6b39a910-6c77-476f-ac96-7b4f18849b1c/resource/"
           "a9d52d85-8402-4ce7-b2ac-a2779837c48a/download/webcams.csv")
    for r in csv.DictReader(io.StringIO(get(url).decode("utf-8-sig"))):
        yield cam(r["id"], r["camName"], r["latitude"], r["longitude"], r["links_imageURL"], r["region_name"],
                  r["links_camDetailsPage"], r["credit"])


def islande():
    for c in json.loads(get("https://gagnaveita.vegagerdin.is/api/vefmyndavelar2014_1")):
        if c.get("Slod"):
            yield cam(re.sub(r"\W+", "-", c["Slod"].rsplit("/", 1)[-1].rsplit(".", 1)[0]), c["Skyring"] or c["Myndavel"],
                      c["Breidd"], c["Lengd"], c["Slod"], c["Vegheiti"])


def toronto():
    url = ("https://ckan0.cf.opendata.inter.prod-toronto.ca/dataset/a3309088-5fd4-4d34-8297-77c8301840ac/resource/"
           "4a568300-c7f8-496d-b150-dff6f5dc6d4f/download/traffic-camera-list-4326.geojson")
    for f in json.loads(get(url))["features"]:
        p, xy = f["properties"], f["geometry"]["coordinates"]
        while isinstance(xy[0], list): xy = xy[0]
        yield cam(p["REC_ID"], f"{p['MAINROAD']} / {p['CROSSROAD']}".title(), xy[1], xy[0], p["IMAGEURL"])


def nouvelle_zelande():
    for c in local(ET.fromstring(get("https://trafficnz.info/service/traffic/rest/4/cameras/all")), "camera"):
        g = lambda k: (c.findtext(k) or "").strip()
        if g("offline") == "true" or g("underMaintenance") == "true" or not g("imageUrl"): continue
        yield cam(g("id"), g("name") + (f" · {g('description')}" if g("description") else ""), g("latitude"), g("longitude"),
                  urllib.parse.urljoin("https://www.trafficnz.info/", g("imageUrl")), c.findtext("region/name"))


def catalogne():
    for c in local(ET.fromstring(get("https://www.gencat.cat/transit/opendata/cameres.xml")), "cameres"):
        lon, lat = text(c, "coordinates").split(",")[:2]
        link = text(c, "link")
        yield cam(link.split("sctidcam=")[-1].split(".")[0], f"{text(c, 'carretera')} · km {text(c, 'pk')}", lat, lon, link,
                  text(c, "municipi").title())


def quebec():
    # Le flux officiel ne donne que la position et l'adresse de la page vidéo : pas d'image directe.
    url = ("https://ws.mapserver.transports.gouv.qc.ca/swtq?service=wfs&version=2.0.0&request=getfeature"
           "&typename=ms:infos_cameras&outputformat=geojson&srsName=EPSG:4326")
    for f in json.loads(get(url))["features"]:
        p, (lon, lat) = f["properties"], f["geometry"]["coordinates"][:2]
        yield cam(p["IDEcamera"], p["DescriptionLocalisationFr"], lat, lon, "", p["NomRegionDiffusion"], p["URL_FLUX_DONNEE"])


# source : (lecteur, zone [sud, nord, ouest, est], seul domaine admis pour les images ou les pages vidéo)
SOURCES = {
    "es": (espagne, (27.5, 43.9, -18.3, 4.4), "etraffic.dgt.es"),
    "or": (oregon, (41.5, 46.6, -125.0, -116.0), "www.tripcheck.com"),
    "bc": (colombie, (48.2, 60.5, -139.5, -113.5), "www.drivebc.ca"),
    "is": (islande, (63.2, 66.7, -24.7, -13.3), "www.vegagerdin.is"),
    "tor": (toronto, (43.5, 43.9, -79.7, -79.0), "opendata.toronto.ca"),
    "nz": (nouvelle_zelande, (-47.5, -34.0, 166.0, 179.0), "www.trafficnz.info"),
    "cat": (catalogne, (40.4, 42.9, 0.1, 3.4), "mct.gencat.cat"),
    "qc": (quebec, (44.9, 62.7, -79.8, -57.0), "www.quebec511.info"),
}


def valid(c, box, host):
    u = urllib.parse.urlsplit(c.get("image") or c.get("page") or "")
    return (c["title"] and box[0] <= c["lat"] <= box[1] and box[2] <= c["lon"] <= box[3]
            and u.scheme == "https" and u.hostname == host)


def copy(key, today):
    """Renvoie un message ; lève une exception si la copie n'est pas exploitable."""
    fn, box, host = SOURCES[key]
    path = OUT / f"{key}.json"
    old = json.loads(path.read_text("utf-8")) if path.exists() else {"date": "", "items": []}
    raw = list(fn())
    items = list({c["id"]: c for c in raw if valid(c, box, host)}.values())
    items.sort(key=lambda c: (len(c["id"]), c["id"]))          # ordre stable : différences lisibles d'une nuit à l'autre
    if not items or len(items) < len(old["items"]) / 2:
        raise ValueError(f"{len(items)} caméras valides sur {len(raw)}, contre {len(old['items'])} dans la dernière copie")
    note = f"{len(items)} caméras" + (f" ({len(raw) - len(items)} écartées)" if len(raw) > len(items) else "")
    if items == old["items"] and (today - date.fromisoformat(old["date"])).days < REFRESH_DAYS:
        return note + ", inchangé"
    lines = ",\n".join(json.dumps(c, ensure_ascii=False, separators=(",", ":")) for c in items)
    path.write_text(f'{{"date":"{today}","items":[\n{lines}\n]}}\n', "utf-8")
    return note + ", copié"


def main():
    today, stale = datetime.now(timezone.utc).date(), []
    OUT.mkdir(parents=True, exist_ok=True)
    for key in sys.argv[1:] or SOURCES:
        try:
            print(f"{key:4} {copy(key, today)}")
        except Exception as e:
            path = OUT / f"{key}.json"
            age = (today - date.fromisoformat(json.loads(path.read_text("utf-8"))["date"])).days if path.exists() else None
            msg = f"{key} : échec ({type(e).__name__} : {e}), " + ("aucune copie" if age is None else f"copie d'il y a {age} j conservée")
            print("::warning::" + msg.replace("\n", " "))
            if age is None or age > ALERT_DAYS: stale.append(key)
    if stale:
        sys.exit("Sources à réparer : " + ", ".join(stale))


if __name__ == "__main__":
    main()
