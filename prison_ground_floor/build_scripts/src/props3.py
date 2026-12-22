from props2 import *
@prop(1)
def ConcertinaWire(v):   # 4 m coil section along X, origin on wall top
    m=MB(800); R=.30; n=9*22; q=[]
    for k in range(n+1): a=k*2*pi/22; q.append((-2+4*k/n+.10*math.sin(a),R*math.cos(a)*(1+.05*math.sin(k*.7)),.36+R*math.sin(a)*(1+.05*math.cos(k*.5))))
    m.tube(q,.0022,'iron',5,1,cap=False)
    for k in range(2,n,3): x,y,z=q[k]; a=k*1.3; m.box((.045,.002,.012),(x,y,z),'steel',(a,a*.7,a*1.9),b=0)
    for y in(-.16,.16): m.tube([(-2,y,.12),(0,y,.105),(2,y,.12)],.002,'iron',5)
    for x in(-1.96,):
        for s in(-1,1): m.box((.04,.006,.62),(x,s*.17,.29),'iron',(s*-.5,0,0),b=.001)
    for y in np.linspace(-.42,.42,4): m.tube([(-2,y,.60-.1*abs(y)),(-1,y,.585-.1*abs(y)),(0,y,.57-.1*abs(y)),(1,y,.585-.1*abs(y)),(2,y,.60-.1*abs(y))],.0016,'iron',5,2)
    return m
@prop(1)
def ElectricFence(v):  # 5 m bay along X
    m=MB(810); m.box((.14,.14,3.0),(-2.5,0,1.5),'extconc',b=.012); m.box((.10,.10,.7),(-2.5,-.20,3.2),'extconc',(.62,0,0),b=.01)
    for k in range(11):
        z=.25+k*.27; m.lathe([(.012,0),(.03,.008),(.018,.02),(.03,.03),(.018,.045),(.008,.05)],12,'porcelain',(-2.5,-.07,z),(pi/2,0,0)); m.tube([(-2.5,-.115,z),(0,-.115,z-.018),(2.5,-.115,z)],.0022,'steel',5)
        if k%2==0: [m.box((.03,.002,.002),(-2.3+j*.42,-.115,z-.01),'steel',(0,.8,0),b=0) for j in range(11)]
    atlasquad(m,'danger',.36,(-2.5,-.135,1.62)) ; return m
def rail(m,P,h=1.05,mat='iron'):
    for a,b in zip(P,P[1:]):
        a,b=Vector(a),Vector(b); n=max(1,round((b-a).length/1.1))
        for z in(.12,.58,h): m.rod(a+Vector((0,0,z)),b+Vector((0,0,z)),.019 if z==h else .013,mat,10)
        for k in range(n+1): p=a.lerp(b,k/n); m.rod(p,p+Vector((0,0,h)),.019,mat,10)
@prop(1)
def WatchTower(v):   # 3.5 m square plan
    m=MB(820); S=1.75; H=8.2
    for (a,b),op in((((-S,-S),(S,-S)),[(1.25,2.25,0,2.1)]),(((S,-S),(S,S)),[(1.45,2.05,4.4,5.2)]),(((S,S),(-S,S)),[(1.45,2.05,4.4,5.2)]),(((-S,S),(-S,-S)),[])): wall(m,a,b,1.1,H,.34,[(o_[0],o_[1],max(o_[2],1.1) if o_[2] else 1.1,o_[3]) for o_ in op],'conc','extconc',ext=(.17,.17),step=.5,jit=.02)
    m.box((5.3,5.3,.26),(0,0,H+.13),'extconc',b=.03)
    for (a,b),op in((((-S,-S),(S,-S)),[(1.25,2.25,0,1.02)]),(((S,-S),(S,S)),[]),(((S,S),(-S,S)),[]),(((-S,S),(-S,-S)),[])): wall(m,a,b,-.3,1.02,.62,op,'conc','extform',ext=(.31,.31),step=.5,jit=.01)   # separate formed plinth with its own joint
    for s in(-1,1): m.box((2*S+.74,.10,.07),(0,s*(S+.32),1.055),'conc',b=.012); m.box((.10,2*S+.74,.07),(s*(S+.32),0,1.055),'conc',b=.012); m.grid(lambda a,b,s=s:((a-.5)*(2*S+.7),s*(S+.33+b*.55*(1 if s>0 else 1)),.02+.30*(1-b)**2*(.6+.4*math.sin(a*9+s))) if s<0 else ((.5-a)*(2*S+.7),S+.33+b*.55,.02+.30*(1-b)**2*(.6+.4*math.sin(a*7))),30,8,'snow')
    for a,b in(((-S,-S),(S,-S)),((S,-S),(S,S)),((S,S),(-S,S)),((-S,S),(-S,-S))):
        op=[(.45,3.05,H+1.35,H+1.85)]+([(1.3,2.2,H+.26,H+2.2)] if a==(-S,S) else []); op=[(1.3,2.2,H+.26,H+2.2)] if a==(-S,S) else op
        wall(m,a,b,H+.26,H+2.75,.26,op,'conc','extconc',ext=(.13,.13),step=.5,jit=.015)
    for s in(-1,1): m.box((2.62,.05,.05),(0,s*S,H+1.6),'iron',b=.004)
    m.lathe([(3.25,0),(3.25,.07),(.1,1.05),(.001,1.06)],4,'roof',(0,0,H+2.72),(0,0,pi/4)); m.box((4.4,4.4,.07),(0,0,H+2.75),'planks',b=.01)
    q=2.55; rail(m,[(-q,-q,H+.26),(q,-q,H+.26),(q,q,H+.26),(-q,q,H+.26),(-q,-q,H+.26)])
    for x in(-q+.1,q-.1):
        for s in(-1,1): m.rod((x,s*S,H-.9),(x,s*q,H),.04,'iron',8) if 0 else m.tube([(x*.7,s*S,H-1.1),(x*.7,s*(q-.1),H)],.035,'iron',8,1)
    lx=-S-.42
    for y in(-.24,.24): m.rod((lx,y,.2),(lx,y,H+1.3),.022,'iron',10)
    for k in range(29): m.rod((lx,-.24,.4+k*.29),(lx,.24,.4+k*.29),.013,'iron',8)
    for k in range(8): z=2.4+k*.78; m.tube([(lx,-.24,z),(lx-.35,-.36,z),(lx-.62,0,z),(lx-.35,.36,z),(lx,.24,z)],.010,'iron',6,3)
    m.push((q-.35,-q+.35,H+1.31)); searchlight(m); m.pop(); m.grid(lambda a,b:((a-.5)*5.2,(b-.5)*5.2,H+.262+.05*max(0,math.sin(a*9)*math.sin(b*7))),24,24,'snow'); return m
