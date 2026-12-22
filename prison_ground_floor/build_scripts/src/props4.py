"""QA pass 1 : split interactive parts, story props, bedding states, blocking stand-ins"""
from props3 import *
@prop(2)
def CellDoorFlap(v):   # origin on the bottom hinge line, closed = upright. corridor side -Y. rotate +X to open outwards and down
    m=MB(1200+v); mt=['doorblue','doorsteel'][v]; W,H=.37,.18; m.box((W,.006,H),(0,0,H/2),mt,b=.0015); m.box((W-.04,.004,.02),(0,-.005,H-.03),mt,b=.001); m.box((W-.04,.004,.02),(0,-.005,.03),mt,b=.001)
    for x in(-.12,.12): m.cyl(.0075,.07,(x,0,0),(0,pi/2,0),'iron',12); m.box((.06,.004,.05),(x,-.005,.03),'iron',b=.001)
    m.tube([(-.04,-.004,.11),(-.04,-.03,.11),(.04,-.03,.11),(.04,-.004,.11)],.005,'steel',8,2); return m
@prop(1)
def CellDoorLatch(v):  # turn catch above the hatch, origin on its pivot
    m=MB(1210); m.lathe([(.012,0),(.012,.014),(.006,.018)],14,'steel',(0,0,0),(pi/2,0,0)); m.box((.016,.006,.055),(0,-.010,-.022),'steel',b=.002); m.box((.03,.012,.012),(0,-.016,-.046),'steel',b=.003); return m
@prop(4)
def CellDoorBolt(v):   # sliding bolt with drop handle, origin on bolt axis, slides along -X to open
    m=MB(1220+v); m.cyl(.0115,.34,(0,0,0),(0,pi/2,0),'steel',14); m.tube([(-.06,0,0),(-.06,-.03,-.004),(-.06,-.036,-.03),(-.06,-.036,-.075)],.008,'steel',10); m.box((.05,.007,.03),(-.065,-.006,-.055),'iron',b=.002); padlock(m,(-.085,-.023,-.075),['brass','iron','brass','steel'][v]); return m
# ---- bedding by schedule
@prop(2)
def MatRolled(v):
    m=MB(1230+v); q=[]; n=60
    def f(u,w): a=u*2*pi*2.6; R=.062+.024*a/(2*pi)*1.25; return ((w-.5)*.70+.012*math.sin(a+v),R*math.cos(a),max(.005,.128+R*math.sin(a)*(.93 if math.sin(a)<0 else 1)))
    m.grid(f,110,16,'mat',uv=lambda u,w,p:(u*1.8,w*.7)); m.grid(lambda u,w:(lambda p:(p[0],p[1]*.93,.128+(p[2]-.128)*.93))(f(1-u,w)),110,16,'mat',uv=lambda u,w,p:(u*1.8,w*.7))
    for x in(-.2,.2): m.tube([(x,.142*math.cos(t),max(.004,.128+.142*math.sin(t))) for t in np.linspace(0,2*pi,17)[:-1]],.005,'rag',8,1,True)
    return m
@prop(1)
def MatLifted(v):   # foot end (-X) folded back over itself so the pallet can dry
    m=MB(1240); L,W=1.86,.70
    def f(u,w,o):
        s=u*L; k=.52; R=.07
        if s>k+.2: x=s-L/2; z=.004
        elif s>k-.02: a=(k+.2-s)/.22*pi*.92; x=k+.2-L/2-R*math.sin(a)*1.6; z=.004+R*(1-math.cos(a))
        else: x=k+.2-L/2+(k-.02-s)*.98-.02; z=.004+2*R*.97-.05*min(1,(k-s)/k)
        e=min(1,min(w,1-w)*W/.03)**.5; return (x,(w-.5)*W,z+(.040*e+.004*math.sin(9*u*L+7*w) if o else 0))
    m.grid(lambda u,w:f(u,w,1),130,30,'mat',uv=lambda u,w,p:(u*L,w*W)); m.grid(lambda u,w:f(1-u,w,0),130,30,'mat',uv=lambda u,w,p:(u*L,w*W)); return m
