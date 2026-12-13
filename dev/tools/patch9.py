# Notre Histoire, partie 9 : le mode testeur (choisir le dé, sauter aux étapes, lancer n'importe quel événement).
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh8.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# ---- Dé imposé
R("renderHUD()}\n  const d=$('#dice');d.hidden=false;\n", "renderHUD()}\n  if(DEV.dice){count=1;if(DEV.dice>max)max=6}\n  const d=$('#dice');d.hidden=false;\n")
R("  const vals=[...Array(count)].map(()=>1+rnd(max));", "  const vals=DEV.dice?[DEV.dice]:[...Array(count)].map(()=>1+rnd(max));DEV.dice=0;")

# ---- Défis forcés (niveau ou carte du soir)
R("async function coqDefi(p){", "async function coqDefi(p,force){")
R("const o=others(p)[0],lv=coqLevel(p.pos);", "const o=others(p)[0],lv=force==='k'?3:(force||coqLevel(p.pos));")
R("if(lv===3&&Math.random()<.4){", "if(force==='k'||(!force&&lv===3&&Math.random()<.4)){")

# ---- Bouton 🛠 dans le HUD et dans le menu pause
R('<button class="iconbtn" id="bMenu" aria-label="Menu" style="grid-column:span 2">☰</button>',
  '${DEV.on?\'<button class="iconbtn" id="bDev" aria-label="Mode testeur">🛠</button>\':\'\'}<button class="iconbtn" id="bMenu" aria-label="Menu" style="grid-column:span 2">☰</button>')
R("  $('#bMenu').onclick=menu;", "  $('#bMenu').onclick=menu;\n  {const bd=$('#bDev');if(bd)bd.onclick=devPanel}")
R("{label:'⛶ Plein écran',value:'fs'},", "{label:'⛶ Plein écran',value:'fs'},...(DEV.on?[{label:'🛠 Mode testeur',value:'dev'}]:[]),")
R("  if(v==='fs')fullscreen();", "  if(v==='fs')fullscreen();\n  if(v==='dev')await devPanel();")

# ---- Toucher une case en mode testeur
R("function nodeInfo(id){", "function nodeInfo(id){\n  if(DEV.on&&S&&S.players&&S.players.length&&!S.free)return devNode(id);\n  return nodeInfo0(id);\n}\nfunction nodeInfo0(id){")

