import bpy,os,glob,random,math
R='/home/user/w/rel/'
bpy.ops.wm.open_mainfile(filepath=R+'Prison_GroundFloor/Prison_GroundFloor.blend')
miss=[i.name for i in bpy.data.images if i.source=='FILE' and not os.path.exists(bpy.path.abspath(i.filepath))]; bad=[i.filepath for i in bpy.data.images if i.source=='FILE' and not i.filepath.startswith('//textures')]
print('images',len(bpy.data.images),'missing',miss,'nonrel',bad)
D=[o for o in bpy.data.objects if o.name.endswith('Door_LOCKED')]; F=[o for o in bpy.data.objects if o.data and o.type=='MESH' and o.data.name.startswith('SM_CellDoorFrame')]
import numpy as np
ang=[];dist=[]
for d in D:
    f=min(F,key=lambda f:(f.matrix_world.translation-d.matrix_world.translation).length); r=(f.matrix_world.inverted()@d.matrix_world); ang.append(math.degrees(abs(r.to_euler().z))); dist.append(r.translation.length)
print('doors',len(D),'frames',len(F),'angle to frame',min(ang),max(ang),'offset',min(dist),max(dist),'locked prop',sum(bool(d.get('locked')) for d in D),'unique cells',len({d.get('cell') for d in D}))
nomat=[m.name for m in bpy.data.meshes if not m.materials]; nouv=[m.name for m in bpy.data.meshes if not m.uv_layers]; print('nomat',nomat[:5],'nouv',nouv[:5])
xs=[o for o in bpy.data.objects if o.type=='MESH']; print('nan/zero scale',[o.name for o in xs if min(map(abs,o.scale))<1e-4])
bpy.ops.wm.read_factory_settings(use_empty=True)
