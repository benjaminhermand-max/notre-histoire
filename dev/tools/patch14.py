# Notre Histoire, partie 14 (v1.3) : le mode testeur s'active et se désactive aussi pendant la partie.
# Désactivé, toucher une case montre seulement son effet.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh13.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# Un seul interrupteur, utilisable pendant la partie
R("const DEV={on:load('nh-dev')===true,dice:0,who:null};", r"""const DEV={on:load('nh-dev')===true,dice:0,who:null};
function devSet(on){
  DEV.on=on;store('nh-dev',on);
  if(!on){DEV.dice=0;const dp=$('#devp');if(dp){dp.hidden=true;dp.innerHTML='';dp.onclick=null}}
  if(S&&S.players&&S.players.length)renderHUD();
  toast(on?'🛠 Mode testeur activé : touche une case pour la tester, bouton 🛠 en haut.':'🛠 Mode testeur désactivé : toucher une case montre juste son effet.','#7fe8ff');
}""")

# Menu ☰ de la partie : activer ou désactiver
R("...(DEV.on?[{label:'🛠 Mode testeur',value:'dev'}]:[]),",
  "...(DEV.on?[{label:'🛠 Options du testeur',value:'dev'},{label:'🚫 Désactiver le mode testeur',value:'devoff'}]:[{label:'🛠 Activer le mode testeur',value:'devon'}]),")
R("if(v==='dev')await devPanel();", "if(v==='dev')await devPanel();\n  if(v==='devon')devSet(true);\n  if(v==='devoff')devSet(false);")

# Panneau 🛠 : bouton Désactiver à côté de Fermer
R("<div class=\"dvhead\"><b>🛠 Mode testeur</b>${btn('close','✕ Fermer')}</div>",
  "<div class=\"dvhead\"><b>🛠 Mode testeur</b><span class=\"dvhb\">${btn('off','🚫 Désactiver','ghost')}${btn('close','✕ Fermer')}</span></div>")
R("if(k==='close')return;", "if(k==='close')return;\n  if(k==='off'){devSet(false);return}")
R("<p class=\"dvtip\">En mode testeur, touche une case du plateau pour y placer un joueur ou jouer son effet.</p>",
  "<p class=\"dvtip\">En mode testeur, touche une case du plateau pour y placer un joueur ou jouer son effet. Pour revenir au jeu normal : 🚫 Désactiver, ici ou dans le menu ☰.</p>")

# Toucher une case en mode testeur : on peut aussi désactiver, et voir tout de suite l'effet
R("{label:'ℹ️ Voir l\\'effet de la case',value:'info'},{label:'Fermer',value:'x',cls:'ghost'}]});",
  "{label:'ℹ️ Voir l\\'effet de la case',value:'info'},{label:'🚫 Désactiver le mode testeur',value:'off',cls:'ghost'},{label:'Fermer',value:'x',cls:'ghost'}]});")
R("if(v==='info')return nodeInfo0(id);", "if(v==='info')return nodeInfo0(id);\n  if(v==='off'){devSet(false);return nodeInfo0(id)}")

# Extras : explication et remise à zéro du dé forcé
R("'✅ Activé : bouton 🛠 en haut à droite pendant la partie. Touche une case du plateau pour y placer un joueur ou jouer son effet.'",
  "'✅ Activé : bouton 🛠 en haut à droite pendant la partie, et toucher une case ouvre les options du testeur. Désactivé, toucher une case montre juste son effet. Il s\\'active et se désactive aussi pendant la partie, dans le menu ☰.'")
R("'Pour tester sans recommencer du début : choisir le dé, sauter à une étape, lancer un mini-jeu, un défi ou une scène.'",
  "'Pour tester sans recommencer du début : choisir le dé, sauter à une étape, lancer un mini-jeu, un défi ou une scène. Il s\\'active et se désactive aussi pendant la partie, dans le menu ☰.'")
R("on('devTg',()=>{DEV.on=!DEV.on;store('nh-dev',DEV.on);", "on('devTg',()=>{DEV.on=!DEV.on;store('nh-dev',DEV.on);if(!DEV.on)DEV.dice=0;")

