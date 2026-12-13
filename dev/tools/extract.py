import re,sys,json,os
src=sys.argv[1]; out=sys.argv[2]
s=open(src,encoding='utf-8').read()
cnt=[0]; os.makedirs(out+'/blobs',exist_ok=True)
def rep(m):
    cnt[0]+=1
    open(out+'/blobs/B64_%d.txt'%cnt[0],'w').write(m.group(2))
    return m.group(1)+'<<B64_%d>>'%cnt[0]
s2=re.sub(r'(data:[a-z0-9/+.-]+;base64,)([A-Za-z0-9+/=]{200,})',rep,s)
open(out+'/src/game.html','w',encoding='utf-8').write(s2)
print(cnt[0])
