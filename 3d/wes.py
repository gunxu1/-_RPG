import sys,glob
from PIL import Image
a=sys.argv[1:];rows=[sorted(glob.glob(f'o9/we_{x}_*.jpg')) for x in a];n=max(map(len,rows));S=Image.new('RGB',(n*264,len(rows)*216))
for j,r in enumerate(rows):
    for i,f in enumerate(r):S.paste(Image.open(f).resize((264,216)),(i*264,j*216))
S.save('o9/wes.jpg')
