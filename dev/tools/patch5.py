# Notre Histoire, partie 5 : les 15 décors illustrés remplacent les emojis du plateau.
import re, sys, os
from PIL import Image
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh4.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

NAMES = ['lycee', 'hotel', 'motte', 'fournil', 'verdun', 'mandap', 'mairie', 'maisoninde',
         'cles', 'maternite', 'moutiers', 'temple', 'hopital', 'avion', 'arche']
art = ','.join(f"{n}:['data:image/webp;base64,<<ASSET:d_{n}.webp>>',[{Image.open(os.path.join(BASE,'assets',f'd_{n}.webp')).width},{Image.open(os.path.join(BASE,'assets',f'd_{n}.webp')).height}]]" for n in NAMES)
R('const DECO_ART={};', '/* Décors illustrés du plateau : [image, [largeur, hauteur]] */\nconst DECO_ART={' + art + '};')

# [décor, centre x, bas y, largeur, miroir]
DECO = [
  ('lycee', 470, 1225, 300, 0),      # 2010, lycée hôtelier de Challes-les-Eaux
  ('hotel', 770, 1310, 210, 0),      # 2011, l'hôtel de Benjamin
  ('motte', 1000, 1300, 190, 0),     # 2011, premier appartement à La Motte-Servolex
  ('fournil', 1215, 1268, 190, 0),   # 2012, le fournil de Baptiste
  ('verdun', 1430, 1255, 160, 0),    # 2014, quai de Verdun
  ('mairie', 1470, 1010, 200, 0),    # 2018, mariage en France
  ('mandap', 2925, 1480, 250, 0),    # 2018, mariage en Inde
  ('maisoninde', 2925, 1010, 250, 0),# 2020, retour en Inde
  ('cles', 1585, 630, 210, 0),       # 2020, les clés
  ('maternite', 610, 640, 170, 0),   # 2022, Luna
  ('moutiers', 150, 650, 240, 0),    # 2022, prof à Moûtiers
  ('temple', 2935, 560, 210, 0),     # 2023, cérémonie mottai
  ('hopital', 800, 395, 220, 0),     # 2024-2026, l'hôpital
  ('arche', 190, 465, 200, 0),       # 2026, et la suite…
  ('avion', 2290, 1040, 160, 1),     # vers l'Inde
  ('avion', 2290, 600, 150, 0),      # retour en France
]
R('const DECO=[];', 'const DECO=[' + ','.join(f"['{k}',{x},{y},{w},{f}]" for k, x, y, w, f in DECO) + '];')
# plus d'emojis provisoires
S, n = re.subn(r"^const DECO_EMO=\[.*?\];$", 'const DECO_EMO=[];', S, count=1, flags=re.M)
if n != 1: sys.exit('DECO_EMO introuvable')
open(os.path.join(BASE, 'src/game_nh5.html'), 'w', encoding='utf-8').write(S)
print('patch5 ok')
