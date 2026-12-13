# Notre Histoire, partie 2 : mécanique (étapes, attente, 2 joueurs), plateau dessiné, écrans.
import re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh1.html'), encoding='utf-8').read()

def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if cnt is not None and n != cnt:
        sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    if n == 0:
        sys.exit(f'R: introuvable : {old[:100]!r}')
    S = S.replace(old, new)

def RX(pat, new, cnt=1, flags=re.S):
    global S
    found = len(re.findall(pat, S, flags))
    if cnt is not None and found != cnt:
        sys.exit(f'RX: {found} correspondance(s) au lieu de {cnt} pour : {pat[:100]!r}')
    S = re.sub(pat, lambda m: new, S, flags=flags)

def CUT(start, end, new, keep_end=True):
    global S
    a = S.find(start)
    if a < 0 or S.find(start, a + 1) >= 0:
        sys.exit(f'CUT: début introuvable ou multiple : {start[:90]!r}')
    b = S.find(end, a + len(start))
    if b < 0:
        sys.exit(f'CUT: fin introuvable : {end[:90]!r}')
    S = S[:a] + new + (S[b:] if keep_end else S[b + len(end):])

# ---------- Images lourdes de Paléo retirées ----------
RX(r'^const MEM_DEF=.*?$', 'const MEM_DEF=[];', flags=re.M)
RX(r'^const DECO_ART=.*?$', 'const DECO_ART={};', flags=re.M)
RX(r'^Object\.assign\(DECO_ART,.*?\n', '', cnt=None, flags=re.M)
RX(r'^DECO_ART\.(bar|food|belle)=.*?\n', '', cnt=None, flags=re.M)
RX(r'^const ARCH=.*?$', 'const ARCH=null;', flags=re.M)
RX(r'^const SHOOTER_IMG=.*?$', "const SHOOTER_IMG='';", flags=re.M)
RX(r'^const BELLE_FRONT=.*?$', "const BELLE_FRONT='';", flags=re.M)
RX(r'^const WHO_DEF=.*?$', 'const WHO_DEF=[];', flags=re.M)
RX(r'^const HALF_VID=.*?$', 'const HALF_VID=null;', flags=re.M)
RX(r'^const INTRO_VID=.*?$', 'const INTRO_VID=null,CREW_VID=null;', flags=re.M)
S = re.sub(r'^(const ITEM_ART=.*?)$', lambda m: m.group(1) + '\ndelete ITEM_ART.vip;', S, count=1, flags=re.M)
RX(r'^const LOGO=.*?$', r"""const LOGO='data:image/svg+xml,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120"><path d="M60 106 C20 80 6 58 6 37 C6 19 20 7 37 7 C48 7 56 13 60 22 C64 13 72 7 83 7 C100 7 114 19 114 37 C114 58 100 80 60 106Z" fill="#ff5c8a" stroke="#3a1530" stroke-width="5"/><text x="60" y="54" font-family="Arial Black,Arial,sans-serif" font-size="25" font-weight="900" text-anchor="middle" fill="#fff">A + B</text></svg>');""", flags=re.M)
RX(r'^const BR_ART=.*?$', r"""/* Souvenirs : polaroïds provisoires, remplacés plus tard par vos vraies photos */
const BR_ART=Object.fromEntries(Object.keys(SC).map(k=>{const s=SC[k],fs=s.name.length>14?17:21;
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 220 260"><rect x="8" y="10" width="208" height="246" rx="6" fill="#000" opacity=".25"/><rect x="4" y="4" width="208" height="246" rx="6" fill="#fffdf6" stroke="#2a2340" stroke-width="3"/><rect x="18" y="18" width="180" height="170" fill="${s.color}"/><text x="108" y="108" font-size="96" text-anchor="middle" dominant-baseline="central">${s.ico}</text><text x="108" y="214" font-size="${fs}" font-family="Rubik,Arial,sans-serif" font-weight="700" text-anchor="middle" fill="#2a2340">${s.name}</text><text x="108" y="238" font-size="18" font-family="Rubik,Arial,sans-serif" text-anchor="middle" fill="#6b6385">${s.year}</text></svg>`;
  return [k,['data:image/svg+xml,'+encodeURIComponent(svg),[220,260]]]}));""", flags=re.M)

# ---------- Joueurs ----------
RX(r"^const DEF=\[\n.*?\n\];\n", r"""const DEF=[
  {id:'anita',name:'Anita',nick:'Anita',color:'#ffc93c',emoji:'🧁',start:'cuisine',power:'Cœur de pâtissière',pdesc:'Une fois (rechargeable aux bornes 🔋), après ton lancer, relance le dé.'},
  {id:'benjamin',name:'Benjamin',nick:'Benjamin',color:'#4f8dff',emoji:'🍷',start:'salle',power:'Le maître d\'hôtel',pdesc:'Une fois (rechargeable aux bornes 🔋), choisis le prochain mini-jeu de fin de tour. Si tu le gagnes, ta récompense est doublée.'},
];
""", flags=re.S | re.M)
RX(r"^function newGame\(rounds\)\{\n.*?\n\}\n", r"""function newGame(rounds){
  S={v:3,round:1,maxRound:999,mgEvery:3,order:shuffle([0,1]),turnIdx:0,phase:'turn',forced:null,bizuDouble:false,lastGame:null,cur:null,over:false,firstAt:{},benita:false,
    players:DEF.map((d,i)=>({id:d.id,name:d.name,nick:d.nick,color:d.color,emoji:d.emoji,seat:i,avatar:AV[i]||null,ducks:5,pos:d.start,prev:null,bracelets:[],items:[],powerUsed:false,skip:false,slow:false,vip:false,water:false,wait:null}))};
}
""", flags=re.S | re.M)
RX(r"^const TAG=\{.*?\};$", "const TAG={anita:'Côté cuisine depuis 2010. Pâtissière, puis auxiliaire de puériculture.',benjamin:'Côté salle depuis 2010. Serveur, puis prof de service à Moûtiers.'};", flags=re.M)
R("Présentation du crew · ", "Les joueurs · ")
R("'Bénévole suivant ▶':'Ouvrez les portes ! 🎪'", "'Suivant ▶':'C\\'est parti ! 💞'")

