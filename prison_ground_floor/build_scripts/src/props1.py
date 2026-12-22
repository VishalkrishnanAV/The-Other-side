from lib import *
REG={}
def prop(n=1,smooth=38):
    def d(f): REG[f.__name__]=(f,n,smooth); return f
    return d
def P(name,v=0):
    f,n,sm=REG[name]; v%=n; k=f'SM_{name}'+(f'_{chr(65+v)}' if n>1 else ''); me=bpy.data.meshes.get(k)
    if me: return me
    r=f(v)
    if isinstance(r,MB): return r.mesh(k,sm)
    r.name=k; return r
# ------------------------------------------------ cloth simulation helpers
def simcloth(name,verts_fn,nu,nv,mat,colliders,frames=45,thick=.012,pin=None,quality=6,stiff=8,uvs=None,pressure=0,closed=None,mass=.4):
    """runs Blender's own cloth solver, returns a baked mesh"""
    sc=bpy.context.scene; tmp=[]
    if closed: me=closed
    else: b=MB(); b.grid(verts_fn,nu,nv,mat,uv=uvs); me=b.mesh('tmpc',180)
    o=bpy.data.objects.new('c',me); sc.collection.objects.link(o); tmp.append(o)
    if pin:
        g=o.vertex_groups.new(name='p'); g.add([i for i,v in enumerate(me.vertices) if pin(v.co)],1,'ADD')
    for cm in colliders:
        e=cm.mesh('tmpk') if isinstance(cm,MB) else cm; k=bpy.data.objects.new('k',e); sc.collection.objects.link(k); tmp.append(k); k.modifiers.new('col','COLLISION'); k.collision.thickness_outer=.006; k.collision.cloth_friction=25
    m=o.modifiers.new('cl','CLOTH'); s=m.settings; s.quality=quality; s.mass=mass; s.tension_stiffness=s.compression_stiffness=15; s.shear_stiffness=8; s.bending_stiffness=stiff; s.air_damping=2; m.collision_settings.distance_min=.006; m.collision_settings.use_self_collision=False
    if pin: s.vertex_group_mass='p'
    if pressure: s.use_pressure=True; s.uniform_pressure_force=pressure
    m.point_cache.frame_start=1; m.point_cache.frame_end=frames
    if thick: q=o.modifiers.new('so','SOLIDIFY'); q.thickness=thick; q.offset=1
    if thick: q=o.modifiers.new('ss','SUBSURF'); q.levels=1
    for f in range(1,frames+1): sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); r=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg)
    for x in tmp: 
        d=x.data; bpy.data.objects.remove(x)
        if d.users==0: bpy.data.meshes.remove(d)
    r.name=name; r.polygons.foreach_set('use_smooth',np.ones(len(r.polygons),bool)); sc.frame_set(1); return r
def pillowmesh(w,d,mat,n=26,h=.03,fill=0.):
    b=MB(3); 
    f=lambda s:(lambda u,v:((u-.5)*w,(v-.5)*d,s*(h*(max(0,16*u*(1-u)*v*(1-v)))**.4+.001)))
    b.grid(f(1),n,int(n*d/w)+2,mat); V,F=b.v.pop(),b.f; 
    b2=MB(3); b2.grid(f(1),n,int(n*d/w)+2,mat); b2.grid(f(-1),n,int(n*d/w)+2,mat); k=len(b2.f)//2; b2.f=b2.f[:k]+[g[::-1] for g in b2.f[k:]]; u=b2.uv; kk=len(u)//2; b2.uv=u[:kk]+sum([u[kk+4*i:kk+4*i+4][::-1] for i in range(k)],[])
    me=b2.mesh('pil',180); import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0025); bm.to_mesh(me); bm.free(); return me
BW,BL,BH=.80,2.05,.19   # bunk
def bunkmb(v=0):
    m=MB(10+v)
    for y in(-.33,0,.33):       # bearers and blocks run along the bunk
        m.plank(BL,.095,.022,(0,y,.105),mat='planks',warp=.001)
        for x in(-.95,0,.95): m.plank(.14,.10,.092,(x,y,.047),mat='planks',warp=0,seg=2)
    n=15; 
    for i in range(n):
        x=-BL/2+.065+i*(BL-.13)/(n-1)
        if v==1 and i==11: continue
        L=BW+m.r.uniform(-.015,.02); w=m.r.uniform(.098,.118)
        if v==2 and i==4: L*=.72; 
        m.plank(L,w,.020,(x+m.r.uniform(-.004,.004),(0 if L>.7 else -.11),.128),(m.r.uniform(-.006,.006),0,pi/2+m.r.uniform(-.018,.018)),mat='planks',warp=.004)
        for y in(-.33,0,.33):
            for e in(-.02,.02): m.rivet((x+e,y+m.r.uniform(-.008,.008),.137),.0032,'z','iron')
    return m
