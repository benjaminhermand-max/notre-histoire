# Notre Histoire, partie 7 : un début de parcours plus long (2010 -> premier vol pour l'Inde).
# Départ en bas à gauche, montée le long du bord gauche, traversée de la bande du milieu, descente vers l'aéroport.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh6.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

R("""  cuisine:[110,1460,'start','Côté cuisine'],
  salle:[110,1230,'start','Côté salle'],
  rencontre:[430,1350,'scene:rencontre'],
  motte:[1000,1410,'scene:motte'],
  verdun:[1560,1340,'scene:verdun'],""", """  cuisine:[70,1425,'start','Côté cuisine'],
  salle:[250,1425,'start','Côté salle'],
  cour:[140,1265,'blue','La cour du lycée'],
  rencontre:[150,930,'scene:rencontre'],
  motte:[680,900,'scene:motte'],
  verdun:[1300,1180,'scene:verdun'],""")
R("""  ['cuisine','rencontre',[[270,1460]],['mystere']],
  ['salle','rencontre',[[270,1240]],['mystere']],
  ['rencontre','motte',[[640,1420]],['blue','shop:banque','red']],
  ['motte','verdun',[[1200,1320],[1400,1290]],['blue','souvenir:fournil','lucky']],
  ['verdun','fa1',[[1760,1250],[1920,1300]],['souvenir:escalier','roue']],""", """  ['cuisine','cour',[],[]],
  ['salle','cour',[],[]],
  ['cour','rencontre',[[95,1100]],['mystere','blue']],
  ['rencontre','motte',[[300,860],[480,905]],['blue','shop:banque','red']],
  ['motte','verdun',[[900,875],[1100,890],[1290,950]],['blue','souvenir:fournil','objet','red','lucky','blue']],
  ['verdun','fa1',[[1380,1330],[1700,1385],[1900,1320]],['blue','souvenir:escalier','mystere','red','roue','blue']],""")
# Décors du début de parcours, déplacés autour du nouveau chemin
for old, new in [("['lycee',470,1225,300,0]", "['lycee',470,1480,300,0]"),
                 ("['hotel',770,1310,210,0]", "['hotel',450,1185,200,0]"),
                 ("['motte',1000,1300,190,0]", "['motte',700,1190,180,0]"),
                 ("['fournil',1215,1268,190,0]", "['fournil',945,1190,180,0]"),
                 ("['verdun',1430,1255,160,0]", "['verdun',1150,1480,160,0]")]:
    R(old, new)
# Anciennes sauvegardes incompatibles avec le nouveau tracé
R("S={v:3,", "S={v:4,")
R("saved.v!==3", "saved.v!==4")
open(os.path.join(BASE, 'src/game_nh7.html'), 'w', encoding='utf-8').write(S)
print('patch7 ok')
