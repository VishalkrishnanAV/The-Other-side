"""third detail pass: soft goods with real folds, varnished desk tops, better beds and cabinet, laundry"""
from p11 import *
import p11; _mn=p11._mn
N3=lambda x,y,z=0.:_mn.noise(Vector((x,y,z)))
for n_,c_,T_ in(('cnavy','30374a','G06_Uniform'),('cslate','474b55','G06_Uniform'),('cbrown','51453a','G06_Uniform'),('cgrey','65625c','G06_Uniform'),('ccream','a39a86','G07_Cotton'),('cwhite','bdb7a8','G07_Cotton'),('cplum','6b4f58','G07_Cotton'),('ccheck','8d857d','G07_Cotton'),('colive','4d4931','G04_Canvas'),('cweb','3f3a2b','G04_Canvas'),('cpink','8f7274','G07_Cotton'),('crust','96583b','G07_Cotton')): DEF(n_,'@worn',.5,c=c_,T=T_,cloth=True)
DARK=('cnavy','cslate','cbrown','cgrey','cnavy','cslate'); PALE=('ccream','cwhite','cgrey')
def garment(m,c,W,D,t,mt,rz,plies,sd,sag=.0):
    """one folded garment: a stack of thin plies joined by a round fold along the front edge (-Y), loose at the back, wrinkled"""
    ca,sa=math.cos(rz),math.sin(rz); th=t/plies
    for k in range(plies):
        w_=W*(1-.05*abs(N3(k*3.1,sd,1.))*2); d_=D*(1-.06*abs(N3(k*2.3,sd,5.))*2); z0=k*th
        def f(u,q,z0=z0,k=k,w_=w_,d_=d_):
            x=(q-.5)*w_; a=2*pi*u; ex=abs(2*q-1); sh=(1-ex**14)**.5 if ex<1 else 0; e=(abs(math.cos(a))**9+abs(math.sin(a))**2.0)**(-.11) if 0 else 1
            y=-d_/2*math.copysign(abs(math.cos(a))**.35,math.cos(a)); h=math.copysign(abs(math.sin(a))**.75,math.sin(a))*th*.56
            fr=max(0,-y/d_*2)**4; wr=.010*N3(x*7,y*6+k,sd)+.006*N3(x*19,y*15,sd+k*2)+.004*fr*math.sin(x*34+sd*3+k)
            X=x*(1-.03*(1-sh))+.012*N3(y*5,k,sd)+.006*N3(x*11,z0*60,sd); Y=y+.014*N3(x*6,k*1.7,sd+2)+.006*N3(x*17,k*3.,sd); Z=z0+th*.5+h*(.35+.65*sh)*(1+.5*N3(x*8,y*5,sd+k))+wr*(.6+.4*k/plies)-sag*(2*q-1)**2*.6-.012*fr*(k>0)
            return (c[0]+X*ca-Y*sa,c[1]+X*sa+Y*ca,c[2]+max(.001,Z))
        m.grid(f,28,44,mt,uv=lambda u,q,p:(p[0]*2,p[1]*2+p[2]*6))
def tape(m,p,l,mt='ccream',s=0): m.grid(lambda u,q:(p[0]+(u-.5)*.016+.008*math.sin(q*6+s),p[1]-.006-.01*math.sin(q*4),p[2]-l*q),2,14,mt,two=0); m.grid(lambda u,q:(p[0]+(.5-u)*.016+.008*math.sin(q*6+s),p[1]-.007-.01*math.sin(q*4),p[2]-l*q),2,14,mt)
@prop(8)
def FoldPile(v):
    n=[5,3,6,2,4,5,4,3][v]; m=MB(1300+v); z=0; R=random.Random(v*7+3); 
    for i in range(n):
        t=R.uniform(.034,.058); mt=R.choice(DARK if R.random()<.76 else PALE) if v not in(1,3) else R.choice(DARK if v==3 else PALE+('cslate',)); garment(m,(R.uniform(-.018,.018),R.uniform(-.015,.015),z),R.uniform(.35,.41),R.uniform(.27,.31),t,mt,R.uniform(-.09,.09),R.choice((2,2,3)),v*11+i*1.7,.012*(i==n-1)); z+=t*.86
        if v!=3 and R.random()<.18: tape(m,(R.uniform(-.12,.12),-.155,z),R.uniform(.05,.11),s=i)
    return m
