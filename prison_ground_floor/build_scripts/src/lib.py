import bpy, math, random, numpy as np, os
from mathutils import Matrix, Vector, Euler
TEX='/home/user/w/out/textures/'
pi=math.pi
# ---------------------------------------------------------------- materials : name -> (texture set, metres per tile, options)
M={ 'cellwallA':('PlasterDado_A',4,{}),'cellwallB':('PlasterDado_B',4,{}),'hallwall':('PlasterDado_C',4,{}),'adminwall':('PlasterDado_D',4,{}),
 'block':('PaintedBlock',2.4,{}),'tilewall':('WallTile',2.4,{}),'ceiling':('CeilingPlaster',4,{}),'floor':('ConcreteFloor',2,dict(floor=1,gain=1.22)),'floordry':('ConcreteFloor',2,dict(floor=.35,gain=1.2)),
 'conc':('ConcreteFloor',2,{}),'patch':('ConcreteFloor',2,dict(gain=1.55)),'extconc':('ExteriorConcrete',4,{}),'floortile':('WallTile',2.4,dict(gain=.62,floor=.8)),
 'snow':('Snow',4,dict(sss=.15)),'mud':('YardMud',4,dict(floor2=1)),'rustpaint':('RustedPaint',1,{}),'doorsteel':('CellDoorSteel',2,{}),
 'planks':('WeatheredPlanks',1.2,dict(var=.25)),'wood':('VarnishedWood',1.2,dict(var=.2)),'iron':('RustedIron',.8,{}),'ironL':('RustedIron',3.2,{}),'steel':('WornSteel',.8,{}),'soot':('CastIronSoot',.8,{}),
 'green':('PaintedGreenSteel',1,{}),'pipe':('PaintedPipe',.8,{}),'galv':('Galvanised',.6,{}),'enamelw':('EnamelWhite',.4,{}),'enamelL':('EnamelWhite',.8,{}),'enamelb':('EnamelBlue',.4,{}),
 'brass':('AgedBrass',.3,{}),'burlap':('Burlap',1,{}),'quilt':('QuiltedBlanket',1,{}),'mat':('SleepingMat',1,{}),'wool':('GreyWool',1,{}),'cotton':('PrisonCotton',1,dict(var=.2)),
 'linen':('StainedLinen',1,{}),'rag':('PipeRagWrap',1,{}),'paper':('AgedPaper',.5,dict(var=.2)),'bakelite':('Bakelite',.3,{}),'rubber':('BlackRubber',.4,{}),'leather':('WornLeather',.4,{}),
 'coal':('Coal',.6,{}),'porcelain':('StainedPorcelain',.6,{}),'canvas':('OliveCanvas',1,{}),'card':('Cardboard',.6,dict(var=.2)),'red':('RedBanner',1,{}),'roof':('CorrugatedRust',3,{}),
 'straw':('Straw',.6,dict(var=.35)),'frost':('FrostGlass',.8,dict(frost=1)),
 'glass':(None,1,dict(glass=1)),'water':(None,1,dict(water=1)),'ice':(None,1,dict(ice=1)),
 'bulb':(None,1,dict(emit=(1.0,.62,.28),e=55)),'bulboff':(None,1,dict(glass=1)),'tube':(None,1,dict(emit=(.80,.95,1.0),e=14)),'tubedim':(None,1,dict(emit=(.85,.8,.6),e=1.2)),'ember':(None,1,dict(emit=(1,.22,.04),e=9)),'red_led':(None,1,dict(emit=(1,.05,.02),e=6)),
 'sootdecal':(None,1,dict(soot=1)),'black':(None,1,dict(flat=(.012,.011,.010),r=.6)),'food':(None,1,dict(flat=(.23,.15,.07),r=.35)),'cabbage':(None,1,dict(flat=(.16,.22,.07),r=.5)),'signs':(None,1,dict(atlas='T_SignsAtlas_BaseColor.jpg')),'paint_dark':(None,1,dict(dec=(.025,.025,.03))),'paint_white':(None,1,dict(dec=(.55,.53,.46))),'paint_red':(None,1,dict(dec=(.22,.03,.02))),'scratch':(None,1,dict(dec=(.05,.045,.035))),'white':(None,1,dict(flat=(.62,.6,.54),r=.6)),'blood':(None,1,dict(stain=1))}
