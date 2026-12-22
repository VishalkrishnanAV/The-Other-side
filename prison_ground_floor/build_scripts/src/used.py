import bpy
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend')
bpy.ops.outliner.orphans_purge(do_recursive=True)
import os
U=sorted({os.path.basename(i.filepath) for i in bpy.data.images if i.source=='FILE'}); open('/home/user/w/used.txt','w').write('\n'.join(U)); print(len(U),sum(os.path.getsize('/home/user/w/out/textures/'+u) for u in U)/1e6)
