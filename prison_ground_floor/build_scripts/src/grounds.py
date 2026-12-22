gc_=C['04_GROUNDS']; G=Frame((0,0),0,1,gc_)
_rects=[]   # flat pads under every building so snow never pokes through a floor
for g_ in range(10):
    a_=[Vector(p) for p in cells[g_*20]]; b_=[Vector(p) for p in cells[g_*20+10]]; al_=(a_[1]-a_[0]).normalized(); o_=(a_[0]+b_[0])/2; _rects.append((o_.x,o_.y,al_.x,al_.y,0,25.3,5.0))
for PP in arms.values():
    q0=((PP[0][0]+PP[8][0])/2,(PP[0][1]+PP[8][1])/2); q1=((PP[1][0]+PP[7][0])/2,(PP[1][1]+PP[7][1])/2)
    for u_,v_,hw in((q0,q1,2.0),(q1,((PP[2][0]+PP[3][0])/2,(PP[2][1]+PP[3][1])/2),2.4),(q1,((PP[5][0]+PP[6][0])/2,(PP[5][1]+PP[6][1])/2),2.4)): d_=(Vector(v_)-Vector(u_)); _rects.append((u_[0],u_[1],d_.normalized().x,d_.normalized().y,0,d_.length,hw))
_rects+=[((a+b)/2,c,0,1,0,d-c,(b-a)/2) for a,b,c,d in((90,105,34,56),(108,122,34,56),(48,62,-56,-34),(65,85,-56,-34),(88,104,-56,-34),(107,122,-56,-34))]
def terr(x,y): 
    dr=min(max(max(l0-((x-ox)*ax+(y-oy)*ay),((x-ox)*ax+(y-oy)*ay)-l1),abs(-(x-ox)*ay+(y-oy)*ax)-hw) for ox,oy,ax,ay,l0,l1,hw in _rects)
    q=mn.fractal(Vector((x*.06,y*.06,2)),1,2,4)*.16+mn.fractal(Vector((x*.5,y*.5,7)),1,2,3)*.03
    def rectd(x0,x1,y0,y1): return max(x0-x,x-x1,y0-y,y-y1)
    d=min(math.hypot(x,y)-15.5,rectd(14,108,-2.2,2.2),rectd(27,108,-23,23),dr); f=max(0,min(1,(d-.9)/4)); out=max(0,rectd(-66,128,-65,65)); return -.17+(q+.06)*f+out*.02+mn.fractal(Vector((x*.02,y*.02,4)),1,2,3)*min(1,out/15)*2.2
m=MB(120); m.grid(lambda u,v:(lambda x,y:(x,y,terr(x,y)))(-110+u*285,-108+v*216),400,304,'snow'); put(m.mesh('SM_Terrain_Snow'),c=gc_); log('terrain')
def track(name,x0,x1,y0,y1,z=.0,mat='mud',e=1.2,ruts=()):
    m=MB(121); L,W=x1-x0,y1-y0
    def f(u,v):
        x=x0-e+u*(L+2*e); y=y0-e+v*(W+2*e); d=min(x-x0,x1-x,y-y0,y1-y)+mn.fractal(Vector((x*.7,y*.7,3)),1,2,4)*.55; s=max(0,min(1,(d+.35)/.7)); zz=terr(x,y)
        rt=sum(-.05*math.exp(-((y-c)/.16)**2) if L>W else -.05*math.exp(-((x-c)/.16)**2) for c in ruts); return (x,y,(max(zz,-.12)+.055+z+mn.fractal(Vector((x*2.3,y*2.3,1)),1,2,3)*.02+rt)*s+(zz-.10)*(1-s))
    m.grid(f,max(8,int((L+2*e)/.3)),max(8,int((W+2*e)/.3)),mat); put(m.mesh(name),c=gc_)
