"""release: used textures copied beside the .blend with relative paths. rel3.py <blend>  -> rel3/Prison_GroundFloor (one file) and rel3_git (same scenes in files under 100 MB)"""
import bpy,os,shutil,sys,json
F=sys.argv[1]; R='/home/user/w/rel3/Prison_GroundFloor/'; G='/home/user/w/rel3_git/'; os.makedirs(R+'textures',exist_ok=True); os.makedirs(G,exist_ok=True)
def openclean():
    bpy.ops.wm.open_mainfile(filepath=F)
def repath(copy):
    n=0
    for i in list(bpy.data.images):
        if i.source!='FILE' or i.packed_file: continue
        if not i.users: bpy.data.images.remove(i); continue
        p=bpy.path.abspath(i.filepath); b=os.path.basename(p)
        if copy and not os.path.exists(R+'textures/'+b): shutil.copy(p,R+'textures/'+b)
        i.filepath='//textures/'+b; n+=1
    return n
if 'split' not in sys.argv:
    openclean(); bpy.data.orphans_purge(do_recursive=True); print('images',repath(True)); names=[s.name for s in bpy.data.scenes]; main=max(bpy.data.scenes,key=lambda s:len(s.objects)).name; bpy.context.window.scene=bpy.data.scenes[main]
    st=dict(scenes=names,objects=len(bpy.data.objects),meshes=len(bpy.data.meshes),lights=sum(o.type=='LIGHT' for o in bpy.data.objects),materials=len(bpy.data.materials),cams=sum(o.type=='CAMERA' for o in bpy.data.objects),locked=len({o.name for o in bpy.data.objects if o.name.endswith('Door_LOCKED')}),tris=sum(len(m.loops)-2*len(m.polygons) for m in bpy.data.meshes)); json.dump(st,open('/home/user/w/stats3.json','w')); print({k:v for k,v in st.items() if k!='scenes'})
    bpy.ops.wm.save_as_mainfile(filepath=R+'Prison_GroundFloor.blend',compress=True,relative_remap=False)
else: openclean(); names=[q.name for q in bpy.data.scenes]; main=max(bpy.data.scenes,key=lambda q:len(q.objects)).name if 'Prison ground floor' not in names else 'Prison ground floor'
def split(tag,keep):
    openclean(); bpy.context.window.scene=bpy.data.scenes[keep[0]]
    K={o.name for q in keep for o in bpy.data.scenes[q].objects}
    for s in list(bpy.data.scenes):
        if s.name not in keep:
            bpy.data.batch_remove([o for o in s.objects if o.name not in K]); bpy.data.scenes.remove(s)
    bpy.data.orphans_purge(do_recursive=True); repath(False); p=G+f'Prison_GroundFloor_{tag}.blend'; bpy.ops.wm.save_as_mainfile(filepath=p,compress=True,relative_remap=False); return os.path.getsize(p)/1e6
print('floor',split('Interior',[main])); rest=[n for n in names if n!=main]
for n in rest: print(n,round(split(n.split(' ')[0],[n]),1),flush=True)
