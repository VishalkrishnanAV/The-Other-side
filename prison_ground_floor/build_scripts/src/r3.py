"""atlas views 27 to 32 and 48 to 64: guard post, hub, store, Gate A, stairs, lift, halls and links. pixels are in the 957 x 538 contact cell"""
from ra import *
from r1 import RV,door,doorleaf,doorframe,hall,sit,dolly
import ra,p9,fit as FT
def pipes(r,sd,u0,u1,L,mat='pipe'):
    """parallel service pipes along a wall near the ceiling. L=[(drop, radius, distance off wall)]"""
    for dz,rad,d in L:
        a=r.pt(sd,u0,r.H-dz,d); b=r.pt(sd,u1,r.H-dz,d); r.cond([a,b],rad,mat=mat,name='SM_ServicePipe'); m=MB(2); n=max(2,int(abs(u1-u0)/1.6)); 
        for i in range(n): t=(i+.5)/n; c=[p+(q-p)*t for p,q in zip(a,b)]; m.box((.03 if sd in'FB' else .012+d,.03 if sd in 'LR' else .012+d,.02),r.w(c[0]+(0 if sd in'FB' else (-d/2 if sd=='L' else d/2)),c[1]+(d/2 if sd=='F' else 0),c[2]),'iron',(0,0,r.a),b=.003); m.lathe([(rad+.001,-.03),(rad+.012,-.024),(rad+.012,.024),(rad+.001,.03)],16,mat,r.w(*c),(pi/2,0,r.a) if sd in 'LR' else (0,pi/2,r.a),cap=(0,0))
        r.at(m.mesh(f'SM_PipeHangers_{r.k}_{sd}_{int(dz*100)}'),0,0) if 0 else put(m.mesh(f'SM_PipeHangers_{r.k}_{sd}_{int(dz*100)}'),c=r.c)
def cagelamp(r,x,y,e=60,v=0,col=WARM,wall=None,drop=.34):
    if wall: o=r.at('CageLamp',x,y,0,wall,v,r=(0,0,0)); r.lamp(x,y,wall-.22,e,col); return o
    r.at('CageLamp',x,y,0,r.H,v); return r.lamp(x,y,r.H-drop,e,col,r=.05)
def walllamp(r,sd,x,y,e=30,v=1,col=WARM,n='CageLamp'):
    u,z=r.on(sd,x,y); q=r.pt(sd,u,z,.11); r.at(n,q[0],q[1],0,z+.17,v); m=MB(1); a=r.pt(sd,u,z+.19,0); b=r.pt(sd,u,z+.19,.13); m.tube([r.w(*a),r.w(*b)],.016,'iron',10,1); put(m.mesh('SM_LampArm'),c=r.c); return r.lamp(q[0],q[1],z-.04,e,col)
def beams(r,ys,h=.32,t=.28,mat='z_ceil',steel=False):
    for i,y in enumerate(ys):
        m=MB(i); 
        if steel: n=max(1,round(r.W/3.9)); [r.at('SteelIBeam',r.W*(j+.5)/n,y,0,r.H-.001,s=(r.W/n/4,1,1.1)) for j in range(n)]
        else: m.box((r.W-.004,t,h),(r.W/2,y,r.H-h/2),mat,b=.012); r.at(m.mesh(f'SM_Beam_{r.k}_{i}'),0,0)
def yardback(r,sd,u,W=9,col=(.62,.74,1.),e=90,snow=True):
    """cold daylight and snow behind an open door when a room is rendered alone"""
    if ra.PLACE: return
    x,y,_=r.pt(sd,u,0,-.3); a=r.a+{'F':0,'B':pi,'L':pi/2,'R':-pi/2}[sd]; q=Fr(r.w(x,y)[:2],a); m=MB(9); m.grid(lambda s,t:(*q.w((s-.5)*30,t*40)[:2],-.04+.10*_n(s*18,t*24,1)+.04*_n(s*70,t*90,2)),160,200,'snowfield'); m.quad([q.w(-60,58,-1),q.w(60,58,-1),q.w(60,58,40),q.w(-60,58,40)],'skydusk'); m.grid(lambda s,t:(*q.w((s-.5)*110,30+24*t)[:2],1.+t*(8.5+4*_n(s*5,1,3))+.5*_n(s*60,t*9,2)),200,40,'hillyard'); m.box((60,.25,1.9),q.w(-2,23,.95),'z_wallc',(0,0,a),b=.01); m.box((60,.40,.09),q.w(-2,23,1.93),'snowclean',(0,0,a),b=.03); m.box((9,5,2.9),q.w(3.4,28,1.45),'z_wallc',(0,0,a),b=.01); m.box((9.7,5.8,.3),q.w(3.4,28,3.0),'snowclean',(0,0,a),b=.06)
    for i in range(46): x=m.r.uniform(-16,16); d=m.r.uniform(29,44); h=m.r.uniform(2.5,4.5); z=1+(d-30)/24*8.5; m.tube([q.w(x,d,z-.3),q.w(x+m.r.uniform(-.2,.2),d,z+h)],.05,'soot',5,2); [m.tube([q.w(x,d,z+h*k),q.w(x+m.r.uniform(-1,1)*h*.3,d+m.r.uniform(-.5,.5),z+h*min(1.05,k+.3))],.022,'soot',4,1) for k in(.35,.45,.55,.65,.75,.85)]
    put(m.mesh('SM_StubYard')); o=q.lamp(0,3.2,3.6,e*9,col,kind='AREA',shape='RECTANGLE',size=5,size_y=3); o.rotation_euler=(-.75,0,a)
