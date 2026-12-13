# Notre Histoire : transforme le moteur Paléo Party (src/game.html) en src/game_nh.html.
# Partie 1 : données (joueurs, étapes, plateau, contenus).
import re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game.html'), encoding='utf-8').read()

def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if cnt is not None and n != cnt:
        sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:90]!r}')
    if n == 0:
        sys.exit(f'R: introuvable : {old[:90]!r}')
    S = S.replace(old, new)

def RX(pat, new, cnt=1, flags=re.S):
    global S
    found = len(re.findall(pat, S, flags))
    if cnt is not None and found != cnt:
        sys.exit(f'RX: {found} correspondance(s) au lieu de {cnt} pour : {pat[:90]!r}')
    S = re.sub(pat, lambda m: new, S, flags=flags)

# ---------- En-tête ----------
R('<meta charset="utf-8">\n<title>Paléo Party</title>', '<!DOCTYPE html>\n<meta charset="utf-8">\n<title>Notre Histoire</title>\n<meta name="claude:search" content="Jeu de plateau sur tablette pour deux joueurs, façon Mario Party. On avance sur un parcours chronologique illustré, avec des grandes étapes, des mini-jeux à buzzer et des souvenirs à collectionner. Style stickers colorés.">')
R('<link rel="icon" type="image/png" href="data:image/png;base64,<<B64_1>>">', '<link rel="icon" type="image/webp" href="data:image/webp;base64,<<ASSET:anita_head.webp>>">')
R('<link rel="apple-touch-icon" href="data:image/png;base64,<<B64_2>>">', '<link rel="apple-touch-icon" href="icones/icon192.png">')

# ---------- Personnages ----------
RX(r'^const ART=.*?$', 'const ART={"anita":{"head":"data:image/webp;base64,<<ASSET:anita_head.webp>>","full":"data:image/webp;base64,<<ASSET:anita_full.webp>>"},"benjamin":{"head":"data:image/webp;base64,<<ASSET:b_base_head.webp>>","full":"data:image/webp;base64,<<ASSET:b_base_full.webp>>"}};', flags=re.M)

# ---------- Monnaie : le macaron ----------
RX(r'^const DUCK=.*?$', r'''const MAC='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><ellipse cx="32" cy="45" rx="26" ry="11" fill="#d94d80" stroke="#3a1530" stroke-width="2.5"/><rect x="9" y="31" width="46" height="9" rx="4.5" fill="#fff4e0" stroke="#3a1530" stroke-width="2.5"/><ellipse cx="32" cy="25" rx="26" ry="12" fill="#ff8fb8" stroke="#3a1530" stroke-width="2.5"/><ellipse cx="24" cy="20" rx="9" ry="3.5" fill="#fff" opacity=".55"/></svg>');
const DUCK=`<img class="duck" src="${MAC}" alt="macarons">`;''', flags=re.M)

# Sauvegardes séparées de Paléo Party (même domaine GitHub Pages)
S = S.replace("'paleo-", "'nh-")
R("const RADIO={on:load('nh-radio')!==false,", "const RADIO={on:load('nh-radio')===true,")

