"""Block A arms: stem, fork and two galleries per arm, dressed from atlas views 33 to 47"""
import __main__,sys
G=sys.modules['ra'] if 'ra' in sys.modules else __main__
globals().update({k:v for k,v in vars(G).items() if not k.startswith('__')})
HA=2.9; COOLB=(.84,.92,1.); WARMB=(1,.74,.45)
class GV:
    """view helper on a frame: far point at y=0, forward is +y, x to the right"""
    bk=Room.bk; g=Room.g; on=Room.on; dep=Room.dep; pt=Room.pt; hang=Room.hang; wl=Room.wl; cond=Room.cond
    def lamp(f,x,y,z,e=60,col=COOLB,r=.03,**k):
        q=.25 if col[2]<.7 else .5; l=.3*col[0]+.5*col[1]+.2*col[2]; return light(f.w(x,y,z),e=e,col=tuple(c*(1-q)+l*q for c in col),r=r,c=f.c,**k)
def mkcam(f,n,k,cx,cy,cz,vpx,vpy,fov):
    fc=478.5/math.tan(math.radians(fov/2)); p=dict(cx=cx,cy=cy,cz=cz,yaw=math.atan((vpx-478.5)/fc),pitch=-math.atan((269-vpy)/fc),f=fc*SC); f.p=p; rt,up,fw=FT.cammat(p['yaw'],p['pitch']); q=np.array([cx,cy,cz]); f.cam=cam(f'V{n:02d}_{k}',tuple(q),tuple(q+fw),fov,f); e={34:34,35:30,37:16,38:42,40:26,41:22,42:8,43:36,44:18,46:22,47:38,33:0,36:0,39:5,45:0}[n]
    if e: o=light(f.w(cx,cy+.2,cz+.45),'AREA',e,(.86,.9,1.),c=f.c,shape='DISK',size=1.8); o.data=o.data.copy(); o.data.specular_factor=0; o.name='L_FillFront'; o.rotation_euler=f.cam.rotation_euler; o.visible_camera=o.visible_glossy=False
    return p
class Gal(GV,Fr):
    """gallery frame: far wall y=0, x 0..2.7, mouth at y=-25"""
    W,H,D,k=2.7,HA,25.,"gal"
def doorU(k): return 25-(2.5*k+1.99)
def gap(u):   # nearest piece of wall between two cell doors
    return min((25-2.5*k-.74+e for k in range(10) for e in(-.0,)),key=lambda q:abs(q-u))
PIPEM='pipe'
def pipe(r,L,rad=.05,mat='pipe',step=1.9,flange=.02):
    """bigger service pipe with couplings and strap hangers"""
    Q=[r.pt(*p) if isinstance(p[0],str) else p for p in L]; o=r.cond(L,rad,mat=mat,name='SM_ServicePipe'); m=MB(2)
    for a,b in zip(Q,Q[1:]):
        a,b=Vector(r.w(*a)),Vector(r.w(*b)); d=b-a; n=int(d.length/step)
        for i in range(n): c=a+d*((i+.5)/n); q=d.to_track_quat('Z','Y').to_euler(); m.lathe([(rad+.002,-.045),(rad+flange*.7,-.038),(rad+flange*.7,.038),(rad+.002,.045)],20,mat,tuple(c),tuple(q),cap=(0,0))
    if m.n: put(m.mesh('SM_PipeCouplings'),c=r.c)
    return o
def celldoors(r,wing,first):
    for sd,base in(('L',0),('R',10)):
        for k in range(10):
            num=first+base+k; num={101:107,107:101}.get(num,num); u=doorU(k); s=1 if sd=='L' else -1; r.wl(sd,u,'CellDoorFrame',0,d=-.10,rz=pi); uh=u+.40*s; R_=random.Random(num); d=r.wl(sd,uh,'CellDoor',R_.randrange(4),d=-.055,rz=pi,name=f'Cell_{num:03d}_Door_LOCKED')
            for me,nm,p in((number(f'{num:03d}',.12,'paint_dark'),'DoorNumber',(.40,-.0275,1.79)),(P('CellDoorFlap',0),'FoodFlap',(.40,-.042,.833)),(P('CellDoorLatch'),'FoodFlapLatch',(.40,-.036,1.035)),(P('CellDoorBolt',R_.randrange(4)),'SlideBolt',(.70,-.050,1.10))): o=put(me,(0,0,0),0,r.c,f'Cell_{num:03d}_{nm}'); o.parent=d; o.location=p