_n=lambda *a:p9._mn.noise(Vector(a))
DEF('hillyard','@snow',1,dirt=1.1,c='aeb9cc'); DEF('skydusk','@flat',1,c='6379a8',emit=.62); DEF('hillfar','@flat',1,c='4b5363',emit=.18,rough=1.)
def m_snowfield(m,dirt=.35,c='dfe6ef'):
    """packed snow: crust, sparkle-free diffuse, slush and earth in the hollows of the modelled relief"""
    g=NG(m); P=g.pos; n1=g.noise(3.2,9,P,.68); n2=g.noise(42,6,P,.7); k=g.sm(g.m('ADD',g.noise(.7,6,P,.62),g.m('MULTIPLY',n1,.3)),.62-.25*dirt+.16,.80); c1=g.mix(g.m('MULTIPLY',g.sm(n2,.35,.65),.22),hx(c),hx('aab4c4')); c1=g.mix(g.m('MULTIPLY',k,.85),c1,g.mix(n2,hx('3d342b'),hx('6b5f51'))); g.done(c1,g.lerp(k,.62,.35),g.bump(g.m('ADD',g.m('MULTIPLY',n1,1.),g.m('MULTIPLY',n2,.35)),.75,.022)); g.b.inputs['Subsurface Weight'].default_value=.12; g.b.inputs['Subsurface Radius'].default_value=(.03,.04,.05); g.b.inputs['Subsurface Scale'].default_value=.4
KIND['@snow']=m_snowfield; DEF('snowfield','@snow',1); DEF('snowclean','@snow',1,dirt=.02); DEF('slush','@snow',1,dirt=.75,c='c3cad4')
def slushpatch(r,pts,h=.022,seed=0,mat='slush',thr=.50,cell=.025):
    """trodden snow lying on a floor, modelled: only the lumps that stick up are kept. pts = floor polygon in room metres"""
    P=np.array(pts); lo,hi=P.min(0),P.max(0); nx,ny=int((hi[0]-lo[0])/cell),int((hi[1]-lo[1])/cell); V=[];ix={};F=[]
    from matplotlib.path import Path as _P
    def H(i,j):
        x,y=lo[0]+i*cell,lo[1]+j*cell; e=min(1,max(0,min(i,nx-i,j,ny-j)/max(6,min(nx,ny)*.22))); return (.5+.40*_n(x*1.6,y*1.6,seed)+.34*_n(x*6,y*6,seed+1)+.30*_n(x*17,y*17,seed+2)+.16*_n(x*41,y*41,seed+3))*(.45+.55*e)-thr
    Z=np.array([[H(i,j) for j in range(ny+1)] for i in range(nx+1)])
    def vi(i,j):
        if (i,j) not in ix: ix[(i,j)]=len(V); V.append(r.w(lo[0]+i*cell+.006*_n(i*.9,j*.9,3),lo[1]+j*cell+.006*_n(i*.9,j*.9,4),max(-.004,min(h*2.2,Z[i,j]*h*5)))) 
        return ix[(i,j)]
    for i in range(nx):
        for j in range(ny):
            if max(Z[i,j],Z[i+1,j],Z[i,j+1],Z[i+1,j+1])>0: F.append((vi(i,j),vi(i+1,j),vi(i+1,j+1),vi(i,j+1)))
    if not F: return
    me=bpy.data.meshes.new('SM_TroddenSnow'); me.from_pydata([tuple(v) for v in V],[],F); [setattr(p,'use_smooth',True) for p in me.polygons]; me.materials.append(material(mat)); put(me,c=r.c)
def dtracks(r,pts,w=.10,gap=None,mat='d_track',z=.004):
    """tyre or scuff marks along a floor path"""
    for off in ((-gap/2,gap/2) if gap else (0,)):
        Q=[Vector((*p,0)) for p in pts]; m=MB(4); L=0; C=[]
        from mathutils.geometry import interpolate_bezier
        S=[]
        for i in range(len(Q)-1): a=Q[max(0,i-1)];b=Q[i];c=Q[i+1];d=Q[min(len(Q)-1,i+2)]; S+=interpolate_bezier(b,b+(c-a)/6,c-(d-b)/6,c,14)[:-1]
        S.append(Q[-1]); R=[]
        for i,p in enumerate(S): t=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized(); n=Vector((-t.y,t.x,0)); R.append((p+n*(off-w/2),p+n*(off+w/2),L)); L+=(S[i+1]-p).length if i+1<len(S) else 0
        for a,b in zip(R,R[1:]): m.raw([r.w(*q)[:2]+(z,) if isinstance(r.w(*q),tuple) else (r.w(*q)[0],r.w(*q)[1],z) for q in(a[0],b[0],b[1],a[1])],[(0,3,2,1)] if 0 else [(0,1,2,3)],mat,uv=[(0,a[2]),(0,b[2]),(1,b[2]),(1,a[2])])
        put(m.mesh('SM_TyreTrack'),c=r.c)