def foldstack(v,w,d,n,t,mat,turn=0,skew=.0):
    m=MB(1250+v)
    for i in range(n):
        ph=m.r.uniform(0,6); m.push((m.r.uniform(-.01,.01)+skew*i,m.r.uniform(-.01,.01),i*t*.94),(0,0,m.r.uniform(-.025,.025)+skew*i))
        def f(a,b): a=a*2*pi; q=abs(math.cos(a))**.35*math.copysign(1,math.cos(a)); c=turn*(i==n-1)*max(0,(b-.72)/.28)*max(0,q); return ((b-.5)*w-.10*c,q*d/2-.10*c,t/2+math.copysign(abs(math.sin(a))**.6,math.sin(a))*t/2+.004*math.sin(12*b+ph)*q+.045*c)
        m.grid(f,40,24,mat,uv=lambda a,b,p:(b*w,a*d*2)); m.pop()
    return m
@prop(4)
def BlanketSet(v):   # 0 smooth fold  1 folded into thirds  2 turned corner  3 double fold for under the head
    return foldstack(v,*[(.62,.42,3,.030,'quilt',0,.0),(.70,.26,3,.038,'quilt',0,.004),(.64,.44,3,.030,'wool',1,.0),(.58,.40,5,.026,'quilt',0,.006)][v])
@prop(1)
def BlanketMended(v):   # A107 : dark blanket folded near the head, pale G03 repair with visible stitches
    m=foldstack(9,.64,.44,3,.031,'wool'); z=.0945; m.push((.12,-.03,z),(0,0,.12)); w,h=.19,.15
    m.grid(lambda a,b:((a-.5)*w+.003*math.sin(b*17),(b-.5)*h+.003*math.sin(a*19),.0012+.0022*(min(a,1-a,b,1-b)>.04)+.0012*math.sin(a*9)*math.sin(b*8)),20,16,'cottonpale',uv=lambda a,b,p:(a*w*2,b*h*2))
    for k in range(34):
        t=k/34*4; e=int(t); q=t-e-.5; x,y=[(q*w,-h/2),(w/2,q*h),(-q*w,h/2),(-w/2,-q*h)][e]; m.box((.011,.0022,.0016),(x,y,.004),'linen',(0,0,(pi/2 if e%2==0 else 0)+m.r.uniform(-.3,.3)),b=.0005)
    m.pop(); return m
@prop(1)
def BlanketHem(v):   # one stitched hem hanging over the pallet edge
    m=foldstack(5,.66,.46,3,.030,'quilt'); [m.box((.014,.003,.002),(-.31+k*.022,-.232,.052),'linen',(0,0,m.r.uniform(-.25,.25)),b=.0006) for k in range(29)]; return m
# ---- card game : every piece the camera or an actor touches is its own object
CK=['A','7','K','10','Q','3']
def card(m,x,y,z,a,k,r=(0,0)): m.push((x,y,z),(r[0],r[1],a)); m.box((.063,.09,.0005),(0,0,0),'white',b=0); atlasquad(m,'card_'+k,.062,(0,0,.0006),(-pi/2,0,0),h=.089); m.pop()
@prop(1)
def CardScatter(v): m=MB(1260); r=m.r; [card(m,r.uniform(-.13,.13),r.uniform(-.10,.10),.001+i*.0009,r.uniform(0,6),r.choice(CK)) for i in range(9)]; return m
@prop(1)
def CardDeck(v): m=MB(1261); [m.box((.063,.09,.0006),(0,0,.001+x*.0007),'white',(0,0,m.r.uniform(-.05,.05)),b=0) for x in range(16)]; card(m,0,0,.0125,.05,'back'); return m
@prop(1)
def CardSingle(v): m=MB(1262); card(m,0,0,.0006,0,'K'); return m
@prop(2)
def CardHand(v):   # v0 fanned upright for a hand socket (origin at the grip), v1 laid face down
    m=MB(1263+v)
    for j in range(5):
        q=(j-2)*.17
        if v: card(m,.05*math.sin(q)*2,0,.001+j*.0009,-q,'back')
        else: m.push((0,j*.0012,0),(0,q,0)); m.box((.063,.0005,.09),(0,0,.055),'white',b=0); atlasquad(m,'card_'+CK[j],.062,(0,-.0006,.055),h=.089); m.pop()
    return m
