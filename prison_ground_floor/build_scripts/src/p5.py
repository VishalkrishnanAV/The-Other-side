# Atlas props, real-life sizes in metres. Wall props: wall at y=0, faces +Y. Table props sit on z=0.
from props4 import *
import mat2
from mat2 import *
def rr(m,a,b): return m.r.uniform(a,b)
def rbox(m,d,c,mat,b=.01,r=(0,0,0)): m.box(d,c,mat,r,b)
# ---------------- windows, conduits, lights
def window(w,h,nx,ny,bars=True,pane='pane',t=.30,wood=False,barn=None):
    n=f'SM_Window_{int(w*100)}x{int(h*100)}_{nx}x{ny}{"B" if bars else ""}{pane[4:]}{"W" if wood else ""}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(int(w*77+h*13)); f='darkplank' if wood else 'iron'; q=.05 if not wood else .065   # centre origin, inside +Y. glass sits .16 back in the reveal
    for s in(-1,1): m.box((q,.06,h),(s*(w/2-q/2),-.10,0),f,b=.004); m.box((w,.06,q),(0,-.10,s*(h/2-q/2)),f,b=.004)
    for i in range(1,nx): m.box((.026 if i*2!=nx else .045,.04,h),(-w/2+i*w/nx,-.10,0),f,b=.003)
    for j in range(1,ny): m.box((w,.04,.026),(0,-.10,-h/2+j*h/ny),f,b=.003)
    m.raw([(-w/2,-.115,-h/2),(w/2,-.115,-h/2),(w/2,-.115,h/2),(-w/2,-.115,h/2)],[(3,2,1,0)],pane,uv=[(0,0),(1,0),(1,1),(0,1)])
    if bars:
        k=barn or max(3,round(w/.13)); [m.cyl(.0085,h,(-w/2+(i+.5)*w/k,-.045,0),mat='iron',seg=8) for i in range(k)]
    m.box((w+.12,.24,.045),(0,.0,-h/2-.022),'mortar',b=.012); r=m.r
    m.grid(lambda u,v:((u-.5)*(w-.06),-.095+.05*v,-h/2+.004+.035*(1-v)**.6*(.5+.5*mn_((u*w*5,h,3)))),40,4,'snow'); return m.mesh(n)
from mathutils import noise as _mn
mn_=lambda p:.5+.5*_mn.noise(Vector(p))
def conduit(P,r=.013,mat='cond',seed=0,clamp=.9,name=None):
    """surface run with elbows and saddle clamps"""
    m=MB(seed); Q=[Vector(p) for p in P]; R=[]
    for i,p in enumerate(Q):
        if 0<i<len(Q)-1:
            a=(Q[i-1]-p); b=(Q[i+1]-p); k=min(.05,a.length/3,b.length/3); R+= [p+a.normalized()*k,p+(a.normalized()+b.normalized())*k*.29,p+b.normalized()*k]
        else: R.append(p)
    m.tube(R,r,mat,10,1)
    for a,b in zip(Q,Q[1:]):
        L=(b-a).length; n=max(1,int(L/clamp)); d=(b-a).normalized()
        for i in range(n): p=a+(b-a)*((i+.5)/n); m.push(Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()); m.cyl(r*1.35,.022,(0,0,0),mat=mat,seg=10); m.pop()
        for p in(a,b): m.push(Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()); m.cyl(r*1.45,.03,(0,0,0),mat=mat,seg=10); m.pop()
    return m.mesh(name or 'SM_Conduit')
@prop(3)
def SwitchBox(v):   # wall y=0
    m=MB(1100+v); w,h,d=[(.09,.11,.05),(.17,.22,.09),(.11,.15,.06)][v]; m.box((w,d,h),(0,d/2,0),'cond',b=.006); m.box((w*.9,.006,h*.9),(0,d+.002,0),'cond',b=.003); m.cyl(.012,.02,(0,d+.01,0),(pi/2,0,0),'bakelite'); [m.rivet((sx*w*.38,d+.005,sz*h*.38),.004) for sx in(-1,1) for sz in(-1,1)]; return m
