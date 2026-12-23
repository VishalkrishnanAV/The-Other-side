"""the joined ground floor: every atlas room, hall and link in one building, five cell arms with 200 locked cells, one scene"""
import sys,os; sys.path.insert(0,'/home/user/w/src'); os.environ['ONE']='1'
from ra import *
import re as re_
import ra,x3,r4,lib,contextlib,io
from r4 import W_,slab,bay,beams,pipes,tubes,ds,window
from r1 import door,doorleaf,doorframe
from a1 import arm
import fin
class PL(dict):
    """room placements. truthy only while a space is built whose stand-in surroundings are not wanted"""
    on=False
    def __bool__(s): return s.on
PLC=PL()
for m_ in list(sys.modules.values()):
    if getattr(m_,'PLACE',None) is ra.PLACE and hasattr(m_,'PLACE') and m_ is not ra: m_.PLACE=PLC
ra.PLACE=PLC; PLACE=PLC
N,S_,E_,W__=0.,pi,-pi/2,pi/2     # direction a picture looks in
CUT=[]                        # doorways through every wall that passes: x,y,half width,height
_wall=lib.wall
def wall(mb,p0,p1,z0,z1,t,op=(),*a,**k):
    d=np.array(p1,float)-np.array(p0,float); L=np.linalg.norm(d); d/=max(L,1e-9); op=list(op)
    for x,y,hw,h in CUT:
        v=np.array([x,y])-np.array(p0,float); s=v@d; q=abs(v[0]*d[1]-v[1]*d[0])
        if q<.42 and s+hw>.02 and s-hw<L-.02 and z0<.1: lo,hi=max(0,s-hw),min(L,s+hw); op=[o for o in op if o[1]<lo or o[0]>hi or o[2]>h]+([(lo,hi,z0,min(h,z1))] if hi-lo>.05 else [])
    return _wall(mb,p0,p1,z0,z1,t,op,*a,**k)
for m_ in list(sys.modules.values()):
    if getattr(m_,'wall',None) is _wall: m_.wall=wall
# ------------------------------------------------------------------ plan
DIM={'kit':(4.51,8.88),'duty':(4.6,8.2),'staffwc':(4.3,6.9),'property':(9.73,13.98),'search':(4.02,8.22),'reception':(11.49,8.82),'intake':(6.6,10.5),'guard':(5.6,8.),'armoury':(5.58,8.14),'interrogation':(6.78,7.2),'holding':(5.89,9.34),'exam':(7.,8.43),'admission':(6.31,8.8),'kitchen':(6.41,10.46),'washup':(4.6,8.18),'bath':(7.05,10.47),'changing':(4.59,8.14),'visiting':(11.82,11.05),'parcel':(4.43,7.43),'dry':(5.42,9.49),'cold':(3.78,8.76),'waste':(4.3,8.65),'laundry':(4.66,9.86),'latrines':(4.17,8.37),'waiting':(7.41,8.63),'registration':(3.84,8.13)}
VN={r:i+1 for i,r in enumerate(DIM)}
YC=1.82; YN0,YN1=17.,19.91; YS0,YS1=-15.8,-19.59; G=.46; XG=26.      # G: hall wall + gap + room wall
X0=21.2
def place(k,face,x0,yb=None,yf=None):
    """x0 = west side. yb = world y of the near end, yf = of the far wall"""
    W,D=DIM[k]; 
    if face==N: PLC[k]=((x0,yf if yf is not None else yb+D),0.)
    elif face==S_: PLC[k]=((x0+W,yf if yf is not None else yb-D),pi)
    elif face==W__: PLC[k]=((x0,yb),pi/2)       # yb = south side
    elif face==E_: PLC[k]=((x0+D,yb+W),-pi/2)
    return x0+(W if face in(N,S_) else D)
