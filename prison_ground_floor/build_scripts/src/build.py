import sys,json,time; sys.path.insert(0,'/home/user/w/src')
from props3 import *
from mathutils import noise as mn
S=reset(); T0=time.time(); rnd=random.Random(7)
C={k:coll(k) for k in('01_CELL_WINGS','02_HUB_BLOCK_A','03_EAST_BUILDING','04_GROUNDS','05_ROOFS_CEILINGS','06_LIGHTS','07_CAMERAS')}
def sub(p,n): return coll(n,C[p])
RC=C['05_ROOFS_CEILINGS']; LC=C['06_LIGHTS']
def log(*a): print(f'[{time.time()-T0:6.1f}]',*a,flush=True)
HC=2.9; HB=3.6; HT=4.0
WARM=(1,.74,.45); COOL=(.80,.93,1.0)
class Frame:
    """2D placement frame, s=-1 mirrors Y so opposite cell rows share left/right logic"""
    def __init__(f,o,ang,s=1,c=None): f.o=Vector((*o,0)); f.a=ang; f.s=s; f.c=c
    def w(f,x,y,z=0): y*=f.s; c,s=math.cos(f.a),math.sin(f.a); return (f.o.x+x*c-y*s,f.o.y+x*s+y*c,z)
    def put(f,me,x,y,z=0,rz=0,c=None,name=None,r=None,scale=None): 
        q=f.a+f.s*rz; return put(me,f.w(x,y,z),(r[0],r[1],q) if r else q,c or f.c,name,scale)
    def lamp(f,x,y,z,**k): return light(f.w(x,y,z),c=LC,**k)
# =============================================================== cell modules
UO=.35
def cellshell(k,s):
    n=f'SM_CellShell_{k+1}_{"L" if s<0 else "R"}'; m=MB(1000+k*2+(s<0)); cw=['cellwallA','cellwallB','cellwallA','cellwallB','cellwallB','cellwallA','cellwallB','cellwallA'][k]; hw='hallwall'; e=.0
    u=(1 if s>0 else -1)*k*.625
    wall(m,(0,0),(2.5,0),0,HC+.12,.2,[(1.57,2.41,0,1.98)],cw if s>0 else hw,hw if s>0 else cw,disp=1,uo=u,cap=False)
    wall(m,(0,s*3.375),(2.5,s*3.375),-.3,HC+.25,.35,[(.61,1.87,1.95,2.5)],'extconc' if s>0 else cw,cw if s>0 else 'extconc',disp=1,uo=.3*k,cap=False,jit=.008)
    wall(m,(0,s*.05),(0,s*3.24),0,HC+.02,.14,(),['cellwallB','cellwallA'][k%2],cw,disp=1,uo=.21*k,cap=False)
    m2=MB(5); sc=.045
    y0,y1=(-.1,3.24) if s>0 else (-3.24,.1); m.push((0,0,0)); floorgrid(m,0,y0,2.5,y1,0,'floor',sc,.006); m.pop()
    if k: # shift floor texture between modules
        off=(k*.37,k*.61); 
        q=len(m.uv); nf=sum(len(f) for f,mm in zip(m.f,m.m) if m.mats[mm]=='floor'); i=q-nf; m.uv[i:]=[(a+off[0],b+off[1]) for a,b in m.uv[i:]]
    return m.mesh(n)
def cellceil(k):
    m=MB(7); floorgrid(m,0,-3.24,2.5,.1,HC,'ceiling',.07,.008,up=False); o=(k*.31,k*.17); m.uv=[(a+o[0],b+o[1]) for a,b in m.uv]; return m.mesh(f'SM_CellCeiling_{k+1}')
SH={(k,s):cellshell(k,s) for k in range(8) for s in(1,-1)}; CE=[cellceil(k) for k in range(4)]; log('cell shells',sum(len(m.polygons) for m in SH.values()))
def patchmesh():
    m=MB(3); r=random.Random(5); P=[((.42+.10*math.sin(3*a+1)+.05*math.sin(7*a))*math.cos(a)*1.25,(.42+.10*math.sin(3*a+1)+.05*math.sin(7*a))*math.sin(a)*.85) for a in np.linspace(0,2*pi,48)[:-1]]; n=len(P)
    V=[(0,0,.010)]+[(x*f,y*f,z) for f,z in((.5,.010),(.92,.0095),(1,.001)) for x,y in P]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in(0,1) for i in range(n)]
    m.raw(V,F,'patch',uv=[(x/2,y/2) for x,y,z in V]); return m.mesh('SM_FloorRepairPatch')