@prop(3)
def BlanketRolls(v):   # folded blankets stacked and slightly slumped
    m=MB(1395+v); z=0
    for i in range(3 if v!=1 else 2): garment(m,(.01*i,.008*(-1)**i,z),.62,.30,.075,('cbrown','cslate','cgrey')[(i+v)%3],.03*(-1)**i,3,40+i+v*5,.01); z+=.062
    return m
def bundle(m,W,D,H,mt,sd,knot_=True,cord=None):
    """cloth tied up by its corners: slumped belly, pleats gathering into the knot, two ears"""
    def f(u,q):
        a=2*pi*u; r=(1-(1-min(1,q/.42))**2.2)**.5 if q<.42 else max(.10,max(0.,1-(min(1.,(q-.42)/.58))**1.7)**.85); pl=q>.35 and (q-.35)/.65 or 0; k=(abs(math.cos(a))**2.6+abs(math.sin(a))**2.6)**(-1/2.6)
        r*=1+.09*N3(math.cos(a)*1.4,math.sin(a)*1.4,q*2+sd)+.10*pl*math.sin(11*a+sd+3*N3(math.cos(a)*2,math.sin(a)*2,sd))+.03*N3(math.cos(a)*6,math.sin(a)*6,q*7+sd)
        z=H*(q**.8 if q<.42 else .5+(.5)*((q-.42)/.58)**.8); return (W/2*k*r*math.cos(a),D/2*k*r*math.sin(a),max(.001,z*(1+.05*N3(math.cos(a)*2,math.sin(a)*2,sd))))
    m.grid(f,96,44,mt,uv=lambda u,q,p:(u*W*7,q*H*5))
    if knot_:
        m.lathe([(.001,-.028),(.022,-.022),(.032,0),(.026,.020),(.001,.028)],24,mt,(0,0,H+.012),(.3,.2,sd))
        for s in(-1,1):
            g=lambda u,q,s=s:(s*(.012+.105*q)*1.,(u-.5)*(.018+.075*math.sin(pi*min(1,q*.85+.08)))+.012*math.sin(q*5+s),H+.018+.05*math.sin(q*2.4)-.075*q*q+.014*math.sin(u*9+q*4)); m.grid(g,10,14,mt); m.grid(lambda u,q:tuple(a-b for a,b in zip(g(1-u,q),(0,0,.004))),10,14,mt)
    if cord:
        for ax in(0,1): m.tube([(W*.52*math.cos(t),0,H*.5+H*.53*math.sin(t)) if ax==0 else (0,D*.52*math.cos(t),H*.5+H*.53*math.sin(t)) for t in np.linspace(-.9,pi+.9,30)],.0032,'rope' if 'rope' in M else 'strawtick',7,1)
