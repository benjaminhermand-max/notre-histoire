# Atelier de Notre Histoire

Le jeu est construit à partir du moteur de Paléo Party.

- `src/game.html` : le code de Paléo Party, médias retirés (remplacés par des repères `<<B64_n>>`).
- `tools/patch1.py` à `patch11.py` : toutes les transformations vers Notre Histoire (étapes, plateau, tenues, réactions, décors, règles, radio…).
- `tools/decors.py` : détoure les 15 décors du plateau (images Flow, gardées hors du dépôt).
- `tools/icon.py` : dessine le logo cœur de l'application (`icones/`).
- `tools/playlists.py` : les titres des playlists d'Anita et de Benjamin pour la radio.
- `assets/` : les images du jeu (tenues détourées, portraits).
- `blobs/` : les quelques médias de Paléo encore utilisés.
- `./make.sh` : reconstruit `index.html` à la racine du dépôt.

## Mode à deux

Les défis du mode à deux sont dans `assets/defis.b64`, chiffrés avec le code. Le texte en clair et le code ne sont pas dans ce dépôt.
