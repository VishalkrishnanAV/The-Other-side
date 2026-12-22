from props1 import *
def padlock(m,p,mt='brass'):
    m.push(p); m.box((.046,.02,.042),(0,0,-.021),mt,b=.005); m.tube([(-.015,0,-.002),(-.015,0,.022),(-.008,0,.034),(.008,0,.034),(.015,0,.022),(.015,0,-.002)],.0042,'steel',8,3); m.box((.004,.002,.012),(0,-.011,-.026),'black',b=0); m.pop()
@prop(5)
def CellDoor(v):
    """riveted steel leaf .80 x 1.95, hinge at origin, corridor side faces -Y"""
    m=MB(300+v); W,H,t=.80,1.95,.04; mt='doorsteel' if v==4 else 'doorblue'; cx=W/2; o=(v*.23+.1,v*.31)   # v4 = hero A107
    sx0,sx1,sz0,sz1=cx-.12,cx+.12,1.44,1.60; fx0,fx1,fz0,fz1=cx-.17,cx+.17,.84,.99   # inspection slot and food hatch
    def plate(x0,x1,z0,z1): 
        if x1-x0>1e-4 and z1-z0>1e-4: m.box((x1-x0,t,z1-z0),((x0+x1)/2,0,(z0+z1)/2),mt,b=0,off=(o[0]+(x0+x1)/4,o[1]+(z0+z1)/4))
    plate(0,W,.01,fz0); plate(0,fx0,fz0,fz1); plate(fx1,W,fz0,fz1); plate(0,W,fz1,sz0); plate(0,sx0,sz0,sz1); plate(sx1,W,sz0,sz1); plate(0,W,sz1,H)
    def strap(x0,z0,x1,z1,w,ny=1,s=-1,n=None):
        L=math.hypot(x1-x0,z1-z0); hor=abs(x1-x0)>abs(z1-z0); m.box((L if hor else w,.007,w if hor else L),((x0+x1)/2,s*(t/2+.0035),(z0+z1)/2),mt,b=.0015); n=n or max(2,int(L/.13))
        for k in range(n): q=(k+.5)/n; m.rivet((x0+(x1-x0)*q+m.r.uniform(-.002,.002),s*(t/2+.007),z0+(z1-z0)*q),.0085,'y',mt,s)
    for s in(-1,1):
        strap(.03,.02,.03,H,.055,s=s); strap(W-.03,.02,W-.03,H,.055,s=s); strap(.06,H-.03,W-.06,H-.03,.055,s=s); strap(.06,.045,W-.06,.045,.06,s=s); strap(.06,1.27,W-.06,1.27,.05,s=s); strap(.06,.52,W-.06,.52,.05,s=s)
        for a,b,c,d in((sx0-.02,sz0-.02,sx1+.02,sz0-.02),(sx0-.02,sz1+.02,sx1+.02,sz1+.02)): strap(a,b,c,d,.04,s=s,n=4)
        for x in(sx0-.02,sx1+.02): strap(x,sz0,x,sz1,.04,s=s,n=2)
    for k in range(5): m.cyl(.0075,sz1-sz0,(sx0+.04+k*.04,0,(sz0+sz1)/2),mat='iron',seg=10)
    # sliding shutter in runners
    sh=[0,.27,.13,.27,.27][v]; m.box((.27,.004,sz1-sz0+.02),(cx+sh*.0+(.0 if v==0 else -.0),-t/2-.013,(sz0+sz1)/2-(0 if v==0 else sh*.72)),mt,b=.001); m.tube([(cx-.03,-t/2-.016,(sz0+sz1)/2-(0 if v==0 else sh*.72)),(cx-.03,-t/2-.035,(sz0+sz1)/2-(0 if v==0 else sh*.72)),(cx+.03,-t/2-.035,(sz0+sz1)/2-(0 if v==0 else sh*.72)),(cx+.03,-t/2-.016,(sz0+sz1)/2-(0 if v==0 else sh*.72))],.004,'steel',8,2)
    # food hatch: real .34 x .15 opening. flap, latch, bolt and padlock are separate objects, see props4
    m.box((.40,.09,.006),(cx,-t/2-.045,fz0-.012),mt,b=.002); m.box((.40,.07,.006),(cx,t/2+.035,fz0-.012),mt,b=.002)
    for x in(fx0-.012,fx1+.012): m.box((.02,t+.012,fz1-fz0+.05),(x,0,(fz0+fz1)/2),mt,b=.002)
    for z_ in(fz0-.006,fz1+.012): m.box((.38,t+.012,.018),(cx,0,z_),mt,b=.002)
    z=1.10; m.box((.20,.008,.09),(W-.13,-t/2-.004,z),mt,b=.002)
    for x in(W-.20,W-.12,W-.045): m.box((.022,.010,.05),(x,-t/2-.012,z),'iron',b=.002); m.box((.022,.030,.010),(x,-t/2-.022,z+.02),'iron',b=.002); m.box((.022,.030,.010),(x,-t/2-.022,z-.02),'iron',b=.002)
    m.tube([(W-.185,-t/2-.004,z-.055),(W-.185,-t/2-.045,z-.055),(W-.165,-t/2-.05,z-.055)],.005,'steel',8)
    m.tube([(W-.075,-t/2,1.36),(W-.075,-t/2-.045,1.365),(W-.075,-t/2-.045,1.50),(W-.075,-t/2,1.505)],.008,'steel',10,3)   # pull handle
    m.lathe([(.022,0),(.022,.005),(.014,.007)],20,'steel',(W-.07,-t/2,.99),(pi/2,0,0)); m.box((.006,.002,.02),(W-.07,-t/2-.0078,.985),'black',b=0)
    for z in(.25,1.0,1.72):
        m.box((.24,.009,.05),(.11,-t/2-.011,z),'iron',b=.002); m.cyl(.014,.10,(-.005,-t/2-.008,z),mat='iron',seg=14)
        for x in(.06,.13,.20): m.rivet((x,-t/2-.0155,z),.008,'y','iron',-1)
    return m
@prop(2)
def CellDoorFrame(v):   # opening .84 x 1.98 through a .20 wall, centre bottom origin
    m=MB(310+v); dm=['doorblue','doorsteel'][v] 
    for s in(-1,1):
        m.box((.02,.215,1.98),(s*.41,0,.99),dm,b=.002); m.box((.055,.008,2.03),(s*.4425,-.106,1.015),dm,b=.002); m.box((.018,.03,1.96),(s*.392,-.045,.98),dm,b=.002)
        for z in(.2,.75,1.3,1.85): m.rivet((s*.445,-.110,z),.007,'y',dm,-1)
    m.box((.80,.215,.02),(0,0,1.97),dm,b=.002); m.box((.94,.008,.055),(0,-.106,2.005),dm,b=.002); m.box((.80,.215,.014),(0,0,.005),'steel',b=.004); m.box((.05,.05,.12),(.43,-.128,1.10),'iron',b=.004); return m
@prop(3)
def CellWindow(v):   # 1.26 x .55, centre, inside faces +Y, wall .35 thick beyond at -Y
    m=MB(320+v); W,H=1.26,.55; m.box((W-.02,.05,.045),(0,-.10,H/2-.025),'planks',b=.004); m.box((W-.02,.05,.045),(0,-.10,-H/2+.025),'planks',b=.004)
    for x in(-W/2+.03,-.21,.21,W/2-.03): m.box((.045,.05,H-.06),(x,-.10,0),'planks',b=.004)
    for k in range(3):
        x=-.41+k*.41; 
        if v==2 and k==1: m.box((.40,.02,H-.06),(x,-.09,0),'planks',b=.002); continue
        m.box((.385,.004,H-.08),(x,-.10,0),'frost',b=0)
        if v!=1 or k!=0: m.grid(lambda a,b:(x-.19+a*.38,-.085,-H/2+.045+b*(.05+.045*math.sin(a*pi*3+k)**2)),14,3,'snow')
    for k in range(9): m.cyl(.009,H+.04,(-W/2+.10+k*(W-.2)/8,-.02,0),mat='iron',seg=10)
    for z in(-.14,.14): m.box((W+.03,.007,.028),(0,-.02,z),'iron',b=.001)
    m.grid(lambda a,b:((a-.5)*(W-.02),-.08+b*.17,-H/2+.004+.028*(1-b)**.6*(.55+.45*math.sin(a*13+v)*math.sin(a*5))*(1 if v<2 else .5)),40,8,'snow')
    for i in range(9): x=m.r.uniform(-.55,.55); m.lathe([(.0005,-m.r.uniform(.03,.10)),(.004,-.01),(.007,0)],7,'ice',(x,-.05,H/2-.045),cap=(0,0))
    return m