# ---------- Étapes, objets, boutiques ----------
RX(r"const SC=\{\n.*?\nconst SHOPS=\{.*?\n\};\n", r"""const SC={
  rencontre:{name:'La rencontre',year:'2010',color:'#ff6b8b',ico:'💘',txt:'Lycée hôtelier de Challes-les-Eaux. Anita est en cuisine, Benjamin en salle… et en 2010, tout commence.'},
  motte:{name:'La Motte-Servolex',year:'2011',color:'#ffb347',ico:'🏠',txt:'Premier appartement à deux, à La Motte-Servolex. Anita prépare son diplôme de pâtisserie en alternance, Benjamin fait le service à l\'hôtel.'},
  verdun:{name:'Quai de Verdun',year:'2014',color:'#7fc8ff',ico:'🏢',txt:'Chambéry, quai de Verdun : d\'abord le 3e étage, puis le 1er étage du même immeuble. Six ans de souvenirs, de 2014 à 2020.'},
  mariageinde:{name:'Mariage en Inde',year:'2018',color:'#ff4d5e',ico:'💍',txt:'Le grand jour, en Inde : le premier mariage.'},
  mariagefr:{name:'Mariage en France',year:'2018',color:'#e8e3ff',ico:'💒',txt:'Et on remet ça en France : le deuxième mariage !'},
  inde2020:{name:'Retour en Inde',year:'2020',color:'#ff9a3c',ico:'🌴',txt:'Retour en Inde, en 2020.'},
  cles:{name:'Les clés',year:'2020',color:'#ffd23f',ico:'🔑',txt:'Les clés de votre appartement, sur les hauts de Chambéry.'},
  benita:{name:'Benita',year:'2021',color:'#a9c8ff',ico:'🐘',soft:true,txt:'2021. Benita, votre petit garçon.',txt2:'Benita s\'envole sur son petit nuage. De là-haut, il veille sur vous pour toute la suite du voyage.'},
  luna:{name:'Luna',year:'2022',color:'#ff8fd8',ico:'👶',txt:'Le 9 février 2022, Luna arrive.'},
  mottai:{name:'Cérémonie mottai',year:'2023',color:'#5fdc7a',ico:'🛕',txt:'Retour en Inde pour la cérémonie mottai de Luna.'},
  fin:{name:'Et la suite…',year:'2026',color:'#ffd23f',ico:'💖',end:true,txt:'Vous voilà en 2026. Et la suite…'},
};
const SOUV={
  fournil:{label:'Le fournil · 2012',n:'Le fournil de Baptiste',y:'2012',e:'🥖',who:'anita',d:'Anita décroche son diplôme de pâtisserie et part travailler au fournil de Baptiste, à La Motte-Servolex.'},
  escalier:{label:'L\'escalier · 2017',n:'Du 3e au 1er étage',y:'2017',e:'📦',d:'Même immeuble, deux étages plus bas : on descend l\'escalier avec les cartons.'},
  prof:{label:'Prof à Moûtiers · 2022',n:'Prof à Moûtiers',y:'2022',e:'🍷',who:'benjamin',d:'Benjamin quitte l\'hôtel et devient professeur de service et commercialisation à Moûtiers.'},
  de2024:{label:'Le diplôme · 2024',n:'Auxiliaire de puériculture',y:'2024',e:'🎓',who:'anita',d:'Anita décroche son diplôme d\'État d\'auxiliaire de puériculture.'},
  concours:{label:'Le concours · 2025',n:'Le concours',y:'2025',e:'🏅',who:'benjamin',d:'Benjamin réussit le concours : le voilà prof titulaire.'},
  hopital:{label:'L\'hôpital · 2026',n:'Embauchée à l\'hôpital',y:'2026',e:'🏥',who:'anita',d:'Anita est embauchée à l\'hôpital.'},
};
const BR_VAL=10, BR_BONUS=20;
const SCENE_ORDER=['rencontre','motte','verdun','mariageinde','mariagefr','inde2020','cles','luna','mottai'];
const ITEMS={
  d2:{n:'Double dé',i:'🎲',c:5,d:'Lance 2 dés ce tour-ci.'},
  d3:{n:'Triple dé',i:'🎰',c:10,d:'Lance 3 dés ce tour-ci.'},
  bouchon:{n:'Embouteillage',i:'🚧',c:7,d:'Ton adversaire ne lance qu\'un dé de 1 à 3 au prochain tour.'},
  vol:{n:'Petit larcin',i:'🤏',c:8,d:'Pique 5 canards à ton adversaire.'},
  navette:{n:'Navette',i:'🚌',c:12,d:'Va directement à la prochaine grande étape. Ton tour s\'arrête là.'},
  vip:{n:'Porte-bonheur',i:'🍀',c:3,d:'Te protège de la prochaine case rouge, du prochain vol ou embouteillage.'},
};
const SHOPS={
  banque:{n:'La pâtisserie',i:'🧁',f:'#ff8fb1',items:['d2','d3'],d:'Des douceurs pour avancer plus vite.'},
  bar:{n:'Le comptoir',i:'☕',f:'#b23ad6',items:['bouchon','vol'],d:'Ici, on achète de quoi embêter l\'autre.'},
  merch:{n:'La boutique souvenirs',i:'🛍️',f:'#ff6a3d',items:['vip','navette'],d:'Porte-bonheur et ticket de navette.'},
};
""")

