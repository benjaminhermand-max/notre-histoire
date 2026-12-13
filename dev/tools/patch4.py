# Notre Histoire, partie 4 : réactions des joueurs, vrais macarons, polaroïds illustrés, Luna, Benita, image finale.
import re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh3.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)
A = lambda n: f"'data:image/webp;base64,<<ASSET:{n}.webp>>'"

K = ['tablette','roue','dessin','trophee','chut','boxe','casque','loupe','oups','surprise','bravo']
react = '{' + ','.join(f"{pid}:{{" + ','.join(f"{k}:{A(f'rx_{w}_{k}')}" for k in K) + '}' for pid, w in (('anita','a'),('benjamin','b'))) + '}'
xart = '{' + ','.join(f"{k}:{A(n)}" for k, n in [('luna_today','luna_today'),('luna_bebe','luna_bebe'),('luna_mottai','luna_mottai'),('benita_nuage','benita_nuage'),('benita_salut','benita_salut'),('pile','macarons_pile'),('final','final')]) + '}'
S = re.sub(r'^(const ART=.*?)$', lambda m: m.group(1) + f"""
/* Réactions des joueurs (stickers) et illustrations */
const REACT={react};
const XART={xart};
const rx=(p,k,h=200)=>{{const s=p&&REACT[p.id]&&REACT[p.id][k];return s?`<img class="rx" src="${{s}}" alt="" style="height:min(${{h}}px,30vh)">`:''}};
const rx2=(a,b,k,h=170)=>(a&&b)?`<span class="rx2">${{rx(a,k,h)}}${{rx(b,k,h)}}</span>`:'';
const MG_RX={{dessin:'dessin',theme:'loupe',interdit:'chut',reflexe:'boxe',corde:'boxe',chrono:'tablette',aspi:'boxe',shifumi:'boxe',defi:'bravo'}};""", S, count=1, flags=re.M)

# Le vrai macaron
R('const DUCK=`<img class="duck" src="${MAC}" alt="macarons">`;', "const DUCK=`<img class=\"duck\" src=\"data:image/webp;base64,<<ASSET:macaron.webp>>\" alt=\"macarons\">`;")