cells=json.load(open('/home/user/w/cells.json')); cells=[[q[3],q[2],q[1],q[0]] if i%20>=10 else q for i,q in enumerate(cells)]
def buildcell(i):
    q=[Vector(p) for p in cells[i]]; num=i+1; al=(q[1]-q[0]).normalized(); ot=(q[3]-q[0]).normalized(); s=1 if al.x*ot.y-al.y*ot.x>0 else -1; wing=f'A{i//40+1}'; gal=wing+('a' if i%40<20 else 'b'); k=i%10
    root=sub('01_CELL_WINGS',wing); gc=coll(f'Gallery_{gal}',root); cc=coll(f'Cell_{num:03d}',gc); F=Frame(q[0],math.atan2(al.y,al.x),s,cc); r=random.Random(num*17)
    P_=lambda n,x,y,z=0,rz=0,v=None,nm=None,c=None: F.put(P(n,r.randrange(9) if v is None else v),x,y,z,rz,c,nm)
    put(SH[k%8,s],F.w(0,0),F.a,cc,f'Cell_{num:03d}_Shell')
    ce=CE[(num*3)%4]; put(ce,F.w(0,3.14 if s>0 else 0) if s>0 else F.w(0,.0),F.a if s>0 else F.a,coll('Cell_Ceilings',RC),f'Cell_{num:03d}_Ceiling')
    F.put(P('CellDoorFrame'),1.99,0,0,0 if s>0 else pi,name=f'Cell_{num:03d}_DoorFrame')
    dv=r.randrange(4) if num!=107 else 1
    d=put(P('CellDoor',dv),F.w(1.59 if s>0 else 2.39,-.062,0),F.a if s>0 else F.a+pi,cc,f'Cell_{num:03d}_Door_LOCKED'); d['locked']=True; d['cell']=num
    n=number(f'{num:03d}',.15); o=put(n,(0,0,0),0,cc,f'Cell_{num:03d}_DoorNumber'); o.parent=d; o.location=(.40,-.0215,1.80)
    P_('CellWindow',1.24,3.33,2.225,pi if s>0 else 0,v=r.randrange(3) if num!=107 else 0)
    home=num==107; j=lambda a:r.uniform(-a,a)
    P_('PalletBunk',.53,1.64,0,-pi/2+j(.015)); P_('StrawBunk',.53,1.64,.138,-pi/2 if r.random()<.5 else pi/2); P_('SleepingMat',.53,1.66,.142,-pi/2+j(.03)); P_('StrawPillow',.53+j(.03),2.38,.180,j(.12))
    if home or r.random()<.38: P_('BlanketFolded',.52+j(.05),.98+j(.05),.188,j(.2),v=0 if home else None)
    else: P_('BlanketDraped',.53,1.64,.004,-pi/2)
    P_('StrawFloor',1.0,1.5,.004,r.uniform(0,6)); 
    P_('SquatToilet',2.03,2.80,.0,-pi/2); P_('LowPartition',1.57,2.44,0,pi/2)
    P_('SlopBucket',1.30+j(.04),2.93+j(.05),.004,r.uniform(0,6)); P_('EnamelBowl',1.38+j(.08)*(not home),1.32+j(.2)*(not home),.007,r.uniform(0,6),v=0 if home else None); P_('TinMug',1.62+j(.06),1.42+j(.1),.006,r.uniform(0,6))
    lit=home or r.random()<.80; P_('BareBulb',1.25,1.55,HC-.006,r.uniform(0,6),v=0 if lit else 1)
    if lit: F.lamp(1.25,1.55,HC-.62,e=r.choice([50,58,64,38]) if not home else 75,col=WARM,r=.028)
    D=lambda key,w,x,y,z,rz,mt='scratch': F.put(decal(key,w,mt),x,y,z,rz if s>0 else rz+0)
    if home:
        F.put(patchmesh(),1.45,1.05,.004); ry=-pi/2 if s>0 else -pi/2
    # scratched messages. wall faces: x=.07 (bed side), x=2.43 far side
    ks=['tally1','tally2','msg1','msg2','msg3','msg4','sun']; pick=['tally1','key','msg1'] if home else r.sample(ks,r.choice([0,1,1,2]))
    for t,key in enumerate(pick): 
        y=[1.15,1.9,.75][t%3]; z=[.95,.72,1.35][t%3]; o=F.put(decal(key,.42),.078 if t!=1 else 2.422,y,z,0); o.rotation_euler=(0,0,F.a+(-pi/2 if t!=1 else pi/2))
    return F,s
