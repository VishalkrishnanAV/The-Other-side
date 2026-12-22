w=bpy.data.worlds.new('W_WinterDusk'); S.world=w; nt=w.node_tree or (setattr(w,'use_nodes',True) or w.node_tree); N=nt.nodes; L=nt.links; N.clear()
o=N.new('ShaderNodeOutputWorld'); b=N.new('ShaderNodeBackground'); tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); rp=N.new('ShaderNodeValToRGB'); nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.2; nz.inputs['Detail'].default_value=6; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.55
L.new(tc.outputs['Generated'],sp.inputs[0]); L.new(sp.outputs[2],rp.inputs[0]); L.new(tc.outputs['Generated'],nz.inputs['Vector']); L.new(rp.outputs[0],mx.inputs[6]); L.new(nz.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],b.inputs[0]); L.new(b.outputs[0],o.inputs[0]); e=rp.color_ramp.elements; e[0].position=.0; e[0].color=(.34,.36,.41,1); e[1].position=.65; e[1].color=(.10,.145,.23,1); b.inputs[1].default_value=1.7
s=light((0,0,60),'SUN',.9,(.72,.82,1.0),c=LC); s.rotation_euler=(math.radians(58),0,math.radians(-35)); s.data.angle=.25; s.name='Sun_Overcast'
def cam(name,p,t,lens=20,ortho=None):
    d=bpy.data.cameras.new(name); d.lens=lens; d.clip_end=1600; d.clip_start=.03; o=bpy.data.objects.new(name,d); C['07_CAMERAS'].objects.link(o); o.location=p; o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    if ortho: d.type='ORTHO'; d.ortho_scale=ortho
    return o
q=[Vector(p) for p in cells[106]]; al=(q[1]-q[0]).normalized(); ot=(q[3]-q[0]).normalized(); L_=lambda x,y,z:(*(q[0]+al*x+ot*y),z)
cam('CAM_01_CellA107',L_(2.2,.25,1.70),L_(.80,2.05,.45),15); cam('CAM_02_CellA107_Door',L_(.95,2.9,1.55),L_(1.7,0,1.0),17)
a=[Vector(p) for p in cells[100]]; b_=[Vector(p) for p in cells[110]]; o_=(a[0]+b_[0])/2; al2=(a[1]-a[0]).normalized(); n2=Vector((-al2.y,al2.x)); GL=lambda x,y,z:(*(o_+al2*x+n2*y),z)
cam('CAM_03_Gallery_A3b',GL(.75+.4,.25,1.62),GL(14,-.05,1.35),20); cam('CAM_04_Gallery_A3b_Door107',GL(15.6,-.75,1.6),GL(18.4,1.2,1.25),20); cam('CAM_05_Hub',(11.6,-6.3,1.75),(-2,2.2,1.5),18); cam('CAM_06_Post01',(4.6,-2.3,1.65),(-5,1.2,1.2),18); cam('CAM_07_GateA',(16.0,-.7,1.62),(25,.3,1.45),20)
cam('CAM_08_GuardRoom',(36.9,8.4,1.7),(31.5,2.6,.9),19); cam('CAM_09_Interrogation',(55.0,9.6,1.65),(59.5,5.2,1.0),19); cam('CAM_10_Kitchen',(38.8,-9.9,1.7),(28.5,-5.2,1.0),19); cam('CAM_11_BathHall',(54.2,-10.2,1.65),(61.5,-3.4,1.2),19); cam('CAM_12_Visiting',(94.2,-9.9,1.7),(85.5,-4.0,.9),19); cam('CAM_13_RoundHall',(69.2,-.9,1.7),(80,1.0,1.6),20); cam('CAM_14_Exam',(94.2,2.8,1.7),(85,8.2,.9),19); cam('CAM_15_Laundry',(61.2,-14.9,1.7),(55,-20.5,1.1),19); cam('CAM_16_Armoury',(48.3,2.9,1.7),(41.5,8.6,1.0),19)
cam('CAM_17_Aerial',(150,-120,78),(24,-2,0),32); cam('CAM_18_Yard',(50,35,1.7),(76,55,3.0),22); cam('CAM_19_LightCourt',(-52,-1.2,1.8),(-22,4.5,2.4),20); cam('CAM_20_IntakeGate',(122.4,8.6,1.8),(107,14.2,2.0),22); cam('CAM_21_Boiler',(83,-36,1.8),(70,-48,1.6),20); cam('CAM_22_Admission',(103.8,9.9,1.7),(98,3,1.2),20); cam('CAM_23_Property',(60.8,14.9,1.7),(55,20.5,1.1),20); cam('CAM_24_CentralHall',(28.5,.7,1.65),(60,-.2,1.5),24); cam('CAM_00_PlanView',(31,0,190),(31,0,0),35,205)
cam('CAM_25_Workshop',(91.0,35.2,1.7),(101,53,.9),20); cam('CAM_26_Transfer',(121.2,35.4,1.7),(111,51,1.0),20); cam('CAM_27_GraveSite',(63.6,41.6,1.65),(68.2,45.4,.0),24); cam('CAM_28_CardTable',(31.7,4.95,1.45),(33.6,4.4,.76),30); cam('CAM_29_ContactTable',(83.9,-5.35,1.45),(86.3,-3.3,.85),26); cam('CAM_30_Hatch',L_(2.38,1.55,1.05),L_(1.95,0,.88),28); cam('CAM_31_Refuse',(108.2,-35.2,1.7),(118,-50,1.0),20); cam('CAM_32_Delivery',(60.5,-35.6,1.75),(51.5,-48,.8),22)
def ccam(nm,num):
    q_=[Vector(p) for p in cells[num-1]]; A_=(q_[1]-q_[0]).normalized(); O_=(q_[3]-q_[0]).normalized(); W_=lambda x,y,z:(*(q_[0]+A_*x+O_*y),z); cam(nm,W_(2.2,.25,1.7),W_(.8,2.05,.45),15)
