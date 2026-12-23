from p8 import *
import p8; _mn=p8._mn
DEF('cellblue','@worn',1,c='4d5a68',T='E01_BlueDoor',chip='77705f',wear=.36,rust=.28,rough=.38); DEF('redpaint','@worn',1,c='7d2a22',T='E07_Oxide',chip='3b2a22',wear=.45,rust=.3,rough=.4); DEF('ochre','@worn',1.2,c='9a7a3c',T='F01_Pine',wood=True,chip='4e3c24',wear=.45,rough=.55); DEF('hornmetal','@worn',.6,c='8f938e',T='E03_UtilityGrey',chip='5a4232',wear=.4,rust=.2,rough=.45); DEF('lagging','@worn',.6,c='7d7a70',T='G01_Rag',chip='5a4a38',wear=.4,rust=.2,rough=.75); DEF('coalm','@worn',.3,c='1d1c1b',T='E05_Steel',chip='4a4844',wear=.3,rough=.35)
def CellDoor2(v):
    """atlas cell door leaf .80 x 1.95: barred sight hatch in a bolted frame, food hatch, strap hinges. hinge at origin, corridor side -Y. flap, latch and bolt are separate"""
    m=MB(300+v); W,H,t=.80,1.95,.05; mt='cellblue'; cx=W/2; o=(v*.23+.1,v*.31); sx0,sx1,sz0,sz1=cx-.13,cx+.13,1.42,1.66; fx0,fx1,fz0,fz1=cx-.17,cx+.17,.84,.99
    def plate(x0,x1,z0,z1): x1-x0>1e-4 and z1-z0>1e-4 and m.box((x1-x0,t,z1-z0),((x0+x1)/2,0,(z0+z1)/2),mt,b=0,off=(o[0]+(x0+x1)/4,o[1]+(z0+z1)/4))
    plate(0,W,.01,fz0); plate(0,fx0,fz0,fz1); plate(fx1,W,fz0,fz1); plate(0,W,fz1,sz0); plate(0,sx0,sz0,sz1); plate(sx1,W,sz0,sz1); plate(0,W,sz1,H)
    for s in(-1,1):
        y=s*(t/2+.004)
        for a,b,c,d in((cx,sz0-.02,.34,.045),(cx,sz1+.02,.34,.045)): m.box((c,.009,d),(a,y,b),mt,b=.002)
        for x in(sx0-.02,sx1+.02): m.box((.045,.009,sz1-sz0),(x,y,(sz0+sz1)/2),mt,b=.002)
        [m.rivet((x,s*(t/2+.009),z),.0075,'y',mt,s) for x in(sx0-.02,cx,sx1+.02) for z in(sz0-.02,sz1+.02)]; [m.rivet((x,s*(t/2+.009),(sz0+sz1)/2),.0075,'y',mt,s) for x in(sx0-.02,sx1+.02)]
        for x,w in((.022,.044),(W-.022,.044)): m.box((w,.006,H-.02),(x,s*(t/2+.003),H/2+.005),mt,b=.002)
        for z in(.03,H-.022): m.box((W-.088,.006,.044),(cx,s*(t/2+.003),z),mt,b=.002)
    for k in range(6): m.cyl(.0085,sz1-sz0,(sx0+.022+k*.0432,-.004,(sz0+sz1)/2),mat='iron',seg=12)
    m.box((.26,.004,.24),(cx,t/2-.006,(sz0+sz1)/2),'black',b=0)
    m.box((.42,.07,.007),(cx,-t/2-.035,fz0-.014),mt,b=.002)
    for x in(fx0-.018,fx1+.018): m.box((.034,.014,fz1-fz0+.07),(x,-t/2-.005,(fz0+fz1)/2),mt,b=.002)
    for z_ in(fz0-.008,fz1+.018): m.box((.39,.014,.030),(cx,-t/2-.005,z_),mt,b=.002)
    z=1.10; m.box((.19,.009,.11),(W-.12,-t/2-.004,z),mt,b=.003); [m.rivet((W-.20+k*.155,-t/2-.009,z+e*.04),.006,'y',mt,-1) for k in(0,1) for e in(-1,1)]
    for x in(W-.19,W-.115,W-.04): m.box((.024,.034,.045),(x,-t/2-.022,z),'iron',b=.004)
    m.tube([(W-.075,-t/2,1.27),(W-.075,-t/2-.055,1.275),(W-.075,-t/2-.055,1.42),(W-.075,-t/2,1.425)],.009,mt if v%2 else 'steel',10,3); [m.box((.04,.007,.05),(W-.075,-t/2-.003,zz),mt,b=.002) for zz in(1.26,1.435)]
    for z in(.24,1.70):
        m.box((.17,.010,.085),(.075,-t/2-.010,z),mt,b=.003); m.cyl(.018,.13,(-.008,-t/2-.012,z),mat=mt,seg=16); [m.rivet((x,-t/2-.015,z+e*.022),.0075,'y','iron',-1) for x in(.05,.13) for e in(-1,1)]
    return m
