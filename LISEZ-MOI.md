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
5. **▦ Mur** : vos favoris en grille, images actualisées automatiquement (2, 5 ou 9 min, dans les Réglages). Onglets par groupe, renommer / supprimer un groupe, déplacer une webcam d'un groupe à l'autre.

## Filtres

**⏷ Filtres** : catégories Windy (plage, montagne, trafic…). Plusieurs catégories = l'une OU l'autre.
Par défaut, les webcams se chargent quand le globe s'arrête de bouger ; décochez l'option pour charger à la demande (« Rechercher dans cette zone »).

## Favoris entre Mac et iPhone

Réglages › **Exporter (JSON)**, envoyez le fichier (AirDrop, iCloud Drive), puis **Importer** sur l'autre appareil. L'import s'ajoute à l'existant (pas de doublons).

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