# ---------- Plateau : dessin ----------
R('viewBox="-490 -170 2980 1520" width="2980" height="1520"', 'viewBox="-170 -60 3320 1680" width="3320" height="1680"', cnt=2)
R('width:2980px;height:1520px', 'width:3320px;height:1680px', cnt=2)
R('aria-label="Plateau du festival"', 'aria-label="Plateau de notre histoire"')
R('<radialGradient id="gloss"', '<pattern id="sand" width="80" height="80" patternUnits="userSpaceOnUse"><rect width="80" height="80" fill="#e6ad55"/><circle cx="20" cy="22" r="2.5" fill="#c98a3a"/><circle cx="60" cy="58" r="2" fill="#c98a3a"/><circle cx="48" cy="18" r="1.6" fill="#f6d08e"/></pattern>\n    <radialGradient id="gloss"')
R('<rect width="90" height="90" fill="#1c5233"/>', '<rect width="90" height="90" fill="#46a35c"/>')
R('stroke="#2b7046"', 'stroke="#5cbc72"', cnt=None)
R('fill="#2f7a4c"', 'fill="#63c378"', cnt=None)
R('fill="#16452a"', 'fill="#2f7d45"', cnt=None)
CUT('  let h=defs+`<rect x="${WORLD.x-400}"', '  // halo nocturne', r"""  let h=defs+`<rect x="${WORLD.x-400}" y="${WORLD.y-400}" width="${WORLD.w+800}" height="${WORLD.h+800}" fill="#1a6db5"/>`;
  for(let i=0;i<110;i++){const x=WORLD.x+sr()*WORLD.w,y=WORLD.y+sr()*WORLD.h;h+=`<path d="M${x.toFixed(0)} ${y.toFixed(0)} q14 -9 28 0 t28 0" stroke="#86c9ff" stroke-width="4" fill="none" stroke-linecap="round" opacity=".45"/>`}
  // la France
  h+=`<rect x="${FR.x-14}" y="${FR.y-14}" width="${FR.w+28}" height="${FR.h+28}" rx="124" fill="#efe0b0"/><rect x="${FR.x}" y="${FR.y}" width="${FR.w}" height="${FR.h}" rx="110" fill="url(#grass)"/>`;
  // l'Inde
  h+=`<rect x="${IN.x-14}" y="${IN.y-14}" width="${IN.w+28}" height="${IN.h+28}" rx="164" fill="#f6e6bb"/><rect x="${IN.x}" y="${IN.y}" width="${IN.w}" height="${IN.h}" rx="150" fill="url(#sand)"/>`;
  for(let i=0;i<40;i++)h+=`<ellipse cx="${(FR.x+90+sr()*(FR.w-180)).toFixed(0)}" cy="${(FR.y+90+sr()*(FR.h-180)).toFixed(0)}" rx="${(60+sr()*120).toFixed(0)}" ry="${(40+sr()*70).toFixed(0)}" fill="${sr()<.5?'#5cbc72':'#2f8a4a'}" opacity=".3"/>`;
  for(let i=0;i<14;i++)h+=`<ellipse cx="${(IN.x+90+sr()*(IN.w-180)).toFixed(0)}" cy="${(IN.y+90+sr()*(IN.h-180)).toFixed(0)}" rx="${(50+sr()*90).toFixed(0)}" ry="${(30+sr()*60).toFixed(0)}" fill="${sr()<.5?'#f2c47a':'#c98a3a'}" opacity=".35"/>`;
  // bordure d'arbres autour de la France
  const tree=(x,y,r)=>`<circle cx="${x}" cy="${(y+r*.35).toFixed(0)}" r="${r.toFixed(0)}" fill="#0c3a20" opacity=".45"/><circle cx="${x}" cy="${y}" r="${r.toFixed(0)}" fill="#1d7a42"/><circle cx="${(x-r*.3).toFixed(0)}" cy="${(y-r*.3).toFixed(0)}" r="${(r*.55).toFixed(0)}" fill="#2f9a5a"/>`;
  for(let i=0;i<130;i++){const side=i%4;let x,y;if(side===0){x=FR.x+60+sr()*(FR.w-120);y=FR.y+20+sr()*26}else if(side===1){x=FR.x+20+sr()*26;y=FR.y+60+sr()*(FR.h-120)}else if(side===2){x=FR.x+FR.w-46+sr()*26;y=FR.y+60+sr()*(FR.h-120)}else{x=FR.x+60+sr()*(FR.w-120);y=FR.y+FR.h-46+sr()*26}h+=tree(Math.round(x),Math.round(y),13+sr()*11)}
  // noms des pays
  h+=`<text x="1300" y="1512" text-anchor="middle" font-family="Bungee,Impact,sans-serif" font-size="54" fill="#fff" opacity=".35">FRANCE</text><text x="${IN.x+IN.w/2}" y="1505" text-anchor="middle" font-family="Bungee,Impact,sans-serif" font-size="54" fill="#fff" opacity=".45">INDE</text>`;
""")
R('  h+=`<rect x="${sx(-28)}" y="-118" width="${sx(2028)-sx(-28)}" height="1416" rx="80" fill="url(#vign)"/>`;\n', '')
RX(r"  // place de l'Envol\n  h\+=`<circle cx=\"\$\{RB\.x\}\".*?\n", '')
CUT('  // halos et faisceaux des scènes', '  // placettes pavées', r"""  // halos des grandes étapes
  for(const [k,id] of Object.entries(SCENE_NODE)){
    const n=N[id],c=SC[k].color,gx=n.x-WORLD.x,gy=n.y-WORLD.y,rx=140,ry=110;
    fxb+=`<div class="glowd" style="left:${gx-rx}px;top:${gy-ry}px;width:${2*rx}px;height:${2*ry}px;background:radial-gradient(closest-side,${c}55,${c}00);animation-delay:-${(sr()*2).toFixed(2)}s"></div>`;
  }
  if(S&&S.benita)fxb+=benitaCloud();
""")
CUT('  // petits détails : gobelets, poubelles, fleurs', '  gsvg.innerHTML=h;h=defs;', r"""  // petits détails : fleurs, buissons, palmiers
  const flower=(x,y,c)=>`<circle cx="${x}" cy="${y}" r="5" fill="${c}"/><circle cx="${x}" cy="${y}" r="2" fill="#fff6b0"/>`;
  const bush=(x,y)=>`<circle cx="${x}" cy="${y}" r="13" fill="#2e8a4a"/><circle cx="${x-5}" cy="${y-5}" r="6" fill="#4fb46c"/>`;
  const palm=(x,y)=>`<path d="M${x} ${y} q5 -30 -2 -56" stroke="#7a4a1c" stroke-width="8" fill="none" stroke-linecap="round"/><g transform="translate(${x-2} ${y-56})">${[0,60,120,180,240,300].map(a=>`<ellipse rx="26" ry="7" transform="rotate(${a}) translate(18 0)" fill="#2f9a4a"/>`).join('')}</g>`;
  let placed=0;for(let i=0;i<1800&&placed<160;i++){const x=Math.round(WORLD.x+sr()*WORLD.w),y=Math.round(WORLD.y+sr()*WORLD.h);if(!isFree(x,y,58))continue;placed++;const r=sr();
    h+=x>IN.x?(r<.5?palm(x,y):flower(x,y,['#ff8fb1','#ffd23f','#ff6a3d'][Math.floor(sr()*3)])):(r<.72?flower(x,y,['#ff8fb1','#ffd23f','#c9a7ff','#fff'][Math.floor(sr()*4)]):bush(x,y))}
""")
R("  if(x<sx(20)||x>sx(2000)||y<-90||y>1240)return false;", """  const inF=x>FR.x+70&&x<FR.x+FR.w-70&&y>FR.y+70&&y<FR.y+FR.h-70,inI=x>IN.x+70&&x<IN.x+IN.w-70&&y>IN.y+70&&y<IN.y+IN.h-70;if(!inF&&!inI)return false;
  for(const [e,ex,ey,es] of DECO_EMO)if(Math.hypot(x-ex,y-ey)<es*.75)return false;
  for(const n of Object.values(N))if(Math.hypot(x-n.x,y-n.y)<130)return false;""")
