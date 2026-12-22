import sys,json,time; sys.path.insert(0,'/home/user/w/src')
from props4 import *
import csv
SCH={int(r['Cell'][1:]):r for r in csv.DictReader(open('/home/user/w/data/Block_A_200.csv'))}
from mathutils import noise as mn
S=reset(); T0=time.time(); rnd=random.Random(7)
C={k:coll(k) for k in('01_CELL_WINGS','02_HUB_BLOCK_A','03_EAST_BUILDING','04_GROUNDS','05_ROOFS_CEILINGS','06_LIGHTS','07_CAMERAS','08_STORY_STATES','09_BLOCKING_TESTS')}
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
STATES={}
def state(group,name,on=False):
    g=sub('08_STORY_STATES',group); c=coll(f'{group}__{name}',g); STATES[c.name]=on; return c
BT=lambda n:sub('09_BLOCKING_TESTS',n)
# =============================================================== cell modules
UO=.35
HB_=(.66,1.02,.92,.66)   # hero break on A107's window wall : centre x, centre z, width, height
def heroblob(x,z):
    cx,cz,w,h=HB_; X=(x-cx)/(w*.42); Z=(z-cz)/(h*.42); r=math.hypot(X,Z); a=math.atan2(Z,X); R=1+.17*math.sin(2*a+.7)+.12*math.sin(3*a+2.1)+.07*math.sin(7*a+.4)+.16*mn.fractal(Vector((x*9,z*9,3)),1,2,4); return R-r
def herobreak(m,y,s):
    """real broken edge: raised lip, coarse bed coat, level brick courses with recessed mortar and chipped arrises"""
    cx,cz,w,h=HB_; st=.007; nx,nz=int(w/st),int(h/st); X,Z=np.meshgrid(np.linspace(cx-w/2,cx+w/2,nx+1),np.linspace(cz-h/2,cz+h/2,nz+1)); D=np.zeros_like(X); Bf=np.vectorize(heroblob)(X,Z)
    hb=hsample('C06_KilnBrown',X/2,Z/2); hb=(hb-np.median(hb))/(np.percentile(hb,95)-np.percentile(hb,2)+1e-6); rg=np.vectorize(lambda x,z:mn.fractal(Vector((x*38,z*38,1)),1,2,4))(X,Z); ch=np.vectorize(lambda x,z:mn.fractal(Vector((x*14,z*14,8)),1,2,3))(X,Z)
    ss_=lambda a,b,v:np.clip((v-a)/(b-a),0,1)
    lip=np.exp(-((Bf+.05)/.045)**2)*.0028; d=lip-ss_(0,.035,Bf)*(.008+.0022*rg)-ss_(.20,.26,Bf+.05*rg)*(.011-.0085*np.clip(hb,-1.2,.35)+.0035*np.clip(ch-.25,0,1)); e=np.minimum(np.minimum(X-(cx-w/2),cx+w/2-X),np.minimum(Z-(cz-h/2),cz+h/2-Z)); d*=ss_(0,.02,e)
    V=np.stack([X,y-s*d,Z],-1).reshape(-1,3); ix=np.arange((nx+1)*(nz+1)).reshape(nz+1,nx+1); F=np.stack([ix[:-1,:-1],ix[:-1,1:],ix[1:,1:],ix[1:,:-1]],-1).reshape(-1,4); 
    if s<0: F=F[:,::-1]
    c=(Bf[:-1,:-1]+Bf[1:,1:])/2; c2=c+.05*rg[:-1,:-1]; kind=np.where(c<.02,0,np.where(c2<.23,1,2)).ravel()
    for k,mt in enumerate(('wingwall','render','brick')):
        G=F[kind==k]; us=np.unique(G); mp=np.zeros(len(V),int); mp[us]=np.arange(len(us)); sg=1 if s>0 else -1
        U=np.stack([V[:,0]*sg/2+.9,V[:,2]/2],-1) if k==0 else np.stack([V[:,0]/2,V[:,2]/2],-1); m.raw(V[us],mp[G].tolist(),mt,uv=U[us].tolist())
    rb=random.Random(4)   # crumbs on the floor directly under it
    for i in range(26): m.lathe([(.001,0),(rb.uniform(.004,.013),.003),(rb.uniform(.003,.010),.009),(.001,.012)],6,rb.choice(['render','render','brick']),(cx+rb.gauss(0,.16),y-s*rb.uniform(.03,.16),.003),(rb.random(),rb.random(),0),cap=(0,0),dent=.15)