@prop(1)
def GrilleGate(v):   # full gallery screen 2.5 x 2.9 with a leaf standing open into the gallery (+Y)
    m=MB(330); W,H=2.52,2.88
    def bars(x0,x1,z0,z1,y=0):
        n=round((x1-x0)/.115)
        for k in range(1,n): m.cyl(.0095,z1-z0,(x0+(x1-x0)*k/n,y,(z0+z1)/2),mat='iron',seg=10)
        for z in np.linspace(z0,z1,max(2,round((z1-z0)/.5)+1)): m.box((x1-x0,.010,.045),((x0+x1)/2,y,z),'iron',b=.0015)
    for x in(-W/2+.025,-.55,.55,W/2-.025): m.box((.05,.05,H),(x,0,H/2),'iron',b=.004)
    m.box((W,.05,.05),(0,0,H-.025),'iron',b=.004); m.box((1.1,.05,.05),(0,0,2.16),'iron',b=.004); bars(-W/2+.04,-.55,.04,H-.05); bars(.55,W/2-.04,.04,H-.05); bars(-.55,.55,2.18,H-.05)
    m.push((-.53,.035,0),(0,0,1.45)); 
    for x in(.03,1.03): m.box((.045,.04,2.06),(x,0,1.07),'iron',b=.004)
    bars(.03,1.03,.06,2.10); m.box((.14,.05,.2),(.95,0,1.08),'green',b=.005); m.box((.05,.012,.02),(1.05,0,1.08),'steel'); m.tube([(.95,.02,1.02),(.95,.07,1.02),(.95,.07,1.14),(.95,.02,1.14)],.008,'steel',8,3); m.box((.004,.054,.02),(.95,0,1.07),'black',b=0); m.pop()
    for z in(.3,1.1,1.9): m.cyl(.018,.12,(-.545,.035,z),mat='iron',seg=12)
    return m
def steeldoor(m,W,H,mt='green',win=True,ribs=2,t=.045):
    m.box((W,t,H),(W/2,0,H/2+.01),mt,b=.003)
    for s in(-1,1):
        for x in(.04,W-.04): m.box((.06,.006,H-.02),(x,s*(t/2+.003),H/2),mt,b=.0015)
        for z in np.linspace(.05,H-.04,ribs+2): m.box((W-.14,.006,.06),(W/2,s*(t/2+.003),z),mt,b=.0015)
        for x in(.04,W-.04):
            for z in np.arange(.1,H,.16): m.rivet((x,s*(t/2+.006),z),.007,'y',mt,s)
        if win: m.box((.26,.006,.34),(W/2,s*(t/2+.004),1.55),'iron',b=.002); m.box((.20,.004,.28),(W/2,s*(t/2+.0055),1.55),'frost',b=0); [m.cyl(.005,.28,(W/2-.06+.06*k,s*(t/2+.011),1.55),mat='iron',seg=8) for k in range(3)]
        m.tube([(W-.10,s*t/2,.98),(W-.10,s*(t/2+.05),.98),(W-.10,s*(t/2+.05),1.14),(W-.10,s*t/2,1.14)],.009,'steel',10,3); m.lathe([(.024,0),(.024,.005),(.015,.007)],18,'steel',(W-.10,s*t/2,.90),(-s*pi/2,0,0))
    for z in(.25,1.05,1.85): m.cyl(.014,.11,(-.004,-t/2-.004,z),mat='iron',seg=12)
@prop(2)
def RoomDoor(v): m=MB(340+v); steeldoor(m,1.29,2.12,['green','rustpaint'][v],v==0); return m
@prop(1)
def RoomDoorFrame(v):  # 1.35 x 2.15 through .2 wall
    m=MB(345)
    for s in(-1,1): m.box((.025,.22,2.15),(s*.6625,0,1.075),'green',b=.003); m.box((.07,.01,2.22),(s*.70,-.108,1.11),'green',b=.002); m.box((.07,.01,2.22),(s*.70,.108,1.11),'green',b=.002)
    m.box((1.30,.22,.025),(0,0,2.1375),'green',b=.003); 
    for y in(-.108,.108): m.box((1.47,.01,.07),(0,y,2.185),'green',b=.002)
    m.box((1.3,.22,.015),(0,0,.004),'steel',b=.004); return m
@prop(1)
def GateALeaf(v):   # one leaf of the double heavy gate 1.80 x 2.75
    m=MB(350); W,H=1.80,2.78; steeldoor(m,W,H,'rustpaint',False,3,.10)
    for s in(-1,1):
        for a in(0,1): L=math.hypot(W-.2,1.1); m.box((L,.02,.07),(W/2,s*.062,.72+a*1.32),'rustpaint',(0,(-1)**a*math.atan2(1.1,W-.2),0),b=.003)
        m.box((W-.05,.04,.11),(W/2,s*.075,1.22),'iron',b=.006); m.lathe([(.02,0),(.02,.05)],16,'steel',(W/2,s*.09,1.62),(-s*pi/2,0,0)); q=[(.17*math.cos(t),.17*math.sin(t)) for t in[2*pi*k/26 for k in range(26)]]; m.tube([(W/2+x,s*.15,1.62+z) for x,z in q],.012,'steel',10,1,True); [m.rod((W/2,s*.145,1.62),(W/2+.17*math.cos(a),s*.15,1.62+.17*math.sin(a)),.008,'steel') for a in np.arange(0,6.2,2*pi/5)]
    return m
@prop(1)
def GateAFrame(v):  # passage 3.5 x 3.2
    m=MB(355)
    for s in(-1,1): m.box((.16,.30,3.2),(s*1.90,0,1.6),'rustpaint',b=.006); [m.rivet((s*1.90,q*.15,z),.013,'y','rustpaint',q) for z in np.arange(.15,3.2,.22) for q in(-1,1)]
    m.box((3.96,.30,.34),(0,0,2.99),'rustpaint',b=.006); m.box((3.64,.05,.02),(0,0,.006),'steel'); m.cyl(.09,.10,(0,-.20,3.02),(pi/2,0,0),'iron'); m.lathe([(.07,0),(.07,.05),(.05,.09),(.001,.10)],20,'red_led',(0,-.25,3.02),(pi/2,0,0),cap=(0,0)); atlasquad(m,'room_gate',.9,(1.05,-.153,3.0)); atlasquad(m,'stop',.42,(-1.1,-.153,2.99)); return m
@prop(1)
def YardDoorLeaf(v): m=MB(357); steeldoor(m,1.0,2.4,'rustpaint',True,3,.06); return m
# ---------------------------------------------------------------- furniture and equipment
def books(m,x0,x1,y,z,h=.24,mt=('card','leather','red','paper','green')):
    x=x0
    while x<x1-.05: w=m.r.uniform(.022,.05); hh=h*m.r.uniform(.8,1.05); m.box((w-.002,.18*m.r.uniform(.8,1),hh),(x+w/2,y,z+hh/2),m.r.choice(mt),(0,m.r.uniform(-.05,.05) if m.r.random()<.3 else 0,0),b=.002); x+=w
@prop(3)
def Lockers(v):   # row of 4, wall at y=0, faces +Y, total 2.2 x .5
    m=MB(360+v)
    for k in range(4):
        x=-.825+k*.55; m.box((.545,.48,1.85),(x,.24,1.0),'green',b=.004); m.box((.545,.44,.09),(x,.23,.045),'green',b=.003); op=v==1 and k==2
        if op: m.box((.48,.01,1.72),(x,.476,1.0),'black',b=0)
        m.push((x-.25,.487,1.0),(0,0,1.25 if op else 0)); m.box((.50,.014,1.74),(.25,0,0),'green',b=.003)
        for q in range(5): 
            for zz in(.62,-.72): m.box((.20,.004,.008),(.25,.008,zz+q*.025),'black',b=0)
        m.box((.02,.03,.10),(.46,.015,0),'steel',b=.004); m.box((.09,.002,.05),(.25,.009,.5),'paper',b=0); m.pop()
        if v==2 and k%2: padlock(m,(x+.21,.51,.96))
    return m
