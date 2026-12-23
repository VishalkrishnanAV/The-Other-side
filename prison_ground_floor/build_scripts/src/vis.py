"""vis.py <views>: casts a 320x180 grid of rays from each view's camera and lists every placed asset with its visible pixels -> vis/Vnn.json"""
import sys,os; sys.path.insert(0,'/home/user/w/src'); os.environ['ONE']='1'
from ra import *
import x3
from bpy_extras.object_utils import world_to_camera_view as w2c
def vis(v,W=320,H=180):
    S=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get(); C=S.camera; cd=C.data; M_=C.matrix_world; fr=cd.view_frame(scene=S); o=M_.translation; R={}
    x0,x1=min(p.x for p in fr),max(p.x for p in fr); y0,y1=min(p.y for p in fr),max(p.y for p in fr); z=fr[0].z
    for j in range(H):
        for i in range(W):
            d=(M_.to_3x3()@Vector((x0+(x1-x0)*(i+.5)/W,y1-(y1-y0)*(j+.5)/H,z))).normalized(); p=o.copy(); 
            for _ in range(6):
                h,q,n,fi,ob,mx=S.ray_cast(dg,p,d)
                if not h: break
                m=ob.data.materials; mi=ob.data.polygons[fi].material_index if fi<len(ob.data.polygons) else 0; mn=m[mi].name if mi<len(m) and m[mi] else ''
                if any(k in mn.lower() for k in('glass','decal','cloud','stain','M_K')) : p=q+d*.002; continue
                r=R.setdefault(ob.name,[0,i,j,i,j]); r[0]+=1; r[1]=min(r[1],i); r[2]=min(r[2],j); r[3]=max(r[3],i); r[4]=max(r[4],j); break
    out=[]
    for ob in S.objects:
        if ob.type!='MESH' or ob.hide_render: continue
        q=[w2c(S,C,ob.matrix_world@Vector(c)) for c in ob.bound_box]; f=[a for a in q if a.z>0]
        inn=bool(f) and max(a.x for a in f)>0 and min(a.x for a in f)<1 and max(a.y for a in f)>0 and min(a.y for a in f)<1
        bb=[round(957*max(0,min(a.x for a in f))),round(538*(1-min(1,max(a.y for a in f)))),round(957*min(1,max(a.x for a in f))),round(538*(1-max(0,min(a.y for a in f))))] if inn else None
        out.append((ob.name,R.get(ob.name,[0])[0],bb))
    json.dump(out,open(f'/home/user/w/vis/V{v:02d}.json','w'))
if __name__=='__main__':
    os.makedirs('/home/user/w/vis',exist_ok=True)
    for v in [int(a) for a in sys.argv[1:]]:
        reset(); lib._h.clear(); setup()
        try: VIEWS[v]()
        except Exception as e: print('ERR',v,repr(e)); continue
        S=bpy.context.scene; S.render.resolution_x=957; S.render.resolution_y=538; bpy.context.view_layer.update(); t=time.time(); vis(v); print('vis',v,round(time.time()-t),flush=True)
