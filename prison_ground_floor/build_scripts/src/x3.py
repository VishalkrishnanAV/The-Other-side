"""atlas views 65 to 69 (service buildings inside) and 84 (overview)"""
from x2 import *
import random
DEF('boilerplate','@worn',1,c='7a7068',T='E03_UtilityGrey',chip='6b4632',wear=.7,rust=.9,rough=.55); DEF('soothead','@worn',1,c='4a4542',T='E03_UtilityGrey',chip='4a3a30',wear=.4,rust=.5,rough=.6); DEF('genset','@worn',1,c='5c6b4a',T='E03_UtilityGrey',chip='6b5a48',wear=.45,rust=.35,rough=.5); DEF('cabgrey','@worn',1,c='7d8278',T='E03_UtilityGrey',chip='5e4433',wear=.4,rust=.4,rough=.45); DEF('skiprust','@worn',1,c='6d7068',T='E01_BlueDoor',chip='5c4234',wear=.75,rust=.9,rough=.6); DEF('emberglow','@flat',1,c='ff6a1c',emit=6.); DEF('coalblk','@worn',1,c='17171a',T='E03_UtilityGrey',chip='2c2c30',wear=.4,rough=.35); DEF('rooftin','@worn',1,c='5a5e60',T='E03_UtilityGrey',chip='5b4536',wear=.4,rust=.4,rough=.5); DEF('trussteel','@worn',1,c='34332f',T='E03_UtilityGrey',chip='4f3628',wear=.5,rust=.6,rough=.6); DEF('shaving','@flat',1,c='c2a172',rough=.8); DEF('greased','@worn',1,c='2e2d2b',T='E03_UtilityGrey',chip='5a554c',wear=.5,rust=.15,rough=.32)
DEF('boilerplate','@rusty',1,c='6b655e',r1='5a4030',rust=.50,dirt=.7,rough=.6,streak=.9); DEF('soothead','@rusty',1,c='35322f',rust=.45,dirt=.6,rough=.6); DEF('genset','@rusty',1,c='5f6c40',rust=.22,dirt=.75,rough=.42,streak=.7); DEF('cabgrey','@rusty',1,c='7b8079',rust=.30,dirt=.5,rough=.42); DEF('skiprust','@rusty',1,c='6f756e',r1='5e4330',rust=.42,dirt=.7,rough=.55,streak=1.); DEF('gatesteel','@rusty',1,c='4b555c',rust=.42,dirt=.4,rough=.5,streak=.9); DEF('truckgreen','@rusty',1,c='474c31',rust=.20,dirt=.85,rough=.42,streak=.5); DEF('drumblue','@rusty',1,c='2c3850',rust=.50,dirt=.6,rough=.42); DEF('drumred','@rusty',1,c='6a3524',rust=.7,dirt=.6,rough=.6); DEF('oldbench','@worn',1,c='7a624a',T='E07_OldTimber' if 'E07_OldTimber' in open('/home/user/w/src/mat2.py').read() else 'E03_UtilityGrey',chip='8a7558',wear=.75,rough=.75,wood=True)
def shedroom(r,W,D,H,mt,ridge=1.8,dado=1.3,opsF=(),opsL=(),opsR=(),floor='z_floordry',bays=4,lights_=(),trussz=0.):
    """long gabled room: walls with openings, corrugated roof on purlins, riveted steel trusses. ops in wall metres (u0,u1,z0,z1), u from the far wall on L and R"""
    r.W,r.D,r.H=W,D,H; W_(r,[(0,-D),(0,0)],mt,dado=dado,t=.36,name='WallL',ops=[(D-b,D-a,c,d) for a,b,c,d in opsL]); W_(r,[(0,0),(W,0)],mt,dado=dado,t=.36,name='WallF',ops=opsF); W_(r,[(W,0),(W,-D)],mt,dado=dado,t=.36,name='WallR',ops=opsR); W_(r,[(W,-D),(0,-D)],mt,dado=dado,name='WallB')
    m=MB(5); m.raw([r.w(-.2,0.0,H-.005),r.w(W+.2,0.0,H-.005),r.w(W+.2,0,H+.16),r.w(W/2,0.0,H+ridge+.17),r.w(-.2,0,H+.16)],[(0,1,2,3,4)],mt,uv=[(0,0),(W/2,0),(W/2,.08),(W/4,ridge/2),(0,.08)]); put(m.mesh('SM_Gable'),c=r.c); m=MB(1); P4=[r.w(*q)[:2] for q in((0,-D),(W,-D),(W,0),(0,0))]; poly(m,P4,0,floor); put(m.mesh('SM_Floor_'+r.k),c=r.c); m=MB(6)
    for s in(-1,1): m.grid(lambda u,q,s=s:(lambda a,y:r.w(W/2+s*(W/2+.2)*a,y,H+ridge*(1-a*(W/2+.2)/(W/2))+.12+.022*math.sin(y*2*pi/.16)))((q if s>0 else 1-q),-D+u*(D+.4)),int(D/.022) if D<26 else 1100,3,'rooftin')
    for s in(-1,1):
        for k in range(5): a=(k+.4)/5; x=W/2+s*W/2*a; z=H+ridge*(1-a)+.05; m.box((.07,D,.09),r.w(x,-D/2,z),'trussteel',(0,0,r.a),b=.004)
    put(m.mesh('SM_CorrugatedRoof_'+r.k),c=r.c); T_=truss(W,ridge); 
    for k in range(bays): r.at(T_,W/2,-D*(k+.55)/bays,0,H-.02+trussz)
def truss(W,R):
    n=f'SM_SteelTruss_{int(W*100)}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(7); A=lambda p,q,w=.07:(lambda P,Q:[m.push(tuple((P+Q)/2),((Q-P).to_track_quat('X','Z').to_euler())),m.box(((Q-P).length,.012,w),(0,-.03,0),'trussteel',b=.002),m.box(((Q-P).length,w*.7,.010),(0,0,w/2-.005),'trussteel',b=.002),m.pop()])(Vector((p[0],0,p[1])),Vector((q[0],0,q[1])))
    A((-W/2,.05),(W/2,.05),.10); A((-W/2,.10),(0,R),.09); A((0,R),(W/2,.10),.09); X=[W/2*k/4 for k in range(5)]; z=lambda x:R*(1-x/(W/2))
    for s in(-1,1):
        for k in range(1,4): A((s*X[k],.08),(s*X[k],z(X[k])),.055); A((s*X[k],.08),(s*X[k-1],z(X[k-1])) if k>1 else (0,R),.055)
        for k in range(1,4): [m.box((.22,.010,.16),(s*X[k],-.04,zz),'trussteel',b=.002) for zz in(.09,z(X[k])-.03)]; [m.rivet((s*X[k]+dx,-.046,.09),.010,'y','trussteel',-1) for dx in(-.07,0,.07)]
    m.box((.34,.012,.26),(0,-.04,R-.08),'trussteel',b=.002); return m.mesh(n)
def pend(r,x,y,drop,e=120,col=(1,.93,.80)):
    r.at('PendantTin',x,y,0,r.H+1.2-0,s=1.0); m=MB(1); 
    o=r.lamp(x,y,r.H+1.2-.95,e*1.6,col,kind='SPOT',spot_size=2.6,spot_blend=.5); o.rotation_euler=(0,0,0); return o
# ---------------------------------------------- hero props
@prop(1)
def WoodPlane(v):
    m=MB(9500); m.box((.36,.075,.07),(0,0,.035),'cartwood',b=.007); m.box((.10,.045,.03),(-.03,0,.072),'black',b=.003); m.push((-.055,0,.105),(0,-.72,0)); m.box((.012,.052,.18),(0,0,0),'greased',b=.002); m.box((.022,.050,.13),(.016,0,-.01),'cartwood',b=.004); m.pop(); m.tube([(-.135,0,.065),(-.125,0,.10),(-.15,0,.14),(-.135,0,.165),(-.165,0,.175)],lambda t:.021-.004*math.sin(t*6),'cartwood',14,5); m.lathe([(.016,0),(.013,.018),(.024,.035),(.026,.05),(.017,.064),(.001,.067)],22,'cartwood',(.135,0,.070)); return m
@prop(1)
def BenchVise(v):   # jaws at z=0 bench edge, screw toward +X
    m=MB(9510); g='greased'; m.box((.13,.26,.20),(-.02,0,-.10),g,b=.012); m.box((.10,.26,.27),(.13,0,-.10),g,b=.016); [m.box((.02,.27,.055),(x,0,.03),'steel',b=.003) for x in(.055,.072)]; m.box((.30,.055,.055),(.02,0,-.16),g,b=.005); m.cyl(.022,.40,(.18,0,-.12),(0,pi/2,0),g); m.lathe([(.022,0),(.040,.01),(.042,.05),(.024,.065)],22,g,(.33,0,-.12),(0,pi/2,0)); m.cyl(.011,.30,(.365,0,-.17),(.20,0,0),'steel'); [m.lathe([(.001,-.016),(.017,-.008),(.017,.008),(.001,.016)],14,'steel',(.365,-.03*s,-.12+s*.10-.05),cap=(0,0)) for s in(-1,1.0)]; [m.cyl(.012,.02,(-.09,y,-.02),mat='steel',seg=6) for y in(-.09,.09)]; return m
