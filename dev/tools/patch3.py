# Notre Histoire, partie 3 : les tenues qui changent au fil des étapes.
import re, sys, os
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(BASE, 'src/game_nh2.html'), encoding='utf-8').read()
def R(old, new, cnt=1):
    global S
    n = S.count(old)
    if n != cnt: sys.exit(f'R: {n} occurrence(s) au lieu de {cnt} pour : {old[:100]!r}')
    S = S.replace(old, new)

OUT = ['a_lycee','a_patiss','a_fournil','a_sari','a_mariee','a_voyage','a_cles','a_maman','a_puer','a_mottai','b_lycee','b_hotel','b_sherwani','b_costume','b_voyage','b_cles','b_papa','b_prof','b_kurta','b_concours']
oart = ','.join(f"{k}:{{head:'data:image/webp;base64,<<ASSET:{k}_head.webp>>',full:'data:image/webp;base64,<<ASSET:{k}_full.webp>>'}}" for k in OUT)
S = re.sub(r'^(const ART=.*?)$', lambda m: m.group(1) + f"""
/* Tenues : chaque étape (ou case souvenir) peut changer la tenue d'un joueur. Une étape absente garde la tenue précédente. */
const OART={{{oart}}};
OART.a_robe=ART.anita;OART.b_base=ART.benjamin;
const OUTFIT={{
  anita:{{start:'a_lycee',motte:'a_patiss',fournil:'a_fournil',verdun:'a_robe',mariageinde:'a_sari',mariagefr:'a_mariee',inde2020:'a_voyage',cles:'a_cles',luna:'a_maman',mottai:'a_mottai',de2024:'a_puer',fin:'a_robe'}},
  benjamin:{{start:'b_lycee',motte:'b_hotel',verdun:'b_base',mariageinde:'b_sherwani',mariagefr:'b_costume',inde2020:'b_voyage',cles:'b_cles',luna:'b_papa',prof:'b_prof',mottai:'b_kurta',de2024:'b_prof',concours:'b_concours',fin:'b_base'}},
}};""", S, count=1, flags=re.M)
R("const SCENE_NODE=Object.fromEntries(Object.keys(SC).map(k=>[k,k]));", """const SCENE_NODE=Object.fromEntries(Object.keys(SC).map(k=>[k,k]));
/* Pour chaque case : la suite des étapes déjà traversées depuis le départ */
const TRIG={};
(function(){const go=(id,tr)=>{const n=N[id],t=n.t;const k=t==='start'?'start':t.startsWith('scene:')?t.slice(6):t.startsWith('souvenir:')?t.slice(9):null;const nt=k?[...tr,k]:tr;if(TRIG[id]&&TRIG[id].length>=nt.length)return;TRIG[id]=nt;for(const nx of n.next)go(nx,nt)};go('cuisine',[]);go('salle',[])})();""")
R("const headOf=p=>p.avatar||(ART[p.id]&&ART[p.id].head)||null;", "function artOf(p){const o=OUTFIT[p.id],tr=p.pos&&TRIG[p.pos];if(o&&tr)for(let i=tr.length-1;i>=0;i--){const a=o[tr[i]];if(a&&OART[a])return OART[a]}return ART[p.id]||{}}\nconst headOf=p=>p.avatar||artOf(p).head||null;")
R("const fullOf=p=>p.avatar?null:(ART[p.id]&&ART[p.id].full)||null;", "const fullOf=p=>p.avatar?null:artOf(p).full||null;")
R("    const el=$('#tok-'+p.id);\n    el.style.transform", "    const el=$('#tok-'+p.id);\n    {const im=el.querySelector('.tc img'),hd=headOf(p);if(im&&hd&&im.getAttribute('src')!==hd)im.setAttribute('src',hd)}\n    el.style.transform")
R("    if(!nx)break;\n    p.prev=cur.id;p.pos=nx;", "    if(!nx)break;\n    const oa=artOf(p);\n    p.prev=cur.id;p.pos=nx;")
S2 = re.sub(r"(\n    p\.prev=cur\.id;p\.pos=nx;[^\n]*\n)", lambda m: m.group(1) + "    if(artOf(p)!==oa&&!p.avatar)toast(`<img src=\"${headOf(p)}\" alt=\"\" style=\"width:34px;height:34px;border-radius:50%;vertical-align:middle\"> Nouvelle tenue pour ${esc(p.nick)} !`,p.color);\n", S, count=1)
if S2 == S: sys.exit('toast tenue : point d\'insertion introuvable')
S = S2
open(os.path.join(BASE, 'src/game_nh3.html'), 'w', encoding='utf-8').write(S)
print('partie 3 OK')