R("  for(const r of ROADS)for(let i=1;i<r.length;i++)if(segDist(", "  for(const r of [...ROADS,...FLY])for(let i=1;i<r.length;i++)if(segDist(")
CUT('/* [visuel, centre x, bas y, largeur, miroir] */', 'function decoBox(d)', 'const DECO=[];\n')
CUT('  // rond-point', '  // flèches aux embranchements', r"""  // vols en avion : pointillés au-dessus de la mer
  for(const r of FLY){const a=r[0],b=r[r.length-1];h+=`<path d="M${a[0]} ${a[1]} L${b[0]} ${b[1]}" stroke="#0b3a66" stroke-width="12" stroke-linecap="round" fill="none" opacity=".35" transform="translate(0 5)"/><path d="M${a[0]} ${a[1]} L${b[0]} ${b[1]}" stroke="#fff" stroke-width="8" stroke-dasharray="22 16" stroke-linecap="round" fill="none"/>`}
  // décors provisoires
  for(const [e,x,y,s] of DECO_EMO)h+=`<ellipse cx="${x}" cy="${y+s*.44}" rx="${s*.42}" ry="${s*.11}" fill="#000" opacity=".22"/><text x="${x}" y="${y}" font-size="${s}" text-anchor="middle" dominant-baseline="central">${e}</text>`;
""")
R('font-size="36" fill="${s.color}">♫</text></g>', 'font-size="42">${s.ico}</text></g>')
R("const w=s.name.length*12+30;", "const lb=s.name+' · '+s.year,w=lb.length*12+30;")
R('font-family="Bungee,Impact,sans-serif" font-size="17" fill="${s.color}">${s.name}</text>', 'font-family="Bungee,Impact,sans-serif" font-size="17" fill="${s.color}">${lb}</text>')
RX(r"^  \{const \[src,\[iw,ih\]\]=ARCH.*?\n", '', flags=re.M)