@prop(2)
def TubeLight(v):   # surface channel, 1.35 m, origin at ceiling, short hangers. v1 dead
    m=MB(1110+v); m.box((1.36,.10,.05),(0,0,-.105),'enamelL',b=.006); m.raw([(-.68,-.105,-.150),(.68,-.105,-.150),(.68,-.045,-.112),(-.68,-.045,-.112),(-.68,.105,-.150),(.68,.105,-.150),(.68,.045,-.112),(-.68,.045,-.112)],[(0,1,2,3),(3,2,1,0),(5,4,7,6),(6,7,4,5)],'enamelL')
    for s in(-1,1): m.cyl(.0165,1.24,(0,s*.027,-.158),(0,pi/2,0),'glowtube' if v==0 else 'glowoff',12); [m.box((.03,.035,.06),(e*.635,s*.027,-.150),'whitemetal',b=.005) for e in(-1,1)]
    for e in(-.45,.45): m.cyl(.008,.08,(e,0,-.04),mat='cond'); m.cyl(.03,.008,(e,0,-.004),mat='cond')
    return m
@prop(1)
def BracketLamp(v):   # cast bracket, cage-less jelly jar, wall y=0, origin at plate
    m=MB(1120); m.box((.10,.025,.14),(0,.012,0),'cond',b=.01); m.tube([(0,.02,.02),(0,.12,.06),(0,.20,.05),(0,.22,.0)],.012,'cond',10); m.lathe([(.055,-.02),(.06,-.01),(.05,.02),(.02,.04)],20,'cond',(0,.22,-.03)); m.lathe([(.001,-.155),(.035,-.148),(.046,-.12),(.048,-.05),(.044,-.03)],20,'glow',(0,.22,-.0),cap=(0,0)); return m
@prop(2)
def Pendant(v):   # enamel dome on a cord, origin at ceiling. v0 .46 m dome drop .62, v1 small shade
    m=MB(1130+v); R,H,D=[(.23,.15,.55),(.085,.05,.10)][v]; m.cyl(.045,.03,(0,0,-.015),mat='bakelite'); m.rod((0,0,0),(0,0,-D),.005,'rubber'); m.lathe([(.016,0),(.03,-.02),(.032,-.07),(.045,-.08),(.045,-.10)][::-1],18,'bakelite',(0,0,-D+.02)); z=-D-.075
    p=[(.04,0),(R*.45,-H*.16),(R*.78,-H*.45),(R*.95,-H*.78),(R,-H)]; m.lathe(p[::-1],40,'enamelw' if v==0 else 'whitemetal',(0,0,z),cap=(0,0)); m.lathe([(a-.003,b-.001) for a,b in p],40,'enamelw' if v==0 else 'whitemetal',(0,0,z),cap=(0,0)); m.tube([(R*math.cos(t),R*math.sin(t),z-H) for t in np.linspace(0,2*pi,33)[:-1]],.004,'iron',6,1,True)
    m.lathe([(.001,-.115),(.022,-.105),(.030,-.08),(.024,-.05),(.013,-.03),(.013,0)],16,'glow',(0,0,z-.015+(.0 if v==0 else -.02)),cap=(0,0)); return m
@prop(1)
def BareBulb2(v): m=MB(1140); m.cyl(.05,.03,(0,0,-.015),mat='bakelite'); m.rod((0,0,0),(0,0,-.22),.004,'rubber'); m.lathe([(.019,0),(.021,.03),(.017,.06),(.006,.07)],16,'brass',(0,0,-.29)); m.lathe([(.001,-.105),(.020,-.097),(.030,-.075),(.027,-.045),(.013,-.015),(.012,0)],18,'glow',(0,0,-.285),cap=(0,0)); return m
# ---------------- joinery
def leg4(m,L,W,H,s,mat,ins=.05,z0=0):
    for sx in(-1,1):
        for sy in(-1,1): m.plank(H-z0,s,s,(sx*(L/2-ins-s/2),sy*(W/2-ins-s/2),(H+z0)/2),(0,pi/2,0),mat,seg=4,warp=0,b=.004)
def boards(m,L,W,z,t,n,mat,gap=.002,warp=.0015): 
    w=W/n; [m.plank(L+rr(m,-.004,.004),w-gap,t,(0,-W/2+(i+.5)*w,z+rr(m,-.0008,.0008)),mat=mat,warp=warp,seg=14,b=.003) for i in range(n)]
