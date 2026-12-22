import bpy,csv,collections
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend')
w=csv.writer(open('/home/user/w/rel/Prison_GroundFloor_Assets/material_overrides.csv','w',newline='')); w.writerow(['object','model','slot','model_material','material_used_in_scene']); n=0
for o in sorted(bpy.data.objects,key=lambda o:o.name):
    if o.type!='MESH': continue
    for i,s in enumerate(o.material_slots):
        if s.link=='OBJECT' and s.material and s.material!=o.data.materials[i]: w.writerow([o.name,o.data.name,i,o.data.materials[i].name,s.material.name]); n+=1
print('overrides',n)
