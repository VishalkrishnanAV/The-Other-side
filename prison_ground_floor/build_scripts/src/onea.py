import sys,os; sys.path.insert(0,'/home/user/w/src')
from ra import *
from a1 import *
import x1,x2,x3,fin
import cv2
res,sp=int(sys.argv[1]),int(sys.argv[2]); keep=[int(a) for a in sys.argv[4:]]
for A in [int(a) for a in sys.argv[3].split(',')]:
    reset(); lib._h.clear(); t=time.time(); setup(); out=arm(A); S=bpy.context.scene; print('ARM',A,'build',round(time.time()-t),'objs',len(S.objects),flush=True)
    for v,f in out.items():
        if keep and v not in keep: continue
        S.camera=f.cam; S.render.resolution_x=res; S.render.resolution_y=int(res*941/1672); S.cycles.samples=sp; q=f'/home/user/w/cmp/V{v:02d}'; S.render.filepath=q+'_r.jpg'; S.render.image_settings.file_format='JPEG'; t1=time.time(); bpy.ops.render.render(write_still=True)
        a=cv2.imread(f'/home/user/atlas/im/V{v:02d}.jpg'); b=cv2.imread(q+'_r.jpg'); a=cv2.resize(a,(b.shape[1],b.shape[0]),interpolation=3); cv2.imwrite(q+'.jpg',np.vstack([a,b]),[1,88]); g=lambda q:[round(float(x)) for x in q.reshape(-1,3).mean(0)[::-1]]; print('VIEW',v,'atlas',g(a),'render',g(b),round(time.time()-t1),flush=True)