@prop(5)
def Shelving(v):   # 2.2 x .55 steel rack. 0 archive 1 confiscated goods 2 food sacks 3 linen 4 empty-ish kit
    m=MB(370+v); r=m.r; Z=[.12,.62,1.12,1.62,2.05]
    for sx in(-1,1):
        for y in(.03,.52): m.box((.035,.035,2.1),(sx*1.08,y,1.05),'iron',b=.002)
    for z in Z: m.box((2.2,.55,.022),(0,.275,z),'planks' if v==2 else 'iron',b=.002)
    for z in Z[:-1]:
        x=-1.0
        while x<.9:
            if v==0: w=r.uniform(.3,.6); books(m,x,min(x+w,1.02),.27,z+.012,.3); x+=w+r.uniform(.0,.12)
            elif v==1:
                q=r.random(); 
                if q<.35: w=.34; m.box((w,.36,.2),(x+w/2,.27,z+.115),'card',(0,0,r.uniform(-.1,.1)),b=.004); m.box((.1,.002,.06),(x+w/2,.453,z+.12),'paper',b=0)
                elif q<.6: w=.42; m.box((w,.3,.26),(x+w/2,.27,z+.145),'leather',b=.02); m.tube([(x+w/2-.06,.27,z+.27),(x+w/2-.05,.27,z+.31),(x+w/2+.05,.27,z+.31),(x+w/2+.06,.27,z+.27)],.008,'leather',8); [m.box((.03,.012,.04),(x+w/2+s*.12,.425,z+.2),'brass',b=.003) for s in(-1,1)]
                elif q<.8: w=.3; [m.box((.10,.27,.09),(x+.08+k*.12,.3,z+.06),'leather',(0,0,r.uniform(-.1,.1)),b=.03) for k in(0,1)]
                else: w=.36; [m.box((.3,.3,.04),(x+w/2,.27,z+.032+k*.04),r.choice(['wool','cotton','linen','canvas']),(0,0,r.uniform(-.06,.06)),b=.015) for k in range(r.randint(2,6))]
                x+=w+.06
            elif v==2:
                w=.52; 
                if r.random()<.8:
                    for k in range(r.choice([1,1,2])): sack(m,(x+w/2,.27,z+.011+k*.17),r.uniform(-.1,.1),.5,.36,.2)
                x+=w+.03
            elif v==3: w=.42; [m.box((.38,.36,.035),(x+w/2,.27,z+.03+k*.036),r.choice(['cotton','cotton','linen']),(0,0,r.uniform(-.04,.04)),b=.013) for k in range(r.randint(1,10))]; x+=w
            else: 
                w=.3
                if r.random()<.45: m.cyl(.10,.24,(x+.14,.27,z+.131),mat=r.choice(['green','galv','iron']),seg=24); m.lathe([(.104,0),(.104,.012),(.001,.014)],24,'steel',(x+.14,.27,z+.245),cap=(0,0))
                elif r.random()<.4: m.box((.26,.34,.18),(x+.14,.27,z+.1),'planks',b=.004)
                x+=w
    return m
def sack(m,p,rz=0,L=.62,W=.40,H=.22,mat='burlap'):
    ph=[m.r.uniform(0,6) for _ in range(4)]
    def g(sg):
        def f(u,w):
            x=2*u-1;y=2*w-1; e=max(0,(1-abs(x)**3)*(1-abs(y)**3)); z=H*.5*e**.45*(1+.10*math.sin(5*x+ph[0])*math.sin(4*y+ph[1])); return (x*L/2*(1-.07*y*y),y*W/2*(1-.10*x*x),max(0,H*.42+sg*z*(1 if sg>0 else .84)+.006*math.sin(17*x+ph[2])*math.sin(13*y+ph[3])*e))
        return f
    m.push(p,(0,0,rz)); m.grid(g(1),22,16,mat,uv=lambda u,w,q:(u*L,w*W)); m.grid(lambda u,w:g(-1)(1-u,w),22,16,mat,uv=lambda u,w,q:(u*L,w*W)); 
    for s in(-1,1): m.tube([(s*L/2*(1-.07*(2*t-1)**2),(t-.5)*W*.9,H*.42) for t in[k/6 for k in range(7)]],.008,mat,6,2)
    m.pop()
@prop(3)
def SackPile(v):
    m=MB(380+v); r=m.r
    for z,n in enumerate([(3,2,1),(2,2),(4,3,2)][v]):
        for i in range(n): sack(m,((i-(n-1)/2)*.46+r.uniform(-.03,.03),.3+r.uniform(-.04,.04),z*.185),pi/2+r.uniform(-.12,.12))
    return m
@prop(1)
def Desk(v):   # 1.5 x .75 varnished desk, user sits at +Y
    m=MB(390); m.box((1.5,.75,.035),(0,0,.755),'deskwood',b=.006)
    for s in(-1,1):
        m.box((.40,.68,.735),(s*.52,0,.3675),'deskwood',b=.004)
        for k in range(3): m.box((.35,.018,.19),(s*.52,.345,.17+k*.21),'deskwood',b=.005); m.box((.09,.016,.014),(s*.52,.362,.18+k*.21),'brass',b=.004)
    m.box((.64,.018,.5),(0,-.32,.48),'deskwood',b=.003); m.box((.7,.5,.003),(0,.05,.7745),'leather',b=.001); return m
@prop(3)
def DeskClutter(v):
    m=MB(400+v); r=m.r; docs=[('doc_log','doc_register'),('doc_visit','doc_parcel'),('doc_register','doc_rules')][v]
    for i in range(4): m.push((-.28+i*.17+r.uniform(-.03,.03),r.uniform(-.1,.12),.001+.0012*i),(-pi/2,0,r.uniform(-.5,.5))); m.pop(); atlasquad(m,docs[i%2],.205,(-.28+i*.17,r.uniform(-.1,.12),.0015+.0012*i),(-pi/2,0,r.uniform(-.5,.5)))
    m.box((.24,.32,.035),(.45,0,.018),'card',(0,0,.2),b=.003); m.box((.23,.31,.03),(.45,.01,.05),'leather',(0,0,.05),b=.003); m.cyl(.003,.17,(.1,.13,.006),(pi/2,0,.9),'black',8)
    m.lathe([(.033,0),(.036,.05),(.034,.05),(.031,.006),(.001,.006)],20,'glass',(-.5,.1,.0),cap=(1,0)); m.lathe([(.055,0),(.06,.02),(.052,.022),(.045,.008),(.001,.008)],24,'steel',(-.52,-.12,0),cap=(1,0)); [m.cyl(.004,.035,(-.52+.02*k,-.12+.01*k,.018),(1.2,0,k*1.3),'white',8) for k in(-1,0,1)]
    m.lathe([(.075,0),(.075,.012),(.02,.02)],28,'green',(.66,-.2,0)); m.tube([(.66,-.2,.015),(.66,-.2,.22),(.64,-.17,.34),(.58,-.10,.38)],.007,'steel',10); m.lathe([(.022,.0),(.03,-.03),(.085,-.10),(.083,-.10),(.026,-.028)],28,'green',(.565,-.085,.40),(.35,-.35,0),cap=(1,0)); m.lathe([(.001,-.095),(.025,-.08),(.018,-.04)],16,'bulb',(.565,-.085,.40),(.35,-.35,0),cap=(0,0)); return m
