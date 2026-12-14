# Notre Histoire, partie 13 (v1.1) : blind test des tubes de 2010 à aujourd'hui, Memory et Plus ou moins
# à votre sauce, accueil avec Anita et Benjamin, médaillons illustrés, album final, roue en cœurs.
import sys, os, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh12.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)
def LINE(prefix, new):
    """Remplace la ligne entière qui commence par prefix (une seule)."""
    global S
    lines = S.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1: sys.exit(f'LINE: {len(idx)} ligne(s) pour {prefix!r}')
    lines[idx[0]] = new
    S = '\n'.join(lines)

# ======================================================================
# 1. Blind test : des tubes de 2010 à aujourd'hui, avec l'année (et votre étape de cette année-là)
# ======================================================================
LINE("const BLIND_HIT=[", r"""const BLIND_HIT=[['Shakira','Waka Waka',2010],['Bruno Mars','Just the Way You Are',2010],['Rihanna','Only Girl (In the World)',2010],['Adele','Someone Like You',2011],['LMFAO','Party Rock Anthem',2011],['Gotye','Somebody That I Used to Know',2012],['Carly Rae Jepsen','Call Me Maybe',2012],['PSY','Gangnam Style',2012],['Daft Punk','Get Lucky',2013],['Avicii','Wake Me Up',2013],['Pharrell Williams','Happy',2014],['Taylor Swift','Shake It Off',2014],['Mark Ronson & Bruno Mars','Uptown Funk',2015],['Adele','Hello',2015],['Justin Bieber','Sorry',2015],['Drake','One Dance',2016],['Justin Timberlake','Can\'t Stop the Feeling!',2016],['Ed Sheeran','Shape of You',2017],['Luis Fonsi & Daddy Yankee','Despacito',2017],['Dua Lipa','New Rules',2017],['Calvin Harris & Dua Lipa','One Kiss',2018],['Lady Gaga & Bradley Cooper','Shallow',2018],['Billie Eilish','bad guy',2019],['Lewis Capaldi','Someone You Loved',2019],['Tones and I','Dance Monkey',2019],['The Weeknd','Blinding Lights',2020],['Olivia Rodrigo','drivers license',2021],['Ed Sheeran','Bad Habits',2021],['Måneskin','Beggin\'',2021],['Harry Styles','As It Was',2022],['David Guetta & Bebe Rexha','I\'m Good (Blue)',2022],['Miley Cyrus','Flowers',2023],['Dua Lipa','Dance the Night',2023],['Sabrina Carpenter','Espresso',2024],['Billie Eilish','BIRDS OF A FEATHER',2024],['Lady Gaga & Bruno Mars','Die With A Smile',2024],['ROSÉ & Bruno Mars','APT.',2024],['Lady Gaga','Abracadabra',2025],['Alex Warren','Ordinary',2025],['Taylor Swift','The Fate of Ophelia',2025],['HUNTR/X','Golden',2025],['Shakira & Burna Boy','Dai Dai',2026]];""")
LINE("const BLIND_RARE=[", r"""const BLIND_RARE=[['Stromae','Alors on danse',2010],['Zaz','Je veux',2010],['Tal','Le sens de la vie',2012],['Sexion d\'Assaut','Avant qu\'elle parte',2012],['Stromae','Papaoutai',2013],['Maître Gims','J\'me tire',2013],['Indila','Dernière danse',2014],['Kendji Girac','Color Gitano',2014],['Black M','Sur ma route',2014],['Louane','Jour 1',2015],['Christophe Maé','Il est où le bonheur',2016],['Amir','J\'ai cherché',2016],['Jain','Makeba',2016],['Bigflo & Oli','Dommage',2017],['Vegedream','Ramenez la coupe à la maison',2018],['Aya Nakamura','Djadja',2018],['Angèle','Tout oublier',2018],['Clara Luciani','La grenade',2018],['Angèle','Balance ton quoi',2019],['Aya Nakamura','Pookie',2019],['Barbara Pravi','Voilà',2021],['Stromae','Santé',2021],['Stromae','L\'enfer',2022],['Zaho de Sagazan','La symphonie des éclairs',2023],['Slimane','Mon amour',2024],['Pierre Garnier','Ceux qu\'on était',2024],['Louane','Maman',2025],['Disiz & Theodora','Melodrama','Le tube de l\'hiver 2025-2026']];
const YEAR_LINK={2010:'l\'année de votre rencontre 💘',2011:'l\'année de La Motte-Servolex 🏠',2012:'l\'année du fournil de Baptiste 🥖',2014:'l\'année du quai de Verdun 🏢',2017:'l\'année de l\'escalier, du 3e au 1er étage 📦',2018:'l\'année de vos deux mariages 💍',2020:'l\'année des clés 🔑',2022:'l\'année de Luna 👶',2023:'l\'année de la cérémonie mottai 🛕',2024:'l\'année du diplôme d\'Anita 🎓',2025:'l\'année du concours de Benjamin 🏅',2026:'l\'année de l\'hôpital pour Anita 🏥'};
function blindYear(y){if(typeof y==='string')return '📅 '+esc(y);return `📅 Le tube de ${y}${YEAR_LINK[y]?`<small>${YEAR_LINK[y]}</small>`:''}`}""")
LINE("const PALEO_YEAR={", "")
R("let blindDeck={hit:[],rare:[]};", "let blindDeck={hit:[],rare:[]},DZF=0;")
R("t=setTimeout(()=>{clean();res(null)},8000);window[cb]=d=>{clean();res(d)};sc.onerror=()=>{clean();res(null)};",
  "t=setTimeout(()=>{clean();DZF++;res(null)},8000);window[cb]=d=>{clean();DZF=0;res(d)};sc.onerror=()=>{clean();DZF++;res(null)};")