@prop(6)
def KnotBundle(v): m=MB(1310+v); W,D,H,mt=[(.36,.28,.20,'cplum'),(.33,.26,.18,'ccream'),(.38,.30,.23,'cslate'),(.31,.27,.17,'cpink'),(.34,.27,.19,'ccheck'),(.36,.28,.21,'cgrey')][v]; bundle(m,W,D,H,mt,v*3.7+1); return m
_pw=REG['ParcelWrapped']
@prop(3)
def ParcelWrapped(v):
    if v<2: return _pw[0](v)
    m=MB(1322); W,D,H=.38,.26,.15
    def f(u,q):
        a=2*pi*u; ph=(q-.5)*pi; e=lambda c,n:math.copysign(abs(c)**n,c); r=abs(math.cos(ph))**.32; x=W/2*e(math.cos(a),.38)*r; y=D/2*e(math.sin(a),.38)*r; z=H/2+H/2*e(math.sin(ph),.42)
        n=.014*N3(x*9,y*9,z*9)+.007*N3(x*24,y*24,z*20)+.006*math.sin(x*42+6*N3(y*8,z*8))*max(0,1-abs(z-H/2)/H*1.4); pin=.010*(math.exp(-(x/.018)**2)+math.exp(-(y/.018)**2)); k=1+(n-pin)/.14; return (x*k,y*k,max(.001,H/2+(z-H/2)*k))
    m.grid(f,110,56,'ccream',uv=lambda u,q,p:(p[0]*2+p[2],p[1]*2+p[2])); q=lambda t,L,ax:((L/2+.002)*math.copysign(abs(math.cos(t))**.38,math.cos(t)),H/2+(H/2+.001)*math.copysign(abs(math.sin(t))**.42,math.sin(t)))
    for ax,L in((0,W),(1,D)): m.tube([((a:=q(t,L,ax))[0],0,a[1]) if ax==0 else (0,(a:=q(t,L,ax))[0],a[1]) for t in np.linspace(0,2*pi,60)[:-1]],.0032,'strawtick',7,1,True)
    [m.tube([(0,0,H),(s*.03,.012,H+.022),(s*.058,.02*s,H+.012),(s*.035,-.012,H+.004),(0,0,H+.004)],.003,'strawtick',7,4) for s in(-1,1)]; [m.tube([(0,0,H+.004),(s*.03,-.03,H+.006),(s*.07,-.05,H+.0),(s*.10,-.045,H-.005)],.003,'strawtick',7,3) for s in(-1,1)]; return m
@prop(2)
def Satchel(v):   # field satchel on a doubled strap. origin at hook, bag centre .68 below
    m=MB(1540+v); W,H,D=.25,.24,.10; z0=-.66
    def body(u,w):
        a=2*pi*u; k=(abs(math.cos(a))**3.2+abs(math.sin(a))**3.2)**(-1/3.2); b=(.90+.16*math.sin(pi*(w*.75+.05)))*(1+.05*N3(math.cos(a)*2,math.sin(a)*2,w*3+v)); r=min(1,(w/.10)**.5+.55) if w<.10 else 1; return (W/2*k*b*r*math.cos(a),D/2+.012+D/2*k*b*r*math.sin(a),z0+H*w+.006*math.sin(3*a+v)+.012*math.cos(2*a)*(1-w))
    m.grid(body,64,26,'colive',uv=lambda u,w,p:(u*1.5,w*.5)); [m.raw(q,[tuple(range(64))[::o]],'colive') for q,o in(([body(k/64,0) for k in range(64)],-1),([body(k/64,1) for k in range(64)],1))]
    def flap(u,q): x=(u-.5)*2; lo=.17-.035*abs(x)**3; bow=.012*(1-x*x)+.006*N3(u*5,q*5,v); return ((u-.5)*(W+.03)*(1-.04*q),.004+(D+.022+bow)*min(1,q*3.4)**.8,z0+H+.010-max(0,q-.27)/.73*lo+.005*math.sin(u*8+v)-.006*abs(x)**4)
    m.grid(lambda u,q:flap(1-u,q),32,26,'colive',uv=lambda u,q,p:(u*.6,q*.5)); m.grid(lambda u,q:tuple(a-b for a,b in zip(flap(u,q),(0,.005,.004))),32,26,'colive')
    for s in(-1,1):
        x=s*.065; m.grid(lambda u,q:(x+(.5-u)*.022,D+.044+.004*math.sin(q*6),z0+.155-.125*q),2,12,'cweb',uv=lambda u,q,p:(u*.05,q*.3)); m.box((.034,.007,.005),(x,D+.046,z0+.085),'steel',b=.001); m.box((.034,.007,.005),(x,D+.046,z0+.060),'steel',b=.001); [m.box((.004,.007,.028),(x+e*.015,D+.046,z0+.072),'steel',b=.001) for e in(-1,1)]
        g=lambda u,q,s=s:(s*(W/2-.012)*(1-q)**.75+(u-.5)*.030,.055*(1-q)**.6+.016+.004*s*q,z0+H-.05+(.05-z0-H+.012)*q); m.grid(g,3,26,'cweb',uv=lambda u,q,p:(u*.06,q*1.1)); m.grid(lambda u,q:g(1-u,q),3,26,'cweb',uv=lambda u,q,p:(u*.06,q*1.1))
    return m
