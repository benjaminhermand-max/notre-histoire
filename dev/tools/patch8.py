# Notre Histoire, partie 8 : le mode à deux, caché derrière un code.
# Les textes ne sont jamais en clair dans le jeu : assets/defis.b64 est chiffré avec le code.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh7.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)
ENC = open(os.path.join(BASE, 'assets', 'defis.b64')).read().strip()

# ---- 9 cases 💋 (cases bleues tant que le mode à deux n'est pas activé)
R("['rencontre','motte',[[300,860],[480,905]],['blue','shop:banque','red']]", "['rencontre','motte',[[300,860],[480,905]],['blue','shop:banque','coquin']]")
R("['blue','souvenir:fournil','objet','red','lucky','blue']", "['blue','souvenir:fournil','objet','red','coquin','blue']")
R("['blue','souvenir:escalier','mystere','red','roue','blue']", "['blue','souvenir:escalier','mystere','red','roue','coquin']")
R("['mariageinde','ia1',[[2770,1220]],['mystere']]", "['mariageinde','ia1',[[2770,1220]],['coquin']]")
R("['mariagefr','fa3',[[1700,930],[1880,880]],['recharge','red']]", "['mariagefr','fa3',[[1700,930],[1880,880]],['recharge','coquin']]")
R("['fa4','cles',[[1890,640]],['blue']]", "['fa4','cles',[[1890,640]],['coquin']]")
R("['souvenir:prof','blue','roue','shop:merch','mystere','red']", "['souvenir:prof','blue','roue','shop:merch','coquin','red']")
R("['mottai','ia3',[[2770,310]],['blue']]", "['mottai','ia3',[[2770,310]],['coquin']]")
R("['souvenir:de2024','blue','souvenir:concours','lucky','souvenir:hopital','mystere']", "['souvenir:de2024','blue','souvenir:concours','coquin','souvenir:hopital','mystere']")

R("  avion:{f:'#39a7d6',i:'✈️',n:'En vol',", "  coquin:{f:'#ff3d7f',i:'💋',n:'Défi coquin',d:'Tire une carte défi. Relevé : +3 macarons. Chacun a un joker, ensuite refuser coûte 5 macarons. La température monte avec les années…'},\n  avion:{f:'#39a7d6',i:'✈️',n:'En vol',")
R("function tyOf(t){\n", "function tyOf(t){\n  if(t==='coquin'&&!COQ.on)t='blue';\n")
R("async function land(p){\n  const n=N[p.pos];const t=n.t;", "async function land(p){\n  const n=N[p.pos];const t=(n.t==='coquin'&&!COQ.on)?'blue':n.t;")
R("    case 'roue':await wheel(p);break;", "    case 'coquin':await coqDefi(p);break;\n    case 'roue':await wheel(p);break;")

