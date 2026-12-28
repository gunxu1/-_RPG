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
def out(name,y,L,fade=.5):
    y=y[:int(L*SR)].copy();ir=np.exp(-tt(1.6)*4.2)[:,None]*R.standard_normal((int(1.6*SR),2));w=np.stack([fftconvolve(y[:,c],ir[:,c])[:len(y)] for c in(0,1)],1);w/=max(.01,abs(w).max());pk=np.percentile(abs(y),99.9);y=np.tanh((y/pk*.95+w*.16)*1.05)*.92
    n=int(fade*SR);y[-n:]*=np.linspace(1,0,n)[:,None]**1.5;y.astype('<f4').tofile(name+'.f32');subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i',name+'.f32','-c:a','libmp3lame','-b:a','112k',f'cine-{name}.mp3'],check=True)
def c37():
    L=7.6;H=[1.95,2.85,3.95];STR,CH,BR,HN,TB,GL=48,52,61,60,47,9
    m=mus('c37',[(STR,[38,45,50],0,1.95,62,64),(STR,[38,46,53],1.95,.9,74,64),(STR,[40,48,55],2.85,1.1,84,64),(HN,[50],.6,1.2,60,50),(HN,[53],1.95,.8,74,50),(HN,[55,60],2.85,1.0,84,50),(TB,[38],1.95,.5,110,64),(TB,[38],2.85,.5,115,64)]+[(TB,[38],3.4+i*.085,.1,60+i*9,64) for i in range(6)]+[(TB,[38,26],3.97,1,125,64),(STR,[38,45,54,57,62],4.0,1.3,100,64),(CH,[62,66,69],4.0,1.3,90,64),(BR,[62],4.45,.2,96,76),(BR,[66],4.7,.2,100,76),(BR,[69],4.95,.28,108,76),(BR,[62,69,74],5.25,2.0,116,76),(HN,[50,57,62],5.25,2.0,104,50),(STR,[43,50,59,62,67],5.25,.75,104,64),(CH,[62,67,71],5.25,.75,96,64),(STR,[38,45,54,57,62,69],6.0,1.2,112,64),(CH,[62,66,69,74],6.0,1.2,104,64),(TB,[38],5.25,.4,120,64),(TB,[38],6.0,1,125,64),(GL,[86,90,93],5.25,1,90,80),(GL,[98],6.0,1,90,80)],L);y=m*.62
    put(y,whoosh(1.5,140,900),.1,.35);put(y,f(nz(6),90,420)*.12,0,.5)
    for i,h in enumerate(H):put(y,whoosh(.42,300,2600),h-.42,.5);put(y,clang([470,520,392][i],3),h,.62+.2*(i==2));put(y,boom(1.6+.8*(i==2)),h,.6+.35*(i==2))
    put(y,shim(1.3),4.25,.5);put(y,whoosh(.9,2500,300,0),4.0,.35);out('37',y,L)
def c38():
    L=8.4;SN=[1.7,2.35,2.85,3.2,3.45,3.62];HT=5.45;STR,CH,BR,OR,TB,TRM=48,53,57,19,47,44
    m=mus('c38',[(STR,[24,36,43],0,3.8,70,64),(TRM,[60,61],.8,2.9,46,40),(TRM,[63,67],2.3,1.5,66,90),(CH,[48,51],1.6,2.2,60,64),(STR,[36,42],3.7,.85,80,64),(BR,[24,36,43,48],HT,.9,122,64),(TB,[24,36],HT,1,127,64),(OR,[24,36,43,48,51,55],HT,1.0,100,64),(CH,[48,55,60,63],HT+.05,1.0,112,64),(BR,[32,44,51],6.5,.62,112,64),(CH,[56,60,63,68],6.5,.62,110,64),(OR,[32,44,51,56],6.5,.62,96,64),(TB,[32],6.5,.5,118,64),(BR,[24,36,43,48],7.12,1.1,120,64),(CH,[48,55,60,63,67],7.12,1.1,116,64),(OR,[24,36,43,51,55,60],7.12,1.1,104,64),(TB,[24],7.12,1,124,64),(STR,[36,48,55,60,63],6.5,1.7,104,64)],L);y=m*.6
    i=int(4.55*SR);j=int((HT-.02)*SR);y[i:j]*=np.linspace(1,0,j-i)[:,None]**4*.25
    for t in(.1,1.31,2.52):put(y,heart(),t,.75)
    for i,s in enumerate(SN):put(y,snap(),s,.7+.05*i,(-.5,.5)[i%2]);put(y,f(nz(.3),300,1200)*np.sin(np.pi*tt(.3)/.3)*.5,s-.25,.4)
    x=whoosh(.95,120,3200);put(y,x,3.65,.75);put(y,whoosh(.5,5200,200),HT-.5,.45)
    put(y,boom(3,150,28),HT,1.25);put(y,bolt(),HT,.85);t=tt(2);put(y,f(nz(2),500,6000)*np.exp(-t*2.6)*np.minimum(1,t*9),HT+.05,.45);put(y,clang(196,3),HT,.4);put(y,whoosh(1,200,1800,0),HT+.65,.4);out('38',y,L)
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
