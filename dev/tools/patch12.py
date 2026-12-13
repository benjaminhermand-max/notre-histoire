# Notre Histoire, partie 12 : même case = une carte du soir pour vous deux ; les souvenirs se racontent aussi en passant.
import sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh11.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

# ---- Même case : en mode à deux, une carte Kama-sutra au hasard pour après la partie
R("async function coqDefi(p,force){", "async function coqDefi(p,force,duo){")
R("<span>pour ${esc(p.nick)}</span>", "<span>${duo?'pour vous deux':'pour '+esc(p.nick)}</span>")
R("if(kama){B.push(['keep',`💾 Gardée pour ce soir · +3 ${DUCK}`,'primary']);", "if(kama){B.push(['keep',duo?'💾 Gardée pour ce soir':`💾 Gardée pour ce soir · +3 ${DUCK}`,'primary']);")
R("else if(res==='keep'){S.coq.kama.push({n:card.n,t:card.t,i:card.i});toast(`🔥 ${esc(card.n)} : gardée pour ce soir`,'#ff3d7f');gain(p,3)}",
  "else if(res==='keep'){S.coq.kama.push({n:card.n,t:card.t,i:card.i});toast(`🔥 ${esc(card.n)} : gardée pour ce soir`,'#ff3d7f');if(!duo)gain(p,3)}")
R("  gain(p,2);gain(o,2);\n}", "  gain(p,2);gain(o,2);\n  if(COQ.on&&COQ.d.k.some((c,i)=>!((S.coq&&S.coq.used)||[]).includes('k'+i)))await coqDefi(p,'k',true);\n}")

# ---- Les cases souvenir se racontent aussi quand on passe devant (une fois par partie, sans macarons)
R("else if(node.t.startsWith('shop:')&&!last)await shop(p,node.t.slice(5),true);",
  "else if(node.t.startsWith('shop:')&&!last)await shop(p,node.t.slice(5),true);\n    else if(node.t.startsWith('souvenir:')&&!last)await souvenirPass(p,node.t.slice(9));")
R("async function souvenirCase(p,k){", """async function souvenirPass(p,k){
  S.souvSeen=S.souvSeen||{};if(S.souvSeen[k])return;S.souvSeen[k]=1;save();
  const s=SOUV[k];
  await info(placeIc(k,`<span class="plduo">${souvArt(k,p.pos)}</span>`)||s.e,`${s.n} · ${s.y}`,`${s.d}<br><small>${esc(p.nick)} passe devant sans s'arrêter : les macarons, c'est pour celui qui s'arrête dessus.</small>`,'#ffd23f');
}
async function souvenirCase(p,k){
  S.souvSeen=S.souvSeen||{};S.souvSeen[k]=1;""")

open(os.path.join(BASE, 'src/game_nh.html'), 'w', encoding='utf-8').write(S)
print('patch12 ok')