@prop(1)
def Typewriter(v):
    m=MB(410); m.box((.34,.32,.07),(0,0,.04),'green',b=.012); m.box((.32,.15,.10),(0,-.07,.12),'green',b=.02); m.cyl(.021,.36,(0,-.10,.185),(0,pi/2,0),'rubber',20); [m.cyl(.024,.02,(s*.19,-.10,.185),(0,pi/2,0),'bakelite',18) for s in(-1,1)]
    for r_ in range(4):
        for k in range(10): x=-.126+k*.028+r_*.004; y=.05+r_*.028; m.rod((x,y,.07),(x,y,.105-r_*.012),.0018,'steel',6); m.cyl(.0095,.005,(x,y,.107-r_*.012),mat='bakelite',seg=12)
    atlasquad(m,'doc_log',.21,(0,-.125,.30),(-.18,0,pi)); atlasquad(m,'doc_log',.21,(0,-.123,.30),(.18,0,0)); return m
@prop(2)
def FilingCabinet(v):   # wall y=0
    m=MB(420+v); m.box((.46,.60,1.32),(0,.30,.66),'green',b=.004)
    for k in range(4): d=.22 if v==1 and k==2 else 0; m.box((.42,.018+d,.29),(0,.605+d/2,.18+k*.315),'green',b=.004); m.box((.12,.02,.018),(0,.622+d,.18+k*.315),'steel',b=.005); m.box((.08,.002,.035),(0,.616+d,.25+k*.315),'paper',b=0)
    return m
@prop(1)
def FieldRadio(v):
    m=MB(430); m.box((.52,.30,.34),(0,0,.17),'green',b=.012); m.box((.48,.006,.30),(0,.152,.17),'iron',b=.003); 
    for x,z,R in((-.15,.24,.045),(.0,.24,.045)): m.lathe([(R,0),(R,.01),(R-.008,.012),(.001,.012)],28,'paper',(x,.154,z),(-pi/2,0,0),cap=(0,0)); m.box((.002,.002,R*1.4),(x,.168,z+.006),'black',(0,.5,0),b=0)
    for x,z in((-.18,.09),(-.10,.09),(-.02,.09),(.06,.09),(.14,.09)): m.lathe([(.02,0),(.018,.02),(.001,.021)],18,'bakelite',(x,.154,z),(-pi/2,0,0),cap=(0,0))
    for k in range(6): m.box((.12,.003,.006),(.16,.156,.20+k*.018),'black',b=0)
    m.tube([(.2,.16,.09),(.24,.22,.02),(.32,.2,.008),(.40,.16,.02)],.005,'rubber',8); m.lathe([(.022,0),(.028,.02),(.026,.07),(.015,.09)],16,'bakelite',(.40,.12,.02),(-pi/2,0,0)); m.lathe([(.004,0),(.0015,.9)],8,'steel',(-.22,-.1,.34)); return m
def rifle(m,p,r):
    m.push(p,r)   # generic service rifle, muzzle +Z
    m.cyl(.009,.42,(0,0,.62),mat='black',seg=12); m.cyl(.007,.24,(0,.024,.52),mat='black',seg=10); m.box((.035,.05,.22),(0,.012,.44),'wood',b=.01); m.box((.036,.062,.26),(0,.0,.21),'black',b=.006); m.box((.03,.018,.03),(0,.02,.72),'black'); m.box((.006,.03,.03),(0,.035,.80),'black',b=.001)
    m.tube([(0,-.03,.24),(0,-.09,.255),(0,-.145,.29),(0,-.19,.34)],.0165,'black',8); m.box((.028,.05,.09),(0,-.05,.10),'wood',(.35,0,0),b=.01); m.push((0,-.008,.0),(0,0,0)); m.box((.038,.06,.10),(0,-.008,.04),'wood',b=.012); m.box((.038,.10,.16),(0,-.028,-.08),'wood',(-.10,0,0),b=.014); m.pop(); m.tube([(0,-.03,.17),(0,-.062,.17),(0,-.062,.12),(0,-.03,.12)],.003,'black',6); m.tube([(.02,.03,.55),(.035,.02,.35),(.03,.03,.1),(.02,-.0,-.12)],.007,'canvas',6); m.pop()
@prop(1)
def RifleRack(v):   # wall y=0, 2.4 wide, 10 rifles behind a locked bar
    m=MB(440); m.plank(2.4,.32,.04,(0,.2,.10)); m.plank(2.4,.10,.04,(0,.08,.95),(pi/2,0,0)); m.plank(2.4,.12,.035,(0,.16,.92))
    for s in(-1,1): m.plank(1.35,.30,.04,(s*1.2,.18,.70),(0,pi/2,0))
    for k in range(10): 
        if k==6: continue
        rifle(m,(-1.03+k*.228,.20,.30),(.06,0,0))
    m.box((2.42,.012,.035),(0,.28,.78),'steel'); padlock(m,(1.12,.30,.765)); return m
@prop(1)
def AmmoCrates(v):
    m=MB(450)
    for i,(x,z,a) in enumerate(((-.3,0,.05),(.3,0,-.04),(-.05,.24,.12))):
        m.push((x,.25,z),(0,0,a)); m.box((.54,.36,.20),(0,0,.115),'canvas' if 0 else 'green',b=.004); m.box((.56,.38,.03),(0,0,.225),'green',b=.004); [m.box((.03,.012,.06),(q*.16,.19,.2),'steel',b=.003) for q in(-1,1)]; m.box((.56,.05,.02),(0,.12,.01),'planks'); m.box((.56,.05,.02),(0,-.12,.01),'planks'); [m.tube([(q*.275,-.06,.14),(q*.31,-.03,.11),(q*.31,.03,.11),(q*.275,.06,.14)],.006,'rag',6) for q in(-1,1)]; atlastext(m,'762',.07,(0,.1815,.10),(0,0,pi),mat='paint_white'); m.pop()
    return m
@prop(1)
def RestraintChair(v):   # bolted interrogation chair with leather straps
    m=MB(460)
    for sx in(-1,1):
        m.box((.05,.05,1.25),(sx*.25,-.24,.625),'iron',b=.004); m.box((.05,.05,.70),(sx*.25,.24,.35),'iron',b=.004); m.plank(.56,.09,.035,(sx*.25,0,.71),(0,0,pi/2)); m.box((.14,.14,.008),(sx*.25,.24,.004),'iron'); m.box((.14,.14,.008),(sx*.25,-.24,.004),'iron')
        [m.cyl(.011,.02,(sx*.25+a*.05,q*.24+b*.05,.016),mat='steel',seg=6) for q in(-1,1) for a in(-1,1) for b in(-1,1)]
        for y,z,R in((.14,.725,.055),(-.08,.725,.055)): m.tube([(sx*.25+R*1.05*math.cos(t),y,z+R*1.0*math.sin(t)) for t in np.linspace(0,pi,9)],.006,'leather',8); 
        m.tube([(sx*.25+.055*math.cos(t),.27+.05*math.sin(t),.16) for t in np.linspace(0,2*pi,12)[:-1]],.007,'leather',8,1,True); m.box((.05,.01,.03),(sx*.25,.32,.16),'steel')
        m.box((.05,.44,.04),(sx*.25,0,.42),'iron')
    for k in range(4): m.plank(.5,.115,.03,(0,-.17+k*.12,.455))
    for z in(.72,.88,1.04,1.18): m.plank(.5,.10,.025,(0,-.225,z),(pi/2,0,0))
    m.tube([(-.27,-.2,.95),(-.2,-.05,.93),(-.02,.03,.80),(.12,.05,.55),(.18,.1,.48)],.012,'leather',8); return m
@prop(1)
def CeilingChain(v):   # hoist hook, origin at ceiling
    m=MB(470); m.box((.2,.2,.012),(0,0,-.006),'iron'); m.tube([(0,-.03,-.01),(0,-.03,-.06),(0,.03,-.06),(0,.03,-.01)],.009,'iron',8)
    for k in range(26):
        z=-.075-k*.044; a=(k%2)*pi/2; c,s=math.cos(a),math.sin(a); m.tube([(.011*math.cos(t)*c,.011*math.cos(t)*s,z+.027*math.sin(t)) for t in[2*pi*i/12 for i in range(12)]],.0042,'iron',6,1,True)
    z=-.075-26*.044; m.tube([(0,0,z+.02),(0,0,z-.04),(.035,0,z-.08),(.03,0,z-.13),(-.01,0,z-.15),(-.045,0,z-.12),(-.045,0,z-.09)],lambda t:.010-.005*t,'steel',10); return m