track('SM_RollCallYard_Ground',48.5,86.5,34.5,55.5); track('SM_RollCallPath',75,79,23.3,34); track('SM_IntakeRoad',108.4,133,10.2,14.8,ruts=(11.6,13.4)); track('SM_VisitorsRoad',108.4,133,-14.8,-10.2,ruts=(-13.4,-11.6)); track('SM_DeliveryPath',49,53,-34,-23.3,ruts=(50.1,51.9)); track('SM_DeliveryCourt_Ground',48.5,61.5,-55.5,-34.5,ruts=(50.6,52.4)); track('SM_ServiceTrack',62,122,-33.4,-29.4,ruts=(-32.3,-30.5)); track('SM_NorthTrack',88,122,29,33.4,ruts=(30.3,32.1)); log('tracks')
# perimeter wall, coping, piers, wire
pw=coll('Perimeter',gc_); m=MB(130); PWH=5.6; bx=(-65,127,-64,64)
def pwall(a,b):
    wall(m,a,b,-.6,PWH,.5,(),'extconc','extconc',step=.8,ext=(.25,.25)); L=math.dist(a,b); an=math.atan2(b[1]-a[1],b[0]-a[0]); m.push((*a,0),(0,0,an)); n=int(L/8)
    k=max(1,int(L/4)); [m.box((L/k-.01,.72,.18),(L/k*(i+.5),0,PWH+.08),'conc',b=.02) for i in range(k)]
    [m.box((.7,.9,PWH-.1),(L/max(n,1)*i,0,PWH/2-.1),'extconc',b=.03) for i in range(n+1)]; m.pop()
    k=max(1,round(L/4)); [put(P('ConcertinaWire'),(a[0]+(b[0]-a[0])*(i+.5)/k,a[1]+(b[1]-a[1])*(i+.5)/k,PWH+.15),an,pw,s=(L/k/4,1,1)) for i in range(k)]
for a,b in(((-65,-64),(127,-64)),((127,64),(-65,64)),((-65,64),(-65,-64)),((127,-64),(127,-14.8)),((127,-10.2),(127,10.2)),((127,14.8),(127,64))): pwall(a,b)
put(m.mesh('SM_PerimeterWall'),c=pw)
for x,y in((-65,64),(10,64),(127,64),(-65,-64),(10,-64),(127,-64)): put(P('WatchTower'),(x,y,-.2),{(1,1):pi*1.5,(0,1):0}.get((x>100,y<0),0) if 0 else (0 if y>0 else pi),pw); l=light((x+(1.5 if x<100 else -1.5),y+(-2.2 if y>0 else 2.2),9.9),'SPOT',2600,(1,.88,.7),.12,LC,spot_size=.55,spot_blend=.35); tgt=Vector((rnd.uniform(-30,60) if abs(x-10)<1 else x*.55,y*.5,0)); l.rotation_euler=(tgt-l.location).to_track_quat('-Z','Y').to_euler()
i_=1.7; 
for x in np.arange(-63.3+2.5,125,5): [put(P('ElectricFence'),(x,s*62.3,-.15),0 if s<0 else pi,pw) for s in(-1,1)]
for y in np.arange(-62.3+2.5,62,5): 
    put(P('ElectricFence'),(-63.3,y,-.15),-pi/2,pw)
    if not (6.8<abs(y)<17.4): put(P('ElectricFence'),(125.3,y,-.15),pi/2,pw)
for cy in(12.5,-12.5):
    put(P('CompoundGateLeaf'),(127,cy-2.29,.0),pi/2+(0 if cy<0 else 1.1),pw); put(P('CompoundGateLeaf'),(127,cy+2.29,.0),-pi/2,pw); m=MB(131); [m.box((.9,.9,6.2),(127,cy+s*2.75,3.0),'extconc',b=.04) for s in(-1,1)]; m.box((.7,6.3,.6),(127,cy,5.2),'extconc',b=.04); put(m.mesh(f'SM_GateHouse_{"N" if cy>0 else "S"}'),c=pw); put(sign('stop',1.4),(127.36,cy,5.2),-pi/2,pw); put(P('FloodlightMast'),(121.5,cy+4.2,-.15),pi/2,pw); light((121.4,cy+3.4,7.3),'SPOT',2200,(1,.9,.74),.1,LC,spot_size=1.6,spot_blend=.6)
