import json,csv,glob,re
src=open('/home/user/w/src/lib.py').read()
R='/home/user/w/rel/'; rows=sorted(r for i in range(3) for r in json.load(open(f'/home/user/w/rows{i}.json')))
A=R+'Prison_GroundFloor_Assets/'
w=csv.writer(open(A+'asset_list.csv','w',newline='')); w.writerow('folder,asset,placed_in_scene,triangles,size_x_m,size_y_m,size_z_m,materials'.split(','))
for r in rows: 
    if re.match('SM_(Sign|Decal|Number)_',r[1]): r[0]='Signs_Decals'
    w.writerow(r)
import bpy
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend')
w=csv.writer(open(A+'material_textures.csv','w',newline='')); w.writerow(['material','texture_files'])
for m in sorted(bpy.data.materials,key=lambda m:m.name):
    if m.node_tree: w.writerow([m.name,' '.join(sorted({n.image.filepath.split('/')[-1] for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image}))])