R("const n=duel?4:6;", "const n=duel?4:6;DZF=0;")
R("const tk=await dzTrack(blindDeck[tier].pop());if(tk){tk.tier=tier;tracks.push(tk);got++}}}",
  "const e=blindDeck[tier].pop(),tk=await dzTrack(e);if(tk){tk.tier=tier;tk.y=e[2];tracks.push(tk);got++}else if(DZF>=2&&!tracks.length)break}if(DZF>=2&&!tracks.length)break}")
R("${tk.tier==='rare'?'🔥 Moins connu':'⭐ Tube'}", "${tk.tier==='rare'?'🇫🇷 Chanson française':'🌍 Tube international'}")
R("${PALEO_YEAR[tk.a]?`<div class=\"byear\">🎪 Paléo ${PALEO_YEAR[tk.a]}</div>`:''}", "${tk.y?`<div class=\"byear\">${blindYear(tk.y)}</div>`:''}")
R("Vérifie la connexion internet de la tablette. Le blind test est annulé pour ce tour.</div><button class=\"btn primary\" id=\"nx\">Continuer</button>`;await new Promise(r=>$('#nx').onclick=r);mgClose();return sc}",
  "Vérifie la connexion internet de la tablette. ${duel?'On remplace le blind test par « Coup de foudre ».':'Le blind test est annulé pour cette fois.'}</div><button class=\"btn primary\" id=\"nx\">Continuer</button>`;await new Promise(r=>$('#nx').onclick=r);mgClose();return duel?RUN.reflexe(players,{duel}):sc}")
LINE("  blind:{", r"""  blind:{n:'Blind test',i:'🎧',d:'Des tubes de 2010 à aujourd\'hui, en français et en anglais (6 extraits, 4 en duel). Buzzez dès que vous reconnaissez, puis donnez l\'artiste et le titre à voix haute.',need:()=>navigator.onLine!==false},""")