@prop(1)
def ClampBroken(v):
    m=MB(9520); g='greased'; m.box((.24,.022,.035),(0,.0,.019),g,b=.004); [m.box((.035,.16,.035),(x,-.08,.019),g,b=.004) for x in(-.115,.115)]; m.tube([(-.10,-.13,.02),(.20,-.13,.02)],.010,g,12,1); [m.lathe([(.010,0),(.0125,.0025),(.010,.005)],12,g,(-.09+k*.0065,-.13,.02),(0,pi/2,0),cap=(0,0)) for k in range(30)]; m.lathe([(.018,0),(.024,.02),(.022,.10),(.020,.105)],18,'cartwood',(.14,-.13,.024),(0,pi/2,0))
    for k in range(9): a=k*.7; L=m.r.uniform(.02,.055); m.lathe([(.006,0),(.005,L*.6),(.0005,L)],5,'newwood',(.244,-.13+.013*math.cos(a),.024+.013*math.sin(a)),(0,pi/2+rr(m,-.15,.15),rr(m,-.15,.15)),cap=(0,0))
    return m
def drumc(i):
    n='SM_OilDrum_'+('Blue','Red')[i%2]; me=bpy.data.meshes.get(n)
    if me: return me
    me=P('Drum',i%2).copy(); me.name=n; me.materials[0]=material(('drumblue','drumred')[i%2]); return me
def shavings(r,L,z,n,seed=1):
    m=MB(seed)
    for _ in range(n):
        x0,y0,sx,sy=L[m.r.randrange(len(L))]; x,y=x0+m.r.gauss(0,1)*sx,y0+m.r.gauss(0,1)*sy; a=m.r.uniform(0,6.28); R_=m.r.uniform(.006,.016); w=m.r.uniform(.010,.026); T=m.r.uniform(4,9); ca,sa=math.cos(a),math.sin(a)
        def f(u,q): t=u*T; e=R_*(1-.35*u); l=(q-.5)*w+.012*u; p=e*math.cos(t); return r.w(x+p*ca-l*sa,y+p*sa+l*ca,z+R_+e*math.sin(t)+.001)
        m.grid(f,16,1,'shaving')
    for _ in range(n*5): x0,y0,sx,sy=L[m.r.randrange(len(L))]; x,y=x0+m.r.gauss(0,1)*sx*1.3,y0+m.r.gauss(0,1)*sy*1.3; s=m.r.uniform(.002,.006); m.raw([r.w(x-s,y,z+.002),r.w(x+s,y-s,z+.003),r.w(x,y+s,z+.004)],[(0,1,2)],'shaving')
    put(m.mesh('SM_WoodShavings'),c=r.c)
@prop(1)
def RivetBoiler(v):
    """riveted fire tube boiler, 2.0 m across, 3.9 long. front toward -Y, axis z=1.35, on plinths"""
    m=MB(9530); R,L=1.0,3.9; zc=1.38; P='boilerplate'; m.push((0,0,zc),(pi/2,0,0)); m.lathe([(R,-L/2),(R,L/2)],96,P,cap=(0,0)); [m.lathe([(R+.001,y-.09),(R+.012,y-.088),(R+.012,y+.088),(R+.001,y+.09)],96,P,cap=(0,0)) for y in(-.65,.65)]; m.lathe([(R+.001,L/2-.10),(R+.02,L/2-.09),(R+.02,L/2+.01),(R-.02,L/2+.03),(.001,L/2+.05)],96,'soothead',cap=(0,0)); m.lathe([(.001,-L/2-.05),(R,-L/2)],64,P,cap=(0,0))
    for k in range(44): a=k*2*pi/44; m.lathe([(.024,0),(.021,.010),(.012,.018),(.001,.020)],10,'soothead',((R-.075)*math.cos(a),(R-.075)*math.sin(a),L/2+.028),cap=(0,0))
    for y in(-.71,-.59,.59,.71):
        for k in range(60): a=k*2*pi/60; m.lathe([(.015,0),(.012,.009),(.001,.012)],7,P,((R+.011)*math.cos(a),(R+.011)*math.sin(a),y),(0,pi/2,0) if 0 else (0,pi/2-0,a) ,cap=(0,0)) if k%1==0 else 0
    m.pop(); y=-L/2-.10; m.box((.74,.16,.72),(.12,y,zc-.38),'soothead',b=.012); m.box((.56,.05,.52),(.12,y-.10,zc-.38),'soothead',b=.012); [m.box((.62,.02,.05),(.12,y-.135,zc-.38+z),'steelrust',b=.004) for z in(-.15,.15)]; [m.box((.035,.02,.11),(-.05+k*.085,y-.13,zc-.56),'emberglow',b=0) for k in range(4)]; m.cyl(.022,.50,(-.21,y-.12,zc-.38),mat='steelrust'); m.tube([(.38,y-.12,zc-.33),(.40,y-.22,zc-.33),(.40,y-.22,zc-.48)],.014,'steel',10,3); m.box((.05,.05,.12),(.38,y-.13,zc-.36),'steelrust',b=.006)
    [m.box((1.7,.55,.42),(0,yy,.21),'extconcrete',b=.02) for yy in(-1.4,1.35)]; [m.box((1.2,.20,.20),(0,yy,.46),'steelrust',b=.01) for yy in(-1.4,1.35)]
    m.lathe([(.30,zc+R-.10),(.30,zc+R+.18),(.36,zc+R+.18),(.36,zc+R+.24),(.27,zc+R+.24),(.27,6.2)],36,'soothead',(0,1.05,0),cap=(0,0)); [m.cyl(.016,.05,(.33*math.cos(a),1.05+.33*math.sin(a),zc+R+.21),mat='steelrust',seg=6) for a in np.arange(10)*pi/5]
    m.lathe([(.10,zc+R-.04),(.10,zc+R+.20),(.15,zc+R+.20),(.15,zc+R+.24)],24,'pipe',(0,-1.0,0)); m.tube([(0,-1.,zc+R+.2),(0,-1.,zc+R+.55)],.07,'pipe',18,1); m.tube([(-.45,-1.,zc+R+.33),(.55,-1.,zc+R+.33),(.55,-1.55,zc+R+.33)],.035,'pipe',14,3); m.cyl(.018,.30,(.55,-1.6,zc+R+.42),mat='pipe'); m.lathe([(.15,-.035),(.155,-.03),(.155,.03),(.15,.035)],36,'iron',(.55,-1.68,zc+R+.62),(pi/2,0,0),cap=(1,0)); m.lathe([(.001,.026),(.145,.026)],36,'dialface',(.55,-1.68,zc+R+.62),(pi/2,0,0),cap=(0,0)); [m.box((.006,.002,.02),(.55+.12*math.sin(a),-1.708,zc+R+.62+.12*math.cos(a)),'black',(0,a,0),b=0) for a in np.linspace(-2.3,2.3,12)]; m.box((.007,.003,.11),(.57,-1.711,zc+R+.65),'black',(0,.6,0),b=0)
    m.tube([(0,-1.0,zc+R+.55),(0,-1.18,zc+R+.55)],.012,'steel',10,1); m.tube([(.13*math.cos(t),-1.19,zc+R+.55+.13*math.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]],.013,'steelrust',10,2,True); [m.tube([(0,-1.19,zc+R+.55),(.13*math.cos(t),-1.19,zc+R+.55+.13*math.sin(t))],.008,'steelrust',8,1) for t in np.arange(5)*2*pi/5]; m.tube([(-.9,-1.3,zc+.55),(-1.22,-1.3,zc+.8),(-1.22,-1.3,.0)],.035,'pipe',14,3); return m