def m_track(m,c='14110e',amt=.62,tread=True):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); u,v=s.outputs[0],s.outputs[1]; e=g.sm(g.m('ABSOLUTE',g.m('SUBTRACT',g.m('ADD',u,g.m('MULTIPLY',g.m('SUBTRACT',g.noise(16,4),.5),.3)),.5)),.48,.34); k=g.sm(g.noise(2.6,7,r=.7),.40,.62); t=g.sm(g.m('SINE',g.m('MULTIPLY',g.m('ADD',v,g.m('MULTIPLY',g.m('ABSOLUTE',g.m('SUBTRACT',u,.5)),.10)),150.)),-.3,.3) if tread else 1.; a=g.m('MULTIPLY',g.m('MULTIPLY',e,k),g.m('MULTIPLY',g.lerp(.65,1.,t) if tread else 1.,amt)); g.done(hx(c),.55); g.set(g.b.inputs['Alpha'],a)
KIND['@track']=m_track; DEF('d_track','@track',1); DEF('d_scuff','@track',1,c='9b9488',amt=.35,tread=False); DEF('d_wettrack','@track',1,c='17130f',amt=.85)
# ================================================================ Block A centre
@view(27)
def roundhall():
    r=RV(27,'round',[(125,358,0,0,0),(815,358,'W',0,0),(395,155,'?',0,'H'),(555,155,'?',0,'H'),(125,270,0,0,1.05),(815,270,'W',0,1.05)],'z_round',dado=1.05,D=15,fix=dict(H=3.0,cz=1.45,yaw=0.),skip='LRBFZ')
    R=6.6; H=r.H; cx,cy=r.W/2,-R*.62; ang=lambda a:(cx+R*math.sin(a),cy+R*math.cos(a)); mt=matdado('z_round',1.05)
    opens=[(-1.02,1.3),(0,1.5),(1.02,1.3)]; m=MB(4); A=np.linspace(-pi,pi,97)
    for a,b in zip(A,A[1:]):
        c=(a+b)/2
        if any(abs(c-o)<w/2/R+.03 for o,w in opens): p,q=ang(a),ang(b); wall(m,r.w(*q)[:2],r.w(*p)[:2],2.25,H,.2,(),mt,mt,step=.5); continue
        p,q=ang(a),ang(b); wall(m,r.w(*q)[:2],r.w(*p)[:2],0,H,.2,(),mt,mt,step=.5)
    put(m.mesh('SM_RoundHall_Wall'),c=r.c); Rc=4.55; P4=[r.w(cx+a*R,cy+b*R)[:2] for a,b in((-1.05,-1.05),(1.05,-1.05),(1.05,1.05),(-1.05,1.05))] if not ra.J else [r.w(cx+(R+.1)*math.cos(t),cy+(R+.1)*math.sin(t))[:2] for t in np.linspace(0,2*pi,73)[:-1]]; zj=.003*bool(ra.J); m=MB(1); poly(m,P4,-zj,'z_floordry'); put(m.mesh('SM_RoundHall_Floor'),c=r.c); m=MB(1); poly(m,P4,H+zj,'z_ceil',False); put(m.mesh('SM_RoundHall_Ceiling'),c=r.c)
    for s in(-1,1): q=r.bk(478+s*462,300,'Y',r.p['cy']+1.9); r.at('HallColumn',q[0]+s*.16,q[1]-1.55)
    for k in(0,1,2,3,6,7,8,9): a=(k+.5)*2*pi/10; r.at('HallColumn',cx+Rc*math.sin(a),cy+Rc*math.cos(a),k*1.1,0,s=(.78,.78,1.))
    m=MB(5); ring_=lambda R0,R1,z0,z1:[m.grid(f,120,1,'z_ceil') for f in (lambda u,q:(*r.w(cx+R0*math.sin(6.2832*u),cy+R0*math.cos(6.2832*u))[:2],z0+(z1-z0)*q),lambda u,q:(*r.w(cx+R1*math.sin(-6.2832*u),cy+R1*math.cos(-6.2832*u))[:2],z0+(z1-z0)*q),lambda u,q:(*r.w(cx+(R0+(R1-R0)*q)*math.sin(6.2832*u),cy+(R0+(R1-R0)*q)*math.cos(6.2832*u))[:2],z0))]; ring_(Rc-.24,Rc+.24,H-.40,H); put(m.mesh('SM_RoundHall_RingBeam'),c=r.c)
    m=MB(6); s=[((1.28 if k%2==0 else .52)*math.sin(k*pi/5),(1.28 if k%2==0 else .52)*math.cos(k*pi/5)) for k in range(10)]; m.raw([r.w(cx,cy,.004)]+[r.w(cx+x,cy+y,.004) for x,y in s],[(0,1+(k+1)%10,1+k) for k in range(10)],'inlaystar'); m.grid(lambda u,q:(*r.w(cx+(2.62+.36*q)*math.sin(6.2832*u),cy+(2.62+.36*q)*math.cos(6.2832*u))[:2],.003),120,1,'inlayring'); put(m.mesh('SM_RoundHall_StarInlay'),c=r.c)
    for o,w in opens:
        x,y=ang(o); q=Fr(r.w(x,y)[:2],r.a-o); m=MB(7); L=11
        if not ra.PLACE:
            for s in(-1,1): wall(m,q.w(s*(w/2+.35),0)[:2],q.w(s*(w/2+.35),L)[:2],0,2.6,.1,(),mt,mt)
            wall(m,q.w(-w,L)[:2],q.w(w,L)[:2],0,2.6,.1,(),mt,mt); P4=[q.w(*p)[:2] for p in((-w,0),(w,0),(w,L),(-w,L))]; poly(m,P4,.001,'z_floorwet'); poly(m,P4,2.6,'z_ceil',False); put(m.mesh('SM_StubPassage')); q.at(doorleaf(1.0,2.0,'doorblue'),-.45,L-.12,0); [q.at(doorleaf(.95,2.0,'doorblue'),s*(w/2+.28),y_,pi/2,0) for s in(-1,1) for y_ in(2.,5.)]
            for y_ in(1.5,4.5,8.): q.at('TubeLight',0,y_,0,2.6); o_=q.lamp(0,y_,2.4,26,(.80,.93,1),kind='AREA',shape='RECTANGLE',size=1.2,size_y=.1); o_.rotation_euler=(0,0,q.a)
    for a,e in((-1.05,30),(0,24),(1.05,0),(2.6,24),(-2.6,24)):
        x,y=cx+(Rc-.32)*math.sin(a),cy+(Rc-.32)*math.cos(a); r.at('TubeLight',x,y,-a,H-.12,0 if e else 1)
        if e: o=r.lamp(x-.1*math.sin(a),y-.1*math.cos(a),H-.34,e,(.84,.95,1),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.1); o.rotation_euler=(0,0,r.a-a)
    r.cond([(cx-4.2,cy-1.,H-.03),(cx-.5,cy+1.0,H-.03)],.02); r.cond([(cx+1.2,cy+2.6,H-.03),(cx+3.4,cy-4,H-.03)],.02); r.cond([(cx+4.28*math.sin(a),cy+4.28*math.cos(a),H-.10) for a in np.linspace(-1.5,1.5,24)],.018); r.fill(10); dolly(r,-1.55); return r