# ---------- Types de cases ----------
R("  blue:{f:'#2f6bff',i:'+3',n:'Canard bleu',d:'+3 canards.'},", "  blue:{f:'#2f6bff',i:'+3',n:'Case bleue',d:'+3 canards.'},")
R("  red:{f:'#e23b4e',i:'−3',n:'Canard rouge',d:'−3 canards. Le bracelet VIP t\\'en protège.'},", "  red:{f:'#e23b4e',i:'−3',n:'Case rouge',d:'−3 canards. Le porte-bonheur t\\'en protège.'},")
RX(r"^  duel:\{f:'#13a58e'.*?$", "  duel:{f:'#13a58e',i:'VS',n:'Duel',d:'Défie l\\'autre dans un mini-jeu. Le gagnant pique 5 canards au perdant.'},", flags=re.M)
RX(r"^  start:\{f:'#a0522d'.*?$", "  start:{f:'#a0522d',i:'🎓',n:'Le lycée hôtelier',d:'Le départ : lycée hôtelier de Challes-les-Eaux, 2010. Anita part côté cuisine, Benjamin côté salle.'},\n  avion:{f:'#39a7d6',i:'✈️',n:'En vol',d:'Le voyage en avion : plateau-repas ou turbulences ?'},", flags=re.M)
R("  if(t.startsWith('shop:')){const s=SHOPS[t.slice(5)];return{f:s.f,i:s.i,n:s.n,d:s.d}}", "  if(t.startsWith('shop:')){const s=SHOPS[t.slice(5)];return{f:s.f,i:s.i,n:s.n,d:s.d}}\n  if(t.startsWith('souvenir:')){const s=SOUV[t.slice(9)];return{f:'#ffd23f',i:s.e,n:s.n+' · '+s.y,d:s.d+' S\\'arrêter dessus : +3 canards, +5 si c\\'est ton souvenir.'}}")