ccam('CAM_33_Cell034',34); ccam('CAM_34_Cell075',75); ccam('CAM_35_Cell148',148); cam('CAM_36_A107_Drawing',L_(1.0,1.45,1.0),L_(2.42,1.42,.86),24); cam('CAM_37_YardFence',(60,37,1.7),(20,64,4),24); cam('CAM_38_HallReverse',(104,.4,1.65),(60,0,1.5),24); cam('CAM_39_Drawing_InjuredHeight',(69.2,.4,.62),(80,.3,1.0),20)
bpy.data.objects['CAM_39_Drawing_InjuredHeight'].name='CAM_39_RoundHall_InjuredHeight'
bpy.data.objects['CAM_00_PlanView'].rotation_euler=(0,0,0)
S.camera=bpy.data.objects['CAM_03_Gallery_A3b']; R=S.render; R.resolution_x=1920; R.resolution_y=1080; cy=S.cycles; cy.samples=512; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.02; cy.use_denoising=True; cy.max_bounces=8; cy.diffuse_bounces=4; cy.glossy_bounces=4; cy.transmission_bounces=6; cy.transparent_max_bounces=12; cy.sample_clamp_indirect=6; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.use_light_tree=True; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=.35
for o in list(bpy.data.objects):   # structural pieces were authored in world space: give each a real pivot
    if o.type=='MESH' and o.data.users==1 and o.location.length<1e-6 and o.parent is None:
        co=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); lo,hi=co.min(0),co.max(0); c=np.array([(lo[0]+hi[0])/2,(lo[1]+hi[1])/2,0],np.float32)
        if abs(c).max()>.5: o.data.vertices.foreach_set('co',(co-c).ravel()); o.data.update(); o.location=c.tolist()
# marks : make every one face the open side of its wall, and list any that has lost its wall
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); thin=('SM_Mark','SM_Bay','SM_Decal','SM_Number'); flip=0; lost=[]
def ray(p,d,mx=.06):
    p=Vector(p); t=0
    while t<mx:
        h=S.ray_cast(dg,p,d,distance=mx-t)
        if not h[0]: return None
        t+=(h[1]-p).length+1e-4
        if not (h[4] and h[4].data and h[4].data.name.startswith(thin)): return t
        p=h[1]+d*1e-4
    return None