log('perimeter')
# outbuildings
def shed(key,x0,x1,y0,y1,front,H=4.2,ridge=1.7,opw=3.2,open_=0,win=True):
    c=coll('Out_'+key,gc_); m=MB(hash(key)%777); W,D=x1-x0,y1-y0; dc=W/2; op=[(dc-opw/2,dc+opw/2,0,3.3)]; w_=[(dc+s*(opw/2+(W/2-opw/2)/2)-.63,dc+s*(opw/2+(W/2-opw/2)/2)+.63,1.8,2.35) for s in(-1,1)] if win else []
    a,b=((x0,y0),(x1,y0)),((x1,y1),(x0,y1)); fr,bk=(a,b) if front=='S' else (b,a)
    wall(m,*fr,-.3,H,.3,op+w_,'block','extconc',ext=(.15,.15),step=.6); wall(m,*bk,-.3,H,.3,w_,'block','extconc',ext=(.15,.15),step=.6); sw=[(D*k-.63,D*k+.63,1.8,2.35) for k in(.2,.4,.6,.8)]; wall(m,(x1,y0),(x1,y1),-.3,H,.3,sw,'block','extconc',step=.6); wall(m,(x0,y1),(x0,y0),-.3,H,.3,sw,'block','extconc',step=.6); poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],0,'floor'); put(m.mesh(f'SM_{key}_Shell'),c=c)
    for (p,q),o_ in((fr,w_),(bk,w_),(((x1,y0),(x1,y1)),sw),(((x0,y1),(x0,y0)),sw)):
        F=Frame(p,math.atan2(q[1]-p[1],q[0]-p[0]),1,c); [F.put(P('CellWindow',int(k*7)%3),(a_+b_)/2,0,(zb+zt)/2) for k,(a_,b_,zb,zt) in enumerate(o_)]
    put(pitched(f'SM_{key}_Roof',D,W+.3,H+ridge,H),((x0+x1)/2,y0,0),pi/2,coll('Outbuilding_Roofs',RC)); m=MB(9)
    for y in np.arange(y0+1.5,y1,3.6): m.box((W,.12,.2),((x0+x1)/2,y,H-.1),'planks',b=.006); [m.rod(((x0+x1)/2+s*W/2,y,H),((x0+x1)/2,y,H+ridge-.15),.07,'planks',6) for s in(-1,1)]; m.rod(((x0+x1)/2,y,H),((x0+x1)/2,y,H+ridge-.15),.05,'planks',6)
    put(m.mesh(f'SM_{key}_Trusses'),c=c); fy=y0 if front=='S' else y1; F=Frame(((x0+x1)/2,fy),0 if front=='S' else pi,1,c); n=f'SM_ShedDoorLeaf_{int(opw*10)}'; me=bpy.data.meshes.get(n)
    if not me: mm=MB(4); steeldoor(mm,opw/2-.02,3.25,'rustpaint',False,3,.05); me=mm.mesh(n)
    put(me,F.w(-opw/2,-.1),F.a-1.75,c); put(me,F.w(opw/2,-.1),F.a+pi+(1.9 if key!='Generator' else .5),c); F.put(sign('room_'+key.lower(),1.1),0,-.165,3.75,pi)
    for y in np.linspace(y0+D*.25,y0+D*.75,2): put(P('CagedLamp'),((x0+x1)/2,y,H-.22),0,c); light(((x0+x1)/2,y,H-.55),e=170 if W<16 else 480,col=(1,.78,.52),r=.06,c=LC)
    light(F.w(0,-1.0,3.9),e=80,col=(1,.78,.5),r=.06,c=LC)
    for s in(1,-1): [put(P('Icicles',k%2),((x0+x1)/2+s*(W/2+.55),y0+1.4+k*2.5,H-.28),pi/2,coll('Outbuilding_Roofs',RC)) for k in range(int(D/2.5))]
    return c