DEF('searchx','@flat',1,c='ffffff'); DEF('dialface','@flat',1,c='cfcabb',rough=.25)
@prop(1)
def GenSet(v):
    """diesel generator set 3.3 long on frame, x along the length, radiator at -X, alternator at +X, side facing -Y. z=0 is the top of the plinth"""
    m=MB(9540); G='genset'; [m.box((3.5,.10,.16),(0,s*.36,.10),'greased',b=.006) for s in(-1,1)]; [m.box((.10,.80,.14),(x,0,.10),'greased',b=.006) for x in(-1.6,-.6,.5,1.6)]
    m.box((.62,1.10,1.50),(-1.35,0,.98),G,b=.02); m.box((.68,1.16,.05),(-1.35,0,1.75),G,b=.012); m.box((.50,.02,1.22),(-1.35,-.555,1.0),'black',b=0); [m.box((.48,.07,.012),(-1.35,-.575,.44+k*.080),G,(.65,0,0),b=.002) for k in range(15)]; [m.box((.035,.05,1.3),(-1.35+s*.26,-.57,1.0),G,b=.004) for s in(-1,1)]; [m.box((.55,.05,.035),(-1.35,-.57,z),G,b=.004) for z in(.37,1.64)]
    m.box((1.35,.52,.62),(-.25,0,.62),G,b=.03); m.box((1.30,.42,.34),(-.25,0,1.08),G,b=.02); [m.box((.27,.36,.16),(-.80+k*.29,0,1.33),G,b=.035) for k in range(5)]; [m.lathe([(.022,0),(.022,.03),(.001,.036)],8,'steel',(-.80+k*.29,0,1.41)) for k in range(5)]; [m.box((.24,.02,.20),(-.80+k*.29,-.275,.58),G,b=.012) for k in range(5)]; [m.cyl(.009,.012,(-.80+k*.29+dx,-.29,.58+dz),(pi/2,0,0),'steel',6) for k in range(5) for dx in(-.10,.10) for dz in(-.08,.08)]
    m.tube([(-.95,-.27,1.20),(.42,-.27,1.20)],.045,G,18,1); [m.tube([(-.80+k*.29,-.18,1.12),(-.80+k*.29,-.24,1.14),(-.80+k*.29,-.27,1.19)],.034,G,14,2) for k in range(5)]; m.box((.75,.16,.16),(-.35,-.36,.92),G,b=.02); [m.tube([(-.62+k*.13,-.36,1.0),(-.62+k*.13,-.40,1.12),(-.70+k*.23,-.20,1.30),(-.72+k*.25,-.12,1.36)],.0065,'steel',8,5) for k in range(5)]; m.lathe([(.055,0),(.075,.03),(.078,.24),(.06,.28),(.03,.31)],24,'brass' if 'brass' in M else G,(.30,-.42,.42)); m.lathe([(.05,0),(.065,.02),(.065,.20),(.04,.23)],24,'cabgrey',(.12,-.42,.45)); m.tube([(.30,-.42,.72),(.30,-.42,.9),(.05,-.40,.94)],.012,'steel',10,4); m.tube([(-1.02,-.30,.4),(-.8,-.42,.35),(.2,-.44,.35),(.45,-.36,.55)],.022,'pipe',12,4); m.tube([(-1.02,-.22,1.45),(-.95,-.24,1.5),(-.85,-.15,1.44)],.04,'rubber',14,4)
    m.push((.95,0,.86),(0,pi/2,0)); m.lathe([(.30,-.52),(.40,-.48),(.44,-.40),(.44,.36),(.40,.44),(.28,.50),(.10,.52),(.001,.52)],56,G,cap=(1,0)); [m.lathe([(.441,z-.01),(.45,z),(.441,z+.01)],56,G,cap=(0,0)) for z in(-.36,.0,.33)]
    for k in range(40): a=k*2*pi/40; [m.push((.442*math.cos(a),.442*math.sin(a),z),(0,0,a)) and 0 or m.box((.006,.022,.15),(0,0,0),'black',b=0) or m.pop() for z in ()]; 
    for k in range(36):
        a=k*2*pi/36
        for z in(-.20,.18): m.push((.443*math.cos(a),.443*math.sin(a),z),(0,0,a)); m.box((.006,.030,.16),(0,0,0),'black',b=0); m.pop()
    m.pop(); m.box((.5,.36,.34),(.95,0,1.42),G,b=.02); m.box((.40,.012,.24),(.95,-.186,1.42),G,b=.006); [m.cyl(.009,.012,(.95+sx*.17,-.195,1.42+sz*.09),(pi/2,0,0),'steel',6) for sx in(-1,1) for sz in(-1,1)]; [m.box((.16,.7,.24),(x,0,.28),G,b=.012) for x in(.65,1.25)]
    m.lathe([(.10,0),(.12,.03),(.12,.05),(.10,.06),(.10,.3)],22,'greased',(-1.10,.12,1.75)); return m
@prop(1)
def SwitchCab(v):   # control cabinet .95 x .5 x 2.05, faces +Y
    m=MB(9550); m.box((.95,.5,2.0),(0,.25,1.05),'cabgrey',b=.012); m.box((.98,.53,.05),(0,.25,2.07),'cabgrey',b=.008); [m.box((.45,.015,1.82),(s*.235,.507,1.05),'cabgrey',b=.005) for s in(-1,1)]; m.box((.9,.45,.06),(0,.25,.03),'greased')
    for k in range(3): x=-.33+k*.17; m.box((.14,.03,.15),(x,.525,1.72),'black',b=.008); m.box((.12,.004,.12),(x,.542,1.725),'dialface',b=.002); m.box((.004,.003,.08),(x+.01,.545,1.72),'black',(0,.5-.4*k,0),b=0)
    for k in range(3): m.lathe([(.022,0),(.022,.012),(.016,.022),(.001,.025)],16,('redbulb','brass','postred')[k] if ('redbulb','brass','postred')[k] in M else 'steel',(-.33+k*.17,.515,1.52),(-pi/2,0,0)); m.cyl(.018,.03,(-.33+k*.17,.525,1.40),(pi/2,0,0),'black'); m.box((.012,.03,.045),(-.33+k*.17,.545,1.41),'black',(0,.4*(k-1),0),b=.003)
    m.tube([(.05,.515,1.15),(.05,.555,1.14),(.05,.555,1.0),(.05,.515,.99)],.009,'steel',10,3); [m.box((.26,.008,.012),(-.235,.517,.35+k*.035),'black',b=0) for k in range(8)]; return m
@prop(2)
def SlopeSkip(v):   # refuse skip 2.1 x 1.25, sloped lid to the front +Y, 1.25 high at the front, 1.6 at the back
    m=MB(9560+v); W,D=2.1,1.25; S='skiprust'; hb,hf=1.55,1.12; m.raw([(-W/2,0,.1),(W/2,0,.1),(W/2,D-.12,.1),(-W/2,D-.12,.1),(-W/2,0,hb),(W/2,0,hb),(W/2,D,hf),(-W/2,D,hf)],[(3,2,1,0),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],S,uv=[(0,0),(1,0),(1,1),(0,1),(0,.2),(1,.2),(1,.9),(0,.9)])
    t=math.atan2(hb-hf,D); m.push((0,D/2+.02,(hb+hf)/2+.05),(-t,0,0)); L=math.hypot(D,hb-hf)+.1; m.grid(lambda u,q:((u-.5)*(W+.08),(q-.5)*L,.012+.022*float(nz(u*3,q*2,1,3,v+3))-.03*math.exp(-((u-.6)/.15)**2-((q-.6)/.2)**2)),50,30,S); m.box((W+.08,.03,.07),(0,L/2,-.02),S,b=.004); [m.box((.03,L,.07),(s*(W/2+.03),0,-.02),S,b=.004) for s in(-1,1)]; m.tube([(-.14,L/2-.16,.03),(-.14,L/2-.16,.09),(.14,L/2-.16,.09),(.14,L/2-.16,.03)],.012,'steelrust',10,3); m.pop()
    [m.box((.06,.04,hf-.1),(x,D-.055,hf/2+.05),S,(-.11,0,0),b=.005) for x in(-W/2+.03,W/2-.03)]; m.box((W+.05,.05,.07),(0,D+.005,.96*hf),S,b=.005); [m.rivet((x,D+.032,.96*hf),.010,'y',S) for x in np.arange(-W/2+.1,W/2,.16)]; m.box((.08,.05,.24),(.0,D+.035,hf-.03),'steelrust',b=.006); m.tube([(-W/2,0,hb+.03),(W/2,0,hb+.03)],.022,'steelrust',10,1); [m.box((.12,.9,.10),(s*.8,D/2,.05),'steelrust') for s in(-1,1)]; return m
def carwood(r,x,y,rz,s=1.): return r.at('BarrowCart',x,y,rz,0,0,s=s)
def coalheap(r,x,y,rx,ry,h,n=260,seed=1,size=.05,z0=0):
    m=MB(seed)
    for _ in range(n):
        a=m.r.uniform(0,6.283); q=m.r.random()**.6; X,Y=x+rx*q*math.cos(a),y+ry*q*math.sin(a); z=z0+h*(1-q)**.9*m.r.uniform(.6,1.); s=size*m.r.uniform(.4,1.5); m.lathe([(.001,-s*.8),(s*.85,-s*.5),(s,.15*s),(s*.55,s*.7),(.001,s*.75)],6,'coalblk',r.w(X,Y,z+s*.5),(rr(m,-2,2),rr(m,-2,2),rr(m,-3,3)),dent=s*.3)
    m.grid(lambda u,q:r.w(x+rx*q*math.cos(6.283*u),y+ry*q*math.sin(6.283*u),z0+max(.002,h*(1-q)**.9*.8-.01)),30,8,'coalblk'); put(m.mesh('SM_CoalHeap'),c=r.c)