def galshell(r,mt,floor='z_floor'):
    """corridor surfaces for a gallery (used when the cells are not in the scene)"""
    m=MB(11); md=matdado(mt,1.25); ops=[(25-doorU(k)-.42,25-doorU(k)+.42,0,1.98) for k in range(10)]; wall(m,r.w(2.8,-25)[:2],r.w(2.8,0)[:2],0,HA,.2,ops,md,md,step=.5,disp=1,ext=(0,.2)); wall(m,r.w(-.1,-25)[:2],r.w(-.1,0)[:2],0,HA,.2,ops,md,md,step=.5,disp=1,ext=(0,.2)); put(m.mesh('SM_GalleryWallsTest'),c=r.c)
def lamps(r,L,x=1.35,v=0):
    for u,e,col in L: r.at('CageLamp',x,-u,u,HA,v if col!=WARMB else 1); e and r.lamp(x,-u,HA-.42,e*.72*(.12+.88*min(1,u/18)**1.6),col,r=.05)
def galbase(r,wing,gal,mt,win=(1.25,.42,2.38,7),floor='z_floor',endm=None):
    w,h,z,n=win; md=matdado(endm or mt,1.25); m=MB(12); wall(m,r.w(2.9,.2)[:2],r.w(-.2,.2)[:2],0,HA,.4,[(2.9-1.35-w/2,2.9-1.35+w/2,z-h/2,z+h/2)],md,md,step=.5,disp=1); put(m.mesh(f'SM_{gal}_EndWall'),c=r.c); r.at(window(w,h,1,1,barn=n+3) if h<.7 else window(w,h,2,2),1.35,.12,pi,z); o=light(r.w(1.35,-.05,z),'AREA',26*w*h,(.62,.74,1.),c=r.c,shape='RECTANGLE',size=w*.9,size_y=h*.9); o.rotation_euler=(Vector(r.w(0,-1,-.45))-Vector(r.w(0,0,0))).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    P4=[r.w(*q)[:2] for q in((0,-25.02),(2.7,-25.02),(2.7,0),(0,0))]; m=MB(1); poly(m,P4,0,floor); put(m.mesh(f'SM_{gal}_Floor'),c=r.c); m=MB(1); poly(m,P4,HA,'z_ceil',False); put(m.mesh(f'SM_{gal}_Ceiling'),c=r.c)
    o=light(r.w(1.35,-12.5,HA-.08),'AREA',62,(.80,.87,1.),c=r.c,shape='RECTANGLE',size=2.4,size_y=24); o.rotation_euler=(0,0,r.a); o.data=o.data.copy(); o.data.specular_factor=0; o.visible_camera=o.visible_glossy=False; o.name='L_Fill'
def drains(r,us,x=1.35,slot=False): [r.at('SlotDrain' if slot else 'DrainGrate',x,-u,pi/2 if slot else 0,.003) for u in us]
def desk(r,sd,u,v=0,phone=.22,book=-.18,closed=False):
    """guard's table against a side wall with phone, ledger and a stool"""
    s=1 if sd=='L' else -1; u=gap(u); x=.32 if sd=='L' else r.W-.32; rz=pi/2 if sd=='L' else -pi/2; r.at('GuardTable',x,-u,rz,0,v); r.at('RotaryPhone',x-s*.05,-u+phone,rz+pi*0+s*.0+pi,.783); r.at('LedgerClosed' if closed else 'LedgerOpen',x+s*.03,-u+book,rz+.1,.783,0); r.at('StoolSq',x+s*.56,-u-.12,.15,0,v); r.cond([(sd,u-.42,HA-.35),(sd,u-.42,.85)],.008,mat='bakelite'); return u