def cellshell(k,s,hero=False):
    n='SM_CellShell_A107_Hero' if hero else f'SM_CellShell_{k+1}_{"L" if s<0 else "R"}'; m=MB(1000+k*2+(s<0)); cw=hw='wingwall'
    u=(1 if s>0 else -1)*k*.625
    wall(m,(0,0),(2.5,0),0,HC+.12,.2,[(1.57,2.41,0,1.98)],cw,hw,disp=1,uo=u,cap=False)
    op=[(.61,1.87,1.95,2.5)]; cx,cz,w,h=HB_; hr=(cx-w/2,cx+w/2,cz-h/2,cz+h/2)
    yb=s*3.375; inn=yb-s*.175
    wall(m,(0,yb),(2.5,yb),-.3,HC+.25,.35,op+([hr] if hero else []),'extrender' if s>0 else cw,cw if s>0 else 'extrender',disp=0 if hero else 1,uo=.9 if hero else .3*k,cap=False,jit=0. if hero else .008)
    if hero:
        herobreak(m,inn,s); yo=yb+s*.172; q=[(hr[0],yo,hr[2]),(hr[1],yo,hr[2]),(hr[1],yo,hr[3]),(hr[0],yo,hr[3])]; m.raw(q,[(0,1,2,3) if s<0 else (3,2,1,0)],'extrender',uv=[(x/2,z/2) for x,_,z in q])
    wall(m,(0,s*.05),(0,s*3.24),0,HC+.02,.14,(),cw,cw,disp=1,uo=.21*k,cap=False)
    y0,y1=(-.1,3.24) if s>0 else (-3.24,.1); floorgrid(m,0,y0,2.5,y1,0,'floor',.14,.0035)
    if k: # shift floor texture between modules
        off=(k*.37,k*.61); q=len(m.uv); nf=sum(len(f) for f,mm in zip(m.f,m.m) if m.mats[mm]=='floor'); i=q-nf; m.uv[i:]=[(a+off[0],b+off[1]) for a,b in m.uv[i:]]
    return m.mesh(n)
def cellceil(k):
    m=MB(7); floorgrid(m,0,-3.24,2.5,.1,HC,'ceiling',.16,.004,up=False); o=(k*.31,k*.17); m.uv=[(a+o[0],b+o[1]) for a,b in m.uv]; return m.mesh(f'SM_CellCeiling_{k+1}')
SH={(k,s):cellshell(k,s) for k in range(8) for s in(1,-1)}; CE=[cellceil(k) for k in range(4)]; log('cell shells',sum(len(m.polygons) for m in SH.values()))
def patchmesh():
    m=MB(3); r=random.Random(5); P=[((.42+.10*math.sin(3*a+1)+.05*math.sin(7*a))*math.cos(a)*1.25,(.42+.10*math.sin(3*a+1)+.05*math.sin(7*a))*math.sin(a)*.85) for a in np.linspace(0,2*pi,48)[:-1]]; n=len(P)
    V=[(0,0,.010)]+[(x*f,y*f,z) for f,z in((.5,.010),(.92,.0095),(1,.001)) for x,y in P]; F=[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+j*n+i,1+(j+1)*n+i,1+(j+1)*n+(i+1)%n,1+j*n+(i+1)%n) for j in(0,1) for i in range(n)]
    m.raw(V,F,'patch',uv=[(x/2,y/2) for x,y,z in V]); return m.mesh('SM_FloorRepairPatch')