# ---- Le moteur des défis
JS = r"""
/* ---------- Mode à deux (débloqué par un code) ---------- */
const COQ_ENC='@@ENC@@';
const COQ={on:false,d:null};
const CARD_BACK='data:image/webp;base64,<<ASSET:carte_dos.webp>>';
function coqKey(code){let h=2166136261>>>0;for(const c of 'nh-coquin:'+code){h^=c.charCodeAt(0);h=Math.imul(h,16777619)>>>0}return h}
function coqStream(seed){let a=seed>>>0;return()=>{a=(a+0x6D2B79F5)>>>0;let t=a;t=Math.imul(t^(t>>>15),t|1);t^=t+Math.imul(t^(t>>>7),t|61);return((t^(t>>>14))>>>0)&255}}
function coqOpen(code){try{const bin=atob(COQ_ENC),r=coqStream(coqKey(String(code))),u=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)u[i]=bin.charCodeAt(i)^r();const d=JSON.parse(new TextDecoder().decode(u));return d&&d.ok==='NH'?d:null}catch(e){return null}}
(function(){const c=load('nh-duo');if(c){const d=coqOpen(c);if(d){COQ.d=d;COQ.on=true}}})();
let KIMG=load('nh-kimg')||{};
function loadFit(file,max=640){return new Promise(res=>{const fr=new FileReader();fr.onload=()=>{const im=new Image();im.onload=()=>{const k=Math.min(1,max/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.round(im.width*k);c.height=Math.round(im.height*k);c.getContext('2d').drawImage(im,0,0,c.width,c.height);res(c.toDataURL('image/jpeg',.82))};im.onerror=()=>res(null);im.src=fr.result};fr.readAsDataURL(file)})}
const COQ_LV=[,'🌶️ Doux','🌶️🌶️ Coquin','🌶️🌶️🌶️ Très coquin'];
function coqLevel(id){const y=+yearAt(id)||2010;return y>=2022?3:y>=2017?2:1}
function coqTimer(b,s){if(b.dataset.run)return;b.dataset.run=1;let t=s;const f=()=>{if(!document.body.contains(b))return;if(t<=0){b.innerHTML='⏱ Terminé !';SFX.fanfare();return}b.innerHTML=`⏱ ${t>=60?Math.floor(t/60)+' min '+String(t%60).padStart(2,'0'):t} s`;t--;setTimeout(f,1000)};f()}
async function coqDefi(p){
  if(!COQ.on)return;
  const o=others(p)[0],lv=coqLevel(p.pos);S.coq=S.coq||{used:[],kama:[]};
  let card=null,kama=false;
  if(lv===3&&Math.random()<.4){const left=COQ.d.k.map((c,i)=>i).filter(i=>!S.coq.used.includes('k'+i));if(left.length){const i=pick(left);S.coq.used.push('k'+i);card={...COQ.d.k[i],i};kama=true}}
  if(!card){const L=COQ.d.l[lv];let left=L.map((c,i)=>i).filter(i=>!S.coq.used.includes(lv+'-'+i));if(!left.length){S.coq.used=S.coq.used.filter(k=>!k.startsWith(lv+'-'));left=L.map((c,i)=>i)}const i=pick(left);S.coq.used.push(lv+'-'+i);card=L[i]}
  const he=o.id==='anita'?'elle':'il',him=o.id==='anita'?'elle':'lui';
  const fill=s=>esc(s).replace(/\{moi\}/g,`<b style="color:${p.color}">${esc(p.nick)}</b>`).replace(/\{toi\}/g,`<b style="color:${o.color}">${esc(o.nick)}</b>`).replace(/\{il\}/g,he).replace(/\{lui\}/g,him);
  const rxs=REACT[p.id]&&REACT[p.id].chut;
  const el=$('#coq');
  el.innerHTML=`<div class="cqbg"></div><div class="cqwrap">
    <div class="cqcard" id="cqCard"><div class="cqin">
      <div class="cqface cqback"><img src="${CARD_BACK}" alt=""><span class="cqtap">Touche la carte</span></div>
      <div class="cqface cqfront${kama?' kama':''}${kama&&KIMG[card.i]?' wimg':''}"><div class="cqemo">${kama?'🔥':'💋'}</div><div class="cqbadge">${kama?esc(COQ.d.kb):COQ_LV[lv]}</div>${kama&&KIMG[card.i]?`<img class="cqkimg" src="${KIMG[card.i]}" alt="">`:''}${kama?`<h3>${esc(card.n)}</h3>`:''}<p>${fill(card.t)}</p>${kama?'<small>À garder pour ce soir 🤫</small>':''}</div>
    </div></div>
    <div class="cqside"><div class="cqwho" style="color:${p.color}">${kama?'Une carte pour ce soir':'Défi coquin'}<br><span>pour ${esc(p.nick)}</span></div>${rxs?`<img class="cqrx" src="${rxs}" alt="">`:''}<div class="cqbtns" id="cqBtns"></div></div>
  </div>`;
  el.hidden=false;SFX.fanfare();
  await new Promise(r=>{$('#cqCard').onclick=()=>r()});
  $('#cqCard').classList.add('flip');[392,494,587].forEach((f,i)=>tone(f,.12,'sine',.07,i*.09));
  await sleep(750);
  const jk=p.joker===undefined?1:p.joker,B=[];
  if(card.s)B.push(['timer',`⏱ Lancer le chrono (${card.s>=60?card.s/60+' min':card.s+' s'})`,'']);
  if(kama){B.push(['keep',`💾 Gardée pour ce soir · +3 ${DUCK}`,'primary']);B.push(['pass','Pas cette fois','']);}
  else{B.push(['ok',`✅ Défi relevé · +3 ${DUCK}`,'primary']);B.push(jk>0?['joker',`🃏 Joker (il t'en reste ${jk})`,'']:['no',`🙈 Je refuse · −5 ${DUCK}`,'']);}
  const res=await new Promise(r=>{const b=$('#cqBtns');b.innerHTML=B.map(([v,l,c])=>`<button class="btn ${c}" data-v="${v}">${l}</button>`).join('');
    b.onclick=e=>{const x=e.target.closest('button');if(!x)return;if(x.dataset.v==='timer'){coqTimer(x,card.s);return}r(x.dataset.v)}});
  el.hidden=true;el.innerHTML='';
  if(res==='ok'){st(p,'coq');gain(p,3)}
  else if(res==='keep'){S.coq.kama.push({n:card.n,t:card.t,i:card.i});toast(`🔥 ${esc(card.n)} : gardée pour ce soir`,'#ff3d7f');gain(p,3)}
  else if(res==='joker'){p.joker=jk-1;toast(`🃏 ${esc(p.nick)} utilise son joker`,'#ff3d7f')}
  else if(res==='no'){lose(p,5)}
  else toast('Une autre fois 😉','#ff3d7f');
  renderHUD();save();
}
async function coqProgramme(){
  if(!COQ.on||!S.coq||!S.coq.kama.length)return;
  await ask({icon:'🔥',title:'Le programme de ce soir',plain:true,color:'#ff3d7f',body:`<div class="cqprog">${S.coq.kama.map(c=>`<div>${KIMG[c.i]?`<img src="${KIMG[c.i]}" alt="">`:''}<p><b>${esc(c.n)}</b><span>${esc(c.t)}</span></p></div>`).join('')}</div>`,choices:[{label:'On a hâte 😏',value:1,cls:'primary'}]});
}
"""
JS = JS.replace('@@ENC@@', ENC)
R("/* ---------- Plateau : un parcours linéaire, de 2010 à 2026 ---------- */", JS + "\n/* ---------- Plateau : un parcours linéaire, de 2010 à 2026 ---------- */")
R('<div id="brshow" hidden></div>', '<div id="brshow" hidden></div>\n<div id="coq" hidden></div>')