def searchlight(m):
    m.cyl(.03,.25,(0,0,.12),mat='iron'); m.tube([(-.25,0,.45),(-.25,0,.28),(0,0,.24),(.25,0,.28),(.25,0,.45)],.016,'iron',8,3); m.push((0,0,.46),(pi/2+.5,0,.7)); m.lathe([(.10,-.22),(.18,-.16),(.23,0),(.23,.16),(.245,.17),(.245,.19),(.225,.19)],32,'green',cap=(1,0)); m.lathe([(.225,.17),(.001,.185)],32,'glass',cap=(0,0)); m.lathe([(.05,0),(.001,.05)],12,'bulb',cap=(0,0)); m.pop()
@prop(1)
def FloodlightMast(v): m=MB(825); m.lathe([(.11,0),(.10,.02),(.06,7.5)],16,'iron'); m.box((.4,.4,.3),(0,0,.12),'extconc',b=.03); m.box((1.5,.07,.07),(0,0,7.4),'iron'); [m.push((x,0,7.45)) and searchlight(m) or m.pop() for x in(-.6,.6)]; [m.rod((-.13,0,1+k*.35),(.13,0,1+k*.35),.009,'iron',6) for k in range(18)]; return m
@prop(1)
def CompoundGateLeaf(v):   # 2.28 x 4.2, hinge origin
    m=MB(830); W,H=2.28,4.2; m.box((W,.012,H-.1),(W/2,0,H/2+.05),'rustpaint',b=0)
    for x in(.05,W/2,W-.05): m.box((.10,.10,H-.1),(x,0,H/2+.05),'rustpaint',b=.006)
    for z in(.12,1.45,2.8,H-.05): m.box((W,.09,.10),(W/2,0,z),'rustpaint',b=.006)
    for k in range(3): L=math.hypot(W,1.3); m.box((L-.12,.05,.05),(W/2,.0,.78+k*1.34),'rustpaint',(0,(-1)**k*.52,0),b=.004)
    for k in range(9): m.lathe([(.018,0),(.001,.16)],6,'iron',(.12+k*.255,0,H),cap=(1,0))
    m.box((.5,.05,.09),(W-.1,-.09,1.45),'iron',b=.006); [m.cyl(.035,.22,(-.01,-.05,z),mat='iron',seg=14) for z in(.5,2.1,3.7)]
    for x in np.arange(.1,W,.2):
        for z in(.12,1.45,2.8,H-.05): m.rivet((x,-.045,z),.011,'y','rustpaint',-1)
    return m
