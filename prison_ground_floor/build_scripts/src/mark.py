"""mark.py < lines: view|text start|status|note  -> chk/state.json"""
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
    v,key,s,n=(l.rstrip('\n').split('|')+[''])[:4]; v=int(v); h=[(k,i) for k in 'AT' for i,x in enumerate(inv[v][k],1) if x.lower().startswith(key.lower())]
    if not h: print('no match',v,key); continue
    k,i=h[0]; S[f'{v}|{k}|{i}']={'s':s,'n':n}
json.dump(S,open('chk/state.json','w'),indent=0)
