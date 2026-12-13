# Notre Histoire, partie 10 : routes courbes, « La vitrine à macarons » (jeu au stylet), défis chauds sans pénalité.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh9.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# ---- Routes : virages arrondis (Chaikin) et légère ondulation, les cases suivent la courbe
R("const N={},ROADS=[],FLY=[];", r"""const N={},ROADS=[],FLY=[];
/* Route douce : coins arrondis puis légère ondulation (nulle aux deux bouts) */
function softRoad(P){
  let Q=P.map(p=>p.slice());
  for(let it=0;it<4;it++){if(Q.length<3)break;const o=[Q[0]];for(let i=0;i<Q.length-1;i++){const [ax,ay]=Q[i],[bx,by]=Q[i+1];o.push([ax*.75+bx*.25,ay*.75+by*.25],[ax*.25+bx*.75,ay*.25+by*.75])}o.push(Q[Q.length-1]);Q=o}
  const D=[Q[0]];for(let i=1;i<Q.length;i++){const [ax,ay]=Q[i-1],[bx,by]=Q[i],d=Math.hypot(bx-ax,by-ay),k=Math.max(1,Math.ceil(d/14));for(let s=1;s<=k;s++)D.push([ax+(bx-ax)*s/k,ay+(by-ay)*s/k])}
  const acc=[0];for(let i=1;i<D.length;i++)acc.push(acc[i-1]+Math.hypot(D[i][0]-D[i-1][0],D[i][1]-D[i-1][1]));
  const L=acc[acc.length-1];if(L<240)return D.map(p=>[Math.round(p[0]),Math.round(p[1])]);
  const waves=Math.max(1,Math.round(L/420)),amp=Math.min(18,L/22);
  return D.map((p,i)=>{const a=D[Math.max(0,i-1)],b=D[Math.min(D.length-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],dl=Math.hypot(dx,dy)||1,s=acc[i]/L,w=amp*Math.sin(Math.PI*s)*Math.sin(2*Math.PI*waves*s);return [Math.round(p[0]-dy/dl*w),Math.round(p[1]+dx/dl*w)]});
}""")
R("  const A=N[a],B=N[b];const poly=[[A.x,A.y],...pts.map(([x,y])=>[sx(x),y]),[B.x,B.y]];",
  "  const A=N[a],B=N[b];let poly=[[A.x,A.y],...pts.map(([x,y])=>[sx(x),y]),[B.x,B.y]];if(!fly)poly=softRoad(poly);")
R("  (fly?FLY:ROADS).push(seq.map(id=>[N[id].x,N[id].y]));", "  if(fly)FLY.push(seq.map(id=>[N[id].x,N[id].y]));else ROADS.push(poly);")

# ---- La vitrine à macarons : le jeu au stylet, chacun son tour
R("gobelets:{n:'Ramasse les gobelets',i:'🥤',d:'Chacun son tour, 20 secondes au stylet : ramassez les gobelets blancs, évitez les rouges et les bouteilles (génépi, Ricard, Jack). Ça accélère sur la fin !'}",
  "gobelets:{n:'La vitrine à macarons',i:'🧁',d:'Chacun son tour, 20 secondes au stylet : attrapez les macarons (+1), évitez les macarons brûlés (−1) et les cœurs brisés (−2). Ça accélère sur la fin !'}")
R("if(!['reflexe','aspi','shifumi','chrono','corde','dessin','theme','interdit','defi'].includes(k))delete MG[k]",
  "if(!['reflexe','aspi','shifumi','chrono','corde','dessin','theme','interdit','defi','gobelets'].includes(k))delete MG[k]")
R("const DUEL_GAMES=['reflexe','shifumi','corde','chrono','aspi'];", "const DUEL_GAMES=['reflexe','shifumi','corde','chrono','aspi','gobelets'];")
R("const stage=mgOpen('Ramasse les gobelets','🥤',true);", "const stage=mgOpen('La vitrine à macarons','🧁',true);")
R("<div class=\"hint\">${secs} secondes. Touche les gobelets blancs (+1). Évite les gobelets <b style=\"color:var(--bad)\">rouges</b> (−1) et les bouteilles d'alcool : génépi, Ricard, Jack (−2). Ça accélère sur la fin !</div>",
  "<div class=\"hint\">${secs} secondes. Touche les macarons (+1). Évite les macarons <b style=\"color:var(--bad)\">brûlés</b> (−1) et les cœurs brisés 💔 (−2). Ça accélère sur la fin !</div>")
R("el.innerHTML=kind==='bottle'?pick(BOTTLES):kind==='red'?CUP_RED:CUP;", "el.innerHTML=kind==='bottle'?'<span class=\"gbreak\">💔</span>':kind==='red'?MAC_BURNT:MAC_OK;")
R("async function mgGobelets(players,secs=20){", """const MAC_OK='<img src="data:image/webp;base64,<<ASSET:macaron.webp>>" alt="" class="gmac" draggable="false">';
const MAC_BURNT='<img src="data:image/webp;base64,<<ASSET:macaron.webp>>" alt="" class="gmac burnt" draggable="false">';
async function mgGobelets(players,secs=20){""")
CSS = """
/* La vitrine à macarons */
.gmac{width:100%;height:100%;object-fit:contain;display:block;filter:drop-shadow(0 4px 4px #0007)}
.gmac.burnt{filter:brightness(.38) sepia(1) saturate(2.2) hue-rotate(-18deg) drop-shadow(0 4px 4px #0007)}
.gbreak{display:grid;place-items:center;width:100%;height:100%;font-size:58px;line-height:1;pointer-events:none;filter:drop-shadow(0 4px 4px #0007)}
"""
i = S.index('</style>'); S = S[:i] + CSS + S[i:]

