from p6 import *
import p6; _mn=p6._mn
def ring(R,z=0,n=40,p=(0,0)): return [(p[0]+R*math.cos(t),p[1]+R*math.sin(t),z) for t in np.linspace(0,2*pi,n+1)[:-1]]
def loop(m,R,z,r,mt,p=(0,0),n=40): m.tube(ring(R,z,n,p),r,mt,6,1,True)
# ---------------- armoury, interrogation, holding
@prop(1)
def RackTall(v):   # 2.9 x 1.75 slatted long-arm rack, three stored
    m=MB(1800); W,H=2.9,1.72; [m.box((.09,.34,H+.08),(s*W/2,.17,(H+.08)/2),'darkplank',b=.006) for s in(-1,1)]; m.box((W,.34,.30),(0,.17,.15),'deskwood',b=.006); m.box((W,.20,.04),(0,.20,.33),'darkplank',b=.004); [m.box((W/4-.03,.012,.22),(-W/2+W/8+k*W/4,.344,.15),'deskwood',b=.004) for k in range(4)]; m.box((W,.06,.10),(0,.05,H-.10),'darkplank',b=.004); m.box((W,.07,.05),(0,.24,H-.12),'darkplank',b=.004)
    for k in range(15): m.box((.035,.03,H-.42),(-W/2+.12+k*(W-.24)/14,.22,.34+(H-.42)/2),'darkplank',b=.003); m.box((.03,.05,.035),(-W/2+.12+k*(W-.24)/14,.27,H-.07),'darkplank',b=.003)
    for x in ():
        m.push((x-.05,.30,.38),(.07,0,.0)); m.box((.045,.07,.30),(0,0,.14),'wood',(0,0,0),b=.014); m.box((.038,.052,.55),(0,0,.52),'wood',b=.012); m.box((.03,.05,.20),(0,.006,.42),'bakelite',b=.006); m.cyl(.0095,.52,(0,.0,1.02),mat='bakelite',seg=12); m.cyl(.006,.10,(0,.02,1.22),mat='bakelite',seg=8); m.tube([(0,.02,.34),(0,.05,.33),(0,.05,.26),(0,.02,.25)],.003,'bakelite',6); m.tube([(.012,.02,.30),(.03,.045,.55),(.012,.02,.95)],.007,'strap',6,6); m.pop()
    return m
@prop(1)
def RifleStored(v):   # long rifle standing on its butt, seen side-on: stock, handguard, barrel, bolt, magazine, sling
    m=MB(1809); m.push((0,0,0),(.05,0,0))
    pr=[(0,.0,.062),(.10,.004,.060),(.20,.012,.046),(.27,.018,.032),(.34,.012,.040),(.44,.004,.046),(.60,.0,.040),(.74,.0,.034)]
    m.grid(lambda u,w:(lambda i,f:(lambda y,h:((h*.95 if w<.40 else h*.62)*math.cos(2*pi*u)*(1.0),y+.021*math.sin(2*pi*u),pr[0][0]+(pr[i][0]+(pr[i+1][0]-pr[i][0])*f)))(pr[i][1]+(pr[i+1][1]-pr[i][1])*f,pr[i][2]+(pr[i+1][2]-pr[i][2])*f))(min(6,int(w*7)),w*7-min(6,int(w*7))),28,56,'riflestock',uv=lambda u,w,p:(u*.3,w*.9))
    m.box((.118,.044,.010),(0,0,.003),'iron',b=.003); m.cyl(.0105,.54,(0,0,1.00),mat='bakelite',seg=20); m.cyl(.017,.05,(0,0,.76),mat='bakelite',seg=20); m.box((.050,.036,.17),(.004,0,.42),'bakelite',b=.007); m.box((.060,.024,.10),(.052,0,.40),'bakelite',b=.005); m.tube([(-.01,.0,.45),(-.01,.045,.45),(-.018,.062,.44)],.006,'steel',10,3); m.cyl(.010,.012,(-.02,.068,.437),mat='steel',seg=14)
    m.tube([(.036,0,.36),(.066,0,.345),(.070,0,.30),(.036,0,.285)],.0032,'bakelite',8,5); m.box((.008,.006,.030),(-.012,0,1.245),'bakelite',b=.001); m.box((.012,.014,.05),(-.024,0,.66),'bakelite',b=.002); m.tube([(.03,.0,.12),(.075,.012,.34),(.062,.012,.58),(.028,0,.80)],.0065,'strap',8,8); m.pop(); return m
DEF('riflestock','@worn',1.,c='7a4a2a',T='F04_Desk',chip='a8784a',wood=True,wear=.5,rough=.42)
@prop(3)
def Trunk(v):   # iron-cornered wooden trunk. v0 1.15, v1 1.0, v2 .45
    W,D,H=[(1.2,.55,.50),(1.05,.5,.42),(.46,.42,.40)][v]; m=MB(1810+v); m.box((W,D,H*.72),(0,0,H*.36),'deskwood',b=.008); m.box((W+.012,D+.012,H*.27),(0,0,H*.865),'deskwood',b=.010)
    for sx in(-1,1):
        for sy in(-1,1): m.box((.05,.05,H-.01),(sx*(W/2-.018),sy*(D/2-.018),H/2),'iron',b=.004)
        m.box((.05,D+.018,H*.27+.006),(sx*W*.28,0,H*.865),'iron',b=.002)
    for y in(D/2,): [m.box((.05,.016,.11),(x,y+.008,H*.72),'iron',b=.003) for x in(-W*.28,W*.28)]; m.box((.08,.012,.09),(0,y+.010,H*.70),'brass',b=.003); 
    for s in(-1,1): m.tube([(s*(W/2+.006),-.07,H*.5),(s*(W/2+.03),-.06,H*.46),(s*(W/2+.03),.06,H*.46),(s*(W/2+.006),.07,H*.5)],.006,'iron',8)
    return m