@prop(1)
def DrinkCup(v): m=MB(1265); m.lathe([(.03,0),(.034,.075),(.032,.075),(.028,.005),(.001,.005)],24,'glass',cap=(1,0)); m.lathe([(.029,.035),(.001,.035)][::-1],24,'food',cap=(0,0)); return m
@prop(1)
def LiquorBottle(v): m=MB(1266); m.lathe([(.04,0),(.042,.17),(.015,.23),(.014,.29),(.017,.295),(.017,.305)],26,'glass'); m.lathe([(.0425,.05),(.0425,.13)],26,'paper',cap=(0,0)); return m
@prop(1)
def Ashtray(v): m=MB(1267); m.lathe([(.055,0),(.06,.02),(.052,.022),(.045,.008),(.001,.008)],24,'steel',cap=(1,0)); [m.cyl(.004,.04,(.02*k,0,.018),(1.2,0,k*1.7),'white',8) for k in(-1,0,1)]; return m
# ---- meals and visit
@prop(1)
def MealBowl(v): m=MB(1270); bowl(m,.095,.055,'enamelb','food'); [m.box((.03,.02,.004),(m.r.uniform(-.05,.05),m.r.uniform(-.05,.05),.026),'cabbage',(0,.1,m.r.uniform(0,3)),b=.001) for _ in range(6)]; return m
@prop(1)
def WrappedDish(v):   # the dish that carries the key, cloth knotted on top
    m=MB(1271); m.lathe([(.001,.0),(.07,.0),(.115,.055),(.125,.075),(.10,.098),(.045,.118),(.022,.128),(.001,.13)],36,'linen',cap=(0,0),dent=.018)
    for a in(0,pi/2,pi,3*pi/2): c,s=math.cos(a+.4),math.sin(a+.4); m.tube([(0,0,.125),(.03*c,.03*s,.150),(.075*c,.075*s,.142),(.105*c,.105*s,.112)],lambda t:.013*(1-t)+.004,'linen',10,5)
    m.lathe([(.020,.118),(.026,.132),(.018,.146),(.001,.150)],18,'linen',cap=(0,0),dent=.05); return m
@prop(1)
def EmptyPlaceCloth(v): m=MB(1272); m.grid(lambda u,w:((u-.5)*.36+.01*math.sin(w*9),(w-.5)*.34,.003+.006*abs(math.sin(u*7+w*5))*abs(math.sin(w*6))),26,26,'linen',uv=lambda u,w,p:(u*.7,w*.7)); return m
# ---- yard work
@prop(1)
def Shovel(v):
    m=MB(1280); m.rod((0,0,.28),(0,0,1.32),.016,'pallet',12); m.tube([(-.055,0,1.42),(-.03,0,1.36),(0,0,1.32),(.03,0,1.36),(.055,0,1.42)],.012,'pallet',10); m.rod((-.055,0,1.42),(.055,0,1.42),.014,'pallet',10)
    for s in(1,-1): m.grid(lambda u,w:((u-.5)*.22*(1-.5*max(0,(w-.62)/.38)**2),.018*math.cos((u-.5)*pi)*(1-w*.4)-.001*s,.30-w*.30) if s>0 else ((.5-u)*.22*(1-.5*max(0,(w-.62)/.38)**2),.018*math.cos((.5-u)*pi)*(1-w*.4)-.003,.30-w*.30),14,14,'steel')
    m.cyl(.021,.14,(0,.006,.33),mat='steel',seg=14); return m
@prop(1)
def Pickaxe(v): m=MB(1281); m.rod((0,0,0),(0,0,.92),.017,'pallet',12); m.tube([(-.30,0,.80),(-.15,0,.87),(0,0,.89),(.15,0,.87),(.30,0,.80)],lambda t:.008+.018*math.sin(pi*t),'steel',8); return m
@prop(1)
def ToolRest(v): m=MB(1282); [m.box((.07,.07,1.0),(s*.8,0,.5),'pallet',b=.004) for s in(-1,1)]; m.plank(1.75,.09,.05,(0,0,.98),mat='pallet'); [m.box((.05,.5,.05),(s*.8,0,.04),'pallet',b=.004) for s in(-1,1)]; return m
# ---- rooms
@prop(1)
def IssueCounter(v):   # armoury issue counter with polished front edge
    m=MB(1290); [m.plank(2.6,.17,.04,(0,-.26+k*.175,1.0),mat='pallet',warp=.001) for k in range(4)]; m.box((2.62,.05,.05),(0,-.36,1.0),'steel',b=.012); [m.plank(2.6,.15,.022,(0,.30,.1+k*.152),(pi/2,0,0),mat='green' if 0 else 'pallet') for k in range(6)]; [m.box((.06,.56,.96),(x,0,.48),'pallet',b=.004) for x in(-1.27,0,1.27)]; m.box((2.5,.5,.025),(0,0,.45),'pallet'); return m
