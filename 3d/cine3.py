# 획득 장면 효과음·음악: 전부 직접 합성 (FluidR3 악기 + 잡음/사인 합성)
import numpy as np,mido,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';R=np.random.default_rng(7)
def mus(name,ev,L):  # ev: (prog,[notes],t,dur,vel,pan)
    mf=mido.MidiFile(ticks_per_beat=1000);tr=mido.MidiTrack();mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=1000000));ps=sorted({(e[0],e[5]) for e in ev});cs={p:(i if i<9 else i+1) for i,p in enumerate(ps)};E=[]
    for (p,pan),c in cs.items():
        for m in(mido.Message('program_change',channel=c,program=p),mido.Message('control_change',channel=c,control=10,value=pan),mido.Message('control_change',channel=c,control=91,value=85),mido.Message('control_change',channel=c,control=7,value=112)):tr.append(m)
    for p,ns,t,d,v,pan in ev:
        for n in ns:E+=[(int(t*1000),1,mido.Message('note_on',channel=cs[p,pan],note=n,velocity=v)),(int((t+d)*1000),0,mido.Message('note_off',channel=cs[p,pan],note=n))]
    E.sort(key=lambda e:e[:2]);now=0
    for a,_,m in E:tr.append(m.copy(time=a-now));now=a
    mf.save(f'/tmp/{name}.mid') if 0 else mf.save(name+'.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r',str(SR),'-o','synth.reverb.room-size=.85','-o','synth.reverb.level=.8','-O','float','-T','wav','-F',name+'_r.wav',SF,name+'.mid'],check=True,stdout=-3,stderr=-3)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',name+'_r.wav','-f','f32le','-ac','2','-'],check=True,capture_output=True).stdout,'<f4').reshape(-1,2);y=np.zeros((int(L*SR),2));k=min(len(x),len(y));y[:k]=x[:k];return y/ max(.01,abs(y).max())
tt=lambda d:np.arange(int(d*SR))/SR
def f(x,lo,hi):return sosfilt(butter(2,[lo,min(hi,20000)],'band',fs=SR,output='sos'),x)
nz=lambda d:R.standard_normal(int(d*SR))
def put(y,x,t,g=1,pan=0):
    i=int(t*SR);x=x[:max(0,len(y)-i)];y[i:i+len(x),0]+=x*g*min(1,1-pan);y[i:i+len(x),1]+=x*g*min(1,1+pan)
def boom(d=1.8,f0=120,f1=34):t=tt(d);p=2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*13))/SR;return np.tanh(np.sin(p)*2.2)*np.exp(-t*3.0/d*1.5)+f(nz(d),30,240)*np.exp(-t*5)*2
def clang(b=520,d=2.4):
    t=tt(d);x=np.zeros(len(t))
    for r,a,k in[(1,.8,2.6),(2.31,.7,3.2),(3.87,.6,4.2),(5.12,.5,5.5),(6.74,.42,7),(8.9,.3,9),(11.3,.2,12)]:x+=a*np.sin(2*np.pi*b*r*t+r)*np.exp(-t*k)*(1+.18*np.sin(2*np.pi*(4+r)*t))
    return x*.5+f(nz(d),2500,12000)*np.exp(-t*60)*1.2
def whoosh(d,a,b,rise=1):t=tt(d);n=nz(d);u=t/d;x=sum(f(n,a*(b/a)**k,a*(b/a)**k*1.7)*np.exp(-((u-k)/.2)**2) for k in np.linspace(0,1,7));return x*(u**2.2 if rise else np.sin(np.pi*u)**1.3)
def snap():d=.9;t=tt(d);x=f(nz(d),1800,9000)*np.exp(-t*38)*1.6+boom(d,180,60)*.55
def snap():
    d=1.1;t=tt(d);x=f(nz(d),1500,9000)*np.exp(-t*34)*1.5+.6*np.sin(2*np.pi*150*t*np.exp(-t*3))*np.exp(-t*12)
    for i in range(9):
        s=.05+R.random()*.7;q=clang(1500+R.random()*2200,.25)*np.exp(-tt(.25)*16);k=int(s*SR);e=min(len(x),k+len(q));x[k:e]+=q[:e-k]*(.32*(1-s))
    return x