@prop(1)
def StrapChair(v):   # heavy timber armchair on a bolted plate, one belt. faces +Y
    m=MB(1820); m.box((.86,.86,.014),(0,0,.007),'iron',b=.003); [m.cyl(.016,.02,(sx*.38,sy*.38,.02),mat='iron',seg=6) for sx in(-1,1) for sy in(-1,1)]
    for sx in(-1,1): m.box((.10,.10,.72),(sx*.33,.27,.37),'darkplank',b=.01); m.box((.10,.11,1.28),(sx*.33,-.27,.65),'darkplank',b=.01); m.box((.13,.66,.06),(sx*.33,.02,.74),'darkplank',b=.012); m.box((.05,.50,.09),(sx*.33,0,.40),'darkplank',b=.005); m.box((.045,.50,.06),(sx*.33,0,.17),'darkplank',b=.005); m.lathe([(.001,.012),(.012,.009),(.014,0)][::-1],10,'iron',(sx*.33,-.215,1.12),(-pi/2,0,0),cap=(0,0))
    m.box((.60,.05,.09),(0,.27,.40),'darkplank',b=.005); m.box((.60,.05,.07),(0,.27,.16),'darkplank',b=.005); m.box((.60,.05,.07),(0,-.27,.16),'darkplank',b=.005); [m.plank(.60,.128,.05,(0,-.20+k*.132,.47),mat='darkplank',seg=8,b=.006) for k in range(4)]; [m.plank(.78,.138,.035,(-.21+k*.14,-.275,.90),(pi/2,pi/2,0),'darkplank',seg=8,b=.005) for k in range(4)]; m.plank(.60,.09,.045,(0,-.235,1.10),(pi/2,0,0),'darkplank',seg=6); m.box((.62,.09,.035),(0,-.275,1.31),'darkplank',b=.008)
    x=.33; m.grid(lambda u,q:((x-.075+.15*min(1,max(0,q*3-1)) if q<.667 else x+.08+.02*math.sin(q*9)),.10+(u-.5)*.055+.04*max(0,q-.67),(.66+.115*min(1,q*3) if q<.333 else .778 if q<.667 else .778-(q-.667)*1.05)),4,42,'leather',two=0); m.grid(lambda u,q:((x-.075+.15*min(1,max(0,q*3-1)) if q<.667 else x+.076+.02*math.sin(q*9)),.10+(.5-u)*.055+.04*max(0,q-.67),(.66+.112*min(1,q*3) if q<.333 else .775 if q<.667 else .775-(q-.667)*1.05)),4,42,'leather'); m.push((x+.10,.115,.45)); [m.box((.006,.07,.007),(0,0,e),'brass',b=.002) for e in(-.025,.025)]; [m.box((.006,.007,.055),(0,e,0),'brass',b=.002) for e in(-.032,.032)]; m.pop(); return m
@prop(1)
def StoneTrough(v):   # 1.5 x .6 x .5 cast trough, wall y=0, with tap standpipe
    m=MB(1830); tub(m,1.5,.62,.50,.09,.30,'stone'); m.tube([(.35,.05,2.9),(.35,.05,.95),(.35,.16,.92),(.35,.18,.84)],.015,'pipe',12,3); m.cyl(.02,.05,(.35,.05,1.0),mat='brass'); m.tube([(.31,.05,1.04),(.39,.05,1.04)],.006,'brass',8,1); return m
def tub(m,W,D,H,t,dp,mt,p=(0,0,0),water=None):
    """box basin with wall thickness t, inner depth dp, back on y=0"""
    m.push(p); [m.box((t,D,H),(s*(W/2-t/2),D/2,H/2),mt,b=.012) for s in(-1,1)]; [m.box((W-2*t+.02,t,H),(0,y,H/2),mt,b=.012) for y in(t/2,D-t/2)]; m.box((W-2*t+.02,D-2*t+.02,H-dp),(0,D/2,(H-dp)/2),mt,b=.004); water and m.box((W-2*t+.01,D-2*t+.01,.002),(0,D/2,H-dp+water),'water',b=0); m.pop()
@prop(2)
def BenchBracket(v):   # wall bench on iron brackets 3.6 m / 1.1 m
    L=[4.2,1.1][v]; m=MB(1840+v); [m.plank(L,.155,.04,(0,.09+k*.16,.45),mat='greyplank',seg=16) for k in range(2)]
    for x in np.linspace(-L/2+.2,L/2-.2,max(2,round(L/1.1))): m.box((.035,.34,.035),(x,.17,.412),'iron',b=.003); m.box((.035,.012,.42),(x,.006,.21),'iron',b=.003); m.push((x,.15,.25),(.82,0,0)); m.box((.03,.40,.012),mat='iron',b=.002); m.pop()
    return m
@prop(2)
def SoleMarks(v):   # pair of boot soles on the floor. v0 painted, v1 wet trail of eight
    m=MB(1850+v); mt=['solepaint','solewet'][v]; f=[(-.09,0,.12),(.09,0,-.12)] if v==0 else [((-1)**k*.085+.02*math.sin(k),-k*.27,-.1*(-1)**k) for k in range(12)]
    for x,y,a in f:
        m.push((x,y,.0035),(0,0,a)); n=26; P=[(.047*math.sin(t)*(1 if math.cos(t)>0 else .78),.055+.085*math.cos(t),0) for t in np.linspace(0,2*pi,n+1)[:-1]]; m.raw(P,[tuple(range(n))[::-1]],mt); P=[(.035*math.sin(t),-.105+.036*math.cos(t),0) for t in np.linspace(0,2*pi,n+1)[:-1]]; m.raw(P,[tuple(range(n))[::-1]],mt); m.pop()
    return m
def m_decal(m,c='c9b79a',rough=.7,amt=.6,freq=26):
    g=NG(m); a=g.m('MULTIPLY',g.sm(g.noise(freq,6,r=.7),.36,.58),amt); g.done(hx(c),rough); g.l(a,g.b.inputs['Alpha'])
KIND['@decal']=m_decal; DEF('solepaint','@decal',1,c='b8a78d',amt=.7); DEF('solewet','@decal',1,c='1b1612',rough=.12,amt=.75); DEF('sootwall','@decal',1,c='0c0a09',rough=.95,amt=.93,freq=2.2); DEF('greasestain','@decal',1,c='16120e',rough=.4,amt=.7,freq=4)
def m_sootcloud(m,c='0b0908',amt=.95):
    """soot plume: densest at the middle of the sheet, broken by noise"""
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); d=lambda x:g.m('POWER',g.m('ABSOLUTE',g.m('MULTIPLY',g.m('SUBTRACT',x,.5),2.)),2.); r=g.m('ADD',d(s.outputs[0]),d(s.outputs[1])); f=g.m('ADD',g.m('SUBTRACT',1.,r),g.m('MULTIPLY',g.m('SUBTRACT',g.noise(3.2,7,r=.65,dist=.6),.5),1.5)); g.done(hx(c),.95); g.l(g.m('MULTIPLY',g.m('POWER',g.sm(f,-.05,1.15),1.35),amt),g.b.inputs['Alpha'])
KIND['@soot']=m_sootcloud; DEF('sootcloud','@soot',1); DEF('dampcloud','@soot',1,c='2a2218',amt=.7); DEF('rustcloud','@soot',1,c='5a3318',amt=.75); DEF('mouldcloud','@soot',1,c='0f110d',amt=.9); DEF('mosscloud','@soot',1,c='26301a',amt=.75); DEF('icecloud','@soot',1,c='c9d4e0',amt=.7)
def cloud(mt,w,h,floor=False):
    n=f'SM_Stain_{mt}_{int(w*100)}x{int(h*100)}{"F" if floor else ""}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(1); a,b=w/2,h/2; m.quad([(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)] if floor else [(a,0,-b),(-a,0,-b),(-a,0,b),(a,0,b)],mt); return m.mesh(n)
