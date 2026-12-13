# Notre Histoire, partie 6 : tablette (souvenir), mini-jeux seulement aux étapes, année au lieu du tour,
# dé de 1 à 3 + dé doré / double dé, bisou sur la même case, logo cœur.
import re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh5.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)
def RX(pat, new, cnt=1, flags=re.S):
    global S
    S2, n = re.subn(pat, new, S, flags=flags)
    if n != cnt: sys.exit(f'RX: {n} occurrence(s) au lieu de {cnt} pour : {pat[:100]!r}')
    S = S2

# ---- Logo : favicon cœur
R('<link rel="icon" type="image/webp" href="data:image/webp;base64,<<ASSET:anita_head.webp>>">',
  '<link rel="icon" type="image/webp" href="data:image/webp;base64,<<ASSET:heart_icon.webp>>">')

# ---- Tablette : l'écran du souvenir tient dans la hauteur
CSS = """
/* Tablette : les grands écrans tiennent dans la hauteur, bouton toujours visible */
#brshow .bimg{width:auto;height:min(44vh,400px);max-width:70vw}
#brshow b{font-size:clamp(28px,min(6vw,8vh),72px)}
#brshow .bx{gap:min(10px,1.2vh)}
.card.wide:has(.rules){width:min(1120px,96vw)}
.rules{columns:2 340px;column-gap:28px;text-align:left}
.rules p{break-inside:avoid;margin:0 0 .55em}
.mimg{height:min(250px,24vh)}
.morb img{width:min(130px,12vw,16vh);left:calc(min(130px,12vw,16vh)/-2);top:calc(min(130px,12vw,16vh)*-.6);transform:rotate(var(--a)) translateY(calc(min(340px,47vmin)*-1)) rotate(calc(var(--a)*-1));opacity:.75}
.mbox>b{font-size:clamp(32px,min(7vw,8vh),80px)}
.mbox p{font-size:clamp(14px,min(2vw,2.6vh),21px);padding:8px 14px;margin:4px 0}
@media (max-height:700px){
  .card{padding:15px 18px;gap:9px}
  .card .ic{font-size:46px}
  .card h2{font-size:24px}
  .card .body{font-size:16px;line-height:1.4}
  .choices{gap:8px}
  .itemlist{gap:6px;margin-top:4px}
  .itemlist img{width:50px!important;height:50px!important}
  .rules{font-size:14.5px;line-height:1.38}
}
"""
i = S.index('</style>'); S = S[:i] + CSS + S[i:]

# ---- Plus de mini-jeu tous les 3 tours, plus de bannière « Tour N »
R("      if(S.turnIdx===0){await camAll(500);banner(`Tour ${S.round}`,'#ffd23f');await sleep(1300)}\n", '')
R("S.phase=(!S.over&&S.round%(S.mgEvery||3)===0)?'minigame':'next';", "S.phase='next';")

# ---- L'année à la place du tour
R("function renderHUD(){", """/* Année atteinte sur le parcours (dernière étape ou souvenir passé) */
function yearAt(id){const tr=TRIG[id]||[];for(let i=tr.length-1;i>=0;i--){const k=tr[i];if(SC[k])return SC[k].year;if(SOUV[k])return SOUV[k].y}return '2010'}
function yearNow(){if(!S||!S.players||!S.players.length)return '2010';const c=S.players.find(p=>p.id===S.cur);if(c)return yearAt(c.pos);return String(Math.max(...S.players.map(p=>+yearAt(p.pos)||2010)))}
function renderHUD(){""")
R('let h=`<div class="round"><small>Tour</small><b>${S.round}</b></div>`;', 'let h=`<div class="round"><small>Année</small><b>${yearNow()}</b></div>`;')
R('<small>Tour ${saved.round}</small>', '<small>En ${Math.max(...(saved.players||[]).map(p=>+yearAt(p.pos)||2010))}</small>')