# ======================================================================
# 2. Memory : vos lieux, vos tenues, vos photos
# ======================================================================
LINE("  memory:{", r"""  memory:{n:'Le Memory',i:'🃏',d:'Retrouvez les paires : vos lieux, vos tenues, vos souvenirs, et vos photos ajoutées dans les Extras. Une paire trouvée = un point, et vous rejouez.'},""")
i = S.index("async function mgMemory(players){")
j = S.index("<div class=\"hint\" id=\"msc\"></div>`;", i) + len("<div class=\"hint\" id=\"msc\"></div>`;")
S = S[:i] + r"""function memPool(){
  const out=[],seen=new Set(),add=(n,src)=>{if(src&&!seen.has(n)){seen.add(n);out.push({n,src,fit:1})}};
  Object.entries(DECO_ART).forEach(([k,v])=>{if(k!=='avion')add('d:'+k,v[0])});
  ['benita_nuage','luna_bebe','luna_mottai','luna_today'].forEach(k=>add('x:'+k,XART[k]));
  Object.entries(OART).forEach(([k,v])=>add('o:'+k,v&&v.full));
  return out;
}
async function mgMemory(players,{duel}={}){
  const NP=duel?10:15;
  const stage=mgOpen('Le Memory','🃏',true);
  const own=shuffle(MEM.map((m,i)=>({n:'m:'+i,src:m.src}))).slice(0,NP);
  const pool=shuffle([...own,...shuffle(memPool()).slice(0,NP-own.length)]);
  const cols=['#ff4d5e','#7fe8ff','#ff9a3c','#ff4fd8','#a9c8ff','#ffd23f','#9fe870','#ffb3c7','#c9a7ff','#5fdc7a','#ffe08a','#8fd3ff','#ff7b54','#b5f2ea','#f7a8ff'];
  const cards=shuffle(pool.flatMap((o,i)=>[{...o,c:cols[i%cols.length]},{...o,c:cols[i%cols.length]}]));
  const sc=zero(players);let turn=0,found=0,first=null,busy=false;
  await ready(stage,`Memory · ${pool.length} paires`,`Vos lieux, vos tenues${own.length?', vos photos':''}… ${players.map(p=>esc(p.nick)).join(', puis ')} : retournez deux cartes à chaque tour. Une paire trouvée = un point, et on rejoue.`);
  stage.innerHTML=`<div id="mturn"></div><div class="mgrid" id="mgrid" style="grid-template-columns:repeat(${cards.length<=20?5:6},1fr)">${cards.map((c,i)=>`<button class="mcard img${c.fit?' fit':''}" data-i="${i}" style="--mc:${c.c};--im:url(${c.src})" aria-label="Carte ${i+1}"></button>`).join('')}</div><div class="hint" id="msc"></div>`;""" + S[j:]
R("<h3>🃏 Memory <small>(${MEM_DEF.length+MEM.length} photos)</small></h3>",
  "<h3>🃏 Memory <small>(${MEM.length} photo${MEM.length>1?'s':''} ajoutée${MEM.length>1?'s':''})</small></h3>")
R("<p class=\"tag\" style=\"font-size:14px\">Le Memory tire 15 photos au hasard à chaque partie.</p>",
  "<p class=\"tag\" style=\"font-size:14px\">Le Memory mélange vos lieux et vos tenues du jeu avec les photos ajoutées ici. Vos photos passent en premier, et elles restent sur cette tablette.</p>")