DEF('inlaystar','@floor',2,c='7d3529',wet=.0); DEF('inlayring','@floor',2,c='a3987a',wet=.0)
@view(28)
def post():
    r=RV(28,'post',[(325,372,'X0',0,0),(600,372,'X1',0,0),(325,112,'X0',0,'H'),(325,270,'X0',0,1.05),(600,270,'X1',0,1.05),(140,400,'?','?',0),(140,75,'?','?','H')],'z_post',dado=1.05,D=6,fix=dict(H=2.75,cz=1.4,yaw=0.,f=1000.),init=dict(X0=1.8,X1=4.),skip='LRBFZ')
    p=r.p; H=r.H; mt=matdado('z_post',1.05); w=(p['X1']-p['X0']); s_=w*1.05; c=(p['X0']+p['X1'])/2; k=s_/2/math.tan(pi/8); ky=max(1.,(-p['cy']+.35)/(2*k)); V=[(c+k/math.cos(pi/8)*math.sin(a),ky*(-k+k/math.cos(pi/8)*math.cos(a))) for a in (pi/8+pi/4*i for i in range(8))]; RT=np.array(r.g(806,76,H)); LT=np.array(r.g(138,75,H)); cy_=p['cy']; V=[(p['X1'],0.),tuple(RT),(RT[0]+.55,cy_+.1),(p['X1']+.1,cy_-.9),(p['X0']-.1,cy_-.9),(LT[0]-.55,cy_+.1),tuple(LT),(p['X0'],0.)]; k=(-cy_+.9)/2; ky=1.; r.W=RT[0]-LT[0]+1.1; r.D=2*k; m=MB(3); P_=[]
    for i in range(8):
        a,b=V[i],V[(i+1)%8]; L=math.dist(a,b); a_,b_=r.w(*b)[:2],r.w(*a)[:2]; win=i not in(3,1); wall(m,a_,b_,0,H,.2,[(L*.07,L*.93,1.17,2.12)] if win else ([(L*.2,L*.2+.95,0,2.1)] if i==3 else []),mt,mt,step=.4,disp=1)
        if win: x,y=(a[0]+b[0])/2,(a[1]+b[1])/2; ax=math.atan2(b[1]-a[1],b[0]-a[0]); r.at(window(L*.86,.95,2,1,pane='panenight',barn=13),x,y,ax+pi,1.645)
    put(m.mesh('SM_Post_Walls'),c=r.c); PP=[r.w(*q)[:2] for q in V[::-1]]; m=MB(1); poly(m,PP,0,'z_floordry'); put(m.mesh('SM_Post_Floor'),c=r.c); m=MB(1); poly(m,PP,H,'z_ceil',False); put(m.mesh('SM_Post_Ceiling'),c=r.c)
    X,Y=r.g(471,455,.10); r.at('StoneSlab',X,Y,.03,-.045,s=(1.05,1.02,1.)); r.at('StoveDrum',X,Y,pi,-.02,0); r.cond([(X,Y,.95),(X,Y,H)],.065,mat='flue'); m=MB(1); m.lathe([(.068,0),(.13,-.004),(.13,-.012),(.068,-.016)],32,'rustpaint',cap=(0,0)); r.at(m.mesh('SM_FlueCollar'),X,Y,0,H); r.at('LogsPail',*r.g(405,462),.3)
    D1=r.g(550,300,.77); D2=r.g(830,320,.77); e=math.atan2(D2[1]-D1[1],D2[0]-D1[0]); a,b=V[0],V[1]; ax=math.atan2(b[1]-a[1],b[0]-a[0]); n=np.array([math.sin(ax),-math.cos(ax)]); n=n if np.dot(n,np.array([c,-k])-np.array(a))>0 else -n
    q1=np.array(r.g(592,330,.77)); r.at('DeskOak',q1[0]+.02,min(-.36,q1[1]),pi,0); q2=np.array(r.g(835,345,.77)); r.at('DeskOak',q2[0],q2[1]-.05,ax+pi,0,s=(1.05,1.08,1.)); A=Fr(r.w(q1[0]+.02,min(-.36,q1[1]))[:2],r.a+pi,r.c); B_=Fr(r.w(q2[0],q2[1]-.05)[:2],r.a+ax+pi,r.c); A.at('RotaryPhone',.30,-.02,0,.785); A.at('EnamelMug',-.10,.05,.4,.785,1); B_.at('RadioSet',.42,-.05,0,.785); B_.at('PaperPile',-.05,.02,.2,.785,1); r.at('SlatChair',*r.g(670,420),.12,0,2)
    ba,bb=np.array(r.g(20,535)),np.array(r.g(185,470)); bc=(ba+bb)/2; bd=bb-ba; r.at('BenchLong',*bc,math.atan2(bd[1],bd[0]),0,1,s=(min(1.1,np.linalg.norm(bd)/1.5+.2),1,1)); r.at('BootPair',*(bc+np.array([.05,.12])),-.5,0,0)
    def onw(x,y,i):
        a,b=map(np.array,(V[i],V[(i+1)%8])); q=FT.back(r.p,x*SC,y*SC,'Y',0); o=np.array([p['cx'],p['cy'],p['cz']]); d=np.array(q)-o; t=(b-a); M_=np.array([[d[0],-t[0]],[d[1],-t[1]]]); s,u=np.linalg.solve(M_,a-o[:2]); P=o+d*s; ax=math.atan2(t[1],t[0]); nn=np.array([math.sin(ax),-math.cos(ax)]); nn=nn if np.dot(nn,np.array([c,-k])-a)>0 else -nn; return P[0]+nn[0]*.115,P[1]+nn[1]*.115,P[2],ax
    for nme,x,y,i in(('ClockRound',861,113,1),('KeyRack',846,200,1),('SwitchPanel',925,194,1)): x_,y_,z_,ax_=onw(x,y,i); r.at(nme,x_,y_,ax_+(0 if math.cos(ax_)<0 else pi),z_,s=1.3 if nme=='ClockRound' else 1.1)
    for x,y,rz in((298,14,.9),(662,66,.35)): X,Y=r.g(x,y,H-.12); r.tube(X,Y,rz,46)
    for h,rad in((.14,.020),(.20,.016)): r.cond([(v[0]+(c-v[0])*.035,v[1]+(-k-v[1])*.035,H-h) for v in(V[5],V[6],V[7],V[0],V[1],V[2])],rad)
    r.fill(9); return r
