import sys,json,time; sys.path.insert(0,'/home/user/w/src')
from p12 import *
HR=3.1; WARM=(1,.70,.40); COOL=(.82,.96,.95)
class Fr:
    def __init__(f,o=(0,0),a=0,c=None): f.o=o; f.a=a; f.c=c
    def w(f,x,y,z=0): c,s=math.cos(f.a),math.sin(f.a); return (f.o[0]+x*c-y*s,f.o[1]+x*s+y*c,z)
    def at(f,n,x,y,rz=0,z=0,v=0,r=None,s=None,name=None): me=P(n,v) if isinstance(n,str) else n; return put(me,f.w(x,y,z),(r[0],r[1],f.a+rz) if r else f.a+rz,f.c,name,s)
    def lamp(f,x,y,z,e=60,col=WARM,r=.03,**k):
        l=.3*col[0]+.5*col[1]+.2*col[2]; k_=.82 if col[2]<.8*col[0] else .5; col=tuple(q*k_+l*(1-k_) for q in col); return light(f.w(x,y,z),e=e,col=col,r=r,c=f.c,**k)
def sunbars(r,a,b,e,w,h,n=(5,2)):
    """low sun through a barred opening: spot, with a small bar grid that only throws shadows"""
    A=Vector(a); B=Vector(b); d=(B-A).normalized(); u=Vector((-d.y,d.x,0)).normalized(); v=d.cross(u); C=A+d*.45; m=MB(9)
    def rod(p,q,t): m.tube([tuple(p),tuple(q)],t,'iron',6,1)
    k=.45/(B-A).length; W,H=w*k,h*k
    for i in range(n[0]+1): x=-W/2+W*i/n[0]; rod(C+u*x-v*H,C+u*x+v*H,.0016)
    for j in range(n[1]+1): z=-H/2+H*j/n[1]; rod(C-u*W+v*z,C+u*W+v*z,.0020)
    for s in(-1,1):
        for q,o_,ln in((u,v,H),(v,u,W)): c=C+q*s*((W if q is u else H)/2+.2); a_=o_*.6; pts=[c-q*.2-a_,c+q*.2-a_,c+q*.2+a_,c-q*.2+a_]; m.quad([tuple(z) for z in pts],'iron')
    o=r.at(m.mesh('SM_SunGobo_%s'%r.k),0,0); o.visible_camera=False; o.visible_diffuse=False; o.visible_glossy=False
    l=r.lamp(*A,e,(1,.55,.26),r=.004,kind='SPOT',spot_size=2*math.atan(max(w,h)*.9/(B-A).length),spot_blend=.3); wd=Vector(r.w(*b))-Vector(r.w(*a)); l.rotation_euler=wd.to_track_quat('-Z','Y').to_euler(); return l
VIEWS={}; ROOMS={}; CAMS={}; CUR={}
def cam(name,p,t,fov=72,F=None):
    F=F or Fr(); c=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); a=Vector(F.w(*p)); b=Vector(F.w(*t)); o.location=a; o['atlas_view']=name; o.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); c.lens_unit='FOV'; c.angle=math.radians(fov); c.clip_start=.02; c.clip_end=3000; bpy.context.scene.camera=o; return o
