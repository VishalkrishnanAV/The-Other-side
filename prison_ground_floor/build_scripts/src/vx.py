import bpy,os
for b in('Prison_GroundFloor','Prison_AssetLibrary'):
    bpy.ops.wm.open_mainfile(filepath=f'/tmp/ut/Prison_GroundFloor/{b}.blend'); I=[i for i in bpy.data.images if i.source=='FILE']
    print('V',b,len(bpy.data.objects),len(I),'missing',sum(not os.path.exists(bpy.path.abspath(i.filepath)) for i in I),'assets',sum(o.asset_data is not None for o in bpy.data.objects), bpy.path.abspath(I[0].filepath))