def wins_(r,sd,L,H_,z,nx=3,ny=4,pane='paneblue',bars=True):
    for u,w in L: r.wl(sd,u,window(w,H_,nx,ny,pane=pane,bars=bars),z=z,d=-.10); o=light(r.w(*r.pt(sd,u,z,.42)),'AREA',34*w*H_,(.62,.75,1.),c=r.c,shape='RECTANGLE',size=w,size_y=H_); v=Vector(r.w(*{'L':(1,0,-.35),'R':(-1,0,-.35),'F':(0,-1,-.35)}[sd]))-Vector(r.w(0,0,0)); o.rotation_euler=v.to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
def bench68(r,x,y,rz,L,top='cartwood',leg='genset'):
    """work table: plank top on an angle iron frame, low shelf with crate and tins, rag, vice"""
    n=f'SM_WorkTable_{top}_{leg}_{int(L*100)}'; me=bpy.data.meshes.get(n)
    if not me:
        m=MB(77); [m.plank(L,.155,.05,(0,-.31+k*.157,.875),mat=top,seg=20) for k in range(5)]; [m.box((.06,.06,.85),(sx*(L/2-.06),sy*.33,.425),leg,b=.004) for sx in(-1,1) for sy in(-1,1)]; [m.box((L-.1,.04,.07),(0,sy*.34,.81),leg,b=.003) for sy in(-1,1)]; [m.box((.04,.66,.07),(sx*(L/2-.06),0,z),leg,b=.003) for sx in(-1,1) for z in(.81,.24)]; [m.plank(L-.1,.16,.025,(0,-.26+k*.17,.28),mat=top,seg=8) for k in range(4)]
        [m.box((.34,.40,.26),(xx,0,.425),'soot',(0,0,.06),b=.006) for xx in(-L*.28,.02)]; [m.box((.38,.44,.03),(xx,0,.57),'soot',(0,0,.06),b=.004) for xx in(-L*.28,.02)]; me=m.mesh(n)
    r.at(me,x,y,rz); f=Fr(r.w(x,y)[:2],r.a+rz,r.c); f.at('TinPail',-L*.38,.15,0,.90,s=.42); f.at('SackFold',L*.12,-.1,.4,.90,s=.6); f.at('TinMug',-L*.2,.2,0,.90)
def tubcart(r,x,y,s=1.):
    """coal tub on two spoked wheels: flared sheet box, rolled rim, push bar, prop leg"""
    m=MB(79); T='coalcart'; b0,b1,d0,d1,z0,z1=.34,.50,.24,.36,.44,.92
    for q in((0,1),(1,0)):
        pass
    A=[(-b0,-d0,z0),(b0,-d0,z0),(b0,d0,z0),(-b0,d0,z0)]; B=[(-b1,-d1,z1),(b1,-d1,z1),(b1,d1,z1),(-b1,d1,z1)]
    for k in range(4):
        j=(k+1)%4
        for f_ in(1,0): m.grid(lambda u,v,f_=f_:tuple((1-v)*((1-t)*A[k][i]+t*A[j][i])+v*((1-t)*B[k][i]+t*B[j][i])-(.0 if f_ or i==2 else .03*(B[k][i]+B[j][i])) for t in((u if f_ else 1-u),) for i in range(3)),14,8,T)
    m.raw(A,[(0,1,2,3),(3,2,1,0)],T); m.tube(B,.018,T,24,1,True); m.grid(lambda u,v:((u-.5)*2*b1*.93,(v-.5)*2*d1*.93,z1-.12),4,4,'coalblk')
    [m.tube([A[k],B[k]],.014,T,6,1) for k in range(4)]; m.tube([(-b1,-d1,z1),(-b1-.30,-d1,z1+.10),(-b1-.40,-d1,z1+.14),(-b1-.40,d1,z1+.14),(-b1-.30,d1,z1+.10),(-b1,d1,z1)],.018,'pipe',26,2); m.cyl(.02,.92,(.06,0,.36),(pi/2,0,0),'iron'); [m.box((.05,.05,.34),(-.26,s_*.2,.27),'iron',b=.004) for s_ in(-1,1)]
    for s_ in(-1,1):
        m.push((.06,s_*.43,.36),(pi/2,0,0)); m.lathe([(.30,-.028),(.355,-.028),(.36,0),(.355,.028),(.30,.028)],44,'cartwood',cap=(0,0)); m.lathe([(.30,.028),(.295,0),(.30,-.028)],44,'cartwood',cap=(0,0)); m.lathe([(.356,-.024),(.366,-.024),(.366,.024),(.356,.024)],44,'iron',cap=(0,0)); m.cyl(.055,.12,mat='cartwood'); m.cyl(.03,.15,mat='iron'); [m.tube([(.04*math.cos(a),.04*math.sin(a),0),(.31*math.cos(a),.31*math.sin(a),0)],.016,'cartwood',8,1) for a in np.arange(10)*pi/5]; m.pop()
    r.at(m.mesh('SM_CoalTubCart'),x,y,-.12,0,s=s)
from r1 import dolly
@view(65)
def workshop():
    r=RV(65,'workshop',[(615,278,0,0,0),(842,278,'W',0,0),(615,218,0,0,1.25),(842,222,'W',0,1.25),(615,132,0,0,'H'),(842,132,'W',0,'H'),(0,227,0,'?',1.25),(957,228,'W','?',1.25)],'z_lNO',fix=dict(W=6.6,H=4.0,f=1190.0,yaw=0.361,pitch=-0.073,cx=3.5,cy=-19.6,cz=1.71),skip='LRBFZ',D=10); W,D,H=r.W,r.D,r.H; O=r.on; wl=[sorted((O('L',a,120)[0],O('L',b,120)[0])) for a,b in((240,390),(460,512),(538,566),(587,603))]; z0,z1=O('L',390,192)[1],O('L',390,60)[1]; wr=[sorted((O('R',a,120)[0],O('R',b,120)[0])) for a,b in((908,933),(870,883),(850,857))]
    wl=[(a,min(b,D-.3)) for a,b in wl]; shedroom(r,W,D,H,'z_lNO',1.75,1.25,opsL=[(a,b,z0,z1) for a,b in wl],opsR=[(a,b,z0,z1) for a,b in wr],bays=5); wins_(r,'L',[((a+b)/2,b-a) for a,b in wl],z1-z0,(z0+z1)/2,6,4); wins_(r,'R',[((a+b)/2,b-a) for a,b in wr],z1-z0,(z0+z1)/2,4,4)
    m=MB(4); [m.plank(D-2.2,.17,.045,(.12+k*.175,-(D+1.2)/2,.86),(0,0,pi/2),'darkplank',seg=30) for k in range(4)]; [m.box((.08,.08,.84),(x,-y,.42),'darkplank',b=.005) for y in np.arange(1.6,D-.6,1.35) for x in(.1,.66)]; m.box((.03,D-2.2,.12),(.72,-(D+1.2)/2,.77),'darkplank'); r.at(m.mesh('SM_SideBench_L'),0,0); m=MB(5); [m.plank(D-3,.17,.045,(W-.12-k*.175,-(D+1.6)/2,.86),(0,0,pi/2),'darkplank',seg=30) for k in range(4)]; [m.box((.08,.08,.84),(W-x,-y,.42),'darkplank',b=.005) for y in np.arange(1.9,D-.8,1.35) for x in(.1,.66)]; r.at(m.mesh('SM_SideBench_R'),0,0)
    p=r.p; zt=p['cz']-.42; g=lambda x,y:r.g(x,y,zt); A=np.array(g(550,372)); B=np.array(g(320,535)); Cn=np.array(g(0,345)); e=A-Cn; e/=np.linalg.norm(e); f_=np.array([e[1],-e[0]]); an=math.atan2(e[1],e[0]); Lb=2.4; dp=1.05; c=A-e*Lb/2+f_*dp/2; m=MB(6); [m.plank(Lb,dp/5-.004,.06,(0,(-.5+(k+.5)/5)*dp,-.03),mat='oldbench',seg=24) for k in range(5)]; m.box((Lb-.1,dp-.1,.12),(0,0,-.12),'darkplank'); [m.box((.13,.13,zt-.06),(sx*(Lb/2-.12),sy*(dp/2-.12),-zt/2-.03),'darkplank',b=.01) for sx in(-1,1) for sy in(-1,1)]; r.at(m.mesh('SM_HeroBench'),*c,an,zt); r.at('BenchVise',*(A+f_*dp*.40),an,zt); r.at('WoodPlane',*g(195,380),an-.10,zt,s=.95); r.at('ClampBroken',*g(160,455),an-.05,zt,s=1.05); shavings(r,[(*g(240,398),.05,.03),(*g(310,375),.05,.04),(*g(20,455),.03,.03),(*g(400,400),.10,.05),(*g(330,480),.09,.05)],zt,120); shavings(r,[(1.1,-4,.25,1.8),(W-1.,-4,.2,1.8)],.0,900,3); r.fill(3,(.6,.75,1))
    u0,z=O('L',10,96); u1,_=O('L',235,132); r.at(rail(abs(u0-u1)),.02,-(u0+u1)/2,-pi/2,z,s=(1,1.2,1.35))
    X,Y=r.g(585,335); r.at('BarrowCart',X,Y,-.55,0,0,s=.95); m=MB(9); [m.box((1.5,.14,.05),(0,-.36+.15*i,.05+.085*j),'newwood',(0,0,rr(m,-.03,.03)),b=.004) for i in range(5) for j in range(12)]; X,Y=r.g(695,285); r.at(m.mesh('SM_TimberStack_A'),X,Y,.25); m=MB(10); [m.box((1.0,.11,.05),(0,-.2+.12*i,.05+.055*j),'newwood',(0,0,rr(m,-.02,.02)),b=.004) for i in range(4) for j in range(14)]; X,Y=r.g(743,300); r.at(m.mesh('SM_TimberStack_B'),X,Y,1.45); X,_=r.g(788,278); r.at('StoneSlab',X,-.5,0,0,s=.7); r.at('StoveDrum',X,-.5,pi,.07,0); r.cond([(X,-.5,.95),(X,-.5,H+1.2)],.065,mat='flue'); r.at('Bucket',X+.7,-.4)
    [r.at('LowCrate',.45,-y,pi/2+.1,.88,0,s=.75) for y in(O('L',165,262)[0],O('L',435,250)[0])]; r.at('TrayWood',W-.4,-3.2,.4,.88); [pend(r,W/2,-y,0,e_) for y,e_ in((3.6,22),(7.,90))]; r.fill(8); return r