# ======================================================================
# Memory : 2 paires de plus (12 en duel d'étape, 17 en jeu libre), et chaque paire trouvée s'affiche en grand
# ======================================================================
R("const NP=duel?10:15;", "const NP=duel?12:17;")
R("grid-template-columns:repeat(${cards.length<=20?5:6},1fr)", "grid-template-columns:repeat(${cards.length<=24?6:7},1fr)")
R("function memPool(){", r"""const MEM_DECO={lycee:'rencontre',hotel:'hotel',motte:'motte',fournil:'fournil',verdun:'verdun',mandap:'mariageinde',mairie:'mariagefr',maisoninde:'inde2020',cles:'cles',maternite:'luna',moutiers:'prof',temple:'mottai',hopital:'hopital',arche:'fin'};
const MEM_OUT={a_lycee:'Anita au lycée · 2010',b_lycee:'Benjamin au lycée · 2010',a_patiss:'Anita pâtissière',b_hotel:'Benjamin serveur à l\'hôtel · 2011',a_fournil:'Anita au fournil de Baptiste · 2012',a_sari:'Anita, mariage en Inde · 2018',b_sherwani:'Benjamin, mariage en Inde · 2018',a_mariee:'Anita, mariage en France · 2018',b_costume:'Benjamin, mariage en France · 2018',a_voyage:'Anita en voyage en Inde · 2020',b_voyage:'Benjamin en voyage en Inde · 2020',a_cles:'Anita, les clés · 2020',b_cles:'Benjamin, les clés · 2020',a_maman:'Anita, l\'arrivée de Luna · 2022',b_papa:'Benjamin, l\'arrivée de Luna · 2022',a_mottai:'Anita, cérémonie mottai · 2023',b_kurta:'Benjamin, cérémonie mottai · 2023',a_puer:'Anita, auxiliaire de puériculture · 2024',b_prof:'Benjamin prof à Moûtiers · 2022',b_concours:'Benjamin, le concours · 2025'};
function memCap(n){
  const t=n.slice(0,1),k=n.slice(2),cap=e=>SC[e]?`${SC[e].name} · ${SC[e].year}`:(SOUV[e]?SOUV[e].label:'');
  if(t==='d')return cap(MEM_DECO[k]||'');
  if(t==='o')return MEM_OUT[k]||'';
  if(t==='x')return {benita_nuage:'Benita, votre petit garçon · 2021',luna_bebe:'Luna bébé · 2022',luna_mottai:'Luna, cérémonie mottai · 2023',luna_today:'Luna aujourd\'hui'}[k]||'';
  if(t==='m')return 'Une de vos photos 📷';
  return '';
}
async function memShow(c,p){
  await ask({icon:avatarHTML(p,58),title:`${esc(p.nick)} trouve une paire !`,color:p.color,
    body:`<div class="mpimg${c.fit?' fit':''}" style="--mc:${c.c};--im:url(${c.src})"></div>${memCap(c.n)?`<p class="mpcap">${esc(memCap(c.n))}</p>`:''}`,
    choices:[{label:'OK',value:1,cls:'primary'}]});
}
function memPool(){""")
R("sc[players[turn].id]++;found+=2;SFX.coin();showTurn();busy=false;", "sc[players[turn].id]++;found+=2;SFX.coin();showTurn();await memShow(cards[i],players[turn]);busy=false;")
R("if(found===cards.length){await sleep(900);done()}", "if(found===cards.length){await sleep(400);done()}")
R("  memory:{n:'Le Memory',i:'🃏',d:'Retrouvez les paires : vos lieux, vos tenues, vos souvenirs, et vos photos ajoutées dans les Extras. Une paire trouvée = un point, et vous rejouez.'},",
  "  memory:{n:'Le Memory',i:'🃏',d:'12 paires (17 en jeu libre) : vos lieux, vos tenues, vos souvenirs, et vos photos ajoutées dans les Extras. Chaque paire trouvée s\\'affiche en grand, rapporte un point, et vous rejouez.'},")

# ======================================================================
# Accueil « L'amour à travers le temps » : ciel du soir, étoiles, lune, montagnes, cœurs qui montent,
# et le fil du temps avec vos 11 grandes étapes, de 2010 à 2026 (plus de projecteurs ni de confettis de festival)
# ======================================================================
def LINE(prefix, new):
    global S
    lines = S.split('\n')
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    if len(idx) != 1: sys.exit(f'LINE: {len(idx)} ligne(s) pour {prefix!r}')
    lines[idx[0]] = new
    S = '\n'.join(lines)
LINE("    const conf=Array.from({length:36},()=>`<i class=\"hmcf\"", r"""    const stars=Array.from({length:24},()=>`<i class="hmst" style="left:${(Math.random()*100).toFixed(1)}%;top:${(Math.random()*42).toFixed(1)}%;animation-delay:${(-Math.random()*4).toFixed(2)}s;--s:${(1+Math.random()*2.2).toFixed(1)}px"></i>`).join('');
    const hearts=Array.from({length:14},()=>`<i class="hmht" style="left:${(Math.random()*100).toFixed(1)}%;animation-delay:${(-Math.random()*16).toFixed(2)}s;animation-duration:${(12+Math.random()*8).toFixed(2)}s;font-size:${(12+Math.random()*14).toFixed(0)}px">${pick(['💗','💕','💖','🤍'])}</i>`).join('');
    const TLK=['rencontre','motte','verdun','mariageinde','mariagefr','inde2020','cles','benita','luna','mottai','fin'],TLA=[.2,.44,.68,.92,1.16,1.92,2.12,2.32,2.52,2.72,2.94],arcP='M 50 475 A 440 250 0 0 1 930 475';
    const tl=TLK.map((k,i)=>{const x=(490-440*Math.cos(TLA[i])).toFixed(1),y=480-250*Math.sin(TLA[i]);return `<g class="hmmd" style="animation-delay:${(.4+i*.18).toFixed(2)}s"><circle cx="${x}" cy="${y.toFixed(1)}" r="25" fill="rgba(255,220,180,.18)"/><image href="${ETAPE_MD[k]}" x="${(x-20).toFixed(1)}" y="${(y-20).toFixed(1)}" width="40" height="40"/><circle cx="${x}" cy="${y.toFixed(1)}" r="20.5" fill="none" stroke="#ffd9a0" stroke-width="2"/><text x="${x}" y="${(y+35).toFixed(1)}" text-anchor="middle" class="hmyr">${SC[k].year}</text></g>`}).join('');
    const sky=`${stars}<i class="hmshoot"></i><svg class="hmtl" viewBox="0 0 980 612" preserveAspectRatio="xMidYMid meet" aria-hidden="true"><path class="hmglow" d="${arcP}"/><path class="hmthread" d="${arcP}"/><circle r="4.5" fill="#fff3d6" class="hmspark"><animateMotion dur="14s" repeatCount="indefinite" path="${arcP}"/></circle>${tl}</svg>${hearts}`;""")
