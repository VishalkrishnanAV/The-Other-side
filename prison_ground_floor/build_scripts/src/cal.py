"""tune lamp power per view until the small render is as bright as the atlas picture"""
import sys,os; sys.path.insert(0,'/home/user/w/src'); os.environ['ONE']='1'
from ra import *
import ra,cv2,io,contextlib,x3
lin=lambda q:float(((q.astype(float)/255)**2.2).mean())
for v in [int(a) for a in sys.argv[1:]]:
    a=cv2.imread(f'/home/user/atlas/im/V{v:02d}.jpg'); reset(); lib._h.clear(); setup()
    with contextlib.redirect_stdout(io.StringIO()): VIEWS[v]()
    S=bpy.context.scene; S.render.resolution_x=192; S.render.resolution_y=108; S.cycles.samples=24; S.render.filepath='/tmp/cal.png'; S.render.image_settings.file_format='PNG'; g=GAIN.get(str(v),1.)
    for i in range(3):
        bpy.ops.render.render(write_still=True); k=(lin(a)/lin(cv2.imread('/tmp/cal.png')))**.85; k=min(4,max(.3,k)); g*=k
        for o in bpy.data.objects:
            if o.type=='LIGHT': o.data.energy*=k
        if abs(k-1)<.05: break
    print('GAIN',v,round(g,2),flush=True)
    import fcntl
    with open('/tmp/gain.lock','w') as L_: fcntl.flock(L_,2); G_=json.load(open(GP)); G_[str(v)]=round(g,3); json.dump(G_,open(GP,'w'))