def CellFrame2(v):
    m=MB(310+v); dm='cellblue'
    for s in(-1,1): m.box((.02,.215,1.98),(s*.41,0,.99),dm,b=.002); m.box((.085,.016,2.07),(s*.455,-.108,1.035),dm,b=.004); m.box((.018,.03,1.96),(s*.392,-.0,.98),dm,b=.002)
    m.box((.80,.215,.02),(0,0,1.97),dm,b=.002); m.box((.995,.016,.09),(0,-.108,2.025),dm,b=.004); m.box((.80,.215,.014),(0,0,.005),'steel',b=.004); m.box((.045,.045,.10),(.44,-.135,1.10),'iron',b=.004); return m
REG['CellDoor']=(CellDoor2,)+tuple(REG['CellDoor'][1:]); REG['CellDoorFrame']=(CellFrame2,)+tuple(REG['CellDoorFrame'][1:])
def flap2(v):
    m=MB(1200+v); mt='cellblue'; W,H=.37,.18; m.box((W,.010,H),(0,0,H/2),mt,b=.002); m.box((W-.03,.004,H-.03),(0,-.006,H/2),mt,b=.003); [ (m.cyl(.009,.07,(x,0,0),(0,pi/2,0),'iron',12),m.box((.06,.006,.05),(x,-.008,.03),'iron',b=.002)) for x in(-.12,.12)]; m.tube([(-.07,-.008,.115),(-.07,-.036,.115),(.07,-.036,.115),(.07,-.008,.115)],.0065,'steel',8,2); [m.rivet((x,-.008,H-.018),.005,'y',mt,-1) for x in(-.16,0,.16)]; return m
REG['CellDoorFlap']=(flap2,)+tuple(REG['CellDoorFlap'][1:])
def coalheap(m,W,D,z,n,seed,h=.10):
    r=random.Random(seed)
    for i in range(n):
        x,y=r.uniform(-1,1),r.uniform(-1,1)
        if x*x*.9+y*y*.9>1.25: continue
        s=r.uniform(.018,.038); zz=z+h*(1-(x*x+y*y)*.55)*r.uniform(.6,1); m.lathe([(.001,-s*.7),(s*r.uniform(.6,.9),-s*.45),(s,0),(s*r.uniform(.6,.8),s*.5),(.001,s*.65)],r.choice((5,6,7)),'coalm',(x*W/2,y*D/2,zz),(r.random()*3,r.random()*3,r.random()*6),cap=(0,0),dent=.25)