# ---------------- medical
@prop(1)
def GlassCabinet(v):   # 1.0 x .42 x 1.95 white enamelled, two glazed doors over a lower cupboard. wall y=0
    m=MB(1860); W,D,H=1.0,.42,1.95; [m.box((.03,D,H),(s*(W/2-.015),D/2,H/2),'whitemetal',b=.004) for s in(-1,1)]; [m.box((W,D,.03),(0,D/2,z),'whitemetal',b=.004) for z in(.05,.62,H-.015)]; m.box((W,.01,H),(0,.006,H/2),'whitemetal',b=0); [m.box((W-.06,D-.08,.008),(0,D/2-.02,z),'dirtyglass',b=0) for z in(1.02,1.42)]
    for s in(-1,1):
        x=s*W/4; [m.box((.045,.022,1.30),(x+e*(W/4-.025),D+.006,1.27),'whitemetal',b=.003) for e in(-1,1)]; [m.box((W/2-.01,.022,.045),(x,D+.006,z),'whitemetal',b=.003) for z in(.645,1.90)]; m.box((W/2-.09,.003,1.21),(x,D+.004,1.27),'paneglass',b=0); m.box((W/2-.012,.02,.52),(x,D+.004,.335),'whitemetal',b=.004)
        m.lathe([(.01,0),(.007,.012),(.014,.022),(.001,.03)],12,'steel',(s*.03,D+.016,1.2),(-pi/2,0,0)); [m.cyl(.007,.06,(s*(W/2-.004),D+.012,z),mat='steel',seg=8) for z in(.8,1.75,.2,.5)]
    return m
DEF('paneglass','@flat',1,c='c8d2cf',rough=.12,trans=.0,alpha=.16)
@prop(3)
def Bottle(v): m=MB(1870+v); mt=['amber','amber','clearglass'][v]; R,H=[(.036,.15),(.030,.12),(.028,.11)][v]; m.lathe([(R-.004,0),(R,.004),(R,H*.66),(R*.8,H*.78),(R*.38,H*.86),(R*.38,H*.97),(R*.45,H)],24,mt); m.cyl(R*.42,.02,(0,0,H+.008),mat='bakelite',seg=14); m.lathe([(R+.0006,H*.15),(R+.0006,H*.52)],24,'paper',cap=(0,0)); return m
@prop(1)
def GauzeRoll(v): m=MB(1875); m.lathe([(.012,-.05),(.036,-.05),(.037,-.045),(.037,.045),(.036,.05),(.012,.05)],24,'linen',(0,0,.037),(0,pi/2,0),cap=(1,1)); return m
@prop(1)
def BasinStand(v):   # enamel bowl on a three leg stand, tap over it. wall y=0
    m=MB(1880); dish(m,.23,.12,'enamelw',rim='enamelw',p=(0,.30,.74),flat=.35); m.tube(ring(.205,.77,32,(0,.30)),.007,'whitemetal',8,1,True); m.tube(ring(.17,.32,32,(0,.30)),.006,'whitemetal',8,1,True)
    for k in range(3): a=pi/2+k*2*pi/3; m.tube([(.205*math.cos(a),.30+.205*math.sin(a),.79),(.18*math.cos(a),.30+.18*math.sin(a),.35),(.21*math.cos(a),.30+.21*math.sin(a),0)],.009,'whitemetal',8,2)
    tap(m,(0,0,1.02),.13); return m
@prop(1)
def MedTrolley(v): 
    m=MB(1890); W,D=.66,.44; [m.tube([(sx*W/2,sy*D/2,.07),(sx*W/2,sy*D/2,.86)],.011,'whitemetal',10,1) for sx in(-1,1) for sy in(-1,1)]; [m.box((W,D,.012),(0,0,z),'whitemetal',b=.004) for z in(.30,.80)]; [m.tube([(sx*W/2,-D/2,z),(sx*W/2,D/2,z)],.007,'whitemetal',8,1) for sx in(-1,1) for z in(.36,.86)]; [m.tube([(-W/2,s*D/2,z),(W/2,s*D/2,z)],.007,'whitemetal',8,1) for s in(-1,1) for z in(.36,.86)]
    [(m.cyl(.035,.018,(sx*W/2+.012,sy*D/2,.035),(0,pi/2,0),'rubber'),m.box((.03,.03,.03),(sx*W/2,sy*D/2,.075),'steel',b=.003)) for sx in(-1,1) for sy in(-1,1)]; m.lathe([(.10,.005),(.13,.03),(.128,.032),(.098,.008),(.001,.008)],28,'chrome',(-.1,0,.806),cap=(1,0)); m.lathe([(.032,0),(.033,.10),(.031,.10),(.030,.004),(.001,.004)],24,'chrome',(.14,.05,.806),cap=(1,0)); return m
@prop(1)
def IVPole(v): 
    m=MB(1900); [m.tube([(0,0,.09),(.14*math.cos(a),.14*math.sin(a),.075),(.27*math.cos(a),.27*math.sin(a),.055)],.011,'whitemetal',10) for a in np.arange(5)*2*pi/5]; [m.cyl(.026,.016,(.27*math.cos(a),.27*math.sin(a),.026),(pi/2,0,a),'rubber') for a in np.arange(5)*2*pi/5]; m.cyl(.0125,1.05,(0,0,.6),mat='whitemetal'); m.cyl(.0085,.95,(0,0,1.52),mat='whitemetal'); m.cyl(.02,.06,(0,0,1.14),mat='steel'); m.tube([(.02,0,1.14),(.05,0,1.14)],.007,'steel',8,1)
    for s in(-1,1): m.tube([(0,0,1.98),(s*.08,0,1.995),(s*.15,0,1.97),(s*.17,0,1.93),(s*.145,0,1.905),(s*.12,0,1.93)],.006,'whitemetal',8,4)
    return m
def ironbed(m,mt='whitemetal'):
    W,L=.86,1.92
    for y,h in((-L/2,1.05),(L/2,.72)): m.tube([(-W/2,y,0),(-W/2,y,h-.10),(-W/2+.03,y,h-.025),(-W/2+.10,y,h),(W/2-.10,y,h),(W/2-.03,y,h-.025),(W/2,y,h-.10),(W/2,y,0)],.016,mt,12,3); [m.cyl(.008,h-.42,(x,y,.42+(h-.42)/2),mat=mt,seg=8) for x in np.linspace(-W/2,W/2,8)[1:-1]]; m.tube([(-W/2,y,.40),(W/2,y,.40)],.011,mt,8,1)
    [m.box((.03,L,.035),(s*(W/2-.01),0,.40),mt,b=.003) for s in(-1,1)]