cells=json.load(open('/home/user/w/cells.json')); cells=[[q[3],q[2],q[1],q[0]] if i%20>=10 else q for i,q in enumerate(cells)]
prevlit={}
def buildcell(i):
    q=[Vector(p) for p in cells[i]]; num=i+1; al=(q[1]-q[0]).normalized(); ot=(q[3]-q[0]).normalized(); s=1 if al.x*ot.y-al.y*ot.x>0 else -1; wing=f'A{i//40+1}'; gal=wing+('a' if i%40<20 else 'b'); k=i%10; sc=SCH[num]
    root=sub('01_CELL_WINGS',wing); gc=coll(f'Gallery_{gal}',root); cc=coll(f'Cell_{num:03d}',gc); F=Frame(q[0],math.atan2(al.y,al.x),s,cc); r=random.Random(num*17); home=num==107; sk={'wingwall':'wall_'+wing}
    P_=lambda n,x,y,z=0,rz=0,v=None,nm=None,c=None: F.put(P(n,r.randrange(9) if v is None else v),x,y,z,rz,c,nm)
    skin(put(cellshell(k%8,s,True) if home else SH[k%8,s],F.w(0,0),F.a,cc,f'Cell_{num:03d}_Shell'),sk)
    ce=CE[(num*3)%4]; put(ce,F.w(0,3.14 if s>0 else 0) if s>0 else F.w(0,.0),F.a,coll('Cell_Ceilings',RC),f'Cell_{num:03d}_Ceiling')
    F.put(P('CellDoorFrame',1 if home else 0),1.99,0,0,0 if s>0 else pi,name=f'Cell_{num:03d}_DoorFrame')
    dv=4 if home else r.randrange(4)
    d=put(P('CellDoor',dv),F.w(1.59 if s>0 else 2.39,-.062,0),F.a if s>0 else F.a+pi,cc,f'Cell_{num:03d}_Door_LOCKED'); d['locked']=True; d['cell']=num
    def part(me,nm,p): o=put(me,(0,0,0),0,cc,f'Cell_{num:03d}_{nm}'); o.parent=d; o.location=p; return o
    part(number(f'{num:03d}',.15),'DoorNumber',(.40,-.0215,1.80)); part(P('CellDoorFlap',int(home)),'FoodFlap',(.40,-.0315,.833)); part(P('CellDoorLatch'),'FoodFlapLatch',(.40,-.030,1.035)); part(P('CellDoorBolt',r.randrange(4)),'SlideBolt',(.70,-.042,1.10))
    P_('CellWindow',1.24,3.33,2.225,pi if s>0 else 0,v=r.randrange(3) if not home else 0); j=lambda a:r.uniform(-a,a)
    # ---- fixed plumbing
    P_('SquatToilet',2.03,2.80,.0,-pi/2); P_('LowPartition',1.57,2.44,0,pi/2); P_('SlopBucket',1.30+j(.04),2.93+j(.05),.004,r.uniform(0,6))
    # ---- bedding from the schedule : head end is +Y (window side), top of pallet z=.138
    bed=sc['Bed']; z0=.142; pallet=bed not in('Flat issued mat','Bare mat rolled tight'); bx=.53+j(.02); by=1.64+j(.03)
    if pallet: P_('PalletBunk',bx,by,0,-pi/2+j(.02))
    straw=pallet and r.random()<.55 and 'lifted' not in bed
    if straw: P_('StrawBunk',bx,by,.138,-pi/2 if r.random()<.5 else pi/2)
    if bed=='Mat lifted at foot': P_('MatLifted',bx,by,z0,pi/2)
    elif bed=='Bare mat rolled tight': P_('MatRolled',.45+j(.05),2.86+j(.05),.0,j(.12))
    elif bed=='Flat issued mat': P_('SleepingMat',.50+j(.05),1.72+j(.08),.004,-pi/2+j(.05)); P_('BlanketSet',.50+j(.05),1.10+j(.06),.052,j(.08),v=1)
    else: P_('SleepingMat',bx,by+.02,z0,-pi/2+j(.03))
    top=.188
    if bed in('Smooth folded blanket','Folded into thirds','Turned corner at foot','One stitched hem','Mended G03 near head','Off-centre fold'):
        P_('StrawPillow',bx+j(.03),by+.76,.180,j(.10))
    if bed=='Smooth folded blanket':
        t=r.random(); (P_('BlanketSet',bx+j(.03),by-(.62 if t<.6 else -.32)+j(.05),top,j(.06),v=0) if t<.82 else P_('BlanketDraped',bx,by,.004,-pi/2))
    elif bed=='Folded into thirds': P_('BlanketSet',bx,by-.70,top,j(.04),v=1)
    elif bed=='Turned corner at foot': P_('BlanketSet',bx+j(.03),by-.58,top,pi*(r.random()<.5)+j(.05),v=2)
    elif bed=='Off-centre fold': P_('BlanketDraped',bx,by,.004,-pi/2)
    elif bed=='Double fold under head': P_('BlanketSet',bx,by+.72,top,j(.08),v=3)
    elif bed=='One stitched hem': P_('BlanketHem',bx+.05,by-.45,top,pi/2+j(.08))
    elif home: bl=P_('BlanketMended',bx+.02,by+.30,top,.10,nm='A107_Blanket')
    if sc['Condition'] in('Restless','Routine','Cold') and r.random()<.35: P_('StrawFloor',1.0,1.5,.005,r.uniform(0,6))
    # ---- bowl and cup, grouped the way each occupant would leave them
    fp=sc['Food_props']; B=lambda x,y,z=.006,rz=None,v=None:P_('EnamelBowl',x,y,z,r.uniform(0,6) if rz is None else rz,v if v is not None else r.choice([0,0,2])); C_=lambda x,y,z=.006:P_('TinMug',x,y,z,r.uniform(0,6)); bp=None
    if fp=='Bowl under pallet lip': bp=(bx+.50+j(.03),by-.2+j(.5)); B(*bp); C_(bp[0]+.02,bp[1]+.19+j(.04))
    elif fp=='Bowl facing door on bed side': bp=(1.18+j(.05),.42+j(.08)); B(*bp); C_(bp[0]-.17,bp[1]+j(.05))
    elif fp=='Cup nested in bowl near bed foot': bp=(bx+.42,.40+j(.05)); B(*bp); C_(bp[0],bp[1],.020)
    elif fp=='Inverted bowl beside pallet': bp=(bx+.54,by+.30+j(.3)); o=F.put(P('EnamelBowl',2),*bp,.066,0,r=(pi,0)); C_(bp[0],bp[1]-.18)
    elif fp=='Bowl in sheltered rear corner': bp=(1.18+j(.04),3.02); B(*bp); C_(1.02,3.06)
    elif fp=='Cup set back from door sweep': bp=(1.28+j(.05),.30); C_(*bp)
    elif fp=='Cup tucked under folded end': bp=(bx+.44,by+.62); C_(*bp)
    elif fp=='Cup by pillow against wall': bp=(bx+.46,by+.85); C_(*bp)
    # ---- one optional mark, placed where its cause is
    km=sc['Optional_mask']; an=sc['Anchor']
    if km and not home:
        if km[:3]=='K11': x,y=bp or (1.1,1.0); F.put(mark(km,.24,.24,True),x+.03+j(.05),y-.05+j(.05),.007)
        elif km[:3]=='K16': F.put(mark(km,1.0,2.1,True),bx+(.10 if pallet else 0),by,.007)
        elif km[:3]=='K05': F.put(mark(km,.5,.4),1.40,.108,1.10,0 if s<0 else pi)
        elif km[:3]=='K04': o=F.put(mark(km,.55,.50),.078,1.5+j(.8),1.55,0); o.rotation_euler=(0,0,F.a+pi/2)
        elif km[:3]=='K01': F.put(mark(km,1.1,.55),1.24,3.192,.45,0)
        elif km[:3]=='K06': F.put(mark(km,.7,.7,True),1.75,.55,.007,j(1))
    # ---- single wall bay override on the bed wall or the window wall
    w=sc['One_wall_override']
    if w and not home:
        if w in('W03','W05','W06','W12'): bayon(F.put(panel(w,2.36,HC,.18),1.25,3.190,0,0),'wall_'+wing)
        else: o=bayon(F.put(panel(w,3.1,HC,-.01),.080,1.64,0,0),'wall_'+wing); o.rotation_euler=(0,0,F.a+(pi/2 if s>0 else -pi/2)*-1)
    # ---- light : schedule flag, but never two dark neighbours
    key=(i//10); lit=home or sc['Local_light']=='Yes' or not prevlit.get(key,True); prevlit[key]=lit; P_('BareBulb',1.25,1.55,HC-.006,r.uniform(0,6),v=0 if lit else 1)
    if lit: F.lamp(1.25,1.55,HC-.62,e=(50,58,64,42)[num%4] if not home else 72,col=WARM,r=.028)
    l=F.lamp(1.24,3.12,2.22,kind='AREA',e=3.5 if lit else 26,col=(.60,.74,1.),shape='RECTANGLE',size=1.1,size_y=.42); l.rotation_euler=(pi/2+.25,0,F.a+(0 if s<0 else pi)); l.name=f'Cell_{num:03d}_WindowSpill'
    wallx=lambda me,y,z,c=None,nm=None:(lambda o:(setattr(o,'rotation_euler',(0,0,F.a-pi/2)),o)[-1])(F.put(me,.079,y,z,0,c,nm))
    if home:
        state('A107_Wall','01_Bare',True); k1,k2=state('A107_Wall','02_KeyDrawing_Early'),state('A107_Wall','03_KeyDrawing_Finished'); arr,ml1,ml2=state('A107_Food','01_Arrival_EmptyBowl',True),state('A107_Food','02_FirstMeal_Spilled'),state('A107_Food','03_FirstMeal_Dried'); bd1,ml3=state('A107_Bedding','01_Made',True),state('A107_Bedding','02_AfterInjury_Disturbed')
        cc.objects.unlink(bl); bd1.objects.link(bl)
        bayon(wallx(panel('W10',3.1,HC,.0),1.64,0),'wall_'+wing); bayon(F.put(panel('W11',1.42,HC,.45),.80,.108,0,0 if s<0 else pi),'wall_'+wing); F.put(mark('K08b',.5,.9),1.62,3.193,1.52,0)
        P_('EnamelBowl',1.30,.62,.006,.4,v=0,c=arr,nm='A107_Bowl_Empty'); P_('TinMug',1.47,.70,.006,1.1,c=arr,nm='A107_Mug')
        F.put(patchmesh(),1.45,1.35,.004,name='A107_FloorRepair')
        # charcoal drawing lives on the quiet far wall, reach height from sitting on the floor
        def far(me,y,z,c,nm): o=F.put(me,2.421,y,z,0,c,nm); o.rotation_euler=(0,0,F.a+pi/2); return o
        bayon(far(panel('W09',2.0,HC,.2),1.45,0,cc,'A107_CharcoalWall'),'wall_'+wing); far(decal('key',.45,'charcoal'),1.42,.80,k1,'A107_KeyDrawing_Early'); far(decal('key',.80,'charcoal'),1.42,.88,k2,'A107_KeyDrawing_Finished'); far(mark('K07s',.42,.34),1.38,.84,k2,'A107_CharcoalSmear')
        for o_ in(*k1.objects,*k2.objects): o_.location+=Vector((*(F.w(-.004 if 'Smear' in o_.name else -.007,0)[a_]-F.w(0,0)[a_] for a_ in(0,1)),0))
        P_('MealBowl',1.86,.34,.006,.2,c=ml1,nm='A107_Meal'); F.put(mark('K12a',.62,.62,True),1.80,.62,.0072,.3,ml1,'A107_Spill_Wet'); F.put(mark('K09m',.34,.30,True),1.74,.58,.0070,.9,ml1,'A107_Spill_Pool')
        P_('EnamelBowl',1.86,.34,.006,.2,v=0,c=ml2,nm='A107_Meal_EmptyBowl'); F.put(mark('K11b',.40,.36,True),1.76,.60,.0070,.9,ml2,'A107_Spill_Dried'); 
        P_('BlanketDraped',bx,by,.004,-pi/2,v=1,c=ml3,nm='A107_Blanket_Disturbed'); F.put(mark('K13a',.16,.22),1.0,3.190,.62,0,ml3,'A107_HandSmear')
        HERO.update(F=F,s=s,door=d,cc=cc)
    # scratched marks : most cells stay bare, none share handwriting with a neighbour, all within reach of the bed or the floor
    if num in SCR: key,y,z=SCR[num]; wallx(decal(key,.36),y,z,nm=f'Cell_{num:03d}_Scratch_{key}')
    return F,s
HERO={}
SCR={9:('tally1',1.9,.62),31:('msg2',1.2,.70),52:('tally2',2.2,.58),68:('sun',1.5,.66),88:('msg3',2.1,.60),102:('tally2',1.4,.64),118:('msg1',2.0,.62),133:('sun',2.3,.55),149:('tally1',1.3,.68),163:('msg4',1.8,.60),187:('tally2',2.0,.66),196:('msg2',1.5,.58)}
galfl=None
def corr(m,x0,x1,W,zr,zb,amp,sl,mat='roof',ov=.35,pitch=.076):   # one corrugated slope, ridge at y=0 eave at y=W*sl
    n=int((x1-x0)/pitch*6); xs=np.linspace(x0,x1,n+1); vs=np.linspace(0,1,13); X,Vv=np.meshgrid(xs,vs); lap=((Vv*3)%1)*.012
    Y=Vv*W*sl; Z=zr+(zb-zr)*Vv+amp*np.sin((X-x0)/pitch*2*pi)+.02*np.sin(X*1.3+Vv*5)*Vv+lap*0; V=np.stack([X,Y,Z],-1).reshape(-1,3); w=n+1; F=[(j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i) for j in range(12) for i in range(n)]
    if sl<0: F=[f[::-1] for f in F]
    F=[f for f in F]; m.raw(V,F,mat,uv=np.stack([X/3,Vv*W/3+.13*sl],-1).reshape(-1,2).tolist()); m.raw(V-np.array([0,0,.006]),[f[::-1] for f in F],mat,uv=np.stack([X/3,Vv*W/3],-1).reshape(-1,2).tolist())
    def sn(u,v): x=x0+(x1-x0)*u; y=v*W; q=mn.fractal(Vector((x*.35,y*.5*sl+9,x0)),1,2,4); return (x,y*sl,zr+(zb-zr)*v+max(.014,(.045+.16*q)*min(1,8*(1-v)+.3)))
    k0=len(m.f); m.grid(sn if sl>0 else (lambda u,v:sn(1-u,v)),160,34,'snow')   # blown-clear patches carry no snow faces, so nothing white shows from inside
    A_=m.v[-1]; b0=m.n-len(A_); bare=np.abs(A_[:,2]-(zr+(zb-zr)*np.abs(A_[:,1])/W)-.014)<1e-6; keep=[i for i in range(k0,len(m.f)) if not all(bare[j-b0] for j in m.f[i])]; u0=len(m.uv)-4*(len(m.f)-k0); U_=[q for i in keep for q in m.uv[u0+4*(i-k0):u0+4*(i-k0)+4]]; m.uv[u0:]=U_; m.f[k0:]=[m.f[i] for i in keep]; m.m[k0:]=[m.m[i] for i in keep]
def pitched(name,L,W,zr,zb,ov=.45,gable=True):
    m=MB(33); [corr(m,-ov,L+ov,W/2+ov,zr,zb-(zr-zb)*ov/(W/2),.013,s) for s in(1,-1)]
    m.lathe([(.09,0),(.09,L+2*ov)],14,'roof',(-ov,0,zr+.0),(0,pi/2,0),cap=(0,0))
    if gable:
        for x,sg in((.0,-1),(L,1)): V=[(x,-W/2,zb-.12),(x,W/2,zb-.12),(x,0,zr-.02)]; f=(0,1,2) if sg>0 else (2,1,0); m.raw(V,[f],'extrender',uv=[(a[1]/2,a[2]/2) for a in V]); V=[(x-sg*.2,b,c) for _,b,c in V]; m.raw(V,[f[::-1]],'conc')
    return m.mesh(name)
ROOFG=pitched('SM_GalleryRoof',25,9.95,4.75,3.12); log('roof',len(ROOFG.polygons))
m=MB(41); floorgrid(m,-.05,-1.27,25.05,1.27,-.002,'floor',.14,.0035); GF=m.mesh('SM_GalleryFloor')
m=MB(42); floorgrid(m,-.05,-1.35,25.05,1.35,HC,'ceiling',.16,.004,up=False); GC=m.mesh('SM_GalleryCeiling')
def endwall():
    m=MB(43); wall(m,(25.14,-4.99),(25.14,4.99),-.3,3.12,.28,[(-.63+4.99,.63+4.99,1.95,2.5)],'wingwall','extrender',step=.4); wall(m,(-.17,1.25),(-.17,4.99),-.3,3.12,.2,(),'extrender','conc'); wall(m,(-.17,-4.99),(-.17,-1.25),-.3,3.12,.2,(),'extrender','conc'); return m.mesh('SM_GalleryEndWalls')
EW=endwall()
m=MB(44); wall(m,(25.14,-1.27),(25.14,1.27),0,HC,.30,[(.64,1.90,1.95,2.5)],'wingwall','extrender',disp=1); 
m=MB(45); m.push((0,0,0),(0,0,pi/2)); [m.box((2.62,.12,.014),(0,0,z),'iron',b=.001) for z in(-.007,-.213)]; m.box((2.62,.009,.2),(0,0,-.11),'iron',b=0); m.pop(); BEAM=m.mesh('SM_SteelBeam_Gallery')
for i in range(200): buildcell(i)
log('200 cells')
for g in range(10):
    a=[Vector(p) for p in cells[g*20]]; b=[Vector(p) for p in cells[g*20+10]]; al=(a[1]-a[0]).normalized(); o=(a[0]+b[0])/2; wing=f'A{g//2+1}'; gal=wing+'ab'[g%2]; gc=coll(f'Gallery_{gal}'); F=Frame(o,math.atan2(al.y,al.x),1,gc); r=random.Random(g+99); rc=coll('Gallery_Roofs',RC)
    F.put(GF,0,0,name=f'{gal}_Floor'); F.put(GC,0,0,c=coll('Gallery_Ceilings',RC),name=f'{gal}_Ceiling'); skin(F.put(EW,0,0,name=f'{gal}_EndWalls'),{'wingwall':'wall_'+wing}); F.put(ROOFG,0,0,c=rc,name=f'{gal}_Roof'); F.put(P('CellWindow'),25.12,0,2.225,pi/2)
    F.put(P('GrilleGate'),.22,0,0,-pi/2,name=f'{gal}_SecurityGate')
    for x in(5.0,10.0,15.0,20.0): F.put(BEAM,x,0,HC+.004)
    for i,x in enumerate((2.5,7.5,12.5,17.5,22.5)): off=r.random()<.16 and i>0; F.put(P('CagedLamp',1 if off else 0),x,0,HC-.004,r.random()*6); off or F.lamp(x,0,HC-.30,e=85 if (i%2==0) else 60,col=(1,.84,.62),r=.05)
    swap={'A4a':3,'A2b':1,'A5b':6}.get(gal,-1)
    for i in range(10): F.put(P('PipeStraight',1 if i==swap else 0),1.25+i*2.5,1.02,2.52)
    for i in range(5): F.put(P('CableSag',r.randrange(3)),2.5+i*5,-1.235,2.66)
    dr=[x+r.uniform(-.5,.5) for x in(3.4,11.2,18.9)]; [F.put(P('DrainGrate'),x,r.uniform(-.25,.25),.006,r.uniform(-.05,.05)) for x in dr]
    sd=-1 if g%2 else 1; stove=[7.9,10.4,5.4,12.9,7.9,5.4,15.4,10.4,5.4,12.9][g]; tb=[13.3,18.3,15.8,5.8,18.3,13.3,8.3,18.3,15.8,5.8][g]
    F.put(P('CastIronStove'),stove,-sd*.80 if g%2==0 else .80,0,0 if g%2==0 else pi,name=f'{gal}_Stove'); F.put(P('CoalScuttle'),stove+.75,(-.95 if g%2==0 else .95),0)
    F.put(P('PlankTable'),tb,sd*.88,0); F.put(P('RotaryPhone'),tb+.25,sd*.9,.78,0 if sd<0 else pi); F.put(P('Stool',g%2),tb-.30,sd*.32,0,r.random()); F.put(P('Ledger'),tb-.22,sd*.84,.78,(0 if sd<0 else pi)+.1); F.put(P('WallTelephone'),tb+2.5,sd*1.24,1.5,0 if sd<0 else pi)
    if g%3!=1: F.put(P('Bench',0),(tb+7.5)%20+2.1,-sd*1.03,0)
    if g%2==0: F.put(P('FireBucketStand'),(tb+5)%20+1.9,sd*1.24,0,0 if sd<0 else pi)
    if g in(1,4,7): F.put(P('WoodenCrate',g%3),(stove+7)%22+1,-sd*.95,0,.05)
    F.put(P('Loudspeaker'),.75,-1.24,2.35); F.put(sign(f'arm_{wing}',.42),1.1,1.24,2.25,pi)
    if g in(0,3,5,6,8): y=1.24 if g%2 else -1.24; F.put(decal('wall'+str(g%3),2.1,'paint_red'),[23.4,3.4,0,12.2,0,16.0,20.9,0,5.9][g],y,2.28,pi if y>0 else 0)
    F.put(mark('K14'+'abc'[g%3],1.3,3.6,True),2.2,0,.0055,pi/2)     # polished by the shift at the mouth of the gallery, quiet further in
    WS=lambda key,w,h,x,side,z,off=.003:F.put(mark(key,w,h),x,side*(1.25-off),z,pi if side>0 else 0)     # wall marks, corridor faces at y=+-1.25
    if gal=='A1a': F.put(mark('K04n',.62,.52),6.35,-1.246,1.62,0)
    if gal=='A1b': [WS('K06'+'abc'[q%3],.42,.30,8.9+q*.33,1,.16+.05*(q%2)) for q in range(4)]; F.put(P('MatRolled'),2.95,-1.02,0,.03,c=state('Block_A','01_Arrival_UnclaimedMat',True))
    if gal=='A2a': o=F.put(mark('K15a',1.5,.22),24.985,0,1.93,-pi/2)
    if gal=='A2b': o=F.put(mark('K01a',1.5,.8),24.985,.1,.62,-pi/2); F.put(mark('K09a',.7,.55,True),1.25+swap*2.5+.3,.95,.006)
    if gal=='A3a': F.put(P('CellDoorBolt',0),6.0,1.22,1.1) if 0 else WS('K05a',1.6,.35,1.9,-1,1.02)
    if gal=='A3b': WS('K05c',.6,.5,18.35,sd,1.12)
    if gal=='A4a': x=1.25+swap*2.5; F.put(mark('K04n',.75,.95),x,1.244,1.95,pi); [m_ for m_ in [skin(F.put(P('PipeStraight',2),x,1.13,2.52),{})]]; F.put(P('JunctionBox'),x+.5,1.24,2.2,pi)
    if gal=='A4b': F.put(mark('K15c',2.0,.12),10.9,-1.245,.47,0); F.put(mark('K06b',.6,.3),10.6,-1.245,.18,0)
    if gal=='A5a': WS('K10b',.35,2.0,1.6,-1,.42).rotation_euler=(0,pi/2,F.a); F.put(mark('K10a',.8,4.5,True),3.0,-.3,.006,pi/2)
    if gal=='A5b': F.put(mark('K09c',.95,.75,True),dr[1]+.2,.25,.0056); WS('K15b',1.2,.3,dr[1],1,.22)
    rs=random.Random(g*5+1)
    for s_ in(1,-1):       # icicle groups only where the roof actually sheds water
        for x in rs.sample([1.6,4.1,7.3,9.2,12.4,14.6,17.9,20.3,23.1],rs.choice([2,3,4])): F.put(P('Icicles',rs.randrange(4)),x+rs.uniform(-.6,.6),s_*5.33,2.99,0,c=rc)
        x=rs.uniform(1.5,5)
        while x<23.5:
            if rs.random()<.62: F.put(P('Snowdrift',rs.randrange(3)),x,s_*4.98,-.16,0 if s_<0 else pi,c=sub('04_GROUNDS','Snow'),scale=(rs.uniform(.7,1.25),rs.uniform(.6,1.2),rs.uniform(.45,1.25)))
            x+=rs.uniform(3.2,7.5)
    for x in(rs.uniform(5,8),rs.uniform(16,20)): F.put(P('RoofChimney'),x,1.9 if x<9 else -1.9,3.6,c=rc)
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
        a,b=PP[i],PP[(i+1)%9]; L=math.dist(a,b); op=[(L/2-.63,L/2+.63,1.95,2.5)] if i in(0,7,3,4) and L>3 else []; wall(m,a,b,-.3,3.3,.2,op,'wall_'+wing if A>0 else 'extrender','extrender' if A>0 else 'wall_'+wing,ext=(.1,.1),step=.4)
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
    wall(m,a,b,-.3,HT,.35,op,'block','extrender',ext=(.12,.12),step=.4)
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
    for a,b in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): wall(m,a,b,HB,HT+2.6,.12,(),'adminwall','extrender',ext=(.06,.06))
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
HF.put(P('Desk'),3.55,1.55,0,pi/2); HF.put(P('Desk'),3.55,-1.35,0,pi/2)       # two working desks side by side on the Gate A sightline
HF.put(P('WoodChair'),2.75,1.5,0,-pi/2+.12); HF.put(P('WoodChair'),2.62,-1.15,0,-pi/2-.35); HF.put(P('Ledger'),3.45,1.45,.774,-pi/2+.05); HF.put(P('DeskClutter',1),3.60,-1.35,.774,-pi/2); HF.put(P('RotaryPhone'),3.65,2.05,.774,-pi/2); HF.put(P('TinMug',1),3.35,1.02,.774,.6)
HF.put(P('Desk'),-3.0,-3.0,0,-3*pi/4); HF.put(P('FieldRadio'),-3.1,-2.9,.774,pi/4); HF.put(P('WoodChair'),-2.42,-2.42,0,3*pi/4+.2); HF.put(P('Typewriter'),-2.75,-3.35,.774,pi/4)
HF.put(P('Bench',1),0,5.75,0); [HF.put(P('BootPairs'),0,5.75,0)]; HF.put(P('CoatHooks'),0,6.25,0,pi); HF.put(P('Bench',1),-1.6,-5.7,0); HF.put(P('Lockers',1),-4.6,4.05,0,-3*pi/4); HF.put(P('CoalScuttle'),.75,.5,0); HF.put(P('Kettle'),.12,.05,.80); HF.put(P('AmmoCrates'),-4.45,-4.6,0,-pi/4)
HF.put(mark('K14b',1.6,5.0,True),3.6,0,.0095,pi/2); HF.put(mark('K07b',1.0,1.6),0,6.26,2.6,0) if 0 else None
for x,y in((-3,0),(3,0),(0,3.4),(0,-3.4)): HF.put(P('FluorescentFixture',0),x,y,HB,0); light((x,y,HB-.24),'AREA',60,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12)
HF.put(sign('room_post',.7),6.53,1.55,2.45,-pi/2); HF.put(sign('slogan_s4',3.4),0,6.52,2.95,0); HF.put(sign('slogan_s1',3.4),0,-6.52,2.95,pi); HF.put(P('WallClock'),6.22,-1.6,2.75,pi/2)
for k in range(12):
    a=pi/12+k*pi/6; R=10.6; x,y=R*math.cos(a),R*math.sin(a); 
    if abs(x)<3.4 and abs(y)>7: continue
    HF.put(P('CagedLamp'),x,y,HB); light((x,y,HB-.32),e=230 if k%5 else 120,col=(1,.80,.56),r=.05,c=LC)
