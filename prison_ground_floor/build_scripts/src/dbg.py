import bpy,sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
def pick(c,px,py,W=1100,H=619):
    o=[x for x in bpy.data.objects if x.name.startswith('CAM_'+c)][0]; f=o.data.view_frame(scene=s); x,y=px/W,py/H
    tr,br,bl,tl=f; p=tl+(tr-tl)*x+(bl-tl)*y; d=(o.matrix_world.to_3x3()@p).normalized(); org=o.matrix_world.translation; out=[]
    for k in range(3):
        h=s.ray_cast(dg,org,d)
        if not h[0]: break
        out.append((h[4].name,h[4].data.materials[h[4].data.polygons[h[3]].material_index].name if h[4].type=='MESH' else '',round((h[1]-o.matrix_world.translation).length,2))); org=h[1]+d*.002
    print(c,px,py,out)
s.render.resolution_x,s.render.resolution_y=1100,619
for a in sys.argv[1:]: c,x,y=a.split(','); pick(c,int(x),int(y))
