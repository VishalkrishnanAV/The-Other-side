import sys,os; sys.path.insert(0,'/home/user/w/src'); os.environ['ONE']='1'
from ra import *
vs=[int(a) for a in sys.argv[3:]]; res,sp=int(sys.argv[1]),int(sys.argv[2])
import cv2
import x3
for v in vs:
    reset(); lib._h.clear(); t=time.time(); setup(); 
    try: VIEWS[v]()
    except KeyError as e:
        if 'fit' in str(e): continue
        raise
    S=bpy.context.scene
    S.render.resolution_x=res; S.render.resolution_y=int(res*941/1672); S.cycles.samples=sp; f=f'/home/user/w/cmp/V{v:02d}'; S.render.filepath=f+'_r.jpg'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=92; t1=time.time(); bpy.ops.render.render(write_still=True)
    a=cv2.imread(f'/home/user/atlas/im/V{v:02d}.jpg'); b=cv2.imread(f+'_r.jpg'); a=cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=3); cv2.imwrite(f+'.jpg',np.vstack([a,b]),[1,88]); g=lambda q:[round(float(x)) for x in q.reshape(-1,3).mean(0)[::-1]]; print('VIEW',v,'atlas',g(a),'render',g(b),'build',round(t1-t),'render',round(time.time()-t1),flush=True)
