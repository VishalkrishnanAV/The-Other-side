"""mk2.py < lines 'view: A3 note; T2 note; ~A5' : every item of a view that is not named was compared and matches (ok); named = fix; ~ = built but not clearly visible in the render"""
import json,re,sys,glob
inv={}
for f in sorted(glob.glob('chk/inv*.txt')):
    for l in open(f):
        l=l.rstrip('\n')
        if re.match(r'\d+\|',l): v=int(l.split('|')[0]); inv[v]={}
        elif l[:2] in('A|','T|'): inv[v][l[0]]=[x.strip() for x in l[2:].split(';')]
S=json.load(open('chk/state.json'))
for l in sys.stdin:
    if not l.strip(): continue
    v,r=l.split(':',1); v=int(v); [S.pop(k) for k in list(S) if k.startswith(f'{v}|')]
    for k in 'AT':
        for i,_ in enumerate(inv[v][k],1): S[f'{v}|{k}|{i}']={'s':'ok','n':''}
    for t in r.split(';'):
        m=re.match(r'\s*(~?)([AT])(\d+)\s*(.*)',t.strip())
        if not m: print('?',v,t); continue
        key=f'{v}|{m[2]}|{m[3]}'
        if key not in S: print('no item',key); continue
        S[key]={'s':'built' if m[1] else 'fix','n':m[4] or ('Built, but hard to judge in this render' if m[1] else '')}
json.dump(S,open('chk/state.json','w'),indent=0)