def setup():
    S=bpy.context.scene; S.render.engine='CYCLES'; cy=S.cycles; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.04; cy.use_denoising=True; cy.max_bounces=7; cy.diffuse_bounces=4; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.caustics_reflective=cy.caustics_refractive=False; cy.sample_clamp_indirect=4; S.view_settings.view_transform='AgX'; S.view_settings.look='None'; S.view_settings.exposure=.55; S.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('W'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.30,.36,.45,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25
import fit as FT
SC=1.747; FITS={}
J={}   # settings used only when the rooms are joined into one floor: J['D'] room lengths, J['ext'] outer wall finish
PLACE={}   # room key -> (origin xy, angle) in the building, filled by the full build
EYE={1:1.12,4:1.12,13:1.25,14:1.08,16:1.08,18:1.12,20:1.12,23:1.02,25:1.15,22:1.18}
def rescale(n,p):
    """set the real size of the room from a believable eye height"""
    k=EYE.get(n,p['cz'])/p['cz']; return {a:(b if a in('yaw','pitch','f','rms') else b*k) for a,b in p.items()},k
class Room(Fr):
    """room in the frame of its atlas picture: far wall on y=0, room towards -y, left wall x=0, right wall x=W. All pixel arguments are in the 957 x 538 cell of the contact sheets"""
    def __init__(f,n,k,obs,wall_,floor='z_floor',ceil='z_ceil',dado=1.17,D=None,W=None,H=None,wins=(),doors=(),walls=None,fov=70,init={},fix={},t=.2,skip='',open_=(),curb=None,cw=None):
        o,a=PLACE.get(k,((0,0),0)); Fr.__init__(f,o,a,coll('Room_'+k) if PLACE and not J else None); p=FT.fitauto(obs,init,fix,fov); p,sk=rescale(n,p); dado*=sk; W=W and W*sk; D=D and D*sk; f.sk=sk; f.p=p; FITS[n]=p; f.n,f.k=n,k; f.H=H or p['H']; f.W=W or p['W']; f.D=J.get('D',{}).get(k) or max(D or 0,-p['cy']+.35); W,D,H=f.W,f.D,f.H; walls=walls or {}
        print('FIT',n,k,'W%.2f D%.2f H%.2f eye%.2f yaw%.1f pitch%.1f fov%.0f rms%.1f'%(W,D,H,p['cz'],math.degrees(p['yaw']),math.degrees(p['pitch']),2*math.degrees(math.atan(836/p['f'])),p['rms']),{a:round(b,2) for a,b in p.items() if a not in('cx','cy','cz','yaw','pitch','f','W','H','rms')},'cam %.2f %.2f'%(p['cx'],p['cy']),flush=True)
        if os.environ.get('FIT'): raise KeyError('fit')
        rt,up,fw=FT.cammat(p['yaw'],p['pitch']); q=np.array([p['cx'],p['cy'],p['cz']]); f.cam=cam(f'V{n:02d}_{k}',tuple(q),tuple(q+fw),2*math.degrees(math.atan(836/p['f'])),f)
        f.S={'F':((0,0),(W,0),(0,1)),'R':((W,0),(W,-D),(1,0)),'B':((W,-D),(0,-D),(0,-1)),'L':((0,-D),(0,0),(-1,0))}; m=MB(hash_(k)); f.wins,f.doors=wins,doors
        for sd in 'FRBL':
            if sd in skip: continue
            a_,b_,nn=f.S[sd]; L=math.dist(a_,b_); q=(lambda u:u) if sd in'FR' else (lambda u,L=L:L-u); ops=[]; tk=t
            for w in wins:
                if w[0]==sd: tk=.44; ops.append((*sorted((q(w[1]-w[3]/2),q(w[1]+w[3]/2))),w[2]-w[4]/2,w[2]+w[4]/2))
            for d in doors:
                if d[0]==sd: ops.append((*sorted((q(d[1]-d[2]/2),q(d[1]+d[2]/2))),0,d[3]))
            for d in open_:
                if d[0]==sd: ops.append((*sorted((q(d[1]),q(d[2]))),d[3],d[4]))
            A=f.w(a_[0]+nn[0]*tk/2,a_[1]+nn[1]*tk/2)[:2]; B_=f.w(b_[0]+nn[0]*tk/2,b_[1]+nn[1]*tk/2)[:2]; mt=walls.get(sd,wall_); mm=matdado(mt,dado); wall(m,B_,A,0,H,tk,[(L-y,L-x,z,z1) for x,y,z,z1 in ops],mm,J['ext'][k].get(sd,mm) if k in J.get('ext',{}) else mm,ext=(tk,tk),step=.5,jit=.006,disp=1)
        if 'Z' in skip: return
        m.v is not None and len(skip)<4 and put(m.mesh('SM_Room_'+k+'_Walls'),c=f.c); C4=[f.w(*q)[:2] for q in((0,-D),(W,-D),(W,0),(0,0))]; m=MB(1); poly(m,C4,0,floor); put(m.mesh('SM_Room_'+k+'_Floor'),c=f.c); m=MB(1); poly(m,C4,H,ceil,False); put(m.mesh('SM_Room_'+k+'_Ceiling'),c=f.c)
        for w in wins: sd,u,z,w_,h,nx,ny=w[:7]; kw=w[7] if len(w)>7 else {}; f.wl(sd,u,window(w_,h,nx,ny,**kw),z=z,d=-.06)
    def fill(f,e=18,col=(.76,.85,1.),front=.13):
        e*=5.2
        o=f.lamp(f.W/2,-f.D*.62,f.H-.06,e,col,kind='AREA',shape='RECTANGLE',size=f.W*.9,size_y=f.D*.7); o.name='L_Fill'; o.data=o.data.copy(); o.data.specular_factor=0; o.visible_camera=False; o.visible_glossy=False; p=f.p; o=light(f.w(p['cx'],p['cy']+.3,p['cz']+.5),'AREA',e*front,col,c=f.c,shape='DISK',size=1.6); o.data=o.data.copy(); o.data.specular_factor=0; o.name='L_FillFront'; o.rotation_euler=f.cam.rotation_euler; o.visible_camera=False; o.visible_glossy=False
    def wl(f,sd,u,n,v=0,d=0,z=0,rz=0,name=None,s=None):
        """hang on a wall. u = x on F/B, distance from the far wall on L/R"""
        x,y,r={'F':(u,-d,pi),'B':(u,-f.D+d,0),'L':(d,-u,-pi/2),'R':(f.W-d,-u,pi/2)}[sd]; return f.at(n,x,y,r+rz,z,v,name=name,s=s)
    def bk(f,x,y,ax,v): return FT.back(f.p,x*SC,y*SC,ax,v)
    def g(f,x,y,z=0): q=f.bk(x,y,'Z',z); return q[0],q[1]
    def on(f,sd,x,y,d=0):
        """pixel -> (u,z) on a wall"""
        q=f.bk(x,y,*{'F':('Y',-d),'L':('X',d),'R':('X',f.W-d)}[sd]); return (q[0] if sd=='F' else -q[1]),q[2]
    def dep(f,x,y,Y): q=f.bk(x,y,'Y',Y); return q[0],q[2]
    def pt(f,sd,u,z,d=.022): x,y,r={'F':(u,-d,0),'B':(u,-f.D+d,0),'L':(d,-u,0),'R':(f.W-d,-u,0)}[sd]; return (x,y,z)
    def hang(f,sd,x,y,n,v=0,**k): u,z=f.on(sd,x,y); return f.wl(sd,u,n,v,z=z,**k)
    def span(f,n,v,sd,u0,u1,depth=None,h=None,z=0,mir=False,**k):
        """stretch a wall asset between two wall positions"""
        b=np.array([q[:] for q in P(n,v).bound_box]) if hasattr(P(n,v),'bound_box') else np.array([q.co[:] for q in P(n,v).vertices]); lo,hi=b.min(0),b.max(0); s=abs(u1-u0)/(hi[0]-lo[0]); return f.wl(sd,(u0+u1)/2,n,v,z=z,s=((-s if mir else s),depth/hi[1] if depth else 1,h/hi[2] if h else 1),**k)
    def px(f,x,y,w,Y=None,z=None):
        """real width of something w pixels wide standing at a floor or table pixel"""
        q=f.bk(x,y,'Z',z); p=f.p; rt,up,fw=FT.cammat(p['yaw'],p['pitch']); return w*SC*float((np.array(q)-[p['cx'],p['cy'],p['cz']])@fw)/p['f']
    def cond(f,L,r=.013,name=None,mat='cond'):
        """conduit through points: ('F',u,z) on a wall or (x,y,z)"""
        L=[f.pt(*p) if isinstance(p[0],str) else p for p in L]; me=conduit([f.w(*p) for p in L],r,mat,seed=len(L),name=name or f'SM_Conduit_{f.k}'); return put(me,c=f.c)
    def winlight(f,e=30,col=(.62,.76,1.)):
        for w in f.wins:
            sd,u,z,w_,h=w[:5]; o=light(f.w(*f.pt(sd,u,z,.02)),'AREA',e*w_*h,col,c=f.c,shape='RECTANGLE',size=w_*.9,size_y=h*.9); d={'F':(0,-1,-.3),'B':(0,1,-.3),'L':(1,0,-.3),'R':(-1,0,-.3)}[sd]; v=Vector(f.w(*d))-Vector(f.w(0,0,0)); o.rotation_euler=v.to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
    def tube(f,x,y,rz=0,e=60,v=0,col=COOL,z=None):
        z=z or f.H; f.at('TubeLight',x,y,rz,z,v)
        if e: o=f.lamp(x,y,z-.19,e,col,kind='AREA',shape='RECTANGLE',size=1.25,size_y=.10); o.rotation_euler=(0,0,f.a+rz)
    def bulb(f,x,y,e=60,n='BareBulb2',v=0,drop=.40,col=WARM): f.at(n,x,y,0,f.H,v); return f.lamp(x,y,f.H-drop,e,col,r=.03)
def matdado(mt,h):
    if M[mt][0]!='@peel' or 'ln' in M[mt][2] or abs(h-1.17)<.005: return mt
    n=f'{mt}_{int(h*100)}'; M[n]=(M[mt][0],M[mt][1],dict(M[mt][2],ln=h)); return n
def hash_(k): return sum(ord(c)*(i+7) for i,c in enumerate(k))
GP='/home/user/w/data/gain.json'; GAIN=json.load(open(GP)) if os.path.exists(GP) else {}
def relight(r,n):
    """lamp power matched to the brightness of the atlas picture, stored per view"""
    k=GAIN.get(str(n),1.); cols=[r.c] if r.c else [bpy.context.scene.collection]
    for c in cols:
        for o in c.all_objects:
            if o.type=='LIGHT' and not o.get('gained'): o.data=o.data.copy(); o.data.energy*=k; o['gained']=1
def view(n):
    def w(f):
        def g():
            r=f(); damage(r,n); __import__('extras').extras(r,n); relight(r,n); return r
        VIEWS[n]=g; return f
    return w
from r1 import *
from r2 import *
if not os.environ.get('NOR3'): from r3 import *