@prop(2)
def StrapHung(v):   # webbing belt folded over a hook with sliding buckles
    m=MB(1530+v); L=[.86,.74][v]
    for s,l in((-1,L),(1,L*.84)):
        g=lambda u,q,s=s,l=l:((u-.5)*.042+s*.014*min(1,q*4)+.012*math.sin(q*4+s+v),.020+.010*s*min(1,q*5)+.007*math.sin(q*8+v),.02-l*q); m.grid(g,4,40,'cweb',uv=lambda u,q,p:(u*.09,q*l/.5)); m.grid(lambda u,q:(lambda p:(p[0],p[1]-.003,p[2]))(g(1-u,q)),4,40,'cweb',uv=lambda u,q,p:(u*.09,q*l/.5))
        for z in((.62,.90) if s<0 else (.80,)): p=g(.5,z); [m.box((.054,.006,.006),(p[0],p[1]+.006,p[2]+e),'steel',b=.0015) for e in(-.020,0,.020)]; [m.box((.006,.006,.046),(p[0]+e,p[1]+.006,p[2]),'steel',b=.0015) for e in(-.025,.025)]
    return m
def slabtop(m,L,W,z,t,mt,seed=0,chip=True):
    """one varnished top: rounded and worn front edge, a chewed corner, faint boards"""
    nx,ny=64,24
    def f(u,q):
        x=(u-.5)*L; y=(q-.5)*W; ex=max(0,abs(x)-(L/2-.018))/.018; ey=max(0,abs(y)-(W/2-.018))/.018; r=min(1,(ex*ex+ey*ey)**.5); dz=.018*(1-(1-r*r)**.5)+.0012*N3(x*3,y*6,seed)
        c=max(0,1-math.hypot(x-L/2*.97,y+W/2*.97)/.12) if chip else 0; dz+=.012*c*(.5+N3(x*40,y*40,seed)); return (x,y,z+t/2-dz)
    xs=lambda u:(u if .04<u<.96 else u); m.grid(f,nx,ny,mt,uv=lambda u,q,p:(p[1]*.9,p[0]*.55))
    m.box((L-.002,W-.002,t-.020),(0,0,z-.009),mt,b=.004)
@prop(4)
def BigDesk(v):   # pedestal desk, user at -Y. v1 small, v2 counter fronted with boards, v3 long duty desk with worn edge
    L,W=[(2.0,.90),(1.45,.72),(1.9,.75),(2.7,1.0)][v]; H=.78 if v!=2 else .92; m=MB(1200+v); slabtop(m,L,W,H-.018,.036,'vardesk',v)
    m.box((L-.05,W-.05,.03),(0,0,H-.052),'deskwood',b=.006); px=L/2-.27
    for s in(-1,1):
        x=s*px; m.box((.44,W-.12,H-.13),(x,0,(H-.06)/2+.045),'deskwood',b=.006)
        for k in range(3): z=.20+k*.205; m.box((.38,.020,.185),(x,-W/2+.055,z),'deskwood',b=.007); m.box((.10,.012,.012),(x,-W/2+.036,z+.01),'brass',b=.004); m.box((.12,.006,.036),(x,-W/2+.043,z+.012),'brass',b=.002)
        [m.box((.05,.05,.06),(x+a*.18,b*(W/2-.11),.03),'deskwood',b=.005) for a in(-1,1) for b in(-1,1)]
        m.box((.012,W-.24,H-.26),(s*(L/2-.044),0,.40),'deskwood',b=.004)
    if v==2: n=16; [m.plank(H-.09,L/n-.004,.018,(-L/2+(i+.5)*L/n,W/2-.035,(H-.05)/2),(pi/2,pi/2,0),'deskwood',seg=4) for i in range(n)]
    else: m.box((L-.5,.02,.46),(0,W/2-.08,.48),'deskwood',b=.004); m.box((L-1.0,.03,.10),(0,-W/2+.06,H-.12),'deskwood',b=.006); m.box((.36,.02,.075),(0,-W/2+.042,H-.12),'deskwood',b=.005)
    return m