YB_N,YB_S=YN1+G,YS1-G
JD={'lNO':7.8,'lNI':5.2,'rNO':4.2,'eNO':4.2,'rNI':7.6,'lSI':6.8,'lSO':5.4,'rSO':5.2,'rSI':6.8,'eSI':6.0}
ra.J.update(D=JD,lNI=5.2,rNI=3.1,rSI=2.9,eNI=7.6,ext={})
def link(k,face,ox,oy): PLC[k]=((ox,oy),face)
def layout(xG):
    """xG = hub side of the Gate A passage"""
    global X0,XN,XS,XC,XE
    X0=xG+6.82+.5; X=X0+.25
    # outer north row
    x=place('kit',N,X,yb=YB_N)+.5; x=place('duty',S_,x,yf=YB_N)+2.4; x=place('staffwc',N,x,yb=YB_N)+.6; link('lNO',N,x+3.5,YN1+.05+7.8); x+=3.5+7.1+.6
    x=place('property',N,x,yb=YB_N)+.5; x=place('search',N,x,yb=YB_N)+2.4; link('rNO',N,x+1.9,YN1+.05+4.2); x+=1.9+6.0+2.7; x=place('intake',N,x,yb=YB_N)+.6; ax=x; x+=3.7
    PLC['stairE']=((x+3.9,YB_N),pi); x+=3.9+.6; x=place('reception',N,x,yb=YB_N)+.6; XN=ax+19.6; link('eNO',N,x,YN1+.05+4.2); print('north hall ends',XN,'needs',x+2.5,'annex',ax,XN-19.4)
    if XN<x+2.6: XN=x+2.6
    # inner north row
    x=place('guard',N,X,yf=YN0-G)+.5; x=place('armoury',S_,x,yb=YN0-G)+.5; link('lNI',S_,x+4.75,YN0-.05-5.2); x+=5.2; x=place('interrogation',S_,x+.1,yb=YN0-G)+.5; x=place('holding',N,x,yf=YN0-G)+.8; x=place('exam',S_,x,yb=YN0-G)+.5; x=place('admission',S_,x,yb=YN0-G)+.5; nx=x
    # inner south row
    XS=X0+.8; x=place('kitchen',N,X,yb=YS0+G)+.5; x=place('washup',N,x,yb=YS0+G)+.5; link('lSI',N,x+3.7,YS0+.05+6.8); x+=3.7+5.8+.5; x=place('visiting',S_,x,yf=YS0+G)+.5; x=place('parcel',N,x,yf=-YC-G)+.5; print('annex S',XS+33.6,XS+37,'parcel',x-4.93)
    x=place('bath',N,x,yb=YS0+G)+.44; x=place('changing',W__,x,yb=YS0+G)+.5; link('rSI',N,x+3.7,YS0+.05+6.8); rx=x+3.7+2.6; x+=3.7+5.2+.5
    XC=rx-3.5; link('rNI',S_,rx+5.1,YN0-.05-7.6); print('round hall x',XC,'inner north free from',nx,'rNI from',rx-3.5)
    XE=rx+5.1
    # outer south row
    y=YB_S; x=place('dry',S_,X,yb=y)+.5; x=place('cold',S_,x,yb=y)+.5; x=place('waste',S_,x,yb=y)+.6; link('lSO',S_,x+4.0,YS1-.05-5.4); x+=4.6; x=place('laundry',S_,x,yb=y)+.5; x=place('latrines',S_,x,yb=y)+.6; link('rSO',S_,x+7.5,YS1-.05-5.2); x+=8.1
    lx=x; x+=7.8; x=place('waiting',S_,x,yb=y)+2.4; x=place('registration',S_,x,yb=y)+2.2; sx=x; link('lift',S_,lx-14.4,YS1-.05-7.); 
    ex=max(XE+1.2,sx); link('eSO',S_,ex+3.75,YS1-10.1); link('eSI',S_,ex+3.0,-YC-.2-6.0)
    PLC['round']=((XC-0.*1,0.),-pi/2); link('north',E_,XN,YN1); link('south',W__,XS,YS1); link('central',E_,X0+8.94+.3,YC); link('passA',W__,xG,-2.08); PLC['stairA']=((X0-5.2,2.08+.46+7.2),0.); PLC['store']=((X0-1.5,-2.08-.46-7.45),pi); print('x from',X0,'eso',ex,'south row ends',sx); return ex