@prop(3)
def PalletBunk(v): return bunkmb(v)
@prop(3)
def SleepingMat(v):
    m=MB(20+v); r=m.r; ph=[r.uniform(0,6) for _ in range(6)]; L,W=1.86,.70
    def f(u,w):
        e=min(u,1-u)*L; g=min(w,1-w)*W; t=.045*min(1,(min(e,g)/.035))**.5; x=(u-.5)*L; y=(w-.5)*W+.012*math.sin(5*x+ph[0])
        z=.004+t*(1-.28*math.exp(-((x-.1)/.55)**2-(y/.2)**2))+.004*math.sin(9*x+ph[1]+3*y)*math.sin(11*y+ph[2])+.0025*math.sin(31*x+ph[3]+11*y); return (x,y,z)
    m.grid(f,120,48,'mat'); m.grid(lambda u,w:((u-.5)*L,(.5-w)*W,.002),2,2,'mat')
    for k in range(9):   # ticking stitches
        for y in(-.18,.18): x=-.8+k*.2; m.lathe([(.012,0),(.004,.003)],8,'linen',(x,y,f(x/L+.5,y/W+.5)[2]-.002),cap=(0,1))
    return m
@prop(4)
def BlanketDraped(v):
    r=random.Random(30+v); base=MB(1); base.box((BL+.02,BW+.02,.14),(0,0,.07),'planks',b=.03); base.box((1.7,.6,.05),(0,0,.16),'mat',b=.02); base.box((8,8,.1),(0,0,-.05),'conc',b=0)
    if v==1: base.box((.5,.3,.12),(.2,.05,.22),'mat',b=.05)
    a=[.12,-.25,.5,.05][v]; L=[1.25,1.35,1.1,1.45][v]; W=[1.0,1.05,1.15,.95][v]; cx,cy=[(.22,.1),(.1,.16),(.35,.0),(.15,-.12)][v]; ph=[r.uniform(0,6) for _ in range(8)]
    def f(u,w):
        x=(u-.5)*L;y=(w-.5)*W; z=.30+.07*math.sin(7*x+ph[0]+2*y)*math.sin(6*y+ph[1])+.045*math.sin(15*x+ph[2]-6*y)+.03*math.sin(19*y+ph[3]+5*x)
        k=1-.10*abs(math.sin(4*x+ph[4])); return (cx+x*math.cos(a)*k-y*math.sin(a),cy+x*math.sin(a)*k+y*math.cos(a)*k,z)
    return simcloth('b',f,46,int(46*W/L),'quilt' if v!=3 else 'wool',[base],50,.011,uvs=lambda u,w,p:(u*L,w*W),stiff=[3,2,4,.8][v])
@prop(2)
def BlanketFolded(v):
    m=MB(40+v); mat='quilt' if v==0 else 'wool'; w,d=.46,.34; t=.026
    for i in range(5):
        ph=m.r.uniform(0,6); dx,dy,rz=m.r.uniform(-.012,.012),m.r.uniform(-.012,.012),m.r.uniform(-.03,.03); m.push((dx,dy,i*t*.93),(0,0,rz)); 
        def f(a,b): a=a*2*pi; q=abs(math.cos(a))**.35*math.copysign(1,math.cos(a)); return ((b-.5)*w,q*d/2,t/2+math.copysign(abs(math.sin(a))**.6,math.sin(a))*t/2*(1+.12*math.sin(9*b+ph))+.003*math.sin(14*b+ph)*q)
        m.grid(f,48,26,mat,uv=lambda a,b,p:(b*w,a*.8)); m.pop()
    return m
@prop(3)
def StrawPillow(v):
    """hand sculpted sack form: seams, creases radiating from the corners, straw lumps, a sagging centre"""
    m=MB(55+v); W,D,H=.56,.36,.115; ph=[m.r.uniform(0,6) for _ in range(9)]; r=m.r; lumps=[(r.uniform(-.2,.2),r.uniform(-.12,.12),r.uniform(.03,.06),r.uniform(.004,.012)) for _ in range(16)]
    def f(sg):
        def g(u,w):
            x=2*u-1;y=2*w-1; e=max(0,(1-abs(x)**2.6)*(1-abs(y)**2.6)); pin=1-.10*(1-abs(y)**2)*abs(x)**4*0-.07*(1-x*x)*abs(y)**6-.07*(1-y*y)*abs(x)**6; X=x*W/2*pin; Y=y*D/2*pin
            crease=(.0045*math.sin(26*(x*.8+y*.5*(1 if x*y>0 else -1))+ph[0])+.003*math.sin(41*x-9*y+ph[1])+.003*math.sin(37*y+6*x+ph[2]))*min(1,2.2*(1-e))*min(1,e*7)
            z=H*.5*e**.52*(1-.30*math.exp(-((x-.15*(v-1))/.42)**2-(y/.55)**2)*(sg>0)); z+=sum(a*math.exp(-((X-lx)**2+(Y-ly)**2)/(2*s*s)) for lx,ly,s,a in lumps)*e+crease
            return (X+.008*math.sin(9*Y+ph[3]),Y+.006*math.sin(8*X+ph[4]),max(sg*z*(1 if sg>0 else .8)+H*.36,.001))
        return g
    m.grid(f(1),72,46,'burlap',uv=lambda u,w,p:(u*W,w*D)); m.grid(lambda u,w:f(-1)(1-u,w),72,46,'burlap',uv=lambda u,w,p:(-u*W,w*D+.4))
    m.tube([f(1)(t,0) for t in[k/20 for k in range(21)]],.0035,'burlap',6,2); m.tube([f(1)(1,t) for t in[k/14 for k in range(15)]],.0035,'burlap',6,2); return m
def clampx(m,a,b):
    for q in m.v: q[:,0]=np.clip(q[:,0],-a,a); q[:,1]=np.clip(q[:,1],-b,b)