galfl=None
def corr(m,x0,x1,W,zr,zb,amp,sl,mat='roof',ov=.35,pitch=.076):   # one corrugated slope, ridge at y=0 eave at y=W*sl
    n=int((x1-x0)/pitch*6); xs=np.linspace(x0,x1,n+1); vs=np.linspace(0,1,13); X,Vv=np.meshgrid(xs,vs); lap=((Vv*3)%1)*.012
    Y=Vv*W*sl; Z=zr+(zb-zr)*Vv+amp*np.sin((X-x0)/pitch*2*pi)+.02*np.sin(X*1.3+Vv*5)*Vv+lap*0; V=np.stack([X,Y,Z],-1).reshape(-1,3); w=n+1; F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(12) for i in range(n)]
    if sl<0: F=[f[::-1] for f in F]
    F=[f for f in F]; m.raw(V,F,mat,uv=np.stack([X/3,Vv*W/3+.13*sl],-1).reshape(-1,2).tolist()); m.raw(V-np.array([0,0,.006]),[f[::-1] for f in F],mat,uv=np.stack([X/3,Vv*W/3],-1).reshape(-1,2).tolist())
    def sn(u,v): x=x0+(x1-x0)*u; y=v*W; q=mn.fractal(Vector((x*.35,y*.5*sl+9,x0)),1,2,4); return (x,y*sl,zr+(zb-zr)*v+max(-.05,.045+.16*q)*min(1,8*(1-v)+.3))
    m.grid(sn if sl>0 else (lambda u,v:sn(1-u,v)),160,34,'snow')
def pitched(name,L,W,zr,zb,ov=.45,gable=True):
    m=MB(33); [corr(m,-ov,L+ov,W/2+ov,zr,zb-(zr-zb)*ov/(W/2),.013,s) for s in(1,-1)]
    m.lathe([(.09,0),(.09,L+2*ov)],14,'roof',(-ov,0,zr+.0),(0,pi/2,0),cap=(0,0))
    if gable:
        for x,sg in((.0,-1),(L,1)): V=[(x,-W/2,zb-.12),(x,W/2,zb-.12),(x,0,zr-.02)]; f=(0,1,2) if sg>0 else (2,1,0); m.raw(V,[f],'extconc',uv=[(a[1]/4,a[2]/4) for a in V]); V=[(x-sg*.2,b,c) for _,b,c in V]; m.raw(V,[f[::-1]],'conc')
    return m.mesh(name)
ROOFG=pitched('SM_GalleryRoof',25,9.95,4.75,3.12); log('roof',len(ROOFG.polygons))
m=MB(41); floorgrid(m,-.05,-1.27,25.05,1.27,-.002,'floor',.06,.006); GF=m.mesh('SM_GalleryFloor')
m=MB(42); floorgrid(m,-.05,-1.35,25.05,1.35,HC,'ceiling',.09,.008,up=False); GC=m.mesh('SM_GalleryCeiling')
def endwall():
    m=MB(43); wall(m,(25.14,-4.99),(25.14,4.99),-.3,3.12,.28,[(-.63+4.99,.63+4.99,1.95,2.5)],'cellwallA','extconc',step=.4); wall(m,(-.17,1.25),(-.17,4.99),-.3,3.12,.2,(),'extconc','conc'); wall(m,(-.17,-4.99),(-.17,-1.25),-.3,3.12,.2,(),'extconc','conc'); return m.mesh('SM_GalleryEndWalls')