if __name__=='__main__' and 'plan' in sys.argv:
    ex=layout(XG); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    EXT={'lNO':(-3.4,7.1,-7.8,3),'lNI':(0,4.7,-5.2,5.4),'rNO':(-1.8,6,-4.2,.6),'eNO':(0,6.3,-4.2,1),'rNI':(0,8.5,-7.6,3.3),'lSI':(-3.6,5.8,-6.8,4.8),'lSO':(0,4,-5.4,0),'rSO':(0,7.44,-5.2,0),'rSI':(-3.6,5.2,-6.8,3.1),'eSI':(-2.2,4.1,-6,3.2),'eSO':(-.4,3.8,-17.9,3.6),'lift':(-22,-14.4,-7,9.1),'stairE':(0,3.9,-7.35,0),'stairA':(0,4.6,-7.2,0),'store':(0,3.29,-7.45,0),'north':(0,2.91,-20,0),'south':(0,3.79,-37.9,0),'central':(0,3.64,-8.94,7.7),'passA':(0,4.15,-6.82,0)}
    f,a=plt.subplots(figsize=(20,13))
    for k,(o,an) in PLC.items():
        if k=='round': a.add_patch(plt.Circle((XC,0),6.6,fill=False)); continue
        x0,x1,y0,y1=EXT.get(k) or (0,DIM[k][0],-DIM[k][1],0); F=Fr(o,an); P=[F.w(*q)[:2] for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; a.add_patch(plt.Polygon(P,alpha=.35,fc='C%d'%(hash_(k)%10),ec='k')); c=np.mean(P,0); a.text(*c,k,ha='center',fontsize=9); q=[F.w(x0,y1)[:2],F.w(x1,y1)[:2]]; a.plot(*zip(*q),'r',lw=3)
    a.set_xlim(0,115); a.set_ylim(-40,40); a.set_aspect('equal'); a.grid(alpha=.3); plt.savefig('/tmp/plan.png',dpi=65,bbox_inches='tight')

# ------------------------------------------------------------------ interior footprints, used to tell indoor wall faces from outdoor ones
IN=[]
def inside(p): return any(poly_in(p,q) for q in IN)
def poly_in(p,P):
    c=False; n=len(P)
    for i in range(n):
        a,b=P[i],P[(i+1)%n]
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
def rect(o,an,x0,x1,y0,y1): F=Fr(o,an); IN.append([F.w(*q)[:2] for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))])
_w1=wall
def wall(mb,p0,p1,z0,z1,t,op=(),ml='hallwall',mr=None,*a,**k):
    """outdoor faces get the outdoor render"""
    mr=mr or ml; d=np.array(p1,float)-np.array(p0,float); L=np.linalg.norm(d)
    if L>.3 and IN:
        d/=L; nl=np.array([-d[1],d[0]]); hit=[[inside(np.array(p0)+d*L*f+nl*s*(t/2+.12)) for f in(.15,.5,.85)] for s in(1,-1)]
        if not any(hit[0]) and any(hit[1]): ml='z_ext'
        if not any(hit[1]) and any(hit[0]): mr='z_ext'
    return _w1(mb,p0,p1,z0,z1,t,op,ml,mr,*a,**k)
for m_ in list(sys.modules.values()):
    if getattr(m_,'wall',None) is _w1: m_.wall=wall
# ------------------------------------------------------------------ connecting pieces
class Run(Room):
    """a plain length of corridor in the same frame as the rooms: far end y=0, mouth y=-D"""
    def __init__(f,k,o,a,W,D,H,c=None): Fr.__init__(f,o,a,c); f.k=k; f.W,f.D,f.H=W,D,H; f.wins=()
def corridor(k,o,a,W,D,H,mt,L=True,R=True,F=False,B=False,floor='z_floordry',lamp='tube',dado=1.17,dress=True,beam=3.1):
    r=Run(k,o,a,W,D,H)
    if L: W_(r,[(0,-D),(0,0)],mt,name='WallL',dado=dado)
    if R: W_(r,[(W,0),(W,-D)],mt,name='WallR',dado=dado)
    if F: W_(r,[(0,0),(W,0)],mt,name='WallF',dado=dado)
    if B: W_(r,[(W,-D),(0,-D)],mt,name='WallB',dado=dado)
    slab(r,0,W,-D,0,floor); n=max(1,round(D/4.2)); ys=[-D*(i+.5)/n for i in range(n)]
    if lamp=='tube': tubes(r,ys,e=48)
    elif lamp: [(r.at('CageLamp',W*.5,y,0,H,1),r.lamp(W*.5,y,H-.34,44,(1,.93,.82))) for y in ys]
    if dress and D>4:
        beams(r,[-D*(i+.0)/max(1,round(D/beam)) -.2 for i in range(1,max(2,round(D/beam)))],.28,.24); pipes(r,'L',.05,D-.05,((.10,.022,.05),(.18,.03,.06),(.27,.012,.04))); pipes(r,'R',.05,D-.05,((.12,.055,.09),(.26,.035,.07)))
    return r
