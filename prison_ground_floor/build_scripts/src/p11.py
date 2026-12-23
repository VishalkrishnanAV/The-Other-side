"""props for the guard post, hub, store, Gate A, stairs, lift, passages and links (atlas views 27 to 32 and 48 to 64)"""
from p10 import *
import p10; _mn=p10._mn
N_=lambda *a:_mn.noise(Vector(a))
DEF('gategreen','@worn',1,c='3d4a42',T='E02_OliveLocker',chip='5c5347',wear=.15,rust=.12,rough=.38,grime=.9); DEF('enamgrey','@worn',1,c='9b9c94',T='E03_UtilityGrey',chip='5b4a3c',wear=.12,rust=.15,rough=.42); DEF('steeldark','@worn',1,c='34383b',T='E03_UtilityGrey',chip='4b3f36',wear=.2,rust=.25,rough=.48); DEF('steelrust','@worn',1,c='4a3228',T='E07_Oxide',chip='2d1d15',wear=.5,rust=.8,rough=.62)
DEF('checker','@worn',1,c='4a4846',T='E03_UtilityGrey',chip='6b6864',wear=.6,rust=.5,rough=.38,met=.8); DEF('postred','@worn',1,c='7a2f2a',T='E07_Oxide',chip='3a211b',wear=.4,rust=.35,rough=.5); DEF('oakdesk','@worn',1,c='6a4a2e',T='F04_Desk',wood=True,wear=.35,rough=.42); DEF('tarp','@worn',1,c='4c4c3e',T='F04_Desk',cloth=True); DEF('nosing','@worn',1,c='2b2a29',T='E03_UtilityGrey',chip='6a6660',wear=.5,rough=.45,met=.4)
DEF('ochredoor','@worn',1,c='76643c',T='E02_OliveLocker',chip='4c3e28',wear=.35,rust=.2,rough=.45); DEF('browndoor','@worn',1,c='5b3d2c',T='F02_Fir',chip='3a2a20',wood=True,wear=.6,rough=.6); DEF('redbulb','@flat',1,c='ff2a18',emit=9.); DEF('paperold','@worn',1,c='b3a684',T='F04_Desk',cloth=True); DEF('starred','@worn',1,c='8a2f2a',T='E07_Oxide',chip='a89878',wear=.4,rough=.8)
DEF('stairconc','@floor',2,c='7a7468',wet=.05); DEF('soffit','@peel',2,a='a49a87',b='a49a87',ln=9,peel=.35)
@prop(2)
def PlankRack(v):   # rough timber racking along X, 2.3 x .55 x 2.35, five shelves. wall y=0
    m=MB(3000+v); L,D,H=2.3,.55,2.35; zs=[.18,.66,1.12,1.56,2.02] if v==0 else [.52,1.02,1.52,2.02]
    for x in(-L/2,0,L/2):
        for y in(.06,D-.04): m.plank(H,.095,.075,(x,y,H/2),(0,pi/2,0),'darkplank',seg=14)
    for z in zs:
        [m.plank(L+.06,.165,.032,(rr(m,-.01,.01),.10+k*.172,z+rr(m,-.003,.003)),mat='planks',seg=18) for k in range(3)]; m.plank(L+.04,.085,.035,(0,D+.012,z-.05),(pi/2,0,0),'darkplank',seg=16)
        [m.cyl(.006,.006,(x+s*.02,D+.032,z-.05+s*.015),(pi/2,0,0),'iron',seg=8) for x in(-L/2,0,L/2) for s in(-1,1)]
    return m
@prop(1)
def RopeCoil(v): m=MB(3010); m.tube([((.17-.004*k/6+.012*math.sin(k*1.7))*math.cos(k*.42),(.13+.010*math.sin(k*2.3))*math.sin(k*.42),.016+.0021*k+.01*abs(math.sin(k*.9))) for k in range(78)]+[(.20,.05,.02),(.26,.10,.013)],.0125,'strawtick',10,2); return m
@prop(1)
def SackFold(v):
    m=MB(3015)
    for k in range(4): m.grid(lambda u,q,k=k:((u-.5)*(.42-.02*k)+.01*N_(q*4,k,1),(q-.5)*.32+.01*N_(u*4,k,2),.012+k*.034+.012*N_(u*5,q*5,k)+.016*(1-max(abs(2*u-1),abs(2*q-1))**6)),26,20,'burlap'); m.box((.40-.02*k,.30,.022),(0,0,.012+k*.034-.006),'burlap',b=.010)
    return m