LINE("      ${[['#ff4fd8',8,-30,0],['#ffd23f',28,-12,-1.5],['#7fe8ff',62,12,-3],['#ffd23f',84,28,-4.5]].map(([c,l,r,d])=>", "      ${sky}")
R("<div class=\"hmtitle\">NOTRE HISTOIRE</div>", "<div class=\"hmtitle\">Notre Histoire</div>")
R("const v=await ask({icon:'⛺',title:'Pause',", "const v=await ask({icon:'💞',title:'Pause',")

# ======================================================================
# Mode à deux : tirage vraiment mélangé, qui se souvient des cartes sorties aux parties précédentes
# (d'abord celles jamais tirées, puis les plus anciennes), pour les cartes du soir comme pour les défis
# ======================================================================
R("async function coqDefi(p,force,duo){", r"""const crand=n=>{try{const a=new Uint32Array(1);crypto.getRandomValues(a);return a[0]%n}catch(e){return rnd(n)}};
function coqPick(tag,left,N){
  const key='nh-seen-'+tag,seen=(load(key)||[]).filter(i=>i<N);
  const fresh=left.filter(i=>!seen.includes(i));
  let pool=fresh.length?fresh:left.filter(i=>seen.indexOf(i)<Math.ceil(seen.length/2));
  if(!pool.length)pool=left;
  const i=pool[crand(pool.length)];
  store(key,[...seen.filter(x=>x!==i),i].slice(-N));
  return i;
}
async function coqDefi(p,force,duo){""")
R("if(left.length){const i=pick(left);S.coq.used.push('k'+i);card={...COQ.d.k[i],i};kama=true}",
  "if(left.length){const i=coqPick('k',left,COQ.d.k.length);S.coq.used.push('k'+i);card={...COQ.d.k[i],i};kama=true}")
R("const i=pick(left);S.coq.used.push(lv+'-'+i);card=L[i]", "const i=coqPick('l'+lv,left,L.length);S.coq.used.push(lv+'-'+i);card=L[i]")
# Deux cartes du soir ont changé (1re et 5e) : leurs anciennes images, rangées par position, ne doivent pas passer sur les nouvelles
R("let KIMG=load('nh-kimg')||{};", "let KIMG=load('nh-kimg')||{};\ntry{if(!load('nh-kimg-m1')){delete KIMG[0];delete KIMG[4];store('nh-kimg',KIMG);store('nh-kimg-m1',true)}}catch(e){}\ntry{if(!load('nh-kimg-m2')){delete KIMG[7];store('nh-kimg',KIMG);store('nh-seen-k',(load('nh-seen-k')||[]).filter(i=>i!==7));store('nh-kimg-m2',true)}}catch(e){}\ntry{if(!load('nh-kimg-m3')){delete KIMG[0];store('nh-kimg',KIMG);store('nh-seen-k',(load('nh-seen-k')||[]).filter(i=>i!==0));store('nh-kimg-m3',true)}}catch(e){}")
# Et la 1re carte du soir a encore changé : même nettoyage
# Puis la 8e carte du soir a changé aussi : même nettoyage, et elle compte comme jamais tirée

# ======================================================================
# Le comptoir et la boutique souvenirs : racheter un souvenir qui manque, 10 macarons. L'autre le garde aussi.
# ======================================================================
R("async function shop(p,key,passing){", r"""const SOUV_PRICE=10,SOUV_SHOPS=['bar','merch'];
function souvMissing(p){return SCENE_ORDER.filter(k=>!p.souvenirs.includes(k)&&S.players.some(o=>o.id!==p.id&&o.souvenirs.includes(k)))}
async function souvBuy(p){
  const miss=souvMissing(p);
  const k=await ask({icon:'📸',title:'Racheter un souvenir',color:'#ff8fb1',
    body:`<p class="svpick">${esc(p.nick)}, choisis le souvenir qui te manque : ${SOUV_PRICE} ${DUCK} chacun. Il rejoint ton album, et l'autre le garde aussi.</p>`,
    choices:[...miss.map(k=>({label:`<img src="${BR_ART[k][0]}" alt=""><span>${esc(SC[k].name)} · ${SC[k].year}</span>`,value:k,cls:'souvb',disabled:p.ducks<SOUV_PRICE})),{label:'Retour',value:null,cls:'ghost'}]});
  if(!k)return false;
  p.ducks-=SOUV_PRICE;p.souvenirs.push(k);SFX.coin();renderHUD();
  toast(`📸 ${esc(p.nick)} rachète le souvenir « ${esc(SC[k].name)} »`,p.color);
  return true;
}
async function shop(p,key,passing){""")
R("ch.push({label:passing?'Continuer sans acheter':'Ne rien acheter',value:null,cls:'ghost'});",
  "if(SOUV_SHOPS.includes(key)){const m=souvMissing(p);ch.push({label:m.length?`📸 Racheter un souvenir · ${SOUV_PRICE} ${DUCK}`:'📸 Aucun souvenir ne te manque',value:'souv',disabled:!m.length||p.ducks<SOUV_PRICE})}\n  ch.push({label:passing?'Continuer sans acheter':'Ne rien acheter',value:null,cls:'ghost'});")