CONN=[]; DP=4.35
def conn(ax,c,a,b,w=1.0,h=2.1,mt='doorgreen',leaf=1,frame=1,mat='z_central'):
    """opening between two spaces. ax 'y': passage along y at x=c from y=a to y=b"""
    a,b=min(a,b),max(a,b); CONN.append((ax,c,a,b,w,h,mt,leaf,frame,mat)); P=lambda t:(c,t) if ax=='y' else (t,c)
    CUT.append((*P(a-.1),w/2,h)); CUT.append((*P(b+.1),w/2,h))
    if b-a>.5: q=[P(a),P(b)]; IN.append([(c-w/2-.15,a-.2),(c+w/2+.15,a-.2),(c+w/2+.15,b+.2),(c-w/2-.15,b+.2)] if ax=='y' else [(a-.2,c-w/2-.15),(b+.2,c-w/2-.15),(b+.2,c+w/2+.15),(a-.2,c+w/2+.15)])
def buildconn(i,q):
    ax,c,a,b,w,h,mt,leaf,frame,mat=q; L=b-a; o=(c-w/2,b) if ax=='y' else (b,c+w/2); r=Run(f'conn{i:02d}',o,0. if ax=='y' else -pi/2,w,L,h+.05)
    if L<.95:      # lined doorway through two walls
        m=MB(i); e=.205; [m.box((.02,L+2*e,h),(s*(w/2+.005)+w/2,-L/2,h/2),'z_ceil',b=.003) for s in(-1,1)]; m.box((w,L+2*e,.02),(w/2,-L/2,h+.005),'z_ceil',b=.003); m.box((w,L+2*e,.02),(w/2,-L/2,-.006),'stone',b=.003); r.at(m.mesh(f'SM_DoorLining_{int(w*100)}x{int(h*100)}_{int(L*100)}'),0,0)
    else:
        q=Run(f'lobby{i:02d}',r.w(-.12,0)[:2],r.a,w+.24,L,2.6); W_(q,[(0,-L),(0,0)],mat,name='WallL'); W_(q,[(q.W,0),(q.W,-L)],mat,name='WallR'); slab(q,0,q.W,-L-.21,.21); [ (q.at('CageLamp',q.W/2,-y,0,2.6,1),q.lamp(q.W/2,-y,2.26,26,(1,.93,.82))) for y in np.arange(L/max(1,round(L/4))/2,L,L/max(1,round(L/4)))]
    if frame: r.at(doorframe(w,h,mt),w/2,-L-.2,0); r.at(doorframe(w,h,mt),w/2,.2,pi) if L<.95 else None
    if leaf: r.at(doorleaf(w,h,mt),.062,-L-.16,-.42 if leaf==1 else -1.5,0,name=f'Door_{mat[2:]}_{i:02d}')

