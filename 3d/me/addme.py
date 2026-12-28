# 내 캐릭터(me/game.npz)를 게임 모형 묶음에 더함
import json,gzip,numpy as np
d=gzip.open('pack_bak199.gz').read();n=int.from_bytes(d[:4],'little');h=json.loads(d[4:4+n]);D=bytearray(d[(4+n+3)&~3:]);G=np.load('../me/game.npz')
def put(a):
    while len(D)%4:D.append(0)
    o=len(D);D.extend(a.tobytes());return [o,a.size]
P=G['p'];lo=P.min(0);sz=P.max(0)-lo;m=h['mage'];b=[*map(float,lo),*map(float,sz)]
h['me']=dict(b=b,p=put(np.round((P-lo)/sz*65535).astype(np.uint16).ravel()),n=put(np.round(G['n']*127).astype(np.int8).ravel()),c=put(np.round(G['c']*255).astype(np.uint8).ravel()),i=put(G['i'].astype(np.uint16)),j=put(G['j'].astype(np.uint8).ravel()),w=put(G['w'].astype(np.uint8).ravel()),B=m['B'],J=m['J'],V=m['V'],hum=1)
j=json.dumps(h,separators=(',',':')).encode();o=len(j).to_bytes(4,'little')+j;o+=b'\0'*(((len(o)+3)&~3)-len(o))+bytes(D)
open('pack.gz','wb').write(gzip.compress(o,9,mtime=0));print(len(open('pack.gz','rb').read()))