CSS = """
/* Mode à deux : la carte défi */
#coq{position:fixed;inset:0;z-index:48;display:grid;place-items:center}
#coq[hidden]{display:none}
#coq .cqbg{position:absolute;inset:0;background:radial-gradient(circle at 45% 45%,#7a1440f0,#1c0512f8)}
#coq .cqwrap{position:relative;display:flex;align-items:center;gap:min(40px,4vw);padding:2vh 3vw;animation:pop .35s}
.cqcard{height:min(80vh,540px);aspect-ratio:363/520;perspective:1500px;cursor:pointer}
.cqin{position:relative;width:100%;height:100%;transition:transform .75s cubic-bezier(.3,1.25,.5,1);transform-style:preserve-3d}
.cqcard.flip{cursor:default}
.cqcard.flip .cqin{transform:rotateY(180deg)}
.cqface{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px #000a}
.cqback img{width:100%;height:100%;object-fit:cover;display:block}
.cqtap{position:absolute;left:50%;transform:translateX(-50%);bottom:5%;white-space:nowrap;padding:5px 16px;border-radius:99px;background:#ff3d7f;color:#fff;font-family:var(--display);font-size:clamp(16px,2.8vh,22px);text-shadow:0 2px 6px #000;animation:pulse 1.4s infinite}
.cqfront{transform:rotateY(180deg);background:linear-gradient(160deg,#fff8f3,#ffe1ec);border:5px solid #ff6f9f;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2vh;padding:6% 8%;text-align:center;color:#3a1022}
.cqfront.kama{background:linear-gradient(160deg,#2c0a1c,#661237);color:#ffeef4;border-color:#ff3d7f}
.cqemo{font-size:clamp(40px,9vh,70px);line-height:1}
.cqbadge{font-family:var(--display);font-size:clamp(14px,2.5vh,20px);padding:6px 14px;border-radius:99px;background:#ff3d7f;color:#fff}
.cqfront h3{margin:0;font-family:var(--display);font-size:clamp(22px,4.6vh,36px)}
.cqfront p{margin:0;font-size:clamp(17px,3.3vh,26px);line-height:1.35;font-weight:700}
.cqfront small{opacity:.85;font-size:clamp(13px,2.3vh,18px)}
.cqside{display:flex;flex-direction:column;align-items:center;gap:1.8vh;width:min(340px,36vw)}
.cqwho{font-family:var(--display);font-size:clamp(20px,3.8vh,32px);text-align:center;line-height:1.1;text-shadow:0 2px 8px #000}
.cqwho span{font-size:.75em;color:#fff}
.cqrx{height:min(30vh,220px);filter:drop-shadow(0 8px 16px #0008)}
.cqbtns{display:flex;flex-direction:column;gap:1.2vh;width:100%}
.cqbtns .btn{width:100%;font-size:clamp(15px,2.7vh,19px)}
.cqbtns .btn.primary{background:#ff3d7f;color:#fff}
.cqkimg{max-width:100%;max-height:36%;border-radius:14px;object-fit:contain;background:#0003}
.cqfront.wimg{gap:1.2vh}.cqfront.wimg .cqemo{display:none}.cqfront.wimg p{font-size:clamp(14px,2.6vh,20px)}
.kgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:8px;margin:6px 0 4px;width:100%;text-align:left}
.kgrid label{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:12px;background:#ff3d7f22;border:1px solid #ff3d7f66;font-size:14px;cursor:pointer}
.kgrid span{display:flex;flex-direction:column;gap:2px}.kgrid span b{font-size:15px}.kgrid span small{font-size:12.5px;line-height:1.3;opacity:.85}
.kgrid img,.kgrid i{width:64px;height:64px;border-radius:10px;object-fit:cover;flex:none;font-style:normal;font-size:26px;display:grid;place-items:center;background:#0003}
.cqprog{display:grid;gap:10px;text-align:left}
.cqprog div{display:flex;gap:10px;align-items:center}.cqprog div img{width:64px;height:64px;object-fit:cover;border-radius:10px;flex:none}.cqprog p{margin:0}
.cqprog>div{background:#ff3d7f22;border:1px solid #ff3d7f66;border-radius:12px;padding:8px 12px}
.cqprog b{display:block;color:#ff8fb1;font-size:1.05em}
.duoin{font:inherit;font-size:20px;width:8em;padding:10px 14px;border-radius:12px;border:2px solid #ff3d7f;background:#1c0512;color:#fff;letter-spacing:.3em;text-align:center}
"""
i = S.index('</style>'); S = S[:i] + CSS + S[i:]