DEF('panenight','@window',1,c1='0c1014',c2='161d22',e=.06)
@view(29)
def store():
    r=RV(29,'store',[(385,388,0,0,0),(385,70,0,0,'H'),(768,388,'W',0,0),(765,70,'W',0,'H'),(385,238,0,0,1.45),(765,238,'W',0,1.45),(300,0,0,'?','H'),(850,0,'W','?','H')],'z_store',dado=1.45,floor='z_floordry',D=4.6,fix=dict(H=2.75))
    b=r.g(405,410)[1]; r.at('PlankRack',.0,min(-1.25,b-1.0),-pi/2,0,0); r.at('PlankRack',r.W,min(-1.6,r.g(772,505)[1]+.9),pi/2,0,1); y0=min(-1.25,b-1.0)
    for n,v,dy,z,rz in(('RopeCoil',0,-.30,2.04,.4),('SackFold',0,.35,2.04,.1),('BrushTin',0,-.75,1.58,.2),('ToolChest',1,-.30,1.58,1.5),('ToolChest',1,.45,1.58,1.62),('TwineSpool',0,-.65,1.14,0),('ToolChest',0,.25,1.14,1.6),('TarpFold',0,-.1,.20,1.6)): r.at(n,.30,y0+dy,rz,z,v,s=2.0 if n=='TwineSpool' else 1.15)
    y1=min(-1.6,r.g(772,505)[1]+.9); r.at('TinBasin',r.W-.30,y1+.35,.3,1.54,s=.95); r.at('HoseFlat',r.W-.32,y1+.15,1.5,1.04); r.at('LowCrate',r.W-.3,y1+.75,1.5,2.04,s=.6)
    X,_=r.g(502,392); r.at('CrateArmy',X,-.38,pi,0,1,s=1.12); r.at('CrateArmy',X+.02,-.36,pi+.03,.665,0,s=.84); r.at('Bucket',*r.g(601,396),.2,0,0,s=1.1); r.at('Drum',r.g(676,395)[0],-.40,1.2,0,3,s=1.08); r.at(mark('K16a',.9,.6,True),*r.g(735,455),0,.004)
    r.wl('F',r.on('F',490,145)[0],'SwitchBox',0,z=r.on('F',490,145)[1]); H=r.H; r.cond([('L',4,H-.06),('L',.05,H-.06)],.018); r.cond([('F',.02,H-.05),('F',r.W-.02,H-.05)],.016); u=r.on('F',490,90)[0]; r.cond([('F',u,H-.05),('F',u,r.on('F',490,140)[1])],.013); r.cond([('F',.03,r.on('F',490,152)[1]),('F',u,r.on('F',490,152)[1])],.013); X,Y=r.g(558,40,H-.25); r.at('BareBulb2',X,Y,0,H); r.lamp(X,Y,H-.38,60,(1,.80,.60)); r.cond([(.4,Y+.1,H-.03),(X,Y,H-.03)],.014)
    q=r.p; y=q['cy']+1.2; x=r.bk(185,300,'Y',y-.45)[0]; r.at(doorleaf(1.05,2.3,'doornavy'),x-.92,y,-.10,0,name='Door_store'); r.lamp(q['cx']-.5,q['cy']+.45,q['cz']+.6,.35,(.7,.8,1),r=.15); r.fill(8,(1,.9,.8),front=.10); dolly(r,.45); return r