@prop(4)
def IronBed(v):   # head at -Y (wall side). v0 bare springs, v1 striped mattress, v2 made with folded sheet, v3 rumpled sheet hanging
    m=MB(1910+v); ironbed(m); W,L=.80,1.86
    if v==0:
        for i in range(9): m.tube([(-.40+i*.10,-.92,.40),(-.40+i*.10,-.4,.385),(-.40+i*.10,.4,.38),(-.40+i*.10,.92,.40)],.004,'iron',5,3)
        for j in range(18): y=-.88+j*.103; m.tube([(-.42+.84*k/24,y+.018*math.sin(k*pi/1.5),.392-.012*math.sin(pi*k/24)+.008*math.cos(k*pi/1.5)) for k in range(25)],.003,'iron',5,1)
        return m
    def mat_(mt,W,L,T,z,w=0.): m.grid(lambda u,q:((W/2)*(abs(math.cos(2*pi*u))**5+abs(math.sin(2*pi*u))**5)**(-.2)*math.cos(2*pi*u)*((1-abs(2*q-1)**9)**.11 if 0<q<1 else 0) ,(L/2)*(abs(math.cos(2*pi*u))**14+abs(math.sin(2*pi*u))**14)**(-1/14)*math.sin(2*pi*u)*((1-abs(2*q-1)**9)**.11 if 0<q<1 else 0),z+T*q+w*_mn.noise(Vector((u*9,q*4,v)))),72,18,mt,uv=lambda u,q,p:(p[0]*2,p[1]*2+q))
    m.push((0,0,0)); body='ticking' if v==1 else 'linen'
    def top(u,q,W=W,L=L):   # pillow of the mattress surface wrapped over the sides
        x=(u-.5)*2; y=(q-.5)*2; e=lambda t:max(0,1-abs(t)**10)**.18; h=.13*min(e(x),e(y)); return (x*W/2,y*L/2,.415+h+.012*_mn.noise(Vector((x*2.5,y*4,v*7)))*(h>.05)-(.010*math.exp(-((x*2.0)**2+(y*1.4)**2))))
    m.grid(top,44,80,body,uv=lambda u,q,p:(p[0]*2,p[1]*2)); m.box((W*.97,L*.97,.03),(0,0,.42),body,b=.01)
    if v==1: [m.grid(lambda u,q,y=y:((u-.5)*W*.96,y+.01*math.sin(u*20),.54+.004),1,1,'black') for y in()]
    if v>=2:
        hem=.16 if v==2 else .30
        for s in(-1,1): m.grid(lambda u,q,s=s:(s*(W/2+.012+.018*math.sin(u*26+s)*q+.010*math.sin(u*61)*q),-L/2+.35*(v==2)+u*(L-.35*(v==2)),.545-q*(hem+.05*math.sin(u*7+s)+.03*math.sin(u*19))) if s>0 else (-(W/2+.012+.018*math.sin(u*26)*q),L/2-u*(L-.35*(v==2)),.545-q*(hem+.05*math.sin(u*9)+.03*math.sin(u*17))),90,10,'linen',uv=lambda u,q,p:(p[1]*2,p[2]*2))
        m.grid(lambda u,q:((.5-u)*W*1.02,L/2+.012+.016*math.sin(u*30)*q,.545-q*(hem+.06*math.sin(u*8))),50,10,'linen',uv=lambda u,q,p:(p[0]*2,p[2]*2))
        m.grid(lambda u,q:((u-.5)*W*1.03,(-L/2+.02)+q*(L-.0),.552+.030*max(0,_mn.noise(Vector((u*3,q*5,v*3+1))))+.014*abs(math.sin(u*9+q*13+2*_mn.noise(Vector((u*4,q*4,2)))))*(1 if v==3 else .4)),60,90,'linen',uv=lambda u,q,p:(p[0]*2,p[1]*2))
        m.push((0,-L/2+.22,.53)); m.grid(lambda u,q:((u-.5)*.62,(q-.5)*.36,.10*max(0,16*u*(1-u)*q*(1-q))**.33+.012*_mn.noise(Vector((u*5,q*4,1)))),34,22,'linen',uv=lambda u,q,p:(p[0]*2,p[1]*2)); m.pop()
        if v==2: m.box((.24,.20,.004),(.20,L/2-.34,.585),'patchblue',(0,0,.05),b=.001); m.grid(lambda u,q:((u-.5)*W*.9*(1-.5*q)+.1*q,-.42+q*.34,.590+.012*math.sin(u*9+q*4)*(1-q)),24,12,'linen')
    m.pop(); return m
DEF('patchblue','@worn',.5,c='6a7280',T='G06_Uniform',cloth=True)
def m_tick(m):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); f=g.m('FRACT',g.m('MULTIPLY',s.outputs[0],9.)); st=g.m('LESS_THAN',g.m('ABSOLUTE',g.m('SUBTRACT',f,.5)),.13); c=g.mix(g.m('MULTIPLY',st,.65),hx('9c958a'),hx('4d5057')); c=g.mix(g.m('MULTIPLY',g.sm(g.noise(3.5,6),.48,.68),.6),c,hx('5d4c35')); g.done(c,.92,g.bump(g.noise(120,3),.15,.001))
KIND['@tick']=m_tick; DEF('ticking','@tick',.5)
@prop(1)
def StepStool(v): m=MB(1920); m.box((.42,.24,.03),(0,-.02,.33),'whitemetal',b=.006); m.box((.42,.18,.025),(0,.16,.17),'whitemetal',b=.006); [m.tube([(s*.18,-.12,.32),(s*.19,-.14,0)],.011,'whitemetal',8,1) for s in(-1,1)]; [m.tube([(s*.18,.07,.32),(s*.19,.24,.0)],.011,'whitemetal',8,1) for s in(-1,1)]; return m
@prop(1)
def VentGrille(v): m=MB(1925); m.box((.20,.02,.28),(0,.01,0),'cond',b=.004); [m.box((.15,.016,.008),(0,.024,-.10+k*.028),'black',(-.5,0,0),b=.001) for k in range(8)]; return m
# ---------------- photography
@prop(1)
def Backdrop(v):   # canvas 1.95 x 2.3 nailed along the top, scale rule stitched on. wall y=0, base z=.10
    m=MB(1930); W,H=1.95,2.32
    f=lambda u,q:((u-.5)*W*(1+.015*math.sin(q*5)),.05+.040*math.sin(u*19+2.2*math.sin(q*3))*(.55+q*.6)+.016*math.sin(u*41+q*5)+.05*max(0,.10-min(u,1-u))/.10+.02*_mn.noise(Vector((u*5,q*3,2)))+.10*max(0,q-.93)/.07*.6,.02+H*(1-q)+.02*math.sin(u*23)*(q<.05)+.03*(abs(2*u-1)**4)*(q>.9))
    m.grid(lambda u,q:f(1-u,q),90,70,'backcloth',uv=lambda u,q,p:(p[0]*1.2,p[2]*1.2)); m.tube([(-W/2-.05,.03,H+.02),(W/2+.05,.03,H+.02)],.012,'darkplank',8,1)
    x=.0; [m.box((.004,.0015,H*.86),(-.06,.092,H*.52),'black',b=0)]; [m.box((.10 if k%2==0 else .06,.0015,.006),(-.06-(.05 if k%2==0 else .03),.094,.42+k*.10),'black',b=0) for k in range(18)]; return m
DEF('backcloth','@worn',.5,c='8d7a65',T='G04_Canvas',cloth=True)
@prop(1)
def WallFlood(v):   # swing arm lamp from the left wall (y=0) .55 out, dish aims down +Y/-Z
    m=MB(1940); m.box((.08,.02,.28),(0,.01,0),'iron',b=.004); m.tube([(0,.02,.05),(0,.50,.05)],.014,'iron',10,1); m.tube([(0,.02,-.08),(0,.30,.04)],.008,'iron',8,1); m.cyl(.022,.06,(0,.50,.05),mat='iron'); m.push((0,.55,.0),(.35,0,-1.0)); m.lathe([(.18,-.20),(.165,-.10),(.12,-.03),(.06,.01),(.035,.05),(.001,.06)],36,'soot',cap=(0,0)); m.lathe([(.055,-.0),(.115,-.04),(.16,-.105),(.176,-.198)],36,'chrome',cap=(0,0)); m.lathe([(.001,-.16),(.03,-.15),(.04,-.11),(.03,-.06),(.015,-.03)],16,'glow',cap=(0,0)); m.pop(); return m
