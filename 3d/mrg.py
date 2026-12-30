import sys
from PIL import Image
# python3 mrg.py out fp crop size 직업 등급 직업 등급...
o,fp,sz=sys.argv[1],sys.argv[2],int(sys.argv[3]);R=sys.argv[4:];TS=[60,130,190,250,330,430]
L=[(c,g,n) for c in R[0].split(',') for g in R[1].split(',') for n in range(3)];im=Image.new('RGB',(6*sz,len(L)*sz))
for i,(c,g,n) in enumerate(L):
    for j,t in enumerate(TS):
        q=Image.open(f'o9/wm{fp}_{c}_{g}_{n}_{t:03d}.jpg');q=q.crop((30,50,290,310)) if fp=='0' else q
        im.paste(q.resize((sz,sz)),(j*sz,i*sz))
im.save(o,quality=80)
