import json,sys
def m2(p): return [round((p[0]-288)/13.2,2),round((602-p[1])/13.2,2)]
P=json.load(open('p2.json'))
def fmt(g,f):
    o=[]
    for i in g['i']:
        if i[0]=='re': o.append('RE '+str(f(i[1][:2])+f(i[1][2:4])))
        elif i[0]=='l': o.append(str(f(i[1])))
        elif i[0]=='c': o.append('c'+str(f(i[1])))
        else: o.append(i[0]+str(i[1])[:60])
    return ' '.join(o)[:200]
print('PAGE2')
for k,g in enumerate(P):
    if k<119: continue
    if g['w'] and g['w'] in (0.6600000262260437,) : continue
    if g['f']==[.81,.85,.88] or (g['w'] and g['w']>1.0) or (g['f'] and g['i'][0][0]=='re'):
        if g['w'] and abs(g['w']-4.092)<.01: 
            print('   DOOR',m2(g['i'][0][1]),m2(g['i'][0][2]));continue
        print(k,round(g['w'] or 0,2),g['f'],fmt(g,m2))