def wx(k,u): return Fr(*PLC[k]).w(u,0)[0]
CX={'kit':2.37,'staffwc':1.6,'property':4.9,'search':1.6,'reception':9.4,'intake':3.87,'armoury':1.5,'interrogation':1.3,'exam':2.2,'admission':1.6,'kitchen':3.4,'washup':1.5,'bath':5.4,'dry':3.05,'cold':1.25,'waste':1.72,'laundry':3.0,'latrines':3.1,'waiting':6.2,'registration':1.66}
def joints(ex):
    n0,n1=YN1+.2,YB_N-.2; m0,m1=YN0-G+.2,YN0-.2; s0,s1=YS0+.2,YS0+G-.2; o0,o1=YB_S+.2,YS1-.2; Z=dict(leaf=0,frame=0)
    for k in('kit','staffwc','property','search','reception','intake'): conn('y',wx(k,CX[k]),n0,n1,1.4 if k in('property','intake') else 1.0,mt={'property':'doorblue','intake':'doorblue'}.get(k,'doorgreen'),mat='z_'+k)
    conn('y',wx('duty',4.13),n0,n1,1.01,2.05,**Z); conn('y',wx('stairE',1.75+.55),n0,n1,1.0,2.1,**Z)
    for k,c,hw,h in(('lNO',1.48,1.48,2.4),('rNO',3.,3.,2.6),('eNO',1.15,1.15,2.17)): CUT.append((wx(k,c),YN1+.1,hw,h))
    for k in('armoury','interrogation','exam','admission'): conn('y',wx(k,CX[k]),m0,m1,1.0,mt='doorblue' if k in('armoury','interrogation') else 'doorgreen',mat='z_'+k)
    conn('y',wx('guard',4.49),m0,m1,1.01,2.2,**Z); conn('y',wx('holding',4.48),m0,m1,.95,2.1,**Z)
    for k,c,hw,h in(('lNI',2.1,2.1,2.7),('rNI',4.26,4.26,2.7)): CUT.append((wx(k,c),YN0-.1,hw,h))
    conn('y',X0+1.25,YC+.2,YN0-G-8.2,1.0,mat='z_guard'); conn('y',wx('lNI',1.35),YC+.2,YN0-.05-5.2-.2-5.2-.2,.9,mat='z_lNI',leaf=0,frame=0)
    rx=XC+3.5; conn('y',rx,5.55,YN0-.05-7.6-.2-3.1-.2,1.3,2.25,**Z); conn('y',rx,-5.55,YS0+.05+6.8+.2+2.9+.2,1.3,2.25,**Z)
    for k in('kitchen','washup','bath'): conn('y',wx(k,CX[k]),s0,s1,1.0 if k!='bath' else 1.3,mat='z_'+k)
    CUT.append((wx('lSI',2.75),YS0+.1,2.75,2.7)); CUT.append((wx('rSI',1.275),YS0+.1,3.93,2.7)); conn('y',wx('lSI',3.6),YS0+.05+6.8+.2+4.6+.2,-YC-.2,.9,mat='z_lSI')
    [conn('y',wx('visiting',u),s0,s1,.95,2.1,**Z) for u in(.84,10.41)]; conn('y',wx('parcel',.53),-YC-G+.2,-YC-.2,.78,2.1,**Z)
    cx_,cy_=PLC['changing'][0]; conn('y',cx_+5.8,s0,s1,1.0,mat='z_changing'); conn('x',cy_+1.84,cx_-.24,cx_-.2,1.26,2.15,**Z)
    CUT.append((wx('eSI',1.34),-YC-.1,1.34,2.7)); conn('y',wx('eSI',1.0),-YC-.2-6.-3.4,YS1-10.1+18.14,1.0,2.1,mt='doorgreen',leaf=0,frame=0); CUT.append((ex-.1,(YS0+YS1)/2,1.88,2.8))
    for k in('dry','cold','waste','laundry','latrines','waiting','registration'): conn('y',wx(k,CX[k]),o0,o1,1.0 if k!='waste' else 1.3,mt='doorblue' if k in('dry','cold') else 'doorgreen',mat='z_'+k)
    for k,c,hw,h in(('lSO',2.,2.,2.8),('rSO',3.72,3.72,2.6),('lift',-18.2,3.6,2.85)): CUT.append((wx(k,c),YS1-.1,hw,h))
    CUT.extend([(XC-6.6,0,1.75,2.5),(XC+6.6,0,1.75,2.5),(XN-20.,(YN0+YN1)/2,1.46,2.95),(XS+37.86,(YS0+YS1)/2,1.9,2.95),(106.6,YN0-.1,1.4,2.75)]); conn('y',106.9,YC+.2,2.2,1.2,2.15,**Z); conn('y',XG-9.+DP,2.0,2.06,.95,2.1,**Z)
    conn('x',0.,XG+6.82+.2,X0+.3-.2,2.4,2.35,**Z); CUT.append((XG-.1,0.,1.75,2.4)); conn('y',X0-2.0,2.28,2.34,1.0,mat='z_stairA'); conn('y',X0-3.06,-2.34,-2.28,1.05,mat='z_store',mt='doorblue')
