import sys,os; sys.path.insert(0,'/home/user/w/src')
from vis import *
from a1 import *
import fin
for A in [int(a) for a in sys.argv[1:]]:
    reset(); lib._h.clear(); setup(); out=arm(A); S=bpy.context.scene
    for v,f in out.items(): S.camera=f.cam; S.render.resolution_x=957; S.render.resolution_y=538; bpy.context.view_layer.update(); vis(v); print('vis',v,flush=True)