@prop(1)
def UtilityTruck(v):   # aged 2.5 t cargo truck, length along Y, cab toward -Y
    m=MB(840); g='green'
    for s in(-1,1): m.box((.09,5.9,.18),(s*.42,.15,.78),'iron',b=.008)
    for y in(-2.6,-1.3,.2,1.6,2.9): m.box((.84,.10,.12),(0,y,.78),'iron')
    for y,dual in((-1.95,0),(1.85,1)):
        m.cyl(.07,1.7,(0,y,.50),(0,pi/2,0),'iron'); m.lathe([(.05,-.18),(.18,-.1),(.2,0),(.18,.1),(.05,.18)],18,'iron',(0,y,.5),(0,pi/2,0)) if dual else 0
        for s in(-1,1):
            for d in((0,.27) if dual else (0,)):
                m.push((s*(.86-d),y,.50),(0,s*pi/2,0)); m.lathe([(.27,-.11),(.40,-.125),(.475,-.10),(.50,-.075),(.505,0),(.50,.075),(.475,.10),(.40,.125),(.27,.11)],40,'rubber',cap=(0,0)); m.lathe([(.27,-.09),(.27,.10),(.24,.09),(.20,.03),(.09,.04),(.09,.12),(.07,.13),(.001,.13)],30,g,cap=(0,0))
                for k in range(40): a=k*pi/20; m.box((.02,.045,.11),(.503*math.cos(a),.503*math.sin(a),.06*(-1)**k),'rubber',(0,0,a),b=.003)
                for k in range(6): a=k*pi/3; m.cyl(.012,.03,(.145*math.cos(a),.145*math.sin(a),.045),mat='steel',seg=6)
                m.pop()
    def shell(prof,x,mat,n=1): # side-profile (y,z) lofted across the width
        N=len(prof); m.grid(lambda u,w:((u-.5)*2*x*(1-.0*w),*prof[round(w*(N-1))]),1,N-1,mat); 
        for s in(-1,1): q=[(s*x,*p) for p in prof]; m.raw(q,[tuple(range(N)) if s<0 else tuple(range(N))[::-1]],mat); m.raw(q,[tuple(range(N)) if s>0 else tuple(range(N))[::-1]],mat)
    hood=[(-1.35,.85),(-1.35,1.62),(-1.8,1.60),(-2.4,1.55),(-2.85,1.47),(-2.95,1.40),(-2.97,1.1),(-2.95,.85)]; shell(hood,.52,g)
    for k in range(11): m.box((.018,.03,.46),(-.40+k*.08,-2.985,1.15),'iron',b=.003)
    for s in(-1,1):
        fend=[(-2.62,.72),(-2.58,.95),(-2.40,1.12),(-1.95,1.17),(-1.6,1.10),(-1.40,.92),(-1.15,.62),(-.95,.56)]; m.grid(lambda u,w:(s*(.50+.50*u),*[(1-(w*7%1))*fend[min(7,int(w*7))][i]+(w*7%1)*fend[min(7,int(w*7)+1)][i]-(.05*u*u if i else 0) for i in(0,1)]),6,28,g); m.grid(lambda u,w:(s*(.50+.50*(1-u)),*[(1-(w*7%1))*fend[min(7,int(w*7))][i]+(w*7%1)*fend[min(7,int(w*7)+1)][i]-(.05*(1-u)**2 if i else 0)-(.012 if i else 0) for i in(0,1)]),6,28,g)
        m.lathe([(.05,-.12),(.10,-.05),(.115,.0),(.12,.01),(.108,.012)],26,g,(s*.72,-2.62,1.18),(pi/2,0,0)); m.lathe([(.108,.008),(.001,.03)],26,'glass',(s*.72,-2.62,1.18),(pi/2,0,0),cap=(0,0))
        m.box((.05,1.15,1.05),(s*.93,-.72,1.12),g,b=.02); m.box((.02,.8,.40),(s*.93,-.74,1.86),'glass',b=0); m.box((.05,.08,.62),(s*.93,-.16,1.9),g,b=.01); m.box((.05,.06,.60),(s*.93,-1.20,1.9),g,(.18,0,0),b=.01); m.box((.03,.12,.02),(s*.965,-.32,1.35),'steel',b=.005); m.tube([(s*.95,-1.25,1.7),(s*1.15,-1.3,1.75),(s*1.17,-1.3,1.85)],.008,'iron',8); m.box((.13,.03,.2),(s*1.17,-1.3,1.95),'black',b=.01)
    m.box((1.90,.05,1.5),(0,-.12,1.45),g,b=.02); m.box((1.90,.05,.72),(0,-1.33,1.20),g,b=.02); [m.box((.84,.012,.46),(s*.45,-1.28,1.84),'glass',(.18,0,0),b=0) for s in(-1,1)]; m.box((.05,.05,.6),(0,-1.27,1.88),g,(.18,0,0)); m.box((1.98,1.42,.06),(0,-.72,2.17),'canvas',b=.03); m.box((1.7,.5,.14),(0,-.45,1.05),'leather',b=.04); m.box((1.7,.12,.5),(0,-.22,1.35),'leather',b=.04); m.tube([(-.45+.2*math.cos(t),-.93+.08*math.sin(t),1.42+.18*math.sin(t)) for t in[2*pi*k/24 for k in range(24)]],.012,'bakelite',8,1,True); m.rod((-.45,-1.2,1.15),(-.45,-.93,1.42),.018,'iron')
    m.box((2.0,.12,.20),(0,-3.10,.72),'iron',b=.012); 
    for k in range(13): m.plank(3.35,.168,.035,(-1.03+k*.172,1.55,1.08),(0,0,pi/2))
    for s in(-1,1):
        for k in range(3): m.plank(3.35,.165,.03,(s*1.10,1.55,1.2+k*.18),(pi/2,0,pi/2))
        for y in(0,.85,1.7,2.55,3.15): m.box((.04,.06,.62),(s*1.13,y,1.36),'iron')
    for y in(-.12,3.22): [m.plank(2.2,.165,.03,(0,y,1.2+k*.18),(pi/2,0,0)) for k in range(3)]
    def tarp(u,w): a=pi*u; k=abs(math.cos(a))**.55*math.copysign(1,math.cos(a)); sag=.035*abs(math.sin(w*pi*4)); return (1.14*k,-.1+w*3.35,1.62+(1.02-sag)*max(0,math.sin(a))**.5+.012*math.sin(u*31+w*11))
    m.grid(lambda u,w:tarp(1-u,w),40,48,'canvas'); m.grid(lambda u,w:(lambda p:(p[0]*.99,p[1],p[2]-.02))(tarp(u,w)),40,48,'canvas'); m.cyl(.24,.9,(-.72,-.0+.35,.75),(pi/2,0,0),g,24); m.tube([(.4,-1.6,.6),(.45,0,.5),(.6,2,.55),(.7,3.2,.55)],.035,'iron',10)
    m.grid(lambda u,w:((u-.5)*1.9,-1.42+w*1.38,2.205+.045*(16*u*(1-u)*w*(1-w))**.3),16,14,'snow'); return m