def footprints(ex):
    for k,(o,an) in PLC.items():
        if k in('round','eNI','hub'): continue
        for q in {'lNO':[(-3.4,7.1,-7.8,3),(0,3,-1,0)],'lNI':[(0,4.2,-5.2,0),(.5,4.7,.2,5.4)],'rNO':[(-1.8,6,-4.2,0)],'eNO':[(0,2.3,-4.2,0)],'rNI':[(0,8.5,-7.6,0),(2.8,7.4,.2,3.3)],'lSI':[(-3.6,5.5,-6.8,0),(1.5,5.8,.2,4.8)],'lSO':[(0,4,-5.4,0)],'rSO':[(0,7.44,-5.2,0)],'rSI':[(-3.6,5.2,-6.8,0),(.3,4.9,.2,3.1)],'eSI':[(0,2.7,-6,0),(-2.2,4.1,0,3.2)],'eSO':[(0,3.75,-17.9,0),(-.4,3.8,.2,3.6)],'lift':[(-22,-14.4,-7,9.1)],'stairE':[(0,3.9,-7.35,0)],'stairA':[(0,4.6,-7.2,0)],'store':[(0,3.29,-7.45,0)],'north':[(0,2.91,-(XN-X0),0)],'south':[(0,3.79,-(ex-XS),0)],'central':[(0,3.64,-8.94,60)],'passA':[(0,4.15,-6.82,0)],'post':[(0,6.6,-7,0)]}.get(k) or [(0,DIM[k][0],-DIM[k][1],0)]: rect(o,an,*q)
    IN.append([(XC+6.6*math.cos(t),6.6*math.sin(t)) for t in np.linspace(0,2*pi,33)[:-1]]); IN.append([(8.04*math.cos(t),8.04*math.sin(t)) for t in np.linspace(0,2*pi,33)[:-1]]); IN.append([(8,-1.8),(XG,-1.8),(XG,1.8),(8,1.8)]); IN.append([(ex-12,-YC),(112,-YC),(112,YC),(ex-12,YC)])
    C=np.array([108.,YN0-.05-7.]); IN.append([(105.2,2.3),(108,2.3),(108,17),(105.2,17)]); IN.append([(107.,10.),(114,7.6),(114.9,10.2),(108,12.6)])
    for A in range(1,6):
        F=Fr((0,0),A*pi/3); IN.append([F.w(*q)[:2] for q in((8,-1.8),(25,-1.8),(33,-6.9),(34,-4.3),(29,0),(34,4.3),(33,6.9),(25,1.8),(8,1.8))])
        for s in(1,-1): G_=Fr(F.w(33.07,s*5.63)[:2],F.a+s*math.radians(20.87)); IN.append([G_.w(*q)[:2] for q in((-.5,-1.35),(25,-1.35),(25,1.35),(-.5,1.35))])
def endwalls(top,S):
    """outer end walls of the cell rows, which used to belong to the old galleries"""
    m=MB(9)
    for A in range(1,6):
        F=Fr((0,0),A*pi/3)
        for s in(1,-1):
            G_=Fr(F.w(33.07,s*5.63)[:2],F.a+s*math.radians(20.87))
            for x in(-.1,25.1):
                for e in(1,-1): a,b=(x,e*1.45),(x,e*5.05); wall(m,G_.w(*a)[:2],G_.w(*b)[:2],-.1,3.05,.2,(),'z_ext','z_ext',step=.5)
    put(m.mesh('SM_CellRow_EndWalls'))
def tocoll(name,parent,before,scene):
    c=bpy.data.collections.new(name); parent.children.link(c)
    for o in [o for o in scene.collection.objects if o.name not in before]: scene.collection.objects.unlink(o); c.objects.link(o)
    return c
