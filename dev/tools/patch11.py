# Notre Histoire, partie 11 : les cases souvenir savent à qui elles appartiennent (Anita, Benjamin ou vous deux).
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh10.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# Case souvenir : son propriétaire (ou vous deux), dans sa tenue de l'époque, et les bons points
R("""async function souvenirCase(p,k){
  const s=SOUV[k],mine=s.who===p.id,v=mine?5:3;
  SFX.fanfare();
  await info(placeIc(k,rx(p,mine?'surprise':'bravo'))||s.e,`${s.n} · ${s.y}`,`${s.d}<br><b>${mine?'C\\'est ton souvenir':'Un souvenir partagé'} : +${v} ${DUCK}</b>`,'#ffd23f');
  gain(p,v);
}""", """/* À qui appartient un souvenir : son propriétaire, ou les deux */
function souvOwners(k){const s=SOUV[k];return s.who?S.players.filter(q=>q.id===s.who):[...S.players].sort((a,b)=>a.seat-b.seat)}
function souvArt(k,at){return souvOwners(k).map(q=>{const a=artOf({...q,pos:at});return a.full?`<img src="${a.full}" alt="">`:''}).join('')}
async function souvenirCase(p,k){
  const s=SOUV[k],own=s.who?S.players.find(q=>q.id===s.who):null,mine=!!own&&own.id===p.id;
  SFX.fanfare();
  let msg;
  if(!own)msg=`<b>Un souvenir à vous deux : +5 ${DUCK} pour ${esc(p.nick)}.</b>`;
  else if(mine)msg=`<b>C'est ton souvenir, ${esc(p.nick)} : +5 ${DUCK}.</b>`;
  else msg=`<b>C'est le souvenir de ${esc(own.nick)}.</b> ${esc(p.nick)} ${own.id==='anita'?'la':'le'} félicite : +3 ${DUCK} pour ${esc(p.nick)}, +2 ${DUCK} pour ${esc(own.nick)}.`;
  await info(placeIc(k,`<span class="plduo">${souvArt(k,p.pos)}</span>`)||s.e,`${s.n} · ${s.y}`,`${s.d}<br>${msg}`,'#ffd23f');
  if(!own||mine)gain(p,5);else{gain(p,3);gain(own,2)}
}""")

# Infos de la case souvenir (quand on la touche sur le plateau)
R("""if(n.t.startsWith('souvenir:')&&PLACE[n.t.slice(9)]){const k=n.t.slice(9),s=SOUV[k];return ask({plain:true,icon:placeIc(k,`<span class="plce">${s.e}</span>`),title:`${s.n} · ${s.y}`,color:'#ffd23f',body:`<p>${s.d} S'arrêter dessus : +3 macarons, +5 si c'est ton souvenir.</p>`,choices:[{label:'OK',value:1,cls:'primary'}]})}""",
  """if(n.t.startsWith('souvenir:')&&PLACE[n.t.slice(9)]){const k=n.t.slice(9),s=SOUV[k],own=s.who&&S&&S.players?S.players.find(q=>q.id===s.who):null;
    const rule=own?`Le souvenir de ${esc(own.nick)}. S'arrêter dessus : +5 macarons pour ${esc(own.nick)}. Si c'est l'autre, +3 pour lui ou elle et +2 pour ${esc(own.nick)}.`:`Un souvenir à vous deux. S'arrêter dessus : +5 macarons.`;
    return ask({plain:true,icon:placeIc(k,S&&S.players&&S.players.length?`<span class="plduo">${souvArt(k,id)}</span>`:`<span class="plce">${s.e}</span>`),title:`${s.n} · ${s.y}`,color:'#ffd23f',body:`<p>${s.d}</p><p><small>${rule}</small></p>`,choices:[{label:'OK',value:1,cls:'primary'}]})}""")
R("d:s.d+' S\\'arrêter dessus : +3 macarons, +5 si c\\'est ton souvenir.'}", "d:s.d+(s.who?' S\\'arrêter dessus : +5 macarons pour '+(s.who==='anita'?'Anita':'Benjamin')+', +3 pour l\\'autre (et +2 pour '+(s.who==='anita'?'Anita':'Benjamin')+').':' Souvenir à deux : +5 macarons.')}")

CSS = """
.plco .plduo{display:flex;align-items:flex-end;height:100%;gap:0}
.plco .plduo img{height:100%!important;width:auto!important}
.plco .plduo img+img{margin-left:-18%}
"""
i = S.index('</style>'); S = S[:i] + CSS + S[i:]
# ---- Français : « d'Anita » et non « de Anita »
R("/* À qui appartient un souvenir : son propriétaire, ou les deux */", "/* « de » ou « d' » devant un prénom */\nfunction deN(n){return (/^[aeiouyhâàéèêëîïôöûüAEIOUYHÂÀÉÈÊËÎÏÔÖÛÜ]/.test(n)?'d\\'':'de ')+n}\n/* À qui appartient un souvenir : son propriétaire, ou les deux */")
R("C'est le souvenir de ${esc(own.nick)}.", "C'est le souvenir ${deN(esc(own.nick))}.")
R("Le souvenir de ${esc(own.nick)}.", "Le souvenir ${deN(esc(own.nick))}.")
R("Pour se consoler… un bisou de ${esc(ord[0].nick)} !", "Pour se consoler… un bisou ${deN(esc(ord[0].nick))} !")
R("toast(`🔋 Pouvoir de ${esc(p.nick)} rechargé`", "toast(`🔋 Pouvoir ${deN(esc(p.nick))} rechargé`")
R("`Le pouvoir de ${esc(p.nick)} est rechargé", "`Le pouvoir ${deN(esc(p.nick))} est rechargé")

# ---- Arrivée sur une grande étape : on voit la nouvelle tenue (et les deux tenues pour le défi)
R("/* « de » ou « d' » devant un prénom */", "/* La tenue du joueur à l'endroit où il se trouve */\nfunction outfitImg(p){const a=artOf(p);return a.full?`<img src=\"${a.full}\" alt=\"\">`:(rx(p,'bravo')||'')}\n/* « de » ou « d' » devant un prénom */")
R("await info(placeIc(k,rx(p,'bravo'))||s.ico,`${esc(p.nick)} arrive à", "await info(placeIc(k,outfitImg(p))||s.ico,`${esc(p.nick)} arrive à")
R("await info(rx2(pl[0],pl[1],'boxe')||m.i,`Défi de l'étape : ${m.n}`", "await info(`<div class=\"vsduo\">${outfitImg(pl[0])}<b>VS</b>${outfitImg(pl[1])}</div>`,`Défi de l'étape : ${m.n}`")
CSS3 = """
.vsduo{display:flex;align-items:flex-end;justify-content:center;gap:10px}
.vsduo img{height:min(30vh,220px);width:auto;filter:drop-shadow(0 8px 14px #0007);animation:rxpop .5s cubic-bezier(.3,1.5,.5,1)}
.vsduo img:last-child{transform:scaleX(-1)}
.vsduo b{font-family:var(--display);font-size:clamp(28px,6vh,44px);color:#ff4d5e;align-self:center;text-shadow:0 3px 0 #0008}
"""
i = S.index('</style>'); S = S[:i] + CSS3 + S[i:]

open(os.path.join(BASE, 'src/game_nh11.html'), 'w', encoding='utf-8').write(S)
print('patch11 ok')