@prop(1)
def Ledger(v): m=MB(1291); [m.push((s*.115,0,0),(0,s*-.05,0)) or m.box((.225,.31,.012),(0,0,.012),'paper',b=.002) or m.pop() for s in(-1,1)]; m.box((.48,.33,.004),(0,0,.003),'leather',b=.001); atlasquad(m,'doc_log',.19,(-.115,0,.0245),(-pi/2,0,0)); m.cyl(.0035,.17,(.15,.02,.027),(pi/2,0,.5),'black',8); return m
@prop(1)
def InTray(v): m=MB(1292); [m.box((.27,.35,.004),(0,0,z),'steel') for z in(.004,.09)]; [m.box((.004,.35,.05),(s*.135,0,z+.025),'steel') for s in(-1,1) for z in(.004,.09)]; [m.cyl(.004,.09,(sx*.13,sy*.17,.045),mat='steel',seg=8) for sx in(-1,1) for sy in(-1,1)]; [atlasquad(m,'doc_register',.2,(m.r.uniform(-.01,.01),0,.012+.002*k),(-pi/2,0,m.r.uniform(-.08,.08))) for k in range(4)]; return m
@prop(1)
def BootPairs(v):   # three pairs under a bench, one gap
    m=MB(1293)
    for i,x in enumerate((-.65,-.35,.35)):
        for s in(-1,1): m.push((x+s*.055,m.r.uniform(-.015,.015),0),(0,0,m.r.uniform(-.06,.06))); m.box((.088,.27,.025),(0,0,.0125),'black',b=.008); m.box((.082,.17,.07),(0,.045,.055),'leather',b=.026); m.lathe([(.043,.05),(.046,.12),(.05,.26),(.046,.26),(.042,.12)],18,'leather',(0,-.075,0),cap=(1,0)); m.pop()
    return m
@prop(1)
def BowlStack(v):   # inverted, draining
    m=MB(1294)
    for i in range(5): m.push((.003*(i%2),.002*i,.055+i*.017),(pi,0,i)); bowl(m,.095,.055,'enamelw' if i%2 else 'enamelb'); m.pop()
    return m
@prop(1)
def TowelFolded(v): m=MB(1295); [m.box((.30,.16,.013),(0,0,.0065+k*.012),'linen',b=.006) for k in range(3)]; return m
@prop(1)
def TowelHung(v): m=MB(1296); m.cyl(.008,.5,(0,.06,0),(0,pi/2,0),'steel',10); [m.box((.012,.06,.02),(s*.24,.03,0),'steel') for s in(-1,1)]; m.grid(lambda u,w:((u-.5)*.36,.072+.008*math.sin(u*14),.008-w*.52),20,14,'linen'); m.grid(lambda u,w:((.5-u)*.36,.048,.008-w*.36),20,14,'linen'); return m
@prop(1)
def HoseHung(v):   # punishment hose on a hanger with one resting bend
    m=MB(1297); m.box((.30,.02,.16),(0,.01,1.45),'iron',b=.003); m.tube([(-.13,.02,1.45),(-.13,.15,1.45),(-.13,.19,1.52)],.011,'iron',10); m.tube([(.13,.02,1.45),(.13,.15,1.45),(.13,.19,1.52)],.011,'iron',10); q=[]
    for k in range(4):
        y=.05+k*.032
        for t in np.linspace(0,2*pi,17)[:-1]: a=t+pi/2; q.append(((.20+.015*k)*math.cos(a),y+.032*t/(2*pi),1.20+(.34+.02*k)*math.sin(a)))
    q+=[(.0,.18,1.52),(.17,.20,1.45),(.27,.22,1.1),(.30,.25,.55),(.32,.34,.10),(.40,.62,.027),(.62,1.0,.027),(1.0,1.22,.027),(1.45,1.25,.027)]; m.tube(q,.022,'canvas',10,2); m.lathe([(.027,0),(.03,.05),(.022,.1),(.016,.26),(.02,.27)],18,'brass',(1.45,1.25,.030),(0,pi/2,0)); return m
