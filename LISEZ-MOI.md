# Webcam Screener

App HTML (un seul fichier : `index.html`) pour trouver des webcams publiques sur un globe 3D, les garder en favoris et les suivre sur un mur d'images.

## Démarrer (Mac)

En ligne : **https://ebthx-star.github.io/webcam-screener/** (Mac et iPhone).

Sur le Mac, on peut aussi double-cliquer sur `index.html` (uniquement si la clé Windy n'a pas de restriction de domaine).

1. Ouvrez l'adresse ci-dessus. Une connexion Internet est nécessaire.
2. Au premier lancement, les Réglages ⚙︎ s'ouvrent : il faut une **clé API Windy Webcams** gratuite.
   - Ouvrez https://api.windy.com/keys, connectez-vous ou créez un compte Windy.
   - Créez une clé pour **Webcams API**, palier **Free**.
   - **Domain restrictions** : mettez `github.io` pour l'app en ligne. Laissez vide si vous ouvrez aussi le fichier `index.html` en local : Windy refuse sinon ces appels (« Unauthorized domain »).
   - Collez-la dans les Réglages puis « Enregistrer et tester ».
3. Cherchez une ville (barre du haut) : le globe y vole et affiche les webcams (repères bleus, regroupés quand ils sont proches).
4. Touchez un repère : aperçu, catégories, bouton **☆ Ajouter** (choisissez le groupe) et **▶ Timelapse**.
5. **▦ Mur** : vos favoris en grille, images actualisées automatiquement (2, 5 ou 9 min, dans les Réglages, bouton ⚙︎ aussi présent sur le mur). Onglets par groupe, renommer / supprimer un groupe, déplacer une webcam d'un groupe à l'autre.

## Ajouter une webcam à la main

Pour les webcams absentes de Windy (fréquent hors d'Europe) : bouton **＋** (en haut sur Mac, bouton violet rond en bas à droite sur iPhone, ou « ＋ Webcam » sur le mur).

1. Collez l'adresse : **lien YouTube** (live ou vidéo), **image** qui se met à jour (.jpg, .png…) ou **page web**. Le type est détecté et un aperçu s'affiche.
2. Donnez un nom. Le lieu est pris au centre de la vue ; **📍 Placer sur le globe** puis touchez l'endroit exact pour préciser.
3. Choisissez le groupe, puis **Ajouter**.

Ces webcams ont un repère **violet** et un badge **PERSO**. Sur le mur : YouTube se lit dans l'app, les images se rechargent (toutes les 30 s dans le lecteur), les pages web s'ouvrent ou s'affichent si le site l'autorise. ✎ pour modifier, ✕ pour supprimer. Elles sont incluses dans l'export / import.

### Chercher des webcams en direct sur YouTube

Dans la fenêtre **＋**, bouton rouge **▶ Chercher des webcams en direct sur YouTube**. La recherche est préremplie avec « live cam » + le lieu affiché sur le globe ; seules les vidéos **en direct** et intégrables sont proposées. **Aperçu** pour regarder, **＋ Ajouter** pour ouvrir le formulaire prérempli (position fournie par la chaîne quand elle existe, sinon à placer sur le globe).

Il faut une **clé API YouTube** gratuite (Réglages ⚙︎ › « Clé API YouTube », guide pas à pas) : projet sur console.cloud.google.com, activer « YouTube Data API v3 », créer une clé API, la restreindre au site `https://ebthx-star.github.io/*` et à YouTube Data API v3. Quota gratuit : 100 recherches par jour.

Trouver des webcams à la main : sur YouTube, « live cam » + le lieu ; sur un site, clic droit sur l'image de la webcam › « Copier l'adresse de l'image ».

## Sources affichées sur le globe

Dans **⏷ Filtres › Sources**, cochez ou décochez :

| Repère | Source | Couverture | Clé |
|---|---|---|---|
| 🔵 bleu | **Windy** : annuaire mondial (~67 000 webcams) | surtout l'Europe | clé Windy |
| 🟡 jaune | **Caméras de trafic** publiées par des agences publiques (~25 000) : Londres, Finlande, Californie, Illinois, Washington, Minnesota, Colorado, Iowa, Kansas, Nebraska, Norvège, Hong Kong, Calgary, Nouvelle-Galles du Sud, Luxembourg, Lyon, Espagne, Catalogne, Islande, Oregon, Colombie-Britannique, Toronto, Québec, Nouvelle-Zélande. Environ 3 000 diffusent de la **vidéo en direct** (badge TRAFIC · VIDÉO) | ces zones | aucune |
| 🟢 vert | **OpenStreetMap** : lieux portant un lien webcam (~10 100 dans le monde, dont ~3 200 images directes et ~230 YouTube) | inégale | aucune |
| 🟠 orange | vos favoris Windy | | |
| 🟣 violet | vos webcams perso (ajoutées à la main, depuis YouTube ou depuis une source ouverte) | | |

Touchez un repère jaune ou vert puis **☆ Ajouter** pour la garder (elle devient une webcam perso). Les cercles gris numérotés regroupent des repères proches : touchez pour zoomer. Au plus 300 repères de sources ouvertes à la fois. La Californie et l'Illinois ne sont chargés qu'à l'échelle d'une région (fichiers lourds). Une caméra vidéo ajoutée aux favoris garde sa vidéo en direct (type « Vidéo en direct », flux .m3u8) ; certains flux américains ne sont visibles que depuis les États-Unis. Liste complète des sources et de leurs licences : `docs/recensement-sources.md`.

L'extrait OpenStreetMap est un fichier livré avec l'app (`data/osm-webcams.json`). Pour le mettre à jour : `python3 tools/extraire-osm.py`, puis commit et push.

**Copie nocturne.** Huit sources ne sont pas lisibles depuis un navigateur. GitHub copie leurs listes chaque nuit vers 3 h 30 dans `data/trafic/` (automatisation `.github/workflows/copie-nocturne.yml`, script `tools/copier-sources.py`). Les images restent chargées en direct chez l'agence. Si une source tombe en panne, sa dernière copie est gardée ; au-delà de 10 jours, GitHub t'envoie un e-mail. Pour lancer une copie à la main : onglet **Actions** du dépôt › **Copie nocturne des sources** › **Run workflow**. Comme GitHub ajoute ses propres commits, fais `git pull` avant de modifier le projet.

Seules des webcams publiées volontairement par leurs propriétaires sont proposées. L'app ne recherche pas de caméras privées non protégées.

## Filtres

**⏷ Filtres** : catégories Windy (plage, montagne, trafic…). Plusieurs catégories = l'une OU l'autre.
Par défaut, les webcams se chargent quand le globe s'arrête de bouger ; décochez l'option pour charger à la demande (« Rechercher dans cette zone »).

## Favoris entre Mac et iPhone

Réglages › **Exporter (JSON)**, envoyez le fichier (AirDrop, iCloud Drive), puis **Importer** sur l'autre appareil. L'import s'ajoute à l'existant (pas de doublons). Dans un fichier préparé à la main, `"update": true` sur une webcam perso déjà présente remplace son lien.

## Limites du palier gratuit Windy

- Images en petite taille, pas de vidéo en direct (sauf webcams marquées DIRECT dans le lecteur).
- Liens d'image valables ~10 min : l'app les redemande toute seule.
- Au plus 200 webcams (les plus populaires) par zone : zoomez pour voir les autres.
- Mention obligatoire « Webcams provided by windy.com » affichée en bas de l'écran.

## Données

Clé API, favoris, groupes et dernière vue du globe sont stockés dans le navigateur (localStorage), par appareil. Rien n'est envoyé ailleurs qu'à Windy (webcams), Esri (images satellite) et OpenStreetMap Nominatim (recherche de lieux).

## Installer sur l'iPhone

1. Ouvrez https://ebthx-star.github.io/webcam-screener/ dans **Safari**.
2. Touchez **Partager** › **Sur l'écran d'accueil** › **Ajouter**. L'icône (globe + caméra) apparaît, l'app s'ouvre en plein écran.
3. Réglages ⚙︎ : collez la clé Windy une fois (chaque appareil garde la sienne).
4. Favoris du Mac : Exporter sur le Mac, AirDrop, puis Importer sur l'iPhone.

## Mettre à jour la version en ligne

Le dossier est un dépôt Git (github.com/EBthx-star/webcam-screener). Après une modification : `git commit -am "..." && git push`, la page en ligne se met à jour en 1 à 2 minutes.
