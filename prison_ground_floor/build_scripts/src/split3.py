"""same scenes as the release file, one per .blend, so that each stays under GitHub's 100 MB limit"""
import bpy,os
R='/home/user/w/rel3/Prison_GroundFloor/Prison_GroundFloor.blend'; G='/home/user/w/rel3_git/'; bpy.ops.wm.open_mainfile(filepath=R)
for s in bpy.data.scenes:
    tag='Interior' if s.name=='Prison ground floor' else s.name.replace(' ','_'); p=G+f'Prison_GroundFloor_{tag}.blend'
    bpy.data.libraries.write(p,{s},path_remap='NONE',compress=True); print('W',tag,round(os.path.getsize(p)/1e6,1),flush=True)