@prop(4)
def StoveDrum(v):
    """riveted drum stove, 1.0 m, faces +Y, hearth slab. v0 flue straight to 2.9 m, v1 elbow at 2.35 m into the wall behind, v2 short and wide with flue, v3 elbow sideways (-X)"""
    m=MB(2500+v); R=[.225,.235,.27,.225][v]; z0=.20; H=[.72,.70,.66,.72][v]; m.push((0,.02,0)); m.box((.86,.80,.07),(0,0,.035),'stone',b=.012); m.pop(); b=.07
    for a in np.arange(3)*2*pi/3+pi/2+.0: m.tube([(R*.75*math.cos(a),R*.75*math.sin(a),z0+.06),(R*1.0*math.cos(a),R*1.0*math.sin(a),z0-.02),(R*1.12*math.cos(a),R*1.12*math.sin(a),b)],lambda t:.030-.012*t,'soot',8,4)
    m.lathe([(R*.92,z0),(R*1.05,z0+.005),(R*1.05,z0+.045),(R,z0+.055),(R,z0+H*.36),(R+.007,z0+H*.365),(R+.007,z0+H*.40),(R,z0+H*.405),(R,z0+H-.05),(R*1.05,z0+H-.04),(R*1.09,z0+H-.01),(R*1.09,z0+H+.012),(R*1.03,z0+H+.022),(R*.45,z0+H+.035),(.001,z0+H+.037)],56,'soot',cap=(1,0),dent=.003)
    [m.rivet((R*math.sin(a),R*math.cos(a),z0+q*H),.006,'y','soot',1) for q in(.38,) for a in np.linspace(-1.2,1.2,11)]
    def door(w,h,z,holes):
        m.box((w,.03,h),(0,R+.004,z),'soot',b=.008); m.box((w+.05,.016,h+.05),(0,R-.008,z),'soot',b=.006); [m.cyl(.011,.05,(-w/2-.012,R+.004,z+e*h*.3),mat='iron',seg=10) for e in(-1,1)]; m.tube([(w/2-.03,R+.02,z),(w/2+.02,R+.045,z),(w/2+.02,R+.045,z-.06)],.007,'steel',8)
        for k in range(holes): m.lathe([(.011,0),(.001,.0005)],12,'black',(-w/2+w*(k+.75)/(holes+.5),R+.020,z-h*.25),(-pi/2,0,0),cap=(0,0))
    door(.24,.20,z0+H*.66,4); door(.20,.10,z0+H*.17,0); m.box((.12,.004,.035),(0,R+.021,z0+H*.17),'black',b=0); m.box((.09,.003,.012),(0,R+.021,z0+H*.60),'embr',b=0)
    f=.075; yb=-R*.45; top=z0+H+.03; W_=-.50   # wall behind at y=-.50
    if v in(0,2): P_=[(0,yb,top),(0,yb,2.92)]
    elif v==1: P_=[(0,yb,top),(0,yb,2.2),(0,yb-.03,2.31),(0,yb-.12,2.36),(0,W_,2.36)]
    else: P_=[(0,yb,top),(0,yb,2.3),(-.04,yb,2.40),(-.14,yb,2.44),(-1.6,yb,2.52)]
    m.tube(P_,f,'flue',24,6); 
    for z in(top+.03,1.55,2.1): m.lathe([(f,z),(f+.012,z+.006),(f+.012,z+.034),(f,z+.04)],28,'soot',(0,yb,0),cap=(0,0))
    if v in(0,2): m.lathe([(f+.09,2.885),(f+.09,2.893),(f,2.90)],28,'soot',(0,yb,0),cap=(0,0))
    if v==1: m.lathe([(f+.07,0),(f+.07,.01),(f,.02)],28,'soot',(0,W_,2.36),(-pi/2,0,0),cap=(0,0))
    return m