@prop(1)
def BellowsCam(v):   # plate camera on a timber tripod, lens faces +Y, ground glass toward -Y. rail at 1.28
    m=MB(1950); z=1.32; m.box((.30,.62,.03),(0,.02,z),'wood',b=.005); [m.box((.012,.60,.014),(s*.13,.02,z+.02),'brass',b=.002) for s in(-1,1)]
    m.box((.46,.05,.46),(0,-.24,z+.25),'wood',b=.006); [m.box((.05,.05,.50),(s*.215,-.285,z+.25),'wood',b=.005) for s in(-1,1)]; [m.box((.46,.05,.05),(0,-.285,z+.25+s*.215),'wood',b=.005) for s in(-1,1)]; m.box((.38,.004,.38),(0,-.292,z+.25),'groundglass',b=0); [m.box((.05,.012,.03),(s*.20,-.315,z+.25+e*.14),'brass',b=.002) for s in(-1,1) for e in(-1,1)]
    m.box((.34,.035,.36),(0,.26,z+.21),'wood',b=.006); m.lathe([(.075,0),(.075,.03),(.06,.035),(.06,.10),(.065,.12),(.05,.12),(.045,.05),(.001,.05)],28,'brass',(0,.275,z+.22),(-pi/2,0,0),cap=(1,0)); m.lathe([(.045,.052),(.001,.056)],20,'mirror',(0,.275,z+.22),(-pi/2,0,0),cap=(0,0))
    n=11; pts=[]
    for k in range(2*n+1): t=k/(2*n); y=-.215+t*.46; w=.215-.05*t+(-.022 if k%2 else .0); h=.215-.045*t+(-.022 if k%2 else 0); pts.append((y,w,h,z+.25-.03*t))
    for a,b in zip(pts,pts[1:]):
        A=[(-a[1],a[0],a[3]-a[2]),(a[1],a[0],a[3]-a[2]),(a[1],a[0],a[3]+a[2]),(-a[1],a[0],a[3]+a[2])]; B=[(-b[1],b[0],b[3]-b[2]),(b[1],b[0],b[3]-b[2]),(b[1],b[0],b[3]+b[2]),(-b[1],b[0],b[3]+b[2])]; m.raw(A+B,[(k,(k+1)%4,(k+1)%4+4,k+4) for k in range(4)],'bellows')
    for s in(-1,1): m.push((s*.235,-.10,z+.16),(-.62,0,0)); m.box((.008,.34,.02),mat='brass',b=.002); m.pop(); m.cyl(.014,.02,(s*.243,-.22,z+.26),(0,pi/2,0),'brass')
    m.cyl(.09,.05,(0,0,z-.05),mat='iron'); m.cyl(.05,.05,(0,0,z-.03),mat='iron')
    for a in(pi/2,pi*7/6,pi*11/6):
        c,s=math.cos(a),math.sin(a); t=Vector((-s,c,0)); top=Vector((c*.07,s*.07,z-.06)); ft=Vector((c*.52,s*.52,0)); mid=top.lerp(ft,.55)
        for e in(-1,1): m.push(Matrix.Translation((top+mid)/2+t*e*.035)@(mid-top).to_track_quat('X','Z').to_matrix().to_4x4()); m.box(((mid-top).length+.1,.022,.035),mat='wood',b=.004); m.pop()
        lo=top.lerp(ft,.42); m.push(Matrix.Translation((lo+ft)/2)@(ft-lo).to_track_quat('X','Z').to_matrix().to_4x4()); m.box(((ft-lo).length,.04,.028),mat='wood',b=.004); m.pop(); m.push(Matrix.Translation(mid)); m.cyl(.02,.10,(0,0,0),Vector(t).to_track_quat('Z','Y').to_euler(),'brass'); m.pop()
    return m
DEF('bellows','@worn',1,c='1d1c1c',T='E05_Steel',chip='3c3733',wear=.3,rough=.5); DEF('groundglass','@flat',1,c='4d524f',rough=.32)
@prop(1)
def StoolRound(v): m=MB(1960); m.lathe([(.155,.445),(.165,.455),(.165,.478),(.155,.488),(.001,.485)],36,'greyplank',cap=(1,0)); [m.tube([(.10*math.cos(a),.10*math.sin(a),.45),(.17*math.cos(a),.17*math.sin(a),0)],.019,'greyplank',10,1) for a in np.arange(4)*pi/2+pi/4]; [m.tube([(.147*math.cos(a),.147*math.sin(a),.15),(.147*math.cos(a+pi/2),.147*math.sin(a+pi/2),.15)],.011,'greyplank',8,1) for a in np.arange(4)*pi/2+pi/4]; return m
# ---------------- kitchen
@prop(1)
def BrickRange(v):   # masonry range 3.2 x 1.05 x .86 along X with two cauldrons, fire doors on +Y. wall y=0
    m=MB(1970); W,D,H=3.3,1.1,.88; m.box((W,D,H),(0,D/2,H/2),'rangeface',b=.03); m.box((W+.05,D+.05,.06),(0,D/2,H),'rangeface',b=.02); m.box((.60,.62,.30),(-W/2+.28,.31,H+.17),'soot',b=.02)
    for x,R in((-.42,.50),(.95,.44)):
        m.lathe([(R*.55,.0),(R*.9,.05),(R*.98,.12),(R,.17),(R+.035,.175),(R+.035,.19),(R-.005,.19),(R*.96,.10)],56,'soot',(x,.56,H+.02),cap=(0,0)); m.lathe([(R*.955,.115),(.001,.115)],48,'broth',(x,.56,H+.02),cap=(0,0)); loop(m,R+.03,H+.205,.012,'soot',(x,.56),56)
        m.box((.46,.03,.38),(x+.1,D+.01,.42),'iron',b=.006); m.box((.40,.02,.30),(x+.1,D+.03,.42),'soot',b=.006); m.tube([(x+.22,D+.04,.46),(x+.26,D+.08,.46),(x+.26,D+.08,.38)],.008,'iron',8); [m.cyl(.012,.06,(x-.10,D+.03,z),mat='iron') for z in(.32,.52)]; m.box((.30,.02,.09),(x+.1,D+.015,.13),'black',b=0)
    return m
DEF('rangeface','@worn',1.5,c='8d867a',T='C08_Render',chip='2a2521',wear=.75,rough=.85,grime=1.); DEF('broth','@flat',1,c='5a5138',rough=.12); DEF('soup','@worn',.3,c='a39a7a',T='C08_Render',chip='6f6a48',wear=.55,rough=.10,scale=4.)
@prop(1)
def RangeFlue(v):   # rusted 30 cm flue from the range, elbow to the wall. origin at its foot, wall toward -Y .35
    m=MB(1980); m.tube([(0,0,0),(-.0,0,.35),(.05,-.0,1.0),(.09,0,1.35),(.15,0,1.62),(.34,0,1.78),(.62,0,1.80)],.15,'flue',28,4); [m.lathe([(.152,-.02),(.17,-.012),(.17,.012),(.152,.02)],28,'flue',p,r,cap=(0,0)) for p,r in(((0,0,.12),(0,0,0)),((.03,0,.72),(0,.09,0)),((.10,0,1.40),(0,.18,0)),((.40,0,1.79),(0,pi/2-.05,0)),((.60,0,1.80),(0,pi/2,0)))]; return m