@prop(1)
def CoalPile(v):
    m=MB(850); r=m.r; h=lambda x,y:1.5*max(0,1-math.hypot(x/2.9,y/2.1))**1.1; m.grid(lambda u,w:(lambda x,y:(x,y,h(x,y)+.05*math.sin(x*7)*math.sin(y*8)))((u-.5)*6,(w-.5)*4.4),70,54,'coal')
    for i in range(1500):
        a=r.uniform(0,6.28); q=r.random()**.5*1.08; x,y=2.9*q*math.cos(a),2.1*q*math.sin(a); s=r.uniform(.03,.10)*(1.3-q*.4); V=[(Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()*s*r.uniform(.7,1.1)) for _ in range(6)]; o=[Vector((s,0,0)),Vector((-s,0,0)),Vector((0,s*.8,0)),Vector((0,-s*.8,0)),Vector((0,0,s*.7)),Vector((0,0,-s*.7))]; V=[a_+b_*.35 for a_,b_ in zip(o,V)]; m.raw(V,[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)],'coal',T=TR((x,y,h(x,y)+s*.3),(r.random()*6,r.random()*6,0)))
    m.grid(lambda u,w:(lambda x,y:(x,y,h(x,y)+.03+.05*math.sin(x*3+1)*math.sin(y*4)-.02))((u-.5)*2.4-.4,(w-.5)*1.6+.5),40,30,'snow'); return m
@prop(3)
def OilDrum(v):
    m=MB(860+v); m.lathe([(.27,0),(.286,.0),(.286,.02),(.28,.03),(.28,.28),(.290,.29),(.290,.305),(.28,.315),(.28,.57),(.290,.58),(.290,.595),(.28,.605),(.28,.85),(.286,.86),(.286,.88),(.272,.88),(.27,.865),(.001,.865)],40,['rustpaint','iron','green'][v],cap=(1,0),dent=[.004,.014,.004][v]); [m.lathe([(.03,0),(.03,.012),(.001,.014)],12,'steel',(x,y,.865),cap=(0,0)) for x,y in((.18,0),(-.17,.05))]; m.grid(lambda u,w:(.25*(2*u-1)*math.sqrt(1-(2*w-1)**2/2),.25*(2*w-1)*math.sqrt(1-(2*u-1)**2/2),.868+.05*(16*u*(1-u)*w*(1-w))**.5),10,10,'snow'); return m
@prop(2)
def PowerPole(v):   # leaning pole, wires run along X between poles 20 m apart
    m=MB(870+v); lean=(.04,-.05)[v]; m.push((0,0,-.3),(lean*.5,lean,0)); m.lathe([(.15,0),(.145,2),(.12,5),(.095,8.4)],14,'planks' if v==0 else 'extconc'); m.plank(2.0,.11,.10,(0,.12,7.7),(0,0,pi/2)) if 0 else m.box((.10,2.0,.12),(.12,0,7.7),'planks',b=.008)
    [m.lathe([(.012,0),(.012,.06),(.04,.07),(.03,.10),(.04,.12),(.025,.16),(.001,.17)],14,'porcelain',(.12,y,7.76)) for y in(-.85,-.3,.3,.85)]; m.tube([(.12,-.8,7.6),(.02,-.1,7.0)],.018,'iron',8,1); m.tube([(.12,.8,7.6),(.02,.1,7.0)],.018,'iron',8,1); m.pop(); return m