# ======================================================================
# 3. Plus ou moins : votre histoire, la Savoie, la France et l'Inde
# ======================================================================
i = S.index("const NUMQ=[")
j = S.index("];\n", i) + 3
S = S[:i] + r"""const NUMQ=[
  ['En quelle année vous êtes-vous rencontrés, au lycée hôtelier de Challes-les-Eaux ?',2010,'',0],
  ['En quelle année êtes-vous partis vivre à La Motte-Servolex ?',2011,'',0],
  ['En quelle année Anita a-t-elle commencé au fournil de Baptiste ?',2012,'',0],
  ['En quelle année êtes-vous arrivés quai de Verdun, à Chambéry ?',2014,'',0],
  ['En quelle année êtes-vous descendus du 3e au 1er étage, quai de Verdun ?',2017,'',0],
  ['Combien d\'années avez-vous vécu quai de Verdun ?',6,'ans',0],
  ['En quelle année vous êtes-vous mariés, en Inde puis en France ?',2018,'',0],
  ['En quelle année avez-vous eu les clés de votre appartement ?',2020,'',0],
  ['Quel jour de février Luna est-elle née ?',9,'février',0],
  ['En quelle année Benjamin est-il devenu prof à Moûtiers ?',2022,'',0],
  ['En quelle année a eu lieu la cérémonie mottai de Luna ?',2023,'',0],
  ['En quelle année Anita a-t-elle eu son diplôme d\'auxiliaire de puériculture ?',2024,'',0],
  ['En quelle année Benjamin a-t-il réussi le concours ?',2025,'',0],
  ['Quel jour de novembre fête-t-on l\'anniversaire d\'Anita ?',10,'novembre',0],
  ['Combien d\'années d\'histoire ensemble en 2026 ?',16,'ans',0],
  ['Combien de kilomètres à vol d\'oiseau entre Paris et New Delhi ?',6590,'km',.05],
  ['En quelle année l\'Inde est-elle devenue indépendante ?',1947,'',0],
  ['Combien d\'États compte l\'Inde ?',28,'États',0],
  ['Combien de langues sont inscrites dans la Constitution indienne ?',22,'langues',0],
  ['Combien mesure la tour Eiffel, antennes comprises ?',330,'mètres',.03],
  ['Quelle est l\'altitude du mont Blanc ?',4806,'mètres',.02],
  ['En quelle année les Jeux olympiques d\'hiver ont-ils eu lieu à Albertville ?',1992,'',0],
  ['Combien de kilomètres de long mesure le lac du Bourget ?',18,'km',.1],
  ['Combien de kilomètres à vol d\'oiseau entre Chambéry et Moûtiers ?',49,'km',.1],
  ['Combien de départements compte la France ?',101,'départements',0],
  ['Combien d\'étoiles au maximum dans le guide Michelin ?',3,'étoiles',0],
];
""" + S[j:]
LINE("  plusmoins:{", r"""  plusmoins:{n:'Plus ou moins',i:'🔢',d:'4 manches, une question chiffrée par manche : votre histoire, la Savoie, la France ou l\'Inde. Chacun son tour, tapez un nombre : la tablette répond « plus » ou « moins ».'},""")
# Pavé numérique à droite de la question : tout tient sur la tablette à l'horizontale, même avec une question longue
R("stage.innerHTML=`${head}<div class=\"turnchip\" style=\"--pc:${p.color}\">${avatarHTML(p,36)} À ${esc(p.nick)}</div><div class=\"kpd\" id=\"kpd\">&nbsp;</div><div class=\"kp\">",
  "stage.innerHTML=`<div class=\"kpwrap\"><div class=\"kpl\">${head}<div class=\"turnchip\" style=\"--pc:${p.color}\">${avatarHTML(p,36)} À ${esc(p.nick)}</div><div class=\"kpd\" id=\"kpd\">&nbsp;</div></div><div class=\"kp\">")
R("data-k=\"${k}\">${k}</button>`).join('')}</div>`;", "data-k=\"${k}\">${k}</button>`).join('')}</div></div>`;")
# 4 manches, en duel d'étape comme en jeu libre, avec le score après chaque manche
R("const sc=zero(players),base=[...players].sort((a,b)=>a.seat-b.seat),nq=duel?1:2;", "const sc=zero(players),base=[...players].sort((a,b)=>a.seat-b.seat),nq=4;")
R("await ready(stage,`${nq} question${nq>1?'s':''} chiffrée${nq>1?'s':''}`,'Chacun son tour, tape un nombre. La tablette répond « plus » ou « moins ». Le premier qui trouve gagne la question.');",
  "await ready(stage,`${nq} manches`,'Une question chiffrée par manche. Chacun son tour, tape un nombre : la tablette répond « plus » ou « moins ». Le premier qui trouve gagne la manche ; si personne ne trouve, c\\'est le plus proche.');")
R("<div class=\"qnum\">Question ${q+1} / ${nq} · essai ${t+1} / ${MAXT}</div>", "<div class=\"qnum\">Manche ${q+1} / ${nq} · essai ${t+1} / ${MAXT}</div>")
R("était le plus proche.'}</div><button class=\"btn primary\" id=\"pmn\">${q<nq-1?'Question suivante ➜':'Voir les résultats'}</button>",
  "était le plus proche.'}</div><div class=\"hint\" style=\"font-size:18px\">${players.map(p=>`<b style=\"color:${p.color}\">${esc(p.nick)}</b> ${sc[p.id]}`).join(' · ')}</div><button class=\"btn primary\" id=\"pmn\">${q<nq-1?'Manche suivante ➜':'Voir les résultats'}</button>")

# ======================================================================
# 4. Les trois jeux rejoignent les jeux libres et les défis d'étape
# ======================================================================
R("if(!['reflexe','aspi','shifumi','chrono','corde','dessin','theme','interdit','defi','gobelets'].includes(k))delete MG[k]",
  "if(!['reflexe','aspi','shifumi','chrono','corde','dessin','theme','interdit','defi','gobelets','memory','plusmoins','blind'].includes(k))delete MG[k]")