def stove(r,sd,u,v=1,pail=0,du=.55,shovel=False,box=False):
    s=1 if sd=='L' else -1; u=gap(u); rz=-pi/2 if sd=='L' else pi/2; r.wl(sd,u,'StoveDrum',v,d=.50); r.wl(sd,u,cloud('sootcloud',.75,2.0),z=1.75,d=.012); x=.30 if sd=='L' else r.W-.30; r.at('CoalBox' if box else 'CoalPail',x,-(u+du),(pi/2 if box else .4),0,0 if box else pail); shovel and r.wl(sd,u+du+.42,'ShovelLean'); r.lamp(x+s*.5,-u,.75,1.2,(1,.42,.12),r=.05); return u
def armframe(A,ang): return Fr((0,0),ang)   # x forward from the hub centre
ARMGAIN={1:.85,2:.78,3:.66,4:.78,5:.82}   # lamp power matched to the atlas pictures
NOSE={1:1.3,2:.95,3:.66,4:.78,5:.6}
def stem(A,ang,cc,mt,win=True):
    """stem hall and fork. returns the fork view frame (nose of the wedge at y=0)"""
    n=NOSE[A]/2; xn=28+n*5.55/4.37; F=Fork((xn*math.cos(ang),xn*math.sin(ang)),ang-pi/2,cc); F.n=A; F.xn=xn; L=lambda x,y:(-y,x-xn)   # arm (forward,left) -> view (right,forward)
    F.L=L; P_=[L(14,-1.8),L(25,-1.8),L(32.59,-6.89),L(33.55,-4.37),L(xn,-n),L(xn,n),L(33.55,4.37),L(32.59,6.89),L(25,1.8),L(14,1.8)]; W=[F.w(*q)[:2] for q in P_]; m=MB(1); poly(m,W,0,'z_floor'); put(m.mesh(f'SM_A{A}_StemFloor'),c=cc); m=MB(1); poly(m,W,HA,'z_ceil',False); put(m.mesh(f'SM_A{A}_StemCeiling'),c=cc); md=matdado(mt,1.25); m=MB(6); F.md=md
    ops={(9,8):[],}; 
    def wl_(a,b,op=(),t=.2):   # interior on the right of a->b in view space; wall body outside
        d=Vector((b[0]-a[0],b[1]-a[1])).normalized(); nn=Vector((-d.y,d.x))*t/2; wall(m,F.w(a[0]+nn.x,a[1]+nn.y)[:2],F.w(b[0]+nn.x,b[1]+nn.y)[:2],0,HA,t,op,md,md,ext=(.05,.05),step=.5,disp=1)
    F.pts=P_; lw=P_[9],P_[8]; F.ops=FORK[A].get('ops',{})
    wl_(P_[9],P_[8],F.ops.get('SL',())); wl_(P_[8],P_[7],F.ops.get('FL',())); wl_(P_[6],P_[5],F.ops.get('IL',())); wl_(P_[5],P_[4]); wl_(P_[4],P_[3],F.ops.get('IR',())); wl_(P_[2],P_[1],F.ops.get('FR',())); wl_(P_[1],P_[0],F.ops.get('SR',())); put(m.mesh(f'SM_A{A}_StemWalls'),c=cc); return F
class Fork(GV,Fr):
    W,H,D,k=3.6,HA,15.,"fork"
    def seg(f,key):
        i,j={'SL':(9,8),'FL':(8,7),'IL':(6,5),'N':(5,4),'IR':(4,3),'FR':(2,1),'SR':(1,0)}[key]; return Vector(f.pts[i]),Vector(f.pts[j])
    def on_(f,key,q_,n,v=0,z=0,d=0,rz=0,**k):
        """hang on a fork wall, s metres from its start (walls run left to right as seen from inside)"""
        a,b=f.seg(key); e=(b-a).normalized(); nn=Vector((e.y,-e.x)); p=a+e*q_+nn*d; return f.at(n,p.x,p.y,math.atan2(e.y,e.x)+pi+rz,z,v,**k)
    def sp(f,key,s,z,d=.03): a,b=f.seg(key); e=(b-a).normalized(); nn=Vector((e.y,-e.x)); p=a+e*s+nn*d; return (p.x,p.y,z)
    def len(f,key): a,b=f.seg(key); return (b-a).length