def heart():d=.6;x=np.zeros(int(d*SR));q=boom(.32,95,42);x[:len(q)]+=q;k=int(.2*SR);x[k:k+len(q)]+=q[:len(x)-k]*.7;return x
def bolt():d=2.2;t=tt(d);x=f(nz(d),700,11000)*np.exp(-t*26)*2;[x.__setitem__(slice(k,k+2200),x[k:k+2200]+f(nz(.05),900,9000)[:2200]*R.random()*1.2) for k in(R.random(8)*.35*SR).astype(int)];return x+f(nz(d),40,300)*np.exp(-t*2.2)*2.4
def shim(d,n=26,lo=1800,hi=5200,up=1):
    x=np.zeros(int((d+1)*SR));sc=[0,2,4,7,9]
    for i in range(n):
        u=i/n;m=84+sc[i%5]+12*(int(u*2.4) if up else int((1-u)*2.4));t=tt(.9);q=np.sin(2*np.pi*440*2**((m-69)/12)*t)*np.exp(-t*7);k=int((u*d+R.random()*.03)*SR);e=min(len(x),k+len(q));x[k:e]+=q[:e-k]*.35
    return x
def wing():d=.55;t=tt(d);return f(nz(d),180,1400)*np.sin(np.pi*np.minimum(1,t/d))**2
def lift(y,pts):t=np.arange(len(y))/SR;y*=np.interp(t,[p[0] for p in pts],[p[1] for p in pts])[:,None]
def out(name,y,L,fade=.5):
    y=y[:int(L*SR)].copy();ir=np.exp(-tt(1.6)*4.2)[:,None]*R.standard_normal((int(1.6*SR),2));w=np.stack([fftconvolve(y[:,c],ir[:,c])[:len(y)] for c in(0,1)],1);w/=max(.01,abs(w).max());pk=np.percentile(abs(y),99.9);y=np.tanh((y/pk*.95+w*.16)*1.05)*.92
    n=int(fade*SR);y[-n:]*=np.linspace(1,0,n)[:,None]**1.5;y.astype('<f4').tofile(name+'.f32');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',name+'.f32','-c:a','libmp3lame','-b:a','112k',f'cine-{name}.mp3'],check=True)
def foot():d=.22;return boom(d,90,50)*.7+f(nz(d),300,1800)*np.exp(-tt(d)*40)*.5
def shing(d=1.6):t=tt(d);return sum(np.sin(2*np.pi*q*t+i)*np.exp(-t*(1.6+i*.5)) for i,q in enumerate((2480,3720,5310,7030)))*.22*np.minimum(1,t*60)+f(nz(d),3500,14000)*np.exp(-t*16)*.8
def c37():
    L=8.3;CUT=3.5;GO=3.98;LA=5.1;STR,CH,BR,HN,TB,GL,OR,TRM=48,52,61,60,47,9,19,44
    m=mus('c37',[(STR,[38,45,50,53],0,1.35,70,64),(OR,[26,38,45,50],0,1.35,62,64),(HN,[50,57],.2,1.1,72,50),(STR,[36,43,48,52],1.35,.95,78,64),(HN,[48,55],1.35,.9,82,50),(STR,[34,41,46,50],2.3,.6,84,64),(TRM,[57,62],2.3,1.2,84,40),(TRM,[33,45,61,64,69],2.88,.64,104,64),(BR,[45,57],2.88,.6,92,76),(TRM,[69,74],3.5,.5,58,64),(CH,[62,69],3.5,.5,54,64),
     (TB,[26,38],GO,1,127,64),(BR,[38,50,57],GO,.45,120,76),(STR,[38,50,57,62,65],GO,1.1,104,64),(CH,[62,65,69,74],GO,1.1,100,64),(GL,[86],LA,1,80,80),(STR,[46,53,58,62,65],LA,.6,96,64),(CH,[62,65,70],LA,.6,92,64),(BR,[62],LA+.05,.15,92,76),(BR,[65],LA+.22,.15,96,76),(BR,[70],LA+.39,.2,102,76),(STR,[48,55,60,64,67],LA+.62,.5,106,64),(CH,[64,67,72],LA+.62,.5,102,64),(BR,[60,67,72],LA+.62,.46,112,76),(TB,[36],LA+.62,.5,112,64),
     (STR,[38,50,57,62,66,69],LA+1.12,1.7,120,64),(CH,[62,66,69,74],LA+1.12,1.7,116,64),(BR,[62,69,74],LA+1.12,1.6,118,76),(HN,[50,57,62],LA+1.12,1.6,108,50),(TB,[26,38],LA+1.12,1,127,64),(GL,[90,93,98],LA+1.12,1.4,92,80)],L);y=m*.64
    for i,t in enumerate((1.55,1.98,2.4,2.8)):put(y,foot(),t,.55)
    for i in range(7):put(y,foot(),2.42+i*.13,.22+.03*i,.3)
    put(y,shing(1.0),2.95,.35,.3);put(y,whoosh(.5,300,4200),3.0,.6);put(y,whoosh(.3,5200,700,0),CUT-.04,.8);put(y,shing(1.9),CUT,.95);lift(y,[(0,2.6),(1.2,2.3),(1.6,1.6),(3.4,1.7),(CUT,1.35),(GO-.02,1.35),(GO,1),(LA+.3,1.2),(LA+1.1,1.5),(9,1.7)]);put(y,whoosh(.42,250,3000),GO-.42,.45)
    put(y,boom(2.4,150,30),GO,1.0);put(y,f(nz(1.2),1200,9000)*np.exp(-tt(1.2)*7),GO,.6);put(y,whoosh(.9,900,300,0),GO+.2,.3)
    for q,g in((LA,.5),(LA+.2,.26),(LA+.33,.15)):put(y,clang(1180,1.6),q,g)
    put(y,shim(1.3,30),LA+.1,.5);put(y,whoosh(1.0,250,2600),LA+.12,.35);out('37',y,L,.55)