KEYS={v:k for v,k in((27,'round'),(28,'post'),(29,'store'),(30,'hub'),(31,'passA'),(32,'stairA'),(48,'stairE'),(49,'lift'),(50,'central'),(51,'north'),(52,'south'),(53,'lNO'),(54,'lNI'),(55,'lSI'),(56,'lSO'),(57,'rNO'),(58,'rNI'),(59,'rSI'),(60,'rSO'),(61,'eNO'),(62,'eNI'),(63,'eSI'),(64,'eSO'))}
NOSTUB={2,8,11,17,18,19,26,27,30,48,51,56,57,61,64}
def main(out,only=None):
    ex=layout(XG); PLC['round']=((XC+6.6*.62,10.3/2),-pi/2); PLC['hub']=((.20508818,2.20045468),0.); PLC['post']=((XG-9.,1.8+.2+.26+6.97),0.); a=math.radians(-90)-math.atan2(.89078016,.45443449); c_=np.array(Fr((0,0),a).w(.36,-5.27)[:2]); PLC['eNI']=(tuple(np.array([108.,YN0-.05-7.])-c_),a)
    footprints(ex); joints(ex); reset(); lib._h.clear(); S=bpy.context.scene; S.name='Prison ground floor'; setup(); R_=S.collection; top={n:bpy.data.collections.new(n) for n in('01_BLOCK_A_ARMS','02_BLOCK_A_HUB','03_EAST_ROOMS','04_HALLS_AND_LINKS','05_DOORWAYS','06_ROOFS_AND_GROUND','07_CELLS','08_STORY_STATES')}; [R_.children.link(c) for c in top.values()]
    names=lambda:{o.name for o in R_.objects}; t=time.time()
    TI={int(l.split('|')[0]):l.strip().split('|')[1] for f in(1,2,3) for l in open(f'/home/user/w/chk/inv{f}.txt') if l[0].isdigit()}
    for v in list(range(1,33))+list(range(48,65)):
        if only and v not in only: continue
        b=names(); PLC.on=v in NOSTUB
        with contextlib.redirect_stdout(io.StringIO()): r=VIEWS[v]()
        PLC.on=False; tocoll(f'V{v:02d} {TI.get(v,"")}',top['03_EAST_ROOMS' if v<27 else '02_BLOCK_A_HUB' if v in(28,29,30,31,32) else '04_HALLS_AND_LINKS'],b,S)
    b=names(); W=3.64; lo,hi=XC+6.33,110.; west=X0+8.94+.3+.2+7.5
    if not only or 50 in only:
        corridor('centralW',(XC-6.33,YC),E_,W,XC-6.33-west,2.95,'z_central'); corridor('centralE',(hi,YC),E_,W,hi-lo,2.95,'z_central',F=True); corridor('northW',(XN-20.,YN1),E_,2.91,XN-20.-X0,2.95,'z_north',B=True,lamp='cage'); corridor('southE',(XS+37.86,YS1),W__,3.79,0.1,2.95,'z_south',dress=False) if 0 else corridor('southE',(ex-.2,YS1+3.79),E_,3.79,ex-.2-XS-37.86,2.95,'z_south'); corridor('approach',(XG-.2,1.8),E_,3.6,XG-.2-7.82,2.75,'z_passA')
        [corridor(f'arm{A}',Fr((0,0),A*pi/3).w(14.02,1.8)[:2],A*pi/3-pi/2,3.6,14.02-7.82,2.9,f'z_A{A}',floor='z_floor',dado=1.25) for A in range(1,6)]
    tocoll('Hall lengths between the pictured parts',top['04_HALLS_AND_LINKS'],b,S); b=names(); [buildconn(i,q) for i,q in enumerate(CONN)]; tocoll('Doorways and lobbies',top['05_DOORWAYS'],b,S)
    if not only or 33 in only:
        for A in range(1,6):
            b=names(); arm(A,A*pi/3); tocoll(f'Arm A{A}',top['01_BLOCK_A_ARMS'],b,S)
    b=names(); endwalls(top,S); tocoll('Cell row end walls',top['01_BLOCK_A_ARMS'],b,S)
    n=0; bpy.context.view_layer.update()
    for o in list(bpy.data.objects):       # window frames that would stand in a doorway
        if o.type=='MESH' and o.data.name.startswith('SM_Win') and any(math.hypot(o.matrix_world.translation.x-x,o.matrix_world.translation.y-y)<hw+.25 for x,y,hw,h in CUT): bpy.data.objects.remove(o); n+=1
    for o in list(bpy.data.objects):       # fittings of a hall wall that now has an opening in the same place, and columns that would stand in the north hall
        if o.type!='MESH' or not o.users_collection: continue
        c=o.users_collection[0].name; p=(o.matrix_world if o.parent else o.matrix_basis).translation
        if (c[:3] in('V50','V51','V52') or c.startswith('Hall lengths')) and o.data.name.startswith('SM_Conduit') and o.dimensions.z>.9 and max(o.dimensions.x,o.dimensions.y)<1.2 and any(abs(q.x-x)<hw+.1 and abs(q.y-y)<.6 for q in[o.matrix_world@(sum((Vector(k) for k in o.bound_box),Vector())/8)] for x,y,hw,h in CUT) or (c[:3] in('V50','V51','V52') or c.startswith('Hall lengths')) and re_.match(r'SM_(DoorLeaf|DoorFrame|ColdDoor|RadPanel|Bench|VentGrille|SwitchBox)',o.data.name) and any(abs(p.x-x)<hw+1.3 and abs(p.y-y)<1.35 for x,y,hw,h in CUT) or c[:3]=='V52' and re_.match(r'SM_(RadPanel|Bench)',o.data.name) and 63.6<p.x<71 and p.y<-18.5 or c.startswith('V58') and o.data.name.startswith('SM_HallColumn') and p.y>YN0-.3: bpy.data.objects.remove(o); n+=1
    for o in list(bpy.data.objects):
        if o.name.startswith('SM_Room_lift_'): bpy.data.objects.remove(o)
    print('windows removed from doorways',n,'objects',len(bpy.data.objects),round(time.time()-t),'s'); return S,top,ex