def img(f,nc):
    k=os.path.basename(f)
    i=bpy.data.images.get(k) or bpy.data.images.load(f,check_existing=True)
    i.name=k
    if nc: i.colorspace_settings.name='Non-Color'
    return i
def material(n):
    name='M_'+n; m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; N=nt.nodes; L=nt.links; N.clear()
    out=N.new('ShaderNodeOutputMaterial'); out.location=(900,0); b=N.new('ShaderNodeBsdfPrincipled'); b.location=(550,0); L.new(b.outputs[0],out.inputs[0])
    def nd(t,x,y,**k):
        q=N.new(t); q.location=(x,y)
        for a,v in k.items(): setattr(q,a,v)
        return q
    def math_(op,a,c,x=0,y=0,clamp=False):
        q=nd('ShaderNodeMath',x,y,operation=op,use_clamp=clamp)
        for i,v in enumerate((a,c)):
            if hasattr(v,'node'): L.new(v,q.inputs[i])
            elif v is not None: q.inputs[i].default_value=v
        return q.outputs[0]
    def mix(f,a,c,x=0,y=0,mode='MIX'):
        q=nd('ShaderNodeMix',x,y,data_type='RGBA',blend_type=mode)
        for s,v in((q.inputs[0],f),(q.inputs[6],a),(q.inputs[7],c)):
            if hasattr(v,'node'): L.new(v,s)
            else: s.default_value=v
        return q.outputs[2]
    T,scale,o=M[n]; I=b.inputs
    if T is None:
        if 'emit' in o: I['Base Color'].default_value=(*o['emit'],1); I['Emission Color'].default_value=(*o['emit'],1); I['Emission Strength'].default_value=o['e']; I['Roughness'].default_value=.3
        elif 'glass' in o: I['Base Color'].default_value=(.8,.84,.82,1); I['Transmission Weight'].default_value=1; I['Roughness'].default_value=.12; I['IOR'].default_value=1.45
        elif 'water' in o: I['Base Color'].default_value=(.10,.085,.06,1); I['Transmission Weight'].default_value=.55; I['Roughness'].default_value=.02; I['IOR'].default_value=1.33
        elif 'ice' in o: I['Base Color'].default_value=(.75,.83,.86,1); I['Transmission Weight'].default_value=.7; I['Roughness'].default_value=.22; I['IOR'].default_value=1.31
        elif 'atlas' in o or 'dec' in o:
            q=nd('ShaderNodeTexImage',100,0); I['Roughness'].default_value=.72
            if 'atlas' in o: q.image=img(TEX+o['atlas'],0); L.new(q.outputs[0],I['Base Color'])
            else: q.image=img(TEX+'T_DecalAtlas_Opacity.png',1); I['Base Color'].default_value=(*o['dec'],1); L.new(math_('MULTIPLY',q.outputs[0],.88,350,-200),I['Alpha'])
        elif 'soot' in o or 'stain' in o:
            tc=nd('ShaderNodeTexCoord',-900,0); g=nd('ShaderNodeTexGradient',-500,0,gradient_type='SPHERICAL'); mp=nd('ShaderNodeMapping',-700,0); nz=nd('ShaderNodeTexNoise',-700,-250); nz.inputs['Scale'].default_value=5
            mp.inputs['Location'].default_value=(-1,-1,0); mp.inputs['Scale'].default_value=(2,2,1); L.new(tc.outputs['UV'],mp.inputs[0]); L.new(tc.outputs['UV'],nz.inputs['Vector']); L.new(mp.outputs[0],g.inputs[0])
            a=math_('MULTIPLY',g.outputs[1],math_('ADD',nz.outputs[0],.25,-400,-250),-300,0); a=math_('MULTIPLY',a,2.2 if 'soot' in o else 3.,-100,0,True); I['Base Color'].default_value=(.012,.010,.008,1) if 'soot' in o else (.07,.022,.012,1); I['Roughness'].default_value=.95 if 'soot' in o else .5; L.new(a,I['Alpha'])
        else: I['Base Color'].default_value=(*o['flat'],1); I['Roughness'].default_value=o['r']
        return m
    uv=nd('ShaderNodeUVMap',-1500,0); vec=uv.outputs[0]
    def tx(ch,nc,y,v=None):
        q=nd('ShaderNodeTexImage',-1150,y); q.image=img(TEX+f'T_{T}_{ch}.jpg',nc); L.new(v or vec,q.inputs[0]); return q.outputs[0]
    c=tx('BaseColor',0,300); r=tx('Roughness',1,0); nm=tx('Normal',1,-300); a=tx('AO',1,600)
    fl=o.get('floor') or o.get('floor2')
    geo=nd('ShaderNodeNewGeometry',-1500,-800); pos=geo.outputs['Position']
    def noise(s,d,x,y,rough=.55):
        q=nd('ShaderNodeTexNoise',x,y); q.inputs['Scale'].default_value=s; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=rough; L.new(pos,q.inputs['Vector']); return q.outputs[0]
    def ramp(v,lo,hi,x,y): 
        q=nd('ShaderNodeMapRange',x,y,interpolation_type='SMOOTHSTEP'); L.new(v,q.inputs[0]); q.inputs[1].default_value=lo; q.inputs[2].default_value=hi; return q.outputs[0]
    if (fl and n!='floortile') or n in('snow','extconc','conc'):  # second rotated sample hides tiling on large surfaces
        mp=nd('ShaderNodeMapping',-1330,900); mp.inputs['Rotation'].default_value=(0,0,.0 if n=='extconc' else 1.1); mp.inputs['Scale'].default_value=(.73,1 if n=='extconc' else .73,1); mp.inputs['Location'].default_value=(.37,0 if n=='extconc' else .21,0); L.new(vec,mp.inputs[0]); v2=mp.outputs[0]
        k=ramp(noise(.45,3,-1150,-1000),.44,.56,-950,-1000); c=mix(k,c,tx('BaseColor',0,1200,v2),-800,900); r=mix(k,r,tx('Roughness',1,1500,v2),-800,1100); nm=mix(k,nm,tx('Normal',1,1800,v2),-800,1300)
    c=mix(.75,c,a,-650,300,'MULTIPLY')
    # large scale grime and per-object tone
    g=ramp(noise(.8,4,-1150,-1250),.25,.8,-950,-1250); oi=nd('ShaderNodeObjectInfo',-950,-1450); v=o.get('var',.10)
    hs=nd('ShaderNodeHueSaturation',-420,300); L.new(c,hs.inputs['Color']); val=math_('MULTIPLY',g,.30,-700,-1250); val=math_('ADD',val,(.80-v/2)*o.get('gain',1),-560,-1250); q=math_('MULTIPLY',oi.outputs['Random'],v,-700,-1450); val=math_('ADD',val,q,-480,-1300); L.new(val,hs.inputs['Value']); hs.inputs['Saturation'].default_value=.92; c=hs.outputs[0]
    ns=nd('ShaderNodeNormalMap',200,-300); L.new(nm,ns.inputs['Color'])
    if fl:
        f=fl; h=nd('ShaderNodeTexImage',-1150,-600); h.image=img(TEX+f'T_{T}_Height.png',1); L.new(vec,h.inputs[0])
        p=noise(.42,5,-1150,-1650,.5); p=math_('SUBTRACT',p,math_('MULTIPLY',h.outputs[0],.10,-950,-1650),-800,-1650)
        lo=.60-.09*f; damp=ramp(p,lo-.10,lo,-600,-1650); pud=ramp(p,lo+.012,lo+.03,-600,-1850)
        c=mix(damp,c,mix(1.,c,(.66,.63,.58,1),-300,600,'MULTIPLY'),-150,400); r=mix(damp,r,(.42,)*3+(1,),-150,0); r=mix(pud,r,(.035,)*3+(1,),20,0); c=mix(pud,c,mix(1.,c,(.42,.38,.32,1),-300,800,'MULTIPLY'),20,400)
        L.new(math_('SUBTRACT',1.,math_('MULTIPLY',pud,.96,20,-500),100,-500),ns.inputs['Strength'])
    L.new(c,I['Base Color']); L.new(r,I['Roughness']); L.new(ns.outputs[0],I['Normal'])
    if os.path.exists(TEX+f'T_{T}_Metallic.jpg'): L.new(tx('Metallic',1,-900),I['Metallic'])
    if n in('burlap','quilt','mat','wool','cotton','linen','rag','canvas','red'): I['Sheen Weight'].default_value=.12
    if 'sss' in o: I['Subsurface Weight'].default_value=o['sss']; I['Subsurface Radius'].default_value=(.05,.07,.09); I['Subsurface Scale'].default_value=.3
    if 'frost' in o: I['Transmission Weight'].default_value=.55; I['IOR'].default_value=1.2
    if n=='straw': I['Transmission Weight'].default_value=0
    d=nd('ShaderNodeDisplacement',550,-650,label='Optional true displacement: link to Material Output'); hh=nd('ShaderNodeTexImage',250,-650); hh.image=img(TEX+f'T_{T}_Height.png',1); L.new(vec,hh.inputs[0]); L.new(hh.outputs[0],d.inputs['Height']); d.inputs['Scale'].default_value=.035 if 'Dado' in T else .008; d.inputs['Midlevel'].default_value=.857 if 'Dado' in T else .6
    return m
