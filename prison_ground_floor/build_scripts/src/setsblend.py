"""one .blend holding every atlas view as its own scene. Assets are shared between scenes, every asset stays a separate object"""
import sys; sys.path.insert(0,'/home/user/w/src')
import os; os.environ['ONE']='1'
from ra import *
import x3
from a1 import arm
import fin
out=sys.argv[1]; vs=[int(a) for a in sys.argv[2:]] or None
TITLES={int(l.split('|')[0]):l.strip().split('|')[1] for f in(1,2,3) for l in open(f'/home/user/w/chk/inv{f}.txt') if l[0].isdigit()}
reset(); lib._h.clear(); first=bpy.context.scene; print('window',bpy.context.window)
def newscene(name):
    s=bpy.data.scenes.new(name); s.unit_settings.system='METRIC'
    if bpy.context.window: bpy.context.window.scene=s
    return s
def tidy(s,v):
    s.render.resolution_x,s.render.resolution_y=1672,941; s.cycles.samples=128
    s['atlas_view']=v
for v in sorted(VIEWS):
    if vs and v not in vs or 33<=v<=47: continue
    s=newscene(f'V{v:02d} {TITLES.get(v,"")}'[:60]); setup(); assert bpy.context.scene==s; VIEWS[v](); tidy(s,v); print(v,len(s.objects),flush=True)
for A in range(1,6):
    if vs and 30+3*A not in vs: continue
    s=newscene(f'Arm A{A} fork and galleries'); setup(); o=arm(A); s.camera=list(o.values())[0].cam; tidy(s,min(o)); print('A',A,len(s.objects),flush=True)
bpy.data.scenes.remove(first)
print(len(bpy.data.objects),len(bpy.data.meshes),len(bpy.data.materials))
bpy.ops.wm.save_as_mainfile(filepath=out,compress=True); print(os.path.getsize(out)/1e6)
