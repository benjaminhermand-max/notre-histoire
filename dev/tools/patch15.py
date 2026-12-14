# Notre Histoire, partie 15 (v1.5, v1.5.1) : la roue de la fortune se joue à deux (un seul tour de roue),
# avec des gages en plus en mode à deux, et la dernière ligne droite passe en cases 💋.
# Les textes des gages sont dans le contenu chiffré (assets/defis.b64), jamais en clair ici.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh14.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# ---- Plateau : la dernière ligne droite (en haut), l'aéroport d'arrivée et la case bleue deviennent des cases 💋
R("  fa6:[2070,170,'blue','Aéroport'],", "  fa6:[2070,170,'coquin','Aéroport'],")
R("['souvenir:de2024','blue','souvenir:concours','coquin','souvenir:hopital','mystere']",
  "['souvenir:de2024','coquin','souvenir:concours','coquin','souvenir:hopital','mystere']")

# Nombre de cases 💋 calculé (Extras)
R("const COQ={on:false,d:null};",
  "const COQ={on:false,d:null};\nconst NCOQ=()=>CHAINS.reduce((a,c)=>a+c[3].filter(x=>x==='coquin').length,0)+Object.values(K).filter(k=>k[2]==='coquin').length;")
R("✅ Activé sur cette tablette : 9 cases 💋 et les cartes du soir.",
  "✅ Activé sur cette tablette : ${NCOQ()} cases 💋${COQ.d.w?', les gages de la roue':''} et les cartes du soir.")

# ---- Roue de la fortune : à deux joueurs
R("d:'La roue tourne deux fois : elle choisit un de tes adversaires, puis ce qui se passe avec lui (voler un souvenir ou des macarons, échanger, donner…).'",
  "d:'La roue tourne et décide de ce qui se passe entre vous deux : voler ou donner des macarons, un souvenir, ou échanger tous vos macarons.'")
R("  if(t==='coquin'&&!COQ.on)t='blue';",
  "  if(t==='coquin'&&!COQ.on)t='blue';\n  if(t==='roue'&&COQ.on&&COQ.d.wd)return{...TY.roue,d:TY.roue.d+' '+COQ.d.wd};")

# Libellés courts et lisibles sur la roue (h), texte du résultat (r)
R("{t:'Vole un souvenir',c:'#ff4fd8',f:", "{t:'Vole un souvenir',h:'Vole 1 📸',c:'#c77dff',r:'Vole un souvenir à {t}',f:")
R("{t:'Vole 5 macarons',c:'#ffd23f',f:", "{t:'Vole 5 macarons',h:'Vole 5 '+DUCK,c:'#ffd23f',r:'Vole 5 macarons à {t}',f:")
R("{t:'Donne 5 macarons',c:'#e23b4e',f:", "{t:'Donne 5 macarons',h:'Donne 5 '+DUCK,c:'#9fb0cc',r:'Donne 5 macarons à {t}',f:")
R("{t:'Vole 10 macarons',c:'#ff9a3c',f:", "{t:'Vole 10 macarons',h:'Vole 10 '+DUCK,c:'#ff9a3c',r:'Vole 10 macarons à {t}',f:")
R("{t:'Échange les macarons',c:'#7fe8ff',f:", "{t:'Échange les macarons',h:'Échange '+DUCK,c:'#7fe8ff',r:'Échange tous les macarons avec {t}',f:")
R("{t:'Donne un souvenir',c:'#39414f',f:", "{t:'Donne un souvenir',h:'Donne 1 📸',c:'#4a5266',lt:1,r:'Donne un souvenir à {t}',f:")

# spinWheel : libellé HTML, texte clair sur les parts sombres, phrase de résultat
R("${segs.map((w,i)=>`<span style=\"transform:rotate(${i*seg+seg/2}deg)\"><i>${w.t}</i></span>`).join('')}",
  "${segs.map((w,i)=>`<span${w.lt?' class=\"lt\"':''} style=\"transform:rotate(${i*seg+seg/2}deg)\"><i>${w.h||w.t}</i></span>`).join('')}")
