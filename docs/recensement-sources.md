# Recensement des sources ouvertes de caméras

Vérifié le 11 décembre 2026, avec des requêtes réelles depuis la France. Pour chaque source, on a vérifié :

- la liste lisible par machine ;
- le nombre de caméras ;
- qu'une image répond bien (200 image/*) ;
- la nécessité d'une clé ;
- l'accès direct depuis le navigateur (CORS) ;
- les conditions de réutilisation.

Seules des caméras publiées par des agences publiques figurent ici.

Légende des modes d'intégration :

- **Direct** : l'app lit la liste dans le navigateur. Aucune clé, rien à faire tourner.
- **Script nocturne** : la liste n'est pas lisible depuis le navigateur. Une GitHub Action la copie chaque nuit en JSON dans le site. Les images restent chargées en direct depuis la source.
- **Clé gratuite** : la source exige une inscription développeur. Tu fais l'inscription toi-même, et la clé est stockée comme secret GitHub, utilisé par le script nocturne. Elle n'apparaît jamais dans le site.

Licences :

- **✔** : licence ouverte confirmée.
- **≈** : licence ouverte probable, non relue.
- **?** : flux interne non documenté, utilisé par le site de l'agence lui-même. On crédite l'agence et on renvoie vers son site.

## Lot 1 — Direct, sans clé (≈ 16 200 caméras) — ✅ intégré le 11/12/2026, sauf Singapour

| Source | Caméras | Vidéo en direct | Licence |
|---|---|---|---|
| Illinois — IDOT / Travel Midwest (ArcGIS) | 3 878 | — | ✔ CC BY-SA 2.0 |
| New York — 511NY (État + NYC DOT) | 2 920 | ✔ 1 751 flux HLS | ? |
| Washington — WSDOT (ArcGIS) | 1 710 | — | ≈ couche open data officielle |
| Minnesota — 511MN (CARS) | 1 540 | ✔ 1 264 flux HLS | ? |
| Hong Kong — Transport Department | 1 015 | — | ✔ DATA.GOV.HK, attribution |
| Colorado — COtrip (CARS) | 992 | ✔ 819 flux HLS | ? |
| Norvège — Statens vegvesen | 924 | — | ✔ NLOD |
| Iowa — 511IA (CARS) | 849 | ✔ 687 flux HLS | ? |
| Kansas — KanDrive (CARS) | 614 | ✔ 201 flux HLS | ? |
| Ottawa | 432 | — | ? |
| Nebraska — 511 (CARS) | 354 | — | ? (images non vérifiées) |
| Massachusetts — Mass511 (CARS) | 311 | — | ? |
| Nouvelle-Galles du Sud — Live Traffic | 253 | — | ≈ CC BY 4.0 |
| Calgary | 218 | — | ≈ OGL Calgary |
| Luxembourg — CITA | 96 | — | ✔ CC0 |
| Singapour — LTA | ~90 (8 au moment du test) | — | ✔ Singapore Open Data — non intégré : l'adresse de chaque image change toutes les minutes, un favori resterait figé |
| Lyon — CRITER | 15 | — | ≈ Licence Ouverte |

Les flux CARS (CO, IA, KS, MN, NE, MA) ont tous le même format, donc un seul lecteur les couvre. Les flux vidéo HLS autorisent la lecture depuis un autre site : il faudra ajouter la bibliothèque hls.js au lecteur pour les afficher.

## Lot 2 — Script nocturne, sans clé (≈ 6 000 caméras) — ✅ intégré le 12/12/2026

Les listes sont copiées chaque nuit dans `data/trafic/` par `tools/copier-sources.py`. Les conditions ont été relues le 12/12/2026, car ici on republie une copie de la liste.

| Source | Caméras | Conditions de réutilisation |
|---|---|---|
| Espagne — DGT (DATEX II v3.7, la v3.6 disparaît) | 1 983 | ✔ CC BY, fiche nap.dgt.es |
| Oregon — TripCheck | 1 169 | ✔ autorisé par la FAQ d'ODOT, avec la mention « Camera courtesy of ODOT » |
| Colombie-Britannique — DriveBC HighwayCams | 1 045 | ✔ OGL-BC, catalogue officiel |
| Québec — MTQ (position et page vidéo, pas d'image) | 695 | ✔ CC BY 4.0, Données Québec |
| Islande — Vegagerðin | 499 | ✔ CC BY 4.0, avec la date de copie |
| Toronto | 336 | ✔ OGL Toronto |
| Nouvelle-Zélande — NZTA | 245 | ≈ publication permise, sans faire payer l'accès ; les conditions parlent d'une inscription à l'API |
| Catalogne — SCT | 35 | ✔ licence ouverte de la Generalitat, avec la source et la date |

**Écartées après lecture des conditions :**

- **Caroline du Sud — SC 511** (801 caméras, vidéo) : publication et affichage interdits sans l'accord écrit de SCDOT.
- **Montana — 511MT** (~460 caméras) : copie et republication interdites sans l'accord écrit de MDT.

## Lot 3 — Clé gratuite à créer (≈ 17 000+ caméras)

| Source | Caméras | Remarque |
|---|---|---|
| **Floride — FL511** | 5 043, dont **31 autour de Key West** | Les images s'affichent dans l'app. Le site interdit aux robots ses listes internes, donc il faut passer par l'API officielle. |
| Géorgie — 511GA | 4 331 | même plateforme que FL511 |
| Pennsylvanie — 511PA | 1 591 | idem |
| Caroline du Nord — DriveNC | 1 013 | idem |
| Connecticut, Louisiane | 347 + 336 | idem ; la Louisiane a de la vidéo HLS |
| Idaho, Nevada, Arizona, Alaska | ~1 900 | Nevada : vidéo HLS |
| Ontario, Alberta, Nouvelle-Écosse, N.-B., Sask., Manitoba | plusieurs milliers | plateforme 511 commune |
| Suède — Trafikverket | ~2 000 | CC0 |
| Ohio — OHGO, Utah — UDOT, Wisconsin — 511WI | non comptés | API officielles documentées |

## Écartées ou non vérifiables

- **Texas (4 378 caméras)** : l'API ne fournit pas d'adresse d'image, seulement un instantané encodé en base64. Il faudrait un serveur intermédiaire.
- **Allemagne (Autobahn GmbH)** : la liste des webcams est vide.
- **Écosse, Pays de Galles, Irlande, Pays-Bas, Belgique, Autriche, Suisse, Italie, Portugal, Europe de l'Est** : aucune liste ouverte trouvée.
- **Pays basque** : 489 caméras, mais seulement 80 à 90 images fonctionnent.
- **Bloquées depuis la France**, à retester depuis les États-Unis : Maryland, New Jersey, Michigan, Tennessee, Alabama, Oklahoma, Missouri, Nouveau-Mexique, Hawaï, Madrid, Taïwan. Les visiteurs hors des États-Unis risquent de ne pas voir leurs images.
- **Attention** : le domaine 511va.org (Virginie) redirige désormais vers un site tiers douteux. Ne pas l'utiliser.

## Bilan

- Lot 1 : ≈ 16 200 caméras.
- Lot 2 : ≈ 6 000 caméras.
- Lot 3 : ≈ 17 000 caméras et plus.

Au total, environ 40 000 caméras d'agences publiques, auxquelles s'ajoutent les sources déjà dans l'app :

- Windy : ≈ 67 000 webcams ;
- Londres : 889 caméras ;
- Finlande : 811 stations ;
- Californie ;
- OpenStreetMap : 10 135 liens.

Environ 5 000 caméras du lot 1 diffusent de la vidéo en direct.