@prop(1)
def BrushTin(v):
    m=MB(3020); m.lathe([(.068,0),(.070,.004),(.070,.165),(.073,.17),(.066,.168),(.066,.01),(.001,.01)],40,'galv',cap=(1,0),dent=.008); [m.lathe([(.0705,z-.004),(.0735,z),(.0705,z+.004)],40,'galv',cap=(0,0)) for z in(.05,.08,.11)]
    for k in range(6): a=k*1.05; x,y=.035*math.cos(a),.035*math.sin(a); m.push((x,y,.02),(rr(m,-.18,.18),rr(m,-.18,.18),a)); m.cyl(.008,.22,(0,0,.12),mat='planks',seg=8); m.box((.035,.016,.05),(0,0,.245),'steel',b=.003); m.box((.034,.018,.06),(0,0,.295),'reed',b=.004); m.pop()
    return m
@prop(2)
def ToolChest(v):   # v0 long lidded steel chest, v1 small tin box
    m=MB(3025+v); L,D,H=[(.52,.24,.20),(.34,.20,.14)][v]; mt='rustpaint' if v==0 else 'galv'; m.box((L,D,H*.72),(0,0,H*.36),mt,b=.006); m.box((L+.012,D+.012,H*.28),(0,0,H*.86),mt,b=.008); [m.box((.03,.012,.05),(x,D/2+.008,H*.70),'steel',b=.002) for x in(-L*.3,L*.3)]; m.tube([(-.06,0,H),(-.055,0,H+.03),(.055,0,H+.03),(.06,0,H)],.006,'steel',8,3); m.box((.05,.004,.03),(0,D/2+.007,H*.45),'steel',b=.001); return m
@prop(1)
def TarpFold(v):   # heavy folded tarpaulin 1.05 x .50, rope stitched
    m=MB(3030); L,D=1.05,.48
    for k in range(5): m.grid(lambda u,q,k=k:((u-.5)*(L-.03*k)+.012*N_(q*5,k,3),(.5-q)*D+.012*N_(u*6,k,4),.02+k*.036+.020*N_(u*3,q*3,k)+.018*(1-abs(2*q-1)**5)),44,22,'tarp'); m.box((L-.05-.03*k,D-.02,.026),(0,0,.018+k*.036),'tarp',b=.012)
    [m.tube([(-L*.4+k*.105,D/2-.02,.19+.01*math.sin(k)),(-L*.4+k*.105+.03,D/2+.008,.14),(-L*.4+k*.105+.05,D/2-.01,.08)],.0035,'strawtick',6,3) for k in range(9)]; return m