DEF('vardesk','@worn',1.2,c='4b3324',T='F04_Desk',chip='8b6a48',wear=.42,rough=.40,wood=True,grime=.8)
def ironbed2(m,mt='bedpaint'):
    W,L=.86,1.92; y,h=-L/2,1.02
    m.tube([(-W/2,y,0),(-W/2,y,h-.12),(-W/2+.035,y,h-.03),(-W/2+.12,y,h),(W/2-.12,y,h),(W/2-.035,y,h-.03),(W/2,y,h-.12),(W/2,y,0)],.017,mt,14,4); [m.cyl(.008,h-.45,(x,y,.44+(h-.45)/2),mat=mt,seg=10) for x in np.linspace(-W/2,W/2,8)[1:-1]]; m.tube([(-W/2,y,.44),(W/2,y,.44)],.011,mt,8,1)
    [m.tube([(s*W/2,L/2,0),(s*W/2,L/2,.44)],.017,mt,12,1) for s in(-1,1)]; m.tube([(-W/2,L/2,.40),(W/2,L/2,.40)],.014,mt,10,1); [m.box((.035,L,.040),(s*(W/2-.01),0,.40),mt,b=.003) for s in(-1,1)]; [m.lathe([(.022,0),(.024,.012),(.018,.02)],14,'bakelite',(sx*W/2,sy*L/2,0),cap=(0,0)) for sx in(-1,1) for sy in(-1,1)]