@prop(1)
def OverheadWires(v): # 20 m span of 4
    m=MB(875); [m.tube([(x,y,7.55-.75*(1-((x-10)/10)**2)*(1+.1*y)) for x in np.linspace(0,20,15)],.006,'rubber',5,2) for y in(-.85,-.3,.3,.85)]; return m
@prop(1)
def SteamPipeRun(v):   # 6 m bay of rag-wrapped twin heating mains on a steel stanchion
    m=MB(880); 
    for y in(-.42,.42): m.box((.12,.12,4.1),(-3,y,2.05),'iron',b=.004); m.box((.32,.32,.25),(-3,y,.1),'extconc',b=.02)
    m.box((.12,1.3,.14),(-3,0,4.1),'iron',b=.004); L=math.hypot(.84,1.6); m.box((.03,L,.06),(-3,0,1.6),'iron',(1.09,0,0)); m.box((.03,L,.06),(-3,0,1.6),'iron',(-1.09,0,0))
    for y,R in((-.27,.17),(.25,.13)):
        n=60; m.lathe([(R*(1+.05*math.sin(k*1.9)+.03*math.sin(k*.7)),6*k/n) for k in range(n+1)],22,'rag',(-3,y,4.17+R),(0,pi/2,0),cap=(0,0),dent=.02)
        for k in range(14): x=-2.8+k*.42; m.tube([(x+.02*math.sin(2*t),y+R*1.05*math.cos(t),4.17+R+R*1.05*math.sin(t)) for t in[2*pi*j/16 for j in range(16)]],.003,'steel',5,1,True)
        m.tube([(1.1,y,4.17),(1.12,y+.02,3.95),(1.1,y,3.7)],lambda t:.03*(1-t)+.006,'rag',8); m.grid(lambda u,w:(-3+u*6,y+(w-.5)*R*1.3,4.17+2*R*1.02-.9*R*(2*w-1)**2*.5+.05*(1-(2*w-1)**2)*(.6+.4*math.sin(u*31))),60,8,'snow')
    [m.lathe([(.0005,-m.r.uniform(.1,.45)),(.012,-.04),(.02,0)],7,'ice',(m.r.uniform(-2.9,2.9),m.r.choice([-.27,.25]),4.18),cap=(0,0)) for _ in range(16)]; return m
@prop(1)
def Boiler(v):   # 3.4 m fire tube boiler, length along Y, door at -Y
    m=MB(890); R=1.0; m.push((0,0,1.35),(pi/2,0,0)); m.lathe([(.001,-1.85),(.5,-1.82),(.85,-1.72),(R,-1.6),(R,-.6),(R+.02,-.58),(R+.02,-.5),(R,-.48),(R,.5),(R+.02,.52),(R+.02,.6),(R,.62),(R,1.6),(R+.05,1.6),(R+.05,1.68),(.001,1.68)],56,'boilerskin',cap=(0,0)); m.pop()
    U=[]; k_=0; V_=m.v[-1]
    for f_ in m.f: 
        ps=V_[list(f_)]; end=max(abs(ps[:,1]))>1.59 and (abs(ps[:,1]).max()-abs(ps[:,1]).min()>1e-6 or ps[:,1].min()>1.6 or ps[:,1].max()<-1.6)
        U+=[(p_[0]/1.+.5,(p_[2])/1.) for p_ in ps] if end else m.uv[k_:k_+len(f_)]; k_+=len(f_)
    m.uv=U
    m.raw([(0,-1.845,1.35)]+[(.52*math.cos(t),-1.822,1.35+.52*math.sin(t)) for t in np.linspace(0,2*pi,37)[:-1]]+[(1.0*math.cos(t),-1.625,1.35+1.0*math.sin(t)) for t in np.linspace(0,2*pi,37)[:-1]] if 0 else [],[],'boilerskin') if 0 else None
    [m.box((1.7,.35,.55),(0,y,.27),'conc',b=.02) for y in(-1.1,1.1)]
    for x,z,s in((-.42,1.0,.30),(.42,1.0,.30)): m.lathe([(s,0),(s,.04),(s-.06,.08),(.001,.09)],30,'soot',(x,-1.68,z),(pi/2,0,0),cap=(0,0)); m.box((.5,.02,.05),(x,-1.79,z),'iron'); [m.box((.26,.004,.012),(x,-1.772,z-.12+k*.022),'ember',b=0) for k in range(4)]
    for k in range(26): a=k*2*pi/26; m.rivet((.98*math.cos(a)+.03*math.cos(a),-1.69,1.35+1.0*math.sin(a)),.016,'y','iron',-1)
    m.lathe([(.17,0),(.17,.012),(.001,.013)],30,'paper',(0,-1.69,1.95),(pi/2,0,0),cap=(0,0)); m.tube([(.17*math.cos(t),-1.70,1.95+.17*math.sin(t)) for t in[2*pi*k/28 for k in range(28)]],.012,'brass',8,1,True); m.box((.008,.003,.13),(.03,-1.708,1.98),'black',(0,.6,0),b=0)
    m.tube([(0,.8,2.3),(0,.8,3.0),(0,.8,3.4),(0,1.4,3.6),(0,2.4,3.6)],.16,'soot',20,4); m.tube([(.4,-.5,2.2),(.4,-.5,2.8),(.4,-.5,3.3),(1.2,-.5,3.4),(2.2,-.5,3.4)],.07,'rag',14,4); m.tube([(-.95,.3,1.2),(-1.25,.3,1.2),(-1.25,.3,.1)],.045,'pipe',12,4); [m.tube([(x+.13*math.cos(t),y,z+.13*math.sin(t)) for t in[2*pi*k/18 for k in range(18)]],.011,'rustpaint',8,1,True) for x,y,z in((.4,-.66,2.75),(-1.25,.15,.9))]; [m.rod((x,y+.15,z),(x,y,z),.012,'brass') for x,y,z in((.4,-.66,2.75),(-1.25,.15,.9))]; return m