# ---------- Infos sur les cases ----------
RX(r"  if\(n\.t\.startsWith\('scene:'\)\)\{\n    const k=n\.t\.slice\(6\),s=SC\[k\];\n    const own=.*?\n  \}\n  if\(n\.t\.startsWith\('shop:'\)\)\{", r"""  if(n.t.startsWith('scene:')){
    const k=n.t.slice(6),s=SC[k];
    const own=S&&S.players?S.players.filter(p=>p.bracelets.includes(k)).map(p=>esc(p.nick)):[];
    return ask({plain:true,icon:`<img src="${BR_ART[k][0]}" alt="" style="width:min(220px,48vw)">`,title:`${s.name} · ${s.year}`,color:s.color,body:`<p>Grande étape : arrêt obligatoire, même avec un gros dé. Le premier arrivé attend l'autre, puis on vit le moment ensemble.</p>${s.soft||s.end?'':`<p>Un défi à deux désigne qui remporte le souvenir 📸.${own.length?` Souvenir remporté par ${own.join(' et ')}.`:''}</p>`}`,choices:[{label:'OK',value:1,cls:'primary'}]});
  }
  if(n.t.startsWith('shop:')){""")
R("const t=TY[n.t];", "const t=tyOf(n.t);")

# ---------- HUD et fiche joueur ----------
RX(r"let h=`<div class=\"round\$\{last\?' last':''\}\">.*?</div>`;", 'let h=`<div class="round"><small>Tour</small><b>${S.round}</b></div>`;')
R("meta.push(p.powerUsed?'⚡ utilisé':'⚡ dispo');", "if(p.wait)meta.push('⏳ attend');meta.push(p.powerUsed?'⚡ utilisé':'⚡ dispo');")
RX(r"const brs=SCENE_ORDER\.map\(k=>\{const has=p\.bracelets\.includes\(k\),s=SC\[k\];return .*?\}\)\.join\(''\);", "const brs=SCENE_ORDER.map(k=>{const has=p.bracelets.includes(k),s=SC[k];return `<div class=\"pdbr${has?' on':''}\"><img src=\"${BR_ART[k][0]}\" alt=\"\"><b>${s.name}</b><small>${has?'✅ Obtenu':s.year}</small></div>`}).join('');")
R("const st=[];", "const st=[];if(p.wait)st.push(`⏳ Attend à « ${SC[p.wait].name} »`);")

# ---------- Déroulé ----------
RX(r"^async function gameLoop\(\)\{\n.*?\n\}\n", r"""async function gameLoop(){
  while(!S.over){
    renderHUD();
    if(S.phase==='turn'){
      if(S.turnIdx===0){await camAll(500);banner(`Tour ${S.round}`,'#ffd23f');await sleep(1300)}
      while(S.turnIdx<S.players.length&&!S.over){
        const p=S.players[S.order[S.turnIdx]];
        S.cur=p.id;renderHUD();renderTokens();
        await playTurn(p);
        S.turnIdx++;save();
      }
      S.cur=null;S.phase=(!S.over&&S.round%(S.mgEvery||3)===0)?'minigame':'next';save();renderHUD();renderTokens();
    }
    if(S.phase==='minigame'&&!S.over){await camAll(500);await endRoundGame();S.phase='next';save()}
    if(S.phase==='next'&&!S.over){S.round++;S.turnIdx=0;S.phase='turn';save()}
  }
  await finale();
}
""", flags=re.S | re.M)
R("async function playTurn(p){\n  camOn(p,700);\n  await splash(p);", r"""async function playTurn(p){
  camOn(p,700);
  if(p.wait){
    const o=others(p)[0];
    await info('⏳',`${esc(p.nick)} attend ${esc(o.nick)}`,`Les grandes étapes se vivent à deux : tu patientes à « ${esc(SC[p.wait].name)} ». En attendant : +2 ${DUCK}.`,p.color);
    gain(p,2);save();return;
  }
  await splash(p);""")
