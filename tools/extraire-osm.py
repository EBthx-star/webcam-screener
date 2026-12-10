"""Extrait d'OpenStreetMap tous les lieux portant un lien webcam (« contact:webcam » ou « webcam »).

Source : endpoint SPARQL QLever (université de Fribourg), données OSM © contributeurs OpenStreetMap (ODbL).
Produit data/osm-webcams.json, lu par l'app et filtré par zone dans le navigateur.

Usage (depuis le dossier du projet) :  python3 tools/extraire-osm.py
Puis : git commit -am "Mise à jour des webcams OSM" && git push
"""
import json, re, sys, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

ENDPOINT = "https://qlever.dev/api/osm-planet"
QUERY = """
PREFIX osmkey: <https://www.openstreetmap.org/wiki/Key:>
PREFIX geo: <http://www.opengis.net/ont/geosparql#>
SELECT ?osm ?url ?name ?city ?wkt WHERE {
  { ?osm osmkey:contact:webcam ?url } UNION { ?osm osmkey:webcam ?url }
  OPTIONAL { ?osm osmkey:name ?name }
  OPTIONAL { ?osm osmkey:addr:city ?city }
  ?osm geo:hasGeometry/geo:asWKT ?wkt .
}
"""

def centroid(wkt):
    nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", wkt.split("(", 1)[-1])]
    lons, lats = nums[0::2], nums[1::2]
    if not lons:
        return None
    return round(sum(lats) / len(lats), 5), round(sum(lons) / len(lons), 5)

def main():
    data = urllib.parse.urlencode({"query": QUERY}).encode()
    req = urllib.request.Request(ENDPOINT, data=data, headers={"Accept": "application/sparql-results+json", "User-Agent": "webcam-screener-extract"})
    with urllib.request.urlopen(req, timeout=300) as r:
        rows = json.load(r)["results"]["bindings"]
    out, seen = [], set()
    for b in rows:
        url = b["url"]["value"].split(";")[0].strip()
        if not re.match(r"^https?://", url, re.I):
            continue  # « webcam=yes » et autres valeurs qui ne sont pas des liens
        osm_id = b["osm"]["value"].rsplit("/", 2)
        key = osm_id[-2][0] + osm_id[-1]  # n123, w456, r789
        if key in seen:
            continue
        c = centroid(b["wkt"]["value"])
        if not c:
            continue
        seen.add(key)
        out.append([c[0], c[1], b.get("name", {}).get("value", ""), url, key, b.get("city", {}).get("value", "")])
    out.sort(key=lambda x: (x[0], x[1]))
    dest = Path(__file__).resolve().parent.parent / "data" / "osm-webcams.json"
    dest.parent.mkdir(exist_ok=True)
    payload = {"source": "OpenStreetMap (ODbL) via QLever", "date": date.today().isoformat(),
               "fields": ["lat", "lon", "name", "url", "osm", "city"], "items": out}
    dest.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(out)} webcams écrites dans {dest} ({dest.stat().st_size // 1024} Ko)")

if __name__ == "__main__":
    sys.exit(main())