R("Un achat par passage, 3 objets maximum dans le sac.</p><div class=\"itemlist\">${s.items.map(k=>`<div class=\"irow\">${itemIcon(k,64)}<div><b>${ITEMS[k].n}</b><br>${ITEMS[k].d}</div></div>`).join('')}</div>`,choices:ch});",
  "Un achat par passage, 3 objets maximum dans le sac.</p><div class=\"itemlist\">${s.items.map(k=>`<div class=\"irow\">${itemIcon(k,64)}<div><b>${ITEMS[k].n}</b><br>${ITEMS[k].d}</div></div>`).join('')}</div>${SOUV_SHOPS.includes(key)?`<p class=\"svnote\">📸 Ici, tu peux aussi racheter un souvenir qui te manque : ${SOUV_PRICE} ${DUCK}.</p>`:''}`,choices:ch});")
R("  if(!k)return;\n  p.ducks-=ITEMS[k].c;", "  if(!k)return;\n  if(k==='souv'){if(!(await souvBuy(p)))return shop(p,key,passing);return}\n  p.ducks-=ITEMS[k].c;")
R("bar:{n:'Le comptoir',i:'☕',f:'#b23ad6',items:['bouchon','vol'],d:'Ici, on achète de quoi embêter l\\'autre.'},",
  "bar:{n:'Le comptoir',i:'☕',f:'#b23ad6',items:['bouchon','vol'],d:'De quoi embêter l\\'autre… ou racheter un souvenir qui te manque (10 macarons).'},")
R("et la boutique souvenirs (porte-bonheur, navette). On achète en passant devant.", "et la boutique souvenirs (porte-bonheur, navette). Les deux dernières revendent aussi les souvenirs manquants (10 macarons).")
R("merch:{n:'La boutique souvenirs',i:'🛍️',f:'#ff6a3d',items:['vip','navette'],d:'Porte-bonheur et ticket de navette.'},",
  "merch:{n:'La boutique souvenirs',i:'🛍️',f:'#ff6a3d',items:['vip','navette'],d:'Porte-bonheur, ticket de navette… et les souvenirs qui te manquent (10 macarons).'},")

# ======================================================================
# Plus de pouvoirs de personnage, et la borne de recharge 🔋 devient une case 💋
# ======================================================================
R("async function coqDefi(p,force,duo){", "const POWERS=false;\nasync function coqDefi(p,force,duo){")
R("if(!p.powerUsed&&p.id!=='anita')ch.push({label:`⚡ ${def(p).power}`,value:'power'});", "")
R("if(p.id==='anita'&&!p.powerUsed){", "if(POWERS&&p.id==='anita'&&!p.powerUsed){")
R("meta.push(p.powerUsed?'⚡ utilisé':'⚡ dispo');", "if(POWERS)meta.push(p.powerUsed?'⚡ utilisé':'⚡ dispo');")
PD = "<div class=\"pdsec\">⚡ Pouvoir : ${esc(d.power)} ${p.powerUsed?'<em>(déjà utilisé)</em>':'<em class=\"ok\">(disponible)</em>'}<br><small>${d.pdesc}</small></div>"
R(PD, "${POWERS?`" + PD + "`:''}")
R("<p class=\"sppw\">⚡ Pouvoir : ${d.pdesc}</p>", "")
R("<p><b>Pouvoirs</b> (une fois, puis rechargeables sur les cases 🔋) : Anita peut relancer son dé, Benjamin choisit le défi de la prochaine grande étape et gagne 10 macarons de plus s'il le remporte.</p>", "")
R("+btn('give|power','Recharger le pouvoir')", "")
R("['mariagefr','fa3',[[1700,930],[1880,880]],['recharge','coquin']],", "['mariagefr','fa3',[[1700,930],[1880,880]],['coquin','coquin']],")
R("{i:'☕',t:'Petit café serré',x:'Ton pouvoir se recharge. S\\'il était encore disponible, +3 macarons.',f:async p=>{if(p.powerUsed){p.powerUsed=false;renderHUD();toast(`🔋 Pouvoir ${deN(esc(p.nick))} rechargé`,p.color)}else gain(p,3)}},",
  "{i:'☕',t:'Petit café serré',x:'Un petit café serré pour repartir du bon pied : +3 macarons.',f:async p=>{gain(p,3)}},")

# ======================================================================
# Un jeu fixe et cohérent pour chaque grande étape, avec 5 jeux habillés pour l'occasion
# ======================================================================
import re as _re
def FN(name):
    i = S.index('async function ' + name + '(')
    m = _re.compile(r'\n(?:async function |function |const |let )').search(S, i + 10)
    return i, m.start() + 1