c=shed('Workshop',90,105,34,56,'S'); O=lambda n,x,y,rz=0,v=0,z=0: put(P(n,v),(x,y,z),rz,c)
[O('Workbench',90.25,38+i*3.4,-pi/2) for i in range(5)]; [O('Workbench',104.75,39+i*3.4,pi/2) for i in range(4)]; O('SawnTimber',97,52,.05); O('SawnTimber',99.5,51,.2); [O('OilDrum',92+i*.65,55,0,i%3) for i in range(4)]; O('HandCart',97,45,.5); O('CastIronStove',97.5,55.2,pi); [O('WoodenCrate',101+i*.9,54.8,.1*i,i%3) for i in range(3)]; O('Shelving',94.5,55.85,pi,4)
c=shed('Transfer',108,122,34,56,'S',4.6,1.6,4.2); O('UtilityTruck',112.4,43.5,0); O('UtilityTruck',117.6,46,.04); [O('OilDrum',109+i*.62,55.2,0,i%3) for i in range(5)]; O('Workbench',121.75,52,pi/2); O('WoodenCrate',119.5,55,.1,0)
c=shed('Boiler',65,85,-56,-34,'N',5.2,2.2,3.6); [O('Boiler',70+i*5,-46,pi) for i in range(3)]; [light((70+i*5,-42.3,.8),e=45,col=(1,.36,.1),r=.15,c=LC) for i in range(3)]; O('CoalPile',82,-37.5,pi/2) if 0 else O('CoalPile',80.6,-52.8,0); O('HandCart',78.4,-39,.7); [O('CoalScuttle',72+i,-41.4) for i in range(3)]; O('Workbench',65.25,-40,-pi/2); [O('PipeStraight',67.5+i*2.5,-55.2,0,i%2,3.6) for i in range(7)]; O('ChimneyStack',75,-59.2,0,0,-.2); O('OilDrum',84,-36,0,1); O('Bench',66,-37,pi/2)
c=shed('Generator',88,104,-56,-34,'N'); [O('DieselGenerator',93,-50+i*4.5,0) for i in range(3)]; [O('Lockers',103.75,-52+i*2.6,pi/2,0) for i in range(2)]; O('Switchboard',103.75,-44,pi/2); O('Switchboard',103.75,-42.8,pi/2); O('Workbench',98.5,-55.75,0); [O('OilDrum',89+i*.62,-55,0,(i+1)%3) for i in range(5)]; put(sign('danger',.6),(103.83,-40.5,1.8),pi/2,c)
c=shed('Refuse',107,122,-56,-34,'N',3.8,1.4,4.2,win=False); [O('RefuseContainer',109.2+i*3.2,-52+j*5,.05*i) for i in range(4) for j in range(2)]; [O('WasteBin',109+i*.8,-36.5,i,i%2) for i in range(4)]; O('HandCart',117,-39,2.5)
c=coll('Out_DeliveryCourt',gc_); m=MB(140); [wall(m,a,b,-.4,2.6,.3,op,'extconc','extconc',step=.7,ext=(.15,.15)) for a,b,op in(((62,-34),(48,-34),[(9.2,12.8,0,2.6)]),((48,-34),(48,-56),[]),((48,-56),(62,-56),[]),((62,-56),(62,-34),[]))]; put(m.mesh('SM_DeliveryCourt_Walls'),c=c); O('UtilityTruck',51.5,-44,.02,0,-.1); O('CoalPile',58,-51,.2,0,-.1); O('CoalPile',57.6,-45.5,1.4,0,-.25); [O('WoodenCrate',59.5+(i%2)*.9,-36.5-(i//2)*.9,.1*i,i%3,-.1) for i in range(6)]; [O('OilDrum',55+i*.62,-35,0,i%3,-.1) for i in range(4)]; O('HandCart',56,-39.5,1,0,-.1); O('SackPile',60.5,-39.6,0,0,-.08); put(sign('room_delivery',1.1),(54.3,-33.83,2.2),0,c)
# roll-call yard
c=coll('Out_RollCallYard',gc_); O('Podium',67.5,57.6,pi,0,-.15); O('Flagpole',72.5,57.8,0,0,-.15); [O('FloodlightMast',x,y,0 if y<40 else pi,0,-.15) for x in(48,87) for y in(34,56)]
for x,y,tx,ty in((48,34,60,44),(87,34,75,44),(48,56,60,46),(87,56,75,46)): l=light((x,y,7.6),'SPOT',2400,(1,.9,.74),.1,LC,spot_size=1.5,spot_blend=.6); l.rotation_euler=(Vector((tx,ty,0))-l.location).to_track_quat('-Z','Y').to_euler()
m=MB(141); [m.box((.05,.05,1.25),(x,y,.35),'iron',b=.004) for x in np.arange(48,87.1,3) for y in(33.8,)if not 74<x<80]; [m.box((L,.02,.05),(x,33.8,z),'iron',b=.002) for x,L in((61,26),(83.5,7)) for z in(.4,.85)]; put(m.mesh('SM_RollCallRail'),c=c); m=MB(142); [m.quad([(50+i*2.4-.04,36,-.045),(50+i*2.4+.04,36,-.045),(50+i*2.4+.04,54,-.045),(50+i*2.4-.04,54,-.045)],'white') for i in range(16)] if 0 else None
# heating main from boiler house to the east building and hub, poles
hp=coll('Heating_and_Power',gc_)
for i in range(2): put(P('SteamPipeRun'),(69.5,-28.0-i*0,-.15),0,hp) if 0 else None
for i in range(6): put(P('SteamPipeRun'),(68-i*6+0,-27.6,-.15),0,hp)
put(P('SteamPipeRun'),(71.5,-30.6,-.15),pi/2,hp); put(P('SteamPipeRun'),(34.8,-24.4,-.15),pi/2,hp,s=(.55,1,1))
for x in range(-40,121,20):
    for y in(29.6,-60): 
        if y>0 and x<20 : continue
        put(P('PowerPole',(x//20)%2),(x,y,-.1),0,hp); (y>0 and x<120 or y<0 and x<120) and put(P('OverheadWires'),(x,y,-.1),0,hp)
for x,y,rz,v in((29,-23.45,0,0),(34,-23.45,0,1),(41,-23.45,0,2),(58,-23.45,0,0),(66,-23.45,0,1),(86,-23.45,0,2),(93,-23.45,0,0),(101,-23.45,0,1),(31,23.45,pi,0),(38,23.45,pi,2),(46,23.45,pi,1),(58,23.45,pi,0),(66,23.45,pi,1),(88,23.45,pi,2),(97,23.45,pi,0),(103,23.45,pi,1),(108.45,4,pi/2+pi,0),(108.45,-4,-pi/2,1),(108.45,18,-pi/2,2),(26.55,8,pi/2,0),(26.55,16,pi/2,1),(26.55,-8,pi/2,2),(26.55,-17,pi/2,0)): 
    # drift faces away from the wall it leans on
    put(P('Snowdrift',v),(x,y,-.16),{0:0,pi:pi}.get(rz,pi/2 if x>100 else -pi/2),coll('Snow',gc_))
for x in np.arange(28.3,107,2.5): [put(P('Icicles',int(x)%2),(x,s*23.42,HT+.2),0,coll('Snow',gc_)) for s in(-1,1)]
for x in np.linspace(-60,122,30): [put(P('Snowdrift',int(x)%3),(x,s*63.72,-.18),0 if s>0 else pi,coll('Snow',gc_)) for s in(-1,1)]
for x,y,rz in((104,24.2,0),(29,24.6,1),(45,-25,.3),(83,26,2)): [put(P('OilDrum',i),(x+i*.62,y,-.15),i,gc_) for i in range(3)]
put(P('UtilityTruck'),(114,12.2,-.06),-pi/2-.03,gc_,'Transfer_Truck_Intake')
m=MB(150)   # exterior steel stair on the east building's north face
for k in range(20): m.box((1.1,.27,.02),(0,k*.27,.2+k*.2),'iron',b=.001)
for s in(-1,1): L=math.hypot(5.2,3.9); m.box((.05,L,.2),(s*.57,2.6,2.15),'iron',(math.atan2(3.9,5.2),0,0),b=.003); m.rod((s*.57,0,1.2),(s*.57,5.2,5.1),.02,'iron',10); [m.rod((s*.57,k*1.04,.2+k*.78),(s*.57,k*1.04,1.2+k*.78),.016,'iron',8) for k in range(6)]
m.box((1.3,1.3,.05),(0,5.9,4.05),'iron'); rail(m,[(-.6,5.4,4.08),(-.6,6.5,4.08),(.6,6.5,4.08)]); [m.rod((s*.57,6.4,0),(s*.57,6.4,4.05),.045,'iron',10) for s in(-1,1)]; put(m.mesh('SM_ExteriorSteelStair'),(50.6-7.2,24.05,-.15),-pi/2,gc_)
