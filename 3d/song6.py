import songs
from songs import *
S=[]
# 6 펫 대격돌: 통통 튀는 보드게임 한 판
t=T('duel',126,4,"C C F G C Am Dm G  C C F G Am F G C  F G Em Am F G C C  Am Em F C Dm G C G",21)
t.ins('ma',12,92,50,55);t.ins('pz',45,86,76,55);t.ins('cl',71,74,58,60);t.ins('fl',72,62,82,70);t.ins('uk',24,66,40,45);t.ins('bn',70,72,66,50);t.ins('cb',32,82,64,35);t.ins('gl',9,38,92,85);t.ins('ac',21,40,72,60);t.ins('dr',0,72,64,40)
A="E5:.5 G5:.5 C6:.5 G5:.5 E5:1 r:1 | D5:.5 E5:.5 G5:.5 E5:.5 C5:1 r:1 | F5:.5 A5:.5 C6:.5 A5:.5 F5:1 A5:1 | G5:1 D5:.5 G5:.5 B5:1 r:1 | E5:.5 G5:.5 C6:.5 G5:.5 E5:1 r:.5 G5:.5 | A5:.5 C6:.5 E6:.5 C6:.5 A5:1 r:1 | D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 E5:.5 F5:1 | G5:.5 F5:.5 E5:.5 D5:.5 G5:1 r:1"
A2="E5:.5 G5:.5 C6:.5 G5:.5 E5:1 r:1 | D5:.5 E5:.5 G5:.5 E5:.5 C5:1 r:1 | F5:.5 A5:.5 C6:.5 A5:.5 F5:1 A5:1 | G5:1 D5:.5 G5:.5 B5:1 r:1 | C6:.5 B5:.5 A5:1 E5:1 A5:1 | A5:.5 G5:.5 F5:1 C5:1 F5:1 | G5:.5 A5:.5 B5:.5 G5:.5 D6:.5 B5:.5 G5:1 | C6:1 G5:.5 E5:.5 C5:1 r:1"
t.mel('ma',0,A,84);t.mel('ma',8,A2,88);t.mel('cl',8,A2,66,0,.6)
B="A5:1.5 C6:.5 A5:1 F5:1 | B5:1.5 D6:.5 B5:1 G5:1 | G5:1.5 B5:.5 G5:1 E5:1 | A5:1 B5:.5 C6:.5 A5:2 | A5:1.5 C6:.5 A5:1 F5:1 | B5:1 G5:.5 B5:.5 D6:2 | E6:1 D6:.5 C6:.5 G5:1 E5:1 | C6:3 r:1"
t.mel('cl',16,B,86);t.mel('fl',20,"C6:1.5 F6:.5 C6:1 A5:1 | D6:1 B5:.5 D6:.5 G6:2 | G6:1 E6:.5 E6:.5 C6:1 G5:1 | E6:3 r:1",68)
t.mel('ma',16,"r:3 C6:.5 A5:.5 | r:3 D6:.5 B5:.5 | r:3 B5:.5 G5:.5 | r:3 C6:.5 A5:.5 | r:3 C6:.5 A5:.5 | r:3 B5:.5 D6:.5 | r:3 G5:.5 C6:.5 | r:2 G5:.5 C6:.5 E6:1",70)
C="C6:1 A5:1 E5:1 A5:1 | B5:1 G5:1 E5:2 | A5:1 F5:1 C5:1 F5:1 | G5:1 E5:1 C5:2 | F5:.5 A5:.5 D6:1 A5:1 F5:1 | G5:.5 B5:.5 D6:1 B5:1 G5:1 | C6:.5 G5:.5 E5:.5 G5:.5 C6:1 E6:1 | D6:.5 C6:.5 B5:.5 A5:.5 G5:1 r:1"
t.mel('fl',24,C,82);t.mel('ma',24,C,72,0,.5)
t.mel('bn',24,"A3:1 r:1 E3:1 r:1 | G3:1 r:1 E3:1 r:1 | F3:1 r:1 C4:1 r:1 | E3:1 r:1 G3:1 r:1 | D3:1 r:1 A3:1 r:1 | G3:1 r:1 B3:1 r:1 | C4:1 r:1 G3:1 r:1 | G3:1 A3:1 B3:1 r:1",84);t.mel('bn',4,"C4:.5 r:.5 G3:.5 r:.5 E3:.5 r:1.5 | A3:.5 r:.5 E3:.5 r:.5 C4:.5 r:1.5 | D3:.5 r:.5 F3:.5 r:.5 A3:.5 r:1.5 | G3:.5 r:.5 B3:.5 r:.5 G3:.5 r:1.5",80)
t.arp('uk',0,32,[None,3,None,4,None,3,2,4],.5,55,60,.35);t.arp('pz',0,32,[None,None,2,None,None,None,3,None],.5,57,58,.3);t.pad('ac',16,32,55,46)
t.bass('cb',0,32,[(0,.8,0),(2,.8,1),(3.5,.4,0)],33,86)
t.drum(0,32,"o-x-o-xo",70,.5,40);t.drum(2,32,"..x...x.",39,.5,46);t.drum(0,32,"x..x..x.",76,.5,40);t.drum(4,32,"X...X...",36,.5,64);t.drum(8,16,"......oo",77,.5,54);t.drum(24,32,"x.x.x.x.",54,.5,34)
for b in(0,8,16,24):t.note('gl',n('C6'),b*4,1,58);t.note('gl',n('G6'),b*4+.5,1,50)
for i,p in enumerate([n('G5'),n('A5'),n('B5'),n('D6')]):t.note('ma',p,31*4+3+i*.25,.2,70)
S.append((t,.55))
x,N=t.render(.55);PAD=22050;r=np.concatenate([x[-PAD:],x,x[:PAD]]).astype('<f4');r.tofile('duel.lp.f32')
o=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar','44100','-ac','2','-i','duel.lp.f32','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]);G=-17-I
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','2','-i','duel.lp.f32','-af','highpass=f=30,equalizer=f=300:t=q:w=1:g=-1.5,equalizer=f=9000:t=h:w=3000:g=2,volume=%.2fdB,alimiter=limit=.85:level=false'%G,'-c:a','libmp3lame','-b:a','96k','bgm-6.mp3'],check=True)
print('%.3f'%(N/44100),I)
nm='C C# D Eb E F F# G Ab A Bb B'.split()
bad=[(k,int(a//4)+1,t.ch[int(round(a,1)//4)%32],nm[p%12]) for k,p,a,d,v in t.ev if k!='dr' and d>=.9 and p%12 not in ch(t.ch[int(round(a,1)//4)%32])[0] and (p-1)%12 in ch(t.ch[int(round(a,1)//4)%32])[0]];print('부딪힘',bad)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','bgm-6.mp3','-f','f32le','-ac','2','-ar','44100','-'],capture_output=True).stdout,'<f4').reshape(-1,2);s=11025;e=s+N;q=N//8
print('최대',float(np.abs(x).max()),'이음새',float(np.abs(x[e-2000:e+2000]-x[s-2000:s+2000]).max()),[round(float(20*np.log10(np.sqrt((x[s+j*q:s+(j+1)*q]**2).mean()))),1) for j in range(8)],len(x)-N)
