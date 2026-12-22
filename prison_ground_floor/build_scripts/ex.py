import fitz,json,sys
d=fitz.open('/mnt/user-data/uploads/625db863-Block_A_Atlas.pdf')
for pn in (0,1,4):
    p=d[pn];out=[]
    for g in p.get_drawings():
        its=[]
        for i in g['items']:
            its.append([i[0]]+[ [round(v.x,2),round(v.y,2)] if isinstance(v,fitz.Point) else [round(x,2) for x in v] if isinstance(v,(fitz.Rect,)) else [[round(q.x,2),round(q.y,2)] for q in (v.ul,v.ur,v.lr,v.ll)] if isinstance(v,fitz.Quad) else v for v in i[1:]])
        out.append(dict(t=g['type'],w=g.get('width'),c=[round(x,2) for x in g['color']] if g.get('color') else None,f=[round(x,2) for x in g['fill']] if g.get('fill') else None,i=its))
    json.dump(out,open(f'p{pn+1}.json','w'))
    words=[(round(w[0],1),round(w[1],1),round(w[2],1),round(w[3],1),w[4]) for w in p.get_text('words')]
    json.dump(words,open(f'w{pn+1}.json','w'))
    print(pn+1,len(out),len(words))
