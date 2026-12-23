"""render atlas cameras inside the joined floor, atlas picture beside it. jr.py blend width spp out views..."""
import bpy,sys,cv2,numpy as np,time,os
f,w,sp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); vs=[int(v) for v in sys.argv[4:]]; bpy.ops.wm.open_mainfile(filepath=f); S=bpy.context.scene; os.makedirs('/home/user/w/jc',exist_ok=True); R=float(os.environ.get('NEAR','0'))
for v in vs:
    c=next(o for o in bpy.data.objects if o.type=='CAMERA' and o.name.startswith(f'V{v:02d}_')); S.camera=c; p=c.matrix_world.translation
    for o in S.objects:
        if o.type=='LIGHT': o.hide_render=(o.matrix_world.translation-p).length>(R or 45)
    S.render.resolution_x=w; S.render.resolution_y=int(w*941/1672); S.cycles.samples=sp; q=f'/home/user/w/jc/V{v:02d}'; S.render.filepath=q+'_r.jpg'; S.render.image_settings.file_format='JPEG'; S.render.use_persistent_data=True; t=time.time(); bpy.ops.render.render(write_still=True)
    a=cv2.imread(f'/home/user/atlas/im/V{v:02d}.jpg'); b=cv2.imread(q+'_r.jpg'); a=cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=3); cv2.imwrite(q+'.jpg',np.vstack([a,b]),[1,90]); print('VIEW',v,round(time.time()-t),flush=True)