for o in bpy.data.objects:
    if o.type!='MESH' or not o.data.name.startswith(('SM_Mark','SM_Bay')): continue
    M_=o.matrix_world; fl=o.data.name.endswith('_F'); d=(M_.to_3x3()@(Vector((0,0,1)) if fl else Vector((0,-1,0)))).normalized(); bb=[Vector(q) for q in o.bound_box]; lo_,hi_=bb[0],bb[6]; bk=fr=0
    for u_ in(.2,.5,.8):
        for v_ in(.25,.5,.75):
            p=M_@Vector((lo_.x+(hi_.x-lo_.x)*u_,lo_.y+(hi_.y-lo_.y)*v_ if fl else 0,0 if fl else lo_.z+(hi_.z-lo_.z)*v_)); bk+=ray(p-d*.0004,-d) is not None; fr+=ray(p+d*.0004,d) is not None
    if not fl and fr>bk: o.rotation_euler.z+=pi; flip+=1; bk,fr=fr,bk
    if bk<5: lost.append((o.name,[round(c,2) for c in o.location],bk,fr))
print('marks flipped',flip,'without support',len(lost),lost[:40])
# test actions : kept with the file, not assigned, so the scene rests in its arrival state
def act(o,name,keys,path='rotation_euler',i=0):
    base=getattr(o,path)[i]
    for fr_,v_ in keys: getattr(o,path)[i]=base+v_; o.keyframe_insert(path,index=i,frame=fr_)
    a_=o.animation_data.action; a_.name=name; a_.use_fake_user=True; o.animation_data.action=None; getattr(o,path)[i]=base; o['test_actions']=(o.get('test_actions','')+' '+name).strip()
O_=bpy.data.objects; act(O_['Cell_107_FoodFlapLatch'],'TEST_A107_Latch_Turn',[(1,0),(8,pi/2)],i=1); act(O_['Cell_107_FoodFlap'],'TEST_A107_Flap_Open',[(8,0),(22,math.radians(92)),(26,math.radians(88))]); act(O_['Cell_107_SlideBolt'],'TEST_A107_Bolt_Slide',[(1,0),(14,-.09)],'location',0); act(O_['Cell_107_Door_LOCKED'],'TEST_A107_Door_Swing',[(14,0),(58,-math.radians(100))],i=2); act(O_['GateA_LeafN_Closed'],'TEST_GateA_LeafN_Open',[(1,0),(90,-1.35)],i=2); act(O_['PlayableCard'],'TEST_Card_Play',[(1,0),(10,.05),(18,0)],'location',2)
for cn,on in STATES.items(): c_=bpy.data.collections[cn]; c_.hide_render=c_.hide_viewport=not on
C['09_BLOCKING_TESTS'].hide_render=C['09_BLOCKING_TESTS'].hide_viewport=True
S['project']='The Other Side - Chapter 1 - Prison ground floor'
st={'objects':len(bpy.data.objects),'meshes':len(bpy.data.meshes),'unique_tris':sum(len(m.loops)-2*len(m.polygons) for m in bpy.data.meshes),'scene_tris':sum(len(o.data.loops)-2*len(o.data.polygons) for o in bpy.data.objects if o.type=='MESH'),'lights':sum(o.type=='LIGHT' for o in bpy.data.objects),'cell_doors':sum('Door_LOCKED' in o.name for o in bpy.data.objects),'cells':len([c for c in bpy.data.collections if c.name.startswith('Cell_') and c.name[5:].isdigit()]),'materials':len(bpy.data.materials)}
print(st); json.dump(st,open('/home/user/w/stats.json','w'))
os.makedirs('/home/user/w/out',exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath='/home/user/w/out/Prison_GroundFloor.blend',compress=True); bpy.ops.file.make_paths_relative(); bpy.ops.wm.save_mainfile(compress=True)