DEF('flue','@worn',1,c='6b5a4b',T='E07_Oxide',chip='33271f',wear=.7,rust=.7,rough=.6)
@prop(2)
def SoupBowl(v): m=MB(1990+v); dish(m,.105,.062,'enamelw',flat=.45); v==0 and m.lathe([(.094,.047),(.001,.049)],40,'soup',cap=(0,0)); return m
@prop(1)
def Ladle(v): m=MB(2000); m.push((0,0,.045),(0,.35,0)); m.lathe([(.001,-.045),(.03,-.04),(.05,-.02),(.058,.005),(.056,.005),(.048,-.017),(.028,-.036),(.001,-.041)],32,'galv',cap=(0,0)); m.pop(); m.tube([(.05,0,.045),(.09,0,.052),(.20,0,.03),(.36,0,.010),(.40,0,.008),(.415,0,.016),(.40,0,.026)],lambda t:.0055,'galv',8,4); return m
@prop(1)
def KettleAlu(v): 
    m=MB(2010); m.lathe([(.105,0),(.115,.008),(.122,.05),(.118,.10),(.10,.135),(.070,.152),(.068,.156)],44,'steel',dent=.012); m.lathe([(.070,.154),(.060,.168),(.02,.178),(.012,.182),(.016,.194),(.012,.204),(.001,.206)],32,'steel',cap=(0,0)); m.tube([(-.105,0,.06),(-.15,0,.085),(-.175,0,.125),(-.20,0,.145)],lambda t:.024-.012*t,'steel',14,4)
    m.tube([(-.075,0,.145),(-.085,0,.20),(-.055,0,.245),(0,0,.255),(.055,0,.245),(.085,0,.20),(.075,0,.145)],.0055,'steel',10,4); m.tube([(-.04,0,.25),(0,0,.255),(.04,0,.25)],.011,'bakelite',10,2); return m
def leaf(m,L,W,c1='cabbage2',seed=0,curl=.03):
    m.grid(lambda u,q:((q-.15)*L,(u-.5)*W*(.25+1.0*math.sin(min(1,q*1.05)*pi*.62)**1.2),.006+curl*(abs(2*u-1)**1.5)*(q)+.012*q*math.sin(u*23+seed)*math.sin(q*9+seed)+.010*_mn.noise(Vector((u*4,q*4,seed)))+.006*math.exp(-((u-.5)*14)**2)*(1-q*.6)),44,34,c1,uv=lambda u,q,p:(u,q)); m.grid(lambda u,q:((q-.15)*L,(.5-u)*W*(.25+1.0*math.sin(min(1,q*1.05)*pi*.62)**1.2),.003+curl*(abs(2*u-1)**1.5)*(q)+.012*q*math.sin((1-u)*23+seed)*math.sin(q*9+seed)+.010*_mn.noise(Vector(((1-u)*4,q*4,seed)))),44,34,c1,uv=lambda u,q,p:(u,q))
def m_cab(m):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); mid=g.sm(g.m('ABSOLUTE',g.m('SUBTRACT',s.outputs[0],.5)),.02,.20); c=g.mix(g.m('MULTIPLY',mid,g.sm(s.outputs[1],.1,.7)),hx('d8d6b4'),g.mix(g.noise(30,6),hx('b9bd72'),hx('7f8d45'))); g.done(c,.42,g.bump(g.noise(45,5),.3,.002)); g.b.inputs['Subsurface Weight'].default_value=.12; g.b.inputs['Subsurface Radius'].default_value=(.01,.012,.004)
KIND['@cab']=m_cab; DEF('cabbage2','@cab',.3)
@prop(2)
def CabbageLeaf(v): m=MB(2020+v); leaf(m,[.24,.17][v],[.13,.10][v],seed=v*3+1,curl=.055); return m
@prop(1)
def CabbageHead(v):   # half napa cabbage, cut face up-front
    m=MB(2025); 
    m.grid(lambda u,q:(.17*(1-2*q)*1.0*(1+.02*math.sin(u*30)),.10*math.sin(pi*q)**.6*math.cos(2*pi*u)*(1+.05*math.sin(9*u*6.28+q*9)),.09+.09*math.sin(pi*q)**.6*math.sin(2*pi*u)*(1+.05*math.sin(9*u*6.28+q*9))),64,40,'cabbage2',uv=lambda u,q,p:((u*6)%1,q)); return m
@prop(1)
def Radish(v): m=MB(2028); m.tube([(0,0,.03),(.08,.0,.032),(.18,.01,.028),(.27,.03,.02),(.32,.045,.012)],lambda t:.034*(1-t**2.2)+.003,'radish',18,5); [m.tube([(-.005,0,.035),(-.05,.01*k,.05+.008*k),(-.10,.025*k,.045)],.004,'cabbage2',6,3) for k in(-2,-1,0,1,2)]; return m
DEF('radish','@worn',.3,c='cfc4a6',T='G07_Cotton',chip='7c6847',wear=.4,rough=.5,scale=3.)
@prop(3)
def SackGrain(v):   # hessian sack ~.9 m. v0 open, rolled mouth, v1 open leaning with stitched seam, v2 slumped tied
    m=MB(2030+v); H=[.72,.80,.78][v]; A,B=[(.30,.25),(.29,.22),(.28,.20)][v]
    def f(u,q):
        a=2*pi*u; pr=[(.02,.0),(.80,.0),(1.0,.05),(1.06,.22),(1.05,.45),(.98,.66),(.90,.80),(.82,.90),(.86,.97),(.92,1.),(.90,1.03),(.80,1.),(.76,.93),(.70,.86)] if v<2 else [(.02,0),(.82,0),(1.0,.05),(1.08,.25),(1.05,.5),(.95,.72),(.72,.87),(.42,.95),(.18,.985),(.14,1.0),(.26,1.05),(.30,1.09),(.22,1.09),(.02,1.06)]; t=q*(len(pr)-1); i=min(int(t),len(pr)-2); g=t-i; r=pr[i][0]*(1-g)+pr[i+1][0]*g; z=pr[i][1]*(1-g)+pr[i+1][1]*g; fo=(.05*math.sin(9*a+3*math.sin(a))+.03*math.sin(17*a+q*3))*max(0,(z-.45))*1.5+.05*_mn.noise(Vector((math.cos(a)*1.4+v*5,math.sin(a)*1.4,z*3))); k=(abs(math.cos(a))**2.6+abs(math.sin(a))**2.6)**(-1/2.6); lean=.0 if v==0 else -.10*z*z
        return (A*k*r*(1+fo)*math.cos(a),B*k*r*(1+fo)*math.sin(a)+lean,H*z+.012*math.sin(5*a)*(q>.55))
    m.grid(f,96,60,'burlap',uv=lambda u,q,p:(u*3.6,q*3.2)); v<2 and m.grid(lambda u,q:(A*.80*q*math.cos(2*pi*u),B*.80*q*math.sin(2*pi*u)+(0 if v==0 else -.075),H*(.86+.07*(1-q*q))+.006*_mn.noise(Vector((q*20*math.cos(u*6.28),q*20*math.sin(u*6.28),1)))),48,14,'grain',uv=lambda u,q,p:(p[0]*3,p[1]*3)); 
    if v==1: [m.tube([(.04+.012*(-1)**k,B*1.13-.10*(z/.8)**2*.8,z),(.04-.012*(-1)**k,B*1.13-.10*(z/.8)**2*.8,z+.03)],.0028,'strawtick',5,1) for k,z in enumerate(np.arange(.10,.56,.032))]
    return m