@prop(4)
def IronBed(v):   # head at -Y. 0 bare springs, 1 striped mattress, 2 made, sheet turned over, 3 sheet and pillow hanging to the floor side
    m=MB(1910+v); ironbed2(m); W,L=.84,1.86
    for i in range(12): m.tube([(-.41+i*.0745,y,.392-.012*math.sin(pi*(y/1.86+.5))) for y in np.linspace(-.93,.93,9)],.0028,'iron',5,1)
    if v==0:
        for j in range(26): y=-.90+j*.072; m.tube([(-.42+.84*k/40,y+.022*math.sin(k*pi/1.6),.392-.016*math.sin(pi*k/40)+.007*math.cos(k*pi/1.6)) for k in range(41)],.0026,'iron',5,1)
        return m
    T=.12; e=lambda t,n=12:max(0.,1-abs(t)**n)**.22; mt='ticking' if v==1 else 'linen'
    top=lambda x,y:.415+T*min(e(x),e(y))+(.014*N3(x*2.2,y*4,v*7)+.010*math.cos(x*9)*math.cos(y*16)*(v==1)-.018*math.exp(-(x*1.6)**2-(y*1.3)**2))*(min(e(x),e(y))>.3)
    m.grid(lambda u,q:(lambda x,y:(x*W/2,y*L/2,top(x,y)))((u-.5)*2,(q-.5)*2),60,100,mt,uv=lambda u,q,p:(p[0]*2,p[1]*2)); m.box((W*.985,L*.985,.05),(0,0,.435),mt,b=.012)
    if v==1: return m
    # pillow
    def pil(u,q): x=(u-.5)*2; a=2*pi*q; b=(1-abs(x)**3.2)**.45 if abs(x)<1 else 0; return (x*.33+.01*N3(a,x*3,v),-.70+.19*math.cos(a)*(.75+.25*b),.575+.065*b*math.sin(a)*(1+.3*N3(x*4,a,2.))+.008*N3(x*7,a*2,5.))
    m.grid(pil,48,28,'linen',uv=lambda u,q,p:(p[0]*2,q))
    y0=-.48 if v==2 else -.55; hem=.15 if v==2 else .27   # one cover sheet draped over top and both sides
    def cov(u,q):
        s=(u-.5)*(W+2*hem+.02); y=y0+q*(L/2+.02-y0); w2=W/2+.012; over=max(0,abs(s)-w2); fo=.022*over/hem*math.sin(y*17+(s>0)*2+2*N3(y*3,s>0))+.012*over/hem*math.sin(y*41); z=.545+(top(max(-1,min(1,s/w2)),max(-.98,min(.98,y/(L/2))))-.535)*(over==0)+.012*N3(s*6,y*5,v*3.)+.006*N3(s*16,y*13,v)
        r=.03; x=math.copysign(min(abs(s),w2)+fo+(.012 if over else 0),s); return (x,y+.01*N3(s*5,y*3,9.),z-over*(1+.10*N3(y*4,s>0,v)+.0))
    m.grid(cov,110,120,'linen',uv=lambda u,q,p:(u*2.6,p[1]*2)); m.grid(lambda u,q:(lambda p:(p[0],p[1],p[2]+.012+.006*math.sin(q*pi)))(cov(u,q*.14)),110,8,'linen' if v==3 else 'cgrey',uv=lambda u,q,p:(u*2.6,q*.3))
    m.grid(lambda u,q:((u-.5)*W*1.0,L/2+.028+.014*math.sin(u*22)*q,.545-.24*q*(1+.06*math.sin(u*11))),60,8,'linen',uv=lambda u,q,p:(p[0]*2,p[2]*2)); m.grid(lambda u,q:((.5-u)*W*1.0,L/2+.026+.014*math.sin((1-u)*22)*q,.545-.24*q*(1+.06*math.sin((1-u)*11))),60,8,'linen',uv=lambda u,q,p:(p[0]*2,p[2]*2))
    return m
def sheetgarment(m,front,mt,nu,nv,uv): m.grid(front,nu,nv,mt,uv=uv); m.grid(lambda u,q:(lambda p:(p[0],p[1]-.003,p[2]))(front(1-u,q)),nu,nv,mt,uv=uv)
@prop(2)
def JacketHung(v):   # patched work jacket pegged along the hem of the shoulders, limp, sleeves hanging
    m=MB(2360+v); mt='jackgrey'; s0=v*5.3
    def pan(y0,sg):
        def f(u,q):
            x=(u-.5)*2; w=.235-.018*math.sin(pi*q)+.030*q; dip=.05*abs(x)**2.2*(1-q); fo=.020*math.sin(x*7+s0+q*1.5)*q+.010*math.sin(x*17+q*5)*q+.014*N3(x*2.5,q*4,s0+sg); return (sg*x*w+.012*N3(q*3,x,s0),y0+sg*(.018+.020*q)*(1-abs(x)**6)+fo,-.012-.64*q-dip-.012*math.sin(x*9+s0)*q)
        return f
    for sg in(1,-1): sheetgarment(m,pan(0,sg),mt,60,48,lambda u,q,p:(u*.95,q*1.3))
    for s in(-1,1):
        def slv(u,q,s=s): a=2*pi*u; r=.066-.012*q; fl=.45+.12*N3(q*5,s,s0); cx=s*(.225+.155*q**.8+.012*math.sin(q*6+s0)); return (cx+r*1.05*math.cos(a)*(1+.10*N3(q*9,math.cos(a),s0)),.0+r*fl*math.sin(a)+.012*math.sin(q*7+s),-.045-.60*q-.028*math.cos(a)*s*(1-q)+.006*math.sin(a*3))
        m.grid(slv,30,44,mt,uv=lambda u,q,p:(u*.7,q*1.2)); m.grid(lambda u,q:(lambda p:p)(slv(1-u,q)),30,44,mt)
        px,pz=s*.115,-.47; m.grid(lambda u,q,px=px:(px+(.5-u)*.125,.048+.010*math.sin(q*3)+.004*N3(u*3,q*3,s),pz-.13*q+.05),8,8,'patchgrey' if (s<0)^(v>0) else mt,uv=lambda u,q,p:(u*.25,q*.27)); m.box((.128,.007,.028),(px,.055,pz+.046),mt,b=.002)
        m.grid(lambda u,q,s=s:(s*(.012+.085*(q if s<0 else 1-q)*(1-u*.7)),.046+.012*math.sin((q if s<0 else 1-q)*pi),-.03-.17*u),10,8,mt,uv=lambda u,q,p:(u*.3,q*.2))
    m.tube([(.008,.050,-.20),(.010,.058,-.40),(.004,.062,-.63)],.0035,mt,6); [m.lathe([(.009,0),(.009,.004),(.001,.005)],14,'bakelite',(.018,.054+.003*k,-.24-.11*k),(-pi/2,0,0),cap=(0,0)) for k in range(4)]; return m