EW=endwall()
m=MB(44); wall(m,(25.14,-1.27),(25.14,1.27),0,HC,.30,[(.64,1.90,1.95,2.5)],'hallwall','extconc',disp=1); 
m=MB(45); m.push((0,0,0),(0,0,pi/2)); [m.box((2.62,.12,.014),(0,0,z),'iron',b=.001) for z in(-.007,-.213)]; m.box((2.62,.009,.2),(0,0,-.11),'iron',b=0); m.pop(); BEAM=m.mesh('SM_SteelBeam_Gallery')
for i in range(200): buildcell(i)
log('200 cells')
for g in range(10):
    a=[Vector(p) for p in cells[g*20]]; b=[Vector(p) for p in cells[g*20+10]]; al=(a[1]-a[0]).normalized(); o=(a[0]+b[0])/2; wing=f'A{g//2+1}'; gal=wing+'ab'[g%2]; gc=coll(f'Gallery_{gal}'); F=Frame(o,math.atan2(al.y,al.x),1,gc); r=random.Random(g+99); rc=coll('Gallery_Roofs',RC)
    F.put(GF,0,0,name=f'{gal}_Floor'); F.put(GC,0,0,c=coll('Gallery_Ceilings',RC),name=f'{gal}_Ceiling'); F.put(EW,0,0,name=f'{gal}_EndWalls'); F.put(ROOFG,0,0,c=rc,name=f'{gal}_Roof'); F.put(P('CellWindow'),25.12,0,2.225,pi/2)
    F.put(P('GrilleGate'),.22,0,0,-pi/2,name=f'{gal}_SecurityGate')
    for x in(5.0,10.0,15.0,20.0): F.put(BEAM,x,0,HC+.004)
    for i,x in enumerate((2.5,7.5,12.5,17.5,22.5)): off=r.random()<.16 and i>0; F.put(P('CagedLamp',1 if off else 0),x,0,HC-.004,r.random()*6); off or F.lamp(x,0,HC-.30,e=85 if (i%2==0) else 60,col=(1,.84,.62),r=.05)
    for i in range(10): F.put(P('PipeStraight',1 if r.random()<.25 else 0),1.25+i*2.5,1.02,2.52)
    for i in range(5): F.put(P('CableSag',r.randrange(3)),2.5+i*5,-1.235,2.66)
    for x in(3.4,11.2,18.9): F.put(P('DrainGrate'),x+r.uniform(-.5,.5),r.uniform(-.35,.35),.006,r.uniform(-.05,.05))
    F.put(P('CastIronStove'),4.45-1.55+5,.80 if g%2 else -.80,0,pi if g%2 else 0,name=f'{gal}_Stove'); sd=-1 if g%2 else 1
    F.put(P('PlankTable'),13.3,sd*.88,0); F.put(P('RotaryPhone'),13.55,sd*.9,.78,0 if sd<0 else pi); F.put(P('WallTelephone'),18.2,sd*1.24,1.5,0 if sd<0 else pi); F.put(P('Stool',g%2),12.95,sd*.35,0,r.random()); F.put(P('DeskClutter',g%3),13.1,sd*.88,.78,0 if sd<0 else pi,scale=.8)
    F.put(P('WoodenCrate',g%3),5.45+2.6*(g%2),-sd*.95 if g%2 else sd*.95,0,.05); F.put(P('Bench',0),16.0+2.3,-sd*1.03,0); F.put(P('FireBucketStand'),10.72,sd*1.24,0,0 if sd<0 else pi); F.put(P('Loudspeaker'),.75,-1.24,2.35); F.put(P('CoalScuttle'),8.9,.95 if g%2 else -.95,0)
    for y in(1.24,-1.24): F.put(decal('wall'+str(g%3),2.1,'paint_red'),23.4 if y>0 else 3.2,y,2.28,pi if y>0 else 0)
    for i in range(4): F.put(P('StrawFloor',i),r.uniform(2,24),r.uniform(-.6,.6),.004,r.random()*6)
    F.put(sign(f'arm_{wing}',.42),1.1,1.24,2.25,pi)
    for i in range(10): 
        for s_ in(1,-1): F.put(P('Icicles',r.randrange(2)),1.25+i*2.5,s_*5.33,2.99,0,c=rc)
    for i in range(6): 
        for s_ in(1,-1): r.random()<.75 and F.put(P('Snowdrift',r.randrange(3)),2+i*4.2,s_*4.98,-.16,0 if s_<0 else pi,c=sub('04_GROUNDS','Snow'))
    for x in(6,18.5): F.put(P('RoofChimney'),x,1.9 if x<9 else -1.9,3.6,c=rc)
log('galleries')
# =============================================================== arms (stem + fork)
def tessfloor(m,P,z,mat,up=True): poly(m,P,z,mat,up)
P9=[(-14,1.8),(-25,1.8),(-32.59,6.89),(-33.55,4.37),(-28,0),(-33.55,-4.37),(-32.59,-6.89),(-25,-1.8),(-14,-1.8)]
arms={}
jj=json.load(open('/home/user/w/p1.json')); f=lambda p:((p[0]-516)/6.82,(646-p[1])/6.82)
for q in jj:
    if len(q['i'])==9 and q['i'][0][0]=='l' and q['w'] is None: 
        P_=[f(i[1]) for i in q['i']]; c=(sum(p[0] for p in P_)/9,sum(p[1] for p in P_)/9); an=math.degrees(math.atan2(c[1],c[0]))%360; arms[{60:'A1',120:'A2',180:'A3',240:'A4',300:'A5'}[min((60,120,180,240,300),key=lambda t:abs(t-an))]]=P_
