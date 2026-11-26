# Atlas Offshore — France
Atlas statique de veille sur les appels d'offres commerciaux d'éolien en mer (France métropolitaine), inspiré de l'organisation du [dépôt atlas_data_centers](https://github.com/Zoruohorse/atlas_data_centers), sans modification de celui-ci.

## Démarrage
1. Décompresser le ZIP. Ouvrir `index.html` dans un navigateur ou lancer `python -m http.server 8000` dans ce dossier, puis ouvrir http://localhost:8000.
2. Sur GitHub, créer un nouveau dépôt (par exemple `atlas_eolien_mer`). Déposer **le contenu de l'archive à la racine**, y compris les fichiers cachés. Ne pas charger le ZIP seul.
3. Settings → Pages → Build and deployment → Source: Deploy from a branch → main → /(root). Le site est entièrement statique ; aucun token, serveur, CDN ou API externe n'est requis pour l'affichage. Vérifier la politique interne de diffusion avant d'utiliser un dépôt public.

## V1 — 26 novembre 2026
- 23 lots commerciaux (AO1–AO10, AO7 et AO9 historiques), 19 marqueurs géographiques groupés ; 11 lots AO10 = 10 150 MW selon les puissances du communiqué du 12 juin 2026.
- 66 événements et signaux, 18 positions d'acteurs, 108 références (85 références du corpus Excel + 23 sources web). Deux références Curebot internes sont conservées sous forme de titre uniquement, sans URL interne.
- Carte multivue (avancement, opposition, technologie), recherche et filtres, fiches projet, frise par année, signaux et acteurs, bibliothèque et export CSV.
- Données inégalement renseignées : les sources transmises couvrent particulièrement Bretagne Sud, Oléron et AO10. Les projets anciens sont complétés par des sources publiques ; la couverture des oppositions n'est pas exhaustive.

## Architecture
```
index.html              structure de l'interface
css/style.css           présentation responsive
js/app.js               logique d'affichage et filtres
js/data.bundle.js       généré, ne pas modifier à la main
data/projects.json      une fiche par lot actif ou réalisé
data/events.json        événements historiques, prévisions et signaux
data/actors.json        positions attribuées et contextualisées
data/sources.json       registre unique de preuves et références
data/library.json       métadonnées du corpus initial, sans texte intégral
data/meta.json          référentiels, version et historique des AO
geo/france.json         géométrie locale simplifiée, repères indicatifs
scripts/validate.py     vérification des liens logiques, dates et valeurs
scripts/build.py        compilation du bundle pour consultation hors ligne
.github/workflows/      validation continue avant mise en ligne
AGENTS.md               instructions de mise à jour par IA
docs/                   méthode, schéma et historique des versions
```

## Mise à jour
À réception d'un nouvel export Curebot, lire les articles et comparer avec les faits existants. Ajouter les sources pertinentes avec identifiants stables, créer seulement les événements apportant une information nouvelle, modifier les fiches si un changement réel est établi. Conserver les anciens événements même lorsque le statut change. Les projets dont la portée évolue gardent leur identifiant ; ne pas recréer Oléron à chaque procédure.

```bash
python scripts/validate.py
python scripts/build.py
node --check js/app.js  # facultatif, si Node.js installé
```
Mettre `data/meta.json.updated` à jour, documenter les changements dans `docs/changelog.md`, puis committer les JSON, le bundle généré et le changelog ensemble. Le workflow GitHub vérifie que le bundle est synchronisé.

## Limites et diffusion
Les marqueurs sont représentatifs et non des coordonnées officielles de concessions. Pas de tracés de câbles ni d'ouvrages projetés. Les références officielles de zonage sont accessibles depuis la page Méthode. Les capacités sont nominales et parfois arrondies ; elles ne représentent ni les capacités injectées ni la puissance de raccordement. Les positions sont des observations documentées, parfois anciennes ; aucune note de risque prédictive n'est calculée. Une actualisation de la couverture nationale reste nécessaire. Le corpus original et les contenus intégraux ne figurent pas dans l'archive.

Fond côtier : GSHHG via Basemap (résolution intermédiaire) ; frontières pays : données de Basemap. Voir `geo/ATTRIBUTION.md`.
