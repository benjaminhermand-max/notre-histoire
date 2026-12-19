# Notre Histoire, partie 17 (v1.7, v1.7.1) : la musique de l'accueil est « Juste pour toi » (Nèg' Marrons & Kwin).
# Spotify connecté : la chanson entière dans l'appli Spotify de la tablette. Sinon : extrait Deezer de 30 secondes
# en boucle, cherché à chaque ouverture (les liens d'extraits expirent). Aucun fichier de musique dans le dépôt.
# Un bouton sur l'accueil met la musique en pause ou la relance.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh16.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

R("try{hymn=new Audio('hymne.mp3');hymn.loop=true;hymn.volume=.6;hymn.preload='auto'}catch(e){hymn=null}",
  """/* Musique de l'accueil : « Juste pour toi » (Nèg' Marrons & Kwin), extrait Deezer de 30 s en boucle */
const HSONG={a:"Nèg' Marrons",t:'Juste pour toi',ti:'Juste pour toi',ar:"Nèg' Marrons & Kwin"};
let hsT=0,hsBusy=null,hsUser=false,hsOff=false;
const HS_URI='spotify:track:0jnn3AJRgPJLypmzAVqjqr',HS_MS=275000,HSP={playing:false,busy:false,at:0,off0:0,dev:null,fail:0,warned:0};
function hsUI(){const b=document.querySelector('#hmMus');if(!b)return;const on=!!((hymn&&!hymn.paused)||HSP.playing);b.classList.toggle('on',on);b.querySelector('b').textContent=on?'♪':'▶'}
function hsSet(a){if(hymn)hymn.pause();hymn=a;hymn.loop=true;hymn.volume=.6;hymn.preload='auto';hymn.addEventListener('play',hsUI);hymn.addEventListener('pause',hsUI);hsUI()}
function hsLoad(force){
  if(hsUser)return Promise.resolve(hymn);
  if(!force&&hymn&&Date.now()-hsT<10*60000)return Promise.resolve(hymn);
  if(hsBusy)return hsBusy;
  return hsBusy=(async()=>{try{
    const ok=x=>x&&x.preview&&norm((x.artist&&x.artist.name)||'').includes('negmarron')&&norm(x.title||'').includes('justepourtoi');
    let d=await dzSearch(`artist:"${HSONG.a}" track:"${HSONG.t}"`),b=d&&(d.data||[]).find(ok);
    if(!b){d=await dzSearch(`${HSONG.a} ${HSONG.t}`);b=d&&(d.data||[]).find(ok)}
    if(b&&!hsUser){const was=!!(hymn&&!hymn.paused),a=new Audio(b.preview);a.addEventListener('error',()=>{hsT=0});hsSet(a);hsT=Date.now();if(was)hymnMenu()}
  }catch(e){}finally{hsBusy=null}return hymn})();
}
async function hsSpPlay(restart){
  if(HSP.busy)return false;if(Date.now()<HSP.fail)return HSP.playing;HSP.busy=true;
  SP.playing=false;SP.paused=false;SP.left=0;
  try{
    const dev=await spDevice();
    if(!dev){HSP.fail=Date.now()+20000;if(Date.now()-HSP.warned>60000){HSP.warned=Date.now();toast('🎧 Ouvre l\\'appli Spotify pour entendre la chanson en entier','#1db954')}return false}
    if(RADIO.au&&!RADIO.au.paused)RADIO.au.pause();
    const pos=restart?0:HSP.off0;
    const r=await spApi('PUT','/me/player/play?device_id='+dev,{uris:[HS_URI],position_ms:pos});
    if(r.status>=200&&r.status<300){HSP.dev=dev;HSP.playing=true;HSP.at=Date.now()-pos;if(hymn&&!hymn.paused)hymn.pause();hsUI();return true}
    HSP.fail=Date.now()+15000;return false;
  }finally{HSP.busy=false}
}
function hsSpPause(){if(!HSP.playing)return;HSP.playing=false;HSP.off0=(Date.now()-HSP.at)%HS_MS;hsUI();SP.failUntil=Math.max(SP.failUntil,Date.now()+1500);spApi('PUT','/me/player/pause'+(HSP.dev?'?device_id='+HSP.dev:''))}
function hsStop(){if(hymn&&!hymn.paused)hymn.pause();hsSpPause()}
function hsDz(t){if(muted||hsOff||(t&&t.hidden))return;if(!hymn||(!hsUser&&hymn.paused&&Date.now()-hsT>10*60000)){hsLoad().then(()=>{if(hymn&&hymn.paused&&!muted&&!hsOff&&!(t&&t.hidden))hymn.play().catch(()=>{})});return}hymn.volume=.6;if(hymn.paused)hymn.play().catch(()=>{})}
async function hsPlay(restart){if(muted)return false;if(spOn()&&!hsUser&&await hsSpPlay(restart))return true;await hsLoad();if(!hymn||muted)return false;if(restart)try{hymn.currentTime=0}catch(e){}hymn.volume=.6;hymn.play().catch(()=>{});return true}
setInterval(()=>{if(!HSP.playing||HSP.busy)return;const t=document.querySelector('#title');
  if((!t||t.hidden)&&!(S&&S.phase==='end'))return hsSpPause();
  if(Date.now()-HSP.at>HS_MS-1500)hsSpPlay(true)},1500);
setTimeout(()=>hsLoad(),1200);""")
R("const hymnMenu=()=>{if(!hymn||muted)return;const t=document.querySelector('#title');if(t&&!t.hidden&&!document.querySelector('#halfvid')){hymn.volume=.6;if(hymn.paused)hymn.play().catch(()=>{})}};",
  "const hymnMenu=()=>{if(muted||hsOff)return;const t=document.querySelector('#title');if(!(t&&!t.hidden&&!document.querySelector('#halfvid')))return;if(spOn()&&!hsUser){if(HSP.playing||HSP.busy)return;hsSpPlay().then(ok=>{if(!ok)hsDz(t)});return}hsDz(t)};")

