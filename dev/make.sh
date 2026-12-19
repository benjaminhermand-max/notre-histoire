#!/bin/sh
# Reconstruit le jeu : src/game.html (moteur Paléo) -> patchs -> dist/index.html, puis copie à la racine du dépôt.
set -e
cd "$(dirname "$0")"
python3 -I tools/patch1.py && python3 -I tools/patch2.py && python3 -I tools/patch3.py && python3 -I tools/patch4.py && python3 -I tools/patch5.py && python3 -I tools/patch6.py && python3 -I tools/patch7.py && python3 -I tools/patch8.py && python3 -I tools/patch9.py && python3 -I tools/patch10.py && python3 -I tools/patch11.py && python3 -I tools/patch12.py && python3 -I tools/patch13.py && python3 -I tools/patch14.py && python3 -I tools/patch15.py && python3 -I tools/patch16.py && python3 -I tools/patch17.py && python3 -I tools/build.py
cp dist/index.html ../index.html
