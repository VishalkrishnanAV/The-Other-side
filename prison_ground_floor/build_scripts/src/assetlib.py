import bpy,collections
bpy.ops.wm.open_mainfile(filepath='/home/user/w/rel/Prison_GroundFloor/Prison_GroundFloor.blend')
by=collections.defaultdict(list)
for o in bpy.data.objects:
    if o.type=='MESH': by[o.data.name].append(o)
keep=[]
for mn,L in sorted(by.items()):
    if len(L)==1 and max(L[0].dimensions)>4.5: continue
    keep.append(L[0].data)
sc=bpy.data.scenes.new('AssetLibrary'); sc.world=bpy.data.worlds[0]
for s in list(bpy.data.scenes):
    if s!=sc: bpy.data.scenes.remove(s)
bpy.data.batch_remove(list(bpy.data.objects)); bpy.data.batch_remove(list(bpy.data.collections))
x=y=0.;row=0.
for me in keep:
    n=me.name if me.name.startswith('SM_') else 'SM_'+me.name; o=bpy.data.objects.new(n,me); sc.collection.objects.link(o); b=o.bound_box; w=max(p[0] for p in b)-min(p[0] for p in b); d=max(p[1] for p in b)-min(p[1] for p in b)
    if x+w>60: x=0;y-=row+1;row=0
    o.location=(x-min(p[0] for p in b),y-max(p[1] for p in b),0); x+=w+.6; row=max(row,d); o.asset_mark(); o.asset_data.tags.new('prison'); o.asset_data.description='The Other Side, prison ground floor'
bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath='/home/user/w/rel/Prison_GroundFloor/Prison_AssetLibrary.blend',compress=True); print('LIB',len(keep))
