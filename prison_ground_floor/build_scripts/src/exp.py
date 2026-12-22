import bpy,sys,os,re,json,csv
k,n=int(sys.argv[1]),int(sys.argv[2]); R='/home/user/w/rel/Prison_GroundFloor_Assets/'
bpy.ops.wm.open_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend'); import collections
try: bpy.ops.preferences.addon_enable(module='io_scene_fbx')
except Exception as e: print(e)
by=collections.defaultdict(list)
for o in bpy.data.objects:
    if o.type=='MESH': by[o.data.name].append(o)
rows=[]; sc=bpy.data.scenes.new('X'); bpy.context.window.scene=sc
for i,(mn,os_) in enumerate(sorted(by.items())):
    if i%n!=k: continue
    o=os_[0]; me=o.data; struct=len(os_)==1 and max(o.dimensions)>4.5; kind='Structure' if struct else 'Props'
    c=bpy.data.objects.new('exp',me); fn=re.sub(r'[^\w.-]','_',mn); fn=fn if fn.startswith('SM_') else 'SM_'+fn
    sc.collection.objects.link(c); old=me.name; c.name=fn; c.select_set(True); bpy.context.view_layer.objects.active=c
    if me.users>1 and struct: c.location=o.location
    d=R+kind; os.makedirs(d,exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=f'{d}/{fn}.fbx',use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',use_tspace=False,path_mode='STRIP',bake_anim=False,add_leaf_bones=False)
    rows.append((kind,fn,len(os_),len(me.loops)-2*len(me.polygons),*(round(v,2) for v in o.data.id_data and [max(p[a] for p in o.bound_box)-min(p[a] for p in o.bound_box) for a in range(3)]),' '.join(m.name for m in me.materials if m)))
    bpy.data.objects.remove(c)
json.dump(rows,open(f'/home/user/w/rows{k}.json','w')); print('ok',k,len(rows))