# Accueil : bouton musique en haut à gauche
R('      <button class="hmfs" id="bFs" aria-label="Plein écran">⛶</button>',
  '      <button class="hmfs" id="bFs" aria-label="Plein écran">⛶</button>\n'
  '      <button class="hmmus${hymn&&!hymn.paused?\' on\':\'\'}" id="hmMus" aria-label="Musique"><b>${hymn&&!hymn.paused?\'♪\':\'▶\'}</b><span><i>${hsUser?\'Ta musique\':HSONG.ti}</i><small>${hsUser?\'chargée sur la tablette\':HSONG.ar}</small></span></button>')
R("  on('tPlateau',()=>{",
  "  on('hmMus',()=>{if((hymn&&!hymn.paused)||HSP.playing){hsOff=true;hsStop()}else{hsOff=false;if(muted){muted=false;store('nh-muted',false)}hsPlay().then(ok=>{if(!ok)toast('🎵 Pas de connexion : la chanson n\\'a pas pu se charger','#ff7aa8')})}});\n"
  "  if(TVIEW==='main')hsLoad();\n"
  "  on('tPlateau',()=>{")

# Extras : explication et chargement d'une autre musique
R('<p class="tag" style="font-size:14px">Une musique peut jouer sur les menus. Charge-la pour cette tablette.</p>',
  '<p class="tag" style="font-size:14px">${hsUser?\'Ta musique chargée joue sur les menus, jusqu\\\'à la fermeture du jeu.\':spOn()?\'Sur les menus et à la fin de la partie : « Juste pour toi » de Nèg\\\' Marrons &amp; Kwin, en entier dans l\\\'appli Spotify de la tablette (garde-la ouverte). Si Spotify ne répond pas, c\\\'est l\\\'extrait Deezer de 30 secondes.\':\'Sur les menus et à la fin de la partie : « Juste pour toi » de Nèg\\\' Marrons &amp; Kwin. C\\\'est un extrait de 30 secondes en boucle, via Deezer : il faut internet.\'}</p>')