def m_grain(m): g=NG(m); v=g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=170; g.l(g.pos,v.inputs['Vector']); d=v.outputs[0]; c=g.mix(g.noise(200,2),hx('a8843f'),hx('7a5a28')); c=g.mix(g.sm(d,.35,.7),c,hx('3b2913')); g.done(c,.6,g.bump(g.m('SUBTRACT',1.,d),.9,.004))
KIND['@grain']=m_grain; DEF('grain','@grain',.3)
@prop(3)
def PotAlu(v): m=MB(2040+v); R,H=[(.19,.15),(.21,.09),(.13,.14)][v]; m.lathe([(R*.93,0),(R,.01),(R,H),(R+.008,H+.003),(R-.004,H),(R-.004,.012),(.001,.012)],40,'galv',cap=(1,0),dent=.006); [m.tube([(s*R,-.04,H*.75),(s*(R+.035),-.035,H*.75),(s*(R+.035),.035,H*.75),(s*R,.04,H*.75)],.005,'steel',8) for s in(-1,1)]; v!=1 and m.lathe([(R+.004,H),(R*.6,H+.03),(.02,H+.038),(.018,H+.06),(.001,H+.062)],36,'galv',cap=(0,0)); return m
@prop(2)
def RackPlank(v):   # five shelf timber rack. v0 1.25 x .4 x 1.95 , v1 3.2 m wide two shelf bundle rack
    W,D,H,Z=[(1.3,.42,1.95,(.30,.72,1.18,1.60)),(2.35,.42,2.0,(1.05,1.62))][v]; m=MB(2050+v); [m.plank(H,.075,.055,(sx*W/2,y,H/2),(0,pi/2,0),'greyplank' if v==0 else 'darkplank',seg=8) for sx in(-1,1) for y in(.05,D-.04)]
    for z in Z: [m.plank(W+.02,D/3-.004,.026,(0,.07+k*D/3,z),mat='greyplank' if v==0 else 'darkplank',seg=10) for k in range(3)]; [m.plank(D,.05,.03,(s*(W/2-.05),D/2,z-.03),(pi/2,0,pi/2),'darkplank',seg=3) for s in(-1,1)]
    return m
def hatch(W,H,fl=None,shut=False):
    """serving hatch lining with sill, optional raised flap (angle) or sliding shutters. centre origin, inside +Y"""
    n=f'SM_Hatch_{int(W*100)}x{int(H*100)}{"F" if fl else ""}{"S" if shut else ""}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(7); mt='stallgrey' if not shut else 'soot'; [m.box((.07,.26,H+.10),(s*(W/2+.0),-.09,0),mt,b=.004) for s in(-1,1)]; m.box((W+.1,.26,.07),(0,-.09,H/2+.02),mt,b=.004); m.box((W+.24,.40,.06),(0,.02,-H/2-.03),mt,b=.008)
    if fl: m.push((0,.02,H/2),(fl,0,0)); m.box((W,.03,H*.72),(0,.0,-H*.36),mt,b=.004); [m.box((.05,.05,H*.70),(s*W*.44,.0,-H*.36),mt,b=.003) for s in(-1,1)]; m.pop(); m.rod((W*.46,.0,-H*.05),(W*.46,.30,H*.36),.005,'iron',6)
    if shut: [m.box((W/3.7,.02,H-.06),(-W/2+W*(k+.5)/4,-.10-.02*(k%2),(.03 if k!=1 else .07)),'soot',b=.004) for k in range(4)]; m.box((W-.05,.03,.05),(0,-.10,-H/2+.03),'soot',b=.003); m.box((W,.01,H),(0,-.20,0),'black',b=0)
    return m.mesh(n)
def grate(L,W=.26):
    """linear drain with cast grate, along Y"""
    n=f'SM_DrainRun_{int(L*100)}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(8); [m.box((.03,L,.02),(s*(W/2+.012),0,.002),'iron',b=.003) for s in(-1,1)]; m.box((W,L,.002),(0,0,-.006),'black',b=0); [m.box((W-.02,.020,.018),(0,-L/2+.02+k*.042,.002),'iron',b=.003) for k in range(int(L/.042))]; m.box((.02,L,.012),(0,0,.0),'iron',b=0); return m.mesh(n)
# ---------------- wash-up, bath
@prop(2)
def SinkRun(v):   # cast concrete sinks. v0 4.4 m two bowls for wash-up, v1 wall trough 3.2 m along X. wall y=0
    m=MB(2060+v)
    if v==0:
        L,D,H,h=4.4,.92,.92,.42; [m.box((.22,D-.08,H-h),(x,D/2,(H-h)/2),'stone',b=.015) for x in(-L/2+.3,-.2,L/2-.35)]; m.box((L,D,.10),(0,D/2,H-h+.05),'stone',b=.02); [m.box((L,.12,h),(0,y,H-h/2),'stone',b=.022) for y in(.06,D-.06)]
        for x,w in((-L/2+.5,1.0),(.62,.14),(L/2-.08,.16)): m.box((w,D-.2,h-.01),(x,D/2,H-h/2),'stone',b=.02)
        [m.box((w,D-.23,.002),(x,D/2,H-.30),'water',b=0) for x,w in((-.33,1.75),(1.4,1.4))]
    else: L=3.4; tub(m,L,.60,.62,.10,.22,'stone'); m.box((L,.06,.12),(0,.03,.68),'stone',b=.01)
    return m
@prop(1)
def PipeTaps(v):   # 3.0 m wall pipe with two big brass taps and rag-bound joints. wall y=0, z=0 at pipe axis
    m=MB(2070); m.tube([(-1.55,.09,-.55),(-1.55,.09,0),(1.6,.09,0)],.032,'galv',16,1); m.cyl(.04,.07,(-1.55,.09,-.02),mat='galv'); [m.cyl(.042,.06,(x,.09,0),(0,pi/2,0),'galv') for x in(-1.40,-.80,.75,1.2)]; [m.lathe([(.036+rr(m,0,.008),k*.018),(.040+rr(m,0,.008),k*.018+.012)],14,'ragwrap',(-1.18+0,.09,0),(0,pi/2,0),cap=(0,0)) for k in range(8)]; m.tube([(-.86,.10,-.02),(-.84,.13,-.10),(-.86,.12,-.18),(-.82,.12,-.27)],.007,'ragwrap',6)
    for x in(-.62,1.0): m.cyl(.032,.10,(x,.13,0),(pi/2,0,0),'brass'); m.tube([(x,.16,0),(x,.25,.005),(x,.31,-.01),(x,.32,-.09)],lambda t:.027-.004*t,'brass',14,4); m.cyl(.026,.07,(x,.19,.04),mat='brass'); m.cyl(.008,.05,(x,.19,.09),mat='brass'); [m.box((.13,.014,.014),(x,.19,.115),'brass',(0,0,a),b=.005) for a in(0,pi/2)]
    return m