@prop(3)
def ClothHung(v):   # threadbare towel pegged by its top edge
    m=MB(2355+v); W,L=[(.40,.44),(.24,.46),(.34,.40)][v]; mt='ccream' if v!=1 else 'cwhite'
    f=lambda u,q:((u-.5)*W*(1-.09*math.sin(pi*q))+.012*N3(q*4,u,v),.006+.024*q*math.sin(u*13+v+q)+.012*q*math.sin(u*31)+.006*N3(u*5,q*5,v),.004-.022*(1-abs(2*((u*3)%1)-1))*(1-q)-q*L*(1+.03*math.sin(u*21+v)+.025*N3(u*14,1.,v))); sheetgarment(m,f,mt,54,38,lambda u,q,p:(p[0]*2,p[2]*2)); return m
@prop(2)
def GlassCabinet(v):   # enamelled medicine cabinet 1.05 x .42 x 1.95, glazed doors and side, bottles are separate. wall y=0
    m=MB(1860+v); W,D,H=1.05,.42,1.95; mt='whitemetal'
    [m.box((.04,.04,H),(sx*(W/2-.02),D/2+sy*(D/2-.02),H/2),mt,b=.004) for sx in(-1,1) for sy in(-1,1)]; [m.box((W,D,.035),(0,D/2,z),mt,b=.004) for z in(.06,.64,H-.018)]; m.box((W-.04,.008,H-.08),(0,.010,H/2),mt,b=0)
    for s in(-1,1): m.box((.004,D-.08,1.24),(s*(W/2-.02),D/2,1.285),'paneglass',b=0); m.box((.012,D-.08,.55),(s*(W/2-.016),D/2,.35),mt,b=.002)
    for z in(1.06,1.46): m.box((W-.09,D-.09,.007),(0,D/2-.01,z),'dirtyglass',b=0); [m.box((.012,D-.09,.012),(s*(W/2-.05),D/2,z-.01),mt,b=0) for s in(-1,1)]
    for s in(-1,1):
        x=s*W/4; [m.box((.05,.022,1.28),(x+e*(W/4-.028),D+.008,1.29),mt,b=.004) for e in(-1,1)]; [m.box((W/2-.01,.022,.05),(x,D+.008,z),mt,b=.004) for z in(.675,1.905)]; m.box((W/2-.10,.003,1.20),(x,D+.006,1.29),'paneglass',b=0); m.box((W/2-.012,.02,.54),(x,D+.006,.345),mt,b=.005)
        m.lathe([(.01,0),(.007,.012),(.014,.022),(.001,.03)],14,'steel',(s*.032,D+.018,1.22),(-pi/2,0,0)); [m.cyl(.008,.07,(s*(W/2-.004),D+.014,z),mat='steel',seg=10) for z in(.8,1.78,.18,.52)]
    return m