def strawblades(m,n,fn,l=(.05,.26),w=(.0016,.0034)):
    r=m.r; V=[];F=[];U=[]
    for i in range(n):
        x,y,z0,sp=fn(r); a=r.uniform(0,2*pi); L=r.uniform(*l); W=r.uniform(*w); c=r.uniform(-.12,.12); el=r.gauss(0,.16)*sp; z=z0+abs(r.gauss(0,.018))*sp; k=len(V); u0,v0=r.random(),r.random(); ro=r.uniform(-.8,.8)
        for j in range(4):
            t=(j/3-.5); aa=a+c*t*3; px=x+t*L*math.cos(aa); py=y+t*L*math.sin(aa); pz=max(z+t*L*math.sin(el),z0+.0008)
            for s_ in(-1,0,1): V.append((px-math.sin(aa)*W*s_*.5,py+math.cos(aa)*W*s_*.5,pz+(W*.45 if s_==0 else 0)+W*s_*ro*.3)); U.append((u0+t*.3,v0+s_*.004))
        for j in range(3):
            for q in(0,1): b=k+j*3+q; F.append((b,b+3,b+4,b+1))
    m.raw(V,F,'straw',uv=U)
@prop(3)
def StrawBunk(v):
    m=MB(50+v); strawblades(m,1500,lambda r:(lambda s,t:(s,t,0.0 if abs(s)<1.0 and abs(t)<.38 else -.138,1))(r.gauss(0,.5) if r.random()<.6 else r.uniform(-1.0,1.0),r.gauss(0,.27))); clampx(m,1.12,.47); return m
@prop(3)
def StrawFloor(v):
    m=MB(60+v); cx=[(m.r.uniform(-.5,.5),m.r.uniform(-.4,.4)) for _ in range(5)]
    strawblades(m,420,lambda r:(lambda c:(c[0]+r.gauss(0,.22),c[1]+r.gauss(0,.18),0,.25))(r.choice(cx))); clampx(m,.8,.7); return m
@prop(3)
def SlopBucket(v):
    m=MB(70+v); r0,r1,h=.115,.155,.30; mt='galv'
    P1=[(r0-.002,.012),(r0,.0),(r0+.004,.0),(r0+.005,.02)]+[(r0+.005+(r1-r0)*t+(.0025 if i in(5,11) else 0),.02+(h-.03)*t) for i,t in enumerate([k/16 for k in range(1,17)])]+[(r1+.008,h-.004),(r1+.010,h+.003),(r1+.005,h+.008),(r1,h+.003)]
    m.lathe(P1+[(r0+(r1-r0)*t,.02+(h-.02)*t) for t in(.8,.6,.4,.2,0)]+[(.001,.018)],40,mt,cap=(0,0),dent=.010*(v+.6)); m.lathe([(r0,.012),(.001,.012)][::-1],40,mt,cap=(0,0))
    m.lathe([(r0+.32*(r1-r0),.115),(.001,.115)],36,'water' if v<2 else 'food',cap=(0,0))
    for s in(-1,1): m.box((.004,.045,.05),(s*(r1+.004),0,h-.035),mt); m.rivet((s*(r1+.006),.012,h-.03),.005,'x',mt,s); m.rivet((s*(r1+.006),-.012,h-.03),.005,'x',mt,s)
    a=[.12,-1.2,1.35][v]; R=r1+.008; q=[(R*math.cos(t),R*math.sin(t)*math.sin(a),h-.02+R*math.sin(t)*math.cos(a)) for t in [pi*k/12 for k in range(13)]]
    if v==1 or v==2: q=[(x,y,max(z,h-.02)) for x,y,z in q]
    m.tube(q,.0035,'steel',8,2); return m
def bowl(m,R,h,mt,food=None,rim=None):
    P1=[(.001,.006),(R*.5,.006),(R*.52,0),(R*.56,0),(R*.58,.008)]+[(R*(.58+.42*math.sin(t*pi/2)),.008+(h-.008)*(1-math.cos(t*pi/2))**.8) for t in[k/8 for k in range(1,9)]]
    m.lathe(P1+[(R+.006,h),(R+.0075,h+.002),(R+.006,h+.0045),(R-.001,h+.003)]+[(R*(.56+.42*math.sin(t*pi/2)),.011+(h-.009)*(1-math.cos(t*pi/2))**.8) for t in[k/8 for k in range(7,0,-1)]]+[(R*.5,.0105),(.001,.0105)],40,mt,cap=(0,0),dent=.004)
    if food: m.lathe([(.001,h*.42),(R*.79,h*.42)][::-1],30,food,cap=(0,0))
@prop(3)
def EnamelBowl(v):
    m=MB(80+v); bowl(m,.095,.055,'enamelb' if v<2 else 'enamelw','food' if v==1 else None); m.tube([(.1025*math.cos(t),.1025*math.sin(t),.0565) for t in[2*pi*k/28 for k in range(28)]],.0019,'black' if v==2 else 'enamelw',6,1,True); return m
@prop(2)
def TinMug(v):
    m=MB(90+v); mt=['galv','enamelw'][v]; r,h=.041,.085; m.lathe([(.001,.003),(r-.004,.003),(r-.002,0),(r,.003),(r,.02),(r+.0008,.03),(r,.04),(r,h-.004),(r+.0025,h-.001),(r+.001,h+.0015),(r-.0012,h-.001),(r-.0012,.006),(.001,.006)],36,mt,cap=(0,0),dent=.012)
    m.tube([(r-.001,0,h-.012),(r+.018,0,h-.010),(r+.030,0,h-.026),(r+.027,0,h-.050),(r-.001,0,h-.064)],.0032,mt,8,5); return m