@prop(3)
def HeavyTable(v):   # guard table 1.7 x 1.0 ; interrogation table 1.5 x .8 ; property bench 1.6 x .75
    L,W=[(1.75,1.05),(1.5,.80),(1.6,.75)][v]; m=MB(1150+v); boards(m,L,W,.765,.045,[7,6,5][v],'cardwood'); leg4(m,L,W,.742,.085,'darkplank',.05)
    for s in(-1,1): m.plank(L-.25,.11,.028,(0,s*(W/2-.10),.68),(pi/2,0,0),'darkplank',seg=6); m.plank(W-.25,.11,.028,(s*(L/2-.10),0,.68),(pi/2,0,pi/2),'darkplank',seg=4)
    return m
@prop(3)
def SlatChair(v):   # v0 ladder back, v1 splint lashed with cord, v2 plain two-rail
    m=MB(1160+v); w='wood'; m.grid(lambda u,q:((u-.5)*.42*(1-.10*(1-q)),(q-.5)*.41,.452+.006*math.cos((u-.5)*5)-.012*(1-(2*u-1)**2)*(1-(2*q-1)**2)),14,14,w,uv=lambda u,q,p:(q*.35,u*.35)); m.box((.40,.40,.022),(0,0,.434),w,b=.008)
    for s in(-1,1):
        m.tube([(s*.185,.18,0),(s*.18,.18,.22),(s*.175,.175,.43)],.0185,w,8,3); bk=[(s*.175,-.235,0),(s*.178,-.20,.25),(s*.18,-.19,.45),(s*.182,-.215,.66),(s*.185,-.265,.90)]
        for a,b in zip(bk,bk[1:]): a=Vector(a);b=Vector(b); d=b-a; m.push(Matrix.Translation((a+b)/2)@d.to_track_quat('X','Z').to_matrix().to_4x4()); m.box((d.length+.012,.036,.03),mat=w,b=.006); m.pop()
        m.plank(.36,.05,.02,(s*.178,-.005,.40),(pi/2,0,pi/2),w,seg=3); m.plank(.37,.032,.018,(s*.18,-.01,.20),(pi/2,0,pi/2),w,seg=3)
    m.plank(.34,.05,.02,(0,.178,.40),(pi/2,0,0),w,seg=3); m.plank(.34,.032,.018,(0,.18,.15),(pi/2,0,0),w,seg=3)
    m.grid(lambda u,q:((u-.5)*.40,-.262-.022*(1-(2*u-1)**2)+(.0),.80+.115*q+.012*(1-(2*u-1)**2)*(q>.5)),16,4,w,uv=lambda u,q,p:(u*.33,q*.1),two=0); m.push((0,0,0)); m.box((.40,.022,.115),(0,-.268,.8575),w,b=.008); m.pop()
    if v==0: [m.plank(.36,.038,.012,(x,-.226,.62),(-.20,pi/2,0),w,seg=4) for x in(-.11,-.037,.037,.11)]; m.plank(.34,.04,.018,(0,-.20,.47),(pi/2,0,0),w,seg=3)
    else: m.plank(.34,.055,.018,(0,-.222,.66),(pi/2-.12,0,0),w,seg=3)
    if v==1:
        m.plank(.22,.03,.012,(.05,-.243,.76),(-.2,pi/2,0),w,seg=3)
        for k in range(9): x=.06+k*.006; m.tube([(x,-.250,.79),(x+.004,-.252,.925),(x+.004,-.285,.925),(x,-.287,.79)],.0016,'strawtick',5,2,True)
    return m
@prop(3)
def BenchLong(v):   # v0 3.0 m heavy slab bench, v1 1.7 m plank bench, v2 1.05 m short
    L=[3.0,1.7,1.05][v]; m=MB(1170+v); D=[.42,.30,.26][v]; boards(m,L,D,.45,[.055,.035,.03][v],[2,2,1][v],['cardwood','planks','greyplank'][v]); n=[3,2,2][v]
    for i in range(n): x=-L/2+.22+i*(L-.44)/(n-1); m.box((.07,D-.06,.42),(x,0,.21),'darkplank',b=.006); m.box((.05,.04,.10),(x+.05,0,.37),'darkplank',b=.004)
    if v: m.plank(L-.5,.07,.025,(0,0,.18),(pi/2,0,0),'darkplank')
    return m