@prop(1)
def ConduitDrop(v): m=MB(1298); m.tube([(0,0,0),(0,0,-.3),(0,0,-1)],.007,'rubber',8); return m
@prop(1)
def WristCuffs(v): m=MB(1299); [m.tube([(s*.09+.038*math.cos(t),.03*math.sin(t),.006) for t in np.linspace(0,2*pi,17)[:-1]],.005,'steel',8,1,True) for s in(-1,1)]; [m.tube([(-.045+k*.018+.012*math.cos(t),.007*math.sin(t),.005) for t in np.linspace(0,2*pi,9)[:-1]],.0022,'steel',6,1,True) for k in range(6)]; return m
# ---- blocking stand-ins (1.72 m adult), hidden from render, for reach and sight-line tests
def limb(m,P,r,mt='skin'): m.tube(P,r,mt,12,3)
@prop(4)
def StandIn(v):
    """v0 standing  v1 seated, right arm reaching across, left arm guarded  v2 seated, arms forward  v3 kneeling to dig. front = +Y"""
    m=MB(1310+v); mt='skin' if v in(1,3) else 'skin2'
    sit=v in(1,2); hz=.93 if v==0 else (.50 if sit else .62); lean=(0,.12,.10,.30)[v]; ch=Vector((0,lean*.6,hz+.36)); nk=Vector((0,lean,hz+.55)); 
    limb(m,[(0,0,hz-.04),(0,lean*.3,hz+.16),ch,nk],lambda t:.125+.03*math.sin(pi*t)-.05*(t>.9),mt); m.lathe([(.001,-.13),(.06,-.10),(.082,-.02),(.085,.05),(.06,.11),(.001,.125)],20,mt,(0,lean+.05,hz+.72),cap=(0,0))
    for s in(-1,1):
        hip=(s*.09,0,hz)
        if v==0: limb(m,[hip,(s*.10,.02,.50),(s*.10,0,.08)],.06,mt); m.box((.10,.26,.08),(s*.10,.05,.04),mt,b=.02)
        elif sit: limb(m,[hip,(s*.11,.22,.52),(s*.11,.43,.50)],.07,mt); limb(m,[(s*.11,.43,.50),(s*.11,.44,.28),(s*.11,.42,.08)],.05,mt); m.box((.10,.26,.08),(s*.11,.48,.04),mt,b=.02)
        else: limb(m,[hip,(s*.12,.25 if s>0 else .02,.40),(s*.12,.42 if s>0 else .05,.45 if s>0 else .06)],.065,mt); limb(m,[(s*.12,.42 if s>0 else .05,.45 if s>0 else .06),(s*.12,.42 if s>0 else -.35,.08)],.05,mt)
        sh=nk+Vector((s*.19,0,-.04)); 
        if v==0: P_=[sh,sh+Vector((s*.05,-.01,-.28)),sh+Vector((s*.05,.05,-.54))]
        elif v==1: P_=[sh,sh+Vector((.03,.18,-.24)),Vector((.12,.62,.82))] if s>0 else [sh,sh+Vector((-.04,.06,-.27)),Vector((-.02,.20,hz+.22))]
        elif v==2: P_=[sh,sh+Vector((s*.04,.12,-.25)),Vector((s*.13 if s<0 else -.02 if 0 else .12,.50,.82))]
        else: P_=[sh,sh+Vector((s*.03,.2,-.20)),Vector((s*.08,.55,.55))]
        limb(m,P_,lambda t:.045-.012*t,mt); m.box((.08,.10,.03),(*P_[-1][:2],P_[-1][2]),mt,b=.012)
    return m
@prop(1)
def CoatOnChair(v):   # guard greatcoat hung by the shoulders over the back of a WoodChair, same origin as the chair
    m=MB(1320); f=lambda sg:(lambda u,w:((2*u-1)*(.215+.03*w)*(1 if w>.06 else .82),-.205+sg*(.022+.020*w+.010*math.sin(u*17+w*3)*(.2+w)),.935-.62*w-.03*abs(2*u-1)*(1-w)))
    m.grid(lambda u,w:f(-1)(u,w),30,30,'wool',uv=lambda u,w,p:(u*.46,w*.62)); m.grid(lambda u,w:f(1)(1-u,w),30,30,'wool',uv=lambda u,w,p:(u*.46,w*.62))
    for s in(-1,1): m.tube([(s*.20,-.21,.90),(s*.245,-.215,.80),(s*.26,-.22,.60),(s*.25,-.215,.42)],lambda t:.050-.012*t,'wool',12); m.lathe([(.013,0),(.013,.006),(.001,.008)],10,'brass',(s*.05,-.262,.70),(pi/2,0,0),cap=(0,0))
    return m