@prop(1)
def DieselGenerator(v):   # length along X 3.6
    m=MB(900); m.box((3.7,1.0,.18),(0,0,.12),'iron',b=.01); m.box((1.7,.62,.75),(-.6,0,.62),'green',b=.03); m.box((1.5,.5,.28),(-.6,0,1.12),'iron',b=.04); [m.box((.20,.42,.14),(-1.2+k*.24,0,1.32),'green',b=.03) for k in range(6)]; [m.tube([(-1.2+k*.24,-.25,1.2),(-1.2+k*.24,-.38,1.15),(-1.1+k*.2,-.40,.95)],.01,'steel',8) for k in range(6)]
    m.lathe([(.05,-.55),(.42,-.5),(.45,-.3),(.45,.45),(.40,.55),(.08,.56)],36,'green',(.95,0,.72),(0,pi/2,0)); [m.box((.5,.012,.05),(.95,.452*math.cos(a),.72+.452*math.sin(a)),'iron',(a,0,0),b=.002) for a in np.arange(0,6.28,.42)]
    m.box((.10,.95,1.0),(-1.62,0,.8),'iron',b=.01); [m.box((.012,.85,.008),(-1.675,0,.38+k*.03),'steel',b=0) for k in range(29)]; m.lathe([(.05,0),(.36,.02),(.36,.03),(.05,.05)],20,'steel',(-1.52,0,.8),(0,pi/2,0)); m.tube([(-.3,.25,1.2),(-.3,.42,1.3),(-.3,.45,2.0),(-.3,.45,3.4)],.05,'soot',14,4); m.lathe([(.05,0),(.13,.05),(.13,.65),(.05,.7)],20,'soot',(-.3,.45,2.0)); m.box((.5,.35,.6),(1.35,-.2,1.45),'green',b=.01); [m.lathe([(.05,0),(.05,.01),(.001,.012)],20,'paper',(1.2+.15*k,-.38,1.55),(pi/2,0,0),cap=(0,0)) for k in range(3)]; [m.lathe([(.013,0),(.001,.012)],10,'red_led' if k==0 else 'white',(1.2+.1*k,-.38,1.35),(pi/2,0,0),cap=(0,0)) for k in range(4)]; m.tube([(1.5,-.1,1.2),(1.7,-.3,.6),(1.8,-.6,.05),(2.6,-.9,.03)],.025,'rubber',10); return m
@prop(1)
def Workbench(v):
    m=MB(910); [m.plank(2.6,.17,.06,(0,.1+k*.175,.86)) for k in range(4)]; [m.plank(.83,.09,.09,(x,y,.415),(0,pi/2,0)) for x in(-1.15,1.15) for y in(.1,.6)]; m.plank(2.4,.5,.03,(0,.35,.22)) ; m.box((.10,.10,.10),(-.9,.62,.94),'iron',b=.01); [m.box((.14,.05,.09),(-.9,.70+d,1.0),'iron',b=.008) for d in(-.06,.05)]; m.cyl(.012,.3,(-.9,.80,.97),(pi/2,0,0),'steel'); m.rod((-1.02,.93,.97),(-.78,.93,.97),.007,'steel'); m.box((2.6,.02,.8),(0,.01,1.6),'planks',b=.002)
    for k in range(9): x=-1.1+k*.27; L=m.r.uniform(.2,.38); m.rod((x,.04,1.8),(x,.04,1.8-L),.009,'wood' if k%2 else 'steel',8); m.box((.10 if k%3 else .05,.025,.035),(x,.04,1.8-L*(k%2)),'iron',b=.004)
    for k in range(6): m.box((m.r.uniform(.05,.2),m.r.uniform(.05,.15),m.r.uniform(.03,.1)),(m.r.uniform(-.6,1.1),m.r.uniform(.2,.55),.93),m.r.choice(['iron','steel','card']),(0,0,m.r.random()*3),b=.004)
    return m
