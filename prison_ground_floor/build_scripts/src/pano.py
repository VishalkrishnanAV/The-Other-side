import bpy,sys,time,math
from mathutils import Vector
a=sys.argv; W,sp=int(a[1]),int(a[2])
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); s=bpy.context.scene
s.render.resolution_x=W; s.render.resolution_y=W//2; s.cycles.samples=sp; s.cycles.adaptive_threshold=.05; s.render.use_persistent_data=True; s.render.use_simplify=True; s.cycles.texture_limit_render='2048'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=90
OUT={'18','24','05'}
for c in a[3:]:
    o=[x for x in bpy.data.objects if x.name.startswith('CAM_'+c)][0]; p=o.matrix_world.translation.copy(); fw=o.matrix_world.to_3x3()@Vector((0,0,-1)); t=time.time()
    d=bpy.data.cameras.new('P'); d.type='PANO'; d.panorama_type='EQUIRECTANGULAR'; d.clip_start=.02; n=bpy.data.objects.new('P'+c,d); s.collection.objects.link(n)
    n.location=p; n.rotation_euler=(math.pi/2,0,math.atan2(-fw.x,fw.y)); s.camera=n
    R=1e9 if c in OUT else (30 if c in('03',) else 14)
    for x in s.objects:
        if x.type=='CAMERA': continue
        big=x.type=='MESH' and max(x.dimensions)>15
        x.hide_render=not(big or (x.type=='LIGHT' and x.data.type=='SUN') or (x.matrix_world.translation-p).length<R)
    s.render.filepath=f'/home/user/w/pano/P{c}.jpg'; bpy.ops.render.render(write_still=True); print('PANO',c,o.name,tuple(round(v,2) for v in p),round(time.time()-t),flush=True)
