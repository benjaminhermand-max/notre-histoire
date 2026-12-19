# Notre Histoire, partie 16 (v1.6 à v1.6.2) : pendant « Le moment propice », des photos de la cérémonie surgissent
# pour déconcentrer les joueurs. Les photos sont chiffrées (AES-256-GCM, assets/mottai.bin) ; la clé n'est
# jamais dans le dépôt : elle arrive sur la tablette par un lien à ouvrir une fois (#cle=…).
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh15.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)
def FN(name):
    i = S.index('async function %s(' % name)
    return S[i:S.index('\n}\n', i) + 3]

# ---- Photos chiffrées, déblocage par lien
R("const NCOQ=()=>", r"""const PH_ENC='<<ASSET:mottai.bin>>';
let PH_IMG=null;
const b64u8=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function phLoad(){
  if(PH_IMG)return PH_IMG;
  const k=load('nh-phk');if(!k||!(window.crypto&&crypto.subtle))return null;
  try{
    const b=b64u8(PH_ENC),kb=b64u8(k.replace(/-/g,'+').replace(/_/g,'/')+'='.repeat((4-k.length%4)%4));
    const key=await crypto.subtle.importKey('raw',kb,'AES-GCM',false,['decrypt']);
    const d=JSON.parse(new TextDecoder().decode(await crypto.subtle.decrypt({name:'AES-GCM',iv:b.slice(0,12)},key,b.slice(12))));
    if(!d||d.ok!=='NHP'||!d.p.length)return null;
    PH_IMG=d.p.map(x=>'data:image/webp;base64,'+x);PH_IMG.forEach(s=>{const i=new Image();i.src=s});
    return PH_IMG;
  }catch(e){return null}
}
(function(){const m=/[#&]cle=([A-Za-z0-9_-]{40,46})/.exec(location.hash);if(!m)return;
  store('nh-phk',m[1]);history.replaceState(null,'',location.pathname+location.search);
  setTimeout(async()=>{PH_IMG=null;const ok=await phLoad();if(!ok)unstore('nh-phk');toast(ok?'📸 Photos de la cérémonie débloquées sur cette tablette':'😕 Ce lien ne débloque pas les photos',ok?'#ff9a3c':'#e23b4e')},900)})();
function phPop(stage,PH,deck,r){
  if(!deck.length)deck.push(...shuffle(PH.map((x,i)=>i)));
  const el=document.createElement('div'),hh=Math.round(stage.clientHeight*(.62+Math.random()*.2)),d=1.7-r*.2;
  el.className='phpop';
  el.style.cssText=`left:${25+Math.random()*50}%;top:${32+Math.random()*36}%;--r:${(Math.random()*28-14).toFixed(1)}deg;--d:${d.toFixed(2)}s`;
  el.innerHTML=`<img src="${PH[deck.pop()]}" alt="" style="height:${hh}px">`;
  stage.appendChild(el);
  tone(1500,.025,'square',.035);tone(700,.05,'square',.03,.04);
  setTimeout(()=>el.remove(),(d+.2)*1000);
}
const NCOQ=()=>""")

# ---- Le moment propice : les photos surgissent après les 3 secondes visibles, de plus en plus souvent
src = FN('mgPropice'); new = src
def RS(old, rep):
    global new
    assert new.count(old) == 1, old[:80]
    new = new.replace(old, rep)
RS("const stage=mgOpen('Le moment propice','🕰️');", "const stage=mgOpen('Le moment propice','🕰️');\n  const PH=await phLoad(),phDeck=[];")
RS("Le plus proche marque le plus de points.');",
   "Le plus proche marque le plus de points.'+(PH?['<br>📸 Attention : des photos de la cérémonie vont tenter de vous déconcentrer !','<br>📸 Encore plus de photos…','<br>📸 Dernière manche : avalanche de photos !'][r]:''));")
RS("while(on&&performance.now()-t0<(T+10)*1000){const e=(performance.now()-t0)/1000;cc.textContent=e<3?e.toFixed(1):'???';await sleep(50)}",
   "let nx=t0+3300+rnd(900);const gap=[[1500,1100],[1100,900],[750,700]][r];\n    while(on&&performance.now()-t0<(T+10)*1000){const e=(performance.now()-t0)/1000;cc.textContent=e<3?e.toFixed(1):'???';if(PH&&performance.now()>=nx){phPop(stage,PH,phDeck,r);nx=performance.now()+gap[0]+rnd(gap[1])}await sleep(50)}\n    stage.querySelectorAll('.phpop').forEach(x=>x.remove());")
assert S.count(src) == 1
S = S.replace(src, new)

# ---- Extras : état des photos sur cette tablette
R("      <h3>🎧 Spotify</h3>", """      <h3>📸 Photos de la cérémonie</h3>
      <p class="tag" style="font-size:14px">${load('nh-phk')?'✅ Débloquées sur cette tablette : elles surgissent pendant « Le moment propice ».':'🔒 Pour qu\\'elles surgissent pendant « Le moment propice », ouvre une fois le lien secret sur cette tablette.'}</p>
      <h3>🎧 Spotify</h3>""")

# ---- v1.6.2 : en mode à deux, la règle de la carte devient une règle de base à partir du mariage en Inde (2018),
# annoncée juste après cette étape (textes chiffrés)
R("if(COQ.on&&S.coq&&S.coq.d1&&vals.includes(1))await info('🎲','Règle coquine',esc(S.coq.d1)", "if(COQ.on&&COQ.d.d1&&+yearAt(p.pos)>=2018&&vals.includes(1))await info('🎲','Règle coquine',esc(COQ.d.d1)")
R("  pl.forEach(p=>p.wait=null);renderHUD();save();\n}", "  if(k==='mariageinde'&&COQ.on&&COQ.d.d1i&&!(S.coq&&S.coq.d1a)){S.coq=S.coq||{used:[],kama:[]};S.coq.d1a=1;await info('🎲','Règle coquine',esc(COQ.d.d1i),'#ff3d7f')}\n  pl.forEach(p=>p.wait=null);renderHUD();save();\n}")

# ---- Styles : photo façon polaroïd qui surgit en tournant
R("</style>", """/* v1.6 : photos du moment propice */
.phpop{position:absolute;z-index:20;pointer-events:none;padding:7px 7px 20px;background:#fffdf7;border-radius:5px;box-shadow:0 14px 36px rgba(0,0,0,.6);opacity:0;transform:translate(-50%,-50%) rotate(var(--r)) scale(.2);animation:phin var(--d,1.6s) cubic-bezier(.2,1.3,.4,1) forwards}
.phpop img{display:block;width:auto;max-width:none;border-radius:2px}
@keyframes phin{0%{opacity:0;transform:translate(-50%,-50%) rotate(var(--r)) scale(.2)}14%{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1.05)}24%{transform:translate(-50%,-50%) rotate(var(--r)) scale(1)}80%{opacity:1;transform:translate(-50%,-50%) rotate(var(--r)) scale(1)}100%{opacity:0;transform:translate(-50%,-50%) rotate(calc(var(--r) * 1.5)) scale(.9)}}
</style>""")

open(os.path.join(BASE, 'src/game_nh16.html'), 'w', encoding='utf-8').write(S)
print('patch16 ok')