JS = r"""
/* ---------- Mode testeur ---------- */
const DEV={on:load('nh-dev')===true,dice:0,who:null};
function devPlace(p,id){p.pos=id;p.prev=null;p.wait=null;renderTokens();renderHUD();save()}
async function devNode(id){
  const n=N[id],t=n.t,nm=t.startsWith('scene:')?`${SC[t.slice(6)].name} · ${SC[t.slice(6)].year}`:(n.label||tyOf(t).n);
  const P=S.players.find(p=>p.id===S.cur)||S.players[0];
  const v=await ask({icon:'🛠',title:esc(nm),body:'<p>Mode testeur : que faire avec cette case ?</p>',choices:[...S.players.map(p=>({label:`📍 Mettre ${esc(p.nick)} ici`,value:'put:'+p.id})),{label:'📍 Les deux ici',value:'both'},{label:`▶ Jouer cette case pour ${esc(P.nick)}`,value:'play',cls:'primary'},{label:'ℹ️ Voir l\'effet de la case',value:'info'},{label:'Fermer',value:'x',cls:'ghost'}]});
  if(v==='info')return nodeInfo0(id);
  if(v==='both'){S.players.forEach(p=>devPlace(p,id));return}
  if(v.startsWith('put:')){devPlace(S.players.find(p=>p.id===v.slice(4)),id);return}
  if(v==='play'){devPlace(P,id);await camOn(P,400);await land(P);renderHUD();save()}
}
async function devPanel(){
  if(!S||!S.players||!S.players.length)return;
  const P=S.players.find(p=>p.id===DEV.who)||S.players.find(p=>p.id===S.cur)||S.players[0];DEV.who=P.id;
  const SCK=Object.keys(SC),el=$('#devp');
  const sec=(t,b)=>`<h3>${t}</h3><div class="dvrow">${b}</div>`,btn=(a,l,c='')=>`<button class="btn ${c}" data-a="${a}">${l}</button>`;
  el.innerHTML=`<div class="dvbox"><div class="dvhead"><b>🛠 Mode testeur</b>${btn('close','✕ Fermer')}</div><div class="dvbody">
    ${sec('Joueur concerné',S.players.map(p=>btn('who|'+p.id,esc(p.nick),p.id===P.id?'primary':'')).join(''))}
    ${sec('Prochain lancer de dé',[1,2,3,4,5,6].map(v=>btn('dice|'+v,'🎲 '+v,DEV.dice===v?'primary':'')).join(''))}
    ${sec('Placer les deux joueurs juste avant une étape',SCK.map(k=>btn('before|'+k,`${esc(SC[k].name)} · ${SC[k].year}`)).join(''))}
    ${sec('Lancer directement une grande étape (scène, défi, souvenir)',SCK.map(k=>btn('etape|'+k,`${SC[k].year} · ${esc(SC[k].name)}`)).join(''))}
    ${sec('Mini-jeux',Object.keys(MG).filter(k=>RUN[k]).map(k=>btn('mg|'+k,`${MG[k].i} ${esc(MG[k].n)}`)).join(''))}
    ${COQ.on?sec('Mode à deux',btn('coq|1','🌶️ Défi doux')+btn('coq|2','🌶️🌶️ Défi coquin')+btn('coq|3','🌶️🌶️🌶️ Défi très coquin')+btn('coq|k','🔥 Carte du soir')+btn('coq|prog','Programme du soir')):''}
    ${sec('Cases et scènes',[['roue','🎡 Roue'],['mystere','❓ Mystère'],['lucky','🍀 Bonne étoile'],['objet','🎁 Objet'],['shop:banque','🧁 Pâtisserie'],['shop:bar','☕ Comptoir'],['shop:merch','🛍️ Boutique souvenirs'],['souv','📸 Souvenir gagné'],['benita','🐘 Benita'],['final','💖 Image finale'],['album','🏆 Album complet'],['fin','🏁 Fin de partie']].map(([a,l])=>btn('ev|'+a,l)).join(''))}
    ${sec('Donner à '+esc(P.nick),btn('give|mac','+20 macarons')+btn('give|items','Sac plein')+btn('give|souv','Tous les souvenirs')+btn('give|power','Recharger le pouvoir')+btn('give|joker','Rendre le joker'))}
  </div><p class="dvtip">En mode testeur, touche une case du plateau pour y placer un joueur ou jouer son effet.</p></div>`;
  el.hidden=false;
  const a=await new Promise(r=>{el.onclick=e=>{const b=e.target.closest('[data-a]');if(b)r(b.dataset.a)}});
  el.hidden=true;el.innerHTML='';el.onclick=null;
  const [k,v]=a.split('|');
  if(k==='close')return;
  if(k==='who'){DEV.who=v;return devPanel()}
  if(k==='dice'){DEV.dice=+v;toast(`🛠 Prochain dé : ${v}`,'#7fe8ff');return}
  if(k==='before'){const prev=Object.values(N).find(n=>n.next.includes(v));if(S.firstAt)delete S.firstAt[v];if(v==='benita')S.benita=false;S.players.forEach(p=>devPlace(p,prev?prev.id:v));await camOn(P,500);toast(`🛠 Juste avant : ${esc(SC[v].name)}. Choisis le dé 1 pour y arriver.`,'#7fe8ff');return}
  if(k==='etape'){await etapeEvent(v);renderHUD();save();return}
  if(k==='mg'){await RUN[v]([...S.players],{duel:true});renderHUD();return}
  if(k==='coq'){if(v==='prog')await coqProgramme();else await coqDefi(P,v==='k'?'k':+v);return}
  if(k==='give'){
    if(v==='mac')gain(P,20);
    if(v==='items')P.items=['d2','d3','navette'];
    if(v==='souv')P.souvenirs=[...SCENE_ORDER];
    if(v==='power')P.powerUsed=false;
    if(v==='joker')P.joker=1;
    renderHUD();save();toast('🛠 C\'est fait','#7fe8ff');return}
  if(k==='ev'){
    if(v.startsWith('shop:'))await shop(P,v.slice(5),false);
    else if(v==='roue')await wheel(P);
    else if(v==='mystere')await mystery(P);
    else if(v==='lucky')await luckySpin(P);
    else if(v==='objet')await giveItem(P);
    else if(v==='souv'){const s=SCENE_ORDER.find(x=>!P.souvenirs.includes(x))||SCENE_ORDER[0];if(!P.souvenirs.includes(s))P.souvenirs.push(s);renderHUD();await souvenirShow(P,s)}
    else if(v==='benita')await benitaScene();
    else if(v==='final')await finalScene();
    else if(v==='album')await sixSouvenirs(P);
    else if(v==='fin'){S.over=true;await finale();return}
    renderHUD();save();
  }
}
"""
R("/* ---------- Déroulé d'une partie ---------- */", JS + "\n/* ---------- Déroulé d'une partie ---------- */")
R('<div id="coq" hidden></div>', '<div id="coq" hidden></div>\n<div id="devp" hidden></div>')