def rail(L):
    m=MB(11); m.plank(L,.11,.03,(0,.015,0),(pi/2,0,0),'cartwood'); S='greased'; n=5; X=[-L/2+L*(k+.6)/n for k in range(n)]
    [m.tube([(x,.03,.02),(x,.07,.02),(x,.075,.06)],.006,'iron',8,3) for x in X]; x=X[4]*-1 if 0 else X[0]*-1; X=[-q for q in X]
    a=X[0]; m.raw([(a-.055,.05,-.02),(a+.055,.05,-.02),(a+.03,.05,-.62),(a-.03,.05,-.62)],[(0,1,2,3),(3,2,1,0)],S); m.box((.13,.03,.14),(a,.05,.0),'cartwood',b=.02); a=X[1]; m.tube([(a-.05,.05,-.02),(a-.05,.05,-.42),(a+.05,.05,-.42),(a+.05,.05,-.02),(a-.05,.05,-.02)],.007,S,8,1); m.box((.015,.03,.14),(a,.05,-.44),'cartwood',b=.005); a=X[2]; m.cyl(.013,.34,(a,.05,-.16),mat='cartwood'); m.cyl(.05,.15,(a,.05,-.36),(0,pi/2,0),'cartwood'); a=X[3]; [m.tube([(a,.05,-.02),(a+s*.06,.05,-.40)],lambda t:.008-.006*t,S,8,1) for s in(-1,1)]; a=X[4]; m.tube([(a,.05,-.02),(a,.05,-.08),(a+.07,.05,-.10),(a+.07,.05,-.20),(a,.05,-.22),(a,.05,-.45)],.007,S,8,3); m.cyl(.02,.05,(a,.05,-.02),mat='cartwood'); return m.mesh('SM_ToolRail_Workshop')
@view(66)
def tgarage():
    r=RV(66,'tgarage',[(193,328,0,0,0),(578,326,'W',0,0),(193,268,0,0,1.25),(578,268,'W',0,1.25),(193,165,0,0,'H'),(0,268,0,'?',1.25),(957,360,'W','?',0)],'z_north',fix=dict(W=9.5,H=4.0,f=1000.0,yaw=-0.253,pitch=-0.007,cx=3.4,cy=-13.6,cz=1.5),skip='LRBFZ',D=10); W,D,H=r.W,r.D,r.H; O=r.on; a,b=sorted((O('R',745,330)[0],O('R',905,345)[0])); f=[(O('F',x0,220)[0],O('F',x1,220)[0]) for x0,x1 in((497,538),)]; w1=sorted((O('L',70,100)[0],O('L',122,100)[0])); w1=(w1[0],min(w1[1],D-.2)); wr=[sorted((O('R',x0,205)[0],O('R',x1,205)[0])) for x0,x1 in((670,707),(597,622))]; ht=3.4
    shedroom(r,W,D,H,'z_north',2.0,1.25,opsF=[(*q,2.1,2.75) for q in f],opsL=[(*w1,1.95,3.35)],opsR=[(a,b,0,ht)]+[(*q,2.1,2.75) for q in wr],bays=4,floor='z_floorwet'); wins_(r,'F',[((q[0]+q[1])/2,q[1]-q[0]) for q in f],.65,2.42,4,2,bars=False); wins_(r,'L',[((w1[0]+w1[1])/2,w1[1]-w1[0])],1.4,2.65,3,3,bars=False); wins_(r,'R',[((q[0]+q[1])/2,q[1]-q[0]) for q in wr],.65,2.42,3,2,bars=False); yardback(r,'R',(a+b)/2)
    w=(b-a)/2; [r.at('YardGate',W-.12,-u,rz,.03,0,s=(w/2.2*.8,sg,ht/3.15)) for u,rz,sg in((a,pi+.25,1),(a+w*.5,-pi/2-.9,1),(b,pi-.35,-1))]
    X,Y=r.g(1310-962,395); r.at('Truck',X-1.0,Y+2.5,pi+.42,0,2,s=.98); X,Y=r.g(600,325); r.at('Truck',W-3.3,-1.9,pi/2,0,2,s=.93); [r.at(drumc(i),*r.g(x-962,y),i*2.,0) for i,(x,y) in enumerate(((1172,500),(1118,455)))]; zt=.86; Y=r.g(168,425,zt)[1]-.5; bench68(r,.42,Y,pi/2,2.0,'darkplank'); r.at('BenchVise',.55,Y+.95,2.6,.98,s=.8); r.at('TinPail',.25,Y+1.1,0,.9,s=.55); r.at('CrateArmy',.40,Y+.5,pi/2,.26,1,s=.7)
    r.cond([(.05,-(w1[1]+.55),.3),(.05,-(w1[1]+.55),H)],.03,mat='pipe'); r.cond([(.05,-(w1[1]+.68),.3),(.05,-(w1[1]+.68),H)],.02,mat='pipe'); r.wl('L',w1[1]+.6,'SwitchBox',0,z=1.75,s=2.2); [pend(r,x,y,0,e) for x,y,e in((W*.62,-D*.45,260),(W*.3,-3,200),(W*.8,-2.2,200))]; q=(a+b)/2
    dtracks(r,[(W+.5,-q+.6),(W-2,-q-.8),(W*.62,-D+.4)],.26,1.7,'d_wettrack',.006); [slushpatch(r,[(W-3.4,-D+.3+k*.9),(W-.1,-D+.3+k*.9),(W-.1,-D+1.4+k*.9),(W-3.4,-D+1.4+k*.9)],.014,k,'slushdark',.60) for k in range(int((D-a)/1.0))]; slushpatch(r,[(2.5,-D*.72),(W-2,-D*.72),(W-2,-D*.38),(2.5,-D*.38)],.008,9,'slushdark',.68); r.fill(8); return r
