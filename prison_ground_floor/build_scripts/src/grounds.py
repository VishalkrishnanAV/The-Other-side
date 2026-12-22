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
DIG=(65.7,69.3,43.8,46.5)   # hole left in the yard; one of three exchangeable ground pieces fills it
indig=lambda x,y,e=0:DIG[0]-e<x<DIG[1]+e and DIG[2]-e<y<DIG[3]+e
m=MB(120); m.grid(lambda u,v:(lambda x,y:(x,y,-3. if indig(x,y,.72) else terr(x,y)))(-110+u*285,-108+v*216),400,304,'snow'); put(m.mesh('SM_Terrain_Snow'),c=gc_); log('terrain')
def track(name,x0,x1,y0,y1,z=.0,mat='yard',e=1.2,ruts=(),paths=(),rw=.16,hole=False):
    m=MB(121); L,W=x1-x0,y1-y0
    def f(u,v):
        x=x0-e+u*(L+2*e); y=y0-e+v*(W+2*e); d=min(x-x0,x1-x,y-y0,y1-y)+mn.fractal(Vector((x*.7,y*.7,3)),1,2,4)*.55; s=max(0,min(1,(d+.35)/.7)); zz=terr(x,y)
        rt=sum(-.05*math.exp(-((y-c)/rw)**4) if L>W else -.05*math.exp(-((x-c)/rw)**4) for c in ruts)+(-.055*math.exp(-(min(pdist(x,y,Q) for Q in paths)/rw)**4) if paths else 0); return (x,y,(max(zz,-.12)+.055+z+mn.fractal(Vector((x*2.3,y*2.3,1)),1,2,3)*.02+rt)*s+(zz-.10)*(1-s))
    st=.3 if not paths else .2; m.grid(f,max(8,int((L+2*e)/st)),max(8,int((W+2*e)/st)),mat)
    if hole is not False:   # remove the faces over the grave site, remembering the edge so the state pieces meet it exactly
        VV=np.concatenate(m.v); q=0; F_,M_,U_=[],[],[]; X_=[];Y_=[]
        for fc,mm in zip(m.f,m.m):
            n=len(fc); c_=[sum(VV[i][a] for i in fc)/n for a in(0,1)]
            if indig(*c_): X_+=[VV[i][0] for i in fc]; Y_+=[VV[i][1] for i in fc]
            else: F_.append(fc); M_.append(mm); U_+=m.uv[q:q+n]
            q+=n
        m.f,m.m,m.uv=F_,M_,U_; hole.update(x0=min(X_),x1=max(X_),y0=min(Y_),y1=max(Y_),f=f,e=e,L=L,W=W,x=x0,y=y0)
    put(m.mesh(name),c=gc_)
def pdist(x,y,Q):
    d=9.
    for (ax,ay),(bx_,by_) in zip(Q,Q[1:]): vx,vy=bx_-ax,by_-ay; t=max(0,min(1,((x-ax)*vx+(y-ay)*vy)/max(1e-9,vx*vx+vy*vy))); d=min(d,math.hypot(x-ax-t*vx,y-ay-t*vy))
    return d
