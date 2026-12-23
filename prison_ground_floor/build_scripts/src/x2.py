"""atlas views 70 to 83, outdoors"""
from x1 import *
HL=lambda k=1.,a=0:[(150,[(-230,40*k),(-110,27*k),(-20,21*k),(45,34*k),(120,50*k),(240,42*k)]),(300,[(-420,95),(-170,72),(0,84),(150,108),(440,120)])]
def walllamp(r,x,y,z,rz=0,e=60,v=1):
    m=MB(3); m.tube([(0,0,0),(0,-.10,.10),(0,-.30,.10),(0,-.34,0)],.018,'iron',10,4); m.lathe([(.07,0),(.07,.02)],20,'iron',(0,0,0),(pi/2,0,0)); r.at(m.mesh('SM_LampBracket'),x,y,rz,z); X,Y=x+.34*math.sin(rz),y-.34*math.cos(rz); r.at('CageLamp',X,Y,0,z,v); return r.lamp(X,Y,z-.30,e*.45,(1,.74,.42))
def canopy(r,P,s,w=3.,z=3.2,dp=1.5,an=0,steps=4,mt='gatesteel',dw=1.3,dh=2.6,base=0.):
    """concrete canopy with lamp, double door with fanlight and steps, on a facade frame"""
    q=P(s,dp/2); m=MB(5); m.push((*r.w(*q)[:2],z),(0,0,r.a+an)); m.box((w,dp,.34),(0,0,0),'extconcrete',b=.02); m.pop(); 
    q=P(s,-.05); m.push((*r.w(*q)[:2],base),(0,0,r.a+an)); [m.box((dw/2-.02,.05,2.1),(sx*dw/4,0,1.05),mt,b=.004) for sx in(-1,1)]; [m.box((dw/2-.2,.012,z1-z0),(sx*dw/4,-.03,(z0+z1)/2),mt,b=.003) for sx in(-1,1) for z0,z1 in((.15,.95),(1.1,1.98))]; m.box((dw,.02,dh-2.16),(0,.02,(dh+2.16)/2),'panedark',b=0); [m.box((.03,.04,dh-2.16),(-dw/2+dw*k/6,0,(dh+2.16)/2),'iron',b=.002) for k in range(7)]; m.box((dw+.14,.10,.09),(0,-.02,2.13),mt,b=.004); [m.box((.08,.10,dh),(sx*(dw/2+.03),-.02,dh/2),mt,b=.004) for sx in(-1,1)]; m.box((.03,.05,.16),(.06,-.05,1.05),'steel',b=.005); m.pop()
    for k in range(steps): m.push((*r.w(*P(s,.35+.30*k))[:2],0),(0,0,r.a+an)); h=base*(1-k/steps) if base else .17*(steps-k); m.box((w*.8,.70 if k==0 else .32,h),(0,-.0,h/2),'extconcrete',b=.012); m.box((w*.78,.28,.03),(0,-.0,h+.005),'snowcap',b=.012); m.pop()
    put(m.mesh('SM_EntranceCanopy_'+r.k),c=r.c); snowtop(r,P(s-w/2,dp/2),P(s+w/2,dp/2),dp,z+.165,.12,'CanopySnow'); q=P(s,dp*.62); r.at('CageLamp',q[0],q[1],0,z-.17,1); r.lamp(q[0],q[1],z-.5,30,(1,.74,.42))