@prop(1)
def WaterTrough(v):
    m=MB(480); m.box((1.7,.75,.06),(0,0,.03),'conc'); 
    for s in(-1,1): m.box((1.7,.09,.62),(0,s*.33,.36),'tilewall',b=.01); m.box((.09,.57,.62),(s*.805,0,.36),'tilewall',b=.01); m.box((1.72,.11,.03),(0,s*.33,.685),'conc',b=.01); m.box((.11,.57,.03),(s*.805,0,.685),'conc',b=.01)
    m.box((1.52,.57,.01),(0,0,.52),'water',b=0); m.tube([(-.7,-.40,1.5),(-.7,-.40,1.05),(-.7,-.36,1.0),(-.7,-.18,.98),(-.7,-.14,.88)],.016,'pipe',12); m.lathe([(.035,0),(.035,.012)],8,'brass',(-.7,-.30,1.03)); return m
@prop(4)
def ExamBed(v):   # 1.1 x 2.12 in plan, length along Y
    m=MB(490+v); W,L=.78,2.0   # v0 made, v1 sheet turned down, v2 folded cover at the foot, v3 bare springs
    for sx in(-1,1):
        for sy in(-1,1): m.cyl(.018,.68,(sx*W*.45,sy*L*.44,.34),mat='enamelL',seg=12)
        m.cyl(.016,L*.88,(sx*W*.45,0,.62),(pi/2,0,0),'enamelL',12); m.cyl(.012,L*.88,(sx*W*.45,0,.2),(pi/2,0,0),'enamelL',12)
    for s in(-1,1): m.cyl(.012,W*.9,(0,s*L*.44,.2),(0,pi/2,0),'enamelL',12); m.tube([(-W*.45,s*L*.44,.62),(-W*.45,s*L*.44,.95+.1*(s<0)),(W*.45,s*L*.44,.95+.1*(s<0)),(W*.45,s*L*.44,.62)],.016,'enamelL',12,3)
    if v==3:
        for k in range(15): m.cyl(.004,W*.88,(0,-L*.42+k*L*.06,.63),(0,pi/2,0),'steel',6)
        for k in range(6): m.cyl(.003,L*.86,(-W*.36+k*W*.144,0,.635),(pi/2,0,0),'steel',6)
        return m
    m.box((W,L*.93,.10),(0,0,.70),'linen',b=.03); m.push((0,-.72,.75)); sack(m,(0,0,0),0,.5,.32,.12,'linen'); m.pop()
    if v==0: m.grid(lambda u,w:((u-.5)*W*1.06,-.25+w*1.1,.778+.012*math.sin(u*9+w*6)+.008*math.sin(w*23+u*4)-(.0 if .04<u<.96 else .16)),50,50,'wool')
    if v==1: m.grid(lambda u,w:((u-.5)*W*1.05+.10*w*(1-u)*w,-.05+w*.95-.38*u*(1-w)**3,.775+.03*(1-w)**4+.012*math.sin(u*13+w*9)+.008*math.sin(w*19)-(.0 if .05<u<.95 else .15)),44,44,'linen'); m.tube([(-.36,-.07,.80),(-.1,-.2,.82),(.2,-.33,.82),(.4,-.40,.78)],.028,'linen',10)
    if v==2: [m.box((.50,.32-.01*k,.024),(.01*k,.70,.765+k*.025),'wool',(0,0,.03*(k%2)),b=.011) for k in range(4)]
    return m
@prop(1)
def MedicineCabinet(v):
    m=MB(500); m.box((.9,.02,1.7),(0,.01,.95),'enamelL'); 
    for s in(-1,1): m.box((.02,.36,1.7),(s*.44,.19,.95),'enamelL')
    for z in(.11,.5,.86,1.2,1.5,1.79): m.box((.9,.36,.018),(0,.19,z),'enamelL')
    for s in(-1,1): 
        for z in(.13,1.78): m.box((.43,.02,.04),(s*.22,.38,z),'enamelL')
        for x in(.03,.41): m.box((.035,.02,1.66),(s*x,.38,.95),'enamelL')
        m.box((.36,.004,1.6),(s*.22,.38,.95),'glass',b=0)
    r=m.r
    for z in(.51,.87,1.21,1.51):
        for i in range(r.randint(2,5)): x=r.uniform(-.38,.38);h=r.uniform(.07,.14); R=r.uniform(.018,.032); m.lathe([(R,0),(R,h*.7),(R*.45,h*.82),(R*.45,h)],14,'glass',(x,r.uniform(.1,.3),z)); m.lathe([(R*1.01,h*.15),(R*1.01,h*.5)],14,'paper',(x,.2,z),cap=(0,0)); 
    for x in(-.38,.38): m.box((.04,.3,.1),(x,.19,.05),'enamelL')
    return m
@prop(1)
def IVStand(v):
    m=MB(510); m.rod((0,0,.05),(0,0,1.8),.010,'steel',12); [m.tube([(0,0,.12),(.14*math.cos(a),.14*math.sin(a),.10),(.24*math.cos(a),.24*math.sin(a),.02)],.010,'steel',8) for a in(0,2.1,4.2)]; m.tube([(-.12,0,1.76),(-.10,0,1.80),(0,0,1.80),(.10,0,1.80),(.12,0,1.76)],.005,'steel',8); m.lathe([(.001,0),(.03,.02),(.034,.05),(.034,.15),(.02,.17),(.012,.19)],18,'glass',(.12,0,1.55),cap=(0,1)); m.tube([(.12,0,1.55),(.13,.02,1.2),(.08,.04,.9),(.02,.02,1.1)],.003,'rubber',6); return m
@prop(1)
def InstrumentTrolley(v):
    m=MB(520); [m.cyl(.011,.82,(sx*.3,sy*.2,.45),mat='enamelL',seg=10) for sx in(-1,1) for sy in(-1,1)]; [m.box((.66,.46,.015),(0,0,z),'enamelL',b=.005) for z in(.3,.84)]; [m.lathe([(.03,-.012),(.03,.012)],16,'rubber',(sx*.3,sy*.2,.03),(pi/2,0,0)) for sx in(-1,1) for sy in(-1,1)]
    m.box((.3,.2,.02),(-.1,0,.86),'steel',b=.008); [m.box((.012,.16,.004),(-.2+k*.035,0,.873),'steel',(0,0,m.r.uniform(-.2,.2)),b=.001) for k in range(6)]; m.push((.2,.05,.85)); bowl(m,.1,.05,'enamelL'); m.pop(); m.box((.2,.16,.05),(.0,0,.335),'linen',b=.015); return m
@prop(1)
def PlateCamera(v):   # registration camera on tripod, looks +Y
    m=MB(530); [m.rod((.02*math.cos(a),.02*math.sin(a),1.25),(.42*math.cos(a),.42*math.sin(a),0),.014,'wood',8) for a in(pi/2,pi/2+2.09,pi/2+4.19)]; m.cyl(.05,.04,(0,0,1.27),mat='brass'); m.box((.24,.30,.02),(0,.02,1.30),'wood'); m.box((.22,.07,.24),(0,-.10,1.44),'wood',b=.006)
    for k in range(9): s=.20-.007*k; m.box((s,.014,s),(0,-.055+k*.018,1.44),'leather',b=.004)
    m.box((.17,.025,.19),(0,.115,1.44),'wood',b=.004); m.lathe([(.045,0),(.045,.03),(.05,.035),(.05,.07),(.042,.07),(.04,.03),(.001,.028)],28,'brass',(0,.125,1.44),(-pi/2,0,0),cap=(0,0)); m.lathe([(.04,.04),(.001,.046)],24,'glass',(0,.125,1.44),(-pi/2,0,0),cap=(0,0)); m.grid(lambda u,w:((u-.5)*.36,-.14-.05*w+.02*math.sin(u*9),1.60-.45*w),14,14,'black'); return m
