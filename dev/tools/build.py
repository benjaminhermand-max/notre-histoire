# Assemble dist/index.html : réinjecte les médias (blobs Paléo gardés + assets du nouveau jeu).
import re, os, base64, sys
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(BASE, 'src/game_nh.html'), encoding='utf-8').read()
def blob(m): return open(os.path.join(BASE, 'blobs', 'B64_%s.txt' % m.group(1))).read()
def asset(m): return base64.b64encode(open(os.path.join(BASE, 'assets', m.group(1)), 'rb').read()).decode()
s = re.sub(r'<<B64_(\d+)>>', blob, s)
s = re.sub(r'<<ASSET:([^>]+)>>', asset, s)
left = re.findall(r'<<(?:B64_\d+|ASSET:[^>]+)>>', s)
if left: sys.exit('placeholders restants : %s' % left[:5])
os.makedirs(os.path.join(BASE, 'dist'), exist_ok=True)
open(os.path.join(BASE, 'dist/index.html'), 'w', encoding='utf-8').write(s)
print('index.html : %.2f Mo' % (len(s.encode()) / 1e6))