R("$('#wht').textContent=segs[k].t+' !';", "$('#wht').textContent=(segs[k].r||segs[k].t)+' !';")

# Un seul tour de roue, face à l'autre joueur ; en mode à deux, 4 gages parmi 10 parts
R("""async function wheel(p){
  const opp=others(p);
  await info(rx(p,'roue')||'🎡','Roue de la fortune',`${esc(p.nick)} fait tourner la roue…`,p.color);
  const i=opp.length>1?await spinWheel(opp.map(o=>({t:o.nick,c:o.color})),'Roue de la fortune · 1 / 2 : qui est visé ?'):0;
  const t=opp[i];
  const j=await spinWheel(WHEEL.map(w=>({t:w.t.replace('Il ',t.nick+' '),c:w.c})),`2 / 2 : que se passe-t-il avec ${esc(t.nick)} ?`);
  await WHEEL[j].f(p,t);
}""", """/* Gages de la roue (mode à deux) : les textes viennent du contenu chiffré */
function wheelGages(p){
  if(!COQ.on||!COQ.d||!COQ.d.w)return [];
  const lv=coqLevel(p.pos)>=3?'2':'1',L=COQ.d.w[lv]||[];if(L.length<4)return [];
  S.coq=S.coq||{used:[],kama:[]};
  const used=S.coq.wu||[],seen=(load('nh-seen-w'+lv)||[]).filter(i=>i<L.length);
  let idx=L.map((g,i)=>i).filter(i=>!used.includes(lv+'-'+i));if(idx.length<4)idx=L.map((g,i)=>i);
  const rk=i=>seen.indexOf(i);
  return shuffle(idx).sort((a,b)=>rk(a)-rk(b)).slice(0,4).map(i=>({...L[i],i,lv}));
}
function wheelSeen(g){
  S.coq=S.coq||{used:[],kama:[]};S.coq.wu=[...(S.coq.wu||[]),g.lv+'-'+g.i];
  const k='nh-seen-w'+g.lv;store(k,[...(load(k)||[]).filter(x=>x!==g.i),g.i].slice(-COQ.d.w[g.lv].length));
}
async function coqGage(p,g){
  const o=others(p)[0];
  const he=o.id==='anita'?'elle':'il',him=o.id==='anita'?'elle':'lui';
  const fill=s=>esc(s).replace(/\\{moi\\}/g,`<b style="color:${p.color}">${esc(p.nick)}</b>`).replace(/\\{toi\\}/g,`<b style="color:${o.color}">${esc(o.nick)}</b>`).replace(/\\{il\\}/g,he).replace(/\\{lui\\}/g,him);
  const rxs=REACT[p.id]&&REACT[p.id].chut,el=$('#coq');
  el.innerHTML=`<div class="cqbg"></div><div class="cqwrap">
    <div class="cqcard flip" id="cqGage"><div class="cqin">
      <div class="cqface cqback"><img src="${CARD_BACK}" alt=""></div>
      <div class="cqface cqfront roueg"><div class="cqemo">🌶️</div><div class="cqbadge">🎡 Gage de la roue</div><h3>${esc(g.n)}</h3><p>${fill(g.t)}</p></div>
    </div></div>
    <div class="cqside"><div class="cqwho" style="color:${p.color}">Gage de la roue<br><span>${g.b?'pour vous deux':'pour '+esc(p.nick)}</span></div>${rxs?`<img class="cqrx" src="${rxs}" alt="">`:''}<div class="cqbtns" id="cqBtns"></div></div>
  </div>`;
  el.hidden=false;[392,494,587].forEach((f,i)=>tone(f,.12,'sine',.07,i*.09));
  const B=[];
  if(g.s)B.push(['timer',`⏱ Lancer le chrono (${g.s>=60?g.s/60+' min':g.s+' s'})`,'']);
  B.push(['ok',`✅ Gage relevé · +3 ${DUCK}${g.b?' chacun':''}`,'primary']);
  B.push(['pass','Pas cette fois · sans pénalité','']);
  const res=await new Promise(r=>{const b=$('#cqBtns');b.innerHTML=B.map(([v,l,c])=>`<button class="btn ${c}" data-v="${v}">${l}</button>`).join('');
    b.onclick=e=>{const x=e.target.closest('button');if(!x)return;if(x.dataset.v==='timer'){coqTimer(x,g.s);return}r(x.dataset.v)}});
  el.hidden=true;el.innerHTML='';
  if(res==='ok'){st(p,'coq');gain(p,3);if(g.b)gain(o,3)}
  else toast('Une autre fois 😉','#ff3d7f');
  renderHUD();save();
}
async function wheel(p){
  const t=others(p)[0];if(!t)return;
  const G=wheelGages(p);
  await info(rx(p,'roue')||'🎡','Roue de la fortune',`${esc(p.nick)} fait tourner la roue. Qu'est-ce qui va se passer avec ${esc(t.nick)} ?${G.length&&COQ.d.wi?' '+esc(COQ.d.wi):''}`,p.color);
  const B=WHEEL.map(w=>({...w,r:w.r.replace('{t}',t.nick)}));
  let segs=B;
  if(G.length){let bi=0,gi=0;segs=['b','g','b','b','g','b','g','b','b','g'].map(x=>{if(x==='b')return B[bi++];const g=G[gi];return {t:'🌶️ '+g.n,h:'🌶️ '+esc(g.n),c:gi++%2?'#9e0b3a':'#e0144f',lt:1,r:'🌶️ '+g.n,g}})}
  const k=await spinWheel(segs,`Que se passe-t-il avec ${esc(t.nick)} ?`);
  const s=segs[k];
  if(s.g){wheelSeen(s.g);await coqGage(p,s.g)}
  else await s.f(p,t);
}""")

