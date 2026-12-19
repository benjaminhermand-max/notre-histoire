# Notre Histoire, partie 17 (v1.7) : la musique de l'accueil est « Juste pour toi » (Nèg' Marrons & Kwin).
# Extrait Deezer de 30 secondes en boucle, cherché à chaque ouverture (les liens d'extraits expirent) ;
# aucun fichier de musique dans le dépôt. Un bouton sur l'accueil met la musique en pause ou la relance.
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
function hsUI(){const b=document.querySelector('#hmMus');if(!b)return;const on=!!(hymn&&!hymn.paused);b.classList.toggle('on',on);b.querySelector('b').textContent=on?'♪':'▶'}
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
async function hsPlay(restart){await hsLoad();if(!hymn||muted)return;if(restart)try{hymn.currentTime=0}catch(e){}hymn.volume=.6;hymn.play().catch(()=>{})}
setTimeout(()=>hsLoad(),1200);""")
R("const hymnMenu=()=>{if(!hymn||muted)return;const t=document.querySelector('#title');if(t&&!t.hidden&&!document.querySelector('#halfvid')){hymn.volume=.6;if(hymn.paused)hymn.play().catch(()=>{})}};",
  "const hymnMenu=()=>{if(muted||hsOff)return;const t=document.querySelector('#title');if(t&&!t.hidden&&!document.querySelector('#halfvid')){if(!hymn||(!hsUser&&hymn.paused&&Date.now()-hsT>10*60000)){hsLoad().then(()=>{if(hymn&&hymn.paused&&!muted&&!hsOff&&!t.hidden)hymn.play().catch(()=>{})});return}hymn.volume=.6;if(hymn.paused)hymn.play().catch(()=>{})}};")

# Accueil : bouton musique en haut à gauche
R('      <button class="hmfs" id="bFs" aria-label="Plein écran">⛶</button>',
  '      <button class="hmfs" id="bFs" aria-label="Plein écran">⛶</button>\n'
  '      <button class="hmmus${hymn&&!hymn.paused?\' on\':\'\'}" id="hmMus" aria-label="Musique"><b>${hymn&&!hymn.paused?\'♪\':\'▶\'}</b><span><i>${hsUser?\'Ta musique\':HSONG.ti}</i><small>${hsUser?\'chargée sur la tablette\':HSONG.ar}</small></span></button>')
R("  on('tPlateau',()=>{",
  "  on('hmMus',()=>{if(hymn&&!hymn.paused){hsOff=true;hymn.pause()}else{hsOff=false;if(muted){muted=false;store('nh-muted',false)}hsPlay().then(()=>{if(!hymn)toast('🎵 Pas de connexion : la chanson n\\'a pas pu se charger','#ff7aa8')})}});\n"
  "  if(TVIEW==='main')hsLoad();\n"
  "  on('tPlateau',()=>{")

# Extras : explication et chargement d'une autre musique
R('<p class="tag" style="font-size:14px">Une musique peut jouer sur les menus. Charge-la pour cette tablette.</p>',
  '<p class="tag" style="font-size:14px">${hsUser?\'Ta musique chargée joue sur les menus, jusqu\\\'à la fermeture du jeu.\':\'Sur les menus et à la fin de la partie : « Juste pour toi » de Nèg\\\' Marrons &amp; Kwin. C\\\'est un extrait de 30 secondes en boucle, via Deezer : il faut internet.\'}</p>')
R("chg('hymnIn',e=>{const f=e.target.files[0];if(!f)return;if(hymn)hymn.pause();hymn=new Audio(URL.createObjectURL(f));hymn.loop=true;hymn.volume=.6;hymn.play().catch(()=>{});titleScreen()});",
  "chg('hymnIn',e=>{const f=e.target.files[0];if(!f)return;hsUser=true;hsOff=false;hsSet(new Audio(URL.createObjectURL(f)));hymn.play().catch(()=>{});titleScreen()});")
R("on('hymnBtn',()=>{if(!hymn)return;if(hymn.paused)hymn.play().catch(()=>{});else hymn.pause();titleScreen()});",
  "on('hymnBtn',()=>{if(hymn&&!hymn.paused){hsOff=true;hymn.pause()}else{hsOff=false;hsPlay()}setTimeout(()=>titleScreen(),150)});")

# Fin de partie : la chanson revient (lien d'extrait rafraîchi si besoin)
R("  if(hymn&&!muted){hymn.currentTime=0;hymn.volume=.6;hymn.play().catch(()=>{})}", "  if(!muted)hsPlay(true);")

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