R("if(!p.powerUsed&&p.id!=='jeje')", "if(!p.powerUsed&&p.id!=='anita')")
R("if(p.id==='jeje'&&!p.powerUsed){", "if(p.id==='anita'&&!p.powerUsed){")
RX(r"v=await ask\(\{icon:'🧙',title:`Tu as fait \$\{total\}`,body:'Panoramix peut sortir la potion de génépi : tu relances, et les deux autres boivent une gorgée\.',", "v=await ask({icon:'🧁',title:`Tu as fait ${total}`,body:'Cœur de pâtissière : tu peux relancer le dé, une seule fois.',")
R("{label:'🧪 Potion de génépi',value:'pot'}", "{label:'🧁 Relancer le dé',value:'pot'}")
RX(r"if\(v==='pot'\)\{p\.powerUsed=true;SFX\.drink\(\);await info\('🧪'.*?renderHUD\(\);total=await rollDice\(p,dice\)\}", "if(v==='pot'){p.powerUsed=true;SFX.fanfare();toast('🧁 Cœur de pâtissière : on relance !',p.color);renderHUD();total=await rollDice(p,dice)}")
R("const six=max===6?vals.filter(v=>v===6).length:0;", "const six=0;st(p,'six',max===6?vals.filter(v=>v===6).length:0);")
R("    p.prev=cur.id;p.pos=nx;", "    if(!nx)break;\n    p.prev=cur.id;p.pos=nx;")
R("    const node=N[nx];const last=i===n-1;\n    if(node.t.startsWith('scene:')&&!last)await passScene(p,node);", r"""    const node=N[nx];const last=i===n-1;
    if(node.t.startsWith('scene:')){const left=n-i-1;if(left>0){toast(`🛑 Arrêt obligatoire à « ${SC[node.t.slice(6)].name} »`,p.color);await sleep(500);toast(`${left} pas en trop : +${left} ${DUCK}`,p.color);gain(p,left,true)}break}""")
RX(r"^async function passScene\(p,node,\{landing=false,free=false\}=\{\}\)\{\n.*?\n\}\n", r"""async function passScene(p,node){
  const k=node.t.slice(6),s=SC[k],o=others(p)[0];
  if(p.wait===k)return;
  p.wait=k;renderHUD();save();
  if(!o||o.wait!==k){
    S.firstAt=S.firstAt||{};S.firstAt[k]=p.id;gain(p,3,true);SFX.fanfare();
    await info(s.ico,`${esc(p.nick)} arrive à « ${esc(s.name)} »`,`${s.year} · Premier arrivé : +3 ${DUCK}.<br>Les grandes étapes se vivent à deux : ${esc(p.nick)} attend ${esc(o.nick)} ici.`,s.color);
    return;
  }
  await etapeEvent(k);
}
async function etapeEvent(k){
  const s=SC[k],pl=[...S.players].sort((a,b)=>a.seat-b.seat);
  await camOn(pl[0],600);
  SFX.fanfare();setTimeout(SFX.fanfare,500);banner(`${s.name} · ${s.year}`,s.color);await sleep(1400);
  await ask({plain:true,icon:`<img src="${BR_ART[k][0]}" alt="" style="width:min(240px,46vw)">`,title:`${s.name} · ${s.year}`,color:s.color,body:`<p style="font-size:20px;line-height:1.45">${s.txt}</p>`,choices:[{label:s.end?'Voir la fin 💖':'Vivre ce moment',value:1,cls:'primary'}]});
  if(s.end){S.over=true;pl.forEach(p=>p.wait=null);save();return}
  if(s.soft)await benitaScene();
  else{
    const game=pick(DUEL_GAMES),m=MG[game];
    await info(m.i,`Défi de l'étape : ${m.n}`,`Le gagnant remporte le souvenir « ${esc(s.name)} » 📸, qui vaut ${BR_VAL} ${DUCK} en fin de partie. L'autre gagne 3 ${DUCK}.<br><small>${m.d}</small>`,s.color);
    const sc=await RUN[game](pl,{duel:true});
    const [a,b]=pl;let w;
    if(sc[a.id]===sc[b.id]){w=S.players.find(x=>x.id===(S.firstAt||{})[k])||a;await info('🤝','Égalité !',`Le souvenir revient au premier arrivé : ${esc(w.nick)}.`,s.color)}
    else w=sc[a.id]>sc[b.id]?a:b;
    const l=w===a?b:a;st(w,'duelW');
    await braceletShow(w,k);w.bracelets.push(k);renderHUD();
    gain(l,3);
    if(w.bracelets.length===SCENE_ORDER.length)await sixBracelets(w);
  }
  pl.forEach(p=>p.wait=null);renderHUD();save();
}
function benitaCloud(){const n=N.benita;return `<div class="bcloud" style="left:${n.x-WORLD.x-110}px;top:${575-WORLD.y-85}px"><span class="bcl">☁️</span><span class="bel">🐘</span></div>`}
async function benitaScene(){
  const w=document.createElement('div');w.id='benita';
  w.innerHTML=`<div class="bnin"><div class="bnsky"><span class="bncl">☁️</span><span class="bnel">🐘</span></div><p>${SC.benita.txt2}</p><button class="btn primary" id="bnok">Continuer le voyage, ensemble</button></div>`;
  document.body.appendChild(w);[392,494,587,784,587].forEach((f,i)=>tone(f,.6,'sine',.04,i*.5));
  await new Promise(r=>$('#bnok').onclick=r);w.classList.add('out');await sleep(600);w.remove();
  S.benita=true;const fx=$('#fxb');if(fx&&!fx.querySelector('.bcloud'))fx.insertAdjacentHTML('beforeend',benitaCloud());save();
}
async function souvenirCase(p,k){
  const s=SOUV[k],mine=s.who===p.id,v=mine?5:3;
  SFX.fanfare();
  await info(s.e,`${s.n} · ${s.y}`,`${s.d}<br><b>${mine?'C\'est ton souvenir':'Un souvenir partagé'} : +${v} ${DUCK}</b>`,'#ffd23f');
  gain(p,v);
}
""", flags=re.S | re.M)
R("<small>6 bracelets sur 6</small>", "<small>Album complet : ${SCENE_ORDER.length} souvenirs</small>")
R("Maître du festival", "Maître de notre histoire")
R("doivent désormais l'appeler", "doit désormais l'appeler")
R('style="--a:${i*60}deg"', 'style="--a:${i*360/SCENE_ORDER.length}deg"')
R("  if(t.startsWith('shop:')){await shop(p,t.slice(5),false);return}\n  switch(t){", r"""  if(t.startsWith('shop:')){await shop(p,t.slice(5),false);return}
  if(t.startsWith('souvenir:')){await souvenirCase(p,t.slice(9));return}
  switch(t){
    case 'avion':if(rnd(3)){await info('✈️','En vol',`Plateau-repas et hublot avec vue : +2 ${DUCK}.`,'#39a7d6');gain(p,2)}else{await info('✈️','Turbulences !',`Ton café se renverse sur ton voisin… −2 ${DUCK}.`,'#39a7d6');lose(p,2)}break;""")