@prop(1)
def ChimneyStack(v):   # 18 m brick stack
    m=MB(920); XB='clinker'; m.lathe([(1.15,0),(1.15,1.2),(1.05,1.25),(.72,17.2),(.82,17.3),(.82,17.8),(.70,18),(.55,18),(.55,17)],32,'clinker',cap=(0,0)); [m.lathe([(R:=1.06-.0207*z+.006,z),(R+.012,z),(R+.012,z+.08),(R,z+.08)],32,'iron',cap=(0,0)) for z in(3,6,9,12,15)]; [m.tube([(1.10-.0207*z,-.2,z),(1.28-.0207*z,-.2,z),(1.28-.0207*z,.2,z),(1.10-.0207*z,.2,z)],.012,'iron',6,1) for z in np.arange(2,17,.4)]; return m
@prop(1)
def RoofChimney(v): m=MB(925); m.box((.62,.62,1.9),(0,0,.95),'extconc',b=.02); m.box((.76,.76,.10),(0,0,1.9),'conc',b=.02); m.lathe([(.13,0),(.12,.4),(.10,.4),(.10,.1)],20,'soot',(0,0,1.95),cap=(1,0)); return m
@prop(1)
def RefuseContainer(v):
    m=MB(930); W,L,H=1.5,2.4,1.2
    for s in(-1,1): m.box((W,.05,H),(0,s*L/2,.15+H/2),'rustpaint',(s*-.08,0,0)); m.box((.05,L,H),(s*W/2,0,.15+H/2),'rustpaint'); [m.box((.05,.08,H),(s*(W/2+.04),y,.15+H/2),'rustpaint') for y in(-.8,0,.8)]
    m.box((W,L,.05),(0,0,.17),'rustpaint'); m.grid(lambda u,w:((u-.5)*W*.96,(w-.5)*L*.97,1.05+.25*math.sin(u*7)*math.sin(w*9)+.1*math.sin(u*23+w*17)),40,50,'rag'); [m.box((m.r.uniform(.1,.4),m.r.uniform(.1,.4),m.r.uniform(.05,.2)),(m.r.uniform(-.5,.5),m.r.uniform(-.9,.9),1.25+m.r.random()*.1),m.r.choice(['card','planks','galv','linen']),(m.r.random(),m.r.random(),m.r.random()*3)) for _ in range(26)]; return m
@prop(1)
def Podium(v): 
    m=MB(940); m.box((5,2.4,.8),(0,0,.4),'extconc',b=.02); [m.box((1.2,.3,.2+.2*k),(-3.1+0,-.9+.3*k,.1+.1*k),'extconc',b=.01) for k in range(4)]; rail(m,[(-2.4,1.1,.8),(2.4,1.1,.8),(2.4,-1.1,.8)]); m.box((.6,.45,1.1),(0,-.6,1.35),'wood',b=.01); m.rod((0,-.7,1.9),(0,-.72,2.15),.008,'steel'); m.lathe([(.02,0),(.03,.05),(.02,.09),(.001,.095)],14,'steel',(0,-.72,2.13)); m.grid(lambda u,w:((u-.5)*4.9,(w-.5)*2.3,.802+.03*max(0,math.sin(u*13)*math.sin(w*9))),40,20,'snow'); return m
@prop(1)
def Flagpole(v): m=MB(945); m.box((.9,.9,.5),(0,0,.25),'extconc',b=.02); m.lathe([(.07,.4),(.035,11),(.06,11.02),(.06,11.1),(.001,11.16)],16,'steel',cap=(0,0)); m.tube([(.08,0,1.2),(.09,.02,6),(.05,0,10.9)],.004,'rag',6); return m
@prop(3)
def Snowdrift(v):
    m=MB(950+v); L,W,H=[(5,1.5,.65),(3.4,1.7,.5),(4.2,1.2,.85)][v]; ph=v*2.1   # against a wall on +Y side
    m.grid(lambda u,w:((u-.5)*L,-(1-w)*W,(H*(math.sin(pi*u)**.6)*w**1.7*(1+.18*math.sin(u*11+ph))+.02*math.sin(u*23)*math.sin(w*9)-.02)),60,26,'snow'); return m