def COPY(src, new, reps):
    a, b = FN(src)
    code = S[a:b]
    for old, nw in reps:
        if code.count(old) != 1: sys.exit(f'COPY {src}->{new}: {code.count(old)} occurrence(s) pour {old[:70]!r}')
        code = code.replace(old, nw)
    return code
bague = COPY('mgReflexe', 'mgBague', [
    ("async function mgReflexe(players,{duel}={}){", "async function mgBague(players,{duel}={}){"),
    ("mgOpen('Coup de foudre','💘')", "mgOpen('Le jeu de la bague','💍')"),
    ("Buzzez dès que le cœur s'allume, pas avant.`", "Les mains au-dessus de la jarre de lait et de pétales : buzzez dès que la bague apparaît, pas avant.`"),
    (":'Gardez le doigt au-dessus de votre zone. Buzzez dès que le cœur s\\'allume, pas avant.');", ":'Gardez le doigt au-dessus de votre zone. Buzzez dès que la bague apparaît, pas avant.');"),
    ("`Manche ${r+1} / 3`,'Gardez le doigt au-dessus de votre zone. Buzzez dès que le cœur s\\'allume, pas avant.')", "`Manche ${r+1} / 3`,'Gardez le doigt au-dessus de votre zone. Buzzez dès que la bague apparaît, pas avant.')"),
    ('<div class="rheart" id="light">🤍</div>', '<div class="rheart bague" id="light">${POT_SVG}</div>'),
    ("Attendez que le cœur s'allume…", "La bague est quelque part au fond de la jarre…"),
    ("light.textContent='❤️'", "light.textContent='💍'"),
    ("est le plus rapide !", "attrape la bague !"),
])
couette = COPY('mgCorde', 'mgCouette', [
    ("async function mgCorde(players){", "async function mgCouette(players){"),
    ("mgOpen('Tir à la corde','🪢')", "mgOpen('La couette','🛏️')"),
    ("Tapotez votre zone le plus vite possible pour tirer la corde de votre côté.", "Première nuit dans votre appartement : tapotez votre zone le plus vite possible pour tirer la couette de votre côté !"),
    ('<div class="rope">', '<div class="rope couette">'),
    ('<div class="rk" id="rk">🚩</div>', '<div class="rk" id="rk">💤</div>'),
    ("rc.innerHTML=`<span style=\"color:${w.color}\">${esc(w.nick)}</span> gagne !`", "rc.innerHTML=`<span style=\"display:block;font-size:.5em;line-height:1.15\"><span style=\"color:${w.color}\">${esc(w.nick)}</span> garde la couette !</span>`"),
])
biberon = COPY('mgShifumi', 'mgBiberon', [
    ("async function mgShifumi(players,{duel}={}){", "async function mgBiberon(players,{duel}={}){"),
    ("mgOpen('Shi-fu-mi','✊',true)", "mgOpen('Qui se lève pour le biberon ?','🍼',true)"),
    ("'Préparez vos mains. Au « Shi-Fu-Mi ! », jouez tous en même temps, puis touchez le signe que vous avez fait.'", "'Il est 3 h du matin et Luna pleure… Au « Shi-Fu-Mi ! », jouez en même temps, puis touchez le signe que vous avez fait. Le perdant se lève pour le biberon !'"),
    ("const over=Math.max(...players.map(p=>sc[p.id]))>=target;", "const over=Math.max(...players.map(p=>sc[p.id]))>=target;\n    if(over){const lo=players.find(p=>sc[p.id]<target);if(lo)msg+=`<br>🍼 <b style=\"color:${lo.color}\">${esc(lo.nick)}</b> se lève pour le biberon !`}"),
])
propice = COPY('mgChrono', 'mgPropice', [
    ("async function mgChrono(players){", "async function mgPropice(players){"),
    ("mgOpen('Le chrono aveugle','⏱️')", "mgOpen('Le moment propice','🕰️')"),
    ("'Le chrono démarre puis disparaît au bout de 3 secondes. Buzzez quand vous pensez que le temps est écoulé. Le plus proche marque le plus de points.'", "'La cérémonie commence à l\\'heure propice : à vous de la trouver ! Le chrono démarre puis disparaît au bout de 3 secondes. Buzzez pile au bon moment. Le plus proche marque le plus de points.'"),
])
pminde = COPY('mgPlusMoins', 'mgPlusMoinsInde', [
    ("async function mgPlusMoins(players,{duel}={}){", "async function mgPlusMoinsInde(players,{duel}={}){"),
    ("mgOpen('Plus ou moins','🔢',true)", "mgOpen('Plus ou moins · spécial Inde','🇮🇳',true)"),
    ("await ready(stage,`${nq} manches`,", "await ready(stage,`${nq} manches · spécial Inde`,"),
    ("nextNum()", "nextNumIn()"),
])
a, b = FN('mgChrono')
S = S[:b] + bague + couette + biberon + propice + pminde + r"""const POT_SVG='<svg width="1em" height="1em" viewBox="0 0 100 100" aria-hidden="true"><defs><linearGradient id="potg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe08a"/><stop offset=".45" stop-color="#e9a83a"/><stop offset="1" stop-color="#9a5a14"/></linearGradient></defs><ellipse cx="50" cy="92" rx="26" ry="4" fill="rgba(0,0,0,.35)"/><path d="M33 34 Q16 44 16 62 Q16 88 50 90 Q84 88 84 62 Q84 44 67 34 Z" fill="url(#potg)" stroke="#6b3a0e" stroke-width="2.5"/><path d="M20 60 Q50 70 80 60" fill="none" stroke="#a8631a" stroke-width="3"/><path d="M22 70 Q50 80 78 70" fill="none" stroke="#c98a2c" stroke-width="2"/><ellipse cx="32" cy="56" rx="5" ry="11" fill="#fff" opacity=".35" transform="rotate(18 32 56)"/><rect x="34" y="26" width="32" height="10" rx="4" fill="url(#potg)" stroke="#6b3a0e" stroke-width="2.5"/><ellipse cx="50" cy="25" rx="25" ry="7" fill="#f3c25e" stroke="#6b3a0e" stroke-width="2.5"/><ellipse cx="50" cy="25" rx="20" ry="4.6" fill="#fffaf0"/><ellipse cx="42" cy="24.5" rx="4" ry="1.8" fill="#e53950" transform="rotate(-20 42 24.5)"/><ellipse cx="55" cy="23.6" rx="3.6" ry="1.6" fill="#ff8fb1" transform="rotate(25 55 23.6)"/><ellipse cx="60" cy="26" rx="3.2" ry="1.5" fill="#e53950" transform="rotate(-8 60 26)"/><circle cx="48" cy="26.6" r="2" fill="#ffb020"/></svg>';
const NUMQ_IN=[
  ['Combien de kilomètres à vol d\'oiseau entre Paris et New Delhi ?',6590,'km',.05],
  ['Combien de kilomètres à vol d\'oiseau entre New Delhi et Chennai ?',1760,'km',.05],
  ['En quelle année l\'Inde est-elle devenue indépendante ?',1947,'',0],
  ['Combien d\'États compte l\'Inde ?',28,'États',0],
  ['Combien de langues sont inscrites dans la Constitution indienne ?',22,'langues',0],
  ['Combien de rayons compte la roue bleue au centre du drapeau indien ?',24,'rayons',0],
  ['Combien mesure le Taj Mahal, en hauteur ?',73,'mètres',.05],
  ['Combien de kilomètres mesure le Gange ?',2525,'km',.05],
  ['Combien d\'habitants compte l\'Inde, en millions ?',1460,'millions',.05],
  ['En quelle année vous êtes-vous mariés en Inde ?',2018,'',0],
];
let numDeckIn=[];function nextNumIn(){if(!numDeckIn.length)numDeckIn=shuffle(NUMQ_IN);return numDeckIn.pop()}
""" + S[b:]
# Les 5 jeux habillés : réservés aux étapes (pas dans les Mini-jeux), mais lançables depuis le panneau du testeur
lines = S.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith("for(const k of Object.keys(MG))if(![") and 'delete MG[k]' in l]
if len(idx) != 1: sys.exit('ligne de tri des mini-jeux introuvable')
lines.insert(idx[0] + 1, r"""Object.assign(MG,{bague:{n:'Le jeu de la bague',i:'💍',etape:1,d:'Comme au mariage : une jarre de lait et de pétales, une bague cachée au fond. Buzzez dès que la bague apparaît, pas avant. Faux départ : bloqué pour la manche. 3 manches.'},couette:{n:'La couette',i:'🛏️',etape:1,duelOnly:1,d:'Première nuit dans votre appartement : chacun tire la couette de son côté. Tapotez votre zone le plus vite possible !'},biberon:{n:'Qui se lève pour le biberon ?',i:'🍼',etape:1,d:'Shi-fu-mi au milieu de la nuit : le gagnant reste au lit, le perdant se lève pour le biberon !'},propice:{n:'Le moment propice',i:'🕰️',etape:1,d:'La cérémonie commence à l\'heure propice. 3 manches : 7, 10 et 13 secondes, dans le désordre. Buzzez pile au bon moment, sans voir le chrono.'},pminde:{n:'Plus ou moins · spécial Inde',i:'🇮🇳',etape:1,d:'4 manches, une question chiffrée sur l\'Inde et vos voyages. Chacun son tour, tapez un nombre : la tablette répond « plus » ou « moins ».'}});
const ETAPE_GAME={rencontre:'reflexe',motte:'gobelets',verdun:'memory',mariageinde:'bague',mariagefr:'blind',inde2020:'pminde',cles:'couette',luna:'biberon',mottai:'propice'};
function etapeGame(k){let g=ETAPE_GAME[k];if(!g||!MG[g]||!RUN[g]||(MG[g].need&&!MG[g].need()))g='reflexe';return g}""")
S = '\n'.join(lines)
lines = S.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith("const RUN={")]
if len(idx) != 1: sys.exit('RUN introuvable')
lines.insert(idx[0] + 1, "Object.assign(RUN,{bague:mgBague,couette:mgCouette,biberon:mgBiberon,propice:mgPropice,pminde:mgPlusMoinsInde});")
S = '\n'.join(lines)
R("const game=(S.forced&&MG[S.forced]&&duelPool().includes(S.forced))?S.forced:pick(duelPool()),m=MG[game],boost=!!S.bizuDouble;S.forced=null;S.bizuDouble=false;",
  "const game=etapeGame(k),m=MG[game],boost=false;S.forced=null;S.bizuDouble=false;")
