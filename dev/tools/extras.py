# Détoure les images isolées : Luna, Benita, macarons, dos de carte.
import sys
sys.path.insert(0, 'tools')
from detour import detour
for name, f, h in [('luna_today','a48c126b',520),('luna_bebe','24683493',420),('luna_mottai','059f3ca2',420),
                   ('benita_nuage','1e3d0d0e',420),('benita_salut','fc402fae',420),
                   ('macaron','d0585aeb',96),('macarons_pile','a7af3121',300),('carte_dos','f95cf96d',520)]:
    print(name, detour(f'/mnt/user-data/uploads/{f}-image.png', f'assets/{name}.webp', h, border=11))