# ---------- Plateau linéaire ----------
RX(r"/\* ---------- Plateau : nœuds clés \+ chemins générés ---------- \*/.*?\nconst SCENE_NODE=\{[^\n]*\n", r"""/* ---------- Plateau : un parcours linéaire, de 2010 à 2026 ---------- */
const SXF=1;const sx=x=>x;
const WORLD={x:-170,y:-60,w:3320,h:1680};
const FR={x:-60,y:50,w:2250,h:1500}, IN={x:2390,y:60,w:690,h:1480};
const K={
  cuisine:[110,1460,'start','Côté cuisine'],
  salle:[110,1230,'start','Côté salle'],
  rencontre:[430,1350,'scene:rencontre'],
  motte:[1000,1410,'scene:motte'],
  verdun:[1560,1340,'scene:verdun'],
  fa1:[2070,1330,'blue','Aéroport'],
  mariageinde:[2680,1330,'scene:mariageinde'],
  ia1:[2640,1110,'blue','Aéroport'],
  fa2:[2070,1080,'blue','Aéroport'],
  mariagefr:[1700,1070,'scene:mariagefr'],
  fa3:[2070,880,'blue','Aéroport'],
  inde2020:[2680,880,'scene:inde2020'],
  ia2:[2640,660,'blue','Aéroport'],
  fa4:[2070,650,'blue','Aéroport'],
  cles:[1700,670,'scene:cles'],
  benita:[1140,740,'scene:benita'],
  luna:[600,720,'scene:luna'],
  fa5:[2070,420,'blue','Aéroport'],
  mottai:[2680,420,'scene:mottai'],
  ia3:[2640,200,'blue','Aéroport'],
  fa6:[2070,170,'blue','Aéroport'],
  fin:[250,200,'scene:fin'],
};
/* [départ, arrivée, points de passage, cases, vol en avion] */
const CHAINS=[
  ['cuisine','rencontre',[[270,1460]],['mystere']],
  ['salle','rencontre',[[270,1240]],['mystere']],
  ['rencontre','motte',[[640,1420]],['blue','shop:banque','red']],
  ['motte','verdun',[[1200,1320],[1400,1290]],['blue','souvenir:fournil','lucky']],
  ['verdun','fa1',[[1760,1250],[1920,1300]],['souvenir:escalier','roue']],
  ['fa1','mariageinde',[],['avion'],1],
  ['mariageinde','ia1',[[2770,1220]],['mystere']],
  ['ia1','fa2',[],['avion'],1],
  ['fa2','mariagefr',[[1890,1110]],['blue']],
  ['mariagefr','fa3',[[1700,930],[1880,880]],['recharge','red']],
  ['fa3','inde2020',[],['avion'],1],
  ['inde2020','ia2',[[2770,770]],['shop:bar']],
  ['ia2','fa4',[],['avion'],1],
  ['fa4','cles',[[1890,640]],['blue']],
  ['cles','benita',[[1420,700]],['objet','red']],
  ['benita','luna',[[870,770]],['blue','lucky']],
  ['luna','fa5',[[370,640],[380,460],[800,430],[1300,450],[1700,410]],['souvenir:prof','blue','roue','shop:merch','mystere','red']],
  ['fa5','mottai',[],['avion'],1],
  ['mottai','ia3',[[2770,310]],['blue']],
  ['ia3','fa6',[],['avion'],1],
  ['fa6','fin',[[1700,140],[1200,190],[700,160]],['souvenir:de2024','blue','souvenir:concours','lucky','souvenir:hopital','mystere']],
];
const N={},ROADS=[],FLY=[];
function addNode(id,x,y,t,label){N[id]={id,x,y,t,label,next:[]}}
for(const [k,[x,y,t,l]] of Object.entries(K))addNode(k,sx(x),y,t,l);
for(const [a,b,pts,types,fly] of CHAINS){
  const A=N[a],B=N[b];const poly=[[A.x,A.y],...pts.map(([x,y])=>[sx(x),y]),[B.x,B.y]];
  const seg=[];let L=0;
  for(let i=1;i<poly.length;i++){const d=Math.hypot(poly[i][0]-poly[i-1][0],poly[i][1]-poly[i-1][1]);seg.push(d);L+=d}
  const ids=types.map((t,i)=>{let dist=L*(i+1)/(types.length+1),j=0;while(j<seg.length-1&&dist>seg[j]){dist-=seg[j];j++}const f=dist/seg[j];const id=`${a}-${b}-${i}`;
    addNode(id,Math.round(poly[j][0]+(poly[j+1][0]-poly[j][0])*f),Math.round(poly[j][1]+(poly[j+1][1]-poly[j][1])*f),t,t.startsWith('shop:')?SHOPS[t.slice(5)].n:t.startsWith('souvenir:')?SOUV[t.slice(9)].label:null);return id});
  const seq=[a,...ids,b];
  for(let i=0;i<seq.length-1;i++)N[seq[i]].next.push(seq[i+1]);
  (fly?FLY:ROADS).push(seq.map(id=>[N[id].x,N[id].y]));
}
const RB={x:-99999,y:-99999,r:0};
const REV={};
function optsOf(id,prev){return N[id].next.slice()}
const BRANCH={};
const PIPE={};
const SCENE_NODE=Object.fromEntries(Object.keys(SC).map(k=>[k,k]));
/* Décors provisoires (emojis), en attendant les images de Flow : [emoji, x, y, taille] */
const DECO_EMO=[['🏫',560,1240,110],['🏠',1000,1260,100],['🏨',800,1290,80],['🏢',1560,1190,110],['💍',2900,1330,110],['💒',1500,1050,100],['🌴',2900,880,110],['🔑',1520,590,80],['👶',600,590,90],['🛕',2900,420,110],['🌅',330,330,80],['🏔️',300,1060,130],['🏔️',520,1020,110],['⛰️',820,1080,110],['🏔️',1180,1050,120],['🌴',2560,1460,70],['🌴',2900,1100,70],['🌴',2550,520,70],['🌴',2920,640,70],['🐘',2930,180,80]];
""")

