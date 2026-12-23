"""writes the asset and texture checklists. state lives in chk/state.json: {"22|A|3":"ok"} ; states new, built, ok"""
import json,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.formatting.rule import CellIsRule
R='/home/user/w/chk/'; S=json.load(open(R+'state.json')) if os.path.exists(R+'state.json') else {}
V=[]
for f in('inv1.txt','inv2.txt','inv3.txt'):
    for l in open(R+f):
        l=l.rstrip('\n'); a,b=l.split('|',1)
        if a.isdigit(): V.append([int(a),b,[],[]])
        elif a in 'AT': V[-1][2 if a=='A' else 3]=[x.strip() for x in b.split(';')]
assert [v[0] for v in V]==list(range(1,85))
BUILT=set(range(1,85))
LAB={'new':'☐ Not built yet','built':'◐ First version, needs checking','fix':'✎ Checked, needs fixing','ok':'☑ Matches the picture'}
def st(v,k,i): return S.get(f'{v}|{k}|{i}',{'s':'built' if v in BUILT else 'new'})
wb=Workbook(); ws=wb.active; ws.title='Summary'; H=PatternFill('solid',fgColor='1F2937'); tot={}
def head(w,L,W):
    w.append(L); [setattr(c,'font',Font(bold=True,color='FFFFFF')) or setattr(c,'fill',H) for c in w[1]]; w.freeze_panes='A2'
    for i,x in enumerate(W): w.column_dimensions['ABCDEFGH'[i]].width=x
head(ws,['View','Room or area','Assets','Assets ticked','Textures','Textures ticked'],[7,34,10,15,10,17])
for k,t,n in(('A','Assets','Asset'),('T','Textures','Texture')):
    w=wb.create_sheet(t); head(w,['View','Room or area','No.',n,'Status','What to fix'],[7,30,6,58,32,60]); r=1
    for v,name,A,T in V:
        for i,x in enumerate(A if k=='A' else T,1): q=st(v,k,i); w.append([v,name,i,x,LAB[q['s']],q.get('n','')]); r+=1; tot[(k,q['s'])]=tot.get((k,q['s']),0)+1
    w.auto_filter.ref=f'A1:F{r}'
    for key,c in(('ok','C6EFCE'),('built','FFF2CC'),('fix','FCE4D6'),('new','EDEDED')): w.conditional_formatting.add(f'E2:E{r}',CellIsRule(operator='equal',formula=[f'"{LAB[key]}"'],fill=PatternFill('solid',bgColor=c,fgColor=c)))
    for row in w.iter_rows(min_row=2,max_row=r): [setattr(c,'alignment',Alignment(wrap_text=True,vertical='top')) for c in row]
for n,(v,name,A,T) in enumerate(V,2):
    ws.append([v,name,f'=COUNTIFS(Assets!A:A,A{n})',f'=COUNTIFS(Assets!A:A,A{n},Assets!E:E,"☑*")',f'=COUNTIFS(Textures!A:A,A{n})',f'=COUNTIFS(Textures!A:A,A{n},Textures!E:E,"☑*")'])
ws.append(['','Total']+[f'=SUM({c}2:{c}85)' for c in 'CDEF']); [setattr(c,'font',Font(bold=True)) for c in ws[86]]
os.makedirs('/mnt/project-files/prison_ground_floor/atlas_progress/',exist_ok=True); wb.save('/mnt/project-files/prison_ground_floor/atlas_progress/Atlas_Checklist.xlsx'); print(tot)
