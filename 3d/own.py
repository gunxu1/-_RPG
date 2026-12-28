# 뽑기 상자 열리는 소리(gopen)와 팡파르(gfan): 직접 합성 + Kenney CC0 녹음만 사용
import re
s=open('/tmp/claude-0/s/130292540809/scratchpad/aud/mix.py').read();exec(s[:s.index("R=lambda n")])
def horn(f,d,a=.03,rel=.25):
    x=t(d);v=np.sin(2*np.pi*5.2*x)*.004*np.minimum(1,x/.4);p=2*np.pi*np.cumsum(f*(1+v))/SR
    br=np.minimum(1,x/.09)*np.exp(-x*.5);o=sum(np.sin(p*k)*np.exp(-(k-1)*.42*(1.7-br))/k**.35 for k in range(1,9))
    e=np.minimum(1,x/a);n=int(rel*SR);e[-n:]*=np.linspace(1,0,n)**1.5;return o*e/2.2
def room(o,w=.28):
    r=np.random.default_rng(7);n=int(.9*SR);ir=r.standard_normal(n)*np.exp(-np.arange(n)/SR*5.5);ir=np.convolve(ir,np.ones(9)/9,'same')
    L=len(o)+n;y=np.fft.irfft(np.fft.rfft(o,L)*np.fft.rfft(ir,L),L)[:len(o)];return o+y/np.abs(y).max()*np.abs(o).max()*w
sh=lambda f,at,v:(ring([f,f*2.01,f*3.02],.9,5),at,v)
o=mix([(ld('metal_latch',.8),0,.7),(ld('creak_1' if 'creak_1' in F else [k for k in F if 'creak' in k][0],1.25),.05,.45),(ld('doorOpen_1' if 'doorOpen_1' in F else [k for k in F if 'door_open' in k][0],.8),.1,.8),(sub(150,48,.5,7),.12,.6),(whoosh(400,4200,.75,.35),.12,.38)]+[sh(f,.26+i*.06,.13) for i,f in enumerate([1047,1319,1568,2093,2637,3136])],1.9)
sv('gopen',room(o,.25))
N=[(392,0,.17),(523,.17,.17),(659,.34,.17),(784,.51,.42),(659,.95,.17),(1047,1.13,1.75)];L=[(horn(f,d+.12),a,.42) for f,a,d in N]
for f in(262,330,392,523,784):L.append((horn(f,1.8,.05,.7),1.13,.24))
L+=[(horn(196,.55),.51,.25),(ld('impactBell_heavy_002',1),1.13,.28),(sub(110,46,.7,5),1.13,.7),(sub(110,50,.4,9),0,.45),(whoosh(1800,7000,1.0,.85),.2,.14)]+[sh(f,1.25+i*.07,.06) for i,f in enumerate([2093,2637,3136,4186,3136,4186])]
sv('gfan',room(mix(L,3),.33))