for wing,PP in arms.items():
    c=sub('01_CELL_WINGS',wing); m=MB(60); poly(m,PP,0,'floor'); put(m.mesh(f'SM_{wing}_StemFloor'),c=c); A=sum(PP[i][0]*PP[(i+1)%9][1]-PP[(i+1)%9][0]*PP[i][1] for i in range(9)); m=MB(61)
    for i in range(9):
        if i in(2,5,8): continue
        a,b=PP[i],PP[(i+1)%9]; L=math.dist(a,b); op=[(L/2-.63,L/2+.63,1.95,2.5)] if i in(0,7,3,4) and L>3 else []; wall(m,a,b,-.3,3.3,.2,op,'block' if A>0 else 'extconc','extconc' if A>0 else 'block',ext=(.1,.1),step=.4)
        if op: F=Frame(a,math.atan2(b[1]-a[1],b[0]-a[0]),1,c); F.put(P('CellWindow',i%3),L/2,0,2.225,0 if A>0 else pi)
    put(m.mesh(f'SM_{wing}_StemWalls'),c=c); m=MB(62); poly(m,PP,HC+.1,'ceiling',False); poly(m,PP,3.3,'snow',True); put(m.mesh(f'SM_{wing}_StemCeiling'),c=RC)
    mid=((PP[0][0]+PP[8][0])/2,(PP[0][1]+PP[8][1])/2); d=Vector(PP[1])-Vector(PP[0]); F=Frame(mid,math.atan2(d.y,d.x),1,c)
    for x in(2.2,7.0,12.2): F.put(P('CagedLamp'),x,0,HC+.095); F.lamp(x,0,HC-.2,e=100,col=(1,.84,.62),r=.05)
    F.put(P('Radiator'),4.6,-1.69,0); F.put(P('Bench',0),4.6,1.45,0); F.put(P('DrainGrate'),8.2,.2,.004); F.put(sign('arm_'+wing,.6),1.2,1.69,2.0,pi); F.put(P('WoodenCrate',1),9.2,-1.3,0,.1); F.put(decal('wall0',2.4,'paint_red'),8.6,1.69,2.35,pi); [F.put(P('PipeStraight',i%2),1.25+i*2.5,-1.45,2.62) for i in range(4)]
log('arms')
# =============================================================== hub
hc=C['02_HUB_BLOCK_A']; H12=[(14.49,3.88),(10.61,10.61),(3.88,14.49),(-3.88,14.49),(-10.61,10.61),(-14.49,3.88),(-14.49,-3.88),(-10.61,-10.61),(-3.88,-14.49),(3.88,-14.49),(10.61,-10.61),(14.49,-3.88)]
m=MB(70); floorgrid(m,-14.5,-14.5,14.5,14.5,-.004,'floor',.25,.006); V=m.v[0]; keep=[]
def inP(x,y,P): 
    k=False;j=len(P)-1
    for i in range(len(P)): 
        if (P[i][1]>y)!=(P[j][1]>y) and x<(P[j][0]-P[i][0])*(y-P[i][1])/(P[j][1]-P[i][1])+P[i][0]: k=not k
        j=i
    return k
m=MB(70); poly(m,H12,-.0,'floor'); put(m.mesh('SM_Hub_Floor'),c=hc)
m=MB(71); winpos=[]
for i in range(12):
    a,b=H12[i],H12[(i+1)%12]; L=math.dist(a,b); op=[]
    if i in(0,2,4,6,8,10) and False: pass
    mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2; ang=round(math.degrees(math.atan2(my,mx)))%360
    if ang in(60,120,180,240,300): op=[(L/2-1.72,L/2+1.72,0,2.9)]
    elif ang==0: op=[(L/2-1.85,L/2+1.85,0,3.2)]
    else: op=[(L*t-.63,L*t+.63,2.3,2.85) for t in(.28,.72)]; winpos+=[(a,b,L*t) for t in(.28,.72)]
    wall(m,a,b,-.3,HT,.35,op,'block','extconc',ext=(.12,.12),step=.4)