RX(r"^async function navette\(p\)\{\n.*?\n\}\n", r"""async function navette(p){
  const id=nearestMissing(p);if(!id){toast('Aucune étape devant toi',p.color);return}
  const k=N[id].t.slice(6);
  await info('🚌','Navette',`Direction la prochaine grande étape : ${esc(SC[k].name)} · ${SC[k].year}.`,'#7fe8ff');
  p.prev=null;p.pos=id;renderTokens();await camOn(p,600);
  await passScene(p,N[id]);
}
""", flags=re.S | re.M)
R("if(t.startsWith('scene:')&&!p.bracelets.includes(t.slice(6)))return nx;", "if(t.startsWith('scene:'))return nx;")
R("  if(p.id==='bizu'){", "  if(p.id==='benjamin'){")
R("title:'Le créateur',body:'Choisis le mini-jeu de fin de tour.", "title:'Le maître d\\'hôtel',body:'Choisis le prochain mini-jeu de fin de tour.")
R("toast(`🎲 Bizu impose : ${MG[g].n}`,p.color)", "toast(`🍷 Benjamin impose : ${MG[g].n}`,p.color)")
R("if(r>0&&S.bizuDouble&&p.id==='bizu'&&rank===0)r*=2;", "if(r>0&&S.bizuDouble&&p.id==='benjamin'&&rank===0)r*=2;")
R("Récompense doublée pour Bizu s\\'il gagne", "Récompense doublée pour Benjamin s\\'il gagne")
R("  if(p.pos==='camp'||N[p.pos].t==='duel')return;", "  const ct=N[p.pos].t;if(ct.startsWith('scene:')||ct==='start'||ct==='duel')return;")
RX(r"  const bj=\[p\.id,opp\.id\]\.sort\(\)\.join\(\)==='benoit,jeje';\n  let game=pick\(\[.*?\]\);\n  if\(bj&&WHO\.length>=3&&!S\.bjDuel\)\{game='quiest';S\.bjDuel=true\}\n", "  let game=pick(DUEL_GAMES);\n")
R("async function chooseTarget(p,title,cancel=true){", "async function chooseTarget(p,title,cancel=true){\n  if(others(p).length===1&&!cancel)return others(p)[0];")
R("  const i=await spinWheel(opp.map(o=>({t:o.nick,c:o.color})),'Roue de la fortune · 1 / 2 : qui est visé ?');", "  const i=opp.length>1?await spinWheel(opp.map(o=>({t:o.nick,c:o.color})),'Roue de la fortune · 1 / 2 : qui est visé ?'):0;")

# ---------- Mini-jeux ----------
RX(r"^  reflexe:\{n:'Lumière de scène'.*?$", "  reflexe:{n:'Coup de foudre',i:'💘',d:'Buzzez dès que le cœur s\\'allume. Faux départ : bloqué pour la manche. 3 manches.'},", flags=re.M)
RX(r"^  aspi:\{n:'Aspiration'.*?$", "  aspi:{n:'Fouette la crème',i:'🥣',d:'Tapotez votre zone le plus vite possible pendant 6 secondes.'},", flags=re.M)
R("d:'Comme au Paléo : jouez avec vos mains", "d:'Jouez avec vos mains")
R("  defi:{n:'Défi IRL',i:'🎤',", "  defi:{n:'Défi à deux',i:'💞',")
R("MG.mime.sec='irl';MG.agent.sec='irl';MG.defi.sec='irl';", "MG.mime.sec='irl';MG.agent.sec='irl';MG.defi.sec='irl';\nconst DUEL_GAMES=['reflexe','shifumi','corde','chrono','aspi'];\nfor(const k of Object.keys(MG))if(!['reflexe','aspi','shifumi','chrono','corde','dessin','theme','interdit','defi'].includes(k))delete MG[k];")
R("mgOpen('Lumière de scène','💡')", "mgOpen('Coup de foudre','💘')")
R("mgOpen('Aspiration','🌀')", "mgOpen('Fouette la crème','🥣')")
R("mgOpen('Défi IRL','🎤',true)", "mgOpen('Défi à deux','💞',true)")
R("""<div class="stg${r===1?' belle':''}" id="light"><img src="${r===1?BELLE_FRONT:DECO_ART.grande[0]}" alt=""><i class="bm b1"></i><i class="bm b2"></i><i class="bm b3"></i><i class="bm b4"></i></div><div class="hint" id="hint">Attendez que ${r===1?'Belleville':'la Grande Scène'} s'allume…</div>""",
  """<div class="rheart" id="light">🤍</div><div class="hint" id="hint">Attendez que le cœur s'allume…</div>""")