R("const ks=Object.keys(MG).filter(k=>(!MG[k].need||MG[k].need())&&!MG[k].irl&&!MG[k].sec);", "const ks=Object.keys(MG).filter(k=>(!MG[k].need||MG[k].need())&&!MG[k].irl&&!MG[k].sec&&!MG[k].etape);")

# Les 5 jeux habillés aussi dans les Mini-jeux de l'accueil, dans leur propre rubrique, avec leur étape
R("const ki=['agent','mime',...Object.keys(MG).filter(k=>MG[k].irl),'defi']",
  "const ke=Object.keys(ETAPE_GAME).map(e=>ETAPE_GAME[e]).filter(k=>MG[k]&&MG[k].etape),etl=k=>{const e=Object.keys(ETAPE_GAME).find(x=>ETAPE_GAME[x]===k);return e?`${SC[e].name} · ${SC[e].year}`:''};\n  const ki=['agent','mime',...Object.keys(MG).filter(k=>MG[k].irl),'defi']")
R("<small>${MG[k].pair?'Benoît vs Panoramix':MG[k].duelOnly?'Face à face'", "<small>${MG[k].etape?etl(k):MG[k].pair?'Benoît vs Panoramix':MG[k].duelOnly?'Face à face'")
R("<div class=\"fgrid\">${ks.map(tile).join('')}</div><h3 class=\"fsec\">🎤 Jeux IRL</h3>",
  "<div class=\"fgrid\">${ks.map(tile).join('')}</div><h3 class=\"fsec\">💞 Les jeux des grandes étapes</h3><div class=\"fgrid\">${ke.map(tile).join('')}</div><h3 class=\"fsec\">🎤 Jeux IRL</h3>")