@prop(3)
def CoalPail(v):   # v0 bucket with coal, v1 bucket with a shovel in it, v2 square hod
    m=MB(2510+v)
    if v<2: m.lathe([(.125,0),(.13,.006),(.165,.33),(.172,.335),(.163,.332),(.127,.012),(.001,.012)],40,'galv' if v==0 else 'soot',cap=(1,0),dent=.012); m.tube([(-.168,0,.315),(-.15,.06,.40),(-.08,.09,.46),(0,.10,.475),(.08,.09,.46),(.15,.06,.40),(.168,0,.315)],.0045,'iron',8,4); coalheap(m,.26,.26,.24,110,v,.12)
    else:
        a,b,c,d,h=.17,.12,.22,.16,.40; V=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-c,-d,h),(c,-d,h),(c,d,h),(-c,d,h)]; m.raw(V,[(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],'soot',uv=[(p[0]+p[1]*.3,p[2]) for p in V]); m.raw([(x*.985,y*.985,z+.004) for x,y,z in V],[(0,1,2,3),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],'soot'); m.tube([(-c,-d,h),(c,-d,h),(c,d,h),(-c,d,h)],.007,'iron',8,1,True); m.tube([(-c,0,h),(-c*.8,0,h+.12),(0,0,h+.17),(c*.8,0,h+.12),(c,0,h)],.006,'iron',8,3); coalheap(m,.36,.26,.30,150,7,.12)
    if v==1: m.tube([(.0,.02,.25),(.06,.05,.50),(.075,.055,.56)],.011,'planks',8,1); m.box((.07,.018,.018),(.077,.057,.565),'planks',b=.004)
    return m
@prop(1)
def CoalBox(v):   # sheet iron box .62 x .42 x .40, open, heaped
    m=MB(2520); W,D,H=.60,.40,.38
    for s in(-1,1): m.box((W,.006,H),(0,s*D/2,H/2+.03),'soot',b=0); m.box((.006,D,H),(s*W/2,0,H/2+.03),'soot',b=0); m.box((W+.02,.018,.03),(0,s*D/2,H+.02),'iron',b=.003); m.box((.018,D+.02,.03),(s*W/2,0,H+.02),'iron',b=.003); [m.box((.035,.012,H),(sx*(W/2-.01),s*(D/2+.003),H/2+.03),'iron',b=.002) for sx in(-1,1)]
    m.box((W,D,.01),(0,0,.03),'soot',b=0); coalheap(m,.52,.34,.32,240,3,.13); return m
@prop(1)
def ShovelLean(v):   # square mouth shovel 1.05 m leaning, wall at y=0
    m=MB(2525); a=(0,.26,.30); b=(0,.02,1.08); m.tube([a,b],.0165,'planks',12,3); m.push((0,.31,.15),(.30,0,0)); m.grid(lambda u,q:((u-.5)*.24*(1-.06*q),-.028*(2*u-1)**2*(.4+q*.6),(q-.5)*.31),12,8,'steel',two=.004); m.grid(lambda u,q:((.5-u)*.24*(1-.06*q),-.028*(2*u-1)**2*(.4+q*.6)+.003,(q-.5)*.31),12,8,'steel'); m.pop(); m.tube([(0,.275,.25),(0,.24,.37)],.021,'steel',12,1); return m
@prop(2)
def GuardTable(v):   # duty table .95 x .60 x .79 with a drawer. v1 1.15 with modesty board
    m=MB(2530+v); W,D=[(.95,.60),(1.2,.65)][v]; mt=['cardwood','darkplank'][v]; boards(m,W,D,.765,.032,4,mt); leg4(m,W,D,.75,.055,'darkplank',.045); [m.plank(W-.14,.115,.022,(0,s*(D/2-.05),.69),(pi/2,0,0),mt,seg=5) for s in(-1,1)]; [m.plank(D-.14,.115,.022,(s*(W/2-.05),0,.69),(pi/2,0,pi/2),mt,seg=4) for s in(-1,1)]; m.box((.36,.015,.085),(0,-D/2+.035,.69),mt,b=.005); m.lathe([(.008,0),(.007,.012),(.014,.022),(.001,.028)],14,'steel',(0,-D/2+.026,.69),(pi/2,0,0)); [m.plank(D-.12,.04,.022,(s*(W/2-.055),0,.16),(pi/2,0,pi/2),'darkplank',seg=3) for s in(-1,1)]; m.plank(W-.14,.04,.022,(0,0,.17),(pi/2,0,0),'darkplank',seg=4)
    if v: m.plank(W-.14,.42,.02,(0,D/2-.05,.48),(pi/2,0,0),mt,seg=5)
    return m
@prop(2)
def StoolSq(v):   # square stool .46
    m=MB(2535+v); [m.plank(.34,.105,.03,(0,(k-1)*.108,.455),mat='greyplank' if v==0 else 'cardwood',seg=4) for k in range(3)]; [m.tube([(sx*.12,sy*.12,.44),(sx*.155,sy*.155,0)],.021,'greyplank' if v==0 else 'cardwood',4,1) for sx in(-1,1) for sy in(-1,1)]; [m.plank(.27,.045,.02,(0,s*.137,z),(pi/2,0,0),'greyplank',seg=3) for s in(-1,1) for z in(.39,.16)]; [m.plank(.27,.045,.02,(s*.137,0,z),(pi/2,0,pi/2),'greyplank',seg=3) for s in(-1,1) for z in(.39,.20)]; return m
@prop(2)
def Intercom(v):   # square loudspeaker box, round perforated grille, wall y=0. v1 slatted
    m=MB(2540+v); W=.30; mt=['hornmetal','gasket'][v]; m.box((W,.15,W),(0,.075,0),mt,b=.014); m.box((W-.03,.012,W-.03),(0,.153,0),mt,b=.006); m.lathe([(.118,0),(.122,.006),(.112,.010),(.106,.004)],44,mt,(0,.158,0),(-pi/2,0,0)); m.lathe([(.106,.001),(.001,.0015)],40,'black',(0,.159,0),(-pi/2,0,0),cap=(0,0))
    if v==0:
        for i in range(-5,6):
            for j in range(-5,6):
                x,z=i*.0185+(j%2)*.009,j*.0165
                if math.hypot(x,z)<.10: m.lathe([(.0083,0),(.0083,.0025),(.0052,.0028)],8,mt,(x,.159,z),(-pi/2,0,0),cap=(0,0))
    else: [m.tube([(R*math.cos(t),.162,R*math.sin(t)) for t in np.linspace(0,2*pi,33)[:-1]],.0028,mt,6,1,True) for R in(.025,.05,.075,.098)]; [m.box((.20,.004,.005),(0,.162,0),mt,(0,a,0),b=0) for a in np.arange(4)*pi/4]
    [m.rivet((sx*.12,.158,sz*.12),.007,'y','steel',1) for sx in(-1,1) for sz in(-1,1)]; return m
@prop(1)
def HornSpeaker(v):   # re-entrant horn on a bracket, wall y=0, aims +Y and slightly to -X
    m=MB(2545); m.box((.16,.13,.26),(0,.075,.03),'hornmetal',b=.012); m.box((.05,.10,.05),(-.06,.17,.10),'iron',b=.005); m.push((-.08,.18,.12),(-pi/2+.05,0,.75)); m.lathe([(.032,-.10),(.035,-.02),(.040,.02),(.055,.09),(.085,.16),(.135,.225),(.140,.23),(.133,.228),(.080,.16),(.050,.09),(.03,.02),(.001,.02)],44,'hornmetal',cap=(1,0)); m.lathe([(.001,.10),(.02,.10),(.028,.06),(.028,.02)][::-1],24,'hornmetal',cap=(0,0)); m.pop(); m.tube([(.0,.06,-.10),(.01,.05,-.22),(-.02,.05,-.32),(.015,.03,-.38),(.02,.01,-.30)],.006,'bakelite',8,4); return m
@prop(1)
def StrawRoll(v):   # rolled reed mat 1.75 m, three rope ties, origin at foot, stands along Z
    m=MB(2550); R,L=.17,1.75
    m.grid(lambda u,q:((R+.006*math.sin(u*2*pi*46)+.008*_mn.noise(Vector((u*9,q*5,1))))*(1-.06*sum(math.exp(-((q-c)*22)**2) for c in(.2,.52,.82)))*math.cos(2*pi*u),(R+.006*math.sin(u*2*pi*46))*(1-.06*sum(math.exp(-((q-c)*22)**2) for c in(.2,.52,.82)))*math.sin(2*pi*u),L*q+.02*_mn.noise(Vector((u*30,q>.5,2)))*(q<.02 or q>.98)),276,40,'reed',uv=lambda u,q,p:(u*4,q*5)); [m.raw([(0,0,z)]+[(R*.97*math.cos(t),R*.97*math.sin(t),z) for t in np.linspace(0,2*pi,41)[:-1]],[(0,1+k,1+(k+1)%40) if z>1 else (0,1+(k+1)%40,1+k) for k in range(40)],'reed') for z in(.02,L-.02)]
    r=random.Random(3)
    for e in(0,L):
        for i in range(260): a=r.random()*6.283; q=R*math.sqrt(r.random()); d=r.uniform(.02,.09)*(1 if e else -1); m.rod((q*math.cos(a),q*math.sin(a),e),(q*1.05*math.cos(a)+r.uniform(-.02,.02),q*1.05*math.sin(a)+r.uniform(-.02,.02),e+d),.0016,'reed',4)
    for c in(.2,.52,.82):
        [m.tube([((R*.965+.006)*math.cos(t),(R*.965+.006)*math.sin(t),L*c+dz) for t in np.linspace(0,2*pi,33)[:-1]],.007,'strawtick',8,1,True) for dz in(-.008,.008)]; m.tube([(R+.01,0,L*c),(R+.04,.03,L*c+.04),(R+.02,.07,L*c+.02),(R+.01,.0,L*c)],.006,'strawtick',8); m.tube([(R+.01,0,L*c),(R+.02,-.05,L*c-.06),(R+.005,-.07,L*c-.15)],.006,'strawtick',8)
    return m
DEF('reed','@worn',.4,c='94815c',T='G02_Sacking',chip='5d4c30',wear=.3,rough=.85)
@prop(1)
def ValveRag(v):   # wheel valve wrapped in rag on a 48 mm pipe stub, pipe along X at y=.16, wall y=0
    m=MB(2555); m.tube([(-.55,.16,0),(.30,.16,0)],.030,'pipe',18,1); m.lathe([(.05,-.05),(.058,-.03),(.058,.03),(.05,.05)],20,'pipe',(-.10,.16,0),(0,pi/2,0)); m.lathe([(.040,0),(.045,.08),(.030,.12),(.018,.13),(.012,.20)],20,'pipe',(0,.16,0)); m.tube([(.10*math.cos(t),.16+.10*math.sin(t),.21) for t in np.linspace(0,2*pi,33)[:-1]],.011,'iron',10,1,True); [m.tube([(0,.16,.205),(.10*math.cos(a),.16+.10*math.sin(a),.21)],.008,'iron',8,1) for a in np.arange(5)*2*pi/5]; m.lathe([(.022,.19),(.022,.22),(.001,.225)],14,'iron',(0,.16,0),cap=(0,0))
    m.grid(lambda u,q:((q-.5)*.16+.01*math.sin(u*20),.16+(.062+.014*_mn.noise(Vector((math.cos(6.28*u)*2,math.sin(6.28*u)*2,q*4))))*math.cos(6.283*u),(.062+.018*_mn.noise(Vector((math.cos(6.28*u)*2,math.sin(6.28*u)*2,q*4+3))))*math.sin(6.283*u)),40,14,'linen'); m.grid(lambda u,q:((u-.5)*.09*(1+.5*q)+.01*math.sin(q*8),.215+.01*math.sin(u*9),-.03-.20*q*(1+.15*math.sin(u*11))),14,12,'linen'); m.grid(lambda u,q:((.5-u)*.09*(1+.5*q)+.01*math.sin(q*8),.212+.01*math.sin(u*9),-.03-.20*q*(1+.15*math.sin(u*11))),14,12,'linen'); return m
@prop(2)
def PailRed(v):   # fire pail. v1 conical on a hook
    m=MB(2560+v)
    if v==0: m.lathe([(.12,0),(.125,.006),(.175,.33),(.183,.336),(.172,.333),(.122,.012),(.001,.012)],44,'redpaint',cap=(1,0),dent=.008); m.tube([(-.178,0,.31),(-.185,.06,.25),(-.12,.17,.20),(0,.20,.185),(.12,.17,.20),(.185,.06,.25),(.178,0,.31)],.0045,'iron',8,4); m.lathe([(.158,.27),(.001,.27)],40,'water',cap=(0,0))
    else: m.lathe([(.004,-.34),(.02,-.33),(.14,0),(.147,.004),(.138,.002),(.02,-.32),(.001,-.32)],36,'redpaint',(0,.15,0),cap=(1,0)); m.tube([(-.14,.15,-.01),(-.09,.13,.10),(0,.10,.14),(.09,.13,.10),(.14,.15,-.01)],.004,'iron',8,3); m.tube([(0,.0,.16),(0,.07,.15),(0,.10,.13),(0,.10,.16)],.007,'iron',8)
    return m
@prop(3)
def CrateArmy(v):   # boarded crate with battens. v0 .60 x .42 x .46, v1 open with sack .85 x .60 x .66, v2 long 1.9 x .6 x .62 chest with hasps
    m=MB(2570+v); W,D,H=[(.60,.42,.46),(.86,.60,.66),(1.9,.60,.62)][v]; mt=['planks','greyplank','planks'][v]; n=[4,5,4][v]
    for s in(-1,1): [m.plank(W,H/n-.004,.02,(0,s*D/2,(k+.5)*H/n+.02),(pi/2,0,0),mt,seg=6) for k in range(n)]; [m.plank(D,H/n-.004,.02,(s*W/2,0,(k+.5)*H/n+.02),(pi/2,0,pi/2),mt,seg=4) for k in range(n)]; [m.plank(H+.01,.075,.02,(sx*(W/2-.05),s*(D/2+.019),H/2+.02),(pi/2,pi/2,0),mt,seg=3) for sx in((-1,1) if v<2 else (-1,-.33,.33,1))]
    for s in(-1,1): m.plank(W-.1,.07,.018,(0,s*(D/2+.018),.06),(pi/2,0,0),mt,seg=5); m.box((W,.06,.03),(0,s*(D/2-.06),.01),mt,b=.003)
    if v!=1: k_=[3,4,4][v]; [m.plank(W+.05,(D+.05)/k_-.004,.022,(0,-(D+.05)/2+(k+.5)*(D+.05)/k_,H+.032),mat=mt,seg=8) for k in range(k_)]; [m.plank(D+.05,.07,.018,(x,0,H+.052),(0,0,pi/2),mt,seg=4) for x in((-W/2+.08,W/2-.08) if v==0 else (-W/2+.12,-.3,.3,W/2-.12))]
    else: m.grid(lambda u,q:((u-.5)*(W-.03),(q-.5)*(D-.03),H-.10+.12*math.exp(-((u-.6)*3)**2-((q-.5)*2.6)**2)+.035*_mn.noise(Vector((u*5,q*4,2)))),40,30,'burlap',uv=lambda u,q,p:(u*2,q*1.5))
    if v==2: [ (m.box((.05,.012,.12),(x,-D/2-.032,H-.05),'iron',b=.003),m.tube([(x-.05,-D/2-.03,H-.18),(x-.05,-D/2-.07,H-.19),(x+.05,-D/2-.07,H-.19),(x+.05,-D/2-.03,H-.18)],.006,'iron',8)) for x in(-.6,.6)]
    return m
@prop(1)
def TrunkYellow(v):   # ochre plywood stores chest .95 x .60 x .62, battened lid, rope grips
    m=MB(2580); W,D,H=.95,.60,.60; m.box((W,D,H),(0,0,H/2+.02),'ochre',b=.006); m.box((W+.03,D+.03,.05),(0,0,H+.035),'ochre',b=.006)
    for x in(-W/2+.10,0,W/2-.10): [m.box((.07,.016,H),(x,s*(D/2+.008),H/2+.02),'ochre',b=.003) for s in(-1,1)]; m.box((.07,D+.04,.016),(x,0,H+.067),'ochre',b=.003)
    for s in(-1,1): m.box((.018,.16,.05),(s*(W/2+.006),0,H*.72),'black',b=.004); [m.box((.012,.05,H),(s*(W/2+.004),e*(D/2-.03),H/2+.02),'ochre',b=.002) for e in(-1,1)]
    return m