@view(67)
def boilerhouse():
    r=RV(67,'boilerhouse',[(705,345,0,0,0),(915,345,'W',0,0),(705,274,0,0,1.35),(915,274,'W',0,1.35),(705,165,0,0,'H'),(915,165,'W',0,'H'),(0,260,0,'?',1.35),(957,410,'W','?',0)],'z_lNO',fix=dict(W=8.2,H=3.9,f=1000.0,yaw=0.6,pitch=0.01,cx=6.9,cy=-21.5,cz=1.9),skip='LRBFZ',D=12); W,D,H=r.W,r.D,r.H; O=r.on; w=[sorted((O('L',x0,130)[0],O('L',x1,130)[0])) for x0,x1 in((18,212),(385,465))]; w=[(a,min(b,D-.2)) for a,b in w]; z1,z0=3.7,2.25; shedroom(r,W,D,H,'z_lNO',2.2,1.35,opsL=[(a,b,z0,z1) for a,b in w],opsF=[(O('F',842,300)[0],O('F',898,300)[0],0,2.3)],bays=6,floor='z_floorwet'); wins_(r,'L',[((a+b)/2,b-a) for a,b in w],z1-z0,(z0+z1)/2,8,3); u=(O('F',842,300)[0]+O('F',898,300)[0])/2; r.at(doorleaf(O('F',898,300)[0]-O('F',842,300)[0],2.3,'steeldoorold'),O('F',842,300)[0],.05,0)
    fy=[r.g(x,y)[1] for x,y in((475,415),(610,368),(700,350))]; fx=r.g(440,420); xb=1.35; Ys=[fy[0]+2.0,fy[0]+2.0+(fy[1]-fy[0]),0]; st=max(2.6,min(3.6,(Ys[1]-Ys[0]))); base=r.g(420,425)
    for k in range(3): r.at('RivetBoiler',2.0,-D+4.4+k*2.6,pi/2,0,0,s=.98)
    yb=-D+4.4; zc=1.38+1.+.55; z=zc+.75; r.cond([(1.0,yb,zc-.1),(1.0,yb,z-.25),(1.12,yb+.12,z),(1.35,yb+.5,z),(1.5,-.7,z),(1.9,-.35,z),(W-.35,-.35,z),(W-.35,-D+1,z)],.24,mat='lagcloth',name='SM_SteamMain'); m=MB(5)
    for y in np.arange(yb+.9,-1.0,.75): m.lathe([(.242,-.014),(.256,-.009),(.256,.009),(.242,.014)],30,'lagband',(1.42,y,z),(pi/2,0,0),cap=(0,0))
    m.box((.001,.001,.001),(0,0,z)); r.at(m.mesh('SM_SteamMainBands'),0,0); X,Y=r.g(228,492); tubcart(r,X-.1,Y+.2,1.05); coalheap(r,X-.10,Y+.2,.36,.30,.16,150,2,.05,.90); coalheap(r,*r.g(365,515),.62,.38,.24,330,3,.05); coalheap(r,*r.g(610,395),.5,.5,.10,90,4,.035); coalheap(r,*r.g(490,455),.4,.3,.08,70,5,.03); X,Y=r.g(45,475); r.at('Shovel',max(.18,X),Y,1.2,0)
    [r.cond([(x,yb+dy,0),(x,yb+dy,1.3+.0)],.05,mat='pipe') for x,dy in((3.95,-1.35),(3.95,1.45))]; px_=O('F',785,340)[0]; m=MB(6); m.box((1.5,.8,.25),(0,0,.12),'extconcrete',b=.02); m.push((0,0,.52),(0,pi/2,0)); m.lathe([(.12,-.55),(.22,-.5),(.24,-.1),(.24,.2),(.14,.26),(.14,.34),(.27,.36),(.27,.55),(.1,.6)],32,'greased'); m.pop(); m.tube([(.45,0,.7),(.45,0,1.9),(.45,.35,1.9)],.05,'pipe',16,4); m.tube([(-.4,0,.6),(-.4,.2,2.5),(.9,.3,2.5),(.9,.3,1.2)],.035,'pipe',14,2); r.at(m.mesh('SM_FeedPump'),px_,-.65); X,Y=r.g(793,160,H-.3); r.at('PendantTin',W*.55,-D*.32,0,H+1.0); o=r.lamp(W*.55,-D*.32,H+.05,900,(1,.94,.82),kind='SPOT',spot_size=2.6,spot_blend=.6); o=r.lamp(5.2,-D+3.6,H+.6,260,(.86,.92,1.),kind='SPOT',spot_size=2.5,spot_blend=.8); r.lamp(3.6,base[1]-.2,.9,1.5,(1,.42,.12)); [r.cond([(W-.12-.1*k,-D+1,H-.6-.2*k),(W-.12-.1*k,-1,H-.6-.2*k)],.045,mat='pipe') for k in range(3)]; [r.cond([(W-.1,-y,0),(W-.1,-y,H)],.05,mat='pipe') for y in(2.5,4.2,6.)]; m=MB(2); m.box((2.2,.05,2.8),(0,.40,1.3),'soot',b=0); r.at(m.mesh('SM_DoorBacking67'),u,0); r.fill(14); return r
@view(68)
def genroom():
    r=RV(68,'genroom',[(525,318,0,0,0),(728,320,'W',0,0),(525,250,0,0,1.35),(728,250,'W',0,1.35),(525,157,0,0,'H'),(728,157,'W',0,'H'),(0,225,0,'?',1.35),(880,440,'W','?',0)],'z_north',fix=dict(W=6.4,H=3.6,f=1000.0,yaw=0.276,pitch=-0.03,cx=3.6,cy=-17.6,cz=1.75),skip='LRBFZ',D=11); W,D,H=r.W,r.D,r.H; O=r.on; w=[sorted((O('L',x0,130)[0],O('L',x1,130)[0])) for x0,x1 in((6,282),(320,432))]; w=[(a,min(b,D-.2)) for a,b in w]; z0,z1=1.95,3.2; d0,d1=O('F',600,300)[0],O('F',698,300)[0]
    shedroom(r,W,D,H,'z_north',1.7,1.35,opsL=[(a,b,z0,z1) for a,b in w],opsF=[(d0,d1,0,2.35)],bays=6); wins_(r,'L',[((a+b)/2,b-a) for a,b in w],z1-z0,(z0+z1)/2,7,3,bars=False); [r.at(doorleaf((d1-d0)/2,2.35,'steeldoorold'),x,.05,0,s=(sg,1,1)) for x,sg in((d0,1),(d1,-1))]; r.wl('F',(d0+d1)/2,doorframe(d1-d0,2.35,'steeldoorold')); m=MB(2); m.box((d1-d0+.6,.05,2.8),(0,.40,1.3),'soot',b=0); r.at(m.mesh('SM_DoorBacking68'),(d0+d1)/2,0); dolly(r,.9); base=r.g(1205-962,515); f=r.g(1412-962,430); y0=(base[1]+f[1])/2+.4; dy=3.3
    for k in range(3):
        y=y0+k*dy; 
        if y>-.7: break
        x=1.95; m=MB(3); m.box((3.35,1.45,.42),(0,0,.21),'extconcrete',b=.025); r.at(m.mesh('SM_GenPlinth'),1.75,y,0); r.at('GenSet',1.72,y,0,.42,0,s=.88); ex=(.78,y+.10); r.cond([(*ex,1.95),(*ex,H+.2)] if k==0 else [(*ex,1.95),(*ex,H-.35),(.55,ex[1],H-.35),(.1,ex[1],H-.35)],.12,mat='soot'); m=MB(9); [m.lathe([(.125+rr(m,0,.012),z),(.137,z+.02),(.125,z+.04)],24,'ragwrap' if 'ragwrap' in M else 'linen',cap=(0,0)) for z in np.arange(0,.5,.03)]; r.at(m.mesh('SM_ExhaustLagging'),*ex,k,2.3)
    ys=[O('R',x,300)[0] for x in(905,765,725)]; [r.at('SwitchCab',W-.02,-y,pi/2,0,s=(1.1,1.1,1.12)) for y in(ys[0],ys[0]-1.12,ys[0]-3.0,ys[0]-4.12) if y>.6]; X,Y=r.g(890,470); bench68(r,W-.48,max(Y,-D+1.1),pi/2,1.9,'cartwood','genset'); r.at('ToolChest',W-.5,max(Y,-D+1.1)+.2,pi/2,.18); X,Y=r.g(1345-962,480); m=MB(4); m.box((.75,.5,.012),(0,0,.008),'greased',b=.002); [m.box((.75,.012,.07),(0,s*.25,.04),'greased',b=.004) for s in(-1,1)]; [m.box((.012,.5,.07),(s*.375,0,.04),'greased',b=.004) for s in(-1,1)]; r.at(m.mesh('SM_OilTray'),X,Y,-.12); r.at('RagHung' if 0 else 'SackFold',X,Y,.6,.01,s=.55); r.at(mark('K16a',1.3,.9,True),X+.2,Y+.1,.3,.004)
    for x,y in((1335,570),(1430,653),(1478,687)): X,Y=r.g(x-962,y-541,H-.35); r.at('TubeHung',W*.5,Y,.0,H+.3); o=r.lamp(W*.5,Y,H-.15,150,(1,.95,.84),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.12)
    [r.cond([(W-.06-.0*k,-1,H-.25-.09*k),(W-.06,-D+3,H-.25-.09*k),(W-.06,-D+3-.09*k,1.9)],.018,mat='pipe') for k in range(4)]; r.fill(8,(.95,.95,1)); return r
