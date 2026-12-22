import json,numpy as np,math
P=json.load(open('p1.json'))
b=[g for g in P if g['i'][0][0]=='re' and g['w'] and abs(g['w']-1.3)<.5]
# find east bldg = widest w/ ratio 81:46
for k,g in enumerate(P):
    if g['i'][0][0]=='re':
        r=g['i'][0][1];w,h=r[2]-r[0],r[3]-r[1]
        if h>5 and abs(w/h-81/46)<.02 and w>400: B=r
print(B); s=(B[2]-B[0])/81; ox=B[0]-27*s; oy=(B[1]+B[3])/2; print('scale',s,ox,oy)
f=lambda p:(round((p[0]-ox)/s,2),round((oy-p[1])/s,2))
for k,g in enumerate(P):
    i0=g['i'][0]
    if i0[0]=='re' :
        r=i0[1]
        if (r[2]-r[0])/s>2 and r[1]>150: 
            x,y=f(r[:2]),f(r[2:]); 
            if not(27<=x[0]<=108 and -23<=y[1] and x[1]<=23): print(k,round(g['w'] or 0,2),g['f'],x,y)
    elif len(g['i'])==4 and g['i'][0][0]=='l' and g['w'] and abs(g['w']-.8)<.01: pass
    elif len(g['i'])>=6 and i0[0]=='l': print(k,g['w'],[f(i[1]) for i in g['i']])
    elif g['w'] and g['w']>1.35 and i0[0]=='l' and k>120 and len(g['i'])==1: 
        a,c=f(i0[1]),f(i0[2]); 
        if a[0]<20: print(k,round(g['w'],2),a,c)
cells=[g for g in P if len(g['i'])==4 and g['w'] and abs(g['w']-.8)<.01 and g['i'][0][0]=='l']
print(len(cells)); 
C=[]
for g in cells:
    q=np.array([f(i[1]) for i in g['i']]);C.append(q.tolist())
json.dump(C,open('cells.json','w'))
for q in (C[0],C[1],C[19],C[20],C[80],C[100]): print(q)
w=json.load(open('w1.json')); print([ (x[4],f(((x[0]+x[2])/2,(x[1]+x[3])/2))) for x in w if x[0]<860 and 170<x[1]<1070])