YH={}; track('SM_RollCallYard_Ground',48.5,86.5,34.5,55.5,hole=YH); track('SM_RollCallPath',75,79,23.3,34); track('SM_IntakeRoad',108.4,133,10.2,14.8,ruts=(11.6,13.4)); track('SM_VisitorsRoad',108.4,133,-14.8,-10.2,ruts=(-13.4,-11.6)); track('SM_DeliveryPath',49,53,-34,-23.3,ruts=(50.1,51.9),rw=.24); arc=lambda cx,cy_,r_,a0,a1:[(cx+r_*math.cos(t),cy_+r_*math.sin(t)) for t in np.linspace(a0,a1,10)]
track('SM_DeliveryCourt_Ground',48.5,61.5,-55.5,-34.5,rw=.24,paths=[[(50.6,-33.5),(50.6,-49)]+arc(53.4,-49,2.8,pi,pi*1.62),[(52.4,-33.5),(52.4,-48.2)]+arc(53.9,-48.2,1.5,pi,pi*1.62),[(52.4,-44),(55.6,-40.6),(57.6,-40)],[(50.6,-41),(54.6,-38.9),(57.4,-38.3)]]); track('SM_ServiceTrack',62,122,-33.4,-29.4,ruts=(-32.3,-30.5)); track('SM_NorthTrack',88,122,29,33.4,ruts=(30.3,32.1)); log('tracks')
SC=coll('Snow',gc_)
def bank(name,pts,h=.34,w=.55):   # shovelled ridge : lumpy, thrown to one side
    m=MB(146); L_=[math.dist(p_,q_) for p_,q_ in zip(pts,pts[1:])]; T_=sum(L_)
    def f(u,v):
        d=u*T_; i=0
        while i<len(L_)-1 and d>L_[i]: d-=L_[i]; i+=1
        p_,q_=pts[i],pts[i+1]; t=d/L_[i]; x,y=p_[0]+(q_[0]-p_[0])*t,p_[1]+(q_[1]-p_[1])*t; nx,ny=-(q_[1]-p_[1])/L_[i],(q_[0]-p_[0])/L_[i]; o_=(v-.5)*2*w; x+=nx*o_; y+=ny*o_
        k=max(0,1-(o_/w)**2)*min(1,u*T_/.5,(1-u)*T_/.5); return (x,y,terr(x,y)-.10+k*(h+.10)*(1+.55*mn.fractal(Vector((x*2.2,y*2.2,5)),1,2,4)))
    m.grid(f,int(T_/.09),16,'snow'); put(m.mesh(name),c=SC)
# perimeter wall, coping, piers, wire
pw=coll('Perimeter',gc_); m=MB(130); PWH=5.6; bx=(-65,127,-64,64)
def pwall(a,b):
    wall(m,a,b,-.6,PWH,.5,(),'extform','extform',step=.8,ext=(.25,.25)); L=math.dist(a,b); an=math.atan2(b[1]-a[1],b[0]-a[0]); m.push((*a,0),(0,0,an)); n=int(L/8)
    k=max(1,int(L/4)); [m.box((L/k-.01,.72,.18),(L/k*(i+.5),0,PWH+.08),'conc',b=.02) for i in range(k)]
    [m.box((.7,.9,PWH-.1),(L/max(n,1)*i,0,PWH/2-.1),'extform',b=.03) for i in range(n+1)]; m.pop()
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
    wall(m,*fr,-.3,H,.3,op+w_,'blockraw','blockraw',ext=(.15,.15),step=.6); wall(m,*bk,-.3,H,.3,w_,'blockraw','blockraw',ext=(.15,.15),step=.6); sw=[(D*k-.63,D*k+.63,1.8,2.35) for k in(.2,.4,.6,.8)]; wall(m,(x1,y0),(x1,y1),-.3,H,.3,sw,'blockraw','blockraw',step=.6); wall(m,(x0,y1),(x0,y0),-.3,H,.3,sw,'blockraw','blockraw',step=.6); poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],0,'floor'); put(m.mesh(f'SM_{key}_Shell'),c=c)
    for (p,q),o_ in((fr,w_),(bk,w_),(((x1,y0),(x1,y1)),sw),(((x0,y1),(x0,y0)),sw)):
        F=Frame(p,math.atan2(q[1]-p[1],q[0]-p[0]),1,c); [F.put(P('CellWindow',int(k*7)%3),(a_+b_)/2,0,(zb+zt)/2) for k,(a_,b_,zb,zt) in enumerate(o_)]
    put(pitched(f'SM_{key}_Roof',D,W+.3,H+ridge,H),((x0+x1)/2,y0,0),pi/2,coll('Outbuilding_Roofs',RC)); m=MB(9)
    for y in np.arange(y0+1.5,y1,3.6): m.box((W,.12,.2),((x0+x1)/2,y,H-.1),'planks',b=.006); [m.rod(((x0+x1)/2+s*W/2,y,H),((x0+x1)/2,y,H+ridge-.15),.07,'planks',6) for s in(-1,1)]; m.rod(((x0+x1)/2,y,H),((x0+x1)/2,y,H+ridge-.15),.05,'planks',6)
    put(m.mesh(f'SM_{key}_Trusses'),c=c); fy=y0 if front=='S' else y1; F=Frame(((x0+x1)/2,fy),0 if front=='S' else pi,1,c); n=f'SM_ShedDoorLeaf_{int(opw*10)}'; me=bpy.data.meshes.get(n)
    if not me: mm=MB(4); steeldoor(mm,opw/2-.02,3.25,'rustpaint',False,3,.05); me=mm.mesh(n)
    put(me,F.w(-opw/2,-.1),F.a-1.75,c); put(me,F.w(opw/2,-.1),F.a+pi+(1.9 if key!='Generator' else .5),c); F.put(sign('room_'+key.lower(),1.1),0,-.165,3.75,pi)
    for y in np.linspace(y0+D*.25,y0+D*.75,2): put(P('CagedLamp'),((x0+x1)/2,y,H-.22),0,c); light(((x0+x1)/2,y,H-.55),e=430 if W<16 else 560,col=(1,.78,.52),r=.06,c=LC)
    light(F.w(0,-1.0,3.9),e=80,col=(1,.78,.5),r=.06,c=LC)
    ri=random.Random(len(key)*7)
    for s in(1,-1):
        for k in range(ri.choice([2,3])): put(P('Icicles',ri.randrange(4)),((x0+x1)/2+s*(W/2+.55),y0+ri.uniform(1.4,D-1.4),H-.28),pi/2,coll('Outbuilding_Roofs',RC))
    return c