@prop(2)
def BenchBack(v):   # slatted seat with plank back, 2.0 m, wall y=0
    m=MB(1180+v); L=[2.0,2.6][v]; [m.plank(L,.095,.03,(0,.12+i*.103,.45),mat='greyplank',seg=10) for i in range(4)]; [m.plank(L,.13,.028,(0,.055-.012*i,.62+i*.145),(pi/2-.10,0,0),'greyplank',seg=10) for i in range(2)]
    for x in np.linspace(-L/2+.15,L/2-.15,3): m.plank(.44,.06,.055,(x,.44,.22),(0,pi/2,0),'greyplank',seg=3); m.plank(.88,.06,.05,(x,.04,.44),(0,pi/2,0),'greyplank',seg=4); m.plank(.42,.07,.045,(x,.25,.41),(pi/2,0,pi/2),'greyplank',seg=3)
    return m
@prop(1)
def StoolWood(v): 
    m=MB(1190); m.box((.32,.30,.035),(0,0,.485),'greyplank',b=.008); [m.tube([(sx*.12,sy*.11,.47),(sx*.15,sy*.14,.0)],.018,'greyplank',8,1) for sx in(-1,1) for sy in(-1,1)]; [m.plank(.26,.03,.018,(0,s*.128,.18),(pi/2,0,0),'greyplank',seg=3) for s in(-1,1)]; [m.plank(.25,.03,.018,(s*.138,0,.24),(pi/2,0,pi/2),'greyplank',seg=3) for s in(-1,1)]; return m
@prop(3)
def BigDesk(v):   # 1.9 x .85 pedestal desk, user at -Y. v1 1.5 m, v2 counter fronted with boards (armoury)
    L,W=[(2.0,.90),(1.45,.72),(1.9,.75)][v]; H=.78 if v<2 else .92; m=MB(1200+v); boards(m,L,W,H-.02,.042,4,'deskwood'); m.box((L+.012,W+.012,.028),(0,0,H-.048),'deskwood',b=.012)
    for s in(-1,1):
        x=s*(L/2-.25); m.box((.42,W-.10,H-.13),(x,0,(H-.06)/2+.045),'deskwood',b=.006); 
        for k in range(3): z=.20+k*.205; m.box((.37,.018,.185),(x,-W/2+.045,z),'deskwood',b=.006); m.lathe([(.010,0),(.007,.012),(.015,.02),(.013,.03),(.002,.034)],12,'brass',(x,-W/2+.036,z),(pi/2,0,0))
        [m.box((.05,.05,.05),(x+a*.17,b*(W/2-.10),.025),'deskwood',b=.005) for a in(-1,1) for b in(-1,1)]
    if v==2: n=16; [m.plank(H-.09,L/n-.004,.018,(-L/2+(i+.5)*L/n,W/2-.035,(H-.05)/2),(pi/2,pi/2,0),'deskwood',seg=4) for i in range(n)]
    else: m.box((L-.5,.02,.42),(0,W/2-.07,.50),'deskwood',b=.004); m.box((L-.92,.02,.10),(0,-W/2+.05,H-.11),'deskwood',b=.006)
    return m
@prop(1)
def CubbyShelf(v):   # wall y=0. 1.9 wide, 2.35 high, 4 x 4 openings .45 deep
    m=MB(1210); W,H,D=2.1,2.45,.46; n,k=4,5; t=.028
    for i in range(n+1): m.plank(H,D,t,(-W/2+i*W/n,D/2,H/2),(0,pi/2,0),'darkplank',seg=8); m.plank(H,.045,.02,(-W/2+i*W/n,D+.006,H/2),(pi/2,pi/2,0),'cardwood',seg=8)
    for j in range(k+1): z=.13+j*(H-.15)/k; m.plank(W,D,t,(0,D/2,z),(0,0,0),'darkplank',seg=10); m.plank(W,.045,.02,(0,D+.007,z),(pi/2,0,0),'cardwood',seg=10)
    m.box((W,.012,H),(0,.008,H/2),'darkplank',b=0); m.box((W,.03,.12),(0,D-.02,.06),'darkplank',b=.004); return m
@prop(1)
def TimberRack(v):   # open rack 1.5 x .6 x 2.1 with a spliced post and a brace, long side along X, wall y=0
    m=MB(1220); W,D,H=1.5,.6,2.12
    for sx in(-1,1):
        for y in(.05,D-.05): m.plank(H,.075,.055,(sx*(W/2-.03),y,H/2),(0,pi/2,0),'greyplank',seg=6)
    for z in(.13,.78,1.30,1.98): boards(m,W-.02,D-.02,z,.026,4,'greyplank') if 0 else [m.plank(W,.138,.024,(0,.07+i*.148,z),mat='greyplank',seg=8) for i in range(4)]; [m.plank(D,.06,.03,(s*(W/2-.08),D/2,z-.035),(pi/2,0,pi/2),'greyplank',seg=3) for s in(-1,1)]
    m.plank(1.0,.07,.025,(-.15,.03,.48),(pi/2,.62,0),'greyplank',seg=5); m.plank(.34,.085,.02,(-W/2+.03,D-.01,1.05),(pi/2,pi/2,0),'planks',seg=3); [m.rivet((-W/2+.03+e,D+.004,1.05+z),.004) for e in(-.02,.02) for z in(-.12,.12)]; return m
@prop(1)
def Bookcase(v):
    m=MB(1230); W,H,D=.62,1.45,.28; [m.box((.025,D,H),(s*W/2,D/2,H/2),'deskwood',b=.003) for s in(-1,1)]; m.box((W,.01,H),(0,.006,H/2),'deskwood',b=0)
    for j,z in enumerate((.06,.42,.78,1.12,1.44)): 
        m.box((W,D,.024),(0,D/2,z),'deskwood',b=.003); 
        if j<4:
            x=-W/2+.03; 
            while x<W/2-.12-(.1 if j==1 else 0): t=rr(m,.018,.045); h=rr(m,.20,.27); m.box((t,.19,h),(x+t/2,.12+rr(m,-.01,.01),z+.012+h/2),m.r.choice(['paper','kraft','paper','leather']),(0,rr(m,-.03,.03),0),b=.003); x+=t+.0015
    return m
# ---------------- steel furniture
def louv(m,x,z,y,w=.14,n=4,s=1): 
    for k in range(n): m.box((w,.012,.010),(x,y+.002,z+k*.03),'black' if 0 else 'green',(.7,0,0),b=.002); m.box((w,.003,.006),(x,y+.0015,z+k*.03-.010),'black',b=0)
@prop(4)
def LockerTall(v):   # v0 pair .9 m louvered, v1 double-door cupboard 1.0 m, v2 row of five .36 m, v3 filing cupboard grey-green
    m=MB(1240+v); H=1.85; mt='green' if v!=3 else 'grey'
    def carc(x0,w,D=.5): m.box((w-.004,D,H-.08),(x0+w/2,D/2,.08+(H-.08)/2),mt,b=.006); [m.box((.04,.04,.09),(x0+w/2+a*(w/2-.03),D/2+b*(D/2-.03),.045),mt,b=.003) for a in(-1,1) for b in(-1,1)]
    def leaf(x0,w,D=.5,lv=True,h='bar',sw=0):
        cx=x0+w/2; m.box((w-.018,.018,H-.14),(cx,D+.008,.08+(H-.08)/2),mt,b=.005); y=D+.017
        if lv: 
            for zz in(1.52,.24): [ (m.box((w*.42,.016,.004),(cx,y+.003,zz+k*.036),mt,(-.5,0,0),b=.0015),m.box((w*.42,.002,.010),(cx,y+.0008,zz+k*.036-.008),'black',b=0)) for k in range(4)]
            m.box((.06,.002,.03),(cx,y+.001,1.70),'whitemetal',b=0)
        hx_=x0+(.05 if sw else w-.05); m.tube([(hx_,y,1.02),(hx_,y+.03,1.01),(hx_,y+.03,.90),(hx_,y,.89)],.006,'steel',8,3); m.box((.025,.004,.17),(hx_,y+.001,.955),'steel',b=.002); [m.cyl(.007,.07,(x0+(w-.007 if sw else .007),D+.012,z),mat=mt,seg=8) for z in(.35,1.0,1.65)]
    if v==0: [ (carc(-.44+k*.44,.44),leaf(-.44+k*.44,.22+.0,lv=True) if 0 else leaf(-.44+k*.44,.44)) for k in range(2)]
    if v==1 or v==3: carc(-.5,1.0); leaf(-.5,.5,lv=False); leaf(0,.5,lv=False,sw=1); m.box((.04,.03,.05),(.055,.535,.86),'brass',b=.006)
    if v==2: [(carc(-.9+k*.36,.36),leaf(-.9+k*.36,.36)) for k in range(5)]
    return m