# Réactions aux moments clés
R("case 'blue':await info(DUCK,'Case bleue',", "case 'blue':await info(rx(p,'bravo')||DUCK,'Case bleue',")
R("else{await info('💸','Case rouge',", "else{await info(rx(p,'oups')||'💸','Case rouge',")
R("await info('✈️','Turbulences !',", "await info(rx(p,'oups')||'✈️','Turbulences !',")
R("await ask({icon:c.i,title:c.t,body:c.x,color:'#8b4dff',", "await ask({icon:rx(p,'loupe')||c.i,title:`${c.i} ${c.t}`,body:c.x,color:'#8b4dff',")
R("async function wheel(p){\n  const opp=others(p);", "async function wheel(p){\n  const opp=others(p);\n  await info(rx(p,'roue')||'🎡','Roue de la fortune',`${esc(p.nick)} fait tourner la roue…`,p.color);")
R("await info(MG[game].i,`Duel : ${MG[game].n}`,", "await info(rx2(p,opp,'boxe')||MG[game].i,`Duel : ${MG[game].n}`,")
R("await info('🏆',`${esc(w.nick)} gagne le duel !`,", "await info(rx(w,'trophee')||'🏆',`${esc(w.nick)} gagne le duel !`,")
R("await info('⚔️','Même case !',", "await info(rx2(p,opp,'boxe')||'⚔️','Même case !',")
R("await info('⏳',`${esc(p.nick)} attend ${esc(o.nick)}`,", "await info(rx(p,'tablette')||'⏳',`${esc(p.nick)} attend ${esc(o.nick)}`,")
R("await info(s.ico,`${esc(p.nick)} arrive à « ${esc(s.name)} »`,", "await info(rx(p,'bravo')||s.ico,`${esc(p.nick)} arrive à « ${esc(s.name)} »`,")
R("await info(m.i,`Défi de l'étape : ${m.n}`,", "await info(rx2(pl[0],pl[1],'boxe')||m.i,`Défi de l'étape : ${m.n}`,")
R("await info(s.e,`${s.n} · ${s.y}`,", "await info(rx(p,mine?'surprise':'bravo')||s.e,`${s.n} · ${s.y}`,")
R("await ask({icon:'🏁',title:'Résultats',color:'#13a58e',body:rows.map", "await ask({icon:(rows[0]&&rows[0].s>0&&!(rows[1]&&rows[1].s===rows[0].s))?rx(rows[0].p,'trophee'):`<img src=\"${XART.pile}\" alt=\"\" style=\"height:min(160px,26vh)\">`,title:'Résultats',color:'#13a58e',body:rows.map")
R("await ask({icon:m.i,title:m.n,body:`<p>Mini-jeu de fin de tour.</p>", "await ask({icon:rx2(S.players[0],S.players[1],MG_RX[g]||'boxe')||m.i,title:`${m.i} ${m.n}`,body:`<p>Mini-jeu de fin de tour.</p>")
R("""${k===0?'<div class="pcrown">👑</div>':''}${fullOf(r.p)?`<img class="pimg" src="${fullOf(r.p)}" alt="">`:avatarHTML(r.p,110)}""", "${podImg(r.p,k)}")
R("async function finale(){", """function podImg(p,k){if(k===0&&REACT[p.id])return `<img class="pimg" src="${REACT[p.id].trophee}" alt="">`;const f=fullOf(p);return (k===0?'<div class="pcrown">👑</div>':'')+(f?`<img class="pimg" src="${f}" alt="">`:avatarHTML(p,110))}
async function finalScene(){
  const w=document.createElement('div');w.id='finscene';
  w.innerHTML=`<img src="${XART.final}" alt=""><div class="fnt"><b>Et la suite…</b><button class="btn primary" id="fnok">Voir le classement 🏆</button></div>`;
  document.body.appendChild(w);SFX.fanfare();setTimeout(SFX.fanfare,700);
  await new Promise(r=>$('#fnok').onclick=r);w.classList.add('out');await sleep(500);w.remove();
}
async function finale(){""")
R("const others=S.players.filter(x=>x!==p),f=fullOf(p);", "const others=S.players.filter(x=>x!==p),f=(REACT[p.id]&&REACT[p.id].trophee)||fullOf(p);")
R("if(s.end){S.over=true;", "if(s.end){await finalScene();S.over=true;")
R("""<p class="tag">Merci pour ces 16 ans d'histoire.""", """<p class="tag"><img src="${XART.luna_today}" alt="" style="height:110px;vertical-align:middle;margin-right:10px">Merci pour ces 16 ans d'histoire.""")
R("await ask({icon:'💞',title:'Bienvenue dans Notre Histoire !'", "await ask({icon:`<img src=\"${XART.pile}\" alt=\"\" style=\"height:min(170px,26vh)\">`,title:'Bienvenue dans Notre Histoire !'")

# Benita : les vraies images
R('<div class="bnin"><div class="bnsky"><span class="bncl">☁️</span><span class="bnel">🐘</span></div>', '<div class="bnin"><div class="bnsky"><img class="bncl" src="${XART.benita_nuage}" alt=""><img class="bnel" src="${XART.benita_salut}" alt=""></div>')
R('<span class="bcl">☁️</span><span class="bel">🐘</span></div>', '<img src="${XART.benita_nuage}" alt=""></div>')
R(",['🐘',2930,180,80]", "")