def svcdoor(F,key,s,mt=None):
    """locked service door in a fork wall, not a cell"""
    F.on_(key,s,'CellDoorFrame',0,d=-.10+.105,rz=pi); o=F.on_(key,s,'CellDoor',2,d=-.0,rz=pi); a,b=F.seg(key); e=(b-a).normalized(); o.location+=Vector(F.w(-e.x*.40,-e.y*.40))-Vector(F.w(0,0)); o.name='ServiceDoor_LOCKED'; q=put(P('CellDoorFlap',0),(0,0,0),0,F.c); q.parent=o; q.location=(.40,-.042,.833); return o
FORK={1:dict(cam=(0,-6.3,1.5,500,254,78),ops=dict(SL=[(6.3,7.9,1.15,2.65)])),2:dict(cam=(.0,-6.0,1.5,440,225,74)),3:dict(cam=(0,-5.4,1.45,482,250,74)),4:dict(cam=(-.75,-4.6,1.5,600,242,74)),5:dict(cam=(-.35,-6.6,1.5,540,216,74))}
def forkdress(F):
    n0=set(o.name for o in bpy.data.objects if o.type=='LIGHT'); forkdress_(F); K_={1:.8,2:.62,3:.95,4:1.,5:.42}[F.n]
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name not in n0: o.data=o.data.copy(); o.data.energy*=K_
def forkdress_(F):
    A=F.n; H=HA; W=F.W/2; SL=F.len('SL'); FL=F.len('FL'); IL=F.len('IL'); nw=F.len('N')/2; md=F.md; OLD=None
    def ceilpipes(rad,mat,off=.0,z=H-.13,side='both'):
        IRl=F.len('IR'); 
        if side in('both','L'): pipe(F,[F.sp('IL',.1,z,.12),F.sp('IL',IL-.05,z,.12),F.sp('N',nw,z,.12)],rad,mat)
        if side in('both','R'): pipe(F,[F.sp('N',nw,z,.12),F.sp('IR',.05,z,.12),F.sp('IR',IRl-.1,z,.12)],rad,mat)
    cool=lambda x,y,e=70,v=0:(F.at('CageLamp',x,y,0,H,v),F.lamp(x,y,H-.34,e,COOLB,r=.05))
    if A==1:
        F.on_('N',nw,'BracketLamp',0,z=2.45); F.lamp(0,-1.15,2.3,85,COOLB,r=.05); F.on_('N',.38,'Intercom',0,z=2.62); F.at('CrateArmy',.16,-.36,.05,0,0); a=7.1; F.on_('SL',a,window(1.6,1.5,2,3,bars=False),z=1.9,d=-.08); o=light(F.w(*F.sp('SL',a,1.9,.05)),'AREA',45,(.62,.74,1.),c=F.c,shape='RECTANGLE',size=1.5,size_y=1.4); o.rotation_euler=(Vector(F.w(1,0,-.3))-Vector(F.w(0,0,0))).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
        F.at('BenchLong',-W+.24,F.sp('SL',8.7,0)[1],pi/2,0,1,s=(1.1,1.2,1)); F.on_('SR',2.2,'RadPanel',1); svcdoor(F,'SR',.75); svcdoor(F,'SL',10.2); pipe(F,[F.sp('SR',3.1,.4,.12),F.sp('SR',3.1,H-.02,.12)],.045,'lagging')
        for k in(0,.15): pipe(F,[(.95+k,-7,H-.12),(.95+k,-.5+k,H-.12)],.06,'lagging')
        pipe(F,[(1.3,-.42,H-.15),(.15,-.42,H-.15),(.15,-.05,H-.15)],.055,'lagging'); pipe(F,[F.sp('FL',2.3,H-.25,.1),F.sp('IL',IL-2.3,H-.25,.1)],.055,'pipe'); F.cond([(-.25,-.03,H-.2),(-.25,-2.3,H-.03),(.9,-2.6,H-.03)])
    if A==2:
        F.on_('N',nw,'BracketLamp',0,z=2.40); F.lamp(0,-1.1,2.25,95,COOLB,r=.05); F.on_('N',.27,'Intercom',0,z=2.62,s=.8); ceilpipes(.055,'pipe'); ceilpipes(.03,'pipe',z=H-.30); svcdoor(F,'SL',9.0); F.at('BenchLong',*F.sp('FL',1.3,0,.25)[:2],F.a*0+math.atan2(F.seg('FL')[1].y-F.seg('FL')[0].y,F.seg('FL')[1].x-F.seg('FL')[0].x),0,2,s=(1.3,1,1)); F.on_('SR',SL-7.3,'RadPanel',1); F.on_('SR',SL-7.6,'ValveRag',0,z=1.52); pipe(F,[F.sp('SR',SL-8.1,1.52,.16),F.sp('SR',SL-8.35,1.52,.16),F.sp('SR',SL-8.35,H-.02,.16)],.045); F.at('DrainGrate',-.1,-2.0,.2,.003)
        for k in(0,.17): pipe(F,[(.25+k,-6,H-.12),(.25+k,-.3-k*.3,H-.12)],.055,'pipe')
        for k in(0,.14): pipe(F,[F.sp('SL',3,H-.12-k,.12+k*.3),F.sp('SL',SL,H-.12-k,.12+k*.3),F.sp('FL',FL-.2,H-.12-k,.12+k*.3)],.045,'pipe')
        F.wlm=F.on_('N',.35,cloud('dampcloud',.7,.7),z=.9,d=.008); pipe(F,[F.sp('FL',1.2,H-.3,.1),F.sp('IL',IL-1.1,H-.3,.1)],.035,'pipe')
    if A==3:
        F.on_('N',nw,'BracketLamp',0,z=2.15,s=1.15); F.lamp(0,-1.1,2.05,95,(1,.86,.66),r=.05); pipe(F,[(-W+.03,-.55,H-.14),(-.22,-.55,H-.14),(-.1,-.5,H-.24),(0,-.4,H-.3),(.1,-.5,H-.24),(.22,-.55,H-.14),(W-.03,-.55,H-.14)],.075,'lagging'); F.cond([(0,-.03,H-.3),(0,-.03,2.25)]); F.cond([(.05,-.5,H-.1),(.3,-3,H-.03)]); F.at('BenchLong',-W+.27,-2.9,pi/2,0,1,s=(1.15,1.35,1)); F.on_('SR',SL-8.6,'RadPanel',1); pipe(F,[F.sp('SR',SL-9.45,.35,.10),F.sp('SR',SL-9.45,H-.02,.10)],.04,'lagging'); F.at('DrainGrate',0,-.95,.0,.003); svcdoor(F,'IL',IL-1.9); svcdoor(F,'IR',1.9); svcdoor(F,'FR',FL-2.2); svcdoor(F,'FL',2.2); F.on_('SL',9.2,cloud('rustcloud',1.5,1.4),z=1.55,d=.01)
        [F.cond([F.sp('FR',FL-.2,H-.12-k,.05),F.sp('SR',.1,H-.12-k,.05),F.sp('SR',5,H-.12-k,.05)],.018) for k in(0,.07)]
    if A==4:
        x,y,_=F.sp('IL',IL-.55,0,.05); F.on_('IL',IL-.3,'BracketLamp',0,z=2.38); F.lamp(*F.sp('IL',IL-.3,2.25,.75),110,WARMB,r=.05); F.on_('N',nw,'SwitchBox',0,z=2.38,s=1.6); ceilpipes(.06,'pipe'); ceilpipes(.018,'cond',z=H-.32); x,y,_=F.sp('IL',IL-1.35,0,.42); F.at('CrateArmy',x,y,F.a*0-.75+pi,0,1,s=.82); svcdoor(F,'IL',IL-3.0); svcdoor(F,'IR',1.9); svcdoor(F,'SL',9.6); svcdoor(F,'FR',FL-1.6); F.at('Intercom',1.35,-1.2,pi,H-.16,1,r=(0,0)); pipe(F,[(-1.75,-1.4,H-.14),(-.6,-1.1,H-.14),(-.2,-.25,H-.14)],.07,'lagging'); F.on_('N',.5,cloud('dampcloud',.6,.8),z=1.95,d=.008); pipe(F,[F.sp('N',.3,H-.35,.12),(1.75,-.6,H-.3)],.045,'pipe'); F.at('CageLamp',-2.4,1.0,0,H,1); F.lamp(-2.4,1.0,H-.34,45,WARMB,r=.05)
    if A==5:
        F.on_('N',nw,'BracketLamp',0,z=2.42); F.lamp(0,-1.1,2.27,85,COOLB,r=.05); F.at('Pendant',-1.25,-2.6,0,H,1); F.lamp(-1.25,-2.6,H-.35,26,(1,.80,.52)); ceilpipes(.06,'pipe'); ceilpipes(.03,'pipe',z=H-.32); F.at('Intercom',.62,-.55,pi,H-.18,1); F.at('CrateArmy',-W+.36,-1.7,pi/2,0,2,s=(.95,1,.88)); F.at('CrateArmy',-1.35,-4.75,pi/2-.1,0,2,s=(.8,1.4,1.)); svcdoor(F,'SR',SL-9.4); svcdoor(F,'IR',2.0); svcdoor(F,'FL',2.2); svcdoor(F,'IL',IL-3.4); F.at('DrainGrate',-.1,-1.75,.05,.003,s=1.1)
        pipe(F,[(.7,-.7,H-.15),(1.5,-1.0,H-.15),(1.7,-1.6,H-.15),(1.7,-7,H-.15)],.06,'pipe'); [pipe(F,[F.sp('SL',2,H-.13-k,.12),F.sp('SL',SL,H-.13-k,.12),F.sp('FL',FL-.2,H-.13-k,.12)],.04,'pipe') for k in(0,.12)]; F.at(mark('K14a',1.3,5.2,True),.75,-.6,-.45,.004)
        for a in(-.9,1.): 
            q=(-2.6,1.4) if a<0 else (2.6,1.4); F.at('CageLamp',*q,0,H,0); F.lamp(*q,H-.34,26,COOLB,r=.05)
    [softlamp(F,sx*2.7,1.3,2.3,e,COOLB if (A,sx)!=(4,-1) else WARMB) for sx,e in((-1,48),(1,48 if A!=4 else 14))]
    for x,y in((0,-10.5),(0,-3.4)) if A!=3 else ((0,-10.5),): F.at('CageLamp',x,y,0,H,0); y<-5 and F.lamp(x,y,H-.34,55,COOLB,r=.05)
    o=light(F.w(0,-4,H-.06),'AREA',80,(.82,.88,1.),c=F.c,shape='RECTANGLE',size=3.2,size_y=9); o.rotation_euler=(0,0,F.a); o.data=o.data.copy(); o.data.specular_factor=0; o.visible_camera=o.visible_glossy=False; o.name='L_Fill'