@prop(2)
def FileCab(v):   # 4 drawer .47 x .62 x 1.32
    m=MB(1250+v); mt=['green','grey'][v]; m.box((.47,.60,1.32),(0,.30,.66),mt,b=.006); 
    for k in range(4): z=.19+k*.312; m.box((.43,.02,.29),(0,.607,z),mt,b=.006); m.box((.09,.012,.04),(0,.621,z+.07),'steel',b=.002); m.box((.075,.002,.03),(0,.628,z+.07),'paper',b=0); m.tube([(-.05,.617,z-.01),(-.045,.645,z-.012),(.045,.645,z-.012),(.05,.617,z-.01)],.006,'steel',8,3)
    return m
@prop(1)
def MetalTable(v):   # search table 2.0 x .95 steel top
    m=MB(1260); L,W=2.05,.95; rbox(m,(L,W,.045),(0,0,.775),'greytop',.018); [m.box((.06,.06,.75),(sx*(L/2-.10),sy*(W/2-.10),.375),'grey',b=.004) for sx in(-1,1) for sy in(-1,1)]; [m.box((L-.2,.03,.07),(0,s*(W/2-.10),.715),'grey',b=.003) for s in(-1,1)]; [m.box((.03,W-.2,.07),(s*(L/2-.10),0,.715),'grey',b=.003) for s in(-1,1)]; return m
DEF('greytop','@worn',1,c='77787a',T='E03_UtilityGrey',chip='4d4640',wear=.32,rust=.1,rough=.30)
def slotpost(m,x,y,H): 
    m.box((.045,.004,H),(x,y,H/2),'racksteel',b=0); m.box((.004,.045,H),(x-.0205,y-.0205,H/2),'racksteel',b=0); [m.box((.012,.0045,.028),(x,y+.0004,.06+k*.06),'black',b=0) for k in range(int(H/.06)-1)]
DEF('racksteel','@worn',1,c='55534c',T='E03_UtilityGrey',chip='5a3f2b',wear=.55,rust=.4,rough=.5)
@prop(1)
def SlotRack(v):   # slotted-angle bay 1.25 x .55 x 2.35, five shelves, wall y=0
    m=MB(1270); W,D,H=1.25,.55,2.35
    for sx in(-1,1):
        for y in(.03,D-.01): slotpost(m,sx*(W/2-.02),y,H); m.box((.09,.09,.008),(sx*(W/2-.02),y-.01,.004),'racksteel',b=.001)
    for z in RACKZ: m.box((W-.01,D-.01,.004),(0,D/2,z),'racksteel',b=0); [m.box((W-.01,.004,.04),(0,y,z-.018),'racksteel',b=0) for y in(.012,D-.004)]; [m.box((.004,D-.01,.04),(s*(W/2-.02),D/2,z-.018),'racksteel',b=0) for s in(-1,1)]
    return m
RACKZ=(.14,.62,1.12,1.62,2.10)
# ---------------- cloth goods
def folded(m,p,w=.36,d=.28,n=4,mt=('cotton',),t=.032,sk=.03):
    z=p[2]
    for i in range(n):
        q=m.r.choice(mt); a=rr(m,-.09,.09); W=w*rr(m,.9,1.05); D_=d*rr(m,.9,1.05); T=t*rr(m,.8,1.25); s0=m.r.random()*50; m.push((p[0]+rr(m,-sk,sk)*.5,p[1]+rr(m,-sk,sk)*.5,z),(0,0,a))
        def f(u,v,W=W,D_=D_,T=T,s0=s0):   # rounded fold at the front, two leaves, soft sag
            th=2*pi*u; e=3.2; c,s_=math.cos(th),math.sin(th); k=(abs(c)**e+abs(s_)**e)**(-1/e); ends=(1-abs(2*v-1)**14)**.5
            wob=.0035*_mn.noise(Vector((c*2+s0,v*6,s_*2)))+.006*_mn.noise(Vector((c+s0,v*2.2,3))); y=D_/2*k*c*(.985+.015*ends)+wob; zz=T/2+T/2*k*s_*(.25+.75*ends)+wob*(.8 if s_>0 else .1)-.004*(1-ends); return ((v-.5)*W,y,max(.0,zz)+ (.0025*math.cos(3*th) if s_>-.5 else 0))
        m.grid(f,28,22,q,uv=lambda u,v,p_:(v*W/.5,u*(2*D_)/.5)); m.box((W*.985,.0012,.002),(0,-D_/2-.0,T/2),'black',b=0) if 0 else 0; m.pop(); z+=T*.93
    return z