@prop(1)
def PhotoFlood(v):
    m=MB(535); [m.rod((0,0,.5),(.35*math.cos(a),.35*math.sin(a),0),.009,'steel',8) for a in(0,2.1,4.2)]; m.rod((0,0,.3),(0,0,1.95),.010,'steel',10); m.lathe([(.03,-.08),(.06,-.04),(.15,.08),(.148,.08),(.055,-.035),(.001,-.05)],28,'steel',(0,.04,1.95),(-pi/2-.1,0,0),cap=(1,0)); m.lathe([(.001,.06),(.035,.03),(.02,-.03)],16,'bulb',(0,.04,1.95),(-pi/2-.1,0,0),cap=(0,0)); return m
@prop(1)
def HeightChart(v): m=MB(540); m.box((.44,.012,2.12),(0,.006,1.1),'white',b=.003); atlasquad(m,'heightchart',.20,(-.11,.0135,1.5),(0,0,pi)); atlasquad(m,'heightchart',.20,(.11,.0135,1.5),(0,0,pi)); m.box((1.9,.004,2.3),(0,.001,1.15),'linen',b=0); return m
@prop(1)
def CookingRange(v):   # 4.2 m brick range with 3 cauldrons, wall y=0
    m=MB(550); m.box((4.2,1.05,.82),(0,.525,.41),'tilewall',b=.012); m.box((4.24,1.09,.05),(0,.535,.845),'conc',b=.012)
    for x in(-1.35,0,1.35):
        m.lathe([(.46,.87),(.47,.885),(.45,.90),(.43,.89),(.36,.70),(.001,.62)][::-1],40,'soot',(x,.55,0),cap=(0,0),dent=.003); m.lathe([(.405,.80),(.001,.80)][::-1],36,'food',(x,.55,0),cap=(0,0)); m.box((.34,.03,.28),(x,1.06,.28),'soot',b=.008); m.box((.10,.02,.02),(x+.1,1.085,.30),'steel',b=.005); [m.box((.26,.004,.01),(x,1.077,.2+k*.018),'ember',b=0) for k in range(3)]
        if x: m.lathe([(.47,0),(.44,.05),(.2,.09),(.03,.10),(.03,.14),(.05,.15),(.001,.16)],36,'galv',(x+.02,.55-.33*(x>0),.905),(-1.0 if x>0 else 0,0,0),cap=(0,0))
    m.tube([(.2,.5,.82),(.35,.7,1.05),(.5,.9,1.25)],.012,'planks',8); m.lathe([(.10,0),(.115,.09),(.11,.09),(.095,.006),(.001,.006)],24,'galv',(1.95,.3,.87),cap=(1,0)); m.lathe([(.13,0),(.13,2.75)],20,'soot',(-2.0,.16,.85),cap=(0,0)); return m