def roofs(top,S):
    """snow covered roofs with rendered edges, and the ground around the building"""
    b={o.name for o in S.collection.objects}; H={'property':5.0,'visiting':4.1}; Q=[]
    for i,P in enumerate(IN):
        ar=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])); P=P if ar>0 else P[::-1]; c=np.mean(P,0); Q.append((P,3.75+.004*i))
    k=PLC['property']; pc=np.array(Fr(*k).w(4.86,-7)[:2]); k=PLC['stairA']; sc=np.array(Fr(*k).w(2.3,-3.6)[:2]); k=PLC['stairE']; se=np.array(Fr(*k).w(1.95,-3.6)[:2])
    for A in range(1,6):
        F=Fr((0,0),A*pi/3)
        for s_ in(1,-1): G_=Fr(F.w(33.07,s_*5.63)[:2],F.a+s_*math.radians(20.87)); Q.append(([G_.w(*q)[:2] for q in((-.6,-5.2),(25.4,-5.2),(25.4,5.2),(-.6,5.2))],3.60+.004*A+.002*s_))
    for i,(P,z) in enumerate(Q):
        for c_,h in((pc,1.3),(sc,1.2),(se,2.4)): z+=h*(poly_in(c_,P) and np.linalg.norm(np.mean(P,0)-c_)<2.5)
        c=np.mean(P,0); P=[tuple(np.array(p)+(np.array(p)-c)/np.linalg.norm(np.array(p)-c)*.42) for p in P]; m=MB(i); poly(m,P,z,'snowfield'); poly(m,P,z-.55,'z_ceil',False)
        for p,q in zip(P,P[1:]+P[:1]): m.quad([(*p,z-.56),(*q,z-.56),(*q,z),(*p,z)],'z_ext')
        put(m.mesh(f'SM_Roof_{i:03d}'))
        P2=[tuple(np.array(p)-(np.array(p)-c)/np.linalg.norm(np.array(p)-c)*.27) for p in P]; m=MB(i); poly(m,P2,-.012-.00005*i,'z_floor'); put(m.mesh(f'SM_Subfloor_{i:03d}'))
    tocoll('Roofs',top['06_ROOFS_AND_GROUND'],b,S); b={o.name for o in S.collection.objects}
    m=MB(77); n_=lambda x,y,k:p9n(Vector((x*k,y*k,3.))); from mathutils import noise as mn; X=np.arange(-85,131,.75); Y=np.arange(-72,72.1,.75); xx,yy=np.meshgrid(X,Y); z=np.array([[-.17+.11*mn.fractal(Vector((x*.23,y*.23,1)),1,2,5) for x in X] for y in Y]); z=np.minimum(z,-.03); V=np.stack([xx,yy,z],-1).reshape(-1,3); w=len(X); hole=(63.5,71.5,42.6,47.7)
    F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(len(Y)-1) for i in range(w-1) if not(hole[0]<X[i]+.37<hole[1] and hole[2]<Y[j]+.37<hole[3])]; m.raw(V,F,'snowfield',uv=[(v[0]/3,v[1]/3) for v in V]); put(m.mesh('SM_Ground_Snow')); tocoll('Ground',top['06_ROOFS_AND_GROUND'],b,S)
if __name__=='__main__' and 'build' in sys.argv:
    import cells_in; out='/home/user/w/out/floor_raw.blend'
    S,top,ex=main(None); roofs(top,S); ST,sh=cells_in.bring(top,S); cells_in.states(ST,S); S.camera=bpy.data.objects['V50_central']
    TI={int(l.split('|')[0]):l.strip().split('|')[1] for f in(1,2,3) for l in open(f'/home/user/w/chk/inv{f}.txt') if l[0].isdigit()}; S['atlas_views']='1 to 64'; J0=dict(ra.J); ra.J.clear(); PLC.on=False
    if 'full' in sys.argv:
        for v in range(65,85):
            s=bpy.data.scenes.new(f'V{v:02d} {TI[v]}'[:60]); s.unit_settings.system='METRIC'; bpy.context.window.scene=s; setup(); assert bpy.context.scene==s
            with contextlib.redirect_stdout(io.StringIO()): VIEWS[v]()
            s.render.resolution_x,s.render.resolution_y=1672,941; s.cycles.samples=128; s['atlas_view']=v; print(v,len(s.objects),flush=True)
        bpy.context.window.scene=S; S.render.resolution_x,S.render.resolution_y=1672,941; S.cycles.samples=128; out=out.replace('floor_raw','floor_full')
    print('objects',len(S.objects),'meshes',len(bpy.data.meshes),'lights',sum(o.type=='LIGHT' for o in S.objects)); bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print(os.path.getsize(out)/1e6)