@view(69)
def refuse():
    r=RV(69,'refuse',[(405,305,0,0,0),(862,305,'W',0,0),(405,128,0,0,'H'),(862,128,'W',0,'H'),(957,388,'W','?',0),(560,147,'?',0,2.55)],'z_block',fix=dict(W=7.6,H=3.4,f=1190.0,yaw=0.247,pitch=-0.094,cx=4.05,cy=-11.2,cz=1.66),skip='LRBFZ',D=9); W,D,H=r.W,r.D,r.H; O=r.on; d0,d1=O('F',562,250)[0],O('F',745,250)[0]; shedroom(r,W,D,H,'z_refuse',1.7,-5,opsF=[(d0,d1,0,2.6)],bays=4); yardback(r,'F',(d0+d1)/2,e=160); w=(d1-d0)/2; r.at('YardGate',d0,-.05,.0-.05,.02,0,s=(w/2.2,-1,2.55/3.15)); r.at('YardGate',d1,-.10,pi+1.1,.02,0,s=(w/2.2,1,2.55/3.15))
    for x,y,s in((320,470,1.),(420,365,.95),(475,328,.9)): X,Y=r.g(x,y); r.at('SlopeSkip',max(.75,min(1.3,X-1.)) if 0 else .10,Y+1.,-pi/2,0,int(y)%2,s=(s,1.05,1.05))
    for x,y,s in((895,530,1.),(822,385,.95),(790,330,.9)): Y=r.g(x,y)[1]; r.at('SlopeSkip',W-.10,min(Y+.9,-1.2),pi/2,0,int(y)%2,s=(s,1.0,1.))
    m=MB(4); m.lathe([(.30,0),(.37,.42),(.39,.44),(.375,.445),(.355,.42),(.29,.02),(.001,.02)],48,'zinccrush',cap=(1,0),dent=.02); r.at(m.mesh('SM_BuckledTub'),*r.g(100,525),.3); X,Y=r.g(320,435); r.at('SackFold' if 0 else 'SackGrain',X,Y,.8,-.02,2,s=(1.35,1.1,.55)); 
    r.at('BarrowCart',*r.g(520,316),2.2,0,0,s=1.); m=MB(5); m.lathe([(.36,0),(.42,.32),(.43,.33),(.41,.33),(.35,.02),(.001,.02)],40,'skiprust',cap=(1,0)); [r.at(m.mesh('SM_SmallTub'),*r.g(x,y),i,0,s=s) for i,(x,y,s) in enumerate(((827,408,.9),(793,334,.85)))]; r.at('Bucket',*r.g(770,310),0,s=1.3); m=MB(6)
    for cx,cy,n in((230,480,170),(395,425,130),(190,530,60)):
        x0,y0=r.g(cx,cy)
        for _ in range(n): x,y=x0+m.r.gauss(0,.28),y0+m.r.gauss(0,.18); a=m.r.uniform(0,3.14); L=m.r.uniform(.08,.24); m.tube([r.w(x,y,.006+m.r.random()*.02),r.w(x+L/2*math.cos(a),y+L/2*math.sin(a),.012+m.r.random()*.03),r.w(x+L*math.cos(a+.2),y+L*math.sin(a+.2),.006)],.0022,'strawtick',4,2)
    put(m.mesh('SM_StrawLitter'),c=r.c); c=(d0+d1)/2+.4; slushpatch(r,[(c-1.5,-D+1.5),(c+1.0,-D+1.5),(c+.7,-.02),(c-.7,-.02)],.010,3,'slushdark',.58); X=O('F',660,120)[0]; r.at('CageLamp',X,-.25,0,2.98,1); r.lamp(X,-.35,2.6,70,(1,.75,.45)); r.cond([('F',X,3.0),('F',.9,3.0),('F',.9,1.4)],.014); o=r.lamp(c,-.2,1.6,190,(.55,.70,1),kind='AREA',shape='RECTANGLE',size=1.1,size_y=2.2); o.rotation_euler=(-pi/2+.35,0,r.a); r.fill(26,(.80,.88,1)); return r
M['z_refuse']=('@peel',2,dict(M['z_block'][2],a='77746e',b='77746e',ln=-5,peel=.05,damp=1.3))