@prop(1)
def LineHook(v):   # wall plate with an iron ring for a clothes line. wall y=0
    m=MB(2900); m.box((.07,.012,.11),(0,.006,0),'steelrust',b=.003); [m.rivet((0,.013,z),.008,'y','iron',1) for z in(-.038,.038)]; m.tube([(0,.01,0),(0,.05,.0),(0,.065,.015),(0,.055,.03)],.006,'iron',10,4); return m

@prop(1)
def TinBox(v):   # dented aluminium lunch tin .17 x .11 x .06 with a wire clasp
    m=MB(2910); W,D,H=.19,.125,.062
    def f(u,q): a=2*pi*u; e=lambda c:math.copysign(abs(c)**.30,c); k=1-.035*(1-min(1,q*6))-.02*max(0,q-.92)/.08; return (W/2*e(math.cos(a))*k*(1+.02*N3(math.cos(a)*3,math.sin(a)*3,q*3)),D/2*e(math.sin(a))*k*(1+.03*N3(math.cos(a)*3,math.sin(a)*3,q*3+4)),H*q)
    m.grid(f,72,16,'galv'); m.grid(lambda u,q:(lambda p:(p[0]*(1-q),p[1]*(1-q),H+.003*(1-(1-q)**6)-.002*abs(N3(p[0]*20*(1-q),p[1]*20*(1-q),1.))))(f(u,1.)),72,10,'galv'); L=[f(k/72,.70) for k in range(72)]; m.tube([(x*1.012,y*1.012,z) for x,y,z in L],.0022,'galv',6,1,True); m.box((.032,.004,.022),(0,-D/2-.002,.044),'steel',b=.001); return m

_leg4=p11.leg4 if hasattr(p11,'leg4') else leg4
@prop(3)
def HeavyTable(v):   # guard table 1.75 x 1.05, interrogation table, property bench: one worn top, faint boards, dark legs
    L,W=[(1.75,1.05),(1.5,.80),(1.6,.75)][v]; m=MB(1150+v); slabtop(m,L,W,.768,.045,'cardwood',v+4); [m.box((L-.03,.0012,.0008),(0,-W/2+W*k/(5+v%2),.7915),'black',b=0) for k in range(1,5+v%2)]; leg4(m,L,W,.742,.085,'darkplank',.05)
    for s in(-1,1): m.plank(L-.25,.11,.028,(0,s*(W/2-.10),.68),(pi/2,0,0),'darkplank',seg=6); m.plank(W-.25,.11,.028,(s*(L/2-.10),0,.68),(pi/2,0,pi/2),'darkplank',seg=4)
    return m
@prop(1)
def ScreenTable(v):   # visiting table 2.1 x 1.0 along X, low framed mesh screen down the middle
    m=MB(2230); L,W=2.1,1.0; slabtop(m,L,W,.767,.04,'cardwood',9); leg4(m,L,W,.745,.085,'darkplank',.05); [m.plank(L-.25,.10,.028,(0,s*(W/2-.10),.68),(pi/2,0,0),'darkplank',seg=6) for s in(-1,1)]; [m.plank(W-.25,.10,.028,(s*(L/2-.10),0,.68),(pi/2,0,pi/2),'darkplank',seg=4) for s in(-1,1)]
    h=.40; x=L/2-.05; m.tube([(-x,0,.79),(-x,0,.79+h-.05),(-x+.05,0,.79+h),(x-.05,0,.79+h),(x,0,.79+h-.05),(x,0,.79)],.020,'iron',12,3); m.tube([(-x,0,.80),(x,0,.80)],.014,'iron',8,1); m.cyl(.015,h,(0,0,.79+h/2),mat='iron'); wiremesh(m,-x,x,.80,.79+h-.01,0,.030,.0022); [m.box((.05,.17,.008),(sx*x,0,.79),'iron',b=.002) for sx in(-1,1)]; m.box((.06,.22,.06),(L/2+.0,0,.755),'iron',b=.004); return m
@prop(1)
def BundleCheck(v): m=MB(2240); bundle(m,.36,.29,.19,'checkred',2.2); return m