R("light.classList.add('on');tone(1046,.25,'square',.08);", "light.classList.add('on');light.textContent='❤️';tone(1046,.25,'square',.08);")
S = S.replace("la scène s'allume", "le cœur s'allume").replace("la scène s\\'allume", "le cœur s\\'allume")
R("function playVid(src,txt,at,max=11000){return new Promise(res=>{", "function playVid(src,txt,at,max=11000){if(!src)return Promise.resolve();return new Promise(res=>{")

# ---------- Fin de partie ----------
R("  await playVid(CREW_VID,'Fin du festival !',4.5);\n", "")
R('<div class="logo">Fin du festival<span>Les lumières se rallument</span></div>', '<div class="logo">Et la suite…<span>2010 → 2026, et ce n\'est que le début</span></div>')
R("remporte le Paléo Party !", "remporte la partie !")
RX(r"^    \['🍺','Plus gros buveur'.*?\n", '', flags=re.M)
RX(r"^    \['🥃','Victime du shooter'.*?\n", '', flags=re.M)
R("['🍺','Gorgées (environ)','gorg'],", "")
R('<p class="tag">Les Aspirators peuvent aller ramasser les gobelets. 🧹</p>', '<p class="tag">Merci pour ces 16 ans d\'histoire. La suite, on l\'écrit ensemble. ❤️</p>')

# ---------- Règles ----------
RX(r"^function rules\(\)\{\n.*?\n\}\n", r"""function rules(){
  return ask({icon:'📖',title:'Les règles',wide:true,body:`<div class="rules">
  <p><b>But :</b> revivre votre histoire, de 2010 à aujourd'hui, et finir avec le plus de macarons ${DUCK}. Chaque souvenir 📸 vaut ${BR_VAL} macarons en fin de partie, et l'album complet (${SCENE_ORDER.length} souvenirs) rapporte ${BR_BONUS} macarons de bonus.</p>
  <p><b>Le plateau avance</b> du lycée hôtelier de Challes-les-Eaux jusqu'en 2026. Anita part côté cuisine, Benjamin côté salle. Les voyages en Inde se font en avion ✈️.</p>
  <p><b>Les grandes étapes 🛑 :</b> arrêt obligatoire, même avec un gros dé. Chaque pas en trop rapporte 1 macaron. Le premier arrivé gagne 3 macarons et attend l'autre (+2 macarons par tour d'attente). Une fois réunis, on vit le moment ensemble, puis un défi à deux désigne qui remporte le souvenir. En cas d'égalité, il revient au premier arrivé.</p>
  <p><b>Les cases souvenirs 📸</b> (le fournil, l'escalier, prof à Moûtiers, le diplôme, le concours, l'hôpital) : +3 macarons, +5 si c'est ton souvenir.</p>
  <p><b>Trois boutiques :</b> la pâtisserie (dés en plus), le comptoir (embouteillage, petit larcin) et la boutique souvenirs (porte-bonheur, navette). On achète en passant devant.</p>
  <p><b>Pouvoirs</b> (une fois, puis rechargeables sur les cases 🔋) : Anita peut relancer son dé, Benjamin choisit le prochain mini-jeu et double sa récompense s'il le gagne.</p>
  <p><b>Mini-jeux :</b> tous les 3 tours, un mini-jeu tiré à la roulette.</p>
  <p><b>Mini-jeux à buzzer :</b> la tablette est à plat entre vous deux. Anita buzze à gauche, Benjamin à droite.</p>
  <p><b>🗺️</b> en haut à droite affiche tout le plateau. Pincez pour zoomer, glissez un doigt pour vous déplacer. Touchez une case pour voir son effet.</p>
  </div>`,plain:true,choices:[{label:'Compris',value:1,cls:'primary'}]});
}
""", flags=re.S | re.M)