R("const DUEL_GAMES=['reflexe','shifumi','corde','chrono','aspi','gobelets'];",
  "const DUEL_GAMES=['reflexe','shifumi','corde','chrono','aspi','gobelets','memory','plusmoins','blind'];\nconst duelPool=()=>DUEL_GAMES.filter(k=>MG[k]&&(!MG[k].need||MG[k].need()));")
R("(S.forced&&MG[S.forced]&&DUEL_GAMES.includes(S.forced))?S.forced:pick(DUEL_GAMES)", "(S.forced&&MG[S.forced]&&duelPool().includes(S.forced))?S.forced:pick(duelPool())")
R("let game=pick(DUEL_GAMES);", "let game=pick(duelPool());")
R("DUEL_GAMES.filter(k=>MG[k])", "duelPool()")
R("MG[k].duelOnly?'Duel à 2':MG[k].irl||MG[k].sec?'Dans la vraie vie':'3 joueurs'", "MG[k].duelOnly?'Face à face':MG[k].irl||MG[k].sec?'Dans la vraie vie':'À deux'")
R("(le fournil, l'escalier, prof à Moûtiers, le diplôme, le concours, l'hôpital)", "(l'hôtel, le fournil, l'escalier, prof à Moûtiers, le diplôme, le concours, l'hôpital)")
R("<p><b>Mini-jeux :</b> seulement aux grandes étapes, pour gagner le souvenir.</p>",
  "<p><b>Mini-jeux :</b> seulement aux grandes étapes, pour gagner le souvenir. À l'arrivée, l'album de vos souvenirs.</p>")

# ======================================================================
# 5. Accueil : Anita et Benjamin en couleurs, un cœur qui bat entre eux
# ======================================================================
R("const sil=['anita','benjamin'].map((id,i)=>ART[id]&&ART[id].full?`<div class=\"hmsil\" style=\"animation-delay:${-i*.7}s\"><img src=\"${ART[id].full}\" alt=\"\"><span>?</span></div>`:'').join('');",
  "const sil=ART.anita&&ART.benjamin?`<div class=\"hmsil\"><img src=\"${ART.anita.full}\" alt=\"Anita\"></div><div class=\"hmlove\">${HEART_SVG}</div><div class=\"hmsil mir\" style=\"animation-delay:-.7s\"><img src=\"${ART.benjamin.full}\" alt=\"Benjamin\"></div>`:'';")
R("function placeIc(k,over,fb){", r"""const HEART_SVG='<svg viewBox="0 0 100 92" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="hmh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6b8b"/><stop offset="1" stop-color="#d81e4a"/></linearGradient></defs><path d="M50 87C38 77 6 57 6 30C6 14 18 4 31 4C40 4 46 9 50 16C54 9 60 4 69 4C82 4 94 14 94 30C94 57 62 77 50 87Z" fill="url(#hmh)" stroke="#5c1230" stroke-width="5" stroke-linejoin="round"/><ellipse cx="28" cy="26" rx="10" ry="6" transform="rotate(-35 28 26)" fill="#fff" opacity=".75"/></svg>';
/* Médaillons illustrés des grandes étapes sur le plateau */
const ETAPE_MD={rencontre:'data:image/webp;base64,<<ASSET:md_rencontre.webp>>',motte:'data:image/webp;base64,<<ASSET:md_motte.webp>>',verdun:'data:image/webp;base64,<<ASSET:md_verdun.webp>>',mariageinde:'data:image/webp;base64,<<ASSET:md_mariageinde.webp>>',mariagefr:'data:image/webp;base64,<<ASSET:md_mariagefr.webp>>',inde2020:'data:image/webp;base64,<<ASSET:md_inde2020.webp>>',cles:'data:image/webp;base64,<<ASSET:md_cles.webp>>',benita:'data:image/webp;base64,<<ASSET:md_benita.webp>>',luna:'data:image/webp;base64,<<ASSET:md_luna.webp>>',mottai:'data:image/webp;base64,<<ASSET:md_mottai.webp>>',fin:'data:image/webp;base64,<<ASSET:md_fin.webp>>'};
function placeIc(k,over,fb){""")