GALC={ # view: far wall cam distance, x, eye, vanishing point px, fov
 '1a':(34,19,1.38,1.45,521,239,66),'1b':(35,17.8,1.30,1.35,467,250,66),'2a':(37,24.0,.95,1.42,310,230,72),'2b':(38,15.3,1.15,1.20,732,235,66),'3a':(40,22.5,1.45,1.34,310,225,66),'3b':(41,25.7,1.33,1.50,538,300,62),'4a':(43,21.6,1.3,1.35,725,250,66),'4b':(44,19.4,1.32,1.4,556,250,66),'5a':(46,19.3,1.36,1.44,560,238,66),'5b':(47,20.4,1.5,1.4,640,225,66)}
def galdress(r,key):
    H=HA; W=r.W; C=COOLB; w=WARMB; bz=H-.16
    run=lambda sd,rad=.045,z=bz,mat='pipe',u1=24.6:pipe(r,[(sd,.1,z,.12),(sd,u1,z,.12)],rad,mat); wire=lambda sd,z=2.62,u1=24.8:r.cond([(sd,.05,z),(sd,u1,z)],.012)
    if key=='1a': lamps(r,((15.5,75,C),(11.5,0,C),(7.5,65,C),(3.5,45,C))); stove(r,'L',16.76,1,0,.62); desk(r,'R',16.76,0); wire('L'); wire('R'); drains(r,(15,12,9,6,3),slot=True); m=MB(1); m.box((.20,24.6,.004),(1.35,-12.4,.001),'z_floorwet',b=0); r.at(m.mesh('SM_FloorChannel_A1a'),0,0); r.at('PailRed',W-.3,-.35,0,.0,0); r.wl('L',16.9,'Intercom',0,z=2.15); r.cond([('L',17.15,H),('L',17.15,1.35)],.018); r.wl('L',17.15,'SwitchBox',0,z=1.25)
    if key=='1b': lamps(r,((14.6,68,w),(10.2,0,C),(6.2,55,w),(2.4,30,C)),v=1); r.wl('L',9.9,'BracketLamp',0,z=2.4); r.lamp(.3,-9.9,2.25,20,w); desk(r,'L',14.26,0); stove(r,'R',14.2,0,1,-.62); run('R',.06); wire('L'); drains(r,(14,11,8,5)); r.at('StrawRoll',W-.62,-15.75,0,.05,r=(.0,.30)); r.at('CrateArmy',2.2,-.5,.1,0,0,s=.9); [r.wl('L',15.3+q*.2,mark('K06a',.14,.26),z=.25+.14*(q%3),d=.006) for q in range(4)]
    if key=='2a': lamps(r,((19.6,75,(1,.86,.68)),(15,0,C),(10.5,55,C),(5,40,w))); desk(r,'L',19.7,0); run('R',.085,H-.24,'lagging',21.5); wire('L'); stove(r,'R',20.9,0,2,.72,True); drains(r,(21,17,13,9),1.45); r.at('BenchLong',W-.65,-.35,0,0,2); r.wl('R',1.2,'PailRed',1,z=1.95)
    if key=='2b': lamps(r,((11.2,0,C),(8.2,0,C),(5.4,30,C)),x=1.5); r.wl('L',7.4,'BracketLamp',0,z=2.42); r.lamp(.30,-7.4,2.28,75,(1,.62,.28),r=.04); r.at('BenchLong',.32,-8.0,pi/2,0,1,s=(1.1,1,1)); stove(r,'L',9.9,1,2,.62,True); desk(r,'R',9.6,1); run('L',.055); r.at(cloud('dampcloud',1.1,1.6,True),.6,-11.3,0,.004); drains(r,(10.9,7.2,4.0),1.6); r.at(cloud('icecloud',1.5,2.2),1.35,-.02,pi,1.05)
    if key=='3a': lamps(r,((17.2,0,C),(12.6,40,C),(9,0,C),(5.2,30,C))); r.wl('L',17.4,'BracketLamp',0,z=2.42); r.lamp(.32,-17.4,2.28,55,(1,.84,.62),r=.04); stove(r,'L',17.6,1,0,.62,True,True); r.at('BenchLong',.35,-20.6,pi/2,0,1,s=(1,1.5,1)); desk(r,'R',15.2,0); r.at('TrunkYellow',W-.36,-gap(17.8),pi/2,0,s=(.92,1,1)); r.wl('R',gap(17.8)-.1,'HornSpeaker',0,z=2.3); r.cond([('R',gap(17.8)-.1,2.45),('R',gap(17.8)-.1,H-.1)]); run('R',.05); drains(r,(18.6,13.5,9),1.5,True)
    if key=='3b': lamps(r,((20.6,72,C),(16,0,C),(11.8,60,C),(8,0,C),(4,45,C)),v=2); run('L',.035,H-.13); r.cond([('L',.1,H-.24),('L',21.5,H-.24)],.02)
    if key=='4a': lamps(r,((16.8,80,(1,.80,.55)),(11.6,55,(1,.78,.5)),(6,0,C)),v=1); r.cond([(1.35,-21,H-.03),(1.35,-.1,H-.03)],.018); stove(r,'L',16.76,0,0,.6); desk(r,'R',19.2,0); [wire(sd,z) for sd,z in(('L',2.68),('L',2.58),('R',2.66))]; pipe(r,[('L',19.8,2.45,.22),('L',17.9,2.38,.22)],.09,'pipe'); pipe(r,[('L',17.9,2.38,.22),('L',17.65,2.38,.22),('L',17.65,2.05,.22)],.05,'galv'); r.wl('L',17.7,'SwitchBox',0,z=1.3,s=1.4); r.cond([('L',17.7,1.3),('L',19.8,1.24)]); drains(r,(15.6,11.8,8.2),1.5)
    if key=='4b': lamps(r,((15.4,72,C),(10.8,0,C),(6.4,50,C)),v=0); stove(r,'L',13.4,2,0,.68,True,True); desk(r,'R',16.76,0); run('L',.06); wire('R'); m=MB(4); m.box((2.7,.22,.20),(1.35,-9.6,H-.10),'z_ceil',b=.01); m.box((2.7,.22,.20),(1.35,-5.2,H-.10),'z_ceil',b=.01); r.at(m.mesh('SM_CeilingBeams_A4b'),0,0); drains(r,(15.6,14.9,10),1.35); r.at('CrateArmy',.52,-18.6,0,0,1,s=(1.15,1.3,1)); r.wl('R',gap(15.4)+.5,'SwitchBox',1,z=1.75)
    if key=='5a': lamps(r,((16.0,76,C),(11.2,0,C),(7.4,55,C))); stove(r,'L',14.6,0,0,.6); r.at('StoolSq',.32,-17.0,.1,0,0); r.at('PailRed',.32,-17.0,0,.475,0,s=.98); run('L',.05); wire('R'); desk(r,'R',9.8,1); r.at('BenchLong',W-.28,-12.6,pi/2,0,1,s=(.85,1.05,1)); drains(r,(15.4,12,8.4),1.45); [r.at(mark('K14b',.5,7,True),1.1,-13.5,.02,.004)]
    if key=='5b': lamps(r,((14.8,78,C),(9,0,C),(5.6,55,C))); run('L',.06); stove(r,'R',12.6,0,0,-.62); desk(r,'R',16.76,0,closed=True); drains(r,(16.9,11.6),.8); r.at(cloud('dampcloud',1.6,1.2,True),.7,-16.7,.3,.004); r.cond([('R',13.9,H),('R',13.9,1.7)])