@prop(1)
def ServingCounter(v):   # 3 m meal line
    m=MB(560); [m.plank(3.0,.17,.035,(0,-.26+k*.175,.9),warp=.004) for k in range(4)]; [m.plank(3.0,.14,.022,(0,.33,.1+k*.145),(pi/2,0,0),warp=.004) for k in range(6)]; [m.plank(.88,.08,.07,(x,y,.44),(0,pi/2,0)) for x in(-1.42,0,1.42) for y in(-.28,.27)]; m.plank(3,.5,.025,(0,0,.35))
    for i in range(12): m.push((-1.25+(i%4)*.24,-.12,.918+(i//4)*.022)); bowl(m,.095,.05,'enamelw' if i%3 else 'enamelb'); m.pop()
    m.push((.55,0,.918)); m.lathe([(.18,0),(.19,.02),(.19,.34),(.2,.345),(.185,.35),(.183,.02),(.001,.015)],32,'galv',cap=(1,0),dent=.006); m.lathe([(.18,.24),(.001,.24)][::-1],30,'food',cap=(0,0)); m.tube([(.08,.02,.2),(.13,.05,.42),(.18,.08,.58)],.007,'steel',8); m.pop()
    m.push((1.1,0,.918)); m.box((.5,.36,.04),(0,0,.02),'galv',b=.01); [m.lathe([(.001,0),(.036,.012),(.044,.035),(.034,.058),(.001,.066)],14,'food',(-.17+.085*(k%5),-.09+.09*(k//5),.04),cap=(0,0),dent=.06) for k in range(15)]; m.pop(); return m
@prop(2)
def SinkTrough(v):   # 2.4 m, wall y=0
    m=MB(570+v); L=2.4; mt=['galv','conc'][v]; m.box((L,.60,.03),(0,.32,.62),mt); [m.box((L,.035,.26),(0,y,.74),mt,b=.008) for y in(.035,.61)]; [m.box((.035,.6,.26),(x,.32,.74),mt,b=.008) for x in(-L/2+.02,0,L/2-.02)]; [m.box((.07,.5,.61),(x,.32,.305),'conc') for x in(-1,1)]
    m.cyl(.016,L,(0,.05,1.22),(0,pi/2,0),'pipe',12)
    for k in range(5): x=-.96+k*.48; m.tube([(x,.05,1.22),(x,.13,1.22),(x,.19,1.20),(x,.20,1.14)],.012,'brass',10); m.lathe([(.022,0),(.022,.01)],6,'brass',(x,.11,1.25)); m.rod((x,.11,1.22),(x,.11,1.25),.005,'brass')
    m.tube([(.5,.32,.6),(.5,.32,.35),(.5,.2,.28),(.5,.0,.28)],.025,'pipe',12); m.box((1.1,.54,.006),(-.6,.32,.76),'water',b=0); return m
@prop(1)
def ShowerRun(v):   # 9 heads over 9.6 m, origin wall y=0 at floor
    m=MB(580); m.cyl(.022,9.6,(0,.09,2.45),(0,pi/2,0),'pipe',14)
    for k in range(9): x=-4.4+k*1.1; m.tube([(x,.09,2.45),(x,.25,2.47),(x,.42,2.44),(x,.46,2.34)],.013,'pipe',10); m.lathe([(.015,.05),(.02,.03),(.055,0),(.052,-.004),(.001,-.004)][::-1],20,'steel',(x,.46,2.28),(.2,0,0),cap=(0,0)); m.box((.10,.05,.04),(x,.03,2.45),'iron')
    for x in(-4.7,4.7): m.cyl(.022,1.6,(x,.09,1.65),mat='pipe',seg=14); m.tube([(x+.09*math.cos(t),.16,1.25+.09*math.sin(t)) for t in[2*pi*k/18 for k in range(18)]],.010,'red' if 0 else 'iron',8,1,True); m.rod((x,.09,1.25),(x,.16,1.25),.012,'brass')
    return m
@prop(1)
def FireHose(v):   # punishment hose on a wall reel, spilling on the floor
    m=MB(590); m.lathe([(.30,0),(.30,.01),(.06,.012),(.06,.13),(.30,.13),(.30,.14)],32,'rustpaint',(0,.04,1.25),(-pi/2,0,0)); q=[]
    for k in range(80): a=k*2*pi/20; q.append(((.10+.0021*k)*math.cos(a),.06+.035*(k//20)%.11+.01,1.25+(.10+.0021*k)*math.sin(a)))
    q+= [(.27,.16,1.0),(.29,.2,.5),(.3,.3,.08),(.35,.6,.03),(.1,.95,.03),(-.3,1.05,.03),(-.55,1.35,.03),(-.2,1.7,.03),(.25,1.65,.03),(.5,1.95,.03)]; m.tube(q,.024,'canvas',10,2); m.lathe([(.027,0),(.03,.05),(.022,.1),(.016,.26),(.02,.27)],18,'brass',(.5,1.95,.03),(-pi/2,0,-.7)); return m
@prop(1)
def CoatHooks(v):   # 2 m rail, prison uniforms hanging
    m=MB(600); m.plank(2.0,.12,.025,(0,.013,1.72),(pi/2,0,0),mat='wood')
    for k in range(7):
        x=-.9+k*.3; m.tube([(x,.025,1.74),(x,.07,1.73),(x,.085,1.76)],.005,'steel',8); 
        if k in(0,1,3,5): garment(m,(x,.10,1.72),['cotton','cottonpale','wool','canvas'][k%4],k)
    return m
def garment(m,p,mat,k=0,L=.78,W=.46):
    ph=k*1.7; 
    def f(sg):
        def g(u,w):
            t=2*u-1; wd=W*(.16+.84*min(1,w*4.5))*(.92+.10*w); d=.045+.05*w; z=-L*w-.05*abs(t)*min(1,w*4)*(1-w); return (t*wd/2,sg*(d*(1-t*t)**.5+.014*math.sin(t*9+ph+w*2)*(.3+w)+.007*math.sin(t*21+ph))+.0,z)
        return g
    m.push(p); m.grid(lambda u,w:f(1)(1-u,w),34,30,mat,uv=lambda u,w,p:(u*W,w*L)); m.grid(f(-1),34,30,mat,uv=lambda u,w,p:(u*W,w*L))
    for s in(-1,1): m.tube([(s*W*.40,0,-.07),(s*W*.53,.01,-.2),(s*W*.57,.02,-.42),(s*W*.54,.03,-.62)],lambda t:.055-.018*t,mat,12)
    m.pop()
@prop(3)
def LaundryLine(v):   # 5 m rope tied to a wall ring at one end and a pipe clamp at the other
    m=MB(610+v); r=m.r; sag=[.10,.16,.12][v]; zz=lambda x:sag*((x/2.5)**2)-0
    m.tube([(x,0,zz(x)) for x in np.linspace(-2.5,2.5,15)],.004,'rag',6); m.tube([(-2.5,0,sag),(-2.62,0,sag+.05),(-2.72,0,sag+.10)],.004,'rag',6); m.tube([(2.5,0,sag),(2.60,0,sag+.12),(2.62,0,sag+.34)],.004,'rag',6)
    m.tube([(-2.72+.03*math.cos(t),0,sag+.10+.03*math.sin(t)) for t in np.linspace(0,2*pi,13)[:-1]],.006,'iron',8,1,True); m.box((.012,.09,.09),(-2.76,0,sag+.10),'iron'); m.box((.09,.05,.012),(2.62,0,sag+.35),'iron'); m.rod((2.62,0,sag+.34),(2.62,0,HBL-2.35),.008,'iron')
    x=-2.15; L=['u','u','s','u','gap','s','u'] if v==0 else ['s','gap','u','u','u','s'] if v==1 else ['u','s','s','gap','u']
    for i,k in enumerate(L):
        if k=='gap': x+=.62; continue
        if k=='u': garment(m,(x+.2,0,zz(x+.2)+.01),r.choice(['cotton','cottonpale','cotton']),i+v*7,L=r.uniform(.62,.92),W=r.uniform(.40,.50)); x+=r.uniform(.50,.74)
        else:
            w_=r.uniform(.5,.8); h_=r.uniform(.8,1.25); ph=r.uniform(0,6); sk=r.uniform(-.06,.06)
            for sg in(1,-1): m.grid(lambda u,w,sg=sg:(x+(u if sg>0 else 1-u)*w_,.035*math.sin((u if sg>0 else 1-u)*12+ph)*(.25+w)-.002*(sg<0),zz(x+.3)-w*(h_+sk*(u if sg>0 else 1-u))),30,24,'linen',uv=lambda u,w,p:(u*w_*2,w*h_*2))
            x+=w_+r.uniform(.08,.2)
    for x_ in(-1.6,-.7,.4,1.5): m.box((.012,.018,.07),(x_,0,zz(x_)+.012),'pallet',b=.002)
    return m
HBL=3.6
@prop(1)
def LaundryTub(v):
    m=MB(620); m.lathe([(.46,0),(.48,.02),(.56,.62),(.575,.63),(.56,.645),(.545,.62),(.465,.04),(.001,.03)],40,'galv',cap=(1,0),dent=.006); m.lathe([(.53,.48),(.001,.48)][::-1],36,'water',cap=(0,0)); m.box((.42,.03,.65),(.1,.3,.55),'planks',(-.45,0,.2)); [m.box((.36,.012,.014),(.1,.27-.0+k*.018,.36+k*.036),'planks',(-.45,0,.2)) for k in range(10)]; m.push((-.15,-.1,.44)); m.grid(lambda u,w:((u-.5)*.6,(w-.5)*.45,.06*math.sin(u*8+w*3)*math.sin(w*7)+.05),26,20,'cotton'); m.pop(); return m
@prop(1)
def LatrineRow(v):   # one stall 1.15 wide with squat pan, back wall y=0
    m=MB(630); m.box((1.15,1.2,.15),(0,.6,.075),'conc',b=.01); m.push((0,.62,.10),(0,0,-pi/2)); 
    s=SquatToilet(1); m.pop(); T=TR((0,.62,.10),(0,0,pi/2)); merge(m,s,T); wall(m,(-.575,0),(-.575,1.25),0,1.25,.08,ml='tilewall'); return m
def merge(m,s,T):
    for A in s.v: 
        W=A@np.array((m.T@T).to_3x3()).T+np.array((m.T@T).translation); m.v.append(W)
    rm=[m.mi(x) for x in s.mats]; m.f+=[[i+m.n for i in f] for f in s.f]; m.uv+=s.uv; m.m+=[rm[i] for i in s.m]; m.n+=s.n
@prop(1)
def WashBasin(v):
    m=MB(640); m.lathe([(.001,-.13),(.08,-.125),(.17,-.06),(.21,0),(.235,.005),(.235,-.02),(.19,-.09),(.08,-.16),(.001,-.165)][::-1],36,'porcelain',(0,.27,.82),cap=(0,0)); m.box((.44,.10,.14),(0,.05,.80),'porcelain',b=.02); m.tube([(0,.27,.66),(0,.27,.5),(0,.2,.45),(0,.0,.45)],.018,'pipe',12); m.tube([(0,.03,.95),(0,.1,.97),(0,.17,.96),(0,.18,.92)],.011,'brass',10); m.lathe([(.02,0),(.02,.01)],6,'brass',(0,.08,.99)); m.box((.4,.012,.55),(0,.006,1.45),'steel',b=.004); m.box((.36,.003,.5),(0,.013,1.45),'glass',b=0); return m
@prop(2)
def VisitScreen(v):   # wire mesh divider for the 3.07 m visiting tables
    m=MB(650+v); W,H=[3.07,1.90][v],.80; v and m.push((-(3.07-W)/2,0,0))
    for z in(0,H): m.box((W,.035,.035),(0,0,.76+z+.017),'planks')
    for x in np.linspace(-W/2+.018,W/2-.018,4): m.box((.035,.035,H),(x,0,.76+H/2),'planks')
    n=int(64*W/3.07)
    for k in range(n): x=-W/2+W*(k+.5)/n; m.cyl(.0014,H,(x,0,.78+H/2-.02),mat='steel',seg=5,b=0.0003)
    for k in range(16): m.cyl(.0014,W,(0,.002,.80+k*.05),(0,pi/2,0),'steel',5,b=.0003)
    return m
@prop(1)
def ParcelScale(v):
    m=MB(660); m.box((.32,.24,.10),(0,0,.05),'green',b=.012); m.lathe([(.03,.10),(.03,.14),(.15,.15),(.155,.16),(.001,.155)],32,'steel',cap=(0,0)); m.lathe([(.11,0),(.11,.05),(.10,.052)],32,'green',(0,-.05,.31),(-pi/2,0,0)); m.lathe([(.098,.051),(.001,.051)],32,'paper',(0,-.05,.31),(-pi/2,0,0),cap=(0,0)); m.box((.003,.002,.08),(.01,.004,.33),'black',(0,.4,0),b=0); m.box((.08,.05,.14),(0,-.07,.17),'green',b=.01); return m
@prop(2)
def Parcels(v):
    m=MB(670+v); r=m.r
    for i in range(6 if v==0 else 3):
        w,d,h=r.uniform(.2,.4),r.uniform(.18,.3),r.uniform(.1,.22); x=-.5+i*.36 if i<4 else -.2+(i-4)*.5; z=0 if i<4 else .2; a=r.uniform(-.3,.3); m.push((x,r.uniform(-.05,.05),z),(0,0,a)); m.box((w,d,h),(0,0,h/2),r.choice(['paper','card','linen']),b=.008); m.tube([(0,-d/2-.002,.0),(0,-d/2-.002,h+.002),(0,d/2+.002,h+.002),(0,d/2+.002,0)],.003,'rag',6,1); m.tube([(-w/2-.002,0,0),(-w/2-.002,0,h+.003),(w/2+.002,0,h+.003),(w/2+.002,0,0)],.003,'rag',6,1); m.pop()
    if v: m.push((.55,0,0)); m.box((.26,.18,.09),(0,0,.045),'galv',b=.02); [m.lathe([(.001,0),(.035,.01),(.045,.035),(.034,.06),(.001,.07)],14,'white',(-.07+.075*k,.0,.075),cap=(0,0),dent=.05) for k in range(3)]; m.pop()
    return m
@prop(1)
def MeatRail(v):   # cold store rail 3 m, origin ceiling line at z=2.6
    m=MB(680); m.cyl(.03,3,(0,0,2.6),(0,pi/2,0),'iron',14); [m.rod((x,0,2.6),(x,0,3.6),.012,'iron') for x in(-1.3,0,1.3)]; [m.tube([(x,0,2.64),(x,.03,2.62),(x,.02,2.55),(x,0,2.45),(x,.03,2.36),(x,.06,2.40)],.007,'steel',8) for x in np.arange(-1.2,1.3,.4)]
    for x,s in((-.8,1),(.4,.8)): m.lathe([(.001,0),(.10,.05),(.15,.22),(.13,.5),(.09,.75),(.03,.86),(.001,.88)],22,'blood' if 0 else 'linen',(x,.02,1.55),cap=(0,0),dent=.05)
    [m.lathe([(.0005,-m.r.uniform(.06,.25)),(.007,-.02),(.012,0)],7,'ice',(m.r.uniform(-1.4,1.4),0,2.575),cap=(0,0)) for _ in range(22)]; return m
@prop(2)
def WasteBin(v):
    m=MB(690+v); 
    if v==0: m.lathe([(.27,0),(.28,.02),(.28,.25),(.288,.255),(.28,.27),(.28,.55),(.288,.555),(.28,.57),(.28,.84),(.29,.85),(.27,.85),(.265,.03),(.001,.03)],36,'iron',cap=(1,0),dent=.012); m.lathe([(.265,.74),(.001,.80)][::-1],30,'food',cap=(0,0),dent=.05)
    else: m.lathe([(.22,0),(.23,.02),(.27,.62),(.28,.63),(.265,.64),(.22,.03),(.001,.03)],36,'galv',cap=(1,0),dent=.01); m.lathe([(.29,0),(.29,.03),(.2,.08),(.03,.10),(.001,.10)],36,'galv',(.02,0,.635),(.05,.03,0),cap=(1,0))
    strawblades(m,40,lambda r:(r.gauss(0,.4),r.gauss(0,.4),0.0,.2)); return m
@prop(1)
def CoalScuttle(v): m=MB(700); m.lathe([(.12,0),(.13,.01),(.17,.28),(.165,.28),(.125,.02),(.001,.02)],28,'iron',cap=(1,0),dent=.01); [m.lathe([(.001,-.03),(.035,-.01),(.03,.02),(.001,.03)],6,'coal',(m.r.uniform(-.1,.1),m.r.uniform(-.1,.1),.26+m.r.random()*.03),(m.r.random()*3,1,0),cap=(0,0),dent=.2) for _ in range(20)]; return m
@prop(1)
def Kettle(v): m=MB(720); m.lathe([(.09,0),(.10,.01),(.105,.06),(.085,.12),(.04,.145),(.04,.15),(.008,.16),(.012,.18),(.001,.185)],28,'soot',cap=(1,0)); m.tube([(.09,0,.05),(.14,0,.08),(.16,0,.13)],lambda t:.018-.008*t,'soot',10); m.tube([(-.07,0,.12),(-.06,0,.22),(.06,0,.22),(.07,0,.12)],.005,'steel',8); return m
@prop(1)
def KeyBoard(v):   # key rack, wall y=0
    m=MB(730); m.box((.9,.02,.7),(0,.01,0),'wood',b=.004)
    for i in range(40): x=-.39+(i%10)*.087; z=.26-(i//10)*.16; m.tube([(x,.02,z),(x,.04,z),(x,.045,z+.01)],.0018,'brass',6,2); 
    for i in range(40):
        if i in(6,23): continue
        x=-.39+(i%10)*.087; z=.26-(i//10)*.16; m.tube([(x+.011*math.cos(t),.036,z-.012+.011*math.sin(t)) for t in[2*pi*k/12 for k in range(12)]],.0022,'steel',6,1,True); m.rod((x,.036,z-.023),(x,.036,z-.085),.0028,'steel',6); m.box((.016,.003,.014),(x+.008,.036,z-.078),'steel',b=.0005); m.box((.018,.002,.024),(x-.014,.034,z-.04),'brass',(0,.2,0),b=0)
    return m
@prop(1)
def Switchboard(v):
    m=MB(740); m.box((1.1,.45,.78),(0,.225,.39),'green',b=.006); m.box((1.1,.30,.75),(0,.15,1.15),'green',b=.006); m.box((1.0,.006,.65),(0,.303,1.15),'bakelite',b=.002)
    for r_ in range(5):
        for k in range(10): x=-.42+k*.093; z=.92+r_*.11; m.lathe([(.012,0),(.012,.006),(.006,.007)],12,'brass',(x,.306,z),(-pi/2,0,0)); m.lathe([(.007,0),(.001,.008)],10,'red_led' if (r_*10+k) in(17,31) else 'white',(x,.306,z+.035),(-pi/2,0,0),cap=(0,0))
    for a,b,c,d in((-.42,.92,-.2,.7),(.05,1.14,.1,.7),(.33,1.25,.25,.7)): m.tube([(a,.32,b),(a,.40,b-.05),((a+c)/2,.45,(b+d)/2-.03),(c,.42,d+.12)],.006,'red' if 0 else 'rubber',8)
    m.box((1.1,.3,.03),(0,.45,.77),'green',b=.004); [m.box((.02,.02,.05),(-.4+k*.09,.5,.80),'bakelite',(.3,0,0)) for k in range(10)]; return m
@prop(1)
def WallTelephone(v): m=MB(745); m.box((.17,.09,.24),(0,.045,0),'bakelite',b=.012); m.lathe([(.045,0),(.045,.008),(.001,.012)],28,'steel',(0,.09,-.03),(-pi/2,0,0),cap=(0,0)); m.tube([(-.06,.12,.10),(0,.135,.105),(.06,.12,.10)],.012,'bakelite',10); [m.lathe([(.02,0),(.026,.03)],16,'bakelite',(s*.085,.12,.08)) for s in(-1,1)]; m.tube([(-.08,.08,-.1),(-.12,.09,-.3),(-.08,.1,-.42),(-.02,.09,-.3),(-.03,.06,-.12)],.004,'rubber',8); return m
@prop(1)
def FireBucketStand(v):
    m=MB(750); m.plank(1.1,.14,.03,(0,.02,1.5),(pi/2,0,0))
    for x in(-.36,0,.36):
        m.push((x,.17,1.02)); m.lathe([(.09,0),(.10,.01),(.14,.26),(.145,.262),(.135,.262),(.095,.02),(.001,.02)],26,'rustpaint',cap=(1,0)); m.tube([(-.14,0,.25),(-.09,0,.37),(0,-.02,.42),(.09,0,.37),(.14,0,.25)],.004,'steel',6); m.lathe([(.125,.2),(.001,.22)],22,'conc',cap=(0,0)); m.pop()
        m.tube([(x,.03,1.48),(x,.16,1.46),(x,.17,1.44)],.006,'steel',8)
    return m
def sign(key,w,name=None,back='iron',t=.012):
    n='SM_Sign_'+key; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(1); q=ATL['signs'][key]; h=w/q[4]; m.box((w,t,h),(0,t/2,0),back,b=.002); atlasquad(m,key,w-.004,(0,t+.0012,0),(0,0,pi)); return m.mesh(n)
def decal(key,w,mat='scratch'):
    n=f'SM_Decal_{key}_{mat}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(1); atlasquad(m,key,w,(0,0,0),(0,0,pi),mat); return m.mesh(n)
def number(t,h=.13,mat='paint_white'):
    n=f'SM_Number_{t}_{mat}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(1); atlastext(m,t,h,mat=mat); return m.mesh(n)