@view(30)
def hub():
    r=RV(30,'hub',[(745,350,'X1','?',0),(745,215,'X1','?',1.17),(745,150,'X1','?','H'),(957,410,'X1','?',0),(957,300,'X1','?',1.17),(370,440,'?','?',0)],'z_hub',dado=1.17,D=12,W=9.,fix=dict(H=3.1,cz=1.5,yaw=0.,X1=7.4),init=dict(cx=4.5,cy=-7.),skip='LRBFZ')
    H=r.H; mt=matdado('z_hub',1.17); o=np.array([r.p['cx'],r.p['cy']]); q=np.array(r.g(235,436))-o; dn=np.linalg.norm(q); e=np.array(r.g(548,400))-o; th=math.atan2(e[0],e[1])-math.atan2(q[0],q[1]); Rp=min(3.4,dn*math.sin(th)/(1-math.sin(th))); C=o+q/dn*(dn+Rp); hp=2.62; m=MB(4); n=48; face=lambda x:(lambda d:(lambda t:math.atan2(*(o+d*t-C)))(-(d@(o-C))-math.sqrt(max(0,(d@(o-C))**2-((o-C)@(o-C)-Rp*Rp)))))((lambda v:v/np.linalg.norm(v))(np.array(r.g(x,420))-o))
    W3=[(face(-60),face(66),0),(face(84),face(322),0),(face(366),face(462),1),(face(478),face(540),0)]; W3=[(max(x,y),min(x,y),d) for x,y,d in W3]; far=W3[0][0]-2*pi; k=int((W3[-1][1]-.25-far)/1.0) ; W3+=[(W3[-1][1]-.3-i*.98,W3[-1][1]-.3-i*.98-.72,0) for i in range(3)]
    cut=sorted({round(z,5) for a_,b_,d in W3 for z in(a_,b_)}); T=[]
    base=cut[0]
    for i,z in enumerate(cut):
        z1=cut[i+1] if i+1<len(cut) else base+2*pi; nn_=max(1,int((z1-z)/.13)); T+=[z+(z1-z)*j/nn_ for j in range(nn_)]
    T.append(base+2*pi)
    for a_,b_ in zip(cut,cut[1:]+[base+2*pi]):
        mid=(a_+b_)/2; h_=[d for x,y,d in W3 if y<mid<x]; Z=[(0,hp)] if not h_ else [(2.12,hp)] if h_[0] else [(0,1.18),(2.15,hp)]; nu=max(2,int((b_-a_)*Rp/.08))
        for z0,z1 in Z:
            for R0,sg in((Rp+.11,1),(Rp-.11,-1)): m.grid(lambda u,q,R0=R0,sg=sg:(lambda t:(*r.w(C[0]+R0*math.sin(t),C[1]+R0*math.cos(t))[:2],z0+(z1-z0)*q))(b_+(a_-b_)*u if sg>0 else a_+(b_-a_)*u),nu,10,mt,uv=lambda u,q,p_:((a_+(b_-a_)*u)*Rp/2,p_[2]/2))
            for zz in(z0,z1):
                if .05<zz<hp-.05: [m.grid(lambda u,q:(*r.w(C[0]+(Rp+.11-.22*q)*math.sin(a_+(b_-a_)*u),C[1]+(Rp+.11-.22*q)*math.cos(a_+(b_-a_)*u))[:2],zz),nu,1,'extconcrete',two=1 if 0 else 0)]
        if h_: 
            for t in(a_,b_): p1,p2=[r.w(C[0]+rr_*math.sin(t),C[1]+rr_*math.cos(t))[:2] for rr_ in(Rp+.11,Rp-.11)]; za,zb=(0,2.12) if h_[0] else (1.18,2.15); m.raw([(*p1,za),(*p2,za),(*p2,zb),(*p1,zb)],[(0,1,2,3)],'extconcrete',uv=[(0,0),(.1,0),(.1,.5),(0,.5)])
    V=[C+Rp*np.array([math.sin(t),math.cos(t)]) for t in np.linspace(0,2*pi,49)[:-1]]
    for i,(a_,b_,d) in enumerate(W3):
        pa,pb=[C+Rp*np.array([math.sin(t),math.cos(t)]) for t in(b_,a_)]; x,y=(pa+pb)/2; L=np.linalg.norm(pb-pa); ax=math.atan2(pb[1]-pa[1],pb[0]-pa[0]); 
        if d: r.at(postdoor(),x,y,ax,0,s=(L/.94,1,1)); continue
        m2=MB(20+i); w=L; [m2.cyl(.009,.97,(-w/2+.05+j*(w-.1)/7,0,0),mat='iron',seg=12) for j in range(8)]; [m2.box((w,.012,.028),(0,0,-.44+j*.11),'iron',b=.002) for j in range(9)]; [m2.box((w+.05,.10,.05),(0,.02,s_*.49),'steeldark',b=.004) for s_ in(-1,1)]; [m2.box((.05,.10,1.0),(s_*w/2,.02,0),'steeldark',b=.004) for s_ in(-1,1)]; r.at(m2.mesh(f'SM_PostGrille_{int(w*100)}'),x,y,ax,1.665)
    put(m.mesh('SM_Hub_PostWalls'),c=r.c); m=MB(5); P8=[r.w(*v)[:2] for v in V[::-1]]; poly(m,P8,hp,'z_ceil'); poly(m,P8,2.6,'z_ceil',False); put(m.mesh('SM_Hub_PostRoof'),c=r.c)
    R=float(np.linalg.norm(np.array(r.g(957,478))-C))+.5; m=MB(6); A=np.linspace(-pi,pi,61); ow=[pi/3*k+pi/6 for k in range(6)]
    for a,b in zip(A,A[1:]):
        c=(a+b)/2; p,q=[C+R*np.array([math.sin(t),math.cos(t)]) for t in(a,b)]; o=any(abs((c-w+pi)%(2*pi)-pi)<.21 for w in ow); wall(m,r.w(*q)[:2],r.w(*p)[:2],2.55 if o else 0,H,.2,(),mt,mt,step=.5)
    r.C,r.R=C,R
    put(m.mesh('SM_Hub_OuterWall'),c=r.c); P4=[r.w(C[0]+x*13,C[1]+y*13)[:2] for x,y in((-1,-1),(1,-1),(1,1),(-1,1))] if not ra.J else [r.w(C[0]+(R+.1)*math.cos(t),C[1]+(R+.1)*math.sin(t))[:2] for t in np.linspace(0,2*pi,73)[:-1]]; zj=.003*bool(ra.J); m=MB(1); poly(m,P4,-zj,'z_floordry'); put(m.mesh('SM_Hub_Floor'),c=r.c); m=MB(1); poly(m,P4,H+zj,'z_ceil',False); put(m.mesh('SM_Hub_Ceiling'),c=r.c)
    if not ra.PLACE:
        for w in ow: q=Fr(r.w(*C)[:2],r.a-w); m=MB(7); [wall(m,q.w(s*1.2,R)[:2],q.w(s*1.2,R+7)[:2],0,H,.15,(),mt,mt) for s in(-1,1)]; wall(m,q.w(-1.2,R+7)[:2],q.w(1.2,R+7)[:2],0,H,.15,(),mt,mt); put(m.mesh('SM_StubArm')); q.lamp(0,R+4,2.6,20,(.8,.92,1)); q.at('TubeLight',0,R+4,0,H)
    for k in range(12): a=k*pi/6+.12; x,y=C+(R+2.5)/2*np.array([math.sin(a),math.cos(a)]); r.at('SteelIBeam',x,y,pi/2-a,H-.001,s=((R-Rp+.5)/4,1.25,1.25))
    r.lamp(*C,2.2,150,(1,.66,.38)); r.cam.data.clip_start=1.2; r.at('PendantTin',*C,0,2.6); r.at('DeskOak',C[0]+.3,C[1]+1.1,pi); r.at('RotaryPhone',C[0]+.4,C[1]+1.1,pi,.785); r.at('FileCab',C[0]+1.3,C[1]+1.4,pi,0,0)
    pol=lambda a,d=.02:(C[0]+(R-.12-d)*math.sin(a),C[1]+(R-.1-d)*math.cos(a)); aw=lambda a:-a+pi
    for n,a,z,v in(('RadPanel',1.28,0,1),('HornSpeaker',1.62,2.15,0),('SwitchBox',1.70,1.45,0)): r.at(n,*pol(a),aw(a),z,v)
    x,y=pol(1.72,.35); r.at('BenchLong',x,y,aw(1.72),0,1)
    for a,e in((.62,30),(1.45,34),(-2.4,16)): x,y=pol(a,1.25); r.at('TubeHung',x,y,.15,H); o=r.lamp(x,y,H-.40,e,(.84,.95,1),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.1); o.rotation_euler=(0,0,r.a+.15)
    for a in(.98,): x,y=pol(a,.1); r.at('CageLamp',x,y,0,2.5,1); r.lamp(x,y,2.28,14,WARM)
    for h,rad in((.36,.05),(.48,.032),(.26,.022)): r.cond([(*pol(a,.09),H-h) for a in np.linspace(.75,2.3,26)],rad,mat='pipe')
    for off in(3.5,4.1): dtracks(r,[(C[0]+off*math.sin(a),C[1]+off*math.cos(a)) for a in np.linspace(.6,3.0,14)],.45,mat='d_scuff')
    r.fill(9); return r