def c38():
    L=9.2;SN=[1.7,2.35,2.85,3.2,3.45,3.62];HT=5.15;STR,CH,BR,OR,TB,TRM=48,53,57,19,47,44
    m=mus('c38',[(STR,[24,36,43],0,3.7,70,64),(TRM,[60,61],.8,2.9,46,40),(TRM,[63,67],2.3,1.4,66,90),(CH,[48,51],1.6,2.1,60,64),
     (STR,[36,43,48],3.62,.5,88,64),(TRM,[60,63,67],3.62,.5,86,64),(CH,[60,63,67],3.62,.5,84,64),(STR,[37,44,49],4.08,.42,96,64),(TRM,[61,65,68],4.08,.42,96,64),(CH,[61,65,68],4.08,.42,94,64),(STR,[39,46,51],4.46,.36,106,64),(TRM,[63,67,70,75],4.46,.36,108,64),(CH,[63,67,70],4.46,.36,104,64),(BR,[39,51],4.46,.34,92,64),(STR,[43,50,55],4.79,.36,118,64),(TRM,[67,71,74,79],4.79,.36,122,64),(CH,[67,71,74,79],4.79,.36,116,64),(BR,[43,55,59],4.79,.34,108,64)]+[(TB,[31+(i>8)*5],3.65+i*.1,.1,48+i*5,64) for i in range(15)]+[(BR,[24,36,43,48],HT,.95,124,64),(TB,[24,36],HT,1,127,64),(OR,[24,36,43,48,51,55],HT,1.05,104,64),(CH,[48,55,60,63],HT,1.05,116,64),(STR,[24,36,48,55,60],HT,1.05,116,64),(BR,[32,44,51],HT+1.05,.62,112,64),(CH,[56,60,63,68],HT+1.05,.62,110,64),(OR,[32,44,51,56],HT+1.05,.62,96,64),(TB,[32],HT+1.05,.5,118,64),(STR,[44,56,60,63,68],HT+1.05,.62,104,64),(BR,[24,36,43,48],HT+1.67,1.75,120,64),(CH,[48,55,60,63,67],HT+1.67,1.75,116,64),(OR,[24,36,43,51,55,60],HT+1.67,1.75,104,64),(TB,[24],HT+1.67,1,124,64),(STR,[36,48,55,60,63],HT+1.67,1.75,106,64)],L);y=m*.62
    for t in(.1,1.31,2.52):put(y,heart(),t,.75)
    for i,s in enumerate(SN):put(y,snap(),s,.7+.05*i,(-.5,.5)[i%2]);put(y,f(nz(.3),300,1200)*np.sin(np.pi*tt(.3)/.3)*.5,s-.25,.4)
    d=1.5;t=tt(d);p=2*np.pi*np.cumsum(70*8**(t/d))/SR;put(y,np.sin(p+1.2*np.sin(p*.5))*(t/d)**2*.5,HT-d,.4);put(y,whoosh(1.45,120,5200),HT-1.5,.8)
    for i in range(12):q=.08+R.random()*.1;put(y,f(nz(q),1800,10000)*np.exp(-tt(q)*30),4.0+i*.09,.12+i*.03,R.random()-.5)
    put(y,whoosh(.26,6000,500),HT-.24,.7);lift(y,[(0,1.5),(1.6,1.5),(3.4,1.9),(3.7,2.7),(4.6,3.1),(HT-.03,2.9),(HT,1),(HT+.7,1.1),(HT+1.1,2.1),(HT+1.7,2.5),(9.3,3)]);t=tt(5.1);dr=(np.sin(2*np.pi*65.4*t)+.7*np.sin(2*np.pi*98*t+.4)+.5*np.sin(2*np.pi*131.5*t)+.35*np.sin(2*np.pi*155.6*t))*(.75+.25*np.sin(2*np.pi*5.5*t))+f(nz(5.1),70,420)*.8;put(y,dr*np.minimum(1,t*5)*np.minimum(1,(5.1-t)*8),0,.30)
    put(y,boom(3,150,28),HT,1.25);put(y,bolt(),HT,.85);t=tt(2);put(y,f(nz(2),500,6000)*np.exp(-t*2.6)*np.minimum(1,t*9),HT+.05,.45);put(y,clang(196,3),HT,.4);put(y,whoosh(1,200,1800,0),HT+.65,.4);out('38',y,L,.6)