@prop(2)
def SquatToilet(v):
    m=MB(100+v); L,W=.52,.36
    def f(u,w):
        a=2*pi*u; e=[1.0,1.0,.86,.80,.62,.30,.05][min(6,int(w*6+.01))]; z=[0,.045,.05,.035,-.05,-.085,-.085][min(6,int(w*6+.01))]; k=1/(abs(math.cos(a))**3.2+abs(math.sin(a))**3.2)**(1/3.2) if e>.82 else 1/(abs(math.cos(a))**2.3+abs(math.sin(a))**2.3)**(1/2.3)
        return (e*L/2*k*math.cos(a),e*W/2*k*math.sin(a),z+.05)
    m.grid(f,48,6,'porcelain',uv=lambda u,w,p:(u*2,w)); m.lathe([(.05,-.02),(.001,-.02)],20,'black',(0,0,0),cap=(0,0)); m.lathe([(.12,.012),(.001,.012)],24,'water',(0,0,0),cap=(0,0))
    for s in(-1,1):
        m.box((.24,.075,.012),(.02,s*.115,.103),'porcelain',b=.005)
        for k in range(7): m.box((.012,.06,.005),(-.07+k*.03,s*.115,.111),'porcelain',b=.002)
    m.tube([(-L/2+.02,0,.08),(-L/2-.05,0,.10),(-L/2-.07,0,.2),(-L/2-.07,0,1.35)],.019,'pipe',12,3); m.box((.30-.05,.36,.27),(-L/2-.10,0,1.48),'enamelw' if v==0 else 'iron',b=.02); m.box((.27,.38,.02),(-L/2-.10,0,1.625),'enamelw' if v==0 else 'iron',b=.006); m.tube([(-L/2-.02,.14,1.6),(-L/2+.0,.15,1.3),(-L/2-.02,.15,.95)],.0022,'steel',6); m.lathe([(.006,0),(.012,.02),(.008,.05),(.001,.055)],10,'wood',(-L/2-.02,.15,.90)); return m
@prop(1)
def LowPartition(v):
    m=MB(110); a=MB(111); wall(m,(0,0),(.76,0),0,1.05,.11,ml='render',uo=.2); m.box((.79,.15,.05),(.38,0,1.07),'conc',b=.012); return m
@prop(2)
def BareBulb(v):   # origin at ceiling
    m=MB(120+v); d=.42; m.lathe([(.045,0),(.045,-.012),(.03,-.026),(.012,-.03)][::-1],20,'bakelite'); r=m.r
    for s in(0,pi): m.tube([(.004*math.cos(s+k*1.1)+.006*math.sin(k*.9),.004*math.sin(s+k*1.1)+.004*math.cos(k*.7),-.02-(d-.02)*k/24) for k in range(25)],.0024,'rag',6,2)
    m.tube([(.0,0,-.12),(.03,.01,-.15),(.035,-.02,-.20),(-.012,-.02,-.225),(-.02,.012,-.17),(.004,.01,-.13)],.0024,'rag',6,4)
    z=-d; m.lathe([(.010,z),(.017,z-.006),(.019,z-.022),(.0215,z-.026),(.0215,z-.052),(.019,z-.056),(.012,z-.056)][::-1],20,'bakelite'); m.lathe([(.013,z-.07),(.0132,z-.055)],16,'brass',cap=(0,0))
    q=[(.0001,z-.158),(.010,z-.1565),(.020,z-.151),(.027,z-.141),(.030,z-.128),(.0285,z-.114),(.023,z-.098),(.016,z-.082),(.013,z-.068)]; m.lathe(q,24,'bulb' if v==0 else 'bulboff',cap=(0,0))
    m.quad([(-.42,-.36,-.004),(-.42,.36,-.004),(.42,.36,-.004),(.42,-.36,-.004)],'sootdecal'); return m
@prop(2)
def CagedLamp(v):
    m=MB(130+v); m.lathe([(.085,-.0),(.085,-.018),(.07,-.03),(.062,-.075),(.066,-.078),(.066,-.09),(.05,-.092)][::-1],28,'iron'); m.lathe([(.0001,-.205),(.02,-.202),(.038,-.19),(.047,-.168),(.049,-.12),(.047,-.09)],24,'bulb' if v==0 else 'glass',cap=(0,0))
    for k in range(8): a=k*pi/4; c,s=math.cos(a),math.sin(a); m.tube([(.060*c,.060*s,-.085),(.064*c,.064*s,-.13),(.060*c,.060*s,-.185),(.035*c,.035*s,-.222),(.004*c,.004*s,-.232)],.0022,'iron',6,3)
    for z,R in((-.12,.0645),(-.165,.063),(-.205,.049)): m.tube([(R*math.cos(t),R*math.sin(t),z) for t in[2*pi*k/20 for k in range(20)]],.0022,'iron',6,1,True)
    m.quad([(-.4,-.4,-.003),(-.4,.4,-.003),(.4,.4,-.003),(.4,-.4,-.003)],'sootdecal'); return m