@prop(4)
def Icicles(v):  # 2.5 m eave strip
    m=MB(960+v); r=m.r; cs=[[-.7],[.2,.9],[-.1],[-.9,.5]][v]   # tight groups under a run-off point, bare eave between
    for c_ in cs:
        for _ in range([11,7,6,8][v]): d=r.gauss(0,.20); m.lathe([(.0006,-max(.05,r.uniform(.25,.8)*math.exp(-(d/.22)**2))),(.010,-.05),(.018,0)],7,'ice',(c_+d,r.uniform(-.02,.02),0),cap=(0,0),dent=.05)
    return m
@prop(1)
def FreightLiftCage(v):   # 5.1 x 5.1 shaft with gates, front -> +Y
    m=MB(970); S=2.45; [m.box((.12,.12,3.6),(sx*S,sy*S,1.8),'iron',b=.004) for sx in(-1,1) for sy in(-1,1)]
    for z in(.05,1.2,2.3,3.5): [m.box((2*S,.06,.06),(0,s*S,z),'iron') for s in(-1,1) if s<0 or z>2.2]; [m.box((.06,2*S,.06),(s*S,0,z),'iron') for s in(-1,1)]
    for k in range(41): x=-S+2*S*k/40; m.cyl(.006,3.4,(x,-S,1.8),mat='iron',seg=6); [m.cyl(.006,3.4,(s*S,x,1.8),mat='iron',seg=6) for s in(-1,1)]
    for k in range(9): x=-S+.12+k*.29; m.box((.03,.03,2.2),(x if k<8 else S-.1,S,1.15),'steel',b=.002); 
    for k in range(7): [m.box((.43,.008,.03),(-S+.27+k*.29,S+.02,.7+j*.9),'steel',(0,(-1)**j*.7,0),b=.001) for j in range(2)]
    m.box((4.4,4.4,.10),(0,0,.06),'planks',b=.005); m.box((4.4,.06,2.4),(0,-2.15,1.3),'green'); [m.box((.06,4.4,1.2),(s*2.15,0,.7),'green') for s in(-1,1)]; [m.rod((x,0,2.5),(x,0,3.9),.014,'steel') for x in(-.2,.2)]; m.box((4.5,.15,.2),(0,0,2.6),'iron'); [m.box((.05,.05,2.5),(s*2.1,0,1.3),'iron') for s in(-1,1)]; m.box((.16,.09,.34),(S+.0,S+.08,1.35),'bakelite',b=.01); [m.lathe([(.025,0),(.001,.02)],14,'red_led' if k==0 else 'white',(S,S+.125,1.44-.09*k),(-pi/2,0,0),cap=(0,0)) for k in range(3)]; return m
@prop(1)
def HandCart(v): m=MB(975); [m.plank(1.5,.16,.03,(0,-.33+k*.165,.55)) for k in range(5)]; [m.plank(1.5,.2,.025,(0,s*.42,.66),(pi/2,0,0)) for s in(-1,1)]; [m.tube([(-.1+.36*math.cos(t),s*.52,.37+.36*math.sin(t)) for t in[2*pi*k/28 for k in range(28)]],.022,'iron',8,1,True) for s in(-1,1)]; [m.rod((-.1,s*.52,.37),(-.1+.35*math.cos(a),s*.52,.37+.35*math.sin(a)),.012,'planks',6) for s in(-1,1) for a in np.arange(0,6.28,.63)]; m.cyl(.02,1.1,(-.1,0,.37),(pi/2,0,0),'iron'); [m.rod((.7,s*.35,.55),(1.6,s*.30,.72),.02,'planks',8) for s in(-1,1)]; [sack(m,(-.35+k*.6,0,.565),pi/2+.1*k,.7,.45,.24) for k in(0,1)]; return m
@prop(1)
def RoundColumn(v): m=MB(980); m.lathe([(.34,0),(.34,.25),(.27,.32),(.255,3.05),(.30,3.18),(.40,3.32),(.40,3.6)],36,'conc'); m.lathe([(.262,.32),(.262,1.42)],36,'green',cap=(0,0)); return m
@prop(1)
def SawnTimber(v): m=MB(985); [m.plank(2.6,.16,.05,(m.r.uniform(-.1,.1),-.4+(k%5)*.2,.05+(k//5)*.056),(0,0,m.r.uniform(-.03,.03))) for k in range(23)]; return m

@prop(1)
def PostDoorLeaf(v): m=MB(990); steeldoor(m,.835,2.12,'green',True,2); return m
@prop(1)
def TrianglePier(v):   # drawn on the hub plan, local coords, hypotenuse outwards
    m=MB(991); P=[(8.41-7.87,5.73-7.87),(9.47-7.87,9.47-7.87),(5.73-7.87,8.41-7.87)]
    for a,b in zip(P,P[1:]+P[:1]): wall(m,b,a,0,3.6,.06,ml='block',mr='conc',ext=(.0,.0),step=.6)
    for x,y in P: m.box((.12,.12,3.6),(x*.97,y*.97,1.8),'iron',(0,0,pi/4),b=.01)
    return m
