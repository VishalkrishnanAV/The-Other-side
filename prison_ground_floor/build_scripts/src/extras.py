"""small assets the picture-by-picture checklist showed as missing. each is its own object, placed in the room frame of its view"""
import math,random,bpy
from p5 import *
from p7 import cloud
import ra
pi=math.pi
def scatter(name,mt,W,D,n,lo,hi,seed=1,pile=0.):
    """loose broken pieces over W x D, thicker toward the middle of the back edge (+Y)"""
    k=f'SM_{name}'; me=bpy.data.meshes.get(k)
    if me: return me
    R=random.Random(seed); m=MB(3000+seed)
    for i in range(n):
        s=lo*(hi/lo)**(R.random()**2.2); y=D*(1-R.random()**1.8 if not pile else R.gauss(.5,.17)); x=(R.random()-.5)*W if not pile else W*R.gauss(0,.18); z=s*.3+(pile*max(0,1-(2*x/W)**2-(2*y/D-1)**2)*R.random() if pile else 0)
        P=[]
        for a in range(6): t=a*pi/3+R.uniform(-.35,.35); q=s*R.uniform(.6,1.05); P.append((q*math.cos(t),q*math.sin(t)))
        h=s*R.uniform(.35,.8); m.push((x,y,z),(R.uniform(-.5,.5),R.uniform(-.5,.5),R.uniform(0,6.28))); V=[(p[0],p[1],-h/2) for p in P]+[(p[0]*R.uniform(.55,.95),p[1]*R.uniform(.55,.95),h/2*R.uniform(.6,1.1)) for p in P]; m.raw(V,[tuple(range(6))[::-1],tuple(range(6,12))]+[(a,(a+1)%6,(a+1)%6+6,a+6) for a in range(6)],mt); m.pop()
    return m.mesh(k)
def peel():
    k='SM_VegPeelings'; me=bpy.data.meshes.get(k)
    if me: return me
    R=random.Random(4); m=MB(3101)
    for i in range(46):
        a=R.uniform(0,6.28); q=.27*R.random()**.6; x,y=q*math.cos(a),q*math.sin(a); b=R.uniform(0,6.28); L=R.uniform(.05,.13); z=.03+.05*(1-q/.3)*R.random(); c=[(x+L*t*math.cos(b+1.3*t*s_),y+L*t*math.sin(b+1.3*t*s_),z+.030*math.sin(t*pi)+.01*R.random()) for s_ in(R.choice((-1,1)),) for t in(0,.25,.5,.75,1.)]
        m.tube(c,lambda t:.0095*math.sin(pi*min(max(t,.06),.94))+.001,R.choice(('cabbage2','cabbage2','radish','straw' if 'straw' in M else 'radish')),6,3)
    return m.mesh(k)
def strap():
    k='SM_ChairStrapLoose'; me=bpy.data.meshes.get(k)
    if me: return me
    m=MB(3102); w=.042
    f=lambda u,q:((u-.5)*w,.010+.012*math.sin(q*5)-(.09*(1-q*8) if q<.125 else 0),(0 if q<.125 else -(q-.125)*.40)+.004)
    m.grid(lambda u,q:f(1-u,q),4,40,'leather',uv=lambda u,q,p:(p[0]*4,p[2]*4)); m.grid(lambda u,q:(lambda p:(p[0],p[1]-.005,p[2]-.001))(f(u,q)),4,40,'leather',uv=lambda u,q,p:(p[0]*4,p[2]*4)); m.tube([(-.027,.022,-.30),(.027,.022,-.30),(.027,.022,-.345),(-.027,.022,-.345)],.0035,'steel',8,1,True); return m.mesh(k)
def glow(w):
    k=f'SM_DoorLightGap_{int(w*100)}'; me=bpy.data.meshes.get(k)
    if me: return me
    m=MB(3103); m.box((w,.012,.014),(0,0,.007),'glowcool',b=0); return m.mesh(k)
def drain_puddle(r,x,y,w,h): r.at(cloud('dampcloud',w,h,True),x,y,.2,.005)
def v10(r):
    c=[o for o in bpy.data.objects if o.type=='MESH' and o.data.name.startswith('SM_StrapChair') and o.name in bpy.context.scene.objects][-1]; bb=[c.matrix_world@__import__('mathutils').Vector(p) for p in c.bound_box]
    x,y=r.bk(422,254,'Z',.70)[:2]; r.at(strap(),x,y,-.2,.71); d=r.dr[0]; r.wl('R',d[1],glow(.86),z=.003,d=.06)
def v11(r): d=r.dr[0]; r.wl('F',d[1],glow(.80),z=.002,d=.05,s=(1,1,.35))
def v14(r): r.at(scatter('CoalSpill','coalm',.8,.5,120,.012,.045,3),.62,r.g(215,395)[1]+.35,pi/2,.86) 
def v15(r):
    for px,w in((362,1.1),(470,.9)): r.wl('L',r.on('L',px,238)[0],cloud('mosscloud',w,.55),z=1.06,d=.012)
def v17(r): r.at(scatter('PlasterRubble_Long','stone',4.2,.42,420,.004,.026,5),.44,-3.6,pi/2,0)
def v20(r): r.at(scatter('GrainSpill','grain',.7,.5,900,.002,.0045,6),*r.g(760,455),.3,.0)
def v22(r):
    r.at(peel(),*r.g(222,472),.2,.93); r.at(peel(),*r.g(445,400),.9,.60,s=.8); drain_puddle(r,*r.g(655,388),1.3,.6)
def v24(r):
    w=[r.on('F',x,155)[0] for x in(560,670,770)]
    for k,u in enumerate(w): r.wl('F',u,'Icicles',k%4,z=r.on('F',660,158)[1],d=.05,s=(.35,1,.28))
    for x,y in((252,444),(393,376),(470,344),(518,327)): r.at(scatter('SaltCrust','snowcap' if 'snowcap' in M else 'stone',.5,.16,260,.003,.014,7),*r.g(x,y,.17),0,.171)
def v21(r): r.wl('F',r.on('F',451,166)[0],'Icicles',1,z=r.on('F',451,168)[1],d=.05,s=(.40,1,.22)); r.at(scatter('IceCrust','ice',2.4,.18,420,.004,.022,8),r.W-.12,-1.7,-pi/2,0)
def v26(r):
    for px,z,v in((450,1.84,1),(655,1.84,1)): r.at('PaperPile',r.on('F',px,300)[0],-.42,.1,z,v,s=(1.1,1.1,4.))
X={10:v10,11:v11,14:v14,15:v15,17:v17,20:v20,21:v21,22:v22,24:v24,26:v26}
def extras(r,n):
    if n in X:
        try: X[n](r)
        except Exception as e: print('EXTRA',n,repr(e),flush=True)