# ---- Pouvoir de Benjamin : choisit le défi de la prochaine grande étape
RX(r"(id:'benjamin'.*?pdesc:')[^']*(')", r"\1Une fois (rechargeable aux bornes 🔋), choisis le défi de la prochaine grande étape. Si tu le gagnes, +10 macarons en plus du souvenir.\2")
R("body:'Choisis le prochain mini-jeu de fin de tour. Si tu le gagnes, ta récompense est doublée.',color:p.color,choices:[...Object.entries(MG).filter(([k])=>mgOK(k)).map(([k,m])=>({label:`${m.i} ${m.n}`,value:k}))",
  "body:'Choisis le défi de la prochaine grande étape. Si tu le gagnes, tu remportes le souvenir et 10 macarons en plus.',color:p.color,choices:[...DUEL_GAMES.filter(k=>MG[k]).map(k=>({label:`${MG[k].i} ${MG[k].n}`,value:k}))")
R("    const game=pick(DUEL_GAMES),m=MG[game];",
  "    const game=(S.forced&&MG[S.forced]&&DUEL_GAMES.includes(S.forced))?S.forced:pick(DUEL_GAMES),m=MG[game],boost=!!S.bizuDouble;S.forced=null;S.bizuDouble=false;")
R("L'autre gagne 3 ${DUCK}.<br><small>${m.d}</small>`,s.color);",
  "L'autre gagne 3 ${DUCK}.${boost?`<br><b>Défi choisi par Benjamin : s'il gagne, +10 ${DUCK} en plus.</b>`:''}<br><small>${m.d}</small>`,s.color);")
R("    gain(l,3);\n    if(w.souvenirs.length===SCENE_ORDER.length)await sixSouvenirs(w);",
  "    gain(l,3);\n    if(boost&&w.id==='benjamin'){toast(`🍷 Défi du maître d'hôtel gagné : +10 ${DUCK}`,w.color);gain(w,10,true)}\n    if(w.souvenirs.length===SCENE_ORDER.length)await sixSouvenirs(w);")

# ---- Même case : un bisou au lieu d'un duel
RX(r"async function clash\(p\)\{.*?\n\}\n(?=async function duel)", """async function clash(p){
  const ct=N[p.pos].t;if(ct.startsWith('scene:')||ct==='start')return;
  const here=others(p).filter(o=>o.pos===p.pos);if(!here.length)return;
  const o=here[0];SFX.fanfare();
  await info(rx2(p,o,'bravo')||'😘','Même case !',`${esc(p.nick)} rejoint ${esc(o.nick)} sur la même case : un bisou 😘, et chacun gagne 2 ${DUCK}.`,'#ff8fb1');
  gain(p,2);gain(o,2);
}
""")

# ---- Le dé : 1 à 3 de base, dé doré (1 à 6) et double dé (2 × 1 à 3) en boutique
R("  d2:{n:'Double dé',i:'🎲',c:5,d:'Lance 2 dés ce tour-ci.'},", "  d2:{n:'Double dé',i:'🎲',c:3,d:'Lance deux dés de 1 à 4 (de 2 à 8) pour ce tour.'},")
R("  d3:{n:'Triple dé',i:'🎰',c:10,d:'Lance 3 dés ce tour-ci.'},", "  d3:{n:'Dé doré',i:'🌟',c:2,d:'Lance un dé de 1 à 6 pour ce tour.'},")
R("Ton adversaire ne lance qu\\'un dé de 1 à 3 au prochain tour.", "Ton adversaire ne lance qu\\'un dé de 1 à 2 au prochain tour.")
R("Au prochain tour, tu ne lances qu\\'un dé de 1 à 3.", "Au prochain tour, tu ne lances qu\\'un dé de 1 à 2.")
R("🚧 Bouchon : dé de 1 à 3 au prochain tour", "🚧 Bouchon : dé de 1 à 2 au prochain tour")
RX(r"^(const ITEM_ART=.*?;)$", r"\1\nITEM_ART.d3='data:image/webp;base64,<<ASSET:it_dedore.webp>>';", flags=re.M)
R("function dieHTML(){\n  const face=(v,tf)=>`<div class=\"f\" style=\"transform:${tf} translateZ(var(--hs))\">${[...Array(9)].map((_,i)=>`<i${PIPS[v].includes(i)?' class=\"on\"':''}></i>`).join('')}</div>`;",
  "/* Faces du dé selon son type : 1 à 6, 1 à 3 (chaque valeur deux fois) ou 1 à 2 */\nconst DLAB={6:{1:1,2:2,3:3,4:4,5:5,6:6},4:{1:1,6:1,2:2,5:2,3:3,4:4},3:{1:1,6:1,2:2,5:2,3:3,4:3},2:{1:1,6:1,3:1,2:2,5:2,4:2}};\nfunction dieHTML(max=6){\n  const face=(v,tf)=>`<div class=\"f\" style=\"transform:${tf} translateZ(var(--hs))\">${[...Array(9)].map((_,i)=>`<i${PIPS[DLAB[max][v]].includes(i)?' class=\"on\"':''}></i>`).join('')}</div>`;")