@prop(3)
def FluorescentFixture(v):   # 1.25 m, v2 half dead
    m=MB(140+v); m.box((1.26,.13,.045),(0,0,-.10),'enamelL',b=.008); 
    m.raw([(-.63,-.13,-.115),(.63,-.13,-.115),(.63,-.05,-.078),(-.63,-.05,-.078),(-.63,.13,-.115),(.63,.13,-.115),(.63,.05,-.078),(-.63,.05,-.078)],[(0,1,2,3),(3,2,1,0),(5,4,7,6),(6,7,4,5)],'enamelL')
    for s,mt in((-1,'tube' if v<2 else 'tubedim'),(1,'tube' if v==0 else 'tubedim')):
        if v==1 and s==1: m.cyl(.013,1.18,(0,.0+.045,-.165),(0,pi/2,.0),'white'); 
        else: m.cyl(.013,1.18,(0,s*.045,-.165),(0,pi/2,0),mt)
        for e in(-1,1): m.box((.022,.03,.055),(e*.60,s*.045,-.150),'white',b=.004); m.cyl(.0138,.02,(e*.578,s*.045,-.165),(0,pi/2,0),'steel')
    for e in(-.45,.45): m.rod((e,0,0),(e,0,-.08),.005,'iron'); 
    m.tube([(.0,0,0),(.05,.03,-.03),(.1,.0,-.08)],.004,'rubber',6); return m
@prop(1)
def Radiator(v):  # 1 m cast iron, origin wall base, faces +Y
    m=MB(150); n=12; 
    for i in range(n):
        x=-.44+i*.08
        for y in(.09,.17): m.lathe([(.012,.12),(.026,.14),(.022,.18),(.022,.62),(.026,.66),(.012,.68)],12,'pipe',(x,y,0))
        for z in(.155,.645): m.box((.05,.13,.05),(x,.13,z),'pipe',b=.018); m.cyl(.018,.08,(x+.04 if i<n-1 else x,.13,z),(0,pi/2,0),'pipe',12)
        if i in(0,n-1):
            for y in(.09,.17): m.lathe([(.022,0),(.016,.03),(.018,.13)],10,'pipe',(x,y,0))
    m.tube([(.46,.13,.155),(.56,.13,.155),(.60,.13,.155),(.60,.13,.10),(.60,.13,.0)],.016,'pipe',12,3); m.cyl(.03,.04,(.54,.13,.155),(0,pi/2,0),'brass'); m.cyl(.028,.016,(.54,.13,.215),(0,0,0),'iron'); m.rod((.54,.13,.16),(.54,.13,.21),.006,'brass')
    m.tube([(-.46,.13,.645),(-.56,.13,.645),(-.6,.13,.645),(-.6,.13,.70),(-.6,.13,2.6)],.016,'pipe',12,3); return m
@prop(1)
def DrainGrate(v):
    m=MB(160); 
    for s in(-1,1): m.box((.50,.035,.02),(0,s*.2325,.004),'iron'); m.box((.035,.43,.02),(s*.2325,0,.004),'iron')
    for k in range(13): m.box((.014,.44,.016),(-.198+k*.033,0,.003),'iron',r=(0,0,m.r.uniform(-.01,.01) if k!=8 else .06))
    m.box((.44,.012,.012),(0,0,-.004),'iron'); m.quad([(-.22,-.22,-.004),(.22,-.22,-.004),(.22,.22,-.004),(-.22,.22,-.004)],'black')
    for i in range(9): x,y=m.r.uniform(-.24,.24),m.r.uniform(-.24,.24); a=m.r.uniform(0,3); s=m.r.uniform(.015,.05); ph=m.r.uniform(0,6); m.grid(lambda u,w:(x+(u-.5)*s*2*math.cos(a)-(w-.5)*s*math.sin(a),y+(u-.5)*s*2*math.sin(a)+(w-.5)*s*math.cos(a),.016+.012*math.sin(u*5+ph)*math.sin(w*4+ph)+.008),6,4,m.r.choice(['mud','rag','mud','straw']))
    strawblades(m,60,lambda r:(r.gauss(0,.12),r.gauss(0,.12),.013,.3),(.04,.12)); return m