@prop(1)
def HoseFlat(v): m=MB(3035); m.tube([((.33-.012*(k//24))*math.cos(k*pi/12),(.21-.008*(k//24))*math.sin(k*pi/12),.025+.040*(k/24)) for k in range(76)],.023,'rubber',12,2); [m.tube([(.04*x-.03,-.26+.008*x,.0),(.04*x-.03,-.275,.08),(.04*x-.02,-.20,.165),(.04*x-.01,-.14,.09),(.04*x-.02,-.15,.0)],.009,'strawtick',8,3) for x in range(4)]; return m
@prop(1)
def TinBasin(v): m=MB(3040); m.lathe([(.17,0),(.18,.005),(.235,.13),(.245,.135),(.245,.142),(.228,.137),(.172,.012),(.001,.012)],52,'galv',cap=(1,0),dent=.008); [m.tube([(s*.235,-.05,.115),(s*.275,-.04,.11),(s*.275,.04,.11),(s*.235,.05,.115)],.006,'galv',8,3) for s in(-1,1)]; return m
# ---------------- round hall and hub
@prop(1)
def HallColumn(v):   # round column .58 dia x 2.72, blue foot band flaking, chipped base
    m=MB(3050); R=.29; f=lambda u,q:((R+.006*N_(math.cos(6.283*u)*3,math.sin(6.283*u)*3,q*8)-(.020*max(0,N_(math.cos(6.283*u)*6,math.sin(6.283*u)*6,q*20))*(q<.12)))*math.cos(6.283*u),(R+.006*N_(math.cos(6.283*u)*3,math.sin(6.283*u)*3,q*8))*math.sin(6.283*u),q*3.); m.grid(f,56,60,'z_round',uv=lambda u,q,p:(u*.9,q*1.5)); m.lathe([(R+.05,0),(R+.045,.10),(R+.01,.13)],56,'z_round',cap=(0,0)); return m
@prop(1)
def SteelIBeam(v):   # riveted roof beam, 4 m along X, top at z=0
    m=MB(3055); L=4.; m.box((L,.20,.022),(0,0,-.011),'steeldark'); m.box((L,.20,.022),(0,0,-.289),'steeldark'); m.box((L,.018,.26),(0,0,-.15),'steeldark',b=.001); [m.box((.012,.18,.255),(x,0,-.15),'steeldark',b=.001) for x in(-1.9,0,1.9)]; [m.rivet((-1.9+k*.19,s*.06,-.302),.010,'z','steeldark') for k in range(21) for s in(-1,1)]; return m
@prop(1)
def RadioSet(v):   # field receiver .42 x .26 x .24
    m=MB(3060); m.box((.42,.26,.24),(0,0,.13),'green',b=.008); m.box((.40,.008,.22),(0,.133,.13),'steeldark',b=.004); m.cyl(.045,.012,(-.12,.141,.17),(pi/2,0,0),'chrome',32); m.cyl(.039,.014,(-.12,.142,.17),(pi/2,0,0),'dial',32); m.box((.12,.006,.05),(.06,.139,.19),'dial',b=.002); [m.lathe([(.017,0),(.015,.022),(.001,.024)],20,'bakelite',(x,.137,z),(-pi/2,0,0),cap=(0,0)) for x,z in((-.14,.07),(-.07,.07),(.0,.07),(.07,.07),(.14,.07),(.14,.13))]; [m.cyl(.004,.018,(x,.143,.115),(pi/2,0,0),'steel',seg=8) for x in(.0,.03,.06)]; [m.tube([(s*.21,.05,.22),(s*.235,.05,.21),(s*.235,-.05,.21),(s*.21,-.05,.22)],.006,'steel',8,3) for s in(-1,1)]; [m.box((.03,.03,.012),(sx*.17,sy*.10,.005),'rubber',b=.003) for sx in(-1,1) for sy in(-1,1)]; return m
@prop(1)
def KeyRack(v):   # stained board with six hooks and old lever keys. wall y=0
    m=MB(3065); m.plank(.62,.10,.022,(0,.012,0),(pi/2,0,0),'darkplank',seg=8)
    for k in range(6):
        x=-.25+k*.10; m.tube([(x,.022,.01),(x,.045,.005),(x,.050,-.012),(x,.044,.012)],.0028,'iron',6,3)
        if k!=4: z=-.02; m.push((x,.045,z),(0,rr(m,-.12,.12),rr(m,-.5,.5))); loop_(m,.018); m.cyl(.0045,.085,(0,0,-.06),mat='iron',seg=8); m.box((.026,.005,.022),(.012,0,-.093),'iron',b=.001); m.box((.008,.006,.008),(.020,0,-.083),'iron',b=0); m.pop()
    return m
def loop_(m,R): m.tube([(R*math.cos(a),0,R*math.sin(a)) for a in np.linspace(0,2*pi,17)[:-1]],.0032,'iron',6,1,True)
@prop(1)
def SwitchPanel(v):   # enamelled switch cabinet .46 x .16 x .62, six bakelite tumblers. wall y=0
    m=MB(3070); m.box((.46,.15,.62),(0,.075,0),'enamgrey',b=.010); m.box((.42,.012,.58),(0,.155,0),'enamgrey',b=.006)
    for i in range(3):
        for j in range(2): x,z=-.12+i*.12,.13-j*.13; m.cyl(.030,.012,(x,.166,z),(pi/2,0,0),'bakelite',28); m.cyl(.008,.030,(x,.182,z+.006),(pi/2-.5,0,0),'bakelite',seg=12); m.box((.05,.002,.012),(x,.162,z-.044),'paper',b=0)
    m.box((.03,.02,.08),(.18,.17,-.17),'steel',b=.004); [m.cyl(.007,.09,(-.222,.15,z),mat='whitemetal',seg=10) for z in(-.2,.2)]; return m
@prop(1)
def DeskOak(v):   # single pedestal desk 1.25 x .62 x .77, drawers on +X, faces +Y
    m=MB(3075); L,D,H=1.25,.62,.77; boards(m,L,D,H,.032,4,'oakdesk'); m.box((.40,D-.06,H-.14),(L/2-.23,0,.07+(H-.14)/2),'oakdesk',b=.004); m.box((L-.44,.022,.12),(-.2,D/2-.05,H-.10),'oakdesk',b=.003); [m.box((.055,.055,H-.03),(-L/2+.05,s*(D/2-.05),(H-.03)/2),'oakdesk',b=.004) for s in(-1,1)]; [m.box((.045,.045,.09),(L/2-.23+sx*.17,sy*(D/2-.07),.045),'oakdesk',b=.003) for sx in(-1,1) for sy in(-1,1)]
    for k,(z,h) in enumerate(((.63,.13),(.49,.13),(.28,.26))): m.box((.35,.018,h),(L/2-.23,D/2-.022,z),'oakdesk',b=.005); m.tube([(L/2-.29,D/2-.012,z),(L/2-.285,D/2+.014,z-.004),(L/2-.175,D/2+.014,z-.004),(L/2-.17,D/2-.012,z)],.005,'steel',8,3)
    return m
@prop(1)
def StoneSlab(v): m=MB(3080); m.box((1.05,.95,.10),(0,0,.05),'stone',b=.014); [m.box((.05,.05,.02),(rr(m,-.5,.5),rr(m,-.45,.45),.105),'coalm',(0,0,k),b=.006) for k in range(5)]; return m
@prop(1)
def LogsPail(v):
    m=MB(3085); m.lathe([(.13,0),(.135,.005),(.165,.30),(.171,.305),(.160,.302),(.132,.01),(.001,.01)],40,'galv',cap=(1,0),dent=.012); [(m.push((rr(m,-.05,.05),rr(m,-.05,.05),.22),(rr(m,-.3,.3),rr(m,-.3,.3),k)),m.box((.055,.05,.36),(0,0,.0),('newwood','planks')[k%2],b=.004),m.pop()) for k in range(5)]; m.tube([(-.165,0,.28),(-.17,.10,.20),(0,.19,.13),(.17,.10,.20),(.165,0,.28)],.004,'steel',8,4); return m
# ---------------- gate A
@prop(1)
def GateLeafA(v):   # riveted gate leaf 1.62 x 2.12, hinged at x=0, front faces +Y
    m=MB(3090); W,H=1.62,2.12; m.box((W,.055,H),(W/2,0,H/2),'gategreen',b=.004); m.box((W-.04,.012,.09),(W/2,.032,.055),'steeldark',b=.003); [m.box((W-.02,.010,.07),(W/2,.031,z),'gategreen',b=.002) for z in(H-.04,)]; [m.box((.07,.010,H-.16),(x,.0305,H/2),'gategreen',b=.002) for x in(.035,W-.035)]
    for z in np.linspace(.12,H-.1,15): m.rivet((.035,.038,z),.010,'y','gategreen'); m.rivet((W-.035,.038,z),.010,'y','gategreen')
    cx,cz=.85,1.52; m.box((.40,.018,.27),(cx,.035,cz),'gategreen',b=.004); m.box((.29,.006,.17),(cx,.045,cz),'black',b=0); [m.cyl(.008,.18,(cx-.12+k*.04,.052,cz),mat='iron',seg=12) for k in range(7)]; [m.rivet((cx+sx*.175,.045,cz+sz),.008,'y','gategreen') for sx in(-1,-.33,.33,1) for sz in(-.11,.11)]
    m.box((.07,.012,.42),(W-.16,.036,.84),'gategreen',b=.003); m.tube([(W-.16,.04,1.0),(W-.16,.09,.99),(W-.16,.10,.95),(W-.16,.10,.73),(W-.16,.09,.69),(W-.16,.04,.68)],.013,'steel',14,4); [m.cyl(.016,.012,(W-.16,.045,z),(pi/2,0,0),'steel') for z in(1.0,.68)]
    for z in(.42,1.72): m.box((.17,.022,.20),(.06,.042,z),'gategreen',b=.004); [m.rivet((.03+i*.05,.054,z+j*.07),.009,'y','gategreen') for i in range(3) for j in(-1,1)]; m.cyl(.026,.30,(-.03,.05,z),mat='steeldark',seg=20)
    return m
@prop(1)
def GateFrameA(v):   # riveted steel portal for two leaves, clear 3.26 x 2.14, wall face y=0
    m=MB(3095); W,H=3.26,2.14; [m.box((.17,.12,H+.17),(s*(W/2+.085),.03,(H+.17)/2),'gategreen',b=.005) for s in(-1,1)]; m.box((W-.002,.118,.17),(0,.03,H+.085),'gategreen',b=.005); [m.rivet((s*(W/2+.085),.092,.12+k*.2),.013,'y','gategreen') for s in(-1,1) for k in range(12)]; [m.rivet((-W/2+.06+k*.209,.092,H+.085),.013,'y','gategreen') for k in range(16)]; m.box((W,.16,.012),(0,.0,.004),'iron',b=.002); return m
@prop(1)
def CageRed(v):
    m=MB(3098); f_=REG['CageLamp'][0](0); mt=[('redbulb' if q in('glowcool','glow','glowsoft','bulb','glowtube') else 'postred' if q in('clearglass','glass') else q) for q in f_.mats]; m.v,m.f,m.m,m.uv,m.n=f_.v,f_.f,f_.m,f_.uv,f_.n; m.mats=mt; return m
# ---------------- stairs
def stairs(W,n,rise,run,mat='stairconc',nose='nosing',broken=False,seed=0):
    """solid flight, first riser at y=0 climbing toward +Y, centred on x"""
    nm=f'SM_Stairs_{int(W*100)}_{n}_{int(rise*1000)}{"B" if broken else ""}'; me=bpy.data.meshes.get(nm)
    if me: return me
    m=MB(3100+seed)
    for k in range(n):
        z=(k+1)*rise; y=k*run
        def f(u,q,k=k,z=z,y=y):
            x=(u-.5)*W; w=.010*math.exp(-((u-.5)/.22)**2); e=.030*max(0,N_(k*3.1,q*6,seed)) if broken and u>.99 else 0
            if q<.42: t=q/.42; return (x-e,y+.004*N_(u*6,t*3,k),z-rise+t*rise-w*(t>.99))
            t=(q-.42)/.58; return (x-e,y+t*(run+.02),z-w*(1-t)-.003*abs(N_(u*7,t*4,k)))
        m.grid(f,30,14,mat,uv=lambda u,q,p:(p[0],p[1]+p[2])); m.box((W-.06,.045,.012),(0,y+.018,z-.001),nose,b=.004); m.box((W-.06,.010,.035),(0,y-.003,z-.018),nose,b=.002)
    for s in(-1,1):
        V=[];F=[]
        for k in range(n): y,z=k*run,(k+1)*rise; V+=[(s*W/2,y,max(0,z-rise-.35)),(s*W/2,y+run,max(0,z-.35)),(s*W/2,y+run,z),(s*W/2,y,z)]; b=len(V)-4; F.append((b,b+1,b+2,b+3) if s>0 else (b+3,b+2,b+1,b))
        m.raw(V,F,'stairconc',uv=[(v[1],v[2]) for f_ in F for v in [V[i] for i in f_]] if 0 else None)
    if broken:
        for k in range(n*3): y=(k+.5)*run/3; z=(int(y/run)+1)*rise; m.box((rr(m,.03,.07),rr(m,.05,.11),rr(m,.03,.09)),(W/2+.004-rr(m,0,.02),y,z-rr(m,.03,.16)),'stone',(rr(m,-.6,.6),rr(m,-.6,.6),rr(m,-.6,.6)),b=.010)
    return m.mesh(nm)
def handrail(P,h=.92,bal=.125,rails=0,mat='pipe',r=.024,posts=None):
    """tube rail over a path of floor points. balusters every bal metres, or two rails on posts"""
    m=MB(3110); Q=[Vector(p)+Vector((0,0,h)) for p in P]; m.tube([tuple(q) for q in Q],r,mat,18,3)
    for a,b in zip(P,P[1:]):
        a,b=Vector(a),Vector(b); L=(b-a).length
        if L<.05: continue
        n=max(1,int(L/bal))
        if rails: m.tube([tuple(a+Vector((0,0,h*.48))),tuple(b+Vector((0,0,h*.48)))],r*.85,mat,14,1)
        for i in range(n+1):
            c=a.lerp(b,i/n); (not rails or i in(0,n)) and m.cyl(r*(.42 if not rails else 1.),h-.01,(c.x,c.y,c.z+h/2),mat=mat,seg=12)
    return m.mesh('SM_Handrail_%d'%(abs(hash(tuple(tuple(round(c,2) for c in p) for p in P)))%99999))
# ---------------- lift
@prop(1)
def LiftGate(v):   # folding lattice gate 2.2 x 2.25 with channels and brass latch, faces +Y
    m=MB(3120); W,H=2.2,2.25; n=11; xs=[-W/2+k*W/n for k in range(n+1)]
    for k,x in enumerate(xs): m.box((.022,.014,H),(x,0,H/2),'gateiron',b=.003); m.box((.022,.014,H),(x,.026,H/2),'gateiron',b=.003)
    for k in range(n):
        for z in(.22,.86,1.50):
            for s in(-1,1): a=(xs[k],.013,z if s>0 else z+.46); b=(xs[k+1],.013,z+.46 if s>0 else z); c=[(p+q)/2 for p,q in zip(a,b)]; m.push(tuple(c),(0,math.atan2(-(b[2]-a[2]),b[0]-a[0]),0)); m.box((math.dist(a,b),.006,.022),mat='steeldark',b=.001); m.pop()
        [m.rivet((xs[k],.034,z),.007,'y','steel') for z in(.22,.68,.86,1.32,1.50,1.96)]
    m.box((.09,.05,.17),(.0,.045,1.06),'brass',b=.005); m.cyl(.012,.03,(0,.08,1.07),(pi/2,0,0),'steel'); m.box((W+.08,.07,.05),(0,.012,H+.025),'steeldark',b=.004); m.box((W+.08,.07,.022),(0,.012,.008),'steeldark',b=.003); return m
@prop(1)
def LiftFrame(v):   # riveted lift portal, clear 2.3 x 2.3, with header and shaft guides
    m=MB(3125); W,H=2.3,2.32
    for s in(-1,1):
        m.box((.20,.05,3.),(s*(W/2+.10),.05,1.5),'steeldark',b=.004); m.box((.05,.20,3.),(s*(W/2+.02),-.03,1.5),'steeldark',b=.004); [m.rivet((s*(W/2+.10+d),.078,.12+k*.17),.011,'y','steeldark') for k in range(17) for d in(-.06,.06)]; m.box((.24,.08,.24),(s*(W/2+.10),.06,.12),'steelrust',b=.006); m.cyl(.05,.75,(s*(W/2-.02),-.2,2.66),mat='steel')
    m.box((W+.40,.06,.20),(0,.055,H+.10),'steeldark',b=.004); m.box((W+.40,.14,.02),(0,.08,H+.20),'steeldark',b=.003); [m.rivet((-W/2+k*W/13,.088,H+.10+s*.06),.010,'y','steeldark') for k in range(14) for s in(-1,1)]; return m
@prop(1)
def LiftCar(v):   # car 2.25 wide x 1.9 deep x 2.25, floor and mesh side walls. open front y=0, car toward -Y
    m=MB(3130); W,D,H=2.25,1.9,2.25; [m.plank(W,.155,.03,(0,-.08-k*.158,.0),mat='darkplank',seg=12) for k in range(12)]; m.plank(W,.2,.03,(0,-D/2,H),mat='darkplank'); m.box((W,D,.03),(0,-D/2,H+.02),'steeldark')
    for x,y0,y1 in((-W/2,0,-D),(W/2,0,-D)):
        [m.box((.05,.05,H),(x,y,H/2),'steeldark',b=.004) for y in(-.02,-D/2,-D+.02)]; [m.plank(D,.15,.025,(x,-D/2,.10+k*.155),(pi/2,0,pi/2),'darkplank') for k in range(6)]
        for k in range(46): a=-D+k*D/20-1.; [m.rod((x,max(-D,min(0,a+ (0 if s>0 else 1.2))),1.0) if 0 else (x,-D+k*D/45,1.0),(x,-D+((k+s*12)%46)*D/45,H) ,.0026,'iron',5) for s in(-1,1) if 0<=k+s*12<46]
    for k in range(60): [m.rod((-W/2+k*W/59,-D,1.0),(-W/2+(k+s*14)*W/59,-D,H),.0026,'iron',5) for s in(-1,1) if 0<=k+s*14<60]
    [m.plank(W,.15,.025,(0,-D+.02,.10+k*.155),(pi/2,0,0),'darkplank') for k in range(6)]; return m
@prop(1)
def CheckerPlate(v):   # raised tread plate 2.6 x .95 with bright wheel tracks. real relief
    m=MB(3135); W,D=2.6,.95; m.box((W,D,.010),(0,0,.005),'checker',b=.002)
    for i in range(int(W/.045)):
        for j in range(int(D/.045)):
            x=-W/2+.03+i*.045; y=-D/2+.03+j*.045; br=min(abs(x-.48),abs(x+.48))<.09 and N_(x*9,y*9,1)>-.25; m.box((.030,.008,.004),(x,y,.0115),'steel' if br else 'checker',(0,0,.785 if (i+j)%2 else -.785),b=.0012)
    return m
@prop(1)
def PushBox(v): m=MB(3140); m.box((.13,.09,.20),(0,.045,0),'steeldark',b=.008); [m.lathe([(.024,0),(.024,.010),(.018,.014),(.018,.022),(.001,.025)],24,mt,(0,.09,z),(-pi/2,0,0),cap=(0,0)) for z,mt in((.045,'whitemetal'),(-.045,'redpaint'))]; m.cyl(.016,.06,(0,.045,.12),mat='cond'); return m
@prop(1)
def PlatformTrolley(v):   # platform truck 1.15 x .62, bent tube handle at +X, iron wheels
    m=MB(3145); [m.plank(1.18,.118,.034,(0,-.25+k*.124,.34),mat='greyplank',seg=14) for k in range(5)]; [m.box((.05,.60,.05),(x,0,.30),'steeldark',b=.004) for x in(-.48,0,.48)]
    for x in(-.42,.42):
        for s in(-1,1): m.lathe([(.13,-.022),(.135,-.018),(.135,.018),(.13,.022),(.10,.018),(.04,.012),(.03,.03),(.001,.03)],36,'steelrust',(x,s*.25,.135),(pi/2,0,0),cap=(1,0)); m.box((.03,.012,.20),(x,s*.21,.22),'steeldark',b=.003); m.box((.03,.012,.20),(x,s*.29,.22),'steeldark',b=.003); m.cyl(.012,.11,(x,s*.25,.135),(pi/2,0,0),'steel')
    P=[(.56,-.27,.33),(.60,-.27,.70),(.72,-.27,1.10),(.74,-.22,1.17),(.74,.22,1.17),(.72,.27,1.10),(.60,.27,.70),(.56,.27,.33)]; m.tube(P,.018,'steelrust',14,4); m.tube([(.62,-.27,.76),(.62,.27,.76)],.014,'steelrust',12); return m
# ---------------- passages
@prop(1)
def KitchenCart(v):   # two shelf kitchen trolley .95 x .55 x .86
    m=MB(3150)
    for z in(.30,.84): m.box((.95,.55,.022),(0,0,z),'whitemetal',b=.006); [m.box((.95,.018,.05),(0,s*.27,z+.022),'whitemetal',b=.003) for s in(-1,1)]; [m.box((.018,.55,.05),(s*.47,0,z+.022),'whitemetal',b=.003) for s in(-1,1)]
    [m.box((.035,.035,.74),(sx*.45,sy*.25,.50),'whitemetal',b=.003) for sx in(-1,1) for sy in(-1,1)]; m.tube([(-.47,-.24,.86),(-.56,-.24,1.0),(-.57,0,1.02),(-.56,.24,1.0),(-.47,.24,.86)],.013,'steel',12,4); [(m.lathe([(.058,-.014),(.06,.0),(.058,.014),(.02,.016),(.001,.016)],26,'rubber',(sx*.42,sy*.22,.06),(pi/2,0,0),cap=(1,0)),m.box((.05,.05,.012),(sx*.42,sy*.22,.13),'steel',b=.002)) for sx in(-1,1) for sy in(-1,1)]; return m
@prop(1)
def FireStand(v):   # red steel stand with two cone pails, 1.15 wide
    m=MB(3155); W,H=.95,1.16
    for s in(-1,1): m.box((.055,.055,H),(s*W/2,0,H/2),'postred',b=.004); m.box((.075,.62,.045),(s*W/2,0,.022),'postred',b=.004); [m.tube([(s*W/2,0,.30),(s*W/2,t*.24,.04)],.010,'postred',8) for t in(-1,1)]
    m.cyl(.022,W+.16,(0,0,H),(0,pi/2,0),'postred')
    for x in(-.17,.20): z=H-.24; m.lathe([(.010,-.36),(.03,-.34),(.148,0),(.154,.004),(.146,.002),(.03,-.32),(.001,-.33)],44,'redpaint',(x,0,z),cap=(1,0),dent=.010); m.tube([(x-.148,0,z),(x-.13,0,z+.12),(x,0,z+.235),(x+.13,0,z+.12),(x+.148,0,z)],.0045,'steel',8,5)
    return m
@prop(1)
def StarNotice(v):   # old notice sheet .62 x 1.0, star, corner peeling forward. wall y=0
    m=MB(3160); W,H=.62,1.0
    def f(u,q): x=(.5-u)*W; z=(q-.5)*H; c=max(0,((1-u)*0+(u))-.45+(.32-q)*1.6) if q<.32 else 0; return (x,.004+.20*c*c+.004*N_(u*5,q*7,2),z+.10*c*c)
    m.grid(f,40,60,'paperold',uv=lambda u,q,p:(u,q)); s=[((.085 if k%2==0 else .034)*math.sin(k*pi/5),(.085 if k%2==0 else .034)*math.cos(k*pi/5)) for k in range(10)]; b=m.n if 0 else 0; V=[(0,.0095,.27)]+[(x,.0095,.27+z) for x,z in s]; m.raw(V,[(0,1+(k+1)%10,1+k) for k in range(10)],'starred'); return m
@prop(1)
def GuardRail(v):   # barred rail 1.9 x .95
    m=MB(3165); [m.box((1.9,.03,.035),(0,0,z),'steeldark',b=.003) for z in(.10,.93)]; [m.cyl(.008,.84,(-.93+k*.0982,0,.52),mat='steeldark',seg=10) for k in range(20)]; return m
@prop(1)
def LiftBarGate(v):   # tall sliding bar gate 1.9 x 2.5 with brace, kick plate and lock box, faces +Y
    m=MB(3170); W,H=1.9,2.5; [m.box((.07,.06,H),(x,0,H/2),'steelrust',b=.004) for x in(-W/2,0,W/2)]; [m.box((W-.07,.052,.07),(0,0,z),'steelrust',b=.004) for z in(.045,1.25,H-.045)]; m.box((W,.02,.32),(0,.0,.22),'steelrust',b=.003); [m.box((.028,.020,H-.4),(-W/2+k*W/16,.0,H/2+.17),'steelrust',b=.003) for k in range(1,16)]; m.push((-W/4,.035,1.3),(0,-1.18,0)); m.box((2.3,.012,.05),mat='steelrust',b=.002); m.pop(); m.box((.16,.09,.30),(W/2-.06,.06,1.25),'whitemetal',b=.006); m.cyl(.02,.02,(W/2-.06,.11,1.28),(pi/2,0,0),'brass'); return m
@prop(1)
def YardLeaf(v):   # sheet steel yard door leaf 1.45 x 2.35, hinged at x=0, faces +Y
    m=MB(3175); W,H=1.45,2.35; m.box((W,.006,H),(W/2,0,H/2),'steeldoorold',b=.001); [m.box((W,.045,.055),(W/2,-.02,z),'steeldoorold',b=.003) for z in(.03,1.15,H-.03)]; [m.box((.055,.045,H),(x,-.02,H/2),'steeldoorold',b=.003) for x in(.03,W-.03)]; [m.box((W,.008,.05),(W/2,.006,z),'steeldoorold',b=.002) for z in(1.15,)]; m.tube([(W-.12,.0,1.32),(W-.12,.06,1.31),(W-.12,.06,1.02),(W-.12,.0,1.01)],.012,'steel',12,3); m.box((.10,.02,.14),(W-.07,.012,.86),'steelrust',b=.003); [m.box((.20,.014,.05),(.09,.008,z),'steelrust',b=.003) for z in(.35,2.0)]; [m.rivet((.05+k*.17,.005,z),.006,'y','steelrust') for k in range(9) for z in(.03,1.15,H-.03)]; return m
DEF('steeldoorold','@worn',1,c='585c60',T='E01_BlueDoor',chip='5a4333',wear=.25,rust=.38,rough=.44)
@prop(1)
def SplintLeg(v): m=MB(3180); m.plank(.44,.085,.05,(0,0,.215),(0,pi/2-.14,0),'newwood'); [m.tube([(.05*math.cos(a)+.0,.04*math.sin(a),z+.004*math.sin(3*a)) for a in np.linspace(0,2*pi,13)[:-1]],.0035,'strawtick',6,2,True) for z in(.12,.13,.30,.31)]; return m