# ---------- Contenus sans alcool ----------
RX(r"^const DEFIS=\[\n.*?\n\];\n", r"""const DEFIS=[
  'Chacun son tour, racontez votre souvenir préféré de votre histoire. L\'autre désigne le plus beau.',
  'Imitez l\'autre au réveil. Le plus ressemblant gagne.',
  'Citez chacun votre tour un plat que vous avez cuisiné ensemble. Celui qui sèche a perdu.',
  'Fredonnez une chanson qui compte pour vous deux. L\'autre doit la reconnaître en moins de 10 secondes.',
  'Concours de compliments : chacun son tour, un compliment sincère. Le premier qui sèche ou qui rit a perdu.',
  'Mimez un moment de votre histoire sans parler. L\'autre doit deviner lequel.',
  'Les yeux dans les yeux : le premier qui rit a perdu.',
  'Qui se souvient le mieux ? Décrivez la tenue de l\'autre le jour de votre rencontre.',
];
""", flags=re.S | re.M)
RX(r"^const MYST=\[\n.*?\n\];\n", r"""const MYST=[
  {i:'🌧️',t:'Orage sur la Savoie',x:'Tout le monde perd 3 canards (sauf porte-bonheur).',f:async()=>{for(const o of S.players){if(o.vip){o.vip=false;toast(`🍀 ${o.nick} est protégé`)}else lose(o,3,true)}renderHUD()}},
  {i:'☕',t:'Petit café serré',x:'Ton pouvoir se recharge. S\'il était encore disponible, +3 canards.',f:async p=>{if(p.powerUsed){p.powerUsed=false;renderHUD();toast(`🔋 Pouvoir de ${esc(p.nick)} rechargé`,p.color)}else gain(p,3)}},
  {i:'💌',t:'Mot doux',x:'Tu trouves un mot doux dans ta poche : +5 canards.',f:async p=>gain(p,5)},
  {i:'🧁',t:'Fournée ratée',x:'Les macarons ont croûté… −3 canards.',f:async p=>{if(p.vip){p.vip=false;renderHUD();toast('🍀 Le porte-bonheur te protège');return}lose(p,3)}},
  {i:'🚌',t:'Navette gratuite',x:'Va directement à la prochaine grande étape.',f:async p=>navette(p)},
  {i:'🚧',t:'Bouchon sur la VRU',x:'Au prochain tour, tu ne lances qu\'un dé de 1 à 3.',f:async p=>{if(p.vip){p.vip=false;renderHUD();toast('🍀 Le porte-bonheur te protège');return}p.slow=true;renderHUD()}},
  {i:'💶',t:'Gros pourboire',x:'Un client généreux : +4 canards.',f:async p=>gain(p,4)},
  {i:'🔄',t:'Échange de portefeuilles',x:'Vous échangez vos canards !',f:async()=>{const [a,b]=S.players;const t=a.ducks;a.ducks=b.ducks;b.ducks=t;SFX.fanfare();renderHUD()}},
  {i:'🧭',t:'Raccourci',x:'Avance de 3 cases.',f:async p=>{await moveSteps(p,3);await land(p)}},
  {i:'🛒',t:'Les courses de la semaine',x:'Tu paies les courses : 4 canards passent à l\'autre.',f:async p=>{const o=others(p)[0];if(p.vip){p.vip=false;renderHUD();toast('🍀 Le porte-bonheur te protège');return}gain(o,lose(p,4))}},
  {i:'🎁',t:'Petit cadeau',x:'Tu reçois un objet surprise.',f:async p=>giveItem(p)},
  {i:'🍀',t:'Porte-bonheur offert',x:'Il te protège de la prochaine attaque.',f:async p=>{p.vip=true;renderHUD()}},
  {i:'🥾',t:'Rando en Savoie',x:'Belle journée au grand air : +3 canards.',f:async p=>gain(p,3)},
];
""", flags=re.S | re.M)
RX(r"^  \{i:'🍻',t:'Choisis qui boit 3 gorgées'.*?$", "  {i:'💋',t:'Un bisou de l\\'autre',f:async p=>{const o=others(p)[0];await info('💋',`${esc(o.nick)} te fait un bisou`,'Gage doux, effet garanti.',o.color)}},", flags=re.M)
RX(r"^  \{t:'Il boit 3 gorgées'.*?\n  \{t:'Tu bois 3 gorgées'.*?\n", "", flags=re.M)
RX(r"^const IRL=.*?$", "const IRL={};", flags=re.M)
R("'Des artistes passés au Paléo'", "'Des chansons d\\'amour'")
R("'Des villes de Suisse'", "'Des villes de Savoie'")
R("'Des marques de bière'", "'Des plats indiens'")
R("'Des choses qu\\'on trouve dans un camping'", "'Des choses qu\\'on emporte en voyage'")
RX(r"^const DRAW=\[.*?\];$", "const DRAW=['Une toque','Un macaron','Un croissant','Une baguette','Un plateau de service','Un tire-bouchon','Un éléphant','Un avion','Un temple','Une robe de mariée','Un sari','Une bague','Un biberon','Un berceau','Une clé','Un immeuble','Un escalier','Une montagne','Un lac','Un cœur','Une valise','Un passeport','Un gâteau de mariage','Un bébé','Une tétine','Un palmier','Un nounours','Une poussette','Un tableau noir','Une ambulance','Une plage','Un feu d\\'artifice'];", flags=re.M)
RX(r"^const TABOO=\[\n.*?\n\];\n", r"""const TABOO=[
  ['Macaron',['biscuit','rose','meringue','pâtisserie']],['Toque',['chef','chapeau','cuisine','blanc']],
  ['Baguette',['pain','boulangerie','française','croûte']],['Mariage',['bague','robe','marié','fête']],
  ['Inde',['pays','curry','Bollywood','sari']],['Éléphant',['trompe','gros','gris','défenses']],
  ['Avion',['voler','aéroport','ailes','pilote']],['Valise',['voyage','bagage','roulettes','vêtements']],
  ['Croissant',['viennoiserie','beurre','matin','lune']],['Serveur',['restaurant','plateau','commande','salle']],
  ['Biberon',['lait','bébé','tétine','boire']],['Clé',['porte','serrure','ouvrir','trousseau']],
  ['Chambéry',['Savoie','ville','éléphants','fontaine']],['Lune',['nuit','ciel','Luna','croissant']],
  ['Bisou',['lèvres','embrasser','joue','amour']],['Gâteau',['anniversaire','dessert','bougie','pâtissier']],
  ['Montagne',['ski','Alpes','sommet','neige']],['Hôpital',['médecin','infirmière','malade','urgences']],
  ['Prof',['école','élèves','cours','tableau']],['Passeport',['voyage','identité','frontière','tampon']],
  ['Curry',['épice','indien','sauce','jaune']],['Bague',['doigt','mariage','or','fiançailles']],
  ['Poussette',['bébé','roues','promener','landau']],['Plage',['sable','mer','soleil','serviette']],
];
""", flags=re.S | re.M)

open(os.path.join(BASE, 'src/game_nh1.html'), 'w', encoding='utf-8').write(S)
print('partie 1 OK')