@prop(1)
def CastIronStove(v):  # flue rises to 2.35 then turns to wall (-Y)
    m=MB(170); W,D,H=.52,.46,.62; z0=.16
    for sx in(-1,1):
        for sy in(-1,1): m.tube([(sx*.2,sy*.17,z0+.02),(sx*.225,sy*.195,.10),(sx*.235,sy*.205,.03),(sx*.25,sy*.22,.0)],lambda t:.026-.008*t,'soot',8)
    m.box((W,D,.04),(0,0,z0),'soot',b=.01); m.box((W-.05,D-.05,H-.1),(0,0,z0+H/2),'soot',b=.02); m.box((W+.03,D+.03,.035),(0,0,z0+H),'soot',b=.01)
    for z in(z0+.09,z0+H-.09): m.box((W-.02,D-.02,.02),(0,0,z),'soot',b=.006)
    m.box((.27,.02,.22),(0,D/2-.02,z0+.36),'soot',b=.008); m.box((.27,.02,.10),(0,D/2-.02,z0+.15),'soot',b=.008); 
    for k in range(5): m.box((.18,.004,.008),(0,D/2-.008,z0+.125+k*.012),'ember',b=.001)
    for s in(.29,.43): m.box((.06,.03,.03),(-.145,D/2-.015,z0+s),'soot',b=.005)
    m.tube([(.10,D/2-.01,z0+.36),(.11,D/2+.035,z0+.36),(.11,D/2+.045,z0+.31)],.006,'steel',8)
    for x in(-.11,.12): m.lathe([(.085,.0),(.085,.006),(.07,.008),(.001,.008)],28,'soot',(x,.05,z0+H+.017),cap=(0,0))
    fx,fy=0,-.13; m.lathe([(.075,0),(.075,.03),(.062,.035),(.06,1.55)],24,'soot',(fx,fy,z0+H+.017),cap=(0,0)); 
    for z in(.5,1.05): m.lathe([(.060,0),(.064,.004),(.064,.028),(.060,.032)],24,'iron',(fx,fy,z0+H+z),cap=(0,0))
    zt=z0+H+1.55; m.tube([(fx,fy,zt),(fx,fy,zt+.08),(fx,fy-.05,zt+.16),(fx,fy-.14,zt+.19),(fx,fy-.42,zt+.20)],.06,'soot',20,4); m.lathe([(.062,0),(.11,.002),(.11,.008),(.062,.02)],24,'iron',(fx,fy-.40,zt+.20),(pi/2,0,0),cap=(0,0))
    m.box((.9,.75,.03),(0,.05,.0),'iron',b=.004)
    for i in range(22): m.lathe([(.001,-.02),(.022,-.006),(.018,.014),(.001,.02)],6,'coal',(m.r.uniform(.34,.52),m.r.uniform(-.15,.2),.03+m.r.random()*.03),(m.r.random()*3,m.r.random()*3,0),cap=(0,0),dent=.2)
    return m
@prop(3)
def WoodenCrate(v):
    m=MB(180+v); L,W,H=[(.72,.46,.42),(.9,.5,.36),(.55,.55,.5)][v]; n=3 if v!=2 else 4; h=H/n
    for i in range(n):
        for s in(-1,1): m.plank(L,h-.006,.018,(0,s*(W/2-.009),h*(i+.5)),(pi/2,0,0),warp=.003); m.plank(W-.04,h-.006,.018,(s*(L/2-.009),0,h*(i+.5)),(pi/2,0,pi/2),warp=.002)
    for sx in(-1,1):
        for sy in(-1,1): m.plank(H,.07,.018,(sx*(L/2-.05),sy*(W/2+.009),H/2),(pi/2,pi/2,0),warp=.001)
    k=4; 
    for i in range(k): 
        if v==1 and i==0: m.plank(L+.02,W/k-.005,.018,(.03,-.35,.05),(.3,0,.2),warp=.004); continue
        m.plank(L+.02,W/k-.005,.018,(0,-W/2+W/k*(i+.5),H+.009+(.012 if v==2 and i==3 else 0)),(0,0,0 if v!=2 or i<3 else .05),warp=.003)
    m.plank(L,W-.03,.015,(0,0,.012),warp=0)
    for s in(-1,1): m.tube([(s*(L/2+.003),-.08,H*.66),(s*(L/2+.03),-.05,H*.6),(s*(L/2+.035),0,H*.57),(s*(L/2+.03),.05,H*.6),(s*(L/2+.003),.08,H*.66)],.008,'rag',8)
    for sx in(-1,1):
        for sy in(-1,1):
            for i in range(n): m.rivet((sx*(L/2-.05),sy*(W/2+.018),h*(i+.5)),.004,'y','iron',sy)
    return m
def tablemb(L,W,H,mat='planks',seed=1,brace=True):
    m=MB(seed); n=max(3,round(W/.135)); w=W/n
    for i in range(n): m.plank(L+m.r.uniform(-.006,.006),w-.003,.03,(0,-W/2+w*(i+.5),H-.015),mat=mat,warp=.002)
    for sx in(-1,1):
        for sy in(-1,1): m.plank(H-.03,.072,.066,(sx*(L/2-.075),sy*(W/2-.075),(H-.03)/2),(0,pi/2,0),mat=mat,warp=.001,seg=4)
        m.plank(W-.2,.09,.024,(sx*(L/2-.075),0,H-.085),(pi/2,0,pi/2),mat=mat); 
        if brace: m.plank(W-.16,.055,.03,(sx*(L/2-.075),0,.17),(pi/2,0,pi/2),mat=mat)
    for sy in(-1,1): m.plank(L-.2,.09,.024,(0,sy*(W/2-.075),H-.085),(pi/2,0,0),mat=mat)
    if brace: m.plank(L-.16,.055,.03,(0,0,.17),(pi/2,0,0),mat=mat)
    return m
@prop(1)
def PlankTable(v): return tablemb(1.25,.68,.78,seed=190)
@prop(1)
def LongTable(v): return tablemb(2.4,.85,.77,seed=191)
@prop(1)
def CardTable(v): return tablemb(1.55,.92,.76,mat='cardwood',seed=192)   # shrunk so every player reaches the centre
@prop(2)
def VisitTable(v): return tablemb(3.07,[1.0,.80][v],.76,seed=193+v)   # v1 contact station, 20 cm shallower
@prop(2)
def Stool(v):
    m=MB(200+v)
    for i in range(3): m.plank(.36,.117,.026,(0,-.12+i*.12,.45),mat=['planks','wood'][v],warp=.001)
    for sx in(-1,1):
        for sy in(-1,1): m.plank(.455,.042,.042,(sx*.14,sy*.14,.222),(sy*.07,pi/2-sx*.07,0),mat=['planks','wood'][v],seg=3,warp=0)
        m.plank(.29,.045,.02,(sx*.155,0,.16),(pi/2,0,pi/2),mat=['planks','wood'][v],seg=3); m.plank(.29,.045,.02,(0,sx*.155,.22),(pi/2,0,0),mat=['planks','wood'][v],seg=3)
    return m
