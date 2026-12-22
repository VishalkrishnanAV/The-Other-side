# rooms: key,x0,x1,y0(south),y1(north), wall mat, floor mat, light, doors[(side,centre x)], window span
RM=[('kit',27,35,14,23,'hallwall','floordry','bulb',[('S',30.845)],(28.92,33.08)),('duty',35,43,14,23,'adminwall','floordry','tube',[('S',38.845)],(36.92,41.08)),('staffwc',43,49,14,23,'tilewall','floortile','tube',[('S',45.885)],(44.44,47.56)),
('property',53,62,14,23,'hallwall','floordry','tube',[('S',57.315)],(55.16,59.84)),('search',62,71,14,23,'adminwall','floordry','tube',[('S',66.315)],(64.16,68.84)),('reception',83,94,14,23,'adminwall','floordry','tube',[('S',88.285)],(85.64,91.36)),('intake',94,105,14,23,'cellwallB','floor','bulb',[('S',99.285)],(96.64,102.36)),
('guard',27,40,2,11,'adminwall','floordry','tube',[('N',33.245),('S',29.10)],None),('armoury',40,49,2,11,'hallwall','floordry','tube',[('N',44.315)],None),('interrogation',53,64,2,11,'cellwallB','floor','inter',[('N',58.285)],None),('holding',64,71,2,11,'cellwallB','floor','bulb',[('N',67.355)],None),('exam',83,95,2,11,'tilewall','floortile','tube',[('N',88.755)],None),('admission',95,105,2,11,'adminwall','floordry','tube',[('N',99.805)],None),
('kitchen',27,40,-11,-2,'tilewall','floortile','tube',[('S',33.245),('N',38.5)],None),('washup',40,49,-11,-2,'tilewall','floortile','tube',[('S',44.315)],None),('bath',53,64,-11,-2,'tilewall','floortile','bulb',[('S',58.285)],None),('changing',64,71,-11,-2,'block','floor','bulb',[('S',67.355)],None),('visiting',83,95,-11,-2,'adminwall','floordry','tube',[('S',88.755),('N',89.005)],None),('parcel',95,105,-11,-2,'adminwall','floordry','tube',[('S',99.805)],None),
('dry',27,35,-23,-14,'block','floordry','bulb',[('N',30.845)],(28.92,33.08)),('cold',35,43,-23,-14,'tilewall','floortile','tube',[('N',38.845)],(36.92,41.08)),('waste',43,49,-23,-14,'block','floor','bulb',[('N',45.885)],(44.44,47.56)),('laundry',53,62,-23,-14,'tilewall','floortile','bulb',[('N',57.315)],(55.16,59.84)),('latrines',62,71,-23,-14,'tilewall','floortile','bulb',[('N',66.315)],(64.16,68.84)),('waiting',83,94,-23,-14,'adminwall','floordry','tube',[('N',88.285)],(85.64,91.36)),('registration',94,105,-23,-14,'adminwall','floordry','tube',[('N',99.285)],(96.64,102.36))]
RMD={r[0]:r for r in RM}; t=.2; X0,X1,Y0,Y1=27,108,-23,23
CORR='hallwall'
def sidewall(m,a,b,op,inner,outer,tk=.2,e=(.0,.0)): wall(m,a,b,0,HB+.05,tk,op,inner,outer,ext=e,step=.5)
# interior walls, each owned once
fl=MB(100); cl=MB(101); done=set()
for k,x0,x1,y0,y1,wm,fm,lt,ds,win in RM:
    rc_=coll('Room_'+k,ec); m=MB(hash(k)%999)
    # horizontal walls (left side = interior when walking so that interior is on the left)
    for side,a,b in(('S',(x0,y0),(x1,y0)),('N',(x1,y1),(x0,y1))):
        if abs(a[1])==23: continue
        op=[]
        for s,c in ds:
            if s==side: L=(c-x0) if side=='S' else (x1-c); op.append((L-.675,L+.675,0,2.15))
        sidewall(m,a,b,op,wm,CORR,e=(.1,.1))
    for side,a,b in(('E',(x1,y0),(x1,y1)),('W',(x0,y1),(x0,y0))):
        if a[0]==27: continue
        nb=[r for r in RM if r[3]==y0 and (r[1]==x1 if side=='E' else r[2]==x0)]
        if nb and side=='W': continue     # shared partition already built by the neighbour to the west
        sidewall(m,a,b,[],wm,nb[0][5] if nb else CORR)
    put(m.mesh('SM_Room_'+k+'_Walls'),c=rc_)
    m=MB(1); poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],0,fm); put(m.mesh('SM_Room_'+k+'_Floor'),c=rc_)
    m=MB(1); poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],HB,'ceiling',False); put(m.mesh('SM_Room_'+k+'_Ceiling'),c=coll('East_Ceilings',RC))
    for s,c in ds:
        y=y0 if s=='S' else y1; F=Frame((0,0),0,1,rc_); door(F,c,y,0,1.42 if s=='S' else -1.42,1 if k in('armoury','interrogation','holding','intake','cold') else 0,name=f'Door_{k}_{s}')
        F.put(sign('room_'+k,.66),c+1.12,y+(-.112 if s=='S' else .112),1.95,pi if s=='S' else 0)