# ---------------------------------------------------------------- geometry
def TR(p=(0,0,0),r=(0,0,0),s=None):
    m=Matrix.Translation(p)@Euler(r).to_matrix().to_4x4()
    return m@Matrix.Diagonal((*((s,)*3 if not hasattr(s,'__len__') else s),1)) if s else m
_h={}
def hsample(T,u,v):
    """height in metres sampled from the generated dado / floor maps"""
    if T not in _h:
        import cv2; a=cv2.imread(TEX+f'T_{T}_Height.png',-1).astype(np.float32)/65535; a=cv2.GaussianBlur(a,(0,0),2.2); _h[T]=a
    a=_h[T]; n=a.shape[0]; x=(np.asarray(u)%1)*n; y=(1-np.asarray(v)%1)*n
    return a[y.astype(int)%n,x.astype(int)%n]
class MB:
    def __init__(s,seed=0): s.v=[];s.f=[];s.m=[];s.uv=[];s.mats=[];s.T=Matrix();s.r=random.Random(seed);s.st=[];s.n=0
    def push(s,*a,**k): s.st.append(s.T.copy()); s.T=s.T@(a[0] if isinstance(a[0],Matrix) else TR(*a,**k)); return s
    def pop(s): s.T=s.st.pop()
    def mi(s,m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def raw(s,V,F,mat,uv=None,T=None,off=None):
        """V local verts, F faces, uv per-vertex list or None for box projection"""
        T=s.T@T if T is not None else s.T; sc=M[mat][1]; k=s.n; k0=s.mi(mat)
        A=np.asarray(V,np.float64).reshape(-1,3); W=A@np.array(T.to_3x3()).T+np.array(T.translation); s.v.append(W); s.n+=len(A)
        if off is None: off=(s.r.random(),s.r.random())
        flip=T.to_3x3().determinant()<0
        for f in F:
            if uv is None:
                p=A[list(f)]; q=p-p[0]; nn=np.zeros(3)
                for i in range(1,len(f)-1): nn+=np.cross(q[i],q[i+1])
                ax=int(np.argmax(np.abs(nn))); a,b=((1,2),(0,2),(0,1))[ax]; U=[(x[a]/sc+off[0],x[b]/sc+off[1]) for x in p]
            else: U=[uv[i] for i in f]
            f=[i+k for i in f]
            if flip: f=f[::-1];U=U[::-1]
            s.f.append(f); s.uv.extend(U); s.m.append(k0)
    def box(s,d,c=(0,0,0),mat='iron',r=(0,0,0),b=.003,off=None):
        x,y,z=[q/2 for q in d]; b=min(b,x*.45,y*.45,z*.45); T=TR(c,r)
        if b<=0: V=[(i*x,j*y,k*z) for i in(-1,1) for j in(-1,1) for k in(-1,1)]; s.raw(V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat,T=T,off=off); return
        V=[];I={}
        for i in(-1,1):
            for j in(-1,1):
                for k in(-1,1):
                    for a,p in enumerate(((i*x,j*(y-b),k*(z-b)),(i*(x-b),j*y,k*(z-b)),(i*(x-b),j*(y-b),k*z))): I[i,j,k,a]=len(V); V.append(p)
        F=[]
        for i in(-1,1):
            q=[I[i,-1,-1,0],I[i,1,-1,0],I[i,1,1,0],I[i,-1,1,0]]; F.append(q if i>0 else q[::-1])
            q=[I[-1,i,-1,1],I[1,i,-1,1],I[1,i,1,1],I[-1,i,1,1]]; F.append(q[::-1] if i>0 else q)
            q=[I[-1,-1,i,2],I[1,-1,i,2],I[1,1,i,2],I[-1,1,i,2]]; F.append(q if i>0 else q[::-1])
            for j in(-1,1):
                q=[I[i,j,-1,0],I[i,j,1,0],I[i,j,1,1],I[i,j,-1,1]]; F.append(q if i*j<0 else q[::-1]); F[-1]=F[-1][::-1]
                q=[I[i,-1,j,0],I[i,1,j,0],I[i,1,j,2],I[i,-1,j,2]]; F.append(q if i*j<0 else q[::-1])
                q=[I[-1,i,j,1],I[1,i,j,1],I[1,i,j,2],I[-1,i,j,2]]; F.append(q if i*j>0 else q[::-1])
                for k in(-1,1):
                    q=[I[i,j,k,0],I[i,j,k,1],I[i,j,k,2]]; F.append(q if i*j*k>0 else q[::-1])
        for t in range(6,len(F)):   # guarantee outward orientation of bevel faces
            p=[Vector(V[a]) for a in F[t]]; 
            if (p[1]-p[0]).cross(p[2]-p[0]).dot(sum(p,Vector()))<0: F[t]=F[t][::-1]
        s.raw(V,F,mat,T=T,off=off)
    def plank(s,l,w,t,c=(0,0,0),r=(0,0,0),mat='planks',warp=.002,seg=8,b=.0025,axis=0):
        """board along local X with worn, slightly warped geometry. UV picks one board of the photo texture"""
        row=s.r.randrange(10); u0=s.r.random(); V=[];U=[];F=[]; wv=s.r.uniform(-1,1)*warp; tw=s.r.uniform(-1,1)*warp*2/w; nn=8
        pr=[(-w/2+b,-t/2),(w/2-b,-t/2),(w/2,-t/2+b),(w/2,t/2-b),(w/2-b,t/2),(-w/2+b,t/2),(-w/2,t/2-b),(-w/2,-t/2+b)]
        for i in range(seg+1):
            x=(i/seg-.5)*l; q=(i/seg-.5)*2; jx=0 if 0<i<seg else s.r.uniform(-.002,.002)
            for j_,(y,z) in enumerate(pr):
                yy=y+(s.r.uniform(-.0009,.0009)); zz=z+wv*q*q*2+tw*q*y+s.r.uniform(-.0004,.0004); V.append((x+jx+(s.r.uniform(-.0015,.0015) if i in(0,seg) else 0),yy,zz)); U.append(((x/1.2)+u0,(row+.07+.86*(lambda q:q if q<=1 else 2-q)(((y+w/2) if j_<2 else w+(z+t/2) if j_<4 else w+t+(w/2-y) if j_<6 else 2*w+t+(t/2-z))/(w+t)))/10))
        for i in range(seg):
            for j in range(8): a=i*8+j; e=i*8+(j+1)%8; F.append((a,e,e+8,a+8)[::-1])
        F.append(tuple(range(8))); F.append(tuple(range(seg*8,seg*8+8))[::-1]); T=TR(c,r)
        F=[f[::-1] for f in F]
        s.raw(V,F,mat,uv=U,T=T)
    def lathe(s,P,seg=24,mat='iron',c=(0,0,0),r=(0,0,0),cap=(1,1),dent=0,T=None):
        """profile P=[(r,z)...] bottom to top"""
        V=[];F=[];U=[];sc=M[mat][1]; R=max(p[0] for p in P); acc=0; o=(s.r.random(),s.r.random()); ph=s.r.random()*6
        L=[0]; 
        for i in range(1,len(P)): L.append(L[-1]+math.dist(P[i],P[i-1]))
        for i,(rr,z) in enumerate(P):
            for j in range(seg+1):
                a=2*pi*j/seg; q=rr*(1+dent*(math.sin(3*a+ph+z*9)+.6*math.sin(5*a+2*ph-z*14))); V.append((q*math.cos(a),q*math.sin(a),z)); U.append((j/seg*max(1,round(2*pi*R/sc)) *(1 if 2*pi*R>sc*.7 else 2*pi*R/sc)+o[0],L[i]/sc+o[1]))
        w=seg+1
        for i in range(len(P)-1):
            for j in range(seg): F.append((i*w+j,i*w+j+1,(i+1)*w+j+1,(i+1)*w+j))
        T2=T if T is not None else TR(c,r); s.raw(V,F,mat,uv=U,T=T2)
        for e,(i,on) in enumerate(((0,cap[0]),(len(P)-1,cap[1]))):
            if on and P[i][0]>1e-4:
                q=[(P[i][0]*math.cos(2*pi*j/seg),P[i][0]*math.sin(2*pi*j/seg),P[i][1]) for j in range(seg)]; s.raw(q,[tuple(range(seg)) if e else tuple(range(seg))[::-1]],mat,T=T2)
    def cyl(s,r,h,c=(0,0,0),rot=(0,0,0),mat='iron',seg=20,b=.002,r2=None,**k):
        r2=r if r2 is None else r2; b=min(b,h*.3,r*.5,r2*.9+1e-5); s.lathe([(r-b,-h/2),(r,-h/2+b),(r2,h/2-b),(r2-b,h/2)],seg,mat,c,rot,**k)
    def rod(s,a,b,r,mat='iron',seg=8): 
        a=Vector(a);b=Vector(b); d=b-a; q=d.to_track_quat('Z','Y').to_matrix().to_4x4(); s.lathe([(r,0),(r,d.length)],seg,mat,T=Matrix.Translation(a)@q)
    def tube(s,P,r,mat='iron',seg=10,sub=4,closed=False,cap=True):
        """smooth tube through points"""
        P=[Vector(p) for p in P]
        if sub>1:
            Q=[];n=len(P); g=lambda i:P[i%n] if closed else P[max(0,min(n-1,i))]
            for i in range(n if closed else n-1):
                p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2)
                for t in range(sub): t/=sub; Q.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
            if not closed: Q.append(P[-1])
            P=Q
        n=len(P); V=[];U=[];F=[]; sc=M[mat][1]; L=0; o=s.r.random(); up=None
        for i,p in enumerate(P):
            t=(P[(i+1)%n]-P[i-1]) if closed else (P[min(i+1,n-1)]-P[max(i-1,0)]); t=t.normalized() if t.length>1e-9 else Vector((0,0,1))
            if up is None: up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)); up=up.normalized() if up.length>1e-6 else t.orthogonal().normalized(); bi=t.cross(up); rr=r(i/(n-1)) if callable(r) else r
            if i: L+=(p-P[i-1]).length
            for j in range(seg+1): a=2*pi*j/seg; V.append(p+(up*math.cos(a)+bi*math.sin(a))*rr); U.append((j/seg*max(2*pi*rr/sc,.05)+o,L/sc))
        w=seg+1
        for i in range(n if closed else n-1):
            k=((i+1)%n)
            for j in range(seg): F.append((i*w+j,i*w+j+1,k*w+j+1,k*w+j))
        if cap and not closed: F.append(tuple(range(seg))[::-1]); F.append(tuple(range((n-1)*w,(n-1)*w+seg)))
        s.raw(V,F,mat,uv=U)
    def grid(s,fn,nu,nv,mat,uv=None,two=0,T=None):
        """fn(u,v)->xyz for u,v in 0..1 ; two=thickness adds a back side"""
        V=[];U=[];F=[]; sc=M[mat][1]
        for j in range(nv+1):
            for i in range(nu+1): p=fn(i/nu,j/nv); V.append(p); U.append(uv(i/nu,j/nv,p) if uv else (p[0]/sc,p[1]/sc))
        w=nu+1
        for j in range(nv):
            for i in range(nu): F.append((j*w+i,j*w+i+1,(j+1)*w+i+1,(j+1)*w+i))
        s.raw(V,F,mat,uv=U,T=T)
        if two: V2=[(p[0],p[1],p[2]-two) for p in V]; s.raw(V2,[f[::-1] for f in F],mat,uv=U,T=T); 
    def rivet(s,c,r=.009,ax='y',mat='iron',sg=1):
        R={'z':(0,0,0),'y':(-sg*pi/2,0,0),'x':(0,sg*pi/2,0)}[ax]; s.lathe([(r,0),(r*.9,r*.35),(r*.5,r*.6),(r*.08,r*.68)],8,mat,c,R,cap=(0,1))
    def quad(s,P,mat,uv=((0,0),(1,0),(1,1),(0,1))): s.raw(P,[(0,1,2,3)],mat,uv=uv)
    def mesh(s,name,smooth=38):
        me=bpy.data.meshes.new(name); V=np.concatenate(s.v) if s.v else np.zeros((0,3)); ln=np.array([len(f) for f in s.f],np.int32); li=np.concatenate([np.asarray(f,np.int32) for f in s.f])
        me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).ravel()); me.loops.add(len(li)); me.loops.foreach_set('vertex_index',li); me.polygons.add(len(ln)); me.polygons.foreach_set('loop_start',np.concatenate([[0],np.cumsum(ln)[:-1]]).astype(np.int32)); me.polygons.foreach_set('material_index',np.array(s.m,np.int32))
        u=me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv',np.array(s.uv,np.float32).ravel())
        for m in s.mats: me.materials.append(material(m))
        me.update(calc_edges=True); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.set_sharp_from_angle(angle=math.radians(smooth)); me.update()
        return me