put(m.mesh('SM_Hub_Walls'),c=hc)
for a,b,t in winpos: Frame(a,math.atan2(b[1]-a[1],b[0]-a[0]),1,hc).put(P('CellWindow'),t,0,2.575,0)
def ceilrect(m,x0,y0,x1,y1,z,mat,holes=(),up=False,st=2.):
    xs=sorted({x0,x1,*[h for q in holes for h in(q[0],q[2]) if x0<h<x1]}); ys=sorted({y0,y1,*[h for q in holes for h in(q[1],q[3]) if y0<h<y1]}); sc=M[mat][1]
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            cx,cy=(xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2
            if any(h[0]<cx<h[2] and h[1]<cy<h[3] for h in holes): continue
            poly(m,[(xs[i],ys[j]),(xs[i+1],ys[j]),(xs[i+1],ys[j+1]),(xs[i],ys[j+1])],z,mat,up)
def clippoly(P,x0,y0,x1,y1):   # clip convex polygon to a rectangle
    for ax,lim,sg in((0,x0,1),(0,x1,-1),(1,y0,1),(1,y1,-1)):
        o=[]
        for i in range(len(P)):
            a,b=P[i],P[(i+1)%len(P)]; ia=(a[ax]-lim)*sg>=-1e-9; ib=(b[ax]-lim)*sg>=-1e-9
            if ia: o.append(a)
            if ia!=ib: t=(lim-a[ax])/(b[ax]-a[ax]); o.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
        P=o
        if len(P)<3: return []
    return P
S1=(-2.45,8.0,2.45,12.6); S2=(74.4,15.1,79.6,20.65)
m=MB(72)
for x0,x1,y0,y1 in((-15,-2.45,-15,15),(2.45,15,-15,15),(-2.45,2.45,-15,8.0),(-2.45,2.45,12.6,15)):
    q=clippoly(H12,x0,y0,x1,y1); q and (poly(m,q,HB,'ceiling',False),poly(m,q,HT+.02,'snow',True))
put(m.mesh('SM_Hub_Ceiling'),c=RC)
def stairs(name,x0,y0,x1,y1,c,wallmat='block'):   # front (entry) at y0, rises to HT
    m=MB(75); W=x1-x0; D=y1-y0; n=11; rise=HT/(2*n); go=.28; f0=(W-.25)/2; land=n*go
    for k in range(n):
        for z,mt,b in((0,'conc',.008),): m.box((f0,go+.02,rise),(x0+f0/2,y0+.15+go*(k+.5),rise*(k+.5)),mt,b=b); m.box((f0,go+.02,rise),(x1-f0/2,y0+.15+land-go*(k+.5),HT/2+rise*(k+.5)),mt,b=b); m.box((f0,.035,.012),(x0+f0/2,y0+.15+go*k+.02,rise*(k+1)+.002),'steel',b=.002)
    for x,za,zb,ya,yb in((x0+f0/2,0,HT/2,y0+.15,y0+.15+land),(x1-f0/2,HT,HT/2,y0+.15,y0+.15+land)):
        L=math.hypot(land,HT/2); m.box((f0,L,.14),(x,(ya+yb)/2,(za+zb)/2-.02-.09),'conc',(math.atan2(zb-za,yb-ya),0,0),b=.01)
    m.box((W,D-land-.15,.16),((x0+x1)/2,(y0+.15+land+y1)/2,HT/2-.08),'conc',b=.01)
    for x,a,b in((x0+f0+.05,(y0+.2,0),(y0+.15+land,HT/2)),(x1-f0-.05,(y0+.2,HT),(y0+.15+land,HT/2))):
        for h in(.5,.95): m.rod((x,a[0],a[1]+h+.1),(x,b[0],b[1]+h),.02,'iron',10)
        for k in range(8): t=k/7; y=a[0]+(b[0]-a[0])*t; z=a[1]+(b[1]-a[1])*t; m.rod((x,y,z),(x,y,z+1.0),.013,'iron',8)
    put(m.mesh(f'SM_{name}_Stair'),c=c); m=MB(76); wall(m,(x0-.1,y1+.1),(x0-.1,y0),0,HB,.2,(),wallmat,wallmat); wall(m,(x1+.1,y0),(x1+.1,y1+.1),0,HB,.2,(),wallmat,wallmat); wall(m,(x1+.2,y1+.1),(x0-.2,y1+.1),0,HB,.2,(),wallmat,wallmat); put(m.mesh(f'SM_{name}_Walls'),c=c)
    m=MB(77)
    for a,b in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): wall(m,a,b,HB,HT+2.6,.12,(),'adminwall','extconc',ext=(.06,.06))
    poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],HT+2.6,'ceiling',False); poly(m,[(x0-.1,y0-.1),(x1+.1,y0-.1),(x1+.1,y1+.1),(x0-.1,y1+.1)],HT+2.72,'snow'); put(m.mesh(f'TEMP_{name}_ShaftCap_until_floor2'),c=RC); light(((x0+x1)/2,(y0+y1)/2,HT+1.9),e=60,col=COOL,r=.1,c=LC)