# Polaroïds illustrés avec vos tenues (en attendant les vraies photos)
R("\ntitleScreen();\nif('serviceWorker'", r"""
/* Polaroïds : chaque souvenir montre vos tenues de l'époque, en attendant les vraies photos */
const POLA={rencontre:['a_lycee','b_lycee'],motte:['a_patiss','b_hotel'],verdun:['a_robe','b_base'],mariageinde:['a_sari','b_sherwani'],mariagefr:['a_mariee','b_costume'],inde2020:['a_voyage','b_voyage'],cles:['a_cles','b_cles'],benita:['x:benita_nuage'],luna:['x:luna_bebe'],mottai:['a_mottai','x:luna_mottai','b_kurta'],fin:['x:final']};
function loadImg(src){return new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=src})}
function rrect(x,a,b,w,h,r){x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath()}
async function buildPolaroids(){
  for(const [k,list] of Object.entries(POLA)){try{
    const s=SC[k];const imgs=(await Promise.all(list.map(n=>loadImg(n.startsWith('x:')?XART[n.slice(2)]:OART[n].full)))).filter(Boolean);if(!imgs.length)continue;
    const W=440,H=520,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');
    x.fillStyle='rgba(0,0,0,.25)';rrect(x,16,20,416,492,12);x.fill();
    x.fillStyle='#fffdf6';rrect(x,8,8,416,492,12);x.fill();x.lineWidth=6;x.strokeStyle='#2a2340';x.stroke();
    const px=36,py=36,pw=360,ph=340;x.fillStyle=s.color;x.fillRect(px,py,pw,ph);
    x.save();x.beginPath();x.rect(px,py,pw,ph);x.clip();
    if(list[0]==='x:final'){const im=imgs[0],sc=Math.max(pw/im.width,ph/im.height);x.drawImage(im,px+(pw-im.width*sc)/2,py+(ph-im.height*sc)/2,im.width*sc,im.height*sc)}
    else{const n=imgs.length,slot=pw/n;imgs.forEach((im,i)=>{const sc=Math.min((slot*1.2)/im.width,(ph-16)/im.height),w=im.width*sc,h=im.height*sc;x.drawImage(im,px+slot*i+(slot-w)/2,py+ph-h-6,w,h)})}
    x.restore();
    x.fillStyle='#2a2340';x.textAlign='center';x.font=`700 ${s.name.length>14?32:40}px Rubik,Arial,sans-serif`;x.fillText(s.name,W/2,430);
    x.fillStyle='#6b6385';x.font='34px Rubik,Arial,sans-serif';x.fillText(s.year,W/2,476);
    const blob=await new Promise(r=>c.toBlob(r,'image/png'));if(blob)BR_ART[k]=[URL.createObjectURL(blob),[W,H]];
  }catch(e){}}
  try{if(S&&S.players&&S.players.length)renderHUD()}catch(e){}
}
buildPolaroids();
titleScreen();
if('serviceWorker'""")

# Styles
R("</style>", r""".rx{height:min(200px,30vh);width:auto;display:inline-block;filter:drop-shadow(0 6px 14px rgba(0,0,0,.45));animation:rxpop .5s cubic-bezier(.3,1.5,.5,1)}
@keyframes rxpop{from{transform:scale(.3) rotate(-10deg);opacity:0}}
.rx2{display:inline-flex;gap:22px;align-items:flex-end}
.bnsky{height:300px}
.bnsky img{position:absolute;left:50%;transform:translateX(-50%);height:260px;font-size:0}
.bnel{animation:bnup2 2.8s ease .3s both}
.bncl{top:30px;opacity:0;animation:bnshow 1.4s ease 2.7s forwards}
@keyframes bnup2{0%{top:280px;opacity:0}25%{opacity:1}80%{top:30px;opacity:1}100%{top:30px;opacity:0}}
.bcloud{height:auto}
.bcloud img{width:200px;display:block}
#finscene{position:fixed;inset:0;z-index:85;background:#000;overflow:hidden}
#finscene>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:fnzoom 9s ease forwards}
#finscene.out{opacity:0;transition:opacity .5s}
@keyframes fnzoom{from{transform:scale(1.1)}to{transform:scale(1)}}
.fnt{position:absolute;bottom:6%;left:0;right:0;text-align:center}
.fnt b{display:block;font-family:var(--display);font-size:clamp(40px,7vw,90px);color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.7);margin-bottom:14px}
</style>""")

open(os.path.join(BASE, 'src/game_nh4.html'), 'w', encoding='utf-8').write(S)
print('partie 4 OK')