# ---- Extras : déverrouiller / désactiver
R("      <h3>🎧 Spotify</h3>", """      <h3>🔒 Mode à deux</h3>
      ${COQ.on?`<p class="tag" style="font-size:14px">✅ Activé sur cette tablette : 9 cases 💋 et les cartes du soir.</p><p class="tag" style="font-size:14px">Touchez une carte du soir pour lui mettre une image de la tablette. Les images restent sur cette tablette.</p><div class="kgrid">${COQ.d.k.map((c,i)=>`<label>${KIMG[i]?`<img src="${KIMG[i]}" alt="">`:'<i>📷</i>'}<span><b>${esc(c.n)}</b><small>${esc(c.t)}</small></span><input type="file" accept="image/*" id="kimg${i}" hidden></label>`).join('')}</div><div class="trow">${Object.keys(KIMG).length?'<button class="filebtn" id="kimgClr">Retirer les images</button>':''}<button class="filebtn" id="duoOff">Désactiver</button></div>`:`<p class="tag" style="font-size:14px">Entrez le code pour l'activer sur cette tablette.</p><div class="trow"><input id="duoCode" class="duoin" type="password" inputmode="numeric" maxlength="8" autocomplete="off" placeholder="••••"><button class="filebtn" id="duoOk">Valider</button></div>`}
      <h3>🎧 Spotify</h3>""")
R("  on('spIn',spLogin);", """  on('duoOk',()=>{const c=(($('#duoCode')||{}).value||'').trim(),d=coqOpen(c);if(d){COQ.d=d;COQ.on=true;store('nh-duo',c);boardBuilt=false;SFX.fanfare();toast('💋 Mode à deux activé','#ff3d7f')}else{SFX.bad();toast('Code incorrect','var(--bad)')}titleScreen()});
  if(COQ.on)COQ.d.k.forEach((c,i)=>chg('kimg'+i,async e=>{const f=e.target.files[0];if(!f)return;const src=await loadFit(f);if(src){KIMG[i]=src;store('nh-kimg',KIMG)}titleScreen()}));
  on('kimgClr',()=>{KIMG={};unstore('nh-kimg');titleScreen()});
  on('duoOff',()=>{COQ.on=false;COQ.d=null;unstore('nh-duo');boardBuilt=false;titleScreen()});
  on('spIn',spLogin);""")

# ---- Règles (seulement si le mode est activé) et programme du soir en fin de partie
R("  <p><b>Même case :</b> un bisou 😘, et chacun gagne 2 macarons.</p>",
  "  <p><b>Même case :</b> un bisou 😘, et chacun gagne 2 macarons.</p>\n  ${COQ.on?COQ.d.rg:''}")
R("async function finale(){\n  S.phase='end';unstore('nh-save');", "async function finale(){\n  S.phase='end';unstore('nh-save');\n  await coqProgramme();")
R("<small>Partie en cours · tour ${saved.round}</small>", "<small>Partie en cours · ${Math.max(...(saved.players||[]).map(p=>+yearAt(p.pos)||2010))}</small>")

open(os.path.join(BASE, 'src/game_nh8.html'), 'w', encoding='utf-8').write(S)
print('patch8 ok')
