# contact sheets : python shot.py module out names...
import sys; sys.path.insert(0,'/home/user/w/src'); import importlib,time
from lib import *
def sheet(names,Pf,REG,out,cell=1.0,cols=7,res=1800,samples=24):
    s=bpy.context.scene; n=len(names); rows=math.ceil(n/cols); w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    from mathutils import Vector as Ve
    for i,(nm,v) in enumerate(names):
        t=time.time(); me=Pf(nm,v); o=bpy.data.objects.new(nm,me); s.collection.objects.link(o); bb=[Ve(c) for c in o.bound_box]; lo=Ve([min(c[k] for c in bb) for k in range(3)]); hi=Ve([max(c[k] for c in bb) for k in range(3)]); k=.86/max((hi-lo).length*.72,.01); o.scale=(k,)*3; c=(lo+hi)/2
        o.rotation_euler=(0,0,.5); 
        q=Ve(((i%cols)*1.,0,-(i//cols)*1.)); o.location=q-Euler((0,0,.5)).to_matrix()@(c*k)
        print(nm,v,len(me.polygons),[round(x,2) for x in hi-lo],round(time.time()-t,1),flush=True)
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(cols,rows); co=bpy.data.objects.new('c',cam); s.collection.objects.link(co); ctr=Ve(((cols-1)/2,0,-(rows-1)/2)); co.location=ctr+Ve((0,-20,9.3)); co.rotation_euler=(ctr-co.location).to_track_quat('-Z','Y').to_euler(); s.camera=co
    l=light((-3,-8,6),'SUN',2.6,(1,.93,.85),c=s.collection); l.rotation_euler=(.8,-.5,0); l.data.angle=.1
    s.render.resolution_x=res; s.render.resolution_y=int(res*rows/cols); s.cycles.samples=samples; s.cycles.use_denoising=True; s.view_settings.view_transform='AgX'; s.render.filepath=out; s.render.image_settings.file_format='JPEG'; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    reset(); mod=importlib.import_module(sys.argv[1]); L=[]
    for k,(f,n,_) in mod.REG.items():
        if len(sys.argv)>3 and k not in sys.argv[3:]: continue
        if getattr(f,'__module__','')!=sys.argv[1]: continue
        L+=[(k,v) for v in range(n)]
    sheet(L,mod.P,mod.REG,sys.argv[2])