# ---------- Accueil ----------
R("const sil=['bizu','benoit','jeje']", "const sil=['anita','benjamin']")
R('<img src="${LOGO}" alt="Logo Team Padre"><div class="hmtitle">PALÉO PARTY</div><div class="hmsub">LE JEU DES ASPIRATORS</div>', '<img src="${LOGO}" alt=""><div class="hmtitle">NOTRE HISTOIRE</div><div class="hmsub">ANITA &amp; BENJAMIN · DEPUIS 2010</div>')
R("<small>Partie en cours · tour ${saved.round}/${saved.maxRound}</small>", "<small>Partie en cours · tour ${saved.round}</small>")
CUT("    body=head('Jeu de plateau')+", "  }else if(TVIEW==='extras'){", r"""    body=head('Jeu de plateau')+`<div class="sbpanel"><h3 class="sbh">🗺️ De Challes-les-Eaux à aujourd'hui</h3><p class="tag" style="font-size:17px">10 grandes étapes, de 2010 à 2026, avec trois voyages en Inde. Comptez environ 1 h 30.</p>
      <div class="tgrid2"><button class="ttile big tred" id="bNew"><span class="ti" style="font-size:56px">💞</span><b>NOUVELLE PARTIE</b></button>
      ${saved?`<button class="ttile big tgreen" id="bResume"><span class="ti" style="font-size:56px">▶️</span><b>REPRENDRE</b><small>Tour ${saved.round}</small></button>`:''}</div></div>`;
""")
R("<h3>🃏 Memory du crew <small>", "<h3>🃏 Memory <small>")
R("🎵 Hymne Aspirator", "🎵 Musique du menu")
R("L'hymne « Paléo 2K26 » joue sur les menus. Tu peux le remplacer pour cette tablette.", "Une musique peut jouer sur les menus. Charge-la pour cette tablette.")
R("saved.v!==2", "saved.v!==3")
CUT("  if(fresh){\n    await playVid(INTRO_VID", "  await gameLoop();", r"""  if(fresh){
    await presentCrew();
    await ask({icon:'💞',title:'Bienvenue dans Notre Histoire !',color:'#ff8fb1',body:`<p style="font-size:20px;line-height:1.45">De Challes-les-Eaux en 2010 jusqu'à aujourd'hui : revivez votre histoire, étape par étape.</p><p style="font-size:18px;line-height:1.45">🛑 À chaque <b>grande étape</b>, on s'arrête et on attend l'autre. Puis un défi à deux désigne qui remporte le <b>souvenir</b> 📸.<br>🧁 Gagnez un max de <b>macarons</b> ${DUCK} : chaque souvenir en vaut ${BR_VAL} à la fin.</p>`,choices:[{label:'C\'est parti !',value:1,cls:'primary'}]});
    await info('🎡','Qui commence ?','La roue va désigner qui joue en premier.','#ffd23f');
    {const k=await spinWheel(S.players.map(p=>({t:p.nick,c:p.color})),'Qui joue en 1er ?');S.order=[k,1-k];save()}
    const ord=S.order.map(i=>S.players[i]);
    await info('💋',`${esc(ord[1].nick)} joue en 2e`,`Pour se consoler… un bisou de ${esc(ord[0].nick)} !`,ord[1].color);
    await ask({plain:true,icon:'🎓',title:'Rentrée 2010 au lycée hôtelier',body:`<p>Anita démarre côté cuisine, Benjamin côté salle. Chacun part avec 5 ${DUCK}.</p>`,choices:[{label:'En route !',value:1,cls:'primary'}]});
    if(hymn)hymn.pause();
  }
""")

# Plus d'écran « C'est bu ! » automatique
R("if(!plain&&choices.length===1&&/gorg", "if(false&&!plain&&choices.length===1&&/gorg")

# ---------- Styles ajoutés ----------
R("</style>", r""".rheart{font-size:min(34vh,220px);line-height:1;transition:transform .12s}
.rheart.on{transform:scale(1.18)}
#benita{position:fixed;inset:0;z-index:80;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 35%,#2b3f7a 0%,#0b1020 75%);animation:bnfade .8s ease}
#benita.out{opacity:0;transition:opacity .6s}
@keyframes bnfade{from{opacity:0}}
.bnin{text-align:center;max-width:680px;padding:20px}
.bnsky{position:relative;height:250px}
.bncl{position:absolute;left:50%;top:0;transform:translateX(-50%);font-size:170px;line-height:1;opacity:0;animation:bnshow 2.4s ease 1.6s forwards}
.bnel{position:absolute;left:50%;top:170px;transform:translateX(-50%);font-size:90px;line-height:1;opacity:0;animation:bnup 3.2s ease .4s forwards}
@keyframes bnshow{to{opacity:1}}
@keyframes bnup{0%{top:190px;opacity:0}30%{opacity:1}100%{top:46px;opacity:1}}
.bnin p{font-size:24px;line-height:1.5;color:#e6ecff;margin:10px 0 24px}
.bcloud{position:absolute;width:220px;height:170px;pointer-events:none;animation:bcf 6s ease-in-out infinite}
.bcloud .bcl{position:absolute;left:0;top:0;font-size:150px;line-height:1}
.bcloud .bel{position:absolute;left:66px;top:30px;font-size:64px;line-height:1}
@keyframes bcf{50%{transform:translateY(-14px)}}
</style>""")

# ---------- Remplacements de vocabulaire (en dernier) ----------
for a, b in [("Canard bleu", "Case bleue"), ("Canard rouge", "Case rouge"),
             ("Bracelet VIP", "Porte-bonheur"), ("bracelet VIP", "porte-bonheur"),
             ("Le VIP", "Le porte-bonheur"), ("le VIP", "le porte-bonheur"),
             ("bracelet", "souvenir"), ("Bracelet", "Souvenir"),
             ("canards", "macarons"), ("Canards", "Macarons"), ("canard", "macaron"), ("Canard", "Macaron"),
             ("🦆", "🧁"), ("🎟️", "📸"), ("🎫", "🍀"), ("Radio Paléo", "Radio"),
             ("length===6", "length===SCENE_ORDER.length"), ("}/6", "}/${SCENE_ORDER.length}")]:
    S = S.replace(a, b)

open(os.path.join(BASE, 'src/game_nh2.html'), 'w', encoding='utf-8').write(S)
print('partie 2 OK')