R("async function rollDice(p,count){\n  let max=6,slowD=false;\n  if(p.slow){p.slow=false;slowD=true;count=1;max=3;toast('🚧 Bouchon : dé de 1 à 3','var(--bad)');renderHUD()}",
  "async function rollDice(p,count,dmax=4){\n  let max=dmax,slowD=false;\n  if(p.slow){p.slow=false;slowD=true;count=1;max=2;toast('🚧 Bouchon : dé de 1 à 2','var(--bad)');renderHUD()}")
R("<div class=\"dicebox${slowD?' redd':count>1?' gold':''}\"><div class=\"dicerow\">${dieHTML().repeat(count)}</div>",
  "<div class=\"dicebox${slowD?' redd':(count>1||max===6)?' gold':''}\"><div class=\"dicerow\">${dieHTML(max).repeat(count)}</div>")
R("cubes.forEach((c,i)=>{const [rx,ry]=FACE_ROT[vals[i]],",
  "const poss=vals.map(v=>pick(Object.keys(DLAB[max]).filter(k=>DLAB[max][k]===v).map(Number)));\n  cubes.forEach((c,i)=>{const [rx,ry]=FACE_ROT[poss[i]],")
R("  let dice=1;\n", "  let dice=1,dmax=4;\n")
R("if(r==='d2')dice=Math.max(dice,2);if(r==='d3')dice=3;", "if(r==='d2'){dice=2;dmax=4}if(r==='d3'){dice=1;dmax=6}")
R("${dice>1?` · ${dice} dés`:''}", "${dice>1?' · 🎲 double dé':dmax===6?' · 🌟 dé doré':''}")
R("let total=await rollDice(p,dice);", "let total=await rollDice(p,dice,dmax);")
R("total=await rollDice(p,dice)}", "total=await rollDice(p,dice,dmax)}")

R("bouchon:{n:'Embouteillage',i:'🚧',c:7,", "bouchon:{n:'Embouteillage',i:'🚧',c:4,")
R("vol:{n:'Petit larcin',i:'🤏',c:8,", "vol:{n:'Petit larcin',i:'🤏',c:4,")
R("navette:{n:'Navette',i:'🚌',c:12,", "navette:{n:'Navette',i:'🚌',c:6,")
R("vip:{n:'Porte-bonheur',i:'🍀',c:3,", "vip:{n:'Porte-bonheur',i:'🍀',c:2,")

# ---- Règles
R("Benjamin choisit le prochain mini-jeu et double sa récompense s'il le gagne.</p>",
  "Benjamin choisit le défi de la prochaine grande étape et gagne 10 macarons de plus s'il le remporte.</p>")
R("  <p><b>Mini-jeux :</b> tous les 3 tours, un mini-jeu tiré à la roulette.</p>",
  "  <p><b>Le dé</b> va de 1 à 4. À la pâtisserie, on peut acheter un dé doré 🌟 (1 à 6) ou un double dé 🎲 (deux dés de 1 à 4), pour un lancer.</p>\n  <p><b>Mini-jeux :</b> seulement aux grandes étapes, pour gagner le souvenir.</p>\n  <p><b>Même case :</b> un bisou 😘, et chacun gagne 2 macarons.</p>")
R("la pâtisserie (dés en plus)", "la pâtisserie (dé doré, double dé)")