@prop(1)
def WoodChair(v):
    m=MB(210)
    for i in range(4): m.plank(.42,.103,.02,(0,-.155+i*.105,.45),mat='wood',warp=.001,seg=4)
    for sx in(-1,1):
        m.plank(.44,.04,.04,(sx*.18,.18,.22),(0,pi/2,0),mat='wood',seg=3); m.plank(.93,.04,.04,(sx*.18,-.215,.465),(0,pi/2,0),mat='wood',seg=5); m.plank(.36,.04,.02,(sx*.18,0,.2),(pi/2,0,pi/2),mat='wood',seg=3); m.plank(.36,.05,.02,(sx*.18,0,.41),(pi/2,0,pi/2),mat='wood',seg=3)
    for z in(.66,.76,.87): m.plank(.35,.07,.016,(0,-.215,z),(pi/2,0,0),mat='wood',seg=4)
    m.plank(.35,.05,.02,(0,.18,.41),(pi/2,0,0),mat='wood',seg=3); return m
@prop(2)
def Bench(v):
    L=[1.8,2.4][v]; m=MB(220+v)
    for i in range(3): m.plank(L,.112,.034,(0,-.115+i*.115,.44),warp=.004)
    for sx in(-1,1):
        x=sx*(L/2-.2)
        for sy in(-1,1): m.plank(.44,.07,.045,(x,sy*.13,.212),(sy*.12,pi/2,0),seg=3)
        m.plank(.33,.08,.028,(x,0,.385),(pi/2,0,pi/2),seg=3); m.plank(.3,.05,.028,(x,0,.13),(pi/2,0,pi/2),seg=3)
    m.plank(L-.4,.06,.028,(0,0,.13),(pi/2,0,0)); return m
@prop(1)
def RotaryPhone(v):
    m=MB(230); 
    def body(u,w):
        a=2*pi*u; k=1/(abs(math.cos(a))**4+abs(math.sin(a))**4)**.25; t=w; sx=.118*(1-.36*t**1.3); sy=.095*(1-.30*t); z=.012+.088*t; return (sx*k*math.cos(a),sy*k*math.sin(a)-.018*t,z)
    m.grid(body,40,12,'bakelite',uv=lambda u,w,p:(u,w*.3)); q=[body(k/40,1) for k in range(40)]; m.raw(q,[tuple(range(40))],'bakelite'); q=[(1.02*x,1.02*y,z-.012) for x,y,z in[body(k/40,0) for k in range(40)]]; m.raw(q,[tuple(range(40))[::-1]],'bakelite'); m.raw(q+[body(k/40,0) for k in range(40)],[(k,(k+1)%40,(k+1)%40+40,k+40) for k in range(40)],'bakelite')
    m.push((0,.066,.058),(-.62-pi/2+pi,0,0)); m.push((0,0,0),(pi,0,0)); m.pop(); m.pop()
    m.push((0,.069,.062),(-(pi/2-.70),0,0)); m.lathe([(.044,0),(.044,.007),(.040,.010),(.001,.010)],36,'steel',cap=(0,0)); m.lathe([(.018,.010),(.018,.014),(.001,.015)],20,'paper',cap=(0,0))
    for k in range(10): a=.9+k*2*pi/12.5; m.lathe([(.0052,.0105),(.001,.0105)],12,'black',(.030*math.cos(a),.030*math.sin(a),0),cap=(0,0)); m.tube([(.030*math.cos(a)+.0056*math.cos(t),.030*math.sin(a)+.0056*math.sin(t),.0108) for t in[2*pi*j/10 for j in range(10)]],.0009,'steel',5,1,True)
    m.pop()
    for s in(-1,1): m.box((.018,.05,.035),(s*.052,-.03,.112),'bakelite',b=.007)
    m.tube([(-.098,-.03,.124),(-.085,-.03,.140),(-.04,-.03,.149),(0,-.03,.151),(.04,-.03,.149),(.085,-.03,.140),(.098,-.03,.124)],lambda t:.0125+.002*abs(t-.5),'bakelite',14)
    for s in(-1,1): m.lathe([(.012,.018),(.024,.006),(.028,-.012),(.026,-.018),(.001,-.018)][::-1],24,'bakelite',(s*.094,-.03,.123),(0,s*-.25,0),cap=(1,1))
    m.tube([(-.10,-.03,.11),(-.135,-.02,.05),(-.15,.0,.010),(-.13,.05,.006),(-.09,.02,.02),(-.07,-.08,.02)],.0035,'rubber',8); m.tube([(.03,-.09,.02),(.06,-.16,.004),(.16,-.18,.004),(.22,-.12,.004)],.003,'rubber',8); return m