def postdoor():
    me=bpy.data.meshes.get('SM_PostDoor'); 
    if me: return me
    m=MB(8); W,H=.94,2.12; [m.box((.07,.26,H),(s*(W/2-.0),0,H/2),'extconcrete',b=.004) for s in(-1,1)]; m.box((W,.26,.07),(0,0,H-.03),'steeldark',b=.004); y=.075; m.box((W-.08,.05,H-.08),(0,y,H/2),'doorblue',b=.004); m.box((.42,.012,.36),(0,y+.028,1.62),'steeldark',b=.003); m.box((.34,.006,.28),(0,y+.034,1.62),'black',b=0); [m.cyl(.008,.29,(-.14+k*.056,y+.040,1.62),mat='iron',seg=12) for k in range(6)]; m.box((.20,.02,.05),(-.32,y+.035,1.05),'steel',b=.004); m.tube([(-.36,y+.03,1.0),(-.36,y+.09,.99),(-.36,y+.09,.86),(-.36,y+.03,.85)],.010,'steel',12,3); m.box((W-.1,.008,.22),(0,y+.028,.16),'steelrust',b=.002); [m.cyl(.014,.12,(W/2-.05,y+.02,z),mat='steeldark') for z in(.35,1.1,1.85)]; return m.mesh('SM_PostDoor')
@view(31)
def gateA():
    r=RV(31,'passA',[(230,440,0,0,0),(748,440,'W',0,0),(230,95,0,0,'H'),(748,95,'W',0,'H'),(230,272,0,0,1.25),(748,272,'W',0,1.25),(0,235,0,'?',1.25),(957,250,'W','?',1.25),(110,0,0,'?','H'),(850,0,'W','?','H')],'z_passA',dado=1.25,fix=dict(H=2.75,yaw=0.),D=5.6,floor='z_floordry',wins=(('L',12,20,143,165,1,1,dict(barn=9,pane='paneblue')),('R',830,20,957,165,1,1,dict(barn=9,pane='paneblue'))))
    W,H=r.W,r.H; h=2.33; k=min((W-.10)/3.60,1.3); hz=r.on('F',486,122)[1]/2.33; r.wl('F',W/2,'GateFrameA',0,s=(k,1,hz)); r.at('GateLeafA',W/2+1.62*k,-.04,pi,0,s=(k,1,hz)); r.at('GateLeafA',W/2-1.62*k,-.04,pi,0,s=(-k,1,hz))
    X,Y=r.g(484,35,H-.12); r.at('CageLamp',X,Y,0,H,1); r.lamp(X,Y,H-.32,70,(.93,.97,1)); u,z=r.on('F',484,108); r.at('CageRed',W/2,-.10,0,z+.15); r.lamp(W/2,-.16,z,9,(1,.05,.02)); r.cond([('F',.05,H-.10),('F',W-.05,H-.10)],.020)
    pipes(r,'L',.1,5.4,((.10,.045,.08),(.22,.030,.07))); pipes(r,'R',.1,5.4,((.10,.045,.08),(.22,.030,.07))); r.cond([(1.4,-.05,H-.03),(1.3,-3,H-.03)],.012)
    for s,x in((-1,W/2-.8),(1,W/2+.85)): dtracks(r,[(x,-.15),(x-.05*s,-2),(x-.35*s,-4.8)],.24); dtracks(r,[(x+.3*s,-.15),(x+.2*s,-2),(x+.0*s,-4.8)],.20)
    for x0,x1,s in(): slushpatch(r,[(x0,-4.6),(x1,-4.6),(x1,-.1 if s<5 else -3.2),(x0,-.1 if s<5 else -3.2)],.012,s,'slush',.52)
    for sx in(-1,1): m=MB(3); [m.tube([(sx*(.55+R*math.cos(a)),.0405,.55+R*math.sin(a)*.8) for a in np.linspace(.5 if R<.5 else .7,2.3,14)],.0012,'scratchline',4,1) for R in np.linspace(.26,.62,16)]; r.at(m.mesh(f'SM_GateScratches_{sx+1}'),W/2,-.035,pi,.15)
    r.winlight(40); r.fill(9); return r
DEF('gategreen','@rusty',1,c='46544a',rust=.10,dirt=.6,rough=.42,streak=.5); DEF('scratchline','@flat',1,c='8d948c',rough=.4)
@view(32)
def stairA():
    r=RV(32,'stairA',[(190,208,0,0,1.92),(375,208,'X1',0,1.92),(190,22,0,0,'H'),(375,33,'?',0,'H'),(190,125,0,0,2.95),(65,538,0,'?',0),(465,538,'X1','?',0)],'z_stairA',dado=.0,W=4.6,D=6.8,fix=dict(H=4.4,cz=1.45,cx=1.08,cy=-6.85,yaw=-.17,pitch=.05,X1=1.5,f=1190),skip='LRBFZ')
    n,rise,run=12,.165,.28; W1=r.p['X1']; H=r.H; yb=-1.25-n*run; r.at(stairs(W1,n,rise,run),W1/2,yb); zl=n*rise; m=MB(4); m.box((W1,1.30,.18),(W1/2,-.62,zl-.09),'stairconc',b=.004); r.at(m.mesh('SM_StairA_Landing'),0,0)
    W=r.W; D=r.D; stairwalls(r,'z_stairA',W1,W,D,H,yb,run,rise,n,zl); landingband(r,'z_stairA',W1,zl,H); m=MB(5); m.push((W1+.95,-1.25-1.35,zl+1.15 if 0 else 2.92),(-math.atan2(rise,run),0,0)); m.box((1.7,4.0,.20),(0,0,0),'soffit',b=.004); m.pop(); r.at(m.mesh('SM_StairA_UpperFlight'),0,0)
    r.at(handrail([(W1+.02,yb+.05,0.),(W1+.02,yb+n*run-.05,zl-.05),(W1+.02,-1.1,zl)],.92,.13),0,0); r.at(handrail([(W1+.10,-1.1,zl),(W1+.10,-3.9,zl+1.65)],.92,.13),0,0)
    u,z=r.on('F',338,48); r.at('CageLamp',u,-.12,0,z+.16,1); r.lamp(u,-.22,z-.05,42,(1,.62,.28)); r.cond([('F',.05,z+.22),('F',u,z+.22)],.016); r.cond([('F',r.on('F',315,60)[0],z+.22),('F',r.on('F',315,60)[0],zl+1.0)],.013); r.lamp(W1+1.4,-5.4,2.4,16,(.85,.9,1)); m=MB(1); P4=[r.w(*q)[:2] for q in((0,-D),(W,-D),(W,0),(0,0))]; poly(m,P4,0,'z_floor'); put(m.mesh('SM_StairA_Floor'),c=r.c); m=MB(1); poly(m,P4,H,'z_ceil',False); put(m.mesh('SM_StairA_Ceiling'),c=r.c); r.fill(10,(.92,.93,1)); return r