def longhouse(r,a,b,w,H,ridge=1.5,step=2.5,mt='z_ext',ww=.8,wh=.9,z0=1.45,chim=2,door=None,name='Wing',ends=True,over=.45,far_=True):
    """long gabled block seen from far: walls with real openings, dark glass, sheet roof with broken snow, ridge cap, chimneys"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); an=math.atan2(*(b-a)[::-1]); c=(a+b)/2; m=MB(int(abs(a[0]*3+b[1]*7))%97+3); m.push((*r.w(*c)[:2],0),(0,0,r.a+an)); n=max(1,int((L-1.2)/step))
    for s in(-1,1):
        X=[-L/2+(i+.5)*L/n for i in range(n)] if step<L else []; e=[-L/2]
        for x in X: e+=[x-ww/2,x+ww/2]
        e.append(L/2); y=s*w/2; q=lambda x0,x1,z,z1:m.box((x1-x0,.3,z1-z),((x0+x1)/2,y-s*.15,(z+z1)/2),mt,b=0); q(-L/2,L/2,-.3,z0); q(-L/2,L/2,z0+wh,H); [q(e[i],e[i+1],z0,z0+wh) for i in range(0,len(e),2)]
        for x in X: m.box((ww,.03,wh),(x,y-s*.2,z0+wh/2),'panedark',b=0); m.box((.05,.05,wh),(x,y-s*.17,z0+wh/2),'eavewood',b=0); m.box((ww,.05,.05),(x,y-s*.17,z0+wh*.55),'eavewood',b=0); m.box((ww+.2,.22,.07),(x,y+s*.03,z0-.04),'extconcrete',b=0); m.box((ww+.2,.20,.05),(x,y+s*.03,z0+.02),'snowcap',b=0)
    for s in(-1,1):
        x=s*(L/2-.15)
        if door and s==door[0]: d,h=door[1:]; [m.box((.3,(w-d)/2,H+.3),(x,k*(w+d)/4,H/2-.15),mt,b=0) for k in(-1,1)]; m.box((.3,d,H-h),(x,0,(H+h)/2),mt,b=0); [m.box((.06,d/2-.03,h),(x,k*d/4,h/2),'gatesteel',b=.004) for k in(-1,1)]; m.box((.5,d+.5,.3),(x,0,h+.15),'extconcrete',b=.02)
        else: m.box((.3,w,H+.3),(x,0,H/2-.15),mt,b=0)
        m.raw([(s*L/2,-w/2,H),(s*L/2,w/2,H),(s*L/2,0,H+ridge)],[(0,1,2)[::s]],mt,uv=[(0,0),(w/2,0),(w/4,ridge/2)])
    W2=w/2+over; L2=L/2+over; sl=ridge/(w/2); zr=lambda y:H+ridge-abs(y)*sl+.10; nx=int(L/.3)
    m.grid(lambda u,v:((2*u-1)*L2,(2*v-1)*W2,zr((2*v-1)*W2)+.02*math.sin(u*nx*pi)),nx,14,'roofsheet'); m.box((2*L2,.35,.05),(0,0,H+ridge+.10),'roofsheet',b=.01); [m.box((2*L2,.04,.18),(0,k*W2,zr(W2)-.08),'eavewood',b=0) for k in(-1,1)]
    m.grid(lambda u,v:(lambda x,y:(x,y,zr(y)-.060+.12*(float(nz(x*.8+c[0],y*.5+c[1],.8,6,3,.62))+.10)*(.75+.3*float(nz(x*3.1,y*.25,1,2,8)))))((2*u-1)*L2,(2*v-1)*W2),int(L/.22),46,'snowcap')
    for k in range(chim): x=-L/2+L*(k+.6)/chim; m.box((.7,.7,1.9),(x,.5,H+ridge+.2),'extconcrete',b=.02); m.box((.9,.9,.12),(x,.5,H+ridge+1.2),'extconcrete',b=.01); m.box((.8,.8,.07),(x,.5,H+ridge+1.29),'snowcap',b=.02)
    m.pop(); return put(m.mesh('SM_'+name),c=r.c)
KIND['@hill84']=lambda m:m_hill(m,500,3200); DEF('hill84','@hill84',1)
def ridge84(r,i,Y0,Y1,dr,rows,n,sc):
    """distant ridge for the overview. crest follows the picture's skyline, slope falls toward the camera, bare trees stand on it"""
    X=np.linspace(r.ax(rows[0][0]*.7975,Y1),r.ax(rows[-1][0]*.7975,Y1),260); R=np.random.RandomState(i+9); u=np.interp(X,[r.ax(q[0]*.7975,Y1) for q in rows],[r.az(q[1]*.7975,Y1,q[0]*.7975) for q in rows]); T=np.linspace(0,1,44); XX,TT=np.meshgrid(X,T); YY=Y0+(Y1-Y0)*TT; hh=np.tile(u,(44,1)); pr=np.sin(TT*pi/2)**1.2; Z=(hh*pr if not dr else hh-dr*(1-pr))+(Y1-Y0)*.09*(1-TT)*TT*4*(nz(XX*300/Y1,YY*2*300/Y1,.03,5,i+2)-.5)*2+1.1*(nz(XX,YY,.16,4,i+3)-.5)-.4*(1-TT)
    V=[r.w(*q) for q in zip(XX.ravel(),YY.ravel(),Z.ravel())]; F=[(a*260+b,a*260+b+1,a*260+b+261,a*260+b+260) for a in range(43) for b in range(259)]; me=bpy.data.meshes.new(f'SM_Ridge84_{i}'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(material('hill84')); put(me,c=r.c)
    for _ in range(n): a,b=int(43*R.rand()**.7),R.randint(260); k=a*260+b; r.at('TreeBare',XX[a,b],YY[a,b],R.uniform(0,6),Z[a,b]-.1,R.randint(5),s=sc*R.uniform(.7,1.3))
@view(84)
def overview():
    C=(31.44,-319.6); r=Out(84,'overview',-771,208.97,.018,2753.,sky=.72); w=lambda x,y:(x-C[0],y-C[1]); R=random.Random(5)
    paths=[([w(-61,-58),w(-61,0),w(-61,60)],1.6,.8),([w(-61,-59),w(0,-58),w(25,-54)],1.8,.8),([w(25,-54),w(21,-20),w(22,30),w(20,60)],2.0,.8),([w(31,-150),w(31,-90),w(31,-64),w(25,-45),w(24,-20)],3.0,1.),([w(31,-84),w(60,-80),w(130,-76),w(220,-66)],2.4,1.),([w(24,-30),w(60,-31),w(112,-33),w(116,0),w(117,58)],2.4,.9),([w(-10,-60),w(-20,-40),w(-30,-32)],1.0,.6)]
    for t in(90,150,210,270,30): c_,s_=math.cos(math.radians(t)),math.sin(math.radians(t)); paths.append(([w(15*c_,15*s_),w(35*c_,35*s_),w(56*c_,56*s_)],.9,.7))
    L=Land(.44,21,paths=paths,bare=[(*w(72,-24),27,11,.8),(*w(68,38),28,14,.55),(*w(0,0),50,46,.16),(*w(-40,-85),40,9,.45)],rough=.35); L.mesh(r,-330,360,120,392,name='SM_CompoundGround',near=.3,k=.0016)
    for t in(60,120,180,240,300):
        q=math.radians(t); u=lambda d,k=0.,o=0.:w(25*math.cos(q)*min(1,d/25)+max(0,d-25)*math.cos(q+k),25*math.sin(q)*min(1,d/25)+max(0,d-25)*math.sin(q+k)); longhouse(r,u(12),u(27),5.4,3.3,1.2,3.,name='WingStem',chim=0)
        for k in(-1,1): longhouse(r,u(26.,k*.3642),u(52.,k*.3642),9.8,3.3,1.5,2.5,name='WingGallery',chim=2)
    m=MB(7); m.push((*w(0,0),0)); V=[(14.6*math.cos(k*pi/4+pi/8),14.6*math.sin(k*pi/4+pi/8)) for k in range(8)]; [m.raw([(*V[k],-.3),(*V[(k+1)%8],-.3),(*V[(k+1)%8],4.6),(*V[k],4.6)],[(0,1,2,3)],'z_ext',uv=[(0,0),(5.6,0),(5.6,2.4),(0,2.4)]) for k in range(8)]
    for lift,mt,n in((0,'roofsheet',10),(1,'snowcap',46)): m.grid(lambda a,b,lift=lift:(lambda t:(lambda rr_:(rr_*math.cos(t),rr_*math.sin(t),7.2-2.6*b+.06+(lift and -.072+.16*float(nz(rr_*math.cos(t),rr_*math.sin(t),.6,5,9,.66)))))((15.4*math.cos(pi/8)/math.cos((t-pi/8+pi/8)%(pi/4)-pi/8))*max(.002,b)))(a*2*pi),160,n,mt)
    m.lathe([(.7,7.0),(.7,7.7),(.9,7.8),(.001,8.2)],16,'extconcrete',cap=(0,0)); m.pop(); put(m.mesh('SM_HubExterior'),c=r.c); longhouse(r,w(13,0),w(27.5,0),6.4,3.5,1.1,2.4,name='LinkBuilding',chim=0)
    P,an=facade(r,w(27,-9),w(97,-9),11.2,19,3,ww=1.5,wh=1.55,z0=1.35,st=3.6,dep=20,doors=((29.5,2.2,2.7),),chim=0,pipes_=6,snow=False,roofh=.12,eave=.15,name='MainBuilding'); X,Y=w(62,1); m=MB(8); [m.box(z,p,'extconcrete',b=.02) for z,p in(((70.6,.35,.9),(X,Y-10.2,11.7)),((70.6,.35,.9),(X,Y+10.2,11.7)),((.35,20.6,.9),(X-35.2,Y,11.7)),((.35,20.6,.9),(X+35.2,Y,11.7)))]; [m.box((70.6,.4,.07),(X,Y+k,12.18),'snowcap',b=.02) for k in(-10.2,10.2)]
    for x,y,a,b,h in((-19,-3,3,3,2.6),(24,-2,4,3,2.8),(-8,2,1.4,1.4,2.4),(6,0,5,3,.8),(12,5,1.2,1.2,1.8)): m.box((a,b,h),(X+x,Y+y,11.4+h/2),'extconcrete',b=.03); m.box((a+.4,b+.4,.16),(X+x,Y+y,11.4+h+.08),'extconcrete',b=.02); m.box((a+.3,b+.3,.12),(X+x,Y+y,11.4+h+.2),'snowcap',b=.05)
    m.grid(lambda u,v:(X+(u-.5)*69.6,Y+(v-.5)*19.6,11.36+.22*(float(nz(u*40,v*14,.7,5,4,.66))-.42)),260,80,'snowcap'); put(m.mesh('SM_MainRoofParapets'),c=r.c); q=P(29.5,1.); m=MB(2); m.box((5.4,2.4,.25),(*q,3.2),'extconcrete',b=.02); m.box((5.2,2.2,.12),(*q,3.38),'snowcap',b=.04); [m.box((.4,.4,3.1),(q[0]+k*2.3,q[1]-.8,1.55),'extconcrete',b=.02) for k in(-1,1)]; m.box((6,3,.4),(*q,.2),'extconcrete',b=.03); put(m.mesh('SM_MainPorch'),c=r.c)
    for x in(52,71,90): longhouse(r,w(x,-57),w(x,-38),13.5,4.2,3.0,5.,name='ServiceShed_S',chim=1,door=(-1,3.6,3.),ww=1.3,z0=2.)
    longhouse(r,w(41.5,-55),w(41.5,-40),5.,2.6,.8,9.,name='FuelLeanTo',chim=0)
    for x in(70,85): longhouse(r,w(x,34),w(x,52),12,4.4,2.8,5.,name='ServiceShed_N',chim=0,door=(-1,3.4,2.9),ww=1.3,z0=2.2)
    K=[(-65,-64),(26.4,-64),(35.6,-64),(127,-64),(127,64),(31,64),(-65,64)]; [pwall(r,w(*K[i]),w(*K[j]),5.4,t=.5,wire=False) for i,j in((0,1),(2,3),(3,4),(4,5),(5,6),(6,0))]; gates(r,*[w(x,0)[0] for x in(27.4,34.6)],w(0,-64)[1],6.4,1)
    for i,(x,y) in enumerate(((-65,-64),(-65,2),(-65,64),(31,64),(127,64),(127,2),(127,-64))): r.at('TowerSquare',*w(x,y),0,0,0,s=1.75)
    for i,(x,y) in enumerate(((-52,-52),(-35,-54),(-15,-55),(10,-52),(38,-54),(36,-26),(38,-10),(112,-20),(114,-44),(100,-24),(40,24),(42,36),(60,34),(-22,-10))): r.cond([(*w(x,y),0),(*w(x,y),8.5)],.13,mat='eavewood',name='SM_LightPole'); m=MB(1); m.box((1.3,.12,.12),(0,0,8.1),'eavewood'); m.lathe([(.1,0),(.35,-.2),(.001,-.2)],12,'steelrust',(.6,0,8.0),cap=(0,0)); r.at(m.mesh('SM_LightPoleHead'),*w(x,y),i)
    r.at('CoalPile',*w(43,-61),0,0,0,s=1.6)
    for i,(Y0,Y1,dr,rows,n,k) in enumerate(((388,470,0,[(-150,30),(0,60),(110,90),(240,112),(330,104),(420,125),(560,134),(760,138),(900,146),(1350,148)],420,.8),(480,640,26,[(-150,-60),(180,-40),(300,20),(420,48),(520,72),(640,92),(800,100),(1000,108),(1350,104)],700,.95),(640,900,60,[(-150,-90),(420,-50),(500,-10),(560,16),(680,40),(820,54),(1000,70),(1150,80),(1350,76)],800,1.05),(900,1300,110,[(-150,-120),(480,-60),(540,-20),(600,-2),(660,8),(740,24),(800,12),(850,4),(930,10),(1010,24),(1110,40),(1200,50),(1350,56)],800,1.2),(1400,2400,200,[(-150,-120),(900,-20),(1010,26),(1120,29),(1190,24),(1350,34)],0,1))): ridge84(r,i,Y0,Y1,dr,rows,n,k)
    for _ in range(330):
        x,y=R.choice([(R.uniform(-150,-70),R.uniform(-60,110)),(R.uniform(131,230),R.uniform(-60,110)),(R.uniform(-90,180),R.uniform(68,120)),(R.uniform(-95,-20),R.uniform(-110,-84))]); r.at('TreeBare',*w(x,y),R.random()*6,-.2,R.randrange(5),s=R.uniform(.7,1.25))
    for k in range(520): i,j=k%40,k//40; r.at('Weeds',*w(-30+i*1.5+R.random()*.5,-104+j*2.),i,0,k%3,s=1.3)
    return r
import fin
