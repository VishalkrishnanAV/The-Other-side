"""contact sheet of props: every asset alone on a neutral floor. pc.py <out> <module> [name filter]"""
import sys; sys.path.insert(0,'/home/user/w/src')
from ra import *
import cv2
mod=sys.argv[2]; names=sys.argv[3:]; out=[]
for n,(f,k,_) in REG.items():
    if f.__module__!=mod or (names and n not in names): continue
    for v in range(k):
        try: me=P(n,v)
        except Exception as e: import traceback; print('ERR',n,v,repr(e)); traceback.print_exc(limit=-2); continue
        out.append((n,v))
print(len(out)); reset(); lib._h.clear(); setup(); S=bpy.context.scene; S.render.resolution_x=320; S.render.resolution_y=280; S.cycles.samples=16; S.render.use_persistent_data=False
S.world.node_tree.nodes['Background'].inputs[0].default_value=(.7,.75,.8,1); S.world.node_tree.nodes['Background'].inputs[1].default_value=.55
m=MB(1); m.quad([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],'white'); fl=put(m.mesh('fl')); L=light((2,2,4),'AREA',160,(1,.95,.9),size=1.5); C=None; T=[]
for n,v in out:
    o=put(P(n,v)); bb=np.array([c[:] for c in o.bound_box]); lo,hi=bb.min(0),bb.max(0); c=(lo+hi)/2; r=np.linalg.norm(hi-lo)/2; fl.location.z=lo[2]-.001; d=Vector((.75,1.25,.55)).normalized()*r*3.4; L.location=Vector(c)+Vector((-.8,1.1,1.6))*r*2.2; L.data.energy=130*r*r; L.data.size=r; L.rotation_euler=(Vector(c)-L.location).to_track_quat('-Z','Y').to_euler(); cm=cam('c',Vector(c)+d,c,40); f='/tmp/pc.png'; S.render.filepath=f; bpy.ops.render.render(write_still=True); a=cv2.imread(f); cv2.putText(a,f'{n}{v} {hi[0]-lo[0]:.2f}x{hi[1]-lo[1]:.2f}x{hi[2]-lo[2]:.2f} {len(o.data.polygons)}',(4,14),0,.38,(0,0,200),1); T.append(a); bpy.data.objects.remove(o)
while len(T)%6: T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+6]) for i in range(0,len(T),6)]),[1,88])