def c39():
    L=34;STR,CH,HP,CE,BL,VX=49,52,46,8,14,91;ev=[(VX,[48,55,60],0,3.7,54,64),(CH,[60,64],1.0,2.6,56,64),(STR,[48,55],1.4,2.3,64,64),(STR,[62,67,71],2.4,1.3,70,64),(CE,[84],.4,1,56,84),(CE,[79],1.0,1,54,84),(CE,[88],1.7,1,60,84),(BL,[60],3.7,3,104,64),(CH,[60,64,67,72,76],3.7,2.4,112,64),(STR,[36,48,55,60,64,67],3.7,2.4,104,64)];ev+=[(HP,[n],3.72+i*.05,1.5,84,76) for i,n in enumerate([60,64,67,71,72,76,79,83,84,88])]
    C=[[45,52,57,60,64],[41,53,57,60,65],[48,55,60,64,67],[43,50,59,62,67]];t=6.05;k=0
    while t<33:
        c=C[k%4];ev+=[(STR,c[:4],t,2.9,54,64),(CH,c[2:],t,2.8,46,64)];ev+=[(HP,[c[[1,2,3,4,3,2][i]]+12],t+i*.48,1.2,58 if i else 68,76) for i in range(6)];ev+=[(CE,[c[4]+24],t+1.44,1.5,46,90)];t+=2.88;k+=1
    y=mus('c39',ev,L)*.75;t=tt(L);w=f(nz(L),220,900)*(.6+.4*np.sin(t*.7))*.12;y+=w[:,None]*.3
    put(y,whoosh(2.2,160,2400),1.45,.4);[put(y,wing(),q,.6) for q in(2.5,2.95,3.3)];put(y,boom(2.6,95,33),3.7,.7);put(y,shim(1.6),3.75,.55);put(y,shim(1.3,20,up=0),4.9,.35);out('39',y,L,2)
def c39b():
    L=4.6;G,B=1.0,1.7;STR,CH,BR,HN,TB,BL,HP=48,52,61,60,47,14,46;U=[36,48,55,60,64,67,72]
    m=mus('c39b',[(STR,[41,53,60,65],0,1.0,70,64),(STR,[43,55,62,67,71],1.0,.7,92,64),(CH,[67,71,74],1.0,.7,84,64),(BL,[91],1.0,2,104,64),(TB,[31],1.0,.6,96,64),(STR,U,B,1.0,122,64),(CH,[60,64,67,72,76],B,1.0,120,64),(BR,[60,67,72],B,.45,118,80),(BR,[74],B+.5,.2,112,80),(BR,[76],B+.75,.25,116,80),(HN,[48,55,60],B,1.0,110,48),(TB,[36,24],B,1,127,64),(STR,[41,53,57,60,65,69],B+1.0,.5,114,64),(CH,[60,65,69,77],B+1.0,.5,112,64),(BR,[65,69,77],B+1.0,.45,114,80),(STR,U+[76],B+1.5,1.3,124,64),(CH,[60,64,67,72,76,79],B+1.5,1.3,122,64),(BR,[64,72,79],B+1.5,1.2,120,80),(HN,[48,55,60,64],B+1.5,1.2,112,48),(TB,[36,24],B+1.5,1,127,64),(BL,[72,84],B+1.5,1.4,110,64)]+[(HP,[n],B+1.5+i*.04,1,92,40) for i,n in enumerate([60,64,67,72,76,79,84,88,91,96])],L);y=m*.72
    put(y,whoosh(1.0,200,3000),0,.4);t=tt(2);put(y,sum(np.sin(2*np.pi*q*t)*np.exp(-t*(2+i)) for i,q in enumerate((1568,2093,3136)))*.4,G,.6);put(y,whoosh(.65,400,6000),G+.05,.55);put(y,boom(2.8,140,30),B,1.1);put(y,f(nz(2),1500,9000)*np.exp(-tt(2)*3),B,.25);put(y,shim(1.8,40),B+.1,.6);put(y,wing(),B+.05,.7);out('39b',y,L,.6)
{'37':c37,'38':c38,'39':c39,'39b':c39b}[sys.argv[1]]()