# ---- Typographie française : espace insécable avant : ! ? ; » et après « (rien ne commence une ligne)
R("/* ---------- Outils ---------- */\n", """/* ---------- Outils ---------- */
/* Typographie : un « : », « ! », « ? » ne commence jamais une ligne (espace insécable automatique) */
(function(){const fx=v=>v.replace(/ ([:!?;»])/g,'\\u00a0$1').replace(/« /g,'«\\u00a0');
 const fix=n=>{if(n.nodeType===3){const r=fx(n.nodeValue);if(r!==n.nodeValue)n.nodeValue=r;return}if(n.nodeType!==1||n.tagName==='SCRIPT'||n.tagName==='STYLE')return;const w=document.createTreeWalker(n,NodeFilter.SHOW_TEXT);let t;while(t=w.nextNode()){const r=fx(t.nodeValue);if(r!==t.nodeValue)t.nodeValue=r}};
 new MutationObserver(ms=>{for(const m of ms)for(const n of m.addedNodes)fix(n)}).observe(document.documentElement,{childList:true,subtree:true});
 if(document.body)fix(document.body);})();
""")

# ---- Radio : les playlists d'Anita et de Benjamin, en alternance
import sys as _s; _s.path.insert(0, os.path.join(BASE, 'tools')); import playlists as PL, json as _j
R("RADIO={on:load('nh-radio')===true", "RADIO={on:load('nh-radio')!==false")
R("RADIO.deck=shuffle(BLIND_HIT.filter(x=>!RADIO.played.has(x[1])));", "RADIO.deck=radioDeck();", 2)
R("toast(`🎧 Radio : ${esc(meta[0])} · ${esc(meta[1])}${PALEO_YEAR[meta[0]]?` · 🎪 Paléo ${PALEO_YEAR[meta[0]]}`:''}`,'#1db954')",
  "toast(`🎧 La playlist ${meta[2]==='anita'?'d\\'Anita':'de Benjamin'} · ${esc(meta[0])} – ${esc(meta[1])}`,'#1db954')")
R("SP_REDIRECT='https://benjaminhermand-max.github.io/Paleo-party/'", "SP_REDIRECT='https://benjaminhermand-max.github.io/notre-histoire/'")
R("à l\\'adresse benjaminhermand-max.github.io/Paleo-party/.", "à l\\'adresse benjaminhermand-max.github.io/notre-histoire/.")
R("const tk=await dzTrack(RADIO.deck.pop());if(!tk)continue;", "const e=RADIO.deck.pop(),tk=await dzTrack(e);if(!tk)continue;tk.who=e[2];")
R("toast(`📻 Radio : ${esc(tk.a)} · ${esc(tk.t)}${PALEO_YEAR[tk.a]?` · 🎪 Paléo ${PALEO_YEAR[tk.a]}`:''}`,'#ff4fd8')",
  "toast(`📻 La playlist ${tk.who==='anita'?'d\\'Anita':'de Benjamin'} · ${esc(tk.a)} – ${esc(tk.t)}`,tk.who==='anita'?'#ff8fb1':'#4f8dff')")
R("async function radioNext(){", "/* Les 100 premiers titres de « Anita ChOu » (Anita) et de « BWAP » (Benjamin), extraits Deezer de 30 s */\nconst PLAY={anita:" + _j.dumps(PL.clean(PL.ANITA), ensure_ascii=False) + ",benjamin:" + _j.dumps(PL.clean(PL.BENJAMIN), ensure_ascii=False) + "};\nfunction radioDeck(){const tag=w=>shuffle(PLAY[w].filter(x=>!RADIO.played.has(x[1]))).map(x=>[x[0],x[1],w]);const a=tag('anita'),b=tag('benjamin'),d=[];while(a.length||b.length){if(b.length)d.push(b.pop());if(a.length)d.push(a.pop())}return d}\nasync function radioNext(){")

# ---- Quai de Verdun : déménagement au 1er étage en 2017
R("d\\'abord le 3e étage, puis le 1er étage du même immeuble.", "d\\'abord le 3e étage, puis le 1er étage du même immeuble à partir de 2017.")
R("d:'Même immeuble, deux étages plus bas : on descend l\\'escalier avec les cartons.'", "d:'En 2017, même immeuble mais deux étages plus bas : on descend l\\'escalier avec les cartons.'")

open(os.path.join(BASE, 'src/game_nh6.html'), 'w', encoding='utf-8').write(S)
print('patch6 ok')