def knot(m,p,R=.16,H=.2,mt='cottonpale'):
    s0=m.r.random()*99; m.push(p,(0,0,m.r.random()*6))
    def f(u,v):
        a=2*pi*u; t=v; fold=.5+.5*math.sin(9*a+s0+2*_mn.noise(Vector((a,s0,1)))); prof=[(0,.0),(.55,.0),(.93,.05),(1.0,.30),(.92,.55),(.66,.76),(.28,.90),(.12,.96),(.17,1.03),(.30,1.16)]; q=t*(len(prof)-1); i=min(int(q),len(prof)-2); k=q-i; k=k*k*(3-2*k); r=prof[i][0]*(1-k)+prof[i+1][0]*k; z=prof[i][1]*(1-k)+prof[i+1][1]*k
        g=max(0,(t-.35))*.34*(1-.5*fold); w=1+.10*_mn.noise(Vector((math.cos(a)*1.5+s0,math.sin(a)*1.5,t*3))); return (R*r*(1-g)*w*math.cos(a)*1.08,R*r*(1-g)*w*math.sin(a),H*z*(1+.05*_mn.noise(Vector((a,s0,t*2)))))
    m.grid(f,72,34,mt,uv=lambda u,v,p_:(u*2*R*6,v*H*5)); 
    for s in(-1,1): m.push((0,0,H*.97),(0,s*.9,m.r.random()*3)); m.grid(lambda u,v:((u-.5)*.07*(1-.3*v),.012*math.sin(u*7),v*.10+.0),8,6,mt,two=.002); m.pop()
    m.tube([(R*.14*math.cos(t),R*.14*math.sin(t),H*.955) for t in np.linspace(0,2*pi,13)[:-1]],.006,mt,6,2,True); m.pop()
def parcel(m,p,w,d,h,rz=0,mt='kraft'):
    m.push(p,(0,0,rz)); m.box((w,d,h),(0,0,h/2),mt,b=.014); [m.tube([(x,-d/2-.002,.002),(x,-d/2-.002,h),(x,0,h+.002),(x,d/2+.002,h),(x,d/2+.002,.002)],.002,'strawtick',5,1) for x in(0,)]; m.tube([(-w/2-.002,0,.002),(-w/2-.002,0,h),(0,0,h+.003),(w/2+.002,0,h),(w/2+.002,0,.002)],.002,'strawtick',5,1); m.tube([(0,0,h+.004),(.03,.02,h+.012),(.05,-.01,h+.004),(.02,-.02,h+.006),(0,0,h+.006)],.0018,'strawtick',5,3); m.pop()
CL=('cotton','cotton','cottonbrown','cottonpale','greywool')
@prop(5)
def FoldPile(v): m=MB(1300+v); folded(m,(0,0,0),.38,.30,[5,3,7,2,4][v],CL if v!=3 else ('wool',),[.036,.034,.034,.045,.035][v]); return m
@prop(4)
def KnotBundle(v): m=MB(1310+v); knot(m,(0,0,0),[.17,.15,.19,.14][v],[.21,.18,.24,.17][v],['cottonplum','cottonpale','greywool','cotton'][v]); return m
@prop(3)
def ParcelWrapped(v): m=MB(1320+v); parcel(m,(0,0,0),*[(.32,.22,.15),(.24,.2,.17),(.36,.25,.12)][v],mt=['kraft','kraft','cottonpale'][v]); return m
@prop(2)
def BlanketRolls(v): m=MB(1330+v); folded(m,(0,0,0),[.62,.52][v],.34,[3,2][v],('wool',),.055,.04); return m