CSS = """
/* Mode testeur */
#devp{position:fixed;inset:0;z-index:70;background:#000b;display:grid;place-items:center}
#devp[hidden]{display:none}
.dvbox{width:min(1100px,96vw);max-height:94vh;display:flex;flex-direction:column;background:#141a33;border:2px solid #7fe8ff;border-radius:18px;padding:12px 16px;color:#fff;box-shadow:0 20px 60px #000a}
.dvhead{display:flex;justify-content:space-between;align-items:center;font-size:20px;margin-bottom:4px}
.dvbody{overflow:auto;padding-right:4px;-webkit-overflow-scrolling:touch}
.dvbody h3{margin:10px 0 6px;font-size:15px;color:#7fe8ff}
.dvrow{display:flex;flex-wrap:wrap;gap:6px}
.dvrow .btn,.dvhead .btn{font-size:14px;padding:9px 12px}
.dvtip{margin:8px 0 0;font-size:13px;opacity:.75}
"""
i = S.index('</style>'); S = S[:i] + CSS + S[i:]

# ---- Extras : activer / désactiver
R("      <h3>🔒 Mode à deux</h3>", """      <h3>🛠 Mode testeur</h3>
      <p class="tag" style="font-size:14px">${DEV.on?'✅ Activé : bouton 🛠 en haut à droite pendant la partie. Touche une case du plateau pour y placer un joueur ou jouer son effet.':'Pour tester sans recommencer du début : choisir le dé, sauter à une étape, lancer un mini-jeu, un défi ou une scène.'}</p>
      <div class="trow"><button class="filebtn" id="devTg">${DEV.on?'Désactiver le mode testeur':'Activer le mode testeur'}</button></div>
      <h3>🔒 Mode à deux</h3>""")
R("  on('duoOk',", "  on('devTg',()=>{DEV.on=!DEV.on;store('nh-dev',DEV.on);toast(DEV.on?'🛠 Mode testeur activé':'🛠 Mode testeur désactivé','#7fe8ff');titleScreen()});\n  on('duoOk',")

# ---- Panneaux FRANCE et INDE avec drapeaux, bien lisibles
R("""  h+=`<text x="1300" y="1512" text-anchor="middle" font-family="Bungee,Impact,sans-serif" font-size="54" fill="#fff" opacity=".35">FRANCE</text><text x="${IN.x+IN.w/2}" y="1505" text-anchor="middle" font-family="Bungee,Impact,sans-serif" font-size="54" fill="#fff" opacity=".45">INDE</text>`;\n""", "")
R("  gsvg.innerHTML=h;h=defs;", r"""  // panneaux des pays, avec leur drapeau
  {const flag=(x,y,c)=>{const w=92,hh=62,cl=`fl${c}`;let g=`<clipPath id="${cl}"><path d="M${x} ${y+4} q${w/4} -8 ${w/2} 0 t${w/2} 0 v${hh} q${-w/4} -8 ${-w/2} 0 t${-w/2} 0z"/></clipPath><g clip-path="url(#${cl})">`;
     if(c==='fr')g+=`<rect x="${x}" y="${y-10}" width="${w/3+1}" height="${hh+20}" fill="#1f45b5"/><rect x="${x+w/3}" y="${y-10}" width="${w/3+1}" height="${hh+20}" fill="#fff"/><rect x="${x+2*w/3}" y="${y-10}" width="${w/3}" height="${hh+20}" fill="#e23b4e"/>`;
     else{g+=`<rect x="${x}" y="${y-10}" width="${w}" height="${hh/3+10}" fill="#ff9933"/><rect x="${x}" y="${y+hh/3}" width="${w}" height="${hh/3}" fill="#fff"/><rect x="${x}" y="${y+2*hh/3}" width="${w}" height="${hh/3+10}" fill="#138808"/>`;
       const cx=x+w/2,cy=y+hh/2+2;g+=`<circle cx="${cx}" cy="${cy}" r="9.5" fill="none" stroke="#1a237e" stroke-width="2.4"/>`+[...Array(12)].map((_,i)=>{const a=i*Math.PI/12;return `<line x1="${(cx-9*Math.cos(a)).toFixed(1)}" y1="${(cy-9*Math.sin(a)).toFixed(1)}" x2="${(cx+9*Math.cos(a)).toFixed(1)}" y2="${(cy+9*Math.sin(a)).toFixed(1)}" stroke="#1a237e" stroke-width="1.2"/>`}).join('')}
     return g+`</g><path d="M${x} ${y+4} q${w/4} -8 ${w/2} 0 t${w/2} 0 v${hh} q${-w/4} -8 ${-w/2} 0 t${-w/2} 0z" fill="none" stroke="#1e2347" stroke-width="4" stroke-linejoin="round"/>`};
   const sign=(cx,cy,txt,c,tw)=>{const W=tw+150,H=96,x=cx-W/2,y=cy-H/2;
     return `<rect x="${x}" y="${y+8}" width="${W}" height="${H}" rx="48" fill="#0b1030" opacity=".35"/><rect x="${x}" y="${y}" width="${W}" height="${H}" rx="48" fill="#1e2347" stroke="#fff" stroke-width="7"/>`+flag(x+26,y+15,c)+`<text x="${x+134+tw/2}" y="${cy+23}" text-anchor="middle" font-family="Bungee,Impact,sans-serif" font-size="62" letter-spacing="3" fill="#fff">${txt}</text>`};
   h+=sign(845,1438,'FRANCE','fr',300)+sign(IN.x+195,1482,'INDE','in',190);}
  gsvg.innerHTML=h;h=defs;""")

