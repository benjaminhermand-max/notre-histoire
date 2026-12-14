# Atelier de Notre Histoire

Le jeu est construit à partir du moteur de Paléo Party.

- `src/game.html` : le code de Paléo Party, médias retirés (remplacés par des repères `<<B64_n>>`).
- `tools/patch1.py` à `patch14.py` : toutes les transformations vers Notre Histoire (étapes, plateau, tenues, réactions, décors, règles, radio, mini-jeux, album de fin, accueil « l'amour à travers le temps »…).
- `tools/decors.py` : détoure les 15 décors du plateau (images Flow, gardées hors du dépôt).
- `tools/icon.py` : dessine le logo cœur de l'application (`icones/`).
- `tools/playlists.py` : les titres des playlists d'Anita et de Benjamin pour la radio.
- `tools/medals.py` : les médaillons illustrés des grandes étapes (`assets/md_*.webp`).
- `tools/wheel_hearts.py` : la roue de la fortune en cœurs (`assets/wh_frame.webp`, `assets/wh_hub.webp`).
- `tools/larcin.py` : l'objet « Petit larcin », le gant qui pique un macaron (`assets/it_larcin.webp`).
- `assets/` : les images du jeu (tenues détourées, portraits).
- `blobs/` : les quelques médias de Paléo encore utilisés.
- `./make.sh` : reconstruit `index.html` à la racine du dépôt.

## Mode à deux

Les défis du mode à deux sont dans `assets/defis.b64`, chiffrés avec le code. Le texte en clair et le code ne sont pas dans ce dépôt.

## Police du titre

Le titre de l'accueil utilise Dancing Script (`assets/dancing-script-700.woff2`), sous licence SIL Open Font License 1.1 : voir `assets/OFL-DancingScript.txt`.