def shed_(r,a,b,dep,H=3.1,ridge=1.7,door=(0,2.6,2.6),mt='z_ext',vent=True,wins=(),doorm='gatesteel',open_=0,lamp=False,sidewin=0,icic=True,chim=0):
    """gabled store: gable front from a to b, door, louvre, sheet roof with snow and icicles"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([d[1],-d[0]]); an=math.atan2(d[1],d[0]); P_=lambda s,o=0.:tuple(a+d*s+n*o); m=MB(int(L*9)%91); ops=[(L/2+door[0]-door[1]/2,L/2+door[0]+door[1]/2,0,door[2])]+[(L/2+x-w/2,L/2+x+w/2,z,z+h) for x,z,w,h in wins]
    wall(m,r.w(*P_(L))[:2],r.w(*P_(0))[:2],-.2,H,.3,[(L-o[1],L-o[0],o[2],o[3]) for o in ops],mt,mt,step=.5); E_=[P_(0),P_(0,-dep),P_(L,-dep),P_(L)]
    for i in range(3): p,q=E_[i],E_[i+1]; l=math.dist(p,q); wall(m,r.w(*q)[:2],r.w(*p)[:2],-.2,H,.3,[(l*(k+.5)/sidewin-.55,l*(k+.5)/sidewin+.55,1.25,2.35) for k in range(sidewin)] if i!=1 else (),mt,mt,step=.5); [r.at(window(1.1,1.1,2,2,pane='panedark',barn=6),*((np.array(p)+(np.array(q)-p)*(k+.5)/sidewin)),math.atan2(q[1]-p[1],q[0]-p[0])+pi,1.8) for k in range(sidewin)] if i!=1 else None
    m.push((*r.w(*P_(L/2))[:2],0),(0,0,r.a+an)); [m.raw([(-L/2-.0,y,H),(L/2+.0,y,H),(0,y,H+ridge)],[(0,1,2) if s<0 else (2,1,0)],mt,uv=[(-L/4,0),(L/4,0),(0,ridge/2)]) for y,s in((-.15,-1),(dep+.15,1))]; sl=math.hypot(L/2+.35,ridge*(L/2+.35)/(L/2))
    for s in(-1,1):
        f=lambda u,q,o=0,s=s:(s*(L/2+.35)*q,-.40+u*(dep+.8),H+ridge+.10+o-ridge*(L/2+.35)/(L/2)*q); m.grid(lambda u,q:(lambda p:(p[0],p[1],p[2]+.020*math.sin(p[1]*2*pi/.17)))(f(u if s<0 else 1-u,q)),int(min(420,dep/.028)),4,'roofsheet'); m.grid(lambda u,q:(lambda p:(p[0],p[1],p[2]-.03+.12*float(nz(p[1]*1.2,q*3,1.,4,int(L)))))(f((u if s<0 else 1-u)*.99+.005,q*.97)),70,30,'snowcap'); m.box((.05,dep+.8,.16),(s*(L/2+.33),dep/2,H-.06),'eavewood',b=.005); m.push((s*(L/4+.17),-.38,H+ridge/2+.03-.17*ridge/(L/2)),(0,s*math.atan2(ridge,L/2),0)); m.box((sl,.05,.18),(0,0,0),'eavewood',b=.005); m.pop()
        if icic: [m.lathe([(.022*k_,0),(.012*k_,-.12*k_),(.001,-.32*k_)],7,'ice',(s*(L/2+.34),-.35+m.r.random()*(dep+.6),H-.12),cap=(0,0)) for k_ in [m.r.uniform(.4,1.6) for _ in range(int(dep*5))]]
    if vent: m.box((.75,.10,.60),(0,-.17,H+ridge*.36),'iron',b=.006); [m.box((.64,.08,.012),(0,-.21,H+ridge*.36-.22+k*.075),'gatesteel',(.6,0,0),b=.002) for k in range(7)]
    if chim: m.cyl(.32,chim,(L*.2,dep*.7,H+ridge/2+chim/2),mat='steelrust',seg=28); m.cyl(.36,.12,(L*.2,dep*.7,H+ridge/2+chim-.2),mat='steelrust',seg=28)
    w=door[1]/2
    for s in(-1,1):
        ang=open_*s; m.push((door[0]+s*w,-.12,.03),(0,0,ang)); m.box((w-.01,.035,door[2]-.05),(-s*w/2,0,door[2]/2),doorm,b=.004); [m.box((w-.03,.02,.09),(-s*w/2,-.025,z),doorm,b=.003) for z in(.12,door[2]/2,door[2]-.14)]; [m.box((.09,.02,door[2]-.08),(-s*x,-.025,door[2]/2),doorm,b=.003) for x in(.05,w-.07)]; [m.box((.42,.012,.05),(-s*.2,-.04,z),'steelrust',b=.003) for z in(.4,door[2]-.45)]; m.tube([(-s*(w-.12),-.03,1.25),(-s*(w-.12),-.08,1.24),(-s*(w-.12),-.08,1.05),(-s*(w-.12),-.03,1.04)],.011,'steel',10,3); m.pop()
    m.pop(); put(m.mesh('SM_Shed_'+r.k),c=r.c); [r.at(window(w_,h,3,2,pane='panedark',barn=7),*P_(L/2+x,-.02),an+pi,z+h/2) for x,z,w_,h in wins]
    if lamp: q=P_(L/2+door[0]+w*.7,.16); m=MB(1); m.tube([(0,0,0),(0,-.05,.2),(0,-.35,.25),(0,-.45,.08)],.014,'iron',10,4); m.lathe([(.02,.06),(.05,.05),(.17,-.03),(.175,-.035),(.05,.03)],28,'iron',(0,-.45,.05),cap=(0,0)); m.lathe([(.001,-.09),(.04,-.05),(.03,.02)],16,'glowsoft',(0,-.45,.03),cap=(0,0)); r.at(m.mesh('SM_ShedLamp'),q[0],q[1],an,H-.05); q=P_(L/2+door[0]+w*.7,.62); r.lamp(q[0],q[1],H-.15,90,(1,.76,.45))
    return P_,an
DEF('ice','@flat',1,c='dfe9f2',rough=.06,trans=.75,ior=1.31)
def icicles(r,a,b,z,n=40,L=.6,seed=0):
    m=MB(seed+2); a,b=np.array(a),np.array(b)
    for _ in range(n): p=a+(b-a)*m.r.random(); k=m.r.uniform(.25,1.)**1.6*L; q=r.w(p[0],p[1],z); R_=.012+.03*k; m.lathe([(R_,0),(R_*.7,-k*.35),(R_*.35,-k*.7),(.001,-k)],8,'ice',q,cap=(0,0))
    put(m.mesh('SM_Icicles'),c=r.c)
def poles(r,P,H=8.5,n=3):
    """timber poles with cross arms, insulators and sagging lines"""
    T_=[]
    for i,(x,y) in enumerate(P):
        m=MB(i+40); m.tube([(0,0,-.3),(.03,.02,H*.5),(0,0,H)],lambda t:.14-.045*t,'darkplank',12,2); ar=[]
        for z,w in((H-.35,1.9),(H-.95,1.5)):
            m.box((w,.10,.11),(0,-.12,z),'darkplank',b=.006)
            for t in(-.45,-.18,.18,.45): m.cyl(.010,.14,(t*w,-.12,z+.11),mat='iron',seg=8); m.lathe([(.020,0),(.045,.02),(.032,.05),(.044,.07),(.028,.12),(.001,.13)],12,'porcelain',(t*w,-.12,z+.15),cap=(1,0)); ar.append((t*w,-.12,z+.25))
        a=math.atan2(P[min(i+1,len(P)-1)][0]-P[max(0,i-1)][0],P[min(i+1,len(P)-1)][1]-P[max(0,i-1)][1]); r.at(m.mesh('SM_PowerPole'),x,y,-a); T_.append([(x+q[0]*math.cos(-a)-q[1]*math.sin(-a),y+q[0]*math.sin(-a)+q[1]*math.cos(-a),q[2]) for q in ar])
    m=MB(3)
    for A,B in zip(T_,T_[1:]):
        for p,q in zip(A,B): S=[r.w(*(p[k]+(q[k]-p[k])*t for k in(0,1)),p[2]+(q[2]-p[2])*t-.8*4*t*(1-t)) for t in np.linspace(0,1,15)]; m.tube(S,.008,'black',5,1,cap=False)
    put(m.mesh('SM_PowerLines'),c=r.c)
DEF('porcelain','@flat',1,c='c9c4b8',rough=.2)
def block_drums(r,L,v=0): [r.at('Drum',x,y,i*1.3,0,i%2) for i,(x,y) in enumerate(L)]
from p5 import REG
@view(70)
def intake():
    r=Out(70,'intake',280,1.6); G=r.gx; P0=G(1420-962,480); Land(.34,1,ruts=[([(3.3,1.4),(2.6,4),(2.0,8),(1.75,13),(1.7,24)],1.75,.34,.11,0)],banks=[([(4.2,5),(6,8.4),(12,9.4)],.22,1.2)],bare=[(-.6,5.6,1.6,1.2,.8),(1.8,12,2.4,8,.35)]).mesh(r,-20,40,1.,46)
    P,an=facade(r,(-3.3,3.),(-1.62,8.6),3.45,3,1,ww=1.15,wh=1.75,z0=1.35,dep=5,doors=((4.55,.95,2.45),),chim=0,pipes_=0,roofh=.5,eave=.75,skipw=((2,0),),name='Gatehouse',barn=7); q=P(4.55,-.1); r.at(doorleaf(.95,2.1,'gatesteel'),*P(4.12,-.02),an,.33,name='Door_gatehouse'); q=P(4.6,.55); m=MB(3); m.push((*r.w(*q)[:2],.16),(0,0,r.a+an)); m.box((1.7,1.1,.34),(0,0,0),'extconcrete',b=.03); m.pop(); put(m.mesh('SM_GatehouseStep'),c=r.c); snowtop(r,P(3.8,.62),P(5.4,.62),.9,.31,.03); walllamp(r,*P(5.35,.18),2.62,an,70)
    r.at('Bucket',*G(1085-962,510),0,0,0,s=1.3); X,Y=G(1140-962,492); r.at('ShovelLean' if 'ShovelLean' in REG else 'Shovel',X-.12,Y+.25,.2)
    y=11.2; gates(r,-.2,4.6,y,4.3,0,(-1.45,-1.0),beam=True); pwall(r,(5.6,y),(26,y+5),3.0); pwall(r,(-3.,y),(-1.2,y),3.0); r.at('Truck',2.15,12.9,-.50,0,0); facade(r,(-2,33),(13.2,41),9.4,8,3,dep=10,pipes_=2); r.at('TowerSquare',25.5,36,.2,0,0); hills(r,HL(1.1),1300,1); return r
@view(71)
def visitor():
    r=Out(71,'visitor',258,1.6); Land(.40,2,ruts=[([(-.2,1.5),(-.1,6),(.1,14)],1.75,.36,.09,1)],banks=[([(2.4,3.),(2.9,7),(2.6,13)],.26,.65),([(-1.55,2),(-1.6,7),(-1.5,13)],.18,.35)],paths=[([(-2.7,2),(-2.75,7),(-2.3,13)],.55,.6)]).mesh(r,-20,30,1.,40)
    P,an=facade(r,(-4.1,1.6),(-3.5,15.),7.2,9,2,ww=.95,wh=1.65,z0=1.3,st=3.4,dep=7,doors=((6.7,1.25,2.75),),chim=0,pipes_=1,barn=6); canopy(r,P,6.7,2.6,3.35,1.4,an,2,base=.30,dw=1.2,dh=2.6)
    y=14.6; gates(r,-1.7,3.5,y,4.5,0,(0,0),beam=True); pwall(r,(4.5,y),(26,y+1),3.6,wire=False); m=MB(6); F_=[(3.6,4.4),(3.45,6.6),(3.5,9.),(3.6,11.6),(3.7,14.2)]; 
    for x,y_ in F_: m.push((*r.w(x,y_)[:2],0)); m.box((.16,.16,2.35),(0,0,1.15),'extconcrete',b=.012); m.box((.2,.2,.07),(0,0,2.36),'snowcap',b=.03); [m.lathe([(.02,0),(.05,.03),(.03,.06),(.05,.09),(.001,.12)],12,'porcelain',(-.09,0,z),(0,-pi/2,0),cap=(0,0)) for z in(1.85,2.2)]; m.pop()
    for (x0,y0),(x1,y1) in zip(F_,F_[1:]):
        L=math.dist((x0,y0),(x1,y1)); n=int(L/.075); [m.tube([r.w(x0+(x1-x0)*t,y0+(y1-y0)*t,z) for t,z in((k/n,.08),((k+.5)/n,.12))],.002,'steelrust',3,1) for k in range(0)]
        for s in(-1,1):
            for k in range(-22,n): 
                t0,t1=max(0,k),min(n,k+22); 
                if t1-t0<2: continue
                za=.1+1.65*(t0-k)/22; zb=.1+1.65*(t1-k)/22; za,zb=(za,zb) if s>0 else (1.85-za,1.85-zb); m.tube([r.w(x0+(x1-x0)*t0/n,y0+(y1-y0)*t0/n,za),r.w(x0+(x1-x0)*t1/n,y0+(y1-y0)*t1/n,zb)],.0022,'steelrust',3,1,cap=False)
        [m.tube([r.w(x0,y0,z),r.w(x1,y1,z)],.004,'steelrust',4,1,cap=False) for z in(.1,1.75,1.95,2.3)]
    put(m.mesh('SM_ChainLinkFence'),c=r.c); [r.at('Weeds',3.55+.2*(i%3),5+i*1.1,i,0,i%3) for i in range(8)]; facade(r,(-9,34),(7.5,38),9.2,8,3,pipes_=1); r.at('TowerSquare',10.,34,.1,0); hills(r,HL(1.),1300,5); [r.at('TreeBare',x,y_,x,0,i%5,s=1.1) for i,(x,y_) in enumerate(((17,38),(20,42),(23,36),(26,40)))]; return r
def mast(r,x,y,H=11,lit=True):
    m=MB(4); b=.22; [m.tube([(sx*b,sy*b,0),(sx*b*.55,sy*b*.55,H)],.03,'steelrust',8,1) for sx in(-1,1) for sy in(-1,1)]; n=int(H/.7)
    for k in range(n):
        z0,z1=H*k/n,H*(k+1)/n; w0,w1=b*(1-.45*k/n),b*(1-.45*(k+1)/n)
        for i in range(4): c=[(-1,-1),(1,-1),(1,1),(-1,1)]; p,q=c[i],c[(i+1)%4]; m.tube([(p[0]*w0,p[1]*w0,z0),(q[0]*w1,q[1]*w1,z1)],.012,'steelrust',5,1,cap=False); m.tube([(q[0]*w0,q[1]*w0,z0),(p[0]*w1,p[1]*w1,z1)],.012,'steelrust',5,1,cap=False); m.tube([(p[0]*w0,p[1]*w0,z0),(q[0]*w0,q[1]*w0,z0)],.012,'steelrust',5,1,cap=False)
    m.box((1.1,.08,.08),(0,0,H),'steelrust',b=.006); m.box((1.1,1.1,.5),(0,0,.15),'extconcrete',b=.03)
    for s in(-1,1): m.push((s*.30,-.1,H+.26),(.25,0,s*.30)); m.box((.42,.22,.32),(0,.05,0),'iron',b=.03); m.box((.34,.02,.24),(0,-.07,0),'glowsoft' if lit else 'panedark',b=.01); m.pop()
    r.at(m.mesh(f'SM_FloodMast_{int(H)}'),x,y); lit and r.lamp(x,y-.6,H+.1,160,(1,.9,.72),r=.2)
@view(72)
def yard():
    r=Out(72,'yard',272,1.6); Land(.42,4,ruts=[([(1.8,1.5),(1.2,5),(-1.2,10),(-6,17)],1.8,.4,.05,1),([(1.0,1.5),(1.6,6),(4,12),(10,17)],1.8,.4,.04,1)],banks=[([(-3.9,4.4),(-2.6,4.9)],.24,.5),([(4.2,4.4),(3.0,4.9)],.24,.5)],bare=[(1,8,5,8,.35),(1,34,30,15,.25)],rough=.8).mesh(r,-60,60,1.5,75)
    for s,x,a in((-1,-3.16,1.02),(1,3.40,1.02)): pier(r,x,5.4,.74,1.72); r.at('YardGate',x+(-s)*.42,5.3,(a if s<0 else pi-a),.05,2,s=(.55,-1 if s<0 else 1,.42)); 
    pwall(r,(-14,5.7),(-3.5,5.5),1.45,wire=False); pwall(r,(3.8,5.5),(14,5.7),1.45,wire=False); P,an=facade(r,(-17.5,52),(17.5,52),9.6,14,3,ww=1.05,wh=1.25,z0=1.6,st=3.0,dep=11,chim=3,pipes_=6,doors=((17.5,3.,2.9),)); canopy(r,P,17.5,4.6,3.4,1.6,an,4)
    r.at('Podium',-1.8,38,0); r.at('Flagpole',2.4,39,0); [mast(r,x,y,H) for x,y,H in((-8.2,14,6.5),(8.6,14,6.5),(-17.5,50,12.5),(18.5,50,12.5))]; r.at('TowerSquare',-25,58,.1); pwall(r,(-60,40),(-19,60),4.); pwall(r,(19,60),(60,42),4.); shed_(r,(20,40),(31,36),14,3.2,1.6); hills(r,HL(.9),1500,7); return r
@view(73)
def grave():
    r=Out(73,'grave',205,1.65); L_=Land(.30,5,pits=[(.38,5.5,1.35,3.7,.10,1.2)],bare=[(.2,4.8,2.6,3.2,.9),(2.9,5.6,2.0,1.6,.6)],banks=[([(2.1,2.2),(2.9,3.2),(4.2,3.6)],.28,.55)],ruts=[([(-14,11),(-5,14),(2,22)],1.8,.4,.05,0),([(-14,14),(-3,18),(1.5,24)],1.8,.4,.04,0)]); h0=L_.h
    def h(x,y): z,m_,w=h0(x,y); k=np.exp(-(((x-3.0)/1.5)**2+((y-6.2)/1.25)**2)**1.25); cl=nz(x,y,3.2,5,77,.66); z=z+k*(1.0*(.72+.55*cl)); m_=np.clip(np.maximum(m_,k*1.7-.55*(nz(x,y,2.3,4,79)>.58)*(k<.55)),0,1); return z,m_,w
    L_.h=h; L_.mesh(r,-30,30,1.4,52,near=.018,k=.007); m=MB(8)
    for _ in range(420):
        a=m.r.gauss(0,1);b=m.r.gauss(0,1); x,y=2.8+a*1.2,5.9+b*1.0
        if abs(x-.45)<.75 and abs(y-5.5)<2.1: continue
        s=m.r.uniform(.012,.05)*(1.6 if m.r.random()<.1 else 1); z=float(h(np.array([x]),np.array([y]))[0][0]); m.lathe([(.001,-s*.8),(s*.8,-s*.45),(s,.1*s),(s*.6,s*.65),(.001,s*.8)],7,'clod',r.w(x,y,z+s*.3),(rr(m,-1,1),rr(m,-1,1),rr(m,-3,3)),dent=s*.25)
    put(m.mesh('SM_EarthClods'),c=r.c); m=MB(9); xa,xb,yb=-2.35,-1.0,4.15; Z=1.12
    m.box((1.95,.15,.15),(-1.72,yb,Z),'greyplank',(0,0,.03),b=.012); [m.push((x,yb+s*.27,Z/2-.03),(s*.42,0,0)) and m.box((.11,.11,Z+.12),(0,0,0),'greyplank',b=.01) and m.pop() for x in(-2.5,-.95) for s in(-1,1)] if 0 else None
    for x in(-2.52,-.94):
        for s in(-1,1): m.push((x,yb+s*.27,Z/2-.03),(s*.44,0,0)); m.box((.11,.11,Z+.10),(0,0,0),'greyplank',b=.01); m.pop()
        m.box((.05,.62,.10),(x,yb,.42),'greyplank',b=.006)
    r.at(m.mesh('SM_TimberTrestle'),0,0); snowtop(r,(-2.65,yb),(-.8,yb),.15,Z+.07,.035)
    for i,(x,lean) in enumerate(((-2.02,.20),(-1.72,.22),(-1.22,.20))):
        m=MB(20+i); m.push((x,yb-.42,.02),(-lean,.10*(1-i)*.6,0)); m.T=m.T@Matrix.Scale(1.18,4)
        if i<2:
            m.tube([(0,0,.36),(.006,0,1.0),(0,0,1.62)],.018,'newwood',14,3); m.grid(lambda u,q:((u-.5)*.25*(1-.55*max(0,(.28-q)/.28)**2),-.012-.030*(1-(2*u-1)**2)+.02*q,.40*q),14,14,'shovelsteel'); m.grid(lambda u,q:((.5-u)*.25*(1-.55*max(0,(.28-q)/.28)**2),-.009-.030*(1-(2*u-1)**2)+.02*q,.40*q),14,14,'shovelsteel'); m.cyl(.023,.24,(0,0,.47),mat='shovelsteel')
        else: m.tube([(0,0,.03),(0,0,1.05)],.019,'newwood',14,1); m.tube([(-.36,0,-.03),(-.18,0,.04),(0,0,.07),(.18,0,.04),(.36,0,-.03)],lambda t:.006+.017*math.sin(pi*t),'shovelsteel',10,4); m.box((.08,.05,.09),(0,0,.07),'shovelsteel',b=.008)
        m.pop(); r.at(m.mesh('SM_'+('Shovel_A','Shovel_B','Pickaxe')[i]+'_grave'),0,0)
    [r.at('Weeds',x,y,i,0,i%3,s=.4) for i,(x,y) in enumerate(((-2.9,3.9),(-3.1,4.6),(-2.6,4.9),(-3.4,5.4)))]; facade(r,(-15.,13),(-8.6,38),8.6,8,3 if 0 else 2,ww=1.25,wh=1.6,z0=1.4,st=3.5,dep=9,pipes_=2); y=40; gates(r,-1.7,3.2,y,4.4,1); pwall(r,(4.2,y),(40,y-2),3.5,wire=False); pwall(r,(-8.4,y),(-2.7,y),3.3,wire=False); m=MB(4); m.box((9,2.2,.95),(12.2,33,.48),'greyplank',b=.02); [m.box((2.6,.3,.95-.22*k),(12.4,31.8-.3*k,(.95-.22*k)/2),'greyplank',b=.01) for k in range(4)]; r.at(m.mesh('SM_YardPlatform'),0,0); snowtop(r,(7.7,33),(16.7,33),2.2,.95,.06); r.at('Flagpole',12.1,34.4); hills(r,HL(.8),1300,9); return r
DEF('clod','@flat',1,c='4d3d2f',rough=.95); DEF('shovelsteel','@worn',1,c='56504a',T='E03_UtilityGrey',chip='6b4630',wear=.6,rust=.7,rough=.5)
@view(74)
def delivery():
    r=Out(74,'delivery',266,1.6); Land(.36,6,ruts=[([(2.6,1.6),(1.6,5),(-.2,10),(-1.6,15)],1.75,.36,.075,1),([(.6,1.8),(1.,6),(2.6,11),(4.,17)],1.75,.36,.075,1),],bare=[(1,8,5,8,.3)],pud=.6,banks=[([(-3.6,3.4),(-2.7,4.4)],.3,.5),([(3.7,4.),(3.2,4.4)],.3,.5)]).mesh(r,-30,30,1.4,40)
    for s,x in((-1,-2.95),(1,3.35)): pier(r,x,4.3,.85,3.6); r.at('YardGate',x-s*.45,4.2,1.66 if s<0 else pi-1.62,.1,2 if 0 else 2,s=(.65,-1 if s<0 else 1,.88))
    P,an=facade(r,(-6.5,8),(-1.8,24.),9.4,9,3,ww=1.05,wh=1.45,z0=1.35,st=3.1,dep=9,pipes_=2,chim=0); r.at('Truck',-1.55,11.8,-.62,0,1); y=21.5; pwall(r,(-1.8,y),(10.4,y),3.0,mt='z_block' if 'z_block' in M else 'z_wallc',wire=False); pwall(r,(10.4,y),(10.6,8),3.0,wire=False); block_drums(r,[(-.75,20.6),(-.1,20.7),(.6,20.6),(1.3,20.7)]); [r.at('CrateArmy',x,y_,.05*i,z,1,s=1.15) for i,(x,y_,z) in enumerate(((3.0,20.4,0),(4.4,20.5,0),(4.4,20.5,.72)))]; r.at('CoalPile',7.6,18.4,0,0,0,s=1.15); snowtop(r,(6.4,18.6),(8.6,18.2),1.0,.85,.10); X,Y=r.g(1680-962,392); r.at('HandCart',X,Y,.1,0,0); [r.at('SackGrain',*r.g(x-962,y_),i,0,0) for i,(x,y_) in enumerate(((1725,398),(1760,402)))]; r.at('Shovel',9.7,15.5,1.2,.0)
    shed_(r,(8.,33),(17.5,33),12,4.2,1.9,door=(2.,3.,2.8),wins=((-2.2,1.2,2.,1.1),),lamp=True); m=MB(4); m.lathe([(1.0,0),(.62,15.)],28,'chimbrick',cap=(1,1)); m.lathe([(.74,14.6),(.76,15.1),(.55,15.12)],28,'extconcrete',cap=(0,0)); r.at(m.mesh('SM_BrickChimney'),9.8,40); r.cond([(3.6,31,3.2),(3.6,31,4.4),(8.4,33,4.4)],.22,mat='ragwrap' if 'ragwrap' in M else 'pipe'); r.cond([(5.2,31,3.2),(5.2,31,3.9),(8.4,33,3.9)],.16,mat='ragwrap' if 'ragwrap' in M else 'pipe'); poles(r,[(-9,14),(-.4,28),(2.4,46)],9.5); hills(r,HL(1.25),1400,11); return r
DEF('chimbrick','@worn',1,c='6d5346',T='E03_UtilityGrey',chip='8a7565',wear=.5,rough=.9)
@view(75)
def service():
    r=Out(75,'service',297,1.6); Land(.36,7,ruts=[([(-1.4,1.5),(-1.2,5),(-.1,9),(1.4,14),(1.7,26)],1.75,.36,.11,0)],banks=[([(1.4,3.5),(1.7,8),(3.3,13)],.13,.7),([(-3.2,3),(-3.,6),(-2.,9.5)],.16,.6)]).mesh(r,-25,20,1.4,44)
    shed_(r,(-5.5,7.7),(-2.2,11.2),9,3.1,1.5,door=(.25,2.5,2.7),lamp=True); shed_(r,(-3.0,13.4),(1.3,16.4),7,2.9,1.5,door=(.75,1.9,2.5),wins=((-1.45,1.3,1.1,1.0),)); shed_(r,(1.3,17.9),(4.1,20.8),7,2.6,1.2,door=(.2,1.7,2.2)); r.at('SawnTimber',-30,60) if 0 else None; m=MB(6)
    for i in range(9):
        for j in range(9-i//3): k_=m.r.uniform(.8,1.12); xx,zz=-4.66+j*.145+(i%2)*.07,.075+i*.122; m.lathe([(.070*k_,-.55),(.072*k_,-.5),(.068*k_,.55)],14,'bark',(xx,4.9+rr(m,-.09,.09),zz),(pi/2,0,rr(m,-.03,.03)),dent=.008); m.lathe([(.001,0),(.064*k_,.002)],14,'greyplank',(xx,4.33+rr(m,-.02,.02),zz),(pi/2,0,0),cap=(0,0))
    r.at(m.mesh('SM_LogStack'),-.35,1.9); snowtop(r,(-4.9,6.8),(-3.8,6.8),1.0,1.16,.10); r.at('PumpUnit' if 'PumpUnit' in REG else 'CoalBox',-1.75,13.0,.6,.3); m=MB(5); m.box((1.5,.8,.35),(0,0,.17),'extconcrete',b=.02); r.at(m.mesh('SM_PumpPlinth'),-1.75,13.0,.6); r.at('CoalBox',1.5,16.7,.4,0,0); [r.at('CoalPile',1.5,16.7,0,.3,0,s=.22)]
    facade(r,(8.8,21.),(3.5,4.3),10.4,7,3,ww=1.05,wh=1.5,z0=1.5,st=3.3,dep=9,pipes_=1,chim=0); block_drums(r,[(3.7,9.1),(3.75,8.2)]); poles(r,[(-1.6,-10),(2.54,11.1),(4.6,24),(5,44)],7.4); pwall(r,(3.6,34),(11,34),3.4); r.at('TowerSquare',6.6,40,.2); m=MB(4); m.cyl(.36,9,(0,0,4.5),mat='soot',seg=32); m.cyl(.42,.25,(0,0,8.8),mat='soot',seg=32); r.at(m.mesh('SM_ShedChimney'),-10.4,18); hills(r,HL(1.05),1300,13); [r.at('TreeBare',x,y,x,0,i%5,s=1.) for i,(x,y) in enumerate(((-11,25),(-7,29),(-14,22)))]; return r
@view(76)
def heating():
    r=Out(76,'heating',300,1.6); Land(.28,8,ruts=[([(4.4,1.5),(4.6,6),(5.4,14),(9.,34)],1.7,.36,.10,1)],banks=[([(3.,2.5),(3.4,7),(5.2,20)],.12,.5),([(7,3),(7.6,12),(12,34)],.30,.7)],bare=[(-.4,5.6,1.8,1.4,.8),(1.6,9,1.4,6,.5)],pud=.8).mesh(r,-20,40,1.4,60)
    P,an=facade(r,(-6.4,5.),(5.2,40.),9.,15,3 if 0 else 2,ww=1.1,wh=1.55,z0=2.1,st=3.4,dep=9,pipes_=4,chim=1); pier(r,-3.4,6.4,.95,3.5); r.at('YardGate',-3.9,6.3,pi+1.2,.1,2,s=(.6,1,.9)); a=np.array([-1.55,5.3]); d=np.array([.30,1.]); d/=np.linalg.norm(d); n=np.array([d[1],-d[0]]); mt='lagcloth'
    for off,z,R_ in((0,1.52,.235),(.46,1.02,.20)):
        p=a+n*off; q=p+d*.0; Q=[(q[0]-d[0]*.0,q[1],.35),(q[0],q[1],z-.42),(q[0]+d[0]*.12,q[1]+d[1]*.12,z-.12),(q[0]+d[0]*.42,q[1]+d[1]*.42,z)]+[tuple(p+d*t)+(z,) for t in np.arange(1.2,36,1.2)]; m=MB(int(z*9)); m.tube([r.w(*k) for k in Q],lambda t:R_*(1+.02*math.sin(t*900)),mt,34,6); 
        for t in np.arange(.6,34,.62): c=p+d*t; m.push(r.w(*c,z),(pi/2,0,r.a-math.atan2(d[0],d[1]))); m.lathe([(R_+.004,-.014),(R_+.014,-.010),(R_+.014,.010),(R_+.004,.014)],30,'steelrust' if int(t*10)%3==0 else 'lagband',cap=(0,0)); m.pop()
        [m.lathe([(R_+.004,zz),(R_+.02,zz+.02),(R_+.02,zz+.05),(R_+.004,zz+.07)],30,'steelrust',r.w(q[0],q[1],0),cap=(0,0)) for zz in(.40,z-.62)]; put(m.mesh('SM_LaggedMain'),c=r.c); snowtop(r,tuple(p+d*.5),tuple(p+d*34),R_*1.1,z+R_*.93,.045,'PipeSnow',int(z*5))
    m=MB(8); m.push((*r.w(*(a+n*.23))[:2],.2),(0,0,r.a-math.atan2(d[0],d[1]))); m.box((1.15,.85,.42),(0,0,0),'extconcrete',b=.03); m.pop()
    for t in np.arange(3.2,34,3.6): c=a+d*t+n*.23; m.push((*r.w(*c)[:2],.40),(0,0,r.a-math.atan2(d[0],d[1]))); m.box((1.0,.45,.82),(0,0,0),'extconcrete',b=.02); m.pop()
    c=a+d*6.2; m.push(r.w(*c,1.52),(pi/2,0,r.a-math.atan2(d[0],d[1]))); m.lathe([(.245,-.5),(.25,-.49),(.25,.49),(.245,.5)],36,'galv',cap=(0,0)); m.pop(); put(m.mesh('SM_PipeSupports'),c=r.c); c=a+n*.46+d*1.9; m=MB(9); m.push(r.w(*c,1.02),(pi/2,0,r.a-math.atan2(d[0],d[1]))); m.lathe([(.20,-.12),(.26,-.05),(.275,-.03),(.275,.03),(.26,.05),(.20,.12)],34,'steelrust',cap=(0,0)); m.pop(); [m.lathe([(.012*k,0),(.007*k,-.2*k),(.001,-.45*k)],8,'ice',r.w(c[0]+rr(m,-.1,.1),c[1]+rr(m,-.12,.12),.80),cap=(0,0)) for k in(.5,.7,1.,.6,.8,.4,.55)]; m.tube([r.w(c[0],c[1],.8),r.w(c[0]+.01,c[1],.4),r.w(c[0],c[1],.02)],.006,'ice',8,3); put(m.mesh('SM_LeakingJoint'),c=r.c)
    [r.at('Weeds',*(a+n*.7+d*t),t,0,int(t)%3,s=.35) for t in np.arange(.8,8,.8)]; poles(r,[(-2,-14),(4.8,13),(8.5,28),(11.5,40)],7.6); shed_(r,(12.5,46),(21.5,46),12,3.6,1.8,door=(0,2.6,2.7),wins=((-3,1.2,1.2,1.1),(3,1.2,1.2,1.1))); m=MB(4); m.lathe([(.55,0),(.40,9)],24,'steelrust'); r.at(m.mesh('SM_BoilerChimney'),16.5,50); pwall(r,(24,44),(9.4,8),3.2,wire=False); pwall(r,(6,52),(12,52),3.2); hills(r,HL(.95),1200,15); [r.at('TreeBare',x,y,x,0,i%5,s=1.) for i,(x,y) in enumerate(((12.4,14),(14,19),(16.5,24)))]; smoke(r,16.5,50,9.); return r
DEF('lagcloth','@peel',.8,a='978c78',b='978c78',ln=-5,peel=.18,damp=1.,A='C08_Render',grime=1.2); DEF('lagband','@flat',1,c='6f675a',rough=.7)
def smoke(r,x,y,z,s=1.):
    """steam plume as a soft volume"""
    mt=bpy.data.materials.get('M_Smoke')
    if not mt:
        mt=bpy.data.materials.new('M_Smoke'); mt.use_nodes=True; t=mt.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); v=t.nodes.new('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value=(.95,.96,1,1); v.inputs['Emission Strength'].default_value=.05; v.inputs['Emission Color'].default_value=(.75,.8,.9,1); c=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.8; n.inputs['Detail'].default_value=5; g=t.nodes.new('ShaderNodeTexGradient'); g.gradient_type='SPHERICAL'; a=t.nodes.new('ShaderNodeMath'); a.operation='MULTIPLY'; b=t.nodes.new('ShaderNodeMath'); b.operation='SUBTRACT'; b.inputs[1].default_value=.44; b.use_clamp=True; d=t.nodes.new('ShaderNodeMath'); d.operation='MULTIPLY'; d.inputs[1].default_value=2.2; L=t.links.new; L(c.outputs['Object'],n.inputs[0]); L(c.outputs['Object'],g.inputs[0]); L(n.outputs[0],b.inputs[0]); L(g.outputs[1],a.inputs[0]); L(b.outputs[0],a.inputs[1]); L(a.outputs[0],d.inputs[0]); L(d.outputs[0],v.inputs['Density']); L(v.outputs[0],o.inputs['Volume'])
    for i in range(5): m=MB(1); m.lathe([(.001,-1),(.5,-.86),(.86,-.5),(1,0),(.86,.5),(.5,.86),(.001,1)],20,'black',cap=(0,0)); me=m.mesh('SM_Smoke'); me.materials.clear(); me.materials.append(mt); r.at(me,x+.6*i*s+.12*i*i*s,y,i*1.3,z+.9*s+1.15*i*s,s=(.8+.38*i)*s)
@view(77)
def lane():
    r=Out(77,'lane',297,1.6); Land(.44,9,ruts=[([(-1.,1.6),(.8,5),(4.,11),(13,30)],1.7,.40,.09,0)],banks=[([(-3.6,5.),(-1.6,8.),(9,27)],.16,.55),([(2.6,3.),(5.4,8),(15,26)],.22,.7)],bare=[(0,5,2.5,3,.5)],pud=.9).mesh(r,-20,50,1.4,60)
    a=np.array([-1.05,9.]); b=np.array([13.5,40.]); pwall(r,tuple(a),tuple(b),3.05,butt=9,wire=-1); u_=(np.array(r.g(320,441))-np.array(r.g(165,464))); u_/=np.linalg.norm(u_); pier(r,*(np.array(r.g(320,441))+u_*.42),.8,3.4,math.atan2(u_[1],u_[0])); pier(r,*(np.array(r.g(165,464))-u_*.47),.9,3.5,math.atan2(u_[1],u_[0])); p_,q_=np.array(r.g(165,464)),np.array(r.g(320,441)); an_=math.atan2(*(q_-p_)[::-1]); w_=np.linalg.norm(q_-p_)/2; r.at('YardGate',*p_,an_,.04,1,s=(w_/2.2,-1,.92)); r.at('YardGate',*q_,an_+pi,.04,1,s=(w_/2.2,1,.92)); pwall(r,(-5.8,2.6),(-4.2,5.3),3.1,wire=-1); facade(r,(-12,14),(6.5,41),9.4,11,3,ww=1.05,wh=1.4,z0=1.6,dep=9,pipes_=3); d=(b-a)/np.linalg.norm(b-a); n=np.array([-d[1],d[0]]); m=MB(3); Q=[]
    for k in range(10): p=a+d*(1.+k*3.4)+n*2.0; m.cyl(.045,4.6,r.w(p[0],p[1],2.3),mat='steelrust',seg=10); Q.append(p); [m.lathe([(.02,0),(.055,.03),(.035,.06),(.055,.09),(.001,.12)],12,'porcelain',r.w(p[0]+.05,p[1]-.05,z),cap=(0,0)) for z in(3.3,3.8,4.3)]
    [m.tube([r.w(*p,z),r.w(*q,z-.03)],.004,'steelrust',4,1,cap=False) for p,q in zip(Q,Q[1:]) for z in(2.9,3.35,3.85,4.35)]; put(m.mesh('SM_ElectricFence'),c=r.c); r.at('TowerSquare',13.6,42,.4); pwall(r,(14,42),(40,46),3.2); [r.at('Weeds',3.7+rr(m,-.6,1.4),6.2+rr(m,-1.6,2.),i,0,i%3,s=1.15) for i in range(12)]; hills(r,HL(1.),1300,17); return r
@view(78)
def tower():
    r=Out(78,'tower',425,1.6); Land(.28,10,ruts=[([(1.,2.),(-.6,6),(-2.4,12),(-1.2,24)],1.8,.45,.08,1)],banks=[([(-.2,9),(1.,8),(2.4,6.6)],.30,.6),([(-8,9),(-5,10.5)],.25,.7)]).mesh(r,-30,30,1.4,50); X,Y=4.3,14.6; m=MB(8); mt='towerconc'; m.push(r.w(X,Y,0)); m.box((4.6,4.6,1.65),(0,0,.75),mt,(0,0,.32),b=.03); m.lathe([(2.02,1.55),(1.95,2.6),(1.80,4.4),(1.62,6.55)],72,mt,cap=(0,0)); [m.lathe([(R_+.002,z-.012),(R_-.012,z),(R_+.002,z+.012)],72,'black',cap=(0,0)) for z,R_ in((2.6,1.95),(3.5,1.875),(4.4,1.80),(5.3,1.725))] if 0 else None
    m.lathe([(1.62,6.5),(2.75,6.95),(2.78,7.0),(2.78,7.25),(2.7,7.28)],8,mt,(0,0,0),(0,0,pi/8),cap=(1,1)); R8=[(1.95*math.cos(pi/8+k*pi/4),1.95*math.sin(pi/8+k*pi/4)) for k in range(8)]; [wall(m,R8[k],R8[(k+1)%8],7.2,9.75,.14,[(.17,1.32,8.05,9.35)],mt,mt,step=.5) for k in range(8)]
    for k in range(8): a=pi/4*(k+1); c=1.95*math.cos(pi/8)-.02; m.push((c*math.cos(a),c*math.sin(a),8.7),(0,0,a+pi/2)); m.box((1.16,.012,1.3),(0,0,0),'panedark',b=0); [m.box((.045,.07,1.3),(x,0,0),'iron',b=.003) for x in(-.56,-.19,.19,.56)]; [m.box((1.16,.07,.045),(0,0,z),'iron',b=.003) for z in(-.63,.25,.63)]; m.pop()
    m.lathe([(2.95,9.72),(3.0,9.75),(3.0,9.95),(.05,10.55)],8,mt,(0,0,0),(0,0,pi/8),cap=(1,0)); m.lathe([(2.96,9.96),(1.6,10.27),(.03,10.62)],8,'snowcap',(0,0,0),(0,0,pi/8),cap=(0,0)); V8=[(2.68*math.cos(pi/8+k*pi/4),2.68*math.sin(pi/8+k*pi/4)) for k in range(8)]; [m.tube([(*v,z) for v in V8],.022,'steelrust',10,1,True) for z in(7.75,8.2)]; [m.cyl(.022,.95,(*v,7.72),mat='steelrust',seg=10) for v in V8]
    for _ in range(90): k=m.r.randrange(8); t=m.r.random(); p=[2.98*(math.cos(pi/8+k*pi/4)*(1-t)+math.cos(pi/8+(k+1)*pi/4)*t),2.98*(math.sin(pi/8+k*pi/4)*(1-t)+math.sin(pi/8+(k+1)*pi/4)*t)]; h=m.r.uniform(.08,.4); m.lathe([(.016,0),(.009,-h*.5),(.001,-h)],7,'ice',(*p,9.76),cap=(0,0))
    m.tube([(-1.62,-1.02,6.4),(-1.75,-1.08,4.4),(-1.88,-1.15,2.2)],.025,'pipe',10,2); lx,ly,lz=-2.95,-.9,7.75; m.tube([(-2.5,-.75,7.3),(-2.8,-.85,7.5),(lx+.2,ly,lz)],.03,'iron',10,2); m.push((lx,ly,lz),(.35,.0,-.95)); m.lathe([(.12,.42),(.24,.30),(.29,0),(.31,-.05),(.28,-.05)],32,'iron',(0,0,0),(-pi/2,0,0),cap=(1,0)); m.lathe([(.001,-.02),(.275,-.02)],32,'searchglow',(0,0,0),(-pi/2,0,0),cap=(0,0)); m.pop(); m.pop(); put(m.mesh('SM_RoundWatchtower'),c=r.c); snowtop(r,(X-2.2,Y-1.9),(X+1.7,Y-2.3) if 0 else (X+1.3,Y-2.9),1.0,1.57,.10); L_=light(r.w(X-3.1,Y-1.1,7.7),'SPOT',420,(1,.90,.70),c=r.c); L_.data.spot_size=1.5; L_.data.shadow_soft_size=.25; L_.rotation_euler=(Vector(r.w(X-.7,Y-1.5,3.4))-L_.location).to_track_quat('-Z','Y').to_euler()
    pwall(r,(5.9,13.4),(6.4,3.6),5.2,t=.45); pwall(r,(-1.2 if 0 else 1.2,21),(2.6,16.),4.2); gates(r,-6.2 if 0 else -6.6,-1.0,20,4.4,1,(0.,1.45)); pwall(r,(-16,20),(-8.,20),3.4); pwall(r,(0,20),(1.2,20),3.4); facade(r,(-22,30),(-1.,46),9.2,11,3,ww=1.05,dep=9,pipes_=2); facade(r,(1,60),(16,60),8,7,2,dep=9,pipes_=0); hills(r,[(130,[(-190,62),(-90,56),(-20,40),(40,30),(110,34),(210,40)]),(270,[(-380,110),(-150,96),(0,84),(140,80),(400,100)])],1500,19); [r.at('TreeBare',x,y,x,0,i%5,s=1.3) for i,(x,y) in enumerate(((-9.5,13),(-15,17),(-19,22)))]; return r
DEF('towerconc','@peel',1.5,a='99917f',b='99917f',ln=-5,peel=.18,damp=1.2,A='C08_Render',block=(1.6,.9)); DEF('searchglow','@flat',1,c='fff2d2',emit=14.)
@view(79)
def lightcourt():
    r=Out(79,'lightcourt',276,1.6,c0='66758e',c1='93a2bb'); L_=Land(.05,11,paths=[([(1.2,1.5),(1.,5),(1.6,12),(2.3,21)],.75,.42)],bare=[(2.0,4,.6,3,.4)]); h0=L_.h
    def h(x,y): z,m_,w=h0(x,y); wl=-4.1+(y-2)*.255; k=np.clip(1-(x-wl)/2.7,0,1); rip=.5+.5*np.sin(2*pi*(y*.42+x*.55+1.3*nz(x,y,.45,4,5))); z=z+k**1.5*.95*(.86+.14*rip*(1-k*.5))*(.75+.5*nz(x,y,.35,3,6)); m_=m_*(1-np.clip(k*3,0,1)); return z,m_,w
    L_.h=h; L_.mesh(r,-9,9,1.2,24,mat='groundice',near=.018)
    for a,b,nm in(((-4.1,1.),(1.0,21.),'WingL'),((4.2,21.),(4.0,1.0),'WingR')):
        P,an=facade(r,a,b,3.35,8,1,ww=1.05,wh=1.0,z0=1.55,dep=7,eave=.75,roofh=1.7,pipes_=0,chim=0,name=nm,barn=7); L=math.dist(a,b); icicles(r,P(.2,.76),P(L-.2,.76),3.36,160,.35,3); nm=='WingL' and icicles(r,P(6.2,.76),P(8.0,.76),3.36,16,1.15,5); m=MB(3); m.push((*r.w(*P(L/2,.20))[:2],.33),(0,0,r.a+an)); m.box((L,.06,.72),(0,0,0),'extbase',b=.008); m.pop(); put(m.mesh('SM_BaseBand'),c=r.c)
    facade(r,(.8,21.3),(4.4,21.3),3.0,1,1,skipw=((0,0),),dep=4,roofh=.7,pipes_=0,chim=0,name='EndLink'); X,Y=3.86,5.; m=MB(5); m.box((.14,.75,.12),(-.05,0,.80),'extconcrete',b=.01); [m.box((.14,.12,.62),(-.05,s*.32,.45),'extconcrete',b=.01) for s in(-1,1)]; m.box((.02,.52,.56),(-.02,0,.45),'black',b=0); m.grid(lambda u,q:(-.08-.42*q**1.4+.02*float(nz(u*6,q*4,1,3,2)),(u-.5)*(.26+.34*q),.42*(1-q)**.6+.03*float(nz(u*9,q*3,1,3,3))),16,24,'ice'); r.at(m.mesh('SM_DrainOutletIce'),X,Y); hills(r,[(95,[(-120,50),(-60,46),(-10,40),(25,34),(60,42),(120,50)]),(220,[(-300,60),(0,42),(80,58),(300,70)])],1500,21); return r
DEF('extbase','@peel',2,a='4f4e4c',b='4f4e4c',ln=-5,peel=.25,damp=1.2,A='C08_Render')
@view(80)
def apron():
    r=Out(80,'apron',264,1.6); Land(.36,12,ruts=[([(1.8,1.5),(2.0,5),(4.4,10),(11,18)],1.7,.42,.06,1),([(3.0,1.5),(3.6,5),(6.6,10),(13,17)],1.6,.42,.05,1)],banks=[([(5.8,3.4),(7.6,7.4),(12,10)],.85,1.1),([(-3.6,3),(-2.4,3.4)],.2,.5)],bare=[(-.5,7,3,3,.5),(4,9,6,6,.25)]).mesh(r,-20,40,1.3,60)
    P,an=facade(r,(-6.2,6.2),(5.6,15.4),3.4,3,1,ww=2.4,wh=1.6,z0=1.15,dep=8,eave=.65,roofh=2.0,pipes_=0,chim=0,skipw=((1,0),),doors=((7.0,2.3,2.7),),name='Workshop',barn=11); L=math.dist((-6.2,6.2),(5.6,15.4)); icicles(r,P(0,.67),P(L,.67),3.4,130,.32,2)
    for s,u in((-1,5.1),(1,8.95)): m=MB(3); m.box((1.25,.05,2.7),(0,0,1.4),'dooroliv',b=.004); [m.box((1.23,.03,.11),(0,-.035,z),'dooroliv',b=.003) for z in(.12,1.4,2.68)]; [m.box((.11,.03,2.66),(x,-.035,1.4),'dooroliv',b=.003) for x in(-.57,.57)]; m.tube([(-.52,-.035,.18),(.52,-.035,1.34)],.04,mat='dooroliv',seg=4,sub=1); r.at(m.mesh('SM_SlidingDoor'),*P(u,.25),an)
    m=MB(4); m.push((*r.w(*P(7.,.28))[:2],2.86),(0,0,r.a+an)); m.box((5.6,.06,.10),(0,0,0),'steelrust',b=.004); m.pop(); put(m.mesh('SM_DoorTrack'),c=r.c); q=P(7.,-2.6); r.at('Workbench',*q,an); q2=P(7.6,-4.); r.at('DieselGenerator',*q2,an+1.57,0,0,s=.6); [r.lamp(*P(6.6+1.1*i,-2.5-i),2.9,130,(1,.80,.5)) or r.at('TubeLight',*P(6.6+1.1*i,-2.5-i),an,3.2) for i in(0,1)]
    X,Y=r.g(1120-962,480); r.at('BarrowCart',-2.25,4.85,1.95,0,0,s=1.15); m=MB(7); [m.box((2.2,.13,.11),(rr(m,-.1,.1),-.36+.15*(k%6)*.95,.80+.125*(k//6)),'newwood',(0,0,rr(m,-.02,.02)),b=.006) for k in range(15)]; [m.tube([(x,-.46,.74),(x,-.47,1.1),(x+.04,0,1.16),(x,.42,1.1),(x,.43,.74)],.013,'rope',8,3) for x in(-.6,.55)]; r.at(m.mesh('SM_RopedTimber'),-2.25,4.85,.38); snowtop(r,(-3.2,4.5),(-1.3,5.25),.8,1.14,.05)
    block_drums(r,[P(4.2,.75),P(3.5,.8)]); [r.at('CrateArmy',*P(u,.9),an+.1*i,0,1,s=1.05) for i,u in enumerate((10.3,11.5))]; Pg,ag=shed_(r,(8.6,17.6),(13.6,20.8),11,3.0,1.5,door=(-.6,2.9,2.6),open_=1.5,doorm='dooroliv',sidewin=5,vent=False); q=Pg(2.3,-3.2); r.at('Truck',*q,ag,0,1,s=.86); r.lamp(*Pg(2.3,-1.),2.5,60,(1,.85,.6)); facade(r,(8,44),(26,44),8.8,9,3,ww=1.,dep=9,pipes_=0,chim=4); r.at('TowerSquare',26,38,.1,0,1); m=MB(4); m.lathe([(.8,0),(.55,13)],24,'chimbrick'); r.at(m.mesh('SM_StackFar'),27,60); smoke(r,27,60,13,1.5); y=30; gates(r,24.5,30.,y,4.2,1); pwall(r,(18,y),(23.5,y),3.2); pwall(r,(31,y),(50,y),3.2); hills(r,HL(1.1),1400,23); return r
DEF('dooroliv','@worn',1,c='5a5f4e',T='E01_BlueDoor',chip='5b4a3a',wear=.4,rust=.4,rough=.6)
@view(81)
def garage():
    r=Out(81,'garage',291,1.6); Land(.40,13,ruts=[([(.2,1.6),(1.0,5),(1.9,9.4)],1.75,.42,.05,1),([(-1.4,2),(.2,6),(1.4,9.4)],1.7,.40,.05,1)],banks=[([(-6,4.2),(-3.4,5.6)],.30,.7),([(3.2,4.4),(4.,5.2)],.3,.6)],flat=[(-3.2,40,9.6,40,.03)] if 0 else ()).mesh(r,-25,25,1.4,11.2)
    m=MB(4); P4=[r.w(*q)[:2] for q in((-14,10.4),(14,10.4),(14,60),(-14,60))]; poly(m,P4,.05,'z_floorwet'); put(m.mesh('SM_GarageFloor'),c=r.c); y=10.6; m=MB(5); H=4.9
    m.box((9.6,.7,1.05),(.9,y,H-.5),'z_ext',b=.02); [m.box((.9,.75,H),(x,y,H/2),'z_ext',b=.02) for x in(-2.0,5.2)]; r.at(m.mesh('SM_GaragePortal'),0,0); snowtop(r,(-3.9,y),(5.7,y),.7,H+.02,.14); 
    W_(r,[(-2.2,y+14),(-2.2,y+.3)],'z_duty' if 0 else 'z_south',0,4.4,name='GarageL',ops=[(2+k*3,3.1+k*3,1.7,3.1) for k in range(4)]) ; W_(r,[(-2.2,y+14),(8.,y+14)],'z_south',0,5.4,name='GarageBack',ops=[(.8+k*2.2,1.7+k*2.2,2.0,3.2) for k in range(4)]); W_(r,[(7.4,y),(7.4,y+14)],'z_south',0,4.4,name='GarageR'); m=MB(6); m.box((10.4,14.4,.12),(2.6,y+7.5,4.95),'eavewood',b=.01); 
    for k in range(4): yy=y+1.2+k*3.2; m.box((9.8,.09,.12),(2.6,yy,4.35),'eavewood',b=.004); m.box((9.8,.09,.12),(2.6,yy,5.1),'eavewood',b=.004); [m.tube([(-2.1+j*.98,yy,4.4 if j%2 else 5.05),(-1.12+j*.98,yy,5.05 if j%2 else 4.4)],.035,'eavewood',4,1) for j in range(10)]
    r.at(m.mesh('SM_GarageTrusses'),0,0); r.at('Truck',2.15,12.9,-.10,.03,0); r.at('Truck',-.1,19.4,-.55,.05,0); r.at('CrateArmy',-1.35,11.7,.1,.05,1,s=1.25); block_drums(r,[(-.75,13.2),(.0,14.0)]); r.at('Workbench',4.1,10.1,1.45,0,0,s=(.8,1,1)); [r.at('PendantTin',x,yy,0,4.4) or r.lamp(x,yy,3.6,520,(1,.92,.8)) for x,yy in((1.6,12.2),(2.9,17.5))]; [setattr(r.lamp(x,yy,zz,e_,(.86,.92,1),kind='AREA',size=3.),'visible_camera',False) for x,yy,zz,e_ in((2.,12.3,4.2,70),(1.5,18.,4.2,150),(3.,22.,3.8,80))]; o=r.lamp(1.8,9.6,3.2,45,(.86,.92,1),kind='AREA',size=2.5); o.rotation_euler=(1.35,0,r.a); o.visible_camera=False
    [r.at(window(.9,1.2,2,3,pane='paneblue',barn=0,bars=False),x,y+13.9,pi,2.6) for x in(-.95,1.25,3.45,5.65)]; [r.at(window(1.1,1.4,2,3,pane='paneblue',bars=False),-2.1,y+14-(2.55+k*3),pi/2,2.4) for k in range(4)]; pier(r,-2.75,8.3,.95,3.45); r.at('YardGate',-2.2,8.2,1.05,.05,0,s=(.60,-1,.98)); pier(r,4.55,6.9,1.05,4.9); r.at('YardGate',3.95,6.8,pi-1.52,.05,0,s=(.62,1,1.32)); pwall(r,(-14,8.6),(-3.2,8.4),2.6,wire=False); facade(r,(-24,37),(-3,33),8.6,10,3,dep=9,pipes_=0); r.at('TowerSquare',-14.,30,.2); [r.at('Weeds',-4.6-i*.35,7.6,i,0,i%3,s=1.1) for i in range(5)]; hills(r,HL(2.7),1200,25); return r
@view(82)
def deliverytruck():
    r=Out(82,'delivery_truck',228,1.65); Land(.34,3,ruts=[([(3.2,1.2),(3.4,4),(4.2,8),(8.,14),(9.4,24)],1.75,.34,.09,1),([(-.6,.8),(.6,4),(2.8,9),(7,14),(8,24)],1.7,.30,.05,1)],banks=[([(6,3),(7.5,7),(12,12)],.10,1.5)],rough=.8).mesh(r,-30,40,.9,45)
    r.at('Truck',.05,6.5,-.50,0,1); P,an=facade(r,(-7.6,8.6),(2.0,15.2),7.4,5,2,ww=1.1,wh=1.5,z0=1.75,st=3.3,dep=9,doors=((3.3,1.1,2.75),),chim=0,pipes_=1); canopy(r,P,3.3,2.6,3.35,1.5,an,5,base=.75,dw=1.05,dh=2.5); facade(r,(6,42),(22,44),8.6,8,3,chim=3,dep=9,pipes_=0); r.at('TowerSquare',18.2,37,.1,0,1); pwall(r,(2,30),(17.4,31),3.2,wire=False); gates(r,18.4,23.4,31.2,4.2,1); r.at('CoalPile',7.6,18.5,0,0,0,s=1.7); snowtop(r,(6.8,18.6),(8.6,18.6),1.,1.5,.08)
    for x,y,z in((8.8,15.2,0),(9.8,15.4,0),(9.3,15.3,.6)): r.at('CrateArmy',x,y,.2,z,1)
    m=MB(5); m.grid(lambda u,q:((u-.5)*1.9,(q-.5)*1.2,1.28-.55*max(0,abs(2*u-1)-.55)**1.2*2-.35*max(0,abs(2*q-1)-.7)+.05*float(nz(u*7,q*6,1.,4,4))),40,30,'tarp'); r.at(m.mesh('SM_CrateTarp'),9.3,15.2,.2); hills(r,HL(1.1),1300,2); return r
@view(83)
def intaketruck():
    r=Out(83,'intake_truck',322,1.6); Land(.24,14,ruts=[([(.2,1.6),(1.6,4),(3.4,8),(3.8,14)],1.75,.40,.07,1),([(3.,2),(3.7,6),(5,12)],1.7,.38,.05,1)],banks=[([(-6,5),(-4.4,5.6)],.4,.8),([(5.4,8.6),(8.4,9)],.4,.7),([(1.8,13.6),(5.4,14.6)],.25,.6)],rough=.8).mesh(r,-20,30,1.3,45)
    r.at('Truck',-1.75,8.5,pi-.24,0,2); P,an=facade(r,(-9.4,8.2),(3.4,14.6),7.4,7,2,ww=1.2,wh=1.6,z0=1.8,st=3.3,dep=9,doors=((10.1,2.2,2.9),),chim=0,pipes_=0,skipw=((5,0),(4,0))); 
    for s in(-1,1): m=MB(3); m.box((1.08,.05,2.86),(0,0,1.44),'gatesteel',b=.004); [m.box((1.04,.02,.09),(0,-.03,z),'gatesteel',b=.003) for z in(.1,1.45,2.8)]; r.at(m.mesh('SM_IntakeDoorLeaf'),*P(10.1+s*.55,-.04),an)
    q=P(10.6,.5); m=MB(1); m.tube([(0,.5,0),(0,.42,.2),(0,.1,.25),(0,0,.08)],.014,'iron',10,4); m.lathe([(.02,.06),(.05,.05),(.19,-.03),(.195,-.035),(.05,.03)],28,'iron',(0,0,.05),cap=(0,0)); m.lathe([(.001,-.09),(.04,-.05),(.03,.02)],16,'glowsoft',(0,0,.03),cap=(0,0)); r.at(m.mesh('SM_IntakeLamp'),*q,an,3.25); r.lamp(*q,3.1,90,(1,.76,.45)); pwall(r,(3.4,15.),(7.4,16.4),3.1); gates(r,8.4 if 0 else 8.6,12.6,16.8,4.0,1); pwall(r,(13.6,17),(30,20),3.1); hills(r,HL(1.05),1300,27); [r.at('TreeBare',x,y,x,0,i%5,s=1.2) for i,(x,y) in enumerate(((9,30),(16,28)))]; return r
