import bpy,sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); s=bpy.context.scene; bpy.data.collections['05_ROOFS_CEILINGS'].hide_viewport=True; dg=bpy.context.evaluated_depsgraph_get()
def down(x,y,n=3):
    o=Vector((x,y,30)); out=[]
    for k in range(n):
        h=s.ray_cast(dg,o,Vector((0,0,-1)))
        if not h[0]: break
        out.append((h[4].name,h[4].data.materials[h[4].data.polygons[h[3]].material_index].name if h[4].data.materials else '',round(h[1].z,2),round(h[2].z,2))); o=h[1]-Vector((0,0,.002))
    print('HIT',x,y,out)
W=205;px=lambda X,Y:(31+(X-500)*W/1000,(330-Y)*W/1000)
for a in((560,391),(700,391),(279,215),(897,519),(465,464),(556,425),(350,265)): down(*px(*a))
print('HIT',[ (l.name,tuple(round(v,1) for v in l.location),l.data.energy) for l in bpy.data.objects if l.type=='LIGHT' and -14<l.location.y<-11][:12])
# overlap audit : sample camera heights inside each named camera
