import bpy,sys,time
a=sys.argv; res,sp=int(a[1]),int(a[2]); hide=a[3]=='open'; bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); s=bpy.context.scene
s.render.resolution_x=res; s.render.resolution_y=int(res*9/16); s.cycles.samples=sp; s.cycles.adaptive_threshold=.05; s.render.use_persistent_data=True; s.render.use_simplify=True; s.cycles.texture_limit_render='2048' if res>1100 else '1024'; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=93
if hide: 
    bpy.data.collections['05_ROOFS_CEILINGS'].hide_render=True
for q in [q for q in a[4:] if '__' in q]:
    g=q.split('__')[0]
    for c in bpy.data.collections:
        if c.name.startswith(g+'__'): c.hide_render=c.hide_viewport=c.name!=q
bpy.context.view_layer.update()
SFX=''.join('_'+q.split('__')[1] for q in a[4:] if '__' in q)
for c in [c for c in a[4:] if '__' not in c]:
    o=[x for x in bpy.data.objects if x.name.startswith('CAM_'+c)][0]; s.camera=o; t=time.time()
    if c=='00': s.render.resolution_y=int(res*.66); s.world.node_tree.nodes['Background'].inputs[1].default_value=2.5
    if c not in('00','17','18','19','20','13','24','38','39','27','37','32'):
        from mathutils import Vector
        p=o.matrix_world.translation; fw=o.matrix_world.to_3x3()@Vector((0,0,-1))
        for x in s.objects:
            if x.type=='CAMERA': continue
            d=(x.matrix_world.translation-p); big=x.type=='MESH' and max(x.dimensions)>15
            x.hide_render=not(x.type=='LIGHT' and x.data.type=='SUN' or big or d.length<(9 if x.type=='LIGHT' else 7) or (d.length<(34 if x.type=='LIGHT' else 48) and d.normalized().dot(fw)>.45))
    else:
        for x in s.objects: x.hide_render=False
    s.render.filepath=f'/home/user/w/rf/{o.name}{"_open" if hide else ""}{SFX}.jpg'; bpy.ops.render.render(write_still=True); print(o.name,round(time.time()-t),flush=True)