for a in range(6):
    t=a*pi/3; x,y=8.3*math.cos(t),8.3*math.sin(t); HF.put(P('FluorescentFixture',0),x,y,HB,t+pi/2); light((x,y,HB-.24),'AREA',85,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12).rotation_euler=(0,0,t+pi/2)
for a in(0,1,2,3,4,5): t=a*pi/3+pi/6; [HF.put(P('SteelBeam'),(6.7+k+.5)*math.cos(t),(6.7+k+.5)*math.sin(t),HB,t) for k in range(7)]
for a,ps in((30,'Radiator'),(150,'Radiator'),(210,'Radiator'),(330,'Radiator')): t=math.radians(a); HF.put(P(ps),13.72*math.cos(t),13.72*math.sin(t),0,t+pi/2)
for a,k in((60,'A1'),(120,'A2'),(180,'A3'),(240,'A4'),(300,'A5')): t=math.radians(a); HF.put(sign('arm_'+k,.62),13.79*math.cos(t),13.79*math.sin(t),3.25,t+pi/2); 
for x,y,rz in((8.6,2.6,.3),(-9.5,-4.6,1.2),(-8.6,5.0,.2),(8.8,-5.2,2)): HF.put(P('WoodenCrate',int(x*3)%3),x,y,0,rz)
for x,y in((8.9,0),(-9.2,.8),(4.9,9.6),(-5,-9.8),(0,-14)): HF.put(P('DrainGrate'),x,y,.002)
HF.put(mark('K09a',1.3,1.0,True),-4.8,-9.6,.0045,.6); HF.put(mark('K14a',2.0,5.5,True),10.8,0,.0045,pi/2); [HF.put(mark('K14'+'abc'[k%3],1.6,4.2,True),11.2*math.cos(math.radians(a_)),11.2*math.sin(math.radians(a_)),.0045,math.radians(a_)+pi/2) for k,a_ in enumerate((60,120,180,240,300))]
HF.put(P('Bench',1),-11.9,7.0,0,-pi/3+pi/2+pi/3-.52) ; HF.put(P('Loudspeaker'),9.4,8.9,2.7,3*pi/4+.0); HF.put(P('Loudspeaker'),-9.4,-8.9,2.7,-pi/4)
log('hub')
# =============================================================== passage and Gate A
ec=C['03_EAST_BUILDING']; m=MB(90); poly(m,[(14.3,-1.85),(27.1,-1.85),(27.1,1.85),(14.3,1.85)],.001,'floor'); wall(m,(14.6,1.95),(27,1.95),-.3,3.4,.2,[(2.2,3.46,2.2,2.75),(9.0,10.26,2.2,2.75)],'extrender','block'); wall(m,(27,-1.95),(14.6,-1.95),-.3,3.4,.2,[(2.2,3.46,2.2,2.75),(9.0,10.26,2.2,2.75)],'extrender','block'); put(m.mesh('SM_Passage'),c=hc); m=MB(91); poly(m,[(14.3,-1.95),(27.1,-1.95),(27.1,1.95),(14.3,1.95)],3.2,'ceiling',False); poly(m,[(14.3,-2.05),(27.1,-2.05),(27.1,2.05),(14.3,2.05)],3.42,'snow'); put(m.mesh('SM_Passage_Ceiling'),c=RC)
for y,rz,xx in((1.95,pi,(17.43,24.23)),(-1.95,0,(17.37,24.17))): [HF.put(P('CellWindow',1),x,y,2.475,rz) for x in xx]
GF_=Frame((19.9,0),-pi/2,1,hc); GF_.put(P('GateAFrame'),0,0); gcl,gop,gal_=[state('GateA',*q) for q in(('01_Closed',True),('02_Escort_NorthLeafOpen',),('03_Alarm_BothLeavesAjar',))]
GF_.put(P('GateALeaf'),-1.81,.0,.02,0,gcl,'GateA_LeafN_Closed'); GF_.put(P('GateALeaf'),-1.81,.0,.02,-1.35,gop,'GateA_LeafN_Open'); GF_.put(P('GateALeaf'),-1.81,.0,.02,-.55,gal_,'GateA_LeafN_Ajar')
put(P('GateALeaf'),(19.9,-1.81,.02),pi/2,gcl,'GateA_LeafS_Closed'); put(P('GateALeaf'),(19.9,-1.81,.02),pi/2,gop,'GateA_LeafS_Shut'); put(P('GateALeaf'),(19.9,-1.81,.02),pi/2+.9,gal_,'GateA_LeafS_Ajar')
light((21.4,0,2.6),e=16,col=(1,.80,.56),r=.05,c=LC); HF.put(mark('K10c',.9,3.2,True),21.2,.2,.0025,pi/2)
for x in(16.6,23.3): HF.put(P('CagedLamp'),x,0,3.2); light((x,0,2.9),e=60,col=(1,.80,.56),r=.05,c=LC)
light((19.5,0,2.75),e=5,col=(1,.06,.03),r=.06,c=LC); HF.put(P('PlankTable'),22.2,1.35,0); HF.put(P('RotaryPhone'),22.4,1.4,.78,pi); HF.put(P('Stool'),22.0,.8,0); HF.put(P('FireBucketStand'),25.6,-1.84,0,0); HF.put(sign('stop',.55),18.4,-1.84,1.8,0)
exec(open('/home/user/w/src/east.py').read()); log('east')
exec(open('/home/user/w/src/grounds.py').read()); log('grounds')
exec(open('/home/user/w/src/finish.py').read()); log('done')
