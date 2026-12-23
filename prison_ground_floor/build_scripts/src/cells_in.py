"""brings the 200 finished cells and the story states of version 2 into the joined floor"""
import bpy,re,json,math,numpy as np
from mathutils import Vector,Matrix
V2='/home/user/w/rel/Prison_GroundFloor/Prison_GroundFloor.blend'; CELLS=json.load(open('/home/user/w/cells.json'))
def bring(top,scene):
    with bpy.data.libraries.load(V2) as (a,b): b.collections=[n for n in a.collections if re.fullmatch(r'Cell_\d{3}|Cell_Ceilings|06_LIGHTS|08_STORY_STATES',n)]
    C={re.sub(r'\.\d+$','',c.name):c for c in b.collections}; T=bpy.data.collections; cc=top['07_CELLS']; q=[np.array(p) for p in CELLS[100]]; al=(q[1]-q[0])/np.linalg.norm(q[1]-q[0]); A,B=np.mean(np.array(CELLS[100]),0),np.mean(np.array(CELLS[106]),0); sh=Vector((*(A-B),0)); print('swap of 101 and 107 moves them',round(sh.length,2),'m')
    move=lambda o,v:setattr(o,'location',o.location+v) if o.parent is None else None; gone=0
    for n in range(1,201):
        c=C[f'Cell_{n:03d}']; cc.children.link(c)
        for o in list(c.objects):
            if re.match(rf'Cell_{n:03d}_(Door|FoodFlap|SlideBolt)',o.name): bpy.data.objects.remove(o); gone+=1
            elif n in(101,107): move(o,sh if n==107 else -sh)
    # the corridor side of each cell is the new gallery wall, so the old front wall goes
    bpy.context.view_layer.update(); done=set(); cut=0
    for n in range(1,201):
        o=next(o for o in C[f'Cell_{n:03d}'].objects if o.name.startswith(f'Cell_{n:03d}_Shell'))
        if o.data.name in done: continue
        done.add(o.data.name); q=[np.array(v,float) for v in CELLS[n-1]]; ot=(q[3]-q[0])/np.linalg.norm(q[3]-q[0]); s=sh if n==107 else -sh if n==101 else Vector((0,0,0)); M=o.matrix_basis; me=o.data; V=np.array([(M@v.co)[:2] for v in me.vertices])-np.array(s[:2]); d=(V-q[0])@ot; dr=bpy.data.objects[f'Cell_{n:03d}_Door_LOCKED'].matrix_world.translation; dd=(np.array(dr[:2])-q[0])@ot; d=d if dd<1.6 else np.linalg.norm(q[3]-q[0])-d
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); F=[f for f in bm.faces if all(d[v.index]<.16 for v in f.verts) and max(v.co.z for v in f.verts)<3.0]; cut+=len(F); bmesh.ops.delete(bm,geom=F,context='FACES'); bm.to_mesh(me); bm.free()
    print('shells',len(done),'front faces removed',cut,'old doors removed',gone)
    c=T.new('Cell ceilings'); cc.children.link(c)
    for o in list(C['Cell_Ceilings'].objects):
        n=int(re.search(r'\d{3}',o.name)[0]); c.objects.link(o); n in(101,107) and move(o,sh if n==107 else -sh)
    P=[np.array(p) for p in CELLS]; c=T.new('Cell lights'); cc.children.link(c); k=0
    for o in C['06_LIGHTS'].objects:
        xy=np.array(o.matrix_basis.translation[:2])
        for i,p in enumerate(P):
            m=p.mean(0)
            if np.linalg.norm(xy-m)<2.6 and all(-.3<(xy-p[0])@((p[j]-p[0])/np.linalg.norm(p[j]-p[0]))<np.linalg.norm(p[j]-p[0])+.6 for j in(1,3)): c.objects.link(o); k+=1; i in(100,106) and move(o,sh if i==106 else -sh); break
    print('cell lights',k); st=C['08_STORY_STATES']; ST={re.sub(r'\.\d+$','',s.name):s for g in st.children for s in g.children}
    for g in list(st.children): top['08_STORY_STATES'].children.link(g)
    for n,s in ST.items():
        if n.startswith('A107'): [move(o,sh) for o in s.objects]
    return ST,sh
def bbc(obs):
    bpy.context.view_layer.update(); P=[o.matrix_world@Vector(c) for o in obs for c in o.bound_box]; return Vector([(min(p[i] for p in P)+max(p[i] for p in P))/2 for i in(0,1)]+[min(p.z for p in P)])
def states(ST,S):
    O=bpy.data.objects; own=lambda o,c:([k.objects.unlink(o) for k in list(o.users_collection)],c.objects.link(o))
    # guard room : the pictured table is the card game
    t=O['Guard_CardTable']; tp=t.matrix_world.translation.copy(); rz=t.matrix_world.to_euler().z; room=t.users_collection[0]
    for n in('GuardRoom__01_CardGame',): [bpy.data.objects.remove(o) for o in list(ST[n].objects)]
    for o in list(room.objects):
        if o.type=='MESH' and re.match(r'SM_(Thermos|EnamelMug|CardStack|PlayingCard|CupRing)',o.name): own(o,ST['GuardRoom__01_CardGame'])
    M=Matrix.Translation((tp.x,tp.y,.79-.76))@Matrix.Rotation(rz,4,'Z')@Matrix.Translation((-33.5,-4.45,0))
    for n in('GuardRoom__02_AlarmHeard_HandsDown','GuardRoom__03_Abandoned'):
        for o in ST[n].objects:
            if o.parent is None: o.matrix_world=M@o.matrix_basis
    t=O['Visit_ContactTable']; tp=t.matrix_world.translation
    for n in('Visiting__02_SecondVisit_WrappedDish','Visiting__03_AfterVisit_EmptyPlace'): b=bbc(ST[n].objects); [setattr(o,'location',o.location+Vector((tp.x-b.x,tp.y-b.y,.795-b.z))) for o in ST[n].objects if o.parent is None]
    L=[o for o in O if o.name.startswith('SM_GateLeafA')]; [bpy.data.objects.remove(o) for n in ST if n.startswith('GateA') for o in list(ST[n].objects)]; L.sort(key=lambda o:-o.matrix_world.translation.y)
    for n,ang in(('GateA__02_Escort_NorthLeafOpen',(-1.45,0)),('GateA__03_Alarm_BothLeavesAjar',(-.5,.38))):
        for o,a,nm in zip(L,ang,'NS'): q=o.copy(); q.name=f'GateA_Leaf{nm}_{n[7:9]}'; ST[n].objects.link(q); q.rotation_euler.z+=a
    for o,nm in zip(L,'NS'): own(o,ST['GateA__01_Closed']); o.name=f'GateA_Leaf{nm}_Closed'
    for n,s in ST.items(): s.hide_render=s.hide_viewport=not re.search(r'__01_',n)
    print('gate leaves',len(L)); return ST
