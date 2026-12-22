"""numeric clearance checks: hatch, reach, room door sweeps, furniture overlaps, floating or sunk props"""
import bpy,math,itertools,numpy as np
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); O=bpy.data.objects
for c in bpy.data.collections: c.hide_viewport=False
bpy.context.view_layer.update()
def bb(o): P=[o.matrix_world@Vector(q) for q in o.bound_box]; return np.array([min(p[i] for p in P) for i in range(3)]),np.array([max(p[i] for p in P) for i in range(3)])
def hull(o): P=[o.matrix_world@Vector(q) for q in o.bound_box]; return [P[0].xy,P[4].xy,P[7].xy,P[3].xy],min(p.z for p in P),max(p.z for p in P)
def sat(A,B):
    d=9
    for Q in(A,B):
        for i in range(4):
            e=Q[(i+1)%4]-Q[i]
            if e.length<1e-6: continue
            n=Vector((-e.y,e.x)).normalized(); a=[n.dot(p) for p in A]; b=[n.dot(p) for p in B]; d=min(d,min(max(a),max(b))-max(min(a),min(b)))
    return d
m=O['A107_Meal'].dimensions; print('meal bowl',[round(x,3) for x in m],'hatch opening 0.340 x 0.150, clear',round(.34-m.x,3),round(.15-m.z,3))
def tip(o,y): V=[o.matrix_world@v.co for v in o.data.vertices if v.co.y>y and .7<v.co.z<.95]; return sum(V,Vector())/len(V)
a,b=O['TEST_Prisoner_RightHand'],O['TEST_Official_RightHand']; print('handshake palm gap',round((tip(a,.6)-tip(b,.6)).length,3))
pc=O['PlayableCard'].matrix_world.translation
for n in 'SNE': o=O['TEST_Player_'+n]; sh=o.matrix_world@Vector((.19,.1,1.0)); print('card reach',n,round((sh-pc).length,2))
floor=0; bad=[]; fl=[]
skipw=('SM_Mark','SM_Bay','SM_Decal','SM_Sign','SM_Room_','SM_RoomDoor','SM_Drain','SM_Straw','SM_AdmissionFoot','SM_Interrogation','SM_HoldingBars','SM_Shower','SM_Conduit','SM_CutString')
for c in bpy.data.collections:
    if not c.name.startswith('Room_'): continue
    L=[o for o in c.objects if o.type=='MESH' and not o.data.name.startswith(skipw)]; H=[(o,*hull(o)) for o in L]; D=[o for o in c.objects if o.type=='MESH' and o.data.name.startswith('SM_RoomDoor') and 'Frame' not in o.data.name]
    for (o,A,z0,z1),(p,B,w0,w1) in itertools.combinations(H,2):
        ov=min(z1,w1)-max(z0,w0)
        if ov>.04 and min(z0,w0)<.3 and abs(z0-w0)<.3:
            d=sat(A,B)
            if d>.05: bad.append((c.name[5:],o.data.name[3:],p.data.name[3:],round(d,2)))
    for d in D:
        h=d.matrix_world.translation
        for o,A,z0,z1 in H:
            if z0>1.9 or z1<.05: continue
            th=d.matrix_world.to_euler().z; op=1.42 if d.name.split('.')[0].endswith('_S') else -1.42
            pts=[Vector(h.xy)+Vector((math.cos(th-op*k/12),math.sin(th-op*k/12)))*rr for k in range(13) for rr in(.3,.6,.9,1.24)]
            ins=lambda p:all((A[(i+1)%4]-A[i]).cross(p-A[i])*((A[1]-A[0]).cross(A[2]-A[0]))>=0 for i in range(4))
            if any(ins(p) for p in pts): bad.append(('DOOR '+c.name[5:],d.name,o.data.name[3:]))
print(len(bad)); [print(*x) for x in bad]

print([(m.name,[round(x,2) for x in next(o for o in O if o.data==m).dimensions]) for m in bpy.data.meshes if m.name.startswith(('SM_WasteBin','SM_IssueCounter','SM_RifleRack','SM_Bench','SM_Shelving_A','SM_Lockers'))])