FILL={'1b':55,'2b':85,'4a':70,'3b':45}
def softlamp(f,x,y,z,e,col):
    o=f.lamp(x,y,z,e,col,r=.35); o.data=o.data.copy(); o.data.specular_factor=0; o.visible_camera=o.visible_glossy=False; o.name='L_SoftFill'; return o
def arm(A,ang=0,cells=True,only=None):
    """whole arm. ang = direction of the arm from the hub"""
    L0={o.name for o in bpy.data.objects if o.type=='LIGHT'}; mt=f'z_A{A}'; out={}; cc=C_ if (C_:=bpy.context.scene.collection) else None; F=stem(A,ang,cc,mt); forkdress(F); c=FORK[A]['cam']; mkcam(F,[33,36,39,42,45][A-1],f'A{A}_Fork',*c); out[[33,36,39,42,45][A-1]]=F
    for g,s in(('a',1),('b',-1)):
        if only and f'{A}{g}' not in only: pass
        d=s*math.radians(20.87); m0=Vector((33.07,s*5.63)); far=m0+Vector((math.cos(d),math.sin(d)))*25; left=Vector((-math.sin(d),math.cos(d)))*1.35; o=Fr((0,0),ang).w(*(far+left))[:2]; r=Gal(o,ang+d-pi/2,cc); r.c=cc; gm='z_A'+f'{A}{g}'; gm=gm if gm in M else mt; first=(A-1)*40+(1 if g=='a' else 21)
        end={'1a':(1.35,.42,2.42,7),'2a':(1.2,.5,2.35,6),'2b':(1.5,.95,2.2,7),'3b':(.95,.42,2.42,5),'4b':(1.55,.42,2.42,8)}.get(f'{A}{g}',(1.3,.42,2.42,7)); galbase(r,A,f'A{A}{g}',gm,end)
        if cells: galshell(r,gm); celldoors(r,A,first)
        galdress(r,f'{A}{g}'); softlamp(r,1.35,-23.3,2.35,FILL.get(f'{A}{g}',60),WARMB if f'{A}{g}' in('1b','4a') else COOLB); n,dd,x,z,vx,vy,fv=GALC[f'{A}{g}']; mkcam(r,n,f'A{A}{g}',x,-dd,z,vx,vy,fv); out[n]=r
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name not in L0: o.data=o.data.copy(); o.data.energy*=ARMGAIN[A]
    return out