# halls
HALL=[(27,108,11,14),(27,108,-14,-11),(27,108,-2,2),(49,53,14,23),(49,53,2,11),(49,53,-11,-2),(49,53,-23,-14),(71,83,14,23),(71,83,2,11),(71,83,-11,-2),(71,83,-23,-14),(105,108,14,23),(105,108,2,11),(105,108,-11,-2),(105,108,-23,-14)]
m=MB(103); m2=MB(104)
LIFT=(74.45,-20.5,79.55,-15.4)
for a,b,c,d in HALL: ceilrect(m,a,c,b,d,0,'floor',(),True); ceilrect(m2,a,c,b,d,HB,'ceiling',(S2,LIFT))
put(m.mesh('SM_East_HallFloors'),c=ec); put(m2.mesh('SM_East_HallCeilings'),c=coll('East_Ceilings',RC))
m=MB(105); ceilrect(m,26.8,-23.2,108.2,23.2,HT+.02,'snow',(S2,),True); put(m.mesh('SM_East_RoofSlab_until_floor2'),c=RC)
# exterior shell
m=MB(106); wt={}; tk=.4; z0=-.3; o=tk/2-.1
def ext_(a,b,op,inn): wall(m,a,b,z0,HT+.25,tk,op,inn,'extconc',step=.5,jit=.012)
WZ=(1.25,2.55); segN=[]; WINS=[]
for sg,yy in((1,23+o),(-1,-23-o)):
    cuts=[(r[1],r[2],r[5],r[9]) for r in RM if r[9] and r[3 if sg<0 else 4]==23*sg]+([(49,53,CORR,None),(71,83,CORR,None),(105,108.3,CORR,None)])
    for a,b,mt,w in sorted(cuts,key=lambda q:q[0]):
        if a==27: a=26.7
        op=[]; L=b-a; pos=lambda x:(x-a) if sg<0 else (b-x)
        if w: q=sorted((pos(w[0]),pos(w[1]))); op=[(q[0],q[1],*WZ)]; WINS.append(((w[0]+w[1])/2,yy,sg,w[1]-w[0]))
        if a==71 and sg>0: op=[(pos(79),pos(75),0,2.75)]
        if a==49 and sg<0: op=[(pos(50),pos(52),0,2.5)]
        if a==105: op=[]
        ext_((a,yy) if sg<0 else (b,yy),(b,yy) if sg<0 else (a,yy),op,mt)
xe=108+o; ext_((xe,-23.3),(xe,-13.55),[],CORR); ext_((xe,-13.55),(xe,-11.45),[(.0,2.1,0,2.5)],CORR); ext_((xe,-11.45),(xe,11.45),[],CORR); ext_((xe,11.45),(xe,13.55),[(.0,2.1,0,2.5)],CORR); ext_((xe,13.55),(xe,23.3),[],CORR)
xw=27-o; 
for a,b,mt,op in((23.3,14,'hallwall',[]),(14,11,CORR,[]),(11,2,'adminwall',[]),(2,-2,CORR,[(.15,3.85,0,3.2)]),(-2,-11,'tilewall',[]),(-11,-14,CORR,[]),(-14,-23.3,'block',[])): ext_((xw,a),(xw,b),op,mt)
put(m.mesh('SM_East_ExteriorWalls'),c=ec)
def bigwindow(w):
    n=f'SM_BarredWindow_{int(w*100)}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(int(w*10)); H=1.30; k=max(3,round(w/.8)); [m.box((w,.07,.06),(0,0,z),'planks',b=.004) for z in(-H/2+.03,0.12,H/2-.03)]
    for i in range(k+1): m.box((.06,.07,H),(-w/2+.03+(w-.06)*i/k,0,0),'planks',b=.004)
    for i in range(k):
        x=-w/2+(i+.5)*w/k
        for z,h in((-.27,.70),(.37,.44)):
            if m.r.random()<.08: m.box((w/k-.05,.02,h),(x,.01,z),'planks' if m.r.random()<.5 else 'card',b=.002)
            else: m.box((w/k-.06,.005,h),(x,0,z),'frost',b=0)
    for i in range(int(w/.14)): m.cyl(.009,H,(-w/2+.07+i*.14,-.12,0),mat='iron',seg=8)
    for z in(-.35,.35): m.box((w,.008,.035),(0,-.12,z),'iron',b=.001)
    m.box((w+.1,.34,.05),(0,.10,-H/2-.01),'conc',b=.008); m.grid(lambda u,v:((u-.5)*w,-.20+.16*v,-H/2+.02+.05*(1-v)**.5*(.6+.4*math.sin(u*17))),40,5,'snow'); return m.mesh(n)
EF=Frame((0,0),0,1,ec)
for x,y,sg,w in WINS: EF.put(bigwindow(w),x,y,1.9,pi if sg>0 else 0); light((x,y-sg*.05,1.9),'AREA',34,(.62,.76,1.0),c=LC,shape='RECTANGLE',size=w*.9,size_y=1.1).rotation_euler=(-pi/2 if sg>0 else pi/2,0,0)
def pair(cx,cy,w,rz,H=2.5,a1=.0,a2=1.2):
    n=f'SM_ServiceDoorLeaf_{int(w*100)}_{int(H*100)}'; me=bpy.data.meshes.get(n)
    if not me: mm=MB(9); steeldoor(mm,w/2-.03,H-.05,'rustpaint',True,3,.06); me=mm.mesh(n)
    F=Frame((cx,cy),rz,1,ec); F.put(me,-w/2+.02,0,0,a2); q=F.w(w/2-.02,0,0); put(me,q,rz+pi-a1,ec); m=MB(2); [m.box((.05,.44,H),(s*(w/2-.0),0,H/2),'iron',b=.004) for s in(-1,1)]; m.box((w,.44,.05),(0,0,H-.02),'iron',b=.004); m.box((w,.44,.02),(0,0,.003),'steel',b=.004); F.put(m.mesh(n+'_Frame'),0,0)