stairs('S1',*S1,hc)
HF=Frame((0,0),0,1,hc)
# store
m=MB(78); sx,y0,y1=3.1,-12.4,-8.2; wall(m,(-sx,y1),(sx,y1),0,HB,.2,[(sx-.675,sx+.675,0,2.15)],'block','conc'); wall(m,(sx,y1),(sx,y0),0,HB,.2,(),'block','conc'); wall(m,(sx,y0),(-sx,y0),0,HB,.2,(),'block','conc'); wall(m,(-sx,y0),(-sx,y1),0,HB,.2,(),'block','conc'); put(m.mesh('SM_HubStore_Walls'),c=hc)
def door(F,x,y,rz,open_=1.35,v=0,name=None): F.put(P('RoomDoorFrame'),x,y,0,rz); a=Frame(F.w(x,y)[:2],F.a+rz,1,F.c); a.put(P('RoomDoor',v),-.645,-.03,0,open_,name=name)
door(HF,0,-8.2,pi,1.3,0,'Store_Door')
for x,v in((-2.0,1),(2.0,4)): HF.put(P('Shelving',v),x-(.0),-12.29,0,0)
HF.put(P('WoodenCrate',0),-2.5,-9.2,0,.2); HF.put(P('WoodenCrate',2),2.4,-9.3,0,-.1); HF.put(P('OilDrum',1),2.55,-10.6,0); HF.put(P('BareBulb'),0,-10.4,HB); light((0,-10.4,HB-.62),e=45,col=WARM,c=LC); HF.put(sign('room_store',.62),1.25,-8.09,2.0,0)
for a in(0,pi/2,pi,3*pi/2): p=Vector((7.87,7.87)); q=(p.x*math.cos(a)-p.y*math.sin(a),p.x*math.sin(a)+p.y*math.cos(a)); put(P('TrianglePier'),(*q,0),a,hc)
# octagonal post 01
O8=[(6.38,2.64),(2.64,6.38),(-2.64,6.38),(-6.38,2.64),(-6.38,-2.64),(-2.64,-6.38),(2.64,-6.38),(6.38,-2.64)]; m=MB(80); g=MB(81)
for i in range(8):
    a,b=O8[i],O8[(i+1)%8]; L=math.dist(a,b); op=[(.35,L-.35,1.1,2.35)]
    if i==7: op=[(L/2-.85,L/2+.85,0,2.15),(.35,L/2-1.05,1.1,2.35),(L/2+1.05,L-.35,1.1,2.35)]
    if i==3: op=[]
    wall(m,a,b,0,HB,.25,op,'adminwall','block',ext=(.05,.05))
    F=Frame(a,math.atan2(b[1]-a[1],b[0]-a[0]),1,hc)
    for s0,s1,zb,zt in op:
        if zb<1: continue
        n=max(1,round((s1-s0)/.85)); g.push(Matrix.Translation((*a,0))@Matrix.Rotation(F.a,4,'Z'))
        g.box((s1-s0,.10,.06),((s0+s1)/2,0,zb+.03),'green'); g.box((s1-s0,.10,.06),((s0+s1)/2,0,zt-.03),'green'); g.box((s1-s0+.1,.42,.035),((s0+s1)/2,.12,zb-.0),'conc',b=.006)
        for k in range(n+1): g.box((.05,.09,zt-zb),(s0+.025+(s1-s0-.05)*k/n,0,(zb+zt)/2),'green')
        for k in range(n): g.box(((s1-s0)/n-.05,.006,zt-zb-.1),(s0+(s1-s0)*(k+.5)/n,0,(zb+zt)/2),'glass',b=0)
        for k in range(int((s1-s0)/.14)): g.cyl(.007,zt-zb,(s0+.07+k*.14,-.10,(zb+zt)/2),mat='iron',seg=8)
        g.pop()
put(m.mesh('SM_Post01_Walls'),c=hc); put(g.mesh('SM_Post01_Glazing'),c=hc); m=MB(82); poly(m,[(x*.985,y*.985) for x,y in O8],.004,'floordry'); put(m.mesh('SM_Post01_Floor'),c=hc)
PF=Frame((6.38,0),-pi/2,1,hc); PF.put(P('PostDoorLeaf'),-.84,0,.0,1.3); put(P('PostDoorLeaf'),(6.38,-.84,0),pi/2-.12,hc)
HF.put(P('Switchboard'),-6.24,0,0,-pi/2); HF.put(P('KeyBoard'),-6.24,1.45,1.75,-pi/2); HF.put(sign('map_block',1.1),-6.24,-1.55,1.75,-pi/2); HF.put(P('WoodChair'),-5.0,.1,0,pi/2)
HF.put(P('CastIronStove'),0,0,0); m=MB(83); m.lathe([(.06,2.40),(.06,HB)],20,'soot',(0,-.13,0),cap=(0,0)); 
for a,cl in((pi/4,0),(3*pi/4,1),(5*pi/4,2),(7*pi/4,0)):
    x,y=4.0*math.cos(a),4.0*math.sin(a); HF.put(P('Desk'),x,y,0,a+pi/2); HF.put(P('DeskClutter',cl),x,y,.774,a+pi/2); HF.put(P('WoodChair'),x-.85*math.cos(a),y-.85*math.sin(a),0,a-pi/2+.2)
HF.put(P('RotaryPhone'),4.0*math.cos(pi/4)+.35,4.0*math.sin(pi/4)-.35,.774,2.6); HF.put(P('RotaryPhone'),2.6,-3.2,.774,.5); HF.put(P('FieldRadio'),-2.65,-2.75,.774,-.8); HF.put(P('Typewriter'),-2.8,2.85,.774,.8); HF.put(P('Bench',1),0,5.6,0); HF.put(P('Bench',1),0,-5.6,0); HF.put(P('Lockers',1),-4.6,4.05,0,-3*pi/4); HF.put(P('CoalScuttle'),.75,.5,0); HF.put(P('Kettle'),.12,.05,.80); HF.put(P('AmmoCrates'),-4.45,-4.6,0,-pi/4)
for x,y in((-3,0),(3,0),(0,3.4),(0,-3.4)): HF.put(P('FluorescentFixture',0),x,y,HB,0); light((x,y,HB-.24),'AREA',60,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12)
HF.put(sign('room_post',.7),6.53,1.55,2.45,-pi/2); HF.put(sign('slogan_s4',3.4),0,6.52,2.95,0); HF.put(sign('slogan_s1',3.4),0,-6.52,2.95,pi); HF.put(P('WallClock'),6.22,-1.6,2.75,pi/2)
for k in range(12):
    a=pi/12+k*pi/6; R=10.6; x,y=R*math.cos(a),R*math.sin(a); 
    if abs(x)<3.4 and abs(y)>7: continue
    HF.put(P('CagedLamp'),x,y,HB); light((x,y,HB-.32),e=300 if k%5 else 130,col=(1,.80,.56),r=.05,c=LC)