# ======================================================================
# 6. Médaillons sur les cases des grandes étapes (l'emoji passe en petit badge)
# ======================================================================
R("<circle cx=\"${n.x}\" cy=\"${n.y}\" r=\"40\" fill=\"url(#gloss)\"/><text x=\"${n.x}\" y=\"${n.y+2}\" text-anchor=\"middle\" dominant-baseline=\"central\" font-size=\"42\">${s.ico}</text></g>`;",
  "${ETAPE_MD[n.t.slice(6)]?`<image href=\"${ETAPE_MD[n.t.slice(6)]}\" x=\"${n.x-37}\" y=\"${n.y-37}\" width=\"74\" height=\"74\"/><circle cx=\"${n.x}\" cy=\"${n.y}\" r=\"40\" fill=\"url(#gloss)\" opacity=\".4\"/><circle cx=\"${n.x}\" cy=\"${n.y}\" r=\"36.5\" fill=\"none\" stroke=\"#fff\" stroke-opacity=\".6\" stroke-width=\"2\"/><g transform=\"translate(${n.x+31} ${n.y-31})\"><circle r=\"16\" fill=\"#fffdf6\" stroke=\"${s.color}\" stroke-width=\"3.5\"/><text y=\"1\" text-anchor=\"middle\" dominant-baseline=\"central\" font-size=\"17\">${s.ico}</text></g>`:`<circle cx=\"${n.x}\" cy=\"${n.y}\" r=\"40\" fill=\"url(#gloss)\"/><text x=\"${n.x}\" y=\"${n.y+2}\" text-anchor=\"middle\" dominant-baseline=\"central\" font-size=\"42\">${s.ico}</text>`}</g>`;")

# ======================================================================
# 7. La fin : l'album de vos souvenirs, avant le classement
# ======================================================================
R("<button class=\"btn primary\" id=\"fnok\">Voir le classement 🏆</button>", "<button class=\"btn primary\" id=\"fnok\">Notre album 📸</button>")
R("await new Promise(r=>$('#fnok').onclick=r);w.classList.add('out');await sleep(500);w.remove();",
  "await new Promise(r=>$('#fnok').onclick=r);w.classList.add('out');await sleep(500);w.remove();\n  await albumScene();")
R("async function finale(){", r"""async function albumScene(){
  const ks=SCENE_ORDER,w=document.createElement('div');w.id='album';let n=0;
  const hearts=Array.from({length:16},()=>`<i class="albh" style="left:${(Math.random()*100).toFixed(1)}%;animation-delay:${(-Math.random()*10).toFixed(2)}s;animation-duration:${(8+Math.random()*6).toFixed(2)}s;font-size:${(14+Math.random()*16).toFixed(0)}px">${pick(['💗','💖','💕','✨'])}</i>`).join('');
  w.innerHTML=`${hearts}<div class="albt"><b>Notre album</b><span>2010 → 2026 · ${ks.length} souvenirs</span></div>${[ks.slice(0,5),ks.slice(5)].map(r=>`<div class="albr">${r.map(k=>{const d=n++;return `<img src="${BR_ART[k][0]}" alt="${esc(SC[k].name)}" style="--r:${(((d*37)%9)-4)*1.5}deg;--d:${(.3+d*.38).toFixed(2)}s">`}).join('')}</div>`).join('')}<button class="btn primary" id="albok">Voir le classement 🏆</button>`;
  document.body.appendChild(w);
  ks.forEach((k,i)=>setTimeout(()=>{if(w.isConnected)SFX.step()},420+i*380));
  setTimeout(()=>{if(w.isConnected)SFX.fanfare()},500+ks.length*380);
  await new Promise(r=>$('#albok').onclick=r);w.classList.add('out');await sleep(500);w.remove();
}
async function finale(){""")

# ======================================================================
# 8. La roue : des cœurs à la place des canards ; le petit larcin pique un macaron
# ======================================================================
R("const WH_FRAME='data:image/webp;base64,<<B64_103>>',WH_HUB='data:image/webp;base64,<<B64_104>>';",
  "const WH_FRAME='data:image/webp;base64,<<ASSET:wh_frame.webp>>',WH_HUB='data:image/webp;base64,<<ASSET:wh_hub.webp>>';")