c=shed('Workshop',90,105,34,56,'S'); O=lambda n,x,y,rz=0,v=0,z=0: put(P(n,v),(x,y,z),rz,c)
[O('Workbench',90.25,38+i*3.4,-pi/2) for i in range(5)]; [O('Workbench',104.75,39+i*3.4,pi/2) for i in range(4)]; O('SawnTimber',97,52,.05); O('SawnTimber',99.5,51,.2); [O('OilDrum',92+i*.65,55,0,i%3) for i in range(4)]; O('HandCart',97,45,.5); O('CastIronStove',97.5,55.2,pi); [O('WoodenCrate',101+i*.9,54.8,.1*i,i%3) for i in range(3)]; O('Shelving',94.5,55.85,pi,4)
c=shed('Transfer',108,122,34,56,'S',4.6,1.6,4.2); O('UtilityTruck',112.4,43.5,0); O('UtilityTruck',117.6,46,.04); [O('OilDrum',109+i*.62,55.2,0,i%3) for i in range(5)]; O('Workbench',121.75,52,pi/2); O('WoodenCrate',119.5,55,.1,0)
light((105.6,33.0,3.4),e=60,col=(1,.80,.55),r=.06,c=LC)
c=shed('Boiler',65,85,-56,-34,'N',5.2,2.2,3.6); [O('Boiler',70+i*5,-46,pi) for i in range(3)]; [light((70+i*5,-42.3,.8),e=45,col=(1,.36,.1),r=.15,c=LC) for i in range(3)]; O('CoalPile',82,-37.5,pi/2) if 0 else O('CoalPile',80.6,-52.8,0); O('HandCart',78.4,-39,.7); [O('CoalScuttle',72+i,-41.4) for i in range(3)]; O('Workbench',65.25,-40,-pi/2); [O('PipeStraight',67.5+i*2.5,-55.2,0,i%2,3.6) for i in range(7)]; O('ChimneyStack',75,-59.2,0,0,-.2); O('OilDrum',84,-36,0,1); O('Bench',66,-37,pi/2)
m=MB(145); m.tube([(80.0,-49.2,2.6),(80.0,-49.2,3.9),(80.0,-52,4.1),(80.0,-55.6,4.1)],.11,'soot',16,3); m.lathe([(.16,0),(.16,.05),(.12,.06)],20,'iron',(80.0,-49.2,2.7)); [m.box((.06,.30,.05),(80.0,y_,4.24),'iron') for y_ in(-51.5,-54)]; put(m.mesh('SM_BoilerFlue_HeatDark'),c=c); put(mark('K07b',1.6,1.4),(80.0,-55.80,4.2),pi,c)
c=shed('Generator',88,104,-56,-34,'N'); [O('DieselGenerator',93,-50+i*4.5,0) for i in range(3)]; [O('Lockers',103.75,-52+i*2.6,pi/2,0) for i in range(2)]; O('Switchboard',103.75,-44,pi/2); O('Switchboard',103.75,-42.8,pi/2); O('Workbench',98.5,-55.75,0); [O('OilDrum',89+i*.62,-55,0,(i+1)%3) for i in range(5)]; put(sign('danger',.6),(103.83,-40.5,1.8),pi/2,c)
put(mark('K09m',1.5,1.1,True),(96.6,-46.2,.0045),.4,c)
c=shed('Refuse',107,122,-56,-34,'N',3.8,1.4,4.2,win=False); [O('RefuseContainer',109.2+i*3.2,-52+j*5,.05*i) for i in range(4) for j in range(2)]; [O('WasteBin',109+i*.8,-36.5,i,i%2) for i in range(4)]; O('HandCart',117,-39,2.5); light((114.5,-37.5,3.0),e=150,col=(1,.80,.56),r=.08,c=LC); light((114.5,-32.4,3.2),'SPOT',420,(1,.82,.6),.08,LC,spot_size=2.2,spot_blend=.8); put(mark('K10a',1.0,5.0,True),(114.5,-38.2,.0045),0,c)
c=coll('Out_DeliveryCourt',gc_); m=MB(140); [wall(m,a,b,-.4,2.6,.3,op,'blockraw','blockraw',step=.7,ext=(.15,.15)) for a,b,op in(((62,-34),(48,-34),[(9.2,12.8,0,2.6)]),((48,-34),(48,-56),[]),((48,-56),(62,-56),[]),((62,-56),(62,-34),[]))]; put(m.mesh('SM_DeliveryCourt_Walls'),c=c); O('UtilityTruck',51.5,-44,.02,0,-.1); O('CoalPile',58,-51,.2,0,-.1); O('CoalPile',57.6,-45.5,1.4,0,-.25); [O('WoodenCrate',59.5+(i%2)*.9,-36.5-(i//2)*.9,.1*i,i%3,-.1) for i in range(6)]; [O('OilDrum',55+i*.62,-35,0,i%3,-.1) for i in range(4)]; O('HandCart',56,-39.5,1,0,-.1); O('SackPile',60.5,-39.6,0,0,-.08); put(sign('room_delivery',1.1),(54.3,-33.83,2.2),0,c)
# roll-call yard
c=coll('Out_RollCallYard',gc_); O('Podium',67.5,57.6,pi,0,-.15); O('Flagpole',72.5,57.8,0,0,-.15); [O('FloodlightMast',x,y,0 if y<40 else pi,0,-.15) for x in(48,87) for y in(34,56)]
for x,y,tx,ty in((48,34,60,44),(87,34,75,44),(48,56,60,46),(87,56,75,46)): l=light((x,y,7.6),'SPOT',2400,(1,.9,.74),.1,LC,spot_size=1.5,spot_blend=.6); l.rotation_euler=(Vector((tx,ty,0))-l.location).to_track_quat('-Z','Y').to_euler()
m=MB(141); [m.box((.05,.05,1.25),(x,y,.35),'iron',b=.004) for x in np.arange(48,87.1,3) for y in(33.8,)if not 74<x<80]; [m.box((L,.02,.05),(x,33.8,z),'iron',b=.002) for x,L in((61,26),(83.5,7)) for z in(.4,.85)]; put(m.mesh('SM_RollCallRail'),c=c); m=MB(142); [m.quad([(50+i*2.4-.04,36,-.045),(50+i*2.4+.04,36,-.045),(50+i*2.4+.04,54,-.045),(50+i*2.4-.04,54,-.045)],'white') for i in range(16)] if 0 else None
# grave site : three exchangeable pieces that share one edge with the yard
def digpiece(name,kind):
    m=MB(147); x0,x1,y0,y1=YH['x0'],YH['x1'],YH['y0'],YH['y1']; g0=lambda x,y:YH['f']((x-YH['x']+YH['e'])/(YH['L']+2*YH['e']),(y-YH['y']+YH['e'])/(YH['W']+2*YH['e']))[2]
    # sample the coarse yard surface only on its own grid so the seam is watertight, then interpolate
    nx=round((x1-x0)/((YH['L']+2*YH['e'])/int((YH['L']+2*YH['e'])/.3))); ny=round((y1-y0)/((YH['W']+2*YH['e'])/int((YH['W']+2*YH['e'])/.3))); Zg=[[g0(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny) for i in range(nx+1)] for j in range(ny+1)]
    def base(x,y):
        a=(x-x0)/(x1-x0)*nx; b=(y-y0)/(y1-y0)*ny; i,j=min(nx-1,int(a)),min(ny-1,int(b)); a-=i; b-=j; return (Zg[j][i]*(1-a)+Zg[j][i+1]*a)*(1-b)+(Zg[j+1][i]*(1-a)+Zg[j+1][i+1]*a)*b
    cx,cy_=67.35,44.85; sst=lambda a,b,v:(lambda t:t*t*(3-2*t))(max(0,min(1,(v-a)/(b-a))))
    def z(x,y):
        b=base(x,y); e=min(x-x0,x1-x,y-y0,y1-y); k=sst(0,.18,e); n1=mn.fractal(Vector((x*3,y*3,2)),1,2,5); n2=mn.fractal(Vector((x*11,y*11,6)),1,2,4)
        r=max(abs(x-cx)-1.02,abs(y-cy_)-.40)+.06*n1    # body-length rectangle, soft corners
        if kind=='pit': d=-.62*sst(.03,-.16,r)*(1+.10*n1)+.045*n2*(1 if r<.0 else .5); d+=.42*max(0,1-((x-67.2)/1.35)**2-((y-45.98)/.42)**2)**.8*(1+.5*n1)+.03*max(0,n2)
        elif kind=='mound': d=.30*max(0,1-((x-cx)/1.18)**2-((y-cy_)/.55)**2)**.6*(1+.28*n1)+.030*n2
        else: d=.0
        return b+k*d
    N_=int((x1-x0)/.035),int((y1-y0)/.035)
    if kind=='plain': N_=nx*2,ny*2
    m.grid(lambda u,v:(lambda x,y:(x,y,z(x,y)))(x0+(x1-x0)*u,y0+(y1-y0)*v),*N_,'dig' if kind!='plain' else 'yard',uv=lambda u,v,p:((x0+(x1-x0)*u)/2,(y0+(y1-y0)*v)/2))
    if kind!='plain':
        VV=m.v[0]; cx_,cy2=(67.3,45.25) if kind=='pit' else (67.35,44.9); hx,hy=(1.50,1.02) if kind=='pit' else (1.42,.80)     # broken outline : disturbed earth ends where the shovel stopped, snow carries on
        yi=m.mi('yard'); m.m=[(yi if math.hypot((VV[f_[0]][0]-cx_)/hx,(VV[f_[0]][1]-cy2)/hy)+.42*mn.fractal(Vector((VV[f_[0]][0]*2.1,VV[f_[0]][1]*2.1,4)),1,2,5)>1. else q_) for f_,q_ in zip(m.f,m.m)]
        rr=random.Random(8)
        for i in range(90 if kind=='pit' else 46):
            x,y=(rr.gauss(67.2,.62),rr.gauss(45.95,.26)) if kind=='pit' else (rr.gauss(cx,.85),rr.gauss(cy_,.45))
            if x0+.1<x<x1-.1 and y0+.1<y<y1-.1: q_=rr.uniform(.012,.055); m.lathe([(.001,-.6*q_),(.8*q_,-.35*q_),(q_,0),(.7*q_,.5*q_),(.001,.62*q_)],7,'dig',(x,y,z(x,y)+.2*q_),(rr.random()*3,rr.random()*3,0),cap=(0,0),dent=q_*.3)
    return m.mesh(name),z
d1,d2,d3=state('Yard','01_Undisturbed',True),state('Yard','02_Digging'),state('Yard','03_Filled')
for nm,kd,dc in(('SM_GraveSite_01_Undisturbed','plain',d1),('SM_GraveSite_02_Open','pit',d2),('SM_GraveSite_03_Mound','mound',d3)):
    me_,zf=digpiece(nm,kd); put(me_,c=dc)
    if kd=='pit': zpit=zf
yz=-.055; TR=(70.15,45.2)
put(P('ToolRest'),(*TR,yz),pi/2,gc_,'GraveSite_ToolRest'); [put(P('Shovel'),(TR[0]-.16,TR[1]-.45+k*.42,yz),(math.radians(-9 if 0 else 0),math.radians(9),0),q_,nm_) for k,(q_,nm_) in enumerate(((d1,'Tool_Shovel_A'),(gc_,'Tool_Shovel_B')))]; put(P('Pickaxe'),(TR[0]-.17,TR[1]+.42,yz),(0,math.radians(9),pi/2 if 0 else 0),gc_,'Tool_Pickaxe'); put(P('Shovel'),(TR[0]-.16,TR[1]-.45,yz),(0,math.radians(9),0),d3,'Tool_Shovel_A_Returned'); put(P('Shovel'),(68.55,45.75,.06),(math.radians(16),math.radians(-7),.4),d2,'Tool_Shovel_A_InSpoil')
bank('SM_SnowVerge_GraveSite',[(64.2,43.5),(65.3,43.1),(67.5,42.9),(70.6,43.2),(71.6,44.0)],.15,.62)     # unbroken verge : the edge of the task
m=MB(148); [m.rod((x_,y_,yz-.1),(x_,y_,yz+.55),.018,'pallet',8) for x_,y_ in((65.45,46.95),(69.6,46.95),(65.45,43.55),(69.6,43.55))]; m.tube([(65.45,43.55,yz+.45),(65.45,45.2,yz+.40),(65.45,46.95,yz+.45),(67.5,46.95,yz+.38),(69.6,46.95,yz+.45)],.004,'rag',6); put(m.mesh('SM_GraveSite_Markers'),c=gc_)
bt=BT('Yard_Digging'); put(P('StandIn',3),(67.35,43.95,yz),0,bt,'TEST_Digger_Kneeling'); put(P('StandIn',0),(70.6,44.2,yz),pi/2,bt,'TEST_Guard_Standing')
# heating main from boiler house to the east building and hub, poles
hp=coll('Heating_and_Power',gc_)
for i in range(2): put(P('SteamPipeRun'),(69.5,-28.0-i*0,-.15),0,hp) if 0 else None
for i in range(6): put(P('SteamPipeRun'),(68-i*6+0,-27.6,-.15),0,hp)
put(P('SteamPipeRun'),(71.5,-30.6,-.15),pi/2,hp); put(P('SteamPipeRun'),(34.8,-24.4,-.15),pi/2,hp,s=(.55,1,1))
for x in range(-40,121,20):
    for y in(29.6,-60): 
        if y>0 and x<20 : continue
        put(P('PowerPole',(x//20)%2),(x,y,-.1),0,hp); (y>0 and x<120 or y<0 and x<120) and put(P('OverheadWires'),(x,y,-.1),0,hp)
rs=random.Random(31); SC=coll('Snow',gc_); NOD=[(1,75,79),(-1,50,52)]   # doorways stay shovelled
def drift(x,y,rz,k=1.): put(P('Snowdrift',rs.randrange(3)),(x,y,-.16),rz,SC,s=(k*rs.uniform(.7,1.3),rs.uniform(.6,1.3),rs.uniform(.4,1.2)))
for sg in(1,-1):   # wind from the north-west : lee corners fill, the exposed stretch stays thin
    for x0_,n_ in(((29,3),(43.6,2),(63.5,3),(95,2)) if sg>0 else ((33.5,2),(57.8,1),(68,3),(88.2,2),(103,2))):
        x=x0_
        for k in range(n_): x+=rs.uniform(1.4,2.9)*(k>0); any(q[0]==sg and q[1]-1.6<x<q[2]+1.6 for q in NOD) or drift(x,sg*23.45,0 if sg<0 else pi,1.25-.25*k)
    for x0_,n_ in(((31.2,3),(46.4,1),(58.9,2),(86,3),(101.5,1)) if sg>0 else ((29.6,1),(40.8,3),(64.1,2),(91.7,2),(98.9,3))):
        x=x0_
        for k in range(n_): put(P('Icicles',rs.randrange(4)),(x,sg*23.42,HT+.2),0,SC); x+=rs.uniform(.9,1.9)
for y,rz in((3.2,pi/2),(5.6,pi/2),(-5.2,pi/2),(18.6,pi/2)): drift(108.45,y,rz)
for y in(7.2,9.0,-7.9,-16,-18.1): drift(26.55,y,-pi/2)
for sg in(-1,1):
    x=-60.
    while x<121: drift(x,sg*63.72,0 if sg>0 else pi,1.4 if sg>0 else .9); x+=rs.choice([2.6,3.4,5.2,9.5,14.0])
bank('SM_SnowBank_Intake_N',[(109.2,15.6),(116,15.9),(122,15.5)]); bank('SM_SnowBank_Intake_S',[(109.2,9.4),(114,9.2),(119,9.5)],.28); bank('SM_SnowBank_Visitors',[(109.2,-9.4),(113,-9.2),(118.5,-9.6)],.40); bank('SM_SnowBank_YardPath',[(73.9,24.6),(73.7,29),(74.0,33)],.36); bank('SM_SnowBank_Delivery',[(48.0,-24.6),(47.8,-28),(48.1,-32.6)],.30)
for x,y,rz in((104,24.2,0),(29,24.6,1),(45,-25,.3),(83,26,2)): [put(P('OilDrum',i),(x+i*.62,y,-.15),i,gc_) for i in range(3)]
put(P('UtilityTruck'),(114,12.2,-.06),-pi/2-.03,gc_,'Transfer_Truck_Intake')
m=MB(150)   # exterior steel stair on the east building's north face
for k in range(20): m.box((1.1,.27,.02),(0,k*.27,.2+k*.2),'iron',b=.001)
for s in(-1,1): L=math.hypot(5.2,3.9); m.box((.05,L,.2),(s*.57,2.6,2.15),'iron',(math.atan2(3.9,5.2),0,0),b=.003); m.rod((s*.57,0,1.2),(s*.57,5.2,5.1),.02,'iron',10); [m.rod((s*.57,k*1.04,.2+k*.78),(s*.57,k*1.04,1.2+k*.78),.016,'iron',8) for k in range(6)]
m.box((1.3,1.3,.05),(0,5.9,4.05),'iron'); rail(m,[(-.6,5.4,4.08),(-.6,6.5,4.08),(.6,6.5,4.08)]); [m.rod((s*.57,6.4,0),(s*.57,6.4,4.05),.045,'iron',10) for s in(-1,1)]; put(m.mesh('SM_ExteriorSteelStair'),(50.6-7.2,24.05,-.15),-pi/2,gc_)
BX=(-109.5,174.5,-107.5,107.5)
def far(u,v):
    a=2*pi*u; dx,dy=math.cos(a),math.sin(a); cx,cy_=32.5,0; k=min((142/abs(dx)) if abs(dx)>1e-6 else 1e9,(107.5/abs(dy)) if abs(dy)>1e-6 else 1e9); r=k+(1250-k)*v**1.7; x,y=cx+dx*r,cy_+dy*r; o_=r-k
    h=terr(x,y) if o_<40 else 0; tt=max(0,min(1,o_/40)); lo=-1.5+mn.fractal(Vector((x*.006,y*.006,9)),1,2,4)*4; mt=max(0,min(1,(o_-150)/550)); rg=(abs(mn.fractal(Vector((x*.0021,y*.0021,3)),1,2,6))*150+24)*mt*mt*(3-2*mt)*(1-.45*max(0,dx)); return (x,y,(h-.05*(v>0))*(1-tt)+lo*tt+rg)
m=MB(155); m.grid(far,300,70,'snow',uv=lambda u,v,p:(p[0]/9,p[1]/9)); BD=coll('Distance',gc_); put(m.mesh('SM_Distance_Hills'),c=BD)
m=MB(156); rt_=random.Random(12)
for i in range(2600):   # conifer belts, thinned near the wall so the fence line stays the subject
    u,v=rt_.random(),rt_.uniform(.10,.62); x,y,z_=far(u,v)
    if mn.fractal(Vector((x*.008,y*.008,1)),1,2,3)<.02: continue
    h=rt_.uniform(6,14); w_=h*rt_.uniform(.14,.20); a=rt_.random()*6; V=[(x+w_*math.cos(a+k*2*pi/5),y+w_*math.sin(a+k*2*pi/5),z_+h*.08) for k in range(5)]+[(x,y,z_+h)]; m.raw(V,[(k,(k+1)%5,5) for k in range(5)],'soot',uv=[(0,0)]*6)
put(m.mesh('SM_Distance_Treeline'),c=BD)
w=bpy.data.worlds.new('W_WinterDusk')