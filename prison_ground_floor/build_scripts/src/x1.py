"""outdoor kit: displaced snow and mud ground, truck, facades, wall, gates, towers, hills, trees, sky"""
from r4 import *
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates
# ------------------------------------------------ fast noise on arrays
_R=np.random.RandomState(11).rand(256,256)
def nz(x,y,f=1.,o=4,s=0,r=.55):
    v=0;a=1;t=0
    for k in range(o):
        X=np.asarray(x)*f+17.3*(s+k); Y=np.asarray(y)*f+9.1*(s+2*k); i,j=np.floor(X).astype(int),np.floor(Y).astype(int); u,w=X-i,Y-j; u=u*u*(3-2*u); w=w*w*(3-2*w); g=lambda a_,b_:_R[(a_)%256,(b_)%256]
        v=v+a*((g(i,j)*(1-u)+g(i+1,j)*u)*(1-w)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*w); t+=a; a*=r; f=f*2.03
    return v/t
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def m_ground(m,snow='e9edf6',mud='43352a'):
    """snow, slush and earth over modelled relief. vertex data 'mud' and 'wet' say where, fine noise breaks the edge, hoar frost and crumbs of snow stay on the clods"""
    g=NG(m); A=lambda n:g.n('ShaderNodeAttribute',attribute_name=n).outputs['Fac']; md,wt=A('mud'),A('wet'); P=g.pos; n1=g.noise(5,9,P,.70); n2=g.noise(36,7,P,.74); n3=g.noise(130,4,P,.7); n4=g.noise(14,8,P,.72,.5)
    k=g.m('ADD',md,g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',n1,.5),1.2),g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',n4,.5),1.6),g.m('MULTIPLY',g.m('SUBTRACT',n2,.5),2.0)))); s=g.sm(k,.42,.56)
    sc=g.mix(g.sm(n2,.3,.7),hx(snow),hx('b4bdcc')); sc=g.mix(g.m('MULTIPLY',g.sm(k,.10,.44),.70),sc,hx('857c70')); sc=g.mix(g.m('MULTIPLY',g.sm(n4,.60,.70),.35),sc,hx('6b5f52'))
    mc=g.mix(g.sm(n2,.30,.70),hx(mud),hx('66533f')); mc=g.mix(g.m('MULTIPLY',g.sm(n3,.55,.66),.7),mc,hx('82766a')); mc=g.mix(g.m('MULTIPLY',g.sm(n4,.52,.66),.6),mc,hx('261f1a')); w=g.sm(g.m('ADD',wt,g.m('MULTIPLY',g.m('SUBTRACT',n1,.5),.5)),.45,.6)
    fr=g.m('MULTIPLY',g.sm(g.m('ADD',g.m('MULTIPLY',n2,.55),g.m('MULTIPLY',n4,.45)),.535,.61),g.m('SUBTRACT',1.,w)); fr=g.m('MULTIPLY',fr,.62); mc=g.mix(fr,mc,hx('b9bcc4'))
    mc=g.mix(g.m('MULTIPLY',w,.75),mc,hx('1e1914')); c=g.mix(s,sc,mc); r=g.lerp(s,.62,g.lerp(w,g.lerp(n4,.58,.92),.08))
    h=g.m('ADD',g.m('MULTIPLY',n1,.4),g.m('ADD',g.m('MULTIPLY',n4,.55),g.m('ADD',g.m('MULTIPLY',n2,.55),g.m('MULTIPLY',n3,.2)))); h=g.m('MULTIPLY',h,g.lerp(w,1.,.08)); g.done(c,r,g.bump(h,1.,.035)); I=g.b.inputs; I['Subsurface Weight'].default_value=.06; I['Subsurface Radius'].default_value=(.03,.04,.05); I['Subsurface Scale'].default_value=.3