# ---- Défis chauds : on peut toujours passer sans pénalité, et le chrono finit par un STOP bien visible
R("B.push(jk>0?['joker',`🃏 Joker (il t'en reste ${jk})`,'']:['no',`🙈 Je refuse · −5 ${DUCK}`,'']);",
  "B.push(card.c?['pass','Pas cette fois · sans pénalité','']:jk>0?['joker',`🃏 Joker (il t'en reste ${jk})`,'']:['no',`🙈 Je refuse · −5 ${DUCK}`,'']);")
R("b.innerHTML='⏱ Terminé !';SFX.fanfare();", "b.innerHTML='✋ STOP !';b.classList.add('stop');[880,660,880].forEach((f,i)=>tone(f,.18,'square',.08,i*.22));")
i = S.index('</style>'); S = S[:i] + ".cqbtns .btn.stop{background:#e23b4e;color:#fff;font-size:clamp(20px,3.6vh,28px);animation:pulse .5s 4}\n" + S[i:]

# ---- Une case « L'hôtel · 2011 » pour Benjamin, juste après La Motte-Servolex
R("  fournil:{label:'Le fournil · 2012',", "  hotel:{label:'L\\'hôtel · 2011',n:'Serveur à l\\'hôtel',y:'2011',e:'🛎️',who:'benjamin',d:'Benjamin commence comme serveur dans un hôtel Best Western, pendant qu\\'Anita apprend la pâtisserie en alternance.'},\n  fournil:{label:'Le fournil · 2012',")
R("['blue','souvenir:fournil','objet','red','coquin','blue']", "['blue','souvenir:hotel','objet','souvenir:fournil','red','coquin','blue']")

# ---- Le lieu en grand sur les écrans des étapes et des cases souvenir
R("const BR_VAL=10, BR_BONUS=20;", """const BR_VAL=10, BR_BONUS=20;
/* Le décor du lieu de chaque étape ou souvenir, affiché en grand avec un petit médaillon par-dessus */
const PLACE={rencontre:'lycee',motte:'motte',hotel:'hotel',fournil:'fournil',verdun:'verdun',escalier:'verdun',mariageinde:'mandap',mariagefr:'mairie',inde2020:'maisoninde',cles:'cles',luna:'maternite',prof:'moutiers',mottai:'temple',de2024:'hopital',concours:'moutiers',hopital:'hopital',fin:'arche'};
function placeIc(k,over,fb){const d=PLACE[k]&&DECO_ART[PLACE[k]];if(!d)return fb||over||'';return `<div class="plc"><img class="plcb" src="${d[0]}" alt="">${over?`<div class="plco">${over}</div>`:''}</div>`}""")
R("await info(rx(p,'bravo')||s.ico,`${esc(p.nick)} arrive à", "await info(placeIc(k,rx(p,'bravo'))||s.ico,`${esc(p.nick)} arrive à")
R("return ask({plain:true,icon:`<img src=\"${BR_ART[k][0]}\" alt=\"\" style=\"width:min(220px,48vw)\">`", "return ask({plain:true,icon:placeIc(k,`<img src=\"${BR_ART[k][0]}\" alt=\"\">`,`<img src=\"${BR_ART[k][0]}\" alt=\"\" style=\"width:min(220px,48vw)\">`)")
R("await ask({plain:true,icon:`<img src=\"${BR_ART[k][0]}\" alt=\"\" style=\"width:min(240px,46vw)\">`", "await ask({plain:true,icon:placeIc(k,`<img src=\"${BR_ART[k][0]}\" alt=\"\">`,`<img src=\"${BR_ART[k][0]}\" alt=\"\" style=\"width:min(240px,46vw)\">`)")
R("await info(rx(p,mine?'surprise':'bravo')||s.e,`${s.n} · ${s.y}`", "await info(placeIc(k,rx(p,mine?'surprise':'bravo'))||s.e,`${s.n} · ${s.y}`")
R("  const t=tyOf(n.t);\n  let extra='';", "  if(n.t.startsWith('souvenir:')&&PLACE[n.t.slice(9)]){const k=n.t.slice(9),s=SOUV[k];return ask({plain:true,icon:placeIc(k,`<span class=\"plce\">${s.e}</span>`),title:`${s.n} · ${s.y}`,color:'#ffd23f',body:`<p>${s.d} S'arrêter dessus : +3 macarons, +5 si c'est ton souvenir.</p>`,choices:[{label:'OK',value:1,cls:'primary'}]})}\n  const t=tyOf(n.t);\n  let extra='';")
i = S.index('</style>') if False else None

CSS2 = """
/* Le lieu en grand dans les fenêtres */
.plc{position:relative;display:inline-block;margin:0 auto}
.plcb{display:block;height:min(30vh,240px);max-width:min(58vw,440px);width:auto;object-fit:contain;filter:drop-shadow(0 8px 16px #0006)}
.plco{position:absolute;right:-14%;bottom:-8%;height:62%;display:flex;align-items:flex-end}
.plco img,.plco .rx{height:100%!important;width:auto!important;max-width:none;filter:drop-shadow(0 6px 12px #0007)}
.plco .plce{font-size:min(9vh,64px);line-height:1;filter:drop-shadow(0 4px 8px #0008)}
"""
i = S.index('</style>'); S = S[:i] + CSS2 + S[i:]

# ---- Décors de 2011-2012 alignés sous leurs cases (maison, hôtel, fournil)
R("['hotel',450,1185,200,0]", "['hotel',865,1190,185,0]")
R("['motte',700,1190,180,0]", "['motte',615,1190,175,0]")
R("['fournil',945,1190,180,0]", "['fournil',1090,1190,170,0]")

open(os.path.join(BASE, 'src/game_nh10.html'), 'w', encoding='utf-8').write(S)
print('patch10 ok')
