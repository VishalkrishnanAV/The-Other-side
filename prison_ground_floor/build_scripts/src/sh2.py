import sys
from PIL import Image
F=sys.argv[2:]; S=Image.new('RGB',(1520,428*-(-len(F)//2)))
for i,f in enumerate(F): S.paste(Image.open(f).resize((760,428)),(i%2*760,i//2*428))
S.save(sys.argv[1])