KIND['@ground']=m_ground; DEF('ground','@ground',1); DEF('groundice','@ground',1,snow='cfd8e6',mud='4b443b')
class Land:
    """ground surface made of features, all in room metres. ruts [(pts,gap,width,depth,tread)], banks [(pts,height,width)], bare [(x,y,rx,ry,amount)], drifts, pits"""
    def __init__(f,base=.30,seed=0,ruts=(),banks=(),bare=(),paths=(),rough=1.,pits=(),pud=.0,flat=()):
        f.b,f.s,f.r=base,seed,rough; f.bare,f.pits,f.pud,f.flat=bare,pits,pud,flat; f.ruts=[(f.T(p),*q) for p,*q in ruts]; f.banks=[(f.T(p),*q) for p,*q in banks]; f.paths=[(f.T(p),*q) for p,*q in paths]
    def T(f,p):
        from mathutils.geometry import interpolate_bezier as B
        Q=[Vector((*a,0)) for a in p]; S=[]
        for i in range(len(Q)-1): a,b,c,d=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(len(Q)-1,i+2)]; n=max(4,int((c-b).length/.06)); S+=B(b,b+(c-a)/6,c-(d-b)/6,c,min(1000,n))[:-1]
        S.append(Q[-1]); S=np.array([q[:2] for q in S]); t=np.gradient(S,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S,axis=0),axis=1))]; return cKDTree(S),S,t,L
    def near(f,T,x,y):
        k,S,t,L=T; d,i=k.query(np.column_stack([x,y])); o=np.column_stack([x,y])-S[i]; return o[:,1]*t[i,0]-o[:,0]*t[i,1],L[i],d
    def h(f,x,y):
        s=f.s; big=nz(x,y,.22,3,s); md=nz(x,y,1.1,5,s+3); fi=nz(x,y,6.5,4,s+5); z=.05+.12*f.r*(big-.5)+.09*f.r*(md-.5)+.050*f.r*(fi-.5)+.018*f.r*(nz(x,y,19,3,s+6)-.5); mud=np.clip((nz(x,y,.55,5,s+9,.62)-.5)*1.25+(nz(x,y,3.6,4,s+12,.65)-.5)*1.3+(nz(x,y,11.,3,s+13,.6)-.5)*.9+f.b,0,1); wet=np.zeros_like(z)
        for x0,y0,rx,ry,a in f.bare: k=np.exp(-(((x-x0)/rx)**2+((y-y0)/ry)**2)**1.5); mud=np.clip(mud+a*k*(.35+1.2*nz(x,y,2.6,4,s+14,.62)),0,1); z-=.03*k*np.sign(a)-.03*k*(nz(x,y,5.,4,s+15)-.5)
        for T,w,a in f.paths: v,l,d=f.near(T,x,y); k=1-ss(w*.7,w*1.3,d+.25*(md-.5)); mud=np.clip(mud+a*k*(.25+1.3*nz(x,y,2.4,4,s+18,.62)),0,1); z=z*(1-.6*k)-.03*k; fp=nz(x,y,3.4,2,s+20); z-=k*.03*ss(.56,.66,fp)
        for T,gap,w,dep,tr in f.ruts:
            v,l,d=f.near(T,x,y); ed=np.minimum(l,T[3][-1]-l); v=v+.05*(nz(l,l*0,.9,3,s+7)-.5)*2
            for sg in((-1,1) if gap else (0,)):
                q=np.abs(v-sg*gap/2)+.16*(md-.5)+.10*(nz(x,y,4.5,3,s+29)-.5); on=np.where(d<gap/2+w*2.2+.2,1.,0.); k=(1-ss(w*.22,w*.80,q))*on*(.55+.45*ss(.30,.55,nz(l,l*0+sg,.7,3,s+27))); rim=np.exp(-((q-w*.78)/(w*.22))**2)*on; ch=nz(x,y,7,3,s+31); z=z*(1-k)+k*(-dep*.62+.06*(ch-.5)); z+=rim*dep*.8*np.clip(2.6*ch-.75,0,1.4); mud=np.clip(np.maximum(mud,k*1.05)+rim*1.5*np.clip(nz(x,y,2.6,4,s+33,.65)-.36,0,1),0,1); wet=np.maximum(wet,k*ss(.50,.62,nz(x,y,.8,3,s+41)))
                if tr: lug=np.sin((l+np.abs(v-sg*gap/2)*.9)*2*pi/.13); z+=k*.030*ss(-.15,.35,lug)*tr*ss(.30,.52,nz(x,y,1.3,3,s+44)); rb=np.abs(((v-sg*gap/2)/(w*.5)+1.)%1.-.5); z+=k*.022*(ss(.36,.48,rb)-.3)
            c=np.where(d<gap/2+w,1.,0.)*(1-ss(gap*.2,gap*.5,np.abs(v))) if gap else 0; mud=np.clip(mud+.9*c*np.clip(nz(x,y,1.5,4,s+35,.62)-.36,0,1),0,1)
        for T,H,w in f.banks: v,l,d=f.near(T,x,y); k=np.exp(-(d/w)**2.4)*(.55+.9*nz(x,y,1.4,4,s+51)); z+=H*k*(.72+.55*nz(x,y,4.2,4,s+53)); mud=np.clip(mud*(1-np.clip(k*1.8,0,1))+.38*k*(nz(x,y,3,4,s+55)>.60),0,1)
        cl=np.abs(nz(x,y,7.5,2,s+80,.5)-.5)*2; c2=np.abs(nz(x,y,17.,2,s+83,.5)-.5)*2; tm=ss(.38,.75,mud)*(1-.75*np.clip(wet,0,1)); z+=tm*(.050*(.30-cl)+.026*(.30-c2)+.030*ss(.60,.74,nz(x,y,12.,2,s+87)))   # broken clods with sharp creases between them
        if f.pud: k=ss(.60,.66,nz(x,y,.42,3,s+61))*f.pud*(mud>.45); z=z*(1-k)-.045*k; wet=np.maximum(wet,k*1.2)
        for x0,y0,w,l_,a,D in f.pits: c_,s_=math.cos(a),math.sin(a); u=(x-x0)*c_+(y-y0)*s_; v=-(x-x0)*s_+(y-y0)*c_; e=np.maximum(np.abs(u)-w/2,np.abs(v)-l_/2)+.07*(nz(x,y,3.,4,s+71)-.5); k=1-ss(-.10,.02,e); z=z*(1-k)-k*(D+.12*(nz(x,y,2.5,4,s+73)-.5)); mud=np.maximum(mud,1-ss(.25,1.0,e+.5*(md-.5)))
        for x0,x1,y0,y1,z0 in f.flat: k=(x>x0)&(x<x1)&(y>y0)&(y<y1); z=np.where(k,z0,z)
        return z,mud,wet
    def mesh(f,r,x0,x1,y0,y1,name='SM_Ground',mat='ground',near=.022,k=.011,far_=None):
        """grid that gets coarser with distance from the camera"""
        ys=[y0]; 
        while ys[-1]<y1: ys.append(ys[-1]+max(near,k*abs(ys[-1]-r.p['cy'])*.75))
        ys=np.array(ys); n=int(min(1100,max(300,(math.log(1+1/(k*.5))*220)))); t=np.linspace(-1,1,n); X=[];Y=[]
        for y in ys: d=max(2.2,(y-r.p['cy'])*1.12+1.); a,b=max(x0,-d),min(x1,d); X.append((a+b)/2+(b-a)/2*t); Y.append(np.full(n,y))
        X,Y=np.array(X),np.array(Y); x,y=X.ravel(),Y.ravel(); z,mu,we=f.h(x,y); c,s=math.cos(r.a),math.sin(r.a); V=np.column_stack([r.o[0]+x*c-y*s,r.o[1]+x*s+y*c,z]); me=bpy.data.meshes.new(name); R=len(ys); i=np.arange((R-1)*n).reshape(R-1,n)[:,:-1].ravel(); F=np.column_stack([i,i+1,i+n+1,i+n]); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype=np.int32)); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.update()
        for nme,v in(('mud',mu),('wet',we)): a=me.attributes.new(nme,'FLOAT','POINT'); a.data.foreach_set('value',v.astype(np.float32))
        me.uv_layers.new(name='UVMap'); me.materials.append(material(mat)); return put(me,c=r.c)
# ------------------------------------------------ outdoor picture frame
class Out(Room):
    def __init__(f,n,k,hor,eye=1.6,yaw=0.,fl=1190.,sky=1.,c0='73788e',c1='b3b7ca'):
        o,a=PLACE.get(k,((0,0),0)); Fr.__init__(f,o,a,coll('Ext_'+k) if PLACE else None); f.n,f.k=n,k; f.p=dict(cx=0.,cy=0.,cz=eye,yaw=yaw,pitch=math.atan((hor-269)*SC/fl),f=fl); f.W,f.D,f.H=10,10,3.; f.wins=(); p=f.p; rt,up,fw=FT.cammat(yaw,p['pitch']); q=np.array([0,0,eye]); f.cam=cam(f'V{n:02d}_{k}',tuple(q),tuple(q+fw),2*math.degrees(math.atan(836/fl)),f); FITS[n]=p
        if not PLACE: skyset(sky,c0,c1)
    def gx(f,x,y): return f.g(x,y,0)
    def ax(f,x,Y): return f.bk(x,269,'Y',Y)[0]      # world x of a picture column at depth Y
    def az(f,y,Y,x=478): return f.bk(x,y,'Y',Y)[2]     # height of a picture row at depth Y