@prop(3)
def PipeStraight(v):   # 2.5 m along X, origin at pipe axis. v1 leaking rag wrap, v2 thin conduit pair
    m=MB(240+v); 
    if v<2:
        m.lathe([(.048,0),(.048,2.5)],20,'pipe' if v==0 else 'iron',(-1.25,0,0),(0,pi/2,0))
        for x in(-1.23,1.23): m.lathe([(.05,0),(.088,.001),(.09,.003),(.09,.018),(.088,.02),(.05,.02)],24,'iron',(x-.01,0,0),(0,pi/2,0),cap=(0,0)); 
        for k in range(6): a=k*pi/3; m.cyl(.007,.055,(-1.23,.07*math.cos(a),.07*math.sin(a)),(0,pi/2,0),'iron',6); m.cyl(.007,.055,(1.23,.07*math.cos(a),.07*math.sin(a)),(0,pi/2,0),'iron',6)
        for x in(-.7,.6): m.tube([(x,.056*math.cos(t),.056*math.sin(t)) for t in[2*pi*k/16 for k in range(16)]],.006,'iron',6,1,True); m.rod((x,0,.055),(x,0,.40),.006,'iron')
        if v==1:
            x0=-.25; m.lathe([(.049,0)]+[(.060+.006*math.sin(k*2.1),.012+k*.03) for k in range(13)]+[(.049,.42)],20,'rag',(x0,0,0),(0,pi/2,0),cap=(0,0),dent=.05)
            for x in(-.18,.0,.12): m.tube([(x+.004*math.sin(3*t),.069*math.cos(t),.069*math.sin(t)) for t in[2*pi*k/14 for k in range(14)]],.003,'steel',6,1,True)
            m.tube([(-.02,.0,-.066),(-.025,.004,-.11),(-.01,.0,-.17)],lambda t:.006*(1-t)+.001,'rag',6)
    else:
        for y,r in((0,.013),(.045,.010),(.08,.010)): m.lathe([(r,0),(r,2.5)],12,'galv' if y else 'iron',(-1.25,y,0),(0,pi/2,0),cap=(0,0))
        for x in(-.9,0,.9): m.box((.03,.13,.004),(x,.04,-.012),'steel'); 
    return m
@prop(3)
def CableSag(v):  # spans 5 m along X, wall mounted clips
    m=MB(250+v); 
    for k in range(3+v):
        y=.01*k; dz=[.05,.10,.16,.07,.2][k]; m.tube([(-2.5+i*.25,y+.004*math.sin(i*2.+k),-.02*k-dz*abs(math.sin(pi*(i*.25)/[1.25,2.5,1.67,5,2.5][k]))) for i in range(21)],[.006,.0045,.005,.004,.004][k],['rubber','rag','rubber'][k%3],6,3)
    for i in range(5): m.box((.02,.05,.05),(-2.5+i*1.25,.0,-.02),'iron')
    if v==2: m.tube([(.3,.03,-.05),(.36,.05,-.35),(.31,.08,-.6),(.38,.1,-.75)],.004,'rubber',6); m.box((.09,.05,.12),(1.25,.0,-.1),'bakelite',b=.01)
    return m
@prop(1)
def JunctionBox(v):
    m=MB(260); m.box((.22,.09,.30),(0,.045,0),'green',b=.006); m.box((.20,.012,.28),(0,.095,0),'green',b=.004); 
    for x in(-.06,.06): m.cyl(.011,1.35,(x,.04,.82),mat='iron',seg=12)
    m.box((.02,.03,.05),(.08,.11,0),'steel'); m.cyl(.018,.02,(-.04,.105,.05),(pi/2,0,0),'bakelite'); return m
@prop(1)
def SteelBeam(v):  # 1 m unit I beam along X, top at z=0
    m=MB(270); H,W=.22,.12
    for z in(-.007,-H+.007): m.box((1,W,.014),(0,0,z),'iron',b=.001)
    m.box((1,.009,H-.028),(0,0,-H/2),'iron',b=0); return m
@prop(1)
def Loudspeaker(v):  # faces +Y
    m=MB(280); m.push((0,.10,0),(-pi/2-.25,0,0)); m.lathe([(.03,-.16),(.032,-.06),(.04,0),(.065,.08),(.11,.14),(.165,.175),(.17,.178),(.163,.176),(.105,.137),(.06,.08),(.034,0),(.001,-.02)],28,'green',cap=(1,0)); m.lathe([(.055,-.26),(.06,-.25),(.06,-.17),(.03,-.15)],20,'iron'); m.pop(); m.box((.05,.02,.16),(0,.01,-.02),'iron'); m.tube([(0,.02,-.06),(0,.09,-.09),(0,.14,-.02)],.012,'iron',8); return m
@prop(1)
def WallClock(v):
    m=MB(290); m.push((0,0,0),(-pi/2,0,0)); m.lathe([(.16,0),(.165,.01),(.165,.05),(.155,.06),(.148,.052)],40,'green'); m.lathe([(.149,.045),(.001,.045)],40,'paper',cap=(0,0)); m.pop()
    for k in range(12): a=k*pi/6; m.box((.006,.002,.02 if k%3 else .032),(.125*math.sin(a),.047,.125*math.cos(a)),'black',(0,a,0),b=0)
    for a,l,w in((5.1,.075,.009),(1.9,.11,.006)): m.box((w,.002,l),(l/2*math.sin(a)*.9,.050,l/2*math.cos(a)*.9),'black',(0,a,0),b=0)
    return m
