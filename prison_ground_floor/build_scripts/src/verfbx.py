import bpy,glob,json,sys
k=int(sys.argv[1]); exp={r[1]:r for i in range(3) for r in json.load(open(f'/home/user/w/rows{i}.json'))}; fs=sorted(glob.glob('/home/user/w/rel/Prison_GroundFloor_Assets/*/*.fbx'))[k::3]; bad=[]
bpy.ops.wm.read_factory_settings(use_empty=True)
for f in fs:
    b=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f); n=[o for o in bpy.data.objects if o not in b]; t=sum(len(o.data.loops)-2*len(o.data.polygons) for o in n); nm=f.split('/')[-1][:-4]; e=exp[nm]; dm=[round(max((o.matrix_world@__import__('mathutils').Vector(p))[a] for o in n for p in o.bound_box)-min((o.matrix_world@__import__('mathutils').Vector(p))[a] for o in n for p in o.bound_box),2) for a in range(3)]
    if t!=e[3] or max(abs(x-y) for x,y in zip(dm,e[4:7]))>.02 : bad.append((nm,t,e[3],dm,e[4:7]))
    bpy.data.batch_remove(n); bpy.data.batch_remove(list(bpy.data.meshes))
print('FBX',len(fs),'bad',len(bad),bad[:4])