R("$('#fRand').onclick=()=>freePlay(pick(ks.filter(k=>!MG[k].duelOnly)));", "$('#fRand').onclick=()=>freePlay(pick([...ks,...ke].filter(k=>!MG[k].duelOnly)));")

# Mini-jeux en face à face : à deux, plus de choix de duel (il cherchait un 3e joueur et plantait)
R("const pairs=[[0,1],[0,2],[1,2]].map(([a,b])=>[pl[a],pl[b]]).filter(pr=>!m.pair||pr.every(x=>m.pair.includes(x.id)));",
  "const pairs=[[0,1],[0,2],[1,2]].map(([a,b])=>[pl[a],pl[b]]).filter(pr=>pr[0]&&pr[1]&&(!m.pair||pr.every(x=>m.pair.includes(x.id))));")
R("const i=await ask({icon:m.i,title:m.n,body:'Qui s\\'affronte ?',",
  "const i=pairs.length===1?await ask({icon:m.i,title:m.n,body:`<p>${m.d}</p>`,color:'#13a58e',choices:[{label:'C\\'est parti !',value:0,cls:'primary'},{label:'Retour',value:-1,cls:'ghost'}]}):await ask({icon:m.i,title:m.n,body:'Qui s\\'affronte ?',")

# Blind test : 10 chansons par partie (5 françaises, 5 internationales), en duel d'étape comme en jeu libre
R("const n=duel?4:6;DZF=0;", "const n=10;DZF=0;")
R("en français et en anglais (6 extraits, 4 en duel).", "en français et en anglais : 10 chansons par partie.")