pair(77,23.1,4.0,pi,2.75,.12,1.25); pair(51,-23.1,2.0,0,2.5,.0,1.3); pair(108.1,12.5,2.1,pi/2,2.5,0,1.3); pair(108.1,-12.5,2.1,pi/2,2.5,0,1.3)
stairs('S2',*S2,ec,'adminwall'); EF.put(P('FreightLiftCage'),77,-17.95,0); EF.put(sign('room_lift',.7),77.9,-15.2,2.9,0)
m=MB(110)   # round hall : inlaid floor and ring beam on eight columns
n=72; R=5.63; ring=[(77+R*math.cos(2*pi*k/n),R*math.sin(2*pi*k/n)) for k in range(n)]; poly(m,ring,.004,'floortile')
for a,b in((R-.02,R+.16),(1.9,2.05)): 
    for k in range(n): q=[(77+r_*math.cos(2*pi*kk/n),r_*math.sin(2*pi*kk/n),.008) for r_,kk in((a,k),(b,k),(b,k+1),(a,k+1))]; m.raw(q,[(0,1,2,3)],'brass')
q5=[(77+(1.7 if k%2==0 else .68)*math.cos(pi/2+k*pi/5),(1.7 if k%2==0 else .68)*math.sin(pi/2+k*pi/5),.009) for k in range(10)]; m.raw([(77,0,.009)]+q5,[(0,1+k,1+(k+1)%10) for k in range(10)],'red')
def rb(u,w): a=2*pi*u; c=[(5.40,3.25),(5.86,3.25),(5.86,3.6),(5.40,3.6),(5.40,3.25)][min(4,int(w*4+.01))]; return (77+c[0]*math.cos(a),c[0]*math.sin(a),c[1])
m.grid(lambda u,w:rb(1-u,w),96,4,'conc',uv=lambda u,w,p:(u*18,w*.8)); put(m.mesh('SM_RoundHall'),c=ec)
for k in range(8): a=pi/8+k*pi/4; EF.put(P('RoundColumn'),77+R*math.cos(a),R*math.sin(a),0,k*1.3)
def tubeL(x,y,z=HB,rz=0,v=0,e=80): EF.put(P('FluorescentFixture',v),x,y,z,rz); v<2 and setattr(light((x,y,z-.24),'AREA',e if v==0 else e*.55,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12),'rotation_euler',(0,0,rz))
for x in(30,36.5,43,51,57.5,64,70,84.5,91,97.5,104.5): 
    tubeL(x,0,v=0 if int(x)%3 else 1,e=95)
for i,x in enumerate((31,39,47,55,63,71.5,83,91,99,106)): tubeL(x,12.5,v=[0,1,0,2,0][i%5]); tubeL(x+1,-12.5,v=[0,2,0,1,0][i%5])
for y in(18.5,6.5,-6.5,-18.5): EF.put(P('CagedLamp'),51,y,HB); light((51,y,HB-.3),e=85,col=(1,.84,.62),r=.05,c=LC); EF.put(P('CagedLamp'),106.5,y,HB); light((106.5,y,HB-.3),e=85,col=(1,.84,.62),r=.05,c=LC)
for a in range(6): t_=a*pi/3; EF.put(P('CagedLamp'),77+3.4*math.cos(t_),3.4*math.sin(t_),HB); light((77+3.4*math.cos(t_),3.4*math.sin(t_),HB-.3),e=75,col=(1,.84,.64),r=.05,c=LC)
for x,y in((73,8),(81,8),(73,-8),(81,-8),(72.7,17.5),(81.4,17.5),(72.7,-17.5),(81.4,-17.5)): tubeL(x,y,rz=pi/2,v=int(x+y)%2)
for x in range(29,107,5):     # structural beams, services
    if 70<x<84: continue
    [EF.put(P('SteelBeam'),x,-1.5+k,HB,pi/2) for k in range(4)]; [EF.put(P('SteelBeam'),x,y+k,HB,pi/2) for y in(11.5,-13.5) for k in range(3)]
for x in np.arange(28.3,107,2.5):
    if not 71<x<83: EF.put(P('PipeStraight',1 if rnd.random()<.2 else 0),x,1.62,3.05); EF.put(P('PipeStraight',1 if rnd.random()<.25 else 0),x,-11.38,3.05); EF.put(P('PipeStraight',2),x,13.7,2.95)