def coll(name,parent=None):
    c=bpy.data.collections.get(name)
    if not c: c=bpy.data.collections.new(name); (parent or bpy.context.scene.collection).children.link(c)
    return c
def put(me,p=(0,0,0),r=(0,0,0),c=None,name=None,s=None):
    if isinstance(r,(int,float)): r=(0,0,r)
    o=bpy.data.objects.new(name or me.name,me); o.location=p; o.rotation_euler=r
    if s: o.scale=(s,)*3 if isinstance(s,(int,float)) else s
    (c or bpy.context.scene.collection).objects.link(o); return o
def light(p,kind='POINT',e=60,col=(1,.72,.42),r=.03,c=None,name='L',**k):
    key=(kind,e,col,r,tuple(k.items())); n=f'L_{kind}_{abs(hash(key))%99999}'; l=bpy.data.lights.get(n)
    if not l:
        l=bpy.data.lights.new(n,kind); l.energy=e; l.color=col
        if kind in('POINT','SPOT'): l.shadow_soft_size=r
        for a,b in k.items(): setattr(l,a,b)
    o=bpy.data.objects.new(name,l); o.location=p; (c or bpy.context.scene.collection).objects.link(o); return o
# ---------------------------------------------------------------- walls
def wall(mb,p0,p1,z0,z1,t,op=(),ml='hallwall',mr=None,disp=0,step=.45,ext=(0,0),uo=None,cap=True,jit=.005):
    """wall centred on p0->p1. left side gets ml, right side mr. op=[(s0,s1,zb,zt)] along the wall. disp=1 displaces faces with the height maps"""
    p0=Vector((*p0,0));p1=Vector((*p1,0)); d=(p1-p0); Ln=d.length; d/=Ln; nrm=Vector((-d.y,d.x,0)); mr=mr or ml; a0,a1=-ext[0],Ln+ext[1]
    st=.03 if disp else step
    def cuts(lo,hi,ks):
        ks=sorted({round(k,4) for k in ks if lo<k<hi}|{lo,hi}); o=[]
        for a,b in zip(ks,ks[1:]): n=max(1,math.ceil((b-a)/st-.01)); o+= [a+(b-a)*i/n for i in range(n)]
        return np.array(o+[hi])
    xs=cuts(a0,a1,[q for o in op for q in o[:2]]); zs=cuts(z0,z1,[q for o in op for q in o[2:]]); nx,nz=len(xs),len(zs)
    keep=np.ones((nz-1,nx-1),bool); cx=(xs[1:]+xs[:-1])/2; cz=(zs[1:]+zs[:-1])/2
    for o in op: keep&=~((cx[None]>o[0])&(cx[None]<o[1])&(cz[:,None]>o[2])&(cz[:,None]<o[3]))
    X,Z=np.meshgrid(xs,zs); rg=np.random.default_rng(int(abs(p0.x*131+p0.y*71+p1.x*17))%99991)
    for o in op:   # irregular broken arrises
        e=1e-3
        for q in o[:2]: k=(abs(X-q)<e)&(Z>o[2]+e)&(Z<o[3]-e); X=X+k*rg.uniform(-jit,jit,X.shape)*(1 if abs(q-a0)>e and abs(q-a1)>e else 0)
        for q in o[2:]: k=(abs(Z-q)<e)&(X>o[0]+e)&(X<o[1]-e); Z=Z+k*rg.uniform(-jit,jit,Z.shape)*(1 if q>z0+e and q<z1-e else 0)
    idx=np.arange(nx*nz).reshape(nz,nx); u0=rg.random() if uo is None else uo; res=[]
    base=lambda off:np.stack([p0.x+d.x*X+nrm.x*off,p0.y+d.y*X+nrm.y*off,Z],-1).reshape(-1,3)
    fl=[(idx[j,i],idx[j,i+1],idx[j+1,i+1],idx[j+1,i]) for j in range(nz-1) for i in range(nx-1) if keep[j,i]]
    sides=[]
    for sg,mt in((1,ml),(-1,mr)):
        sc=M[mt][1]; U=(X*(-sg)/sc+u0+(.37 if sg<0 else 0)); W=Z/sc; off=t/2*sg
        if disp and 'Dado' in (M[mt][0] or ''):
            h=(hsample(M[mt][0],U,W)*.035-.030).clip(-.024,.004); off=off+sg*h
        A=base(off); sides.append(A); uv=np.stack([U,W],-1).reshape(-1,2).tolist()
        mb.raw(A,[f[::-1] if sg>0 else f for f in fl],mt,uv=uv)
    # reveals, ends and tops
    n=nx*nz; V=np.concatenate(sides); F=[]
    K=np.pad(keep,1)
    for j in range(nz-1):
        for i in range(nx-1):
            if not keep[j,i]: continue
            a,b,c,e=idx[j,i],idx[j,i+1],idx[j+1,i+1],idx[j+1,i]
            for (q,w),nb,bd in(((a,b),K[j,i+1],j==0),((b,c),K[j+1,i+2],i==nx-2),((c,e),K[j+2,i+1],j==nz-2),((e,a),K[j+1,i],i==0)):
                if not nb and (cap or not bd): F.append((q,q+n,w+n,w))
    if F: 
        used=sorted({i for f in F for i in f}); mp={k:i for i,k in enumerate(used)}; mb.raw(V[used],[tuple(mp[i] for i in f)[::-1] for f in F],'conc' if ml in('extconc',) else ('patch' if 0 else ml if 'wall' not in ml else 'conc'))