for a in range(6):
    t=a*pi/3; x,y=8.3*math.cos(t),8.3*math.sin(t); HF.put(P('FluorescentFixture',0),x,y,HB,t+pi/2); light((x,y,HB-.24),'AREA',85,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12).rotation_euler=(0,0,t+pi/2)
for a in(0,1,2,3,4,5): t=a*pi/3+pi/6; [HF.put(P('SteelBeam'),(6.7+k+.5)*math.cos(t),(6.7+k+.5)*math.sin(t),HB,t) for k in range(7)]
for a,ps in((30,'Radiator'),(150,'Radiator'),(210,'Radiator'),(330,'Radiator')): t=math.radians(a); HF.put(P(ps),13.72*math.cos(t),13.72*math.sin(t),0,t+pi/2)
for a,k in((60,'A1'),(120,'A2'),(180,'A3'),(240,'A4'),(300,'A5')): t=math.radians(a); HF.put(sign('arm_'+k,.62),13.79*math.cos(t),13.79*math.sin(t),3.25,t+pi/2); 
for x,y,rz in((8.6,2.6,.3),(-9.5,-4.6,1.2),(-8.6,5.0,.2),(8.8,-5.2,2)): HF.put(P('WoodenCrate',int(x*3)%3),x,y,0,rz)
for x,y in((8.9,0),(-9.2,.8),(4.9,9.6),(-5,-9.8),(0,-14)): HF.put(P('DrainGrate'),x,y,.002)
HF.put(P('Bench',1),-11.9,7.0,0,-pi/3+pi/2+pi/3-.52) ; HF.put(P('Loudspeaker'),9.4,8.9,2.7,3*pi/4+.0); HF.put(P('Loudspeaker'),-9.4,-8.9,2.7,-pi/4)
log('hub')
# =============================================================== passage and Gate A
ec=C['03_EAST_BUILDING']; m=MB(90); poly(m,[(14.3,-1.85),(27.1,-1.85),(27.1,1.85),(14.3,1.85)],.001,'floor'); wall(m,(14.6,1.95),(27,1.95),-.3,3.4,.2,[(2.2,3.46,2.2,2.75),(9.0,10.26,2.2,2.75)],'extconc','block'); wall(m,(27,-1.95),(14.6,-1.95),-.3,3.4,.2,[(2.2,3.46,2.2,2.75),(9.0,10.26,2.2,2.75)],'extconc','block'); put(m.mesh('SM_Passage'),c=hc); m=MB(91); poly(m,[(14.3,-1.95),(27.1,-1.95),(27.1,1.95),(14.3,1.95)],3.2,'ceiling',False); poly(m,[(14.3,-2.05),(27.1,-2.05),(27.1,2.05),(14.3,2.05)],3.42,'snow'); put(m.mesh('SM_Passage_Ceiling'),c=RC)
for y,rz,xx in((1.95,pi,(17.43,24.23)),(-1.95,0,(17.37,24.17))): [HF.put(P('CellWindow',1),x,y,2.475,rz) for x in xx]
GF_=Frame((19.9,0),-pi/2,1,hc); GF_.put(P('GateAFrame'),0,0); GF_.put(P('GateALeaf'),-1.81,.0,.02,-1.35,name='GateA_Leaf_Open'); put(P('GateALeaf'),(19.9,-1.81,.02),pi/2,hc,'GateA_Leaf_Closed')
for x in(16.6,23.3): HF.put(P('CagedLamp'),x,0,3.2); light((x,0,2.9),e=60,col=(1,.80,.56),r=.05,c=LC)
light((19.5,0,2.75),e=10,col=(1,.06,.03),r=.06,c=LC); HF.put(P('PlankTable'),22.2,1.35,0); HF.put(P('RotaryPhone'),22.4,1.4,.78,pi); HF.put(P('Stool'),22.0,.8,0); HF.put(P('FireBucketStand'),25.6,-1.84,0,0); HF.put(sign('stop',.55),18.4,-1.84,1.8,0)
exec(open('/home/user/w/src/east.py').read()); log('east')
exec(open('/home/user/w/src/grounds.py').read()); log('grounds')
exec(open('/home/user/w/src/finish.py').read()); log('done')