for x in(31,37,43,58,64,88,94,100): EF.put(P('CableSag',int(x)%3),x,-1.88,2.95); EF.put(P('CableSag',(int(x)+1)%3),x,11.12,2.9)
for x,y,rz in((36,1.9,pi),(46,-1.9,0),(60,1.9,pi),(56,-1.9,0),(92,1.9,pi),(97,-1.9,0),(42,13.9,pi),(60,13.9,pi),(93,13.9,pi),(37,-13.9,0),(61,-13.9,0),(96,-13.9,0)): EF.put(P('Radiator'),x,y,0,rz)
for x,y,rz,v in((42.2,1.55,0,1),(61.5,-1.55,0,1),(98.6,1.55,0,1),(73,11.4,pi/2,1),(81.8,-9.3,pi/2,1),(103,-11.5,0,0),(34,11.45,0,0)): EF.put(P('Bench',v),x,y,0,rz)
for x,y,rz,v in((48.4,.9+.5,.1,0),(53.8,-1.3,.2,1),(49.6,21.8,0,2),(52.3,-21.3,.3,0),(49.7,-20.5,.1,2),(82.3,21.6,0,1),(71.8,-22,.1,0),(107,21.6,0,2),(28,-13.3,0,1),(28,13.2,.1,2)): EF.put(P('WoodenCrate',v),x,y,0,rz)
for x,y in((40,-.3),(56,.4),(67,-.2),(90,.3),(45,-12.6),(60,-12.4),(95,-12.6),(38,12.3),(66,12.6),(51,6),(51,-7),(77,10.5)): EF.put(P('DrainGrate'),x,y,.003)
EF.put(sign('slogan_s2',4.2),45,1.895,2.72,pi); EF.put(sign('slogan_s3',4.2),58.6,-1.895,2.72,0); EF.put(sign('slogan_s1',4.2),94,1.895,2.72,pi); EF.put(sign('poster_star',1.3),71.12,6.5,2.0,-pi/2); EF.put(sign('poster_star',1.3),82.88,-6.5,2.0,pi/2); EF.put(P('Loudspeaker'),53.5,-1.88,2.9); EF.put(P('Loudspeaker'),84,1.88,2.9,pi); EF.put(P('WallClock'),82.88,6.5,2.7,pi/2)
for x,y,rz in((49.12,8,-pi/2),(70.9,-4,0)): EF.put(P('FireBucketStand'),x if x<60 else 68.9,y if x<60 else -1.89,0,rz)
EF.put(P('HandCart'),51.2,-17.5,0,pi/2+.1); EF.put(P('SackPile',0),52.4,-15.6,0,pi/2)
# ---------------------------------------------------------------- room contents
class Room(Frame):
    def __init__(f,k): r=RMD[k]; Frame.__init__(f,(r[1],r[3]),0,1,coll('Room_'+k,ec)); f.W=r[2]-r[1]; f.D=r[4]-r[3]; f.k=k; f.ws=(.2 if r[3]==-23 else .1,.2 if r[4]==23 else .1,.2 if r[1]==27 else .1)
    def wl(f,side,u,n,v=0,d=0,z=0,rz=0,name=None):
        me=P(n,v) if isinstance(n,str) else n; S_,N_,W_=f.ws
        x,y,r={'S':(u,S_+d,0),'N':(u,f.D-N_-d,pi),'W':(W_+d,u,-pi/2),'E':(f.W-.1-d,u,pi/2)}[side]; return f.put(me,x,y,z,r+rz,name=name)
    def at(f,x,y,n,v=0,rz=0,z=0): return f.put(P(n,v) if isinstance(n,str) else n,x,y,z,rz)
    def tubes(f,L,rz=0,v=(0,),e=92): [ (f.at(x,y,'FluorescentFixture',v[i%len(v)],rz,HB), v[i%len(v)]<2 and setattr(f.lamp(x,y,HB-.24,kind='AREA',e=e if v[i%len(v)]==0 else e*.5,col=COOL,shape='RECTANGLE',size=1.2,size_y=.12),'rotation_euler',(0,0,rz))) for i,(x,y) in enumerate(L)]
    def bulbs(f,L,e=48):
        e*=1.9; [(f.at(x,y,'BareBulb',0,x,HB),f.lamp(x,y,HB-.62,e=e,col=WARM,r=.03)) for x,y in L]
