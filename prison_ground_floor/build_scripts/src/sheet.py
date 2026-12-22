import sys
from PIL import Image,ImageDraw
import glob
o=sys.argv[1]; n=int(sys.argv[2]); F=[glob.glob(f'/home/user/w/r/CAM_{c}*.jpg')[-1 if len(c)>2 else 0] for c in sys.argv[3:]]; W=760; H=428; S=Image.new('RGB',(W*n,H*-(-len(F)//n)))
for i,f in enumerate(F): S.paste(Image.open(f).resize((W,H)),(i%n*W,i//n*H)); ImageDraw.Draw(S).text((i%n*W+6,i//n*H+4),f.split('/')[-1],fill=(255,255,0))
S.save(o)