R("const em=['🧁','🎉','✨','🎊','⭐'];", "const em=['💖','💕','✨','🧁','💗'];")
R('"vol": "data:image/webp;base64,<<B64_13>>"', '"vol": "data:image/webp;base64,<<ASSET:it_larcin.webp>>"')

# ======================================================================
# 8 bis. Petits détails : années sans espace (2018 et non 2 018), le point ne part plus seul à la ligne après 🧁
# ======================================================================
R("fmtN=n=>String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\u202f');", "fmtN=n=>/^(19|20)\\d\\d$/.test(String(n))?String(n):String(n).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'\u202f');")
R('const DUCK=`<img class="duck" src="data:image/webp;base64,<<ASSET:macaron.webp>>" alt="macarons">`;', 'const DUCK=`<img class="duck" src="data:image/webp;base64,<<ASSET:macaron.webp>>" alt="macarons">\\u2060`;')

# ======================================================================
# 9. Styles
# ======================================================================
R("</style>", r"""/* v1.1 : accueil, Memory, blind test, album */
.hmsil img{filter:drop-shadow(0 6px 8px rgba(0,0,0,.5)) drop-shadow(0 0 16px rgba(255,143,177,.45))}
.hmsil.mir img{transform:scaleX(-1)}
.hmlove{align-self:center;width:clamp(46px,9vh,74px);margin-bottom:5vh;animation:hmbeat 1.2s ease-in-out infinite;filter:drop-shadow(0 0 14px rgba(255,79,140,.85))}
.hmlove svg{display:block;width:100%;height:auto}
@keyframes hmbeat{0%,100%{transform:scale(1)}14%{transform:scale(1.18)}28%{transform:scale(.97)}42%{transform:scale(1.1)}70%{transform:scale(1)}}
.mcard:not(.up){background:var(--logo) center/auto 72% no-repeat,linear-gradient(160deg,#6b2a5e,#2b1236);border-color:#ff8fb1}
.mcard.img.fit.up{background:#fff8ec var(--im) center/contain no-repeat;background-origin:content-box;padding:5px;border-color:var(--mc);border-width:3px}
.byear small{display:block;font-family:Rubik,sans-serif;font-size:13px;font-weight:800;color:#6b3a00;letter-spacing:0}
#album{position:fixed;inset:0;z-index:86;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(6px,1.6vh,14px);padding:10px;background:radial-gradient(ellipse at 50% 35%,#4a2a5e 0%,#1a1030 70%,#0c0818 100%);overflow:hidden}
#album.out{opacity:0;transition:opacity .5s}
#album .albt{text-align:center;line-height:1.05;position:relative}
#album .albt b{display:block;font-family:var(--display);font-size:clamp(28px,6.4vh,50px);color:#ffd23f;text-shadow:0 4px 0 #a65d00,0 0 24px rgba(255,210,63,.45)}
#album .albt span{font-size:clamp(12px,2.3vh,16px);letter-spacing:.18em;color:#ff8fb1;text-transform:uppercase;font-weight:700}
#album .albr{display:flex;justify-content:center;gap:clamp(8px,1.8vw,20px);position:relative}
#album .albr img{height:min(31vh,215px);width:auto;transform:rotate(var(--r));opacity:0;animation:albin .7s var(--d) cubic-bezier(.2,1.5,.4,1) forwards;filter:drop-shadow(0 10px 12px rgba(0,0,0,.5))}
@keyframes albin{0%{opacity:0;transform:translateY(-60px) scale(1.4) rotate(0deg)}100%{opacity:1;transform:rotate(var(--r))}}
#album #albok{position:relative;opacity:0;animation:albfade .5s 3.9s forwards}
@keyframes albfade{to{opacity:1}}
#album .albh{position:absolute;bottom:-40px;font-style:normal;opacity:.55;animation:albup linear infinite;pointer-events:none}
.kpwrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:16px clamp(24px,5vw,64px);width:100%}
.kpl{display:flex;flex-direction:column;align-items:center;gap:12px;flex:1 1 360px;max-width:580px;text-align:center}
.kpl .q{font-size:clamp(20px,2.4vw,28px)}
@keyframes albup{0%{transform:translateY(0) rotate(0)}100%{transform:translateY(-120vh) rotate(40deg)}}
</style>""")

open(os.path.join(BASE, 'src/game_nh13.html'), 'w', encoding='utf-8').write(S)
print('patch13 ok')