# ---- Infos d'une case : ne pas répéter l'étiquette quand elle est déjà dans le nom (souvenirs)
R("title:t.n+(n.label?` · ${esc(n.label)}`:''),color:t.f,body:`<p>${t.d}</p>${extra}`", "title:t.n+(n.label&&!t.n.includes(n.label)?` · ${esc(n.label)}`:''),color:t.f,body:`<p>${t.d}</p>${extra}`")

# ---- Palmiers illustrés en Inde (deux modèles, tailles et sens variés)
from PIL import Image as _I
_pa=_I.open(os.path.join(BASE,'assets','d_palmier1.webp')).size; _pb=_I.open(os.path.join(BASE,'assets','d_palmier2.webp')).size
_wa=round(100*_pa[0]/_pa[1]); _wb=round(100*_pb[0]/_pb[1])
R("  </defs>`;", f'    <image id="palmA" href="data:image/webp;base64,<<ASSET:d_palmier1.webp>>" x="{-_wa/2}" y="-100" width="{_wa}" height="100"/><image id="palmB" href="data:image/webp;base64,<<ASSET:d_palmier2.webp>>" x="{-_wb/2}" y="-100" width="{_wb}" height="100"/>\n  </defs>`;')
R("""  const palm=(x,y)=>`<path d="M${x} ${y} q5 -30 -2 -56" stroke="#7a4a1c" stroke-width="8" fill="none" stroke-linecap="round"/><g transform="translate(${x-2} ${y-56})">${[0,60,120,180,240,300].map(a=>`<ellipse rx="26" ry="7" transform="rotate(${a}) translate(18 0)" fill="#2f9a4a"/>`).join('')}</g>`;""",
  """  const palm=(x,y)=>{const s=(.85+sr()*.35).toFixed(2),f=sr()<.5?-1:1;return `<use href="#${sr()<.35?'palmB':'palmA'}" transform="translate(${x} ${y}) scale(${f*s} ${s})"/>`};""")
R("h+=x>IN.x?(r<.5?palm(x,y):flower(", "h+=x>IN.x?(r<.5&&isFree(x,y-55,62)?palm(x,y):flower(")

# ---- Attente aux étapes : jamais de blocage (l'autre est déjà passé, ou attend ailleurs)
R("""  if(p.wait){
    const o=others(p)[0];
    await info(""", """  if(p.wait&&!SC[p.wait])p.wait=null;
  if(p.wait){
    const o=others(p)[0];
    if(o&&o.wait===p.wait){await etapeEvent(p.wait);return}
    const past=o&&!o.wait&&(TRIG[o.pos]||[]).includes(p.wait)&&o.pos!==p.wait;
    if(o&&(past||(o.wait&&o.wait!==p.wait))){p.wait=null;renderHUD();save();toast(`⏩ ${esc(p.nick)} reprend la route`,p.color)}
  }
  if(p.wait){
    const o=others(p)[0];
    await info(""")
R("btn('give|joker','Rendre le joker'))}", "btn('give|joker','Rendre le joker'))}\n    ${sec('Dépanner',btn('fix|wait','⏩ Personne n\\'attend plus')+btn('fix|both','📍 Les deux sur la case de '+esc(P.nick)))}")
R("  if(k==='give'){", "  if(k==='fix'){if(v==='wait')S.players.forEach(p=>p.wait=null);else S.players.forEach(p=>devPlace(p,P.pos));renderHUD();save();toast('🛠 C\\'est débloqué','#7fe8ff');return}\n  if(k==='give'){")

# ---- Benjamin garde sa tenue de papa de la naissance de Luna jusqu'au mottai (la tenue de prof revient en 2024)
R("luna:'b_papa',prof:'b_prof',mottai:'b_kurta',de2024:'b_prof'", "luna:'b_papa',mottai:'b_kurta',de2024:'b_prof'")

open(os.path.join(BASE, 'src/game_nh9.html'), 'w', encoding='utf-8').write(S)
print('patch9 ok')