# Mode testeur : un bouton pour voir un gage de la roue
R("btn('coq|k','🔥 Carte du soir')+btn('coq|prog','Programme du soir')",
  "btn('coq|k','🔥 Carte du soir')+btn('coq|w','🎡 Gage de la roue')+btn('coq|prog','Programme du soir')")
R("if(k==='coq'){if(v==='prog')await coqProgramme();else await coqDefi(P,v==='k'?'k':+v);return}",
  "if(k==='coq'){if(v==='prog')await coqProgramme();else if(v==='w'){const G=wheelGages(P);if(G.length){const g=pick(G);wheelSeen(g);await coqGage(P,g)}}else await coqDefi(P,v==='k'?'k':+v);return}")

# ---- v1.5.1 : une carte du mode à deux reste valable jusqu'à la fin de la partie, avec un rappel automatique
R("if(res==='ok'){st(p,'coq');gain(p,3)}", "if(res==='ok'){st(p,'coq');gain(p,3);if(card.d1)S.coq.d1=card.d1}")
R("  await sleep(1000);d.hidden=true;\n  const six=0;", "  await sleep(1000);d.hidden=true;\n  if(COQ.on&&S.coq&&S.coq.d1&&vals.includes(1))await info('🎲','Règle coquine',esc(S.coq.d1).replace(/\\{moi\\}/g,`<b style=\"color:${p.color}\">${esc(p.nick)}</b>`),'#ff3d7f');\n  const six=0;")

# ---- Styles : roue plus grande, libellés plus lisibles, carte de gage
R("</style>", """/* v1.5 : roue à deux */
.whl{width:min(500px,80vmin)}
.whd span i{top:7%;font-size:clamp(9px,2.15vmin,17px)}
.whd span i .duck{width:1.15em;height:1.15em;vertical-align:middle;margin-top:.08em}
.whd span.lt i{color:#fff;text-shadow:0 1px 0 rgba(0,0,0,.6),0 0 6px rgba(0,0,0,.45)}
@media (orientation:portrait){.whl{width:min(500px,94vmin)}.whd span i{font-size:clamp(9px,2.5vmin,17px)}}
.cqfront.roueg{background:linear-gradient(160deg,#fff4ef,#ffd5d9);border-color:#e0144f}
.cqfront.roueg .cqbadge{background:#e0144f}
</style>""")

open(os.path.join(BASE, 'src/game_nh15.html'), 'w', encoding='utf-8').write(S)
print('patch15 ok')