def landingband(r,mt,W1,zl,H,dado=1.17):
    """paint band on the wall behind the landing, measured from the landing floor"""
    m=MB(8)
    for z0,z1,k in((zl,zl+dado,'_lo'),(zl+dado,H,'_hi')): m.grid(lambda u,t:r.w(u*W1,-.006,z0+(z1-z0)*t),20,10,mt+k,uv=lambda u,t,p:(p[0]+3.1,p[2]))
    put(m.mesh(f'SM_{r.k}_LandingWall'),c=r.c)
def stairwalls(r,mt,W1,W,D,H,yb,run,rise,n,zl,dado=1.17,right=True,fop=None):
    """stair hall walls. the paint line on the stair side climbs with the treads"""
    g_=matdado(mt,dado); m=MB(6); q=r.w; wall(m,q(W,.1)[:2],q(0,.1)[:2],0,H,.2,[(W-fop[1],W-fop[0],0,fop[2])] if fop else (),g_,g_,disp=1); right and wall(m,q(W+.1,-D)[:2],q(W+.1,0)[:2],0,H,.2,(),g_,g_,disp=1); wall(m,q(0,-D-.1)[:2],q(W,-D-.1)[:2],0,H,.2,(),g_,g_); put(m.mesh(f'SM_{r.k}_Walls'),c=r.c)
    K=M[mt]; k=K[2]; M[mt+'_lo']=(K[0],K[1],dict(k,ln=99)); M[mt+'_hi']=(K[0],K[1],dict(k,ln=-9))
    m=MB(7); ln=lambda y:(0 if y<yb else min(zl,(y-yb)/run*rise))+dado
    for top in(0,1):   # two strips meeting on the sloping line, so colour follows the stair exactly
        m.grid(lambda u,t:(lambda y:q(.0-.004*(1-top)*0,y,(ln(y)*(t) if top==0 else ln(y)+(H-ln(y))*t)))(-D+u*D),90,16,(mt+'_lo' if top==0 else mt+'_hi'),uv=lambda u,t,p:(p[1],p[2]))
    put(m.mesh(f'SM_{r.k}_StairWall'),c=r.c)
@view(48)
def stairE():
    r=RV(48,'stairE',[(515,412,'X1',0,0),(515,178,'X1',0,2.10),(645,178,'?',0,2.10),(420,268,'?',0,1.17),(700,295,'W',0,1.17),(957,145,'W','?',1.17),(420,460,'?','?',0)],'z_stairE',W=3.9,D=6.6,fix=dict(H=2.75,cz=2.35,cx=1.75,cy=-7.0,yaw=-.02,pitch=-.04,X1=1.75,f=1190),skip='LRBFZ')
    H=2.75; n,rise,run=12,.165,.28; W1=1.55; W=r.W; D=r.D; z0=.825; yb=-4.9; zl=z0+n*rise; o_=r.at(stairs(W1,n,rise,run,'stairconc','nosing',True),W1/2,yb,0,z0); HH=5.6; stairwalls(r,'z_stairE',W1,W,D,HH,yb,run,rise,n,zl,fop=(r.p['X1']+.05,r.p['X1']+1.05,2.1))
    m=MB(2); m.box((W,D-5.0+.1,z0),(W/2,-(D+5.0)/2,z0/2),'stairconc',b=.004); m.box((W1,yb+5.0+3.4,z0),(W1/2,(-5.0+yb)/2+.05,z0/2-.002),'stairconc',b=0) if 0 else None; r.at(m.mesh('SM_StairE_Platform'),0,0); s5=r.at(stairs(W-W1,5,rise,run,'stairconc','nosing'),W1+(W-W1)/2,-5.0+5*run,pi); m=MB(3); m.box((.12,3.36,3.4),(W1+.0,yb+1.7,0),'z_stairE_lo',b=0) if 0 else None
    xd=r.p['X1']; m=MB(3); 
    r.at(handrail([(W1-.06,yb+3.1*run,z0+3*rise),(W1-.06,yb+n*run-.05,zl-.05)],.95,.92,1,r=.028),0,0); o=(xd+.55)
    r.at(doorframe(1.0,2.1,'doorgreen'),o,-.0,pi); r.at(doorleaf(1.0,2.1,'doorgreen'),o+.44,-.08,-pi/2+.35,0); m=MB(5); m.box((.98,.01,2.05),(o,-.012,1.03),'backlitroom',b=0); None if ra.PLACE else (__import__('r4').bay(r,o,2.6,4.2,'z_stairE',win=(-.2,1.65,1.1,1.0,3,2),lamp=(0,2.0,46,(.8,.9,1.)),H=2.6),r.at('RadPanel',o,3.95,pi,0,1),r.at('BenchLong',o+.95,2.4,pi/2,0,1))
    m=MB(6); m.box((W-W1,1.6,.25),(W1+(W-W1)/2,-.8,H+.12),'soffit',b=.01); r.at(m.mesh('SM_StairE_LandingSoffit'),0,0); X,Y=o,-.55; r.at('TubeLight',X,Y,0,H); q=r.lamp(X,Y,H-.2,46,(.85,.95,1),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.1)
    r.cond([('F',o-.75,H-.12),('F',o-.75,1.3)],.018); r.cond([('F',o-.69,H-.12),('F',o-.69,1.3)],.018); r.wl('F',o-.72,'SwitchBox',0,z=1.25); r.cond([('F',o-.75,H-.12),('F',W-.05,H-.12),('R',.1,H-.12),('R',4.,H+.9)],.018)
    m=MB(1); P4=[r.w(*q)[:2] for q in((0,-D),(W,-D),(W,0),(0,0))]; poly(m,P4,0,'z_floor'); put(m.mesh('SM_StairE_Floor'),c=r.c); r.lamp(1.8,-5.,4.4,85,(.8,.88,1),kind='AREA',shape='RECTANGLE',size=2,size_y=2); r.fill(8); landingband(r,'z_stairE',W1,zl,HH); dolly(r,1.35,.45,-.12); r.cam.data.shift_x-=.115; return r
DEF('backlitroom','@flat',1,c='8494ad',emit=.55)
from r4 import *

