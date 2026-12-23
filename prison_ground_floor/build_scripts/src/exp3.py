"""every distinct mesh of the final file as its own FBX. exp3.py blend k n"""
import bpy,sys,os,re,json,collections
f,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R='/home/user/w/rel3/Prison_GroundFloor_Assets/'
bpy.ops.wm.open_mainfile(filepath=f)
try: bpy.ops.preferences.addon_enable(module='io_scene_fbx')
except Exception as e: print(e)
by=collections.defaultdict(list)
for o in bpy.data.objects:
    if o.type=='MESH' and len(o.data.polygons): by[o.data.name].append(o)
sc=bpy.data.scenes.new('X'); bpy.context.window.scene=sc; rows=[]
for i,(mn,os_) in enumerate(sorted(by.items())):
    if i%n!=k: continue
    o=os_[0]; me=o.data; B=[max(p[a] for p in o.bound_box)-min(p[a] for p in o.bound_box) for a in range(3)]; struct=len(os_)==1 and max(B)>4.5; kind='Structure' if struct else 'Props'; fn=re.sub(r'[^\w.-]','_',mn); fn=fn if fn.startswith('SM_') else 'SM_'+fn
    c=bpy.data.objects.new(fn,me); sc.collection.objects.link(c); c.select_set(True); bpy.context.view_layer.objects.active=c
    if struct: c.matrix_world=o.matrix_world.copy()
    os.makedirs(R+kind,exist_ok=True); bpy.ops.export_scene.fbx(filepath=f'{R}{kind}/{fn}.fbx',use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',use_tspace=False,path_mode='STRIP',bake_anim=False,add_leaf_bones=False)
    sn=o.users_scene[0].name if o.users_scene else ''; rows.append((kind,fn,len(os_),len(me.loops)-2*len(me.polygons),*[round(v,3) for v in B],sn,' '.join(m.name for m in me.materials if m))); bpy.data.objects.remove(c)
json.dump(rows,open(f'/home/user/w/rows3_{k}.json','w')); print('ok',k,len(rows))