r=Room('kit'); r.wl('N',1.45,'Lockers',2); r.wl('W',3.2,'Lockers',0); r.wl('W',5.6,'Lockers',1); r.wl('E',2.4,'Shelving',4); r.wl('E',4.8,'Shelving',3); r.at(3.6,4.6,'Bench',1,pi/2); r.at(4.6,4.6,'Bench',1,pi/2); r.wl('N',5.3,'CoatHooks',d=.0,z=.95) if 0 else r.wl('E',7.2,'CoatHooks'); r.bulbs([(4,2.6),(4,6.4)]); r.wl('S',6.6,'Radiator'); r.at(6.9,8.1,'WoodenCrate',0,.2)
r=Room('duty'); r.wl('N',1.45,'Lockers',1); r.at(4.4,4.9,'Desk',rz=pi); r.at(4.4,4.9,'DeskClutter',0,pi,.774); r.at(4.4,3.95,'WoodChair',rz=.2); r.wl('E',5.0,'LongTable',d=.45,rz=0); r.wl('E',4.6,'FieldRadio',d=.35,z=.77); r.wl('E',5.6,'Typewriter',d=.45,z=.77); r.at(6.6,3.6,'WoodChair',rz=-pi/2); r.wl('W',3.0,'FilingCabinet',0); r.wl('W',3.55,'FilingCabinet',1); r.wl('W',5.0,sign('map_block',1.4),z=1.8); r.at(3.85,4.75,'RotaryPhone',rz=.3,z=.774); r.wl('E',2.0,'Radiator'); r.wl('S',6.6,'WallClock',z=2.4); r.tubes([(4,3),(4,6.4)]); r.wl('S',1.0,sign('doc_rules',.45),z=1.6)
r=Room('staffwc'); [r.wl('N',1.0+i*1.16,'LatrineRow') for i in range(4)]; [r.wl('W',1.6+i*1.1,'WashBasin') for i in range(3)]; r.tubes([(3,3),(3,6.6)],v=(1,0)); r.at(3,4,'DrainGrate',z=.003); r.wl('E',2.4,'Radiator'); r.at(5.3,4.9,'SlopBucket',1)
r=Room('property'); r.wl('N',1.6,'Shelving',1); [r.wl('W',2.0+i*2.3,'Shelving',1) for i in range(3)]; [r.wl('E',1.6+i*2.3,'Shelving',1) for i in range(3)]; r.at(4.5,3.4,'LongTable'); r.at(4.2,3.4,'Parcels',0,.1,.77); r.at(5.3,3.3,'DeskClutter',2,0,.77); r.at(4.5,2.4,'WoodChair',rz=.1); r.at(4.5,6.3,'Shelving',1); r.at(4.5,6.28,'Shelving',1,pi); r.tubes([(4.5,3),(4.5,7.7)]); r.at(2.3,7.2,'WoodenCrate',1,.3)
r=Room('search'); r.wl('N',1.6,'Shelving',3); r.wl('W',4.2,'CoatHooks'); r.wl('W',6.4,'CoatHooks'); r.at(4.5,5.0,'LongTable'); r.at(4.2,5.0,'BlanketFolded',1,.3,.77); r.at(5.2,5.1,'BlanketFolded',0,-.4,.77); r.wl('E',3.0,'Bench',1,d=.3,rz=0); r.wl('E',6.0,'Lockers',2); r.at(2,2.4,'Stool'); r.tubes([(4.5,3),(4.5,6.6)],v=(0,1)); r.at(6.9,2.0,'WoodenCrate',2,.2); r.wl('S',7.6,'Radiator')
r=Room('reception'); r.wl('N',1.85,'Shelving',0); r.wl('W',3.4,'Shelving',0); r.wl('W',5.8,'Shelving',0); r.at(4.9,3.8,'ServingCounter') if 0 else [r.at(4.2+i*2.45,3.6,'LongTable') for i in range(2)]; r.at(4.2,3.6,'DeskClutter',0,pi,.77); r.at(6.6,3.6,'DeskClutter',2,pi,.77); r.at(5.4,3.6,'Typewriter',0,0,.77); [r.at(x,4.5,'WoodChair',rz=pi+.1) for x in(4.3,6.6)]; r.at(7.4,3.65,'RotaryPhone',rz=2.9,z=.77); [r.wl('E',3.0+i*.5,'FilingCabinet',i%2) for i in range(4)]; r.wl('E',6.5,sign('doc_rules',.6),z=1.7); r.wl('S',8.6,'Bench',0,d=.3); r.tubes([(3.4,4),(7.6,4),(5.5,7)]); r.wl('S',2.2,'Radiator'); r.wl('E',7.6,sign('poster_star',.8),z=2.1)
r=Room('intake'); r.wl('N',1.85,'Lockers',2); [r.wl('E',2.2+i*2.6,'Bench',1,d=.25) for i in range(3)]; [r.wl('W',2.2+i*2.6,'Bench',1,d=.25) for i in range(3)]; r.at(5.5,5.6,'Bench',1); r.at(9.6,8.1,'SlopBucket',2); r.at(1.5,1.0,'WasteBin',1); [r.wl('W',2+i*2.2,decal(['tally2','msg3','msg4'][i],.5),d=.012,z=1.2) for i in range(3)]; r.bulbs([(3.4,4.5),(7.6,4.5)],60); r.at(5.5,2.6,'DrainGrate',z=.003); m=MB(501); [m.cyl(.012,3.55,(x,0,1.78),mat='iron',seg=10) for x in np.arange(.2,10.8,.13) if not 5.0<x<6.0]; [m.box((4.8,.01,.05),(x,0,z),'iron',b=.001) for x in(2.55,8.45) for z in(.1,1.1,2.1,3.3)]; m.box((1.1,.05,.06),(5.5,0,2.2),'iron'); r.put(m.mesh('SM_HoldingBars'),0,3.9)
r=Room('guard'); r.at(6.5,1.66,'CardTable'); r.at(6.5,1.66,'PlayingCards',z=.76); [r.at(x,y,'Stool' if (x,y)!=(7.5,3.0-.02) else 'WoodChair',1,rz) for x,y,rz in((5.5,.62,.1),(7.5,.62,-.2),(5.5,2.75,.3),(7.5,2.98,pi+.2))]; r.wl('W',4.0,'RifleRack'); r.wl('W',6.8,'Lockers',1); r.wl('E',2.0,'Lockers',2); r.wl('E',4.4,'Shelving',4); r.wl('N',10.6,'Desk',d=.5); r.wl('N',10.6,'DeskClutter',1,d=.5,z=.774); r.at(10.6,7.2,'WoodChair',rz=0); r.wl('N',10.15,'RotaryPhone',d=.45,z=.774); r.wl('N',10.6,sign('map_block',1.6),z=1.95); r.wl('N',8.6,sign('poster_star',.9),z=2.0); r.wl('N',2.6,'CoatHooks'); r.at(2.0,5.2+.3,'Bench',0,.1) if 0 else None; r.wl('E',7.0,'CastIronStove',d=.45); r.at(11.9,5.9,'CoalScuttle'); r.wl('S',10.9,'Bench',1,d=.25); r.at(6.4,6.1,'LongTable'); r.at(6.1,6.1,'Kettle',z=.77); [r.at(5.6+.45*i,6.2,'TinMug',i%2,i,.77) for i in range(4)]; r.at(6.6,6.0,'EnamelBowl',1,0,.77); [r.at(x,5.2,'Stool',0,x) for x in(5.7,7.0)]; r.wl('S',4.9-.6,'WallClock',z=2.5); r.wl('S',8.9,sign('doc_rules',.5),z=1.6); r.tubes([(3.2,5.6),(9.8,5.6),(6.5,7.6)],e=55); r.at(6.5,1.7,'BareBulb',0,0,HB); r.lamp(6.5,1.7,HB-1.15,e=110,col=WARM,r=.05); r.at(12.1,.9,'WasteBin',1)
r=Room('armoury'); r.wl('N',1.55,'RifleRack'); [r.wl('W',1.8+i*2.6,'RifleRack') for i in range(2)]; [r.wl('E',1.8+i*2.6,'RifleRack') for i in range(2)]; [r.at(3.2+i*1.4,.62,'AmmoCrates',0,0) for i in range(3)]; r.at(4.5,4.6,'LongTable'); r.at(4.3,4.6,'DeskClutter',1,0,.77); [r.at(3.4+i*1.4,6.4,'AmmoCrates',0,.05*i) for i in range(2)]; r.tubes([(4.5,3),(4.5,6.4)]); r.at(7.7,7.8,'WoodenCrate',0,.1); r.at(7.6,7.0,'WoodenCrate',1,0); r.wl('S',7.8,sign('nosmoke',.6),z=1.8)
r=Room('interrogation'); r.at(5.5,4.4,'RestraintChair',rz=.12); r.at(5.5,4.4,'DrainGrate',z=.003); r.at(5.5,2.2,'PlankTable'); r.at(5.4,2.2,'DeskClutter',2,0,.78); r.at(5.5,1.3,'WoodChair',rz=0); r.at(3.6,1.6,'WoodChair',rz=-.5); r.at(7.9,5.4,'CeilingChain',z=HB); r.at(3.1,5.6,'CeilingChain',z=HB); r.wl('E',4.4,'WaterTrough',d=.45); r.wl('N',1.7,'Shelving',4); r.wl('W',3.2,'InstrumentTrolley',d=.35); r.at(8.9,3.0,'SlopBucket',0); r.at(9.4,3.2,'SlopBucket',1); r.at(8.3,7.9,'WoodenCrate',2,.2); r.wl('W',6.0,'Bench',0,d=.25); r.wl('N',8.4,sign('slogan_s4',3.0),z=2.6); r.at(5.5,3.3,'BareBulb',0,0,HB); r.lamp(5.5,3.4,HB-.75,kind='SPOT',e=700,col=(1,.80,.56),r=.05,spot_size=2.1,spot_blend=.6); r.lamp(5.5,3.4,HB-.64,e=40,col=WARM); r.at(5.9,4.9,decal('stain0',1.1,'blood') if 0 else 'StrawFloor',1); [r.wl('E',1.5+i*5.8,decal('stain'+str(i),1.2),d=.012,z=1.2) for i in range(2)]; r.wl('S',8.8,'PhotoFlood',d=.6); 
r=Room('holding'); r.wl('N',1.3,'Lockers',0); [r.wl('W',2.0+i*2.5,'Bench',1,d=.25) for i in range(2)]; [r.wl('E',2.0+i*2.5,'Bench',1,d=.25) for i in range(3)]; r.at(3.5,1.0,'SlopBucket',2); r.at(4.3,.8,'SlopBucket',1); r.bulbs([(3.5,3),(3.5,6.4)],42); r.at(3.5,4.6,'DrainGrate',z=.003); [r.wl('E',2.4+i*2,decal(['msg4','tally1','sun'][i],.5),d=.012,z=1.25) for i in range(3)]; [r.at(2.6+i,3.6+i*.8,'StrawFloor',i) for i in range(3)]
r=Room('exam'); [r.at(x,7.58,'ExamBed',rz=pi) for x in(1.30,3.06,8.34,10.1)]; [r.at(x,7.6,'IVStand',rz=x) for x in(2.2,9.25)]; r.wl('W',3.0,'MedicineCabinet'); r.wl('W',4.2,'MedicineCabinet'); r.at(6,3.0,'Desk',rz=pi); r.at(6,3.0,'DeskClutter',2,pi,.774); r.at(6,2.1,'WoodChair'); r.at(6.1,4.2,'Stool',1); r.at(8.6,4.6,'InstrumentTrolley',rz=.4); r.at(4.2,5.6,'InstrumentTrolley',rz=-.3); r.wl('E',2.2,'WashBasin'); r.wl('E',3.6,'WashBasin'); r.wl('S',9.2,'HeightChart'); r.tubes([(3.5,3),(8.5,3),(3,6.6),(9,6.6)],v=(0,0,1,0)); r.at(11.2,1.0,'WasteBin',1); r.wl('S',3.0,'Bench',0,d=.25)
r=Room('admission'); r.wl('N',1.7,'Shelving',0); r.wl('S',5.0,'HeightChart'); r.at(5,4.6,'PlateCamera',rz=pi); r.at(3.2,3.6,'PhotoFlood',rz=pi-.6+.0); r.at(6.8,3.6,'PhotoFlood',rz=pi+.6); r.at(5,.95,'Stool',1); r.at(8.6,6.4,'Desk',rz=pi/2); r.at(8.6,6.4,'DeskClutter',0,pi/2,.774); r.at(7.6,6.4,'WoodChair',rz=-pi/2); [r.wl('E',2+i*.5,'FilingCabinet',i%2) for i in range(4)]; r.wl('W',4.2,'Bench',1,d=.25); r.tubes([(5,6.4),(2.5,5)],v=(0,1)); [r.lamp(x,3.2,1.95,e=26,col=(1,.86,.68),r=.1) for x in(3.4,6.6)]; r.wl('W',7,sign('doc_rules',.6),z=1.7)
r=Room('kitchen'); r.wl('W',4.4,'CookingRange'); r.at(8.4,6.2,'ServingCounter',rz=pi/2) if 0 else r.wl('E',3.0,'ServingCounter',d=1.5); r.at(5.8,4.9,'LongTable',rz=pi/2); r.at(5.8,5.4,'Kettle',z=.77); [r.at(5.6+.25*(i%2),4.0+i*.25,'EnamelBowl',i%3,i,.77) for i in range(5)]; r.at(8.2,5.2,'LongTable',rz=pi/2); [r.at(8.2,4.4+i*.42,'TinMug',i%2,i,.77) for i in range(4)]; r.wl('N',2.2,'Shelving',2); r.wl('N',5.0,'Shelving',4); r.wl('N',7.6,'SinkTrough',0); r.wl('S',10.2,'SackPile',2); r.at(2.0,1.0,'WasteBin',0); r.at(3.0,.9,'OilDrum',1); r.tubes([(4,3),(9,3),(4,6.6),(9,6.6)],v=(0,1,0,0)); r.at(6.8,3.0,'DrainGrate',z=.003); r.at(3.7,6.9,'CoalScuttle'); r.wl('E',7.2,'Shelving',4)
r=Room('washup'); r.wl('N',1.55,'Shelving',4); [r.wl('E',2+i*2.5,'SinkTrough',i%2) for i in range(3)]; [r.wl('W',2+i*2.5,'SinkTrough',1) for i in range(2)]; r.at(4.5,4.8,'LongTable',rz=pi/2); [r.at(4.3+.22*(i%2),4+.2*i,'EnamelBowl',i%3,i,.77) for i in range(8)]; r.tubes([(4.5,3),(4.5,6.6)],v=(1,0)); r.at(4.5,2.4,'DrainGrate',z=.003); r.at(1.0,7.0,'WasteBin',0); r.wl('S',7.6,'Shelving',4)
r=Room('bath'); r.wl('N',5.5,'ShowerRun'); r.wl('W',3.4,'WaterTrough',d=.45); r.wl('W',5.7,'WaterTrough',d=.45); r.wl('E',3.0,'FireHose'); r.at(7.2,4.4,'CeilingChain',z=HB); [r.at(2+i*2.3,7.2,'DrainGrate',z=.003) for i in range(4)]; r.at(5.5,4.2,'DrainGrate',z=.003); r.wl('S',8.8,'Bench',1,d=.25); r.at(4.0,4.6,'SlopBucket',1); r.at(4.5,5.0,'SlopBucket',0); r.bulbs([(3,3.4),(8,3.4),(5.5,6.6)],58); r.wl('S',2.2,'Radiator')
r=Room('changing'); r.wl('N',1.3,'Lockers',1); r.wl('W',3.2,'CoatHooks'); r.wl('W',5.4,'CoatHooks'); r.wl('E',3.2,'CoatHooks'); r.wl('E',5.6,'Shelving',3); r.at(3.2,4.4,'Bench',1,pi/2); r.at(4.2,4.4,'Bench',1,pi/2); r.bulbs([(3.5,3),(3.5,6.6)]); r.at(1.2,1.0,'WasteBin',1)
r=Room('visiting'); 
for i,(x,y) in enumerate(((2.33,7.7),(9.4,7.7),(2.33,1.3),(9.4,1.3))):
    r.at(x,y,'VisitTable'); r.at(x,y,'VisitScreen'); [r.at(x+dx,y+dy,'WoodChair',rz=(pi if dy>0 else 0)+.12*(i-1.5)) for dx in(-.8,.8) for dy in(-.82,.82) if .35<y+dy<8.65]