R("chg('hymnIn',e=>{const f=e.target.files[0];if(!f)return;if(hymn)hymn.pause();hymn=new Audio(URL.createObjectURL(f));hymn.loop=true;hymn.volume=.6;hymn.play().catch(()=>{});titleScreen()});",
  "chg('hymnIn',e=>{const f=e.target.files[0];if(!f)return;hsUser=true;hsOff=false;hsSet(new Audio(URL.createObjectURL(f)));hymn.play().catch(()=>{});titleScreen()});")
R("on('hymnBtn',()=>{if(!hymn)return;if(hymn.paused)hymn.play().catch(()=>{});else hymn.pause();titleScreen()});",
  "on('hymnBtn',()=>{if((hymn&&!hymn.paused)||HSP.playing){hsOff=true;hsStop()}else{hsOff=false;hsPlay()}setTimeout(()=>titleScreen(),150)});")

# Fin de partie : la chanson revient (lien d'extrait rafraîchi si besoin)
R("  if(hymn&&!muted){hymn.currentTime=0;hymn.volume=.6;hymn.play().catch(()=>{})}", "  if(!muted)hsPlay(true);")

# v1.7.1 : en quittant les menus, la chanson s'arrête aussi sur Spotify ; la radio reprend la main
R("  document.body.appendChild(w);if(hymn)hymn.pause();", "  document.body.appendChild(w);hsStop();")
R("async function freePlay(g){\n  if(hymn)hymn.pause();", "async function freePlay(g){\n  hsStop();")
R("async function start(fresh){\n  trapBack();\n  if(hymn)hymn.pause();", "async function start(fresh){\n  trapBack();\n  hsStop();")
R("choices:[{label:'En route !',value:1,cls:'primary'}]});\n    if(hymn)hymn.pause();", "choices:[{label:'En route !',value:1,cls:'primary'}]});\n    hsStop();")
R("if(muted&&hymn)hymn.pause();renderHUD()}", "if(muted)hsStop();renderHUD()}")
R("SP.dev=dev;SP.playing=true;SP.paused=false;SP.endAt=Date.now()+60000;", "HSP.playing=false;SP.dev=dev;SP.playing=true;SP.paused=false;SP.endAt=Date.now()+60000;")
R("SP.playing=true;SP.paused=false;SP.endAt=Date.now()+SP.left", "HSP.playing=false;SP.playing=true;SP.paused=false;SP.endAt=Date.now()+SP.left")

R("</style>", """/* v1.7 : musique de l'accueil */
.hmmus{position:absolute;top:max(14px,env(safe-area-inset-top));left:16px;z-index:3;display:flex;align-items:center;gap:9px;height:46px;padding:0 14px 0 8px;border-radius:999px;border:1.5px solid rgba(255,255,255,.3);background:rgba(20,16,50,.45);color:#fff;cursor:pointer;text-align:left;backdrop-filter:blur(4px)}
.hmmus b{flex:none;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:rgba(255,255,255,.16);font-size:15px}
.hmmus span{display:flex;flex-direction:column;line-height:1.15}
.hmmus i{font-style:normal;font-weight:700;font-size:13px;white-space:nowrap}
.hmmus small{font-size:11px;opacity:.8;white-space:nowrap}
.hmmus:not(.on){opacity:.85}
.hmmus.on b{background:#ff7aa8;animation:hmbeat 1.1s ease-in-out infinite}
@keyframes hmbeat{50%{transform:scale(1.14)}}
</style>""")

open(os.path.join(BASE, 'src/game_nh.html'), 'w', encoding='utf-8').write(S)
print('patch17 ok')
