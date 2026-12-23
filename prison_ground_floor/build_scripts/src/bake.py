"""bake every procedural material used in the final file to PBR maps. bake.py blend k n -> rel3/textures_baked/T_<material>_{BaseColor,Roughness,Metallic,Normal}.jpg
wall materials are baked on an upright 3 x 3 m panel so the paint line stays at its real height, everything else on a 2 x 2 m panel (small props 1 x 1 m)"""
import bpy,sys,os,numpy as np,cv2,math,json,time
f,k,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); AL='alpha' in sys.argv; O='/home/user/w/rel3/Prison_GroundFloor_Assets/Textures/'; os.makedirs(O,exist_ok=True); N=1024
bpy.ops.wm.open_mainfile(filepath=f); used=sorted({s.material.name for o in bpy.data.objects if o.type=='MESH' for s in o.material_slots if s.material}); print('materials',len(used))
if 'base' in sys.argv: AL=False; used=[u for u in(['M_W%02d'%i for i in range(1,19)]+['M_wingwall']) if u in bpy.data.materials]
if AL: used=[u for u in used if bpy.data.materials[u].use_nodes and any(q.type=='BSDF_PRINCIPLED' and q.inputs['Alpha'].links for q in bpy.data.materials[u].node_tree.nodes)]; print('see-through',len(used))
S=bpy.data.scenes.new('BAKE'); bpy.context.window.scene=S; S.render.engine='CYCLES'; S.cycles.samples=4; S.cycles.use_denoising=False; S.render.bake.margin=0; S.render.bake.use_selected_to_active=False
def panel(sz,up):
    G=33; V=[];F=[]
    for j in range(G):
        for i in range(G): x,y=i/(G-1)*sz,j/(G-1)*sz; V.append((x,0,y) if up else (x,y,0))
    F=[(j*G+i,j*G+i+1,(j+1)*G+i+1,(j+1)*G+i) for j in range(G-1) for i in range(G-1)]; me=bpy.data.meshes.new('panel'); me.from_pydata(V,[],F); uv=me.uv_layers.new(name='UVMap'); u2=me.uv_layers.new(name='Bake')
    for l in me.loops: v=V[l.vertex_index]; a,b=v[0],v[2] if up else v[1]; uv.data[l.index].uv=(a,b); u2.data[l.index].uv=(a/sz,b/sz)
    o=bpy.data.objects.new('panel',me); S.collection.objects.link(o); uv.active_render=True; me.uv_layers.active=u2; return o
P={(3.,True):panel(3.,True),(2.,False):panel(2.,False),(1.,False):panel(1.,False)}
def tile(a,horiz_only):
    b=N//8; w=np.linspace(0,1,b)[None,:,None]; a=a.astype(np.float32); c=a.copy(); c[:,:b]=a[:,:b]*w+a[:,-b:]*(1-w); a=c[:,:N-b]   # cross faded edges so the map repeats
    if not horiz_only: w=w.transpose(1,0,2); c=a.copy(); c[:b]=a[:b]*w+a[-b:]*(1-w); a=c[:N-b]
    return cv2.resize(a,(N,N),interpolation=cv2.INTER_AREA if a.shape[0]>N else cv2.INTER_LINEAR)
rows=[]
for i,mn in enumerate(used):
    if i%n!=k: continue
    m=bpy.data.materials[mn]; t=time.time()
    if not m.use_nodes: continue
    nt=m.node_tree; b=next((q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'),None)
    if not b: continue
    wall=mn.startswith('M_z_') and not 'floor' in mn; key=(3.,True) if wall else (2.,False) if any(s in mn for s in('floor','snow','slush','ground','hill','roof','concrete','stone')) else (1.,False)
    o=P[key]; o.data.materials.clear(); o.data.materials.append(m); [q.select_set(False) for q in S.objects]; o.select_set(True); bpy.context.view_layer.objects.active=o
    for q in P.values(): q.hide_render=q is not o
    out=next(q for q in nt.nodes if q.type=='OUTPUT_MATERIAL'); im=bpy.data.images.new('bk',N,N,float_buffer=True); im.colorspace_settings.name='Non-Color'; tx=nt.nodes.new('ShaderNodeTexImage'); tx.image=im; nt.nodes.active=tx; em=nt.nodes.new('ShaderNodeEmission'); old=out.inputs[0].links[0].from_socket
    def grab(): a=np.empty(N*N*4,np.float32); im.pixels.foreach_get(a); return a.reshape(N,N,4)[::-1,:,:3]
    met=0; al=b.inputs['Alpha']; asrc=al.links[0].from_socket if al.links else None
    if asrc: nt.links.remove(al.links[0]); al.default_value=1.
    for ch,sock in([] if AL and '@' in mn else [('Opacity','Alpha')] if AL else [])+[('BaseColor','Base Color'),('Roughness','Roughness'),('Metallic','Metallic')]:
        s=b.inputs[sock]; src=asrc if ch=='Opacity' else s.links[0].from_socket if s.links else None
        if ch=='Metallic' and not s.links and s.default_value<.01: continue
        for l in list(em.inputs[0].links): nt.links.remove(l)
        if src: nt.links.new(src,em.inputs[0])
        else: v=s.default_value; em.inputs[0].default_value=tuple(v) if ch=='BaseColor' else (v,v,v,1)
        nt.links.new(em.outputs[0],out.inputs[0]); bpy.ops.object.bake(type='EMIT'); a=tile(grab(),wall)
        if ch=='BaseColor': a=np.clip(a,0,1); a=np.where(a<=.0031308,a*12.92,1.055*a**(1/2.4)-.055)
        elif ch=='Metallic': met=1
        a=(np.clip(a,0,1)*255+.5).astype(np.uint8); cv2.imwrite(f'{O}T_{mn[2:]}_{ch}.jpg',a[...,::-1] if ch=='BaseColor' else a[...,0],[1,92])
    nt.links.new(old,out.inputs[0]); S.render.bake.normal_space='TANGENT'; bpy.ops.object.bake(type='NORMAL'); a=tile(grab(),wall)*2-1; a/=np.linalg.norm(a,axis=2,keepdims=True)+1e-6; cv2.imwrite(f'{O}T_{mn[2:]}_Normal.jpg',((a*.5+.5)*255+.5).astype(np.uint8)[...,::-1],[1,94])
    nt.nodes.remove(tx); nt.nodes.remove(em); bpy.data.images.remove(im); e=b.inputs['Emission Strength'].default_value if 'Emission Strength' in b.inputs else 0
    rows.append((mn,key[0],'vertical, not tileable up and down' if wall else 'tileable',round(float(e),2))); print(mn,round(time.time()-t,1),flush=True)
json.dump(rows,open(f'/home/user/w/bake{"b" if "base" in sys.argv else "a" if AL else ""}{k}.json','w')); print('done',len(rows))