@prop(1)
def DishRack(v):   # wall plate rack 1.7 m on two brackets. origin at shelf, wall y=0
    m=MB(2080); L=1.75; [m.plank(L,.05,.03,(0,.06+k*.08,0),mat='greyplank',seg=8) for k in range(4)]; m.plank(L,.09,.03,(0,.34,.03),(pi/2,0,0),'greyplank',seg=8); m.plank(L,.05,.035,(0,.07,.36),mat='greyplank',seg=8); m.plank(L,.04,.03,(0,.31,.05),mat='greyplank',seg=8); [m.tube([(-L/2+.06+k*(L-.12)/17,.31,.05),(-L/2+.06+k*(L-.12)/17,.08,.36)],.009,'greyplank',8,1) for k in range(18)]
    for s in(-1,1): m.box((.05,.04,.62),(s*(L/2-.06),.02,.07),'greyplank',b=.004); m.box((.05,.34,.045),(s*(L/2-.06),.18,-.03),'greyplank',b=.004); m.push((s*(L/2-.06),.14,-.13),(.85,0,0)); m.box((.045,.30,.035),mat='greyplank',b=.004); m.pop()
    return m
@prop(1)
def BowlTower(v): m=MB(2090); [m.lathe([(.155-.002*k,.0),(.158-.002*k,.004),(.15-.002*k,.02),(.125-.001*k,.07),(.075,.105),(.001,.11)],40,'steel',(rr(m,-.005,.005),rr(m,-.005,.005),k*.022),(rr(m,-.03,.03),rr(m,-.03,.03),0),cap=(0,0),dent=.008) for k in range(9)]; return m
@prop(1)
def ScrubBrush(v): 
    m=MB(2100); m.box((.21,.065,.028),(0,0,.014),'planks',b=.008); r=m.r
    for i in range(16):
        for j in range(5):
            x,y=-.092+i*.0123,-.024+j*.012
            for k in range(6): m.rod((x,y,.026),(x+rr(m,-.008,.008),y+rr(m,-.008,.008)*1.6,.062+rr(m,-.006,.004)),.0011,'strawtick',4)
    return m
@prop(1)
def ShowerPipe(v):   # 3.0 m overhead pipe with three roses, wall y=0, pipe at z=0, rose .33 below
    m=MB(2110); m.tube([(-1.45,.10,-.02),(-1.45,.10,0),(1.7,.10,0)],.026,'pipe',14,1); m.cyl(.05,.07,(.12,.10,0),(0,pi/2,0),'pipe'); [m.cyl(.036,.05,(x,.10,0),(0,pi/2,0),'pipe') for x in(-1.4,-.2,1.05)]; m.tube([(1.62,.10,.10),(1.62,.10,-2.2)],.03,'pipe',14,1)
    for x in(-1.42,-.12,1.12): m.tube([(x,.10,0),(x,.10,-.16),(x,.14,-.22),(x,.17,-.25)],.013,'pipe',10,3); m.lathe([(.085,-.045),(.088,-.035),(.05,-.012),(.018,.0),(.014,.02)],28,'pipe',(x,.17,-.25),cap=(1,0))
    return m
@prop(1)
def HoseCoil(v):   # rubber hose looped over a hook with valve, tail on the floor. wall y=0, hook at z=2.05
    m=MB(2120); m.tube([(0,0,2.0),(0,.10,2.0),(0,.15,2.06),(0,.14,2.14)],.012,'iron',10); P=[]
    for k in range(3): w=.13+.02*k; b=.62+.10*k; P+=[(-w*.6,.09+.03*k,1.98),(-w-.02,.10+.03*k,1.6),(-w-.03,.10+.03*k,1.2),(-w*.4,.10+.03*k,1.0-.10*k),(w*.7,.10+.03*k,1.0-.10*k),(w+.03,.10+.03*k,1.3),(w,.09+.03*k,1.75),(w*.3,.09+.03*k,2.04)]
    m.tube(P,.019,'rubber',12,5); m.tube([(-.05,.19,2.0),(-.20,.19,1.6),(-.24,.18,1.1),(-.18,.19,.6),(-.16,.22,.25),(-.22,.35,.05),(-.40,.62,.021),(-.62,.92,.021),(-.60,1.30,.021)],.019,'rubber',12,7); m.tube([(.42,.13,1.62),(.42,.13,1.40),(.38,.14,1.05),(.25,.15,.80),(.08,.15,.78),(.0,.16,1.0)],.019,'rubber',12,6)
    m.cyl(.055,.02,(.42,.01,1.78),(pi/2,0,0),'galv'); m.cyl(.024,.12,(.42,.07,1.78),(pi/2,0,0),'galv'); m.cyl(.032,.16,(.42,.13,1.74),mat='galv'); m.cyl(.026,.08,(.42,.13,1.62),mat='brass'); m.cyl(.012,.08,(.42,.20,1.78),(pi/2,0,0),'brass'); m.push((.42,.245,1.78),(pi/2,0,0)); loop(m,.055,0,.008,'rustred'); [m.rod((0,0,0),(.055*math.cos(a),.055*math.sin(a),0),.005,'rustred') for a in np.arange(5)*2*pi/5]; m.pop(); return m
DEF('rustred','@worn',1,c='7a4030',T='E07_Oxide',chip='3b2a20',wear=.5,rust=.5,rough=.55)
@prop(3)
def CageLamp(v):   # vapour lamp in a wire cage under an iron cap, origin at ceiling. v0 cool jar, v1 warm wide, v2 slim
    m=MB(2130+v); R,L=[(.075,.17),(.115,.12),(.055,.17)][v]; m.cyl(R*1.25,.035,(0,0,-.018),mat='soot',seg=28); m.cyl(R*1.12,.05,(0,0,-.055),mat='soot',seg=28); g=['glowcool','glowsoft','glowcool'][v]; z=-.08; m.lathe([(.001,-L),(R*.55,-L*.93),(R*.85,-L*.6),(R*.88,0)],28,g,(0,0,z),cap=(0,0))
    for a in np.arange(6)*pi/3: m.tube([(R*1.08*math.cos(a),R*1.08*math.sin(a),z+.01),(R*1.10*math.cos(a),R*1.10*math.sin(a),z-L*.6),(R*.7*math.cos(a),R*.7*math.sin(a),z-L*1.0),(0,0,z-L*1.12)],.0052,'soot',8,4)
    [loop(m,R*q,z-L*h,.0052,'soot') for q,h in((1.1,.25),(1.09,.62))]; return m
DEF('glowcool','@flat',1,c='eef0ea',emit=3.6); DEF('glowsoft','@flat',1,c='ffe4c2',emit=3.2)