R("</style>", """.dvhb{display:flex;gap:8px;align-items:center}
.mpimg{width:100%;height:min(46vh,300px);margin:2px 0 4px;border-radius:16px;border:4px solid var(--mc,#ffd23f);background:#0b0f22 var(--im) center/contain no-repeat;box-shadow:0 10px 24px rgba(0,0,0,.4);animation:pop .5s cubic-bezier(.2,1.6,.4,1)}
.mpimg.fit{background-color:#fff8ec;background-origin:content-box;padding:10px}
.mpcap{font-family:var(--display);font-size:clamp(17px,2.6vh,22px);color:#ffd23f;margin:0}
.svnote{margin:6px 0 0;font-weight:700;color:#ffb3c9}
.rope.couette{flex-shrink:0;height:62px;border-radius:22px;background:repeating-linear-gradient(45deg,#ffe3ee 0 16px,#ffd0e1 16px 32px);border:3px solid #fff;box-shadow:inset 0 -8px 0 rgba(0,0,0,.06),0 8px 18px rgba(0,0,0,.3)}
.rope.couette .rl,.rope.couette .rr{top:-8px;height:78px}
.rope.couette .rk{top:-2px;font-size:46px}
.rheart.bague{filter:drop-shadow(0 0 18px rgba(255,236,200,.35))}
.rheart.bague.on{filter:drop-shadow(0 0 26px #ffd23f) drop-shadow(0 0 50px rgba(255,210,63,.7))}
.card:has(.svpick) .choices{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.card:has(.svpick) .choices .ghost{grid-column:1/-1}
.btn.souvb{display:flex;flex-direction:column;align-items:center;gap:4px;padding:8px 6px;font-size:13px;line-height:1.15}
.btn.souvb img{height:min(15vh,96px);width:auto;filter:drop-shadow(0 4px 6px rgba(0,0,0,.35))}
/* Accueil « L'amour à travers le temps ». Police du titre : Dancing Script, SIL Open Font License 1.1, (c) 2016 The Dancing Script Project Authors */
@font-face{font-family:'Dancing Script';font-weight:700;font-style:normal;font-display:swap;src:url(data:font/woff2;base64,<<ASSET:dancing-script-700.woff2>>) format('woff2')}
.hm{backdrop-filter:none;-webkit-backdrop-filter:none;background:#1d2250 url(data:image/webp;base64,<<ASSET:accueil_fond.webp>>) center bottom/cover no-repeat}
.hmtop img{filter:drop-shadow(0 0 14px #ff7aa8);animation:hmglow2 3s ease-in-out infinite}
@keyframes hmglow2{50%{filter:drop-shadow(0 0 26px #ff7aa8)}}
.hmtitle{font-family:'Dancing Script','Brush Script MT',cursive;font-weight:700;font-size:clamp(56px,9.4vw,100px);line-height:.92;margin-top:-4px;letter-spacing:0;color:#fff0f5;text-shadow:0 3px 0 #d9567f,0 6px 14px rgba(70,10,40,.55),0 0 26px rgba(255,120,170,.8),0 0 60px rgba(255,90,150,.45)}
.hmsub{color:#ffd6e2;text-shadow:0 0 12px rgba(255,110,160,.9);margin-top:4px}
.hmplay{background:radial-gradient(circle at 35% 28%,#fff4f7 0%,#ffb6cb 26%,#f0628f 60%,#b8175a 100%);box-shadow:0 10px 0 #7d0f3d,0 0 0 12px rgba(255,150,190,.22),0 0 46px rgba(255,105,150,.55);animation:hmplove 2.6s ease-in-out infinite}
.hmplay span{color:#fff;text-shadow:0 3px 0 #8a1240,0 0 16px rgba(255,255,255,.35)}
.hmplay small{color:#fff}
.hmplay:active{box-shadow:0 3px 0 #7d0f3d,0 0 0 12px rgba(255,150,190,.25),0 0 60px #ff8fb1}
@keyframes hmplove{0%,100%{box-shadow:0 10px 0 #7d0f3d,0 0 0 12px rgba(255,150,190,.22),0 0 46px rgba(255,105,150,.55)}50%{box-shadow:0 10px 0 #7d0f3d,0 0 0 22px rgba(255,150,190,.12),0 0 80px rgba(255,105,150,.8)}}
.hmst{position:absolute;width:var(--s);height:var(--s);border-radius:50%;background:#fff;box-shadow:0 0 6px #fff;opacity:.3;animation:hmtw 3.4s ease-in-out infinite;pointer-events:none}
@keyframes hmtw{50%{opacity:1}}
.hmshoot{position:absolute;top:9%;left:-12%;width:140px;height:2px;border-radius:2px;background:linear-gradient(90deg,transparent,#fff);opacity:0;animation:hmshoot 11s ease-in 2.5s infinite;pointer-events:none}
@keyframes hmshoot{0%{opacity:0;transform:translate(0,0) rotate(16deg)}2%{opacity:1}10%{opacity:0;transform:translate(78vw,22vw) rotate(16deg)}100%{opacity:0;transform:translate(78vw,22vw) rotate(16deg)}}
.hmtl{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.hmtl .hmglow{fill:none;stroke:rgba(255,214,150,.28);stroke-width:9;filter:blur(3px)}
.hmtl .hmthread{fill:none;stroke:#ffd9a0;stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1 9;animation:hmflow 2.4s linear infinite}
@keyframes hmflow{to{stroke-dashoffset:-20}}
.hmtl .hmspark{filter:drop-shadow(0 0 6px #ffd9a0)}
.hmtl .hmmd{opacity:0;animation:hmmdin .7s ease-out forwards}
@keyframes hmmdin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.hmtl .hmyr{font-family:Rubik,sans-serif;font-weight:800;font-size:11px;fill:#ffe2c4;paint-order:stroke;stroke:rgba(60,10,40,.75);stroke-width:3px}
.hmtl .hmmd image{filter:drop-shadow(0 0 6px rgba(255,200,150,.6))}
.hmht{position:absolute;bottom:-40px;opacity:0;animation:hmrise linear infinite;pointer-events:none;filter:drop-shadow(0 0 6px rgba(255,120,170,.6))}
@keyframes hmrise{0%{transform:translate(0,0) rotate(-8deg);opacity:0}12%{opacity:.75}50%{transform:translate(16px,-55vh) rotate(8deg)}88%{opacity:.5}100%{transform:translate(-10px,-112vh) rotate(-6deg);opacity:0}}
@media (max-aspect-ratio:1/1){.hmtl{display:none}.hmrow{gap:8px}.hmcard{width:22vw;padding:8px 4px}}
</style>""")

open(os.path.join(BASE, 'src/game_nh14.html'), 'w', encoding='utf-8').write(S)
print('patch14 ok')