r.at(6,4.4,'Desk'); r.at(6,4.4,'DeskClutter',1,0,.774); r.at(6,5.3,'WoodChair',rz=pi); r.wl('W',4.5,sign('doc_rules',.7),z=1.7); r.wl('E',4.5,sign('slogan_s3',3.0),z=2.5); r.wl('E',4.5,'Bench',1,d=.25); r.wl('W',4.5,'WallClock',z=2.6); r.tubes([(2.3,6.4),(9.4,6.4),(2.3,2.6),(9.4,2.6)],v=(0,0,1,0))
r=Room('parcel'); r.wl('N',1.7,'Shelving',4); [r.at(3.8+i*2.45,4.4,'LongTable') for i in range(2)]; r.at(3.6,4.4,'Parcels',0,0,.77); r.at(6.2,4.4,'Parcels',1,.1,.77); r.at(4.9+.25,4.4,'ParcelScale',rz=0,z=.77); r.at(7.1,4.35,'DeskClutter',1,0,.77,) ; r.at(4.4,5.3,'WoodChair',rz=pi); r.at(6.5,3.5,'Stool',1); r.wl('E',3.0,'Shelving',1); r.wl('E',5.4,'Shelving',1); r.wl('W',3.0,'Bench',1,d=.25); r.tubes([(3.5,4.4),(6.8,4.4),(5,7)],v=(0,0,1)); r.at(8.4,8.0,'WoodenCrate',0,.1); r.wl('S',8.4,sign('doc_parcel',.45),z=1.6)
r=Room('dry'); r.wl('N',1.45,'Shelving',2); r.wl('W',3.5,'Shelving',2); r.wl('W',5.8,'Shelving',2); [r.wl('E',1.6+i*2,'SackPile',i%3) for i in range(4)]; r.at(4,3.4,'SackPile',2); r.at(4,5.4,'WoodenCrate',2); r.at(4.7,5.3,'WoodenCrate',0,.2); r.at(4.3,5.4,'WoodenCrate',1,.1,.52); r.bulbs([(4,2.8),(4,6.6)]); r.at(1.0,.9,'OilDrum',2)
r=Room('cold'); r.wl('N',1.45,'Shelving',4); [r.at(4.2,1.8+i*1.7,'MeatRail') for i in range(4)]; r.wl('W',4.2,'Shelving',2); r.wl('E',4.2,'Shelving',4); r.tubes([(4,2.7),(4,6.2)],v=(1,2)); r.at(4,4.4,'DrainGrate',z=.003); r.at(1.2,1.1,'WoodenCrate',2,.1); [r.at(7.7,1.3+i*6.4,'Snowdrift',i%3,-pi/2,-.01) and None for i in range(0)]; [r.put(P('Snowdrift',i%3),7.8,1.9+i*5.0,-.01,pi/2-pi,scale=.32) for i in range(2)]
r=Room('waste'); [r.at(.8+i*.75,.75,'WasteBin',i%2,i) for i in range(5)]; r.wl('N',1.0,'Shelving',4) ; [r.at(5.2,2.4+i*.8,'WasteBin',(i+1)%2,i) for i in range(4)]; r.wl('W',4.0,'SackPile',0); r.at(3,4,'DrainGrate',z=.003); r.bulbs([(3,4.4)],55); r.wl('W',6.3,'SinkTrough',1)
r=Room('laundry'); r.wl('N',1.6,'Shelving',3); [r.at(1.3+i*1.5,2.0,'LaundryTub',0,i) for i in range(5)]; [r.wl('W',4.2+i*2.5,'SinkTrough',1) for i in range(1)]; [r.at(5.4,3.9+i*1.2,'LaundryLine',0,0,2.35) for i in range(3)]; r.wl('E',6.4,'Shelving',3); r.bulbs([(4.5,2.8),(4.5,7.4)],62); r.at(4.5,3.2,'DrainGrate',z=.003); r.wl('S',4.6,'Radiator')
r=Room('latrines'); [r.wl('S',.75+i*1.16,'LatrineRow') for i in range(7)]; r.wl('N',1.9,'SinkTrough',1); r.wl('N',7.2,'SinkTrough',0); [r.at(1.6+i*2,3.2,'DrainGrate',z=.003) for i in range(4)]; r.bulbs([(3,3.4),(6.5,5.6)],52); r.at(8.2,4,'WasteBin',0); r.at(.8,4.4,'SlopBucket',2); r.at(4.4,4.6,'Bench',1)
r=Room('waiting'); [r.at(x,y,'Bench',1) for x in(2.17,8.57) for y in(8.35,7.7,.75,1.4)]; [r.at(5.5,2.6+i*1.2,'Bench',1) for i in range(3)]; r.wl('W',4.5,sign('slogan_s2',3.2),z=2.5); r.wl('E',4.5,sign('doc_rules',.7),z=1.7); r.wl('E',2.6,'Radiator'); r.wl('W',4.5,'CastIronStove',d=.45); r.tubes([(3,3),(8,3),(5.5,6.4)],v=(0,1,0)); r.wl('E',6.0,'WallClock',z=2.5)
r=Room('registration'); r.wl('N',1.85,'Shelving',0); [r.at(4+i*2.45,4.2,'LongTable') for i in range(2)]; [r.at(4+i*2.45,4.2,'DeskClutter',i+1,0,.77) for i in range(2)]; r.at(5.3,4.2,'Typewriter',rz=pi,z=.77); [r.at(4+i*2.45,3.3,'WoodChair') for i in range(2)]; [r.wl('E',2+i*.5,'FilingCabinet',i%2) for i in range(5)]; r.wl('W',4.6,'Shelving',0); r.at(7.3,4.25,'RotaryPhone',rz=.2,z=.77); r.wl('E',6.6,sign('poster_star',.9),z=2.0); r.tubes([(3.5,3.6),(7.5,3.6),(5.5,7)],v=(0,1,0)); r.wl('W',7.0,sign('doc_visit',.45),z=1.6); r.wl('S',5.5,'Radiator')