def skyset(e=1.,c0='70767f',c1='a9adb5'):
    w=bpy.context.scene.world; t=w.node_tree; t.nodes.clear(); N=t.nodes.new; o=N('ShaderNodeOutputWorld'); b=N('ShaderNodeBackground'); c=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,5.); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.7; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.55; r=N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.70; r.color_ramp.elements[0].color=hx(c0); r.color_ramp.elements[1].color=hx(c1); L=t.links.new; L(c.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs[0]); L(n.outputs[0],r.inputs[0]); L(r.outputs[0],b.inputs[0]); b.inputs[1].default_value=e*1.42; L(b.outputs[0],o.inputs[0]); bpy.context.scene.view_settings.exposure=.55
    s=bpy.data.lights.new('L_Sun','SUN'); s.energy=.95*e; s.angle=.45; s.color=(.93,.96,1.); ob=bpy.data.objects.new('L_Sun',s); ob.rotation_euler=(.75,.25,.5); bpy.context.scene.collection.objects.link(ob)
# ------------------------------------------------ hills and trees
DEF('bark','@worn',1,c='6b5d52',T='E03_UtilityGrey',chip='6a6056',wear=.3,rough=.9,wood=True); DEF('snowcap','@snow',1,dirt=.0,c='e3e9f2')
@prop(5)
def TreeBare(v):
    """bare broadleaf tree about 8 m, branches grown as real tubes"""
    m=MB(9000+v); R=m.r
    def grow(p,d,L,r,k):
        q=[p]; 
        for i in range(4): d=(d+Vector((R.uniform(-.16,.16),R.uniform(-.16,.16),R.uniform(-.02,.12)))).normalized(); p=p+d*L/4; q.append(p)
        m.tube([tuple(a) for a in q],lambda t:r*(1-.45*t),'bark',7 if k<2 else 4 if k<3 else 3,1,cap=False)
        if k<4:
            for j in range((3,4,4,3)[k]): a=q[2+j%3]; e=(d*.75+Vector((R.uniform(-.8,.8),R.uniform(-.8,.8),R.uniform(.05,.7)))).normalized(); grow(a,e,L*R.uniform(.52,.74),r*.50,k+1)
    grow(Vector((0,0,-.2)),Vector((0,0,1)),3.2+.3*v,.13,0); return m
@prop(3)
def Weeds(v):
    m=MB(9100+v)
    for k in range(46): a,b=m.r.uniform(0,6.28),m.r.uniform(0,.35); h=m.r.uniform(.25,1.0); x,y=b*math.cos(a),b*math.sin(a); dx,dy=.35*h*math.cos(a)*m.r.random(),.35*h*math.sin(a)*m.r.random(); m.tube([(x,y,0),(x+dx*.4,y+dy*.4,h*.6),(x+dx,y+dy,h)],.0028,'drystalk',3,1,cap=False); [m.tube([(x+dx*t,y+dy*t,h*t),(x+dx*t+m.r.uniform(-.1,.1),y+dy*t+m.r.uniform(-.1,.1),h*t+.12)],.0018,'drystalk',3,1,cap=False) for t in(.6,.75,.9)]
    return m
DEF('drystalk','@flat',1,c='6e5f48',rough=.9)
def m_hill(m,h0=60,h1=900):
    """bare wooded slope: trunks and twigs as upright streaks, snow lying between them, haze with distance"""
    g=NG(m); P=g.pos; n1=g.noise(.035,8,P,.66); n2=g.noise(.25,7,P,.72); n3=g.noise(1.6,5,P,.7); st=g.noise(1.,7,g.scale(P,(1.5,1.5,.22)),.78,.6); s2=g.noise(1.,5,g.scale(P,(4.5,4.5,.7)),.75)
    k=g.sm(g.m('ADD',g.m('ADD',g.m('MULTIPLY',n1,.42),g.m('MULTIPLY',n2,.28)),g.m('MULTIPLY',st,.30)),.50,.60); f=g.mix(g.sm(st,.36,.62),hx('2c2523'),hx('75665b')); f=g.mix(g.m('MULTIPLY',g.sm(s2,.42,.62),.55),f,hx('453b37')); c=g.mix(g.m('MULTIPLY',k,.85),f,g.mix(n3,hx('a7afbc'),hx('d9dfea'))); c=g.mix(g.m('MULTIPLY',g.sm(s2,.56,.68),.45),c,hx('b9c0cc'))
    cd=g.n('ShaderNodeCameraData').outputs['View Distance']; hz=g.sm(cd,h0,h1); c=g.mix(g.m('MULTIPLY',hz,.62),c,hx('858aa0')); g.done(c,1.,g.bump(g.m('ADD',g.noise(1.2,8,P,.75),st),1.,1.1))
KIND['@hill']=m_hill; DEF('hill','@hill',1)
def hills(r,L,trees=1500,seed=0):
    """ridges round the prison. L = [(y distance, height profile [(x, h)...])]. trees stand on the slope as real meshes"""
    R=np.random.RandomState(seed+3)
    for i,(Y,pr) in enumerate(L):
        xs,hs=zip(*pr); dep=Y*.75; f=lambda x,t,Y=Y,xs=xs,hs=hs,i=i:np.interp(x,xs,hs)*np.sin(np.clip(t,0,1)*pi/2)**1.15*(.80+.36*nz(x,t*60,.016,4,i+seed))+1.6*nz(x,t*90,.12,3,i+5)-1.2
        nx,ny=220,46; X=np.linspace(xs[0],xs[-1],nx); T=np.linspace(0,1,ny); XX,TT=np.meshgrid(X,T); Z=f(XX,TT); V=np.column_stack([XX.ravel(),(Y-dep*.55+dep*TT).ravel(),Z.ravel()]); me=bpy.data.meshes.new(f'SM_Hill_{i}'); idx=np.arange((ny-1)*nx).reshape(ny-1,nx)[:,:-1].ravel(); me.from_pydata([r.w(*v) for v in V],[],[(a,a+1,a+nx+1,a+nx) for a in idx.tolist()]); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.materials.append(material('hill')); put(me,c=r.c)
        n=int(trees/len(L)); 
        for _ in range(int(n*4.5)): t=R.rand()**.8; x=R.uniform(xs[0],xs[-1]); z=float(f(np.array([x]),np.array([t]))[0]); y=Y-dep*.55+dep*t; r.at('TreeBare',x,y,R.uniform(0,6.28),z-.4,R.randint(5),s=R.uniform(.38,.72)*(1. if Y<200 else 1.35))
# ------------------------------------------------ masonry
def snowtop(r,a,b,w,z,h=.07,name='SnowCap',seed=0):
    """ridge of snow lying on a wall, beam or sill between two points"""
    a,b=np.array(a),np.array(b); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([-d[1],d[0]]); nu=max(6,int(L/.09)); m=MB(seed+1)
    def f(u,q): p=a+(b-a)*u+n*(q-.5)*w*(1+.10*(nz(u*L*2,q*2,1.,3,seed)-.5)); e=max(0,1-(2*q-1)**4); k=.45+1.1*float(nz(u*L,q*w,1.7,4,seed+2)); return r.w(p[0],p[1],z+h*k*e**.6-.004)
    m.grid(f,min(nu,400),8,'snowcap'); return put(m.mesh('SM_'+name),c=r.c)
def facade(r,a,b,H,cols,rows,ww=1.0,wh=1.35,z0=1.25,st=3.3,dep=10,mt='z_ext',ground_=None,eave=.45,roofh=1.4,pipes_=3,doors=(),skipw=(),chim=2,back=True,pane='panedark',name='Facade',barn=6,snow=True):
    """masonry block with real window openings, bars, sills, eaves, downpipes, hipped sheet roof and snow. a to b is the front, seen from its right"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([d[1],-d[0]]); an=math.atan2(d[1],d[0]); P_=lambda s,o=0.:tuple(a+d*s+n*o); m=MB(int(L)+cols); ops=[]; U=[(i+.5)*L/cols for i in range(cols)]
    for j in range(rows):
        for i,u in enumerate(U):
            if (i,j) in skipw or any(abs(u-x)<(w+ww)/2 and j==0 for x,w,h in doors): continue
            z=z0+j*st; ops.append((u-ww/2,u+ww/2,z,z+wh)); q=P_(u,.03); r.at(window(ww,wh,2,3,pane=pane,barn=barn),q[0],q[1],an+pi,z+wh/2); q=P_(u,.05); m.push((*r.w(q[0],q[1])[:2],z-.05),(0,0,r.a+an)); m.box((ww+.24,.24,.08),(0,0,0),'extconcrete',b=.01); m.pop(); snow and snowtop(r,P_(u-ww/2-.08,.06),P_(u+ww/2+.08,.06),.2,z-.01,.05,'SillSnow',i+j*9)
    for x,w,h in doors: ops.append((x-w/2,x+w/2,0,h))
    wall(m,r.w(*P_(L))[:2],r.w(*P_(0))[:2],-.2,H,.35,[(L-o[1],L-o[0],o[2],o[3]) for o in ops],mt,mt,step=.6)
    e=[P_(0),P_(0,-dep),P_(L,-dep),P_(L)]; [wall(m,r.w(*e[i+1])[:2],r.w(*e[i])[:2],-.2,H,.35,(),mt,mt,step=.6) for i in range(3)] if back else None
    m.push((*r.w(*P_(L/2,-dep/2))[:2],0),(0,0,r.a+an)); W2,D2=L/2+eave,dep/2+eave; m.box((2*W2,2*D2,.10),(0,0,H+.04),'eavewood',b=.01); m.box((2*W2+.04,2*D2+.04,.05),(0,0,H+.115),'roofsheet',b=.01); hip=min(D2,W2)*.9; zz=lambda x,y:H+.14+roofh*min(1,(D2-abs(y))/D2,(W2-abs(x))/hip); nx=int(min(500,L/.09)); m.grid(lambda u,q:(lambda x,y:(x,y,zz(x,y)+.018*math.sin(x*2*pi/.18)))((2*u-1)*W2,(2*q-1)*D2),nx,20,'roofsheet')
    if snow: m.grid(lambda u,q:(lambda x,y:(x,y,zz(x,y)-.02+.11*float(nz(x*.6,y*2.4,.8,4,3))))((2*u-1)*(W2-.02),(2*q-1)*(D2-.02)),int(min(420,L/.12)),46,'snowcap')
    for k in range(chim): x=-L/2+L*(k+.6)/chim; m.box((.7,.6,1.7),(x,-.6*(-1)**k,H+roofh+.3),'z_ext',b=.02); m.box((.86,.76,.10),(x,-.6*(-1)**k,H+roofh+1.18),'extconcrete',b=.01); m.box((.8,.7,.07),(x,-.6*(-1)**k,H+roofh+1.26),'snowcap',b=.03)
    m.pop(); put(m.mesh('SM_'+name+'_'+r.k),c=r.c)
    for k in range(pipes_): u=L*(k+.5)/pipes_+L/cols/2*(cols%2==0)*0; q=P_(min(L-.3,round(u*cols/L)*L/cols+.0) if u>1 else .3,.10); r.cond([(q[0],q[1],.1),(q[0],q[1],H-.05)],.055,mat='pipe',name='SM_Downpipe')
    return P_,an
for n_,k_ in dict(panedark=dict(c1='2f353d',c2='6d7788',e=.05)).items(): DEF(n_,'@window',1,**k_)
DEF('extconcrete','@peel',2,a='8b867c',b='8b867c',ln=-5,peel=.25,damp=1.2,A='C08_Render'); DEF('eavewood','@flat',1,c='3b352f',rough=.9); DEF('roofsheet','@worn',1,c='666a6c',T='E03_UtilityGrey',chip='6b4a36',wear=.4,rust=.4,rough=.6)
def pwall(r,a,b,H=3.2,mt='z_wallc',t=.30,wire=True,butt=0,snow=True,cap=True):
    """perimeter wall between two points with coping, snow, angled posts and barbed wire"""
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; n=np.array([d[1],-d[0]]); an=math.atan2(d[1],d[0]); m=MB(int(L*3)%97); wall(m,r.w(*b)[:2],r.w(*a)[:2],-.2,H,t,(),mt,mt,step=.6); m.push((*r.w(*(a+b)/2)[:2],0),(0,0,r.a+an)); cap and m.box((L,t+.12,.12),(0,0,H+.06),'extconcrete',b=.012); [m.box((.34,t+.10,H),(-L/2+k*L/max(1,int(L/4.)),0,H/2),mt,b=.012) for k in range(int(L/4.)+1)]
    for k in range(butt): x=-L/2+(k+.5)*L/butt; m.raw([(x-.25,-t/2,-.1),(x+.25,-t/2,-.1),(x+.25,-t/2-.85,-.1),(x-.25,-t/2-.85,-.1),(x-.22,-t/2,H-.15),(x+.22,-t/2,H-.15),(x+.22,-t/2-.12,H-.25),(x-.22,-t/2-.12,H-.25)],[(3,2,1,0),(4,5,6,7),(7,6,2,3),(6,5,1,2),(4,7,3,0)],'extconcrete')
    m.pop(); put(m.mesh('SM_PerimeterWall_'+r.k),c=r.c); snow and snowtop(r,a,b,t+.12,H+(.12 if cap else 0),.10,'WallSnow',int(L))
    if wire:
        k=max(1,int(L/3)); W_P=[]; m=MB(int(L)%89)
        for i in range(k+1): p=a+d*L*i/k; q=p+n*.42*wire; m.tube([r.w(p[0],p[1],H),r.w(p[0],p[1],H+.35),r.w(q[0],q[1],H+.85)],.022,'steelrust',8,1); W_P.append((p,q))
        for i in range(k):
            for t_ in(.12,.42,.72,1.):
                A,B=[(p+(q-p)*t_,H+.35+.5*t_) for p,q in(W_P[i],W_P[i+1])]; S=[r.w(*(A[0]+(B[0]-A[0])*s),A[1]-.05*4*s*(1-s)) for s in np.linspace(0,1,7)]; m.tube(S,.0032,'steelrust',4,1,cap=False); 
                for s in np.arange(.02,1,.12/(L/k)): p=A[0]+(B[0]-A[0])*s; z=A[1]-.05*4*s*(1-s); w=r.w(p[0],p[1],z); m.tube([(w[0]-.018,w[1],w[2]-.02),(w[0]+.018,w[1],w[2]+.02)],.0022,'steelrust',3,1,cap=False); m.tube([(w[0]+.012,w[1]-.012,w[2]+.02),(w[0]-.012,w[1]+.012,w[2]-.02)],.0022,'steelrust',3,1,cap=False)
        put(m.mesh('SM_BarbedWire_'+r.k),c=r.c)
def pier(r,x,y,w=.95,H=4.,rz=0): 
    m=MB(int(abs(x*7+y*3))%77); m.push((*r.w(x,y)[:2],0),(0,0,r.a+rz)); [wall(m,p,q,-.2,H,.06,(),'z_wallc','z_wallc',step=.5) for p,q in(((w/2,-w/2),(-w/2,-w/2)),((-w/2,-w/2),(-w/2,w/2)),((-w/2,w/2),(w/2,w/2)),((w/2,w/2),(w/2,-w/2)))]; m.box((w+.2,w+.2,.22),(0,0,H+.11),'extconcrete',b=.02); m.pop(); put(m.mesh('SM_GatePier'),c=r.c); snowtop(r,(x-w/2-.1,y),(x+w/2+.1,y),w+.2,H+.21,.17,'PierSnow',int(x)%9)
@prop(3)
def YardGate(v):
    """tall steel leaf 2.2 x 3.1 hinged at x=0, front +Y. v0 sheet with braces, v1 sheet with open bars on top, v2 bars over low sheet with spikes"""
    m=MB(9200+v); W,H=2.2,3.1; mt='gatesteel'; hs=(H,2.35,1.05)[v]; m.box((W,.006,hs-.05),(W/2,.012,hs/2+.02),mt,b=.001); [m.box((.07,.05,H),(x,-.01,H/2),mt,b=.004) for x in(.035,W-.035)]; [m.box((W-.14,.05,.07),(W/2,-.01,z),mt,b=.004) for z in sorted({.05,H-.04,1.5 if v==0 else hs,.75})]
    if v==0: m.tube([(.07,-.012,.1),(W-.07,-.012,1.46)],.022,mat=mt,seg=8,sub=1); m.tube([(.07,-.012,1.55),(W-.07,-.012,H-.1)],.022,mat=mt,seg=8,sub=1)
    else: [m.cyl(.011,H-hs+(.16 if v==2 else 0),(x,-.01,(H+hs)/2+(.08 if v==2 else 0)),mat=mt,seg=10) for x in np.arange(.15,W-.1,.125)]
    m.tube([(W-.13,.01,1.42),(W-.13,.08,1.41),(W-.13,.08,1.16),(W-.13,.01,1.15)],.013,'steel',12,3); m.box((.16,.03,.12),(W-.10,.03,1.0),'steelrust',b=.004); [m.cyl(.035,.2,(-.02,0,z),mat='steelrust') for z in(.4,1.6,2.75)]; [m.box((.35,.014,.06),(.16,.022,z),'steelrust',b=.003) for z in(.4,1.6,2.75)]; [m.rivet((x,.016,z),.008,'y',mt) for x in np.arange(.12,W,.16) for z in(.05,hs-.04)]; return m
DEF('gatesteel','@worn',1,c='4d5458',T='E01_BlueDoor',chip='5b4434',wear=.3,rust=.5,rough=.5)
def gates(r,x0,x1,y,H=4.,v=1,open_=(0,0),rz=0,beam=False,lit=False):
    """pair of piers with two leaves. open_ angles swing toward the viewer"""
    pier(r,x0-.5,y,H=H); pier(r,x1+.5,y,H=H); w=(x1-x0)/2; s=(w/2.2,1,(H-.65)/3.1); r.at('YardGate',x0,y-.1,-open_[0],.08,v,s=(s[0],-1,s[2])); r.at('YardGate',x1,y-.1,pi+open_[1],.08,v,s=s)
    if beam: m=MB(5); m.box((x1-x0+.1,.5,.55),((x0+x1)/2,y,H-.45),'z_wallc',b=.015); r.at(m.mesh('SM_GateBeam'),0,0); snowtop(r,(x0,y),(x1,y),.5,H-.18,.10,'BeamSnow')
@prop(2)
def TowerSquare(v):
    """square watchtower 3.0 m, shaft 7 m, glazed cabin, hipped roof with snow. v1 cabin lit"""
    m=MB(9300+v); w=2.7; S=[((w/2,-w/2),(-w/2,-w/2)),((-w/2,-w/2),(-w/2,w/2)),((-w/2,w/2),(w/2,w/2)),((w/2,w/2),(w/2,-w/2))]; [wall(m,p,q,-.2,6.6,.1,(),'z_wallc','z_wallc',step=.6) for p,q in S]; m.box((3.9,3.9,.22),(0,0,6.6),'extconcrete',b=.02)
    for z in(7.05,7.55): m.tube([(1.9,-1.9,z),(-1.9,-1.9,z),(-1.9,1.9,z),(1.9,1.9,z)],.02,'steelrust',8,1,True)
    [m.cyl(.018,.9,(x,y,7.1),mat='steelrust',seg=8) for x in(-1.9,0,1.9) for y in(-1.9,1.9)]; c=1.35; [wall(m,(p[0]*c/1.35,p[1]*c/1.35),(q[0]*c/1.35,q[1]*c/1.35),6.7,9.3,.1,[(.3,w-.3,7.75,8.95)],'z_wallc','z_wallc',step=.6) for p,q in S]
    for a in range(4): m.push((0,0,8.35),(0,0,a*pi/2)); m.box((w-.6,.01,1.2),(0,-1.33,0),'towerlit' if v else 'panedark',b=0); [m.box((.05,.07,1.2),(x,-1.36,0),'iron',b=.003) for x in(-1.02,-.34,.34,1.02)]; m.box((w-.6,.07,.05),(0,-1.36,.15),'iron',b=.003); m.pop()
    m.box((4.0,4.0,.12),(0,0,9.36),'extconcrete',b=.02); m.lathe([(2.86,9.42),(.05,10.5)],4,'roofsheet',(0,0,0),(0,0,pi/4),cap=(0,0)); m.lathe([(2.80,9.47),(1.5,10.02),(.03,10.62)],4,'snowcap',(0,0,0),(0,0,pi/4),cap=(0,0)); m.tube([(0,0,10.4),(0,0,13.2)],.02,'iron',6,1); return m
DEF('towerlit','@flat',1,c='7d7462',emit=.5)
# ------------------------------------------------ truck
DEF('truckgreen','@worn',1,c='565b41',T='E03_UtilityGrey',chip='54402f',wear=.30,rust=.35,rough=.45); DEF('truckbed','@worn',1,c='55523d',T='E07_OldTimber' if 'E07_OldTimber' in open('/home/user/w/src/mat2.py').read() else 'E03_UtilityGrey',chip='4a4035',wear=.45,rough=.75,wood=True); DEF('truckcanvas','@worn',1,c='46442f',T='E03_UtilityGrey',cloth=True,grime=1.,rough=.95); DEF('tyre','@worn',1,c='232221',T='E03_UtilityGrey',chip='4a4640',wear=.25,rough=.85); DEF('lampglass','@flat',1,c='c9cdd0',rough=.08,trans=.6); DEF('cabglass','@flat',1,c='4a5358',rough=.05,met=0.); DEF('rope','@flat',1,c='7d7158',rough=.95)
def sq(t,a,b,e): c,s=math.cos(t),math.sin(t); return a*abs(c)**e*math.copysign(1,c),b*abs(s)**e*math.copysign(1,s)
@prop(3)
def Truck(v):
    """bonneted 4 t truck about 6.7 m, cab toward -Y, wheels on z=0. v0 covered, v1 open flatbed, v2 covered with lacing at the back"""
    m=MB(9400+v); G='truckgreen'; N_2=lambda a,b,s=0:float(nz(a,b,1.,4,s))-.5
    for s in(-1,1): m.box((.08,6.3,.20),(s*.42,.25,.80),'iron',b=.01)
    [m.box((.84,.09,.14),(0,y,.80),'iron',b=.01) for y in(-2.7,-1.4,.2,1.6,3.2)]
    def wheel(x,y,s):
        m.push((x,y,.52),(0,s*pi/2,0)); m.lathe([(.28,-.12),(.40,-.135),(.47,-.115),(.498,-.09),(.502,0),(.498,.09),(.47,.115),(.40,.135),(.28,.12)],64,'tyre',cap=(0,0)); m.lathe([(.285,-.10),(.285,.11),(.262,.115),(.25,.07),(.19,.035),(.10,.05),(.095,.13),(.07,.16),(.001,.165)],40,G,cap=(0,0))
        for k in range(26):
            a=k*2*pi/26
            for q in(-1,1): m.push((.512*math.cos(a+q*.03),.512*math.sin(a+q*.03),q*.058),(0,0,a)); m.box((.034,.060,.105),(0,0,0),'tyre',(q*.45,0,0),b=.006); m.pop(); m.push((.478*math.cos(a),.478*math.sin(a),q*.118),(0,0,a)); m.box((.05,.055,.018),(0,0,0),'tyre',b=.004); m.pop()
            if m.r.random()<.55: m.push((.505*math.cos(a+.12),.505*math.sin(a+.12),m.r.uniform(-.05,.05)),(0,0,a)); m.box((.022,.06,.12),(0,0,0),'snowcap',b=.009); m.pop()
        [m.cyl(.013,.035,(.155*math.cos(k*pi/3),.155*math.sin(k*pi/3),.055),mat='steelrust',seg=6) for k in range(6)]; [m.lathe([(.034,0),(.036,.004)],14,'black',(.215*math.cos(k*pi/4),.215*math.sin(k*pi/4),.052),cap=(0,1)) for k in range(8)]; m.pop()
    for y,du in((-2.25,0),(1.95,1)):
        m.cyl(.065,1.75,(0,y,.52),(0,pi/2,0),'iron'); [wheel(s*(.93-d),y,s) for s in(-1,1) for d in((0,.30) if du else (0,))]; [m.box((.07,1.1,.018),(s*.50,y,.66-.018*k),'iron',b=.004) for s in(-1,1) for k in range(5)]
    m.lathe([(.05,-.2),(.17,-.13),(.21,0),(.17,.13),(.05,.2)],24,'iron',(0,1.95,.52),(0,pi/2,0)); m.tube([(0,-.9,.8),(0,1.8,.55)],.04,'iron',12)
    # bonnet: rounded sections that swell toward the cab
    B=[(-3.02,.47,.98,1.40),(-2.96,.53,.95,1.47),(-2.7,.565,.95,1.52),(-2.2,.61,.95,1.58),(-1.7,.67,.95,1.63),(-1.45,.72,.95,1.66)]
    def bon(u,q): t=u*(len(B)-1); i=min(len(B)-2,int(t)); w=t-i; y,a,z0,z1=[B[i][k]*(1-w)+B[i+1][k]*w for k in range(4)]; x,z=sq(pi*q,a,z1-z0,.30); return (x,y,z0+z)
    m.grid(lambda u,q:bon(u,q),40,44,G); m.grid(lambda u,q:(lambda p:(p[0]*q,p[1]-.012*(1-q),1.0+(p[2]-1.0)*q))(bon(0,u)),30,6,G); m.box((.012,1.5,.010),(0,-2.25,1.665),G,(-.055,0,0),b=.003)
    m.box((.98,.03,.74),(0,-3.03,1.07),G,b=.03); m.box((.80,.02,.52),(0,-3.045,1.08),'black',b=.01); [m.box((.040,.035,.54),(-.40+k*.08,-3.055,1.08),G,b=.012) for k in range(11)]; m.box((.92,.045,.07),(0,-3.05,1.385),G,b=.02); m.box((.92,.045,.06),(0,-3.05,.80),G,b=.02)
    for s in(-1,1): [m.box((.012,.62,.016),(s*.672,-1.98,1.22+k*.05),G,(0,s*.4,0),b=.003) for k in range(4)]
    for s in(-1,1):   # wings, lamps, steps
        Fp=[(-2.98,.72),(-2.94,.92),(-2.80,1.10),(-2.55,1.20),(-2.25,1.23),(-1.95,1.18),(-1.72,1.04),(-1.58,.84),(-1.42,.66),(-1.1,.60)]
        def fn(u,q,s=s): t=q*(len(Fp)-1); i=min(len(Fp)-2,int(t)); w=t-i; w=w*w*(3-2*w)*.3+w*.7; y,z=[Fp[i][k]*(1-w)+Fp[i+1][k]*w for k in(0,1)]; a=u*1.0; return (s*(.50+.60*min(1,a*1.12)),y,z-.02-.13*max(0,a-.72)**1.5*4.2+.03*math.sin(pi*a))
        m.grid(fn,16,44,G,two=1) if 0 else (m.grid(fn,16,44,G),m.grid(lambda u,q:(lambda p:(p[0]*.992,p[1],p[2]-.014))(fn(u,q)),16,44,G)); m.grid(lambda u,q:(lambda p:(p[0],p[1],p[2]-.012+.05*max(0,N_2(u*5+s*4,q*11,2)+.20)*(1-abs(2*u-1)**4)))(fn(.12+.75*u,.12+.40*q)),30,60,'snowcap')
        m.lathe([(.03,-.18),(.09,-.12),(.128,-.03),(.135,.01),(.122,.016)],36,G,(s*.76,-2.93,1.17),(pi/2,0,0),cap=(1,0)); m.lathe([(.122,.012),(.085,.035),(.001,.045)],36,'lampglass',(s*.76,-2.93,1.17),(pi/2,0,0),cap=(0,0)); m.lathe([(.115,.008),(.03,-.05),(.001,-.055)],24,'steel',(s*.76,-2.93,1.17),(pi/2,0,0),cap=(0,0)); m.box((.34,1.0,.05),(s*.95,-.88,.60),'iron',b=.01); m.box((.03,.05,.3),(s*.80,-.6,.72),'iron')
    # cab with rounded roof and real door gaps
    zs=[(.86,.98,-1.45,-.10),(1.45,.98,-1.45,-.10),(1.62,.97,-1.42,-.10),(2.10,.90,-1.20,-.12),(2.22,.84,-1.10,-.16),(2.29,.66,-.95,-.28),(2.31,.2,-.7,-.5)]
    def cab(u,q): t=q*(len(zs)-1); i=min(len(zs)-2,int(t)); w=t-i; z,a,y0,y1=[zs[i][k]*(1-w)+zs[i+1][k]*w for k in range(4)]; x,y=sq(2*pi*u,a,(y1-y0)/2,.20); return (x,(y0+y1)/2+y,z)
    m.grid(cab,96,36,G); m.grid(lambda u,q:(lambda x,y:(x,y,2.285+.05*max(0,N_2(x*3,y*3,5)+.45)*(1-(2*u-1)**6)*(1-(2*q-1)**6)-.03*(2*u-1)**4-.03*(2*q-1)**4))((2*u-1)*.60,-.60+(2*q-1)*.34),22,16,'snowcap')
    tl=-math.atan2(.22,.48); [(m.box((.74,.018,.36),(sx*.40,-1.322,1.885),'cabglass',(tl,0,0),b=.004),m.box((.79,.012,.41),(sx*.40,-1.315,1.885),'black',(tl,0,0),b=.02),m.tube([(sx*.41-.02,-1.42,1.64),(sx*.41+.10,-1.32,1.90)],.006,'black',6,1)) for sx in(-1,1)]; m.box((.05,.03,.52),(0,-1.34,1.86),G,(tl,0,0),b=.006)
    for s in(-1,1):
        tx=-math.atan2(.07,.48)*s; m.box((.012,.58,.36),(s*.943,-.68,1.89),'cabglass',(0,tx,0),b=.004); m.box((.008,.65,.42),(s*.938,-.68,1.89),'black',(0,tx,0),b=.02); m.tube([(s*.985,-1.14,.92),(s*.985,-1.14,1.60),(s*.93,-1.05,2.09),(s*.93,-.30,2.09),(s*.985,-.28,1.60),(s*.985,-.28,.92),(s*.985,-1.14,.92)],.0045,'black',6,1); m.box((.02,.13,.022),(s*1.0,-.38,1.42),'steel',b=.005); [m.cyl(.013,.1,(s*.988,-1.17,z),mat=G) for z in(1.05,1.5)]; m.tube([(s*.95,-1.22,1.62),(s*1.12,-1.32,1.72),(s*1.14,-1.32,1.86)],.009,'iron',8,3); m.lathe([(.001,-.012),(.085,-.010),(.09,0),(.082,.008)],24,'iron',(s*1.15,-1.30,1.90),(pi/2,0,0)); m.lathe([(.080,.006),(.001,.008)],24,'steel',(s*1.15,-1.30,1.90),(pi/2,0,0),cap=(0,0))
    m.box((2.16,.10,.26),(0,-3.28,.80),'bumperrust',b=.018); m.grid(lambda u,q:((2*u-1)*1.04,-3.28+(q-.5)*.09,.93+.022*max(0,N_2(u*14,q,7)+.4)),70,4,'snowcap'); [m.box((.07,.34,.12),(s*.42,-3.10,.80),'iron',b=.01) for s in(-1,1)]; [m.tube([(s*.42,-3.30,.94),(s*.42,-3.38,.97),(s*.42,-3.42,1.03),(s*.42,-3.38,1.08),(s*.42,-3.33,1.05)],.017,'steelrust',10,4) for s in(-1,1)]
    # timber body
    y0,y1,X=.02,3.55,1.13; zb=1.13; [m.plank(y1-y0,.172,.035,(-X+.09+k*.1735,(y0+y1)/2,zb),(0,0,pi/2),'truckbed') for k in range(13)]; [m.box((2.2,.08,.12),(0,y,zb-.08),'iron',b=.008) for y in np.linspace(.2,3.3,6)]; hb=3 if v!=1 else 3
    for s in(-1,1):
        for k in range(hb): m.plank(y1-y0,.175,.03,(s*X,(y0+y1)/2,zb+.13+k*.19),(pi/2,0,pi/2),'truckbed'); 
        for y in np.linspace(.1,3.45,6): m.box((.035,.06,.62),(s*(X+.03),y,zb+.28),'steelrust',b=.004); [m.rivet((s*(X+.05),y,zb+.13+k*.19),.009,'x','steelrust',s) for k in range(3)]
    for y,sg in((y0,-1),(y1,1)):
        [m.plank(2*X,.175,.03,(0,y,zb+.13+k*.19),(pi/2,0,0),'truckbed') for k in range(3)]; [m.box((.06,.035,.62),(x,y+sg*.03,zb+.28),'steelrust',b=.004) for x in(-1.05,-.4,.4,1.05)]
    if v==1: [m.grid(lambda u,q,s=s:(s*X+(q-.5)*.05,y0+u*(y1-y0),zb+.60+.02*max(0,N_2(u*20,s,9)+.4)),70,3,'snowcap') for s in(-1,1)]; m.tube([(1.15,.25,zb+.6),(1.19,.30,zb+.35),(1.17,.42,zb+.15),(1.19,.5,zb+.42),(1.14,.55,zb+.62)],.016,'rope',10,5); m.tube([(1.15,.32,zb+.6),(1.20,.38,zb+.28),(1.18,.55,zb+.2),(1.15,.62,zb+.6)],.016,'rope',10,5)
    else:
        def tarp(u,w):
            t=pi*(1-u); c,s_=math.cos(t),math.sin(t); k=abs(c)**.34*math.copysign(1,c); e=1-abs(math.sin(w*pi*4))**.6; zt=1.30*max(0,s_)**.42; y=y0-.04+w*(y1-y0+.10); f=.030*N_2(w*9,u*14,3)*2+.014*math.sin(w*70+4*N_2(w*5,u*3))*(1-s_)**.5; return (X*1.03*k+f*(1 if c>0 else -1)*abs(c),y,zb+.56+zt-.05*(1-e)*s_+.03*N_2(w*6,u*9,4))
        m.grid(tarp,90,120,'truckcanvas'); m.grid(lambda u,w:(lambda p:(p[0]*.985,p[1],p[2]-.02))(tarp(u,w)),40,40,'truckcanvas'); m.grid(lambda u,w:(lambda p:(p[0],p[1],p[2]+.004+.030*max(0,N_2(u*8,w*10,6)+.18)))(tarp(.34+.32*u,.02+.96*w)),40,90,'snowcap')
        for yy,sg in((y1+.05,1),(y0-.04,-1)): m.grid(lambda u,q:(lambda p:(p[0]*(.99),yy+sg*(.018*N_2(p[0]*5,q*5,8)*2+.012*math.sin(p[0]*26)),zb+.50+(p[2]-zb-.50)*q))(tarp(u,1 if sg>0 else 0)),70,24,'truckcanvas')
        for s in(-1,1):
            P_=[]; 
            for i in range(29): P_.append((s*(X+.055),y0+.1+i*.12,zb+(.72 if i%2 else .50))); 
            m.tube(P_,.007,'rope',6,1)
        P_=[((-1+2*i/16)*1.06,y1+.075,zb+(.74 if i%2 else .54)) for i in range(17)]; m.tube(P_,.007,'rope',6,1); [m.tube([(s*1.10,y1+.08,zb+.5),(s*1.06,y1+.09,zb+1.0),(s*1.09,y1+.07,zb+1.5)],.009,'rope',6,3) for s in(-1,1)]
    for s in(-1,1): m.grid(lambda u,q,s=s:(s*(.62+.50*q),1.95+.74*math.cos(pi*(.12+.80*u)),.60+.56*math.sin(pi*(.12+.80*u))),26,3,'iron'); m.box((.5,.012,.5),(s*.87,2.72,.62),'tyre',b=.003)
    m.lathe([(.23,-.55),(.24,-.53),(.24,.53),(.23,.55)],28,G,(-.80,.62,.80),(pi/2,0,0)); m.box((.34,.6,.36),(.82,.55,.80),'iron',b=.02); m.tube([(.3,-1.6,.62),(.35,.2,.52),(.55,2.4,.50),(.62,3.75,.55)],.045,'steelrust',14)
    for s in(-1,1): m.box((.20,.05,.10),(s*.92,3.62,.98),'iron',b=.008); m.box((.17,.02,.07),(s*.92,3.652,.98),'taillight',b=.004)
    [m.cyl(.014,.62,(-.70+s*.18,3.70,.72),mat='steelrust') for s in(-1,1)]; [m.cyl(.014,.36,(-.70,3.70,z),(0,pi/2,0),'steelrust') for z in(.45,.65,.85)]; m.box((.52,.012,.12),(.35,3.64,1.0),'iron',b=.002); return m
DEF('bumperrust','@worn',1,c='4a4a42',T='E03_UtilityGrey',chip='5e3f2a',wear=.6,rust=.9,rough=.6); DEF('taillight','@flat',1,c='5a1a14',rough=.2)