def poly(mb,P,z,mat,up=True,step=0):
    """flat polygon with world-space uv (tessellated by blender)"""
    from mathutils.geometry import tessellate_polygon
    sc=M[mat][1]; V=[(x,y,z) for x,y in P]; F=[]
    for t in tessellate_polygon([[Vector(v) for v in V]]):
        a,b,c=[Vector(V[i]) for i in t]; k=(b-a).cross(c-a).z>0; F.append(tuple(t) if k==up else tuple(t)[::-1])
    mb.raw(V,F,mat,uv=[(x/sc,y/sc) for x,y in P])
def floorgrid(mb,x0,y0,x1,y1,z,mat,st=.05,disp=.004,up=True,fn=None):
    sc=M[mat][1]; nx=max(1,round((x1-x0)/st)); ny=max(1,round((y1-y0)/st)); X,Y=np.meshgrid(np.linspace(x0,x1,nx+1),np.linspace(y0,y1,ny+1)); U,W=X/sc,Y/sc
    Z=np.full_like(X,z); 
    if disp: h=hsample(M[mat][0],U,W); Z=Z+(h-h.mean())*disp*(1 if up else -1)
    if fn: Z=Z+fn(X,Y)
    ix=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); a=np.stack([ix[:-1,:-1],ix[:-1,1:],ix[1:,1:],ix[1:,:-1]],-1).reshape(-1,4); 
    if not up: a=a[:,::-1]
    mb.raw(np.stack([X,Y,Z],-1).reshape(-1,3),a.tolist(),mat,uv=np.stack([U,W],-1).reshape(-1,2).tolist())
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.unit_settings.system='METRIC'; s.render.engine='CYCLES'; return s

import json
ATL=json.load(open('/home/user/w/atlas.json'))
def atlasquad(m,key,w,T=(0,0,0),r=(0,0,0),mat='signs',h=None):
    """decal / printed sheet in local XZ plane facing -Y, centred"""
    q=ATL['signs' if mat=='signs' else 'decals'][key]; h=h or w/q[4]; m.push(T,r); m.quad([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],mat,((q[0],q[1]),(q[2],q[1]),(q[2],q[3]),(q[0],q[3]))); m.pop(); return h
def atlastext(m,t,hh,T=(0,0,0),r=(0,0,0),mat='paint_dark'):
    w=hh*160/220*.86; m.push(T,r)
    for i,c in enumerate(t): atlasquad(m,'d'+c,hh*160/220,((i-(len(t)-1)/2)*w,0,0),mat=mat)
    m.pop()
