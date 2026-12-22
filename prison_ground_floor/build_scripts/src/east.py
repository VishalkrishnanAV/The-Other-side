# rooms: key,x0,x1,y0(south),y1(north), wall mat, floor mat, light, doors[(side,centre x)], window span
RM=[('kit',27,35,14,23,'w_kit','floordry','bulb',[('S',30.845)],(28.92,33.08)),('duty',35,43,14,23,'adminwall','floordry','tube',[('S',38.845)],(36.92,41.08)),('staffwc',43,49,14,23,'tilewall','floorstaff','tube',[('S',45.885)],(44.44,47.56)),
('property',53,62,14,23,'w_property','floordry','tube',[('S',57.315)],(55.16,59.84)),('search',62,71,14,23,'w_search','floordry','tube',[('S',66.315)],(64.16,68.84)),('reception',83,94,14,23,'adminwall','floordry','tube',[('S',88.285)],(85.64,91.36)),('intake',94,105,14,23,'w_intake','floor','bulb',[('S',99.285)],(96.64,102.36)),
('guard',27,40,2,11,'w_guard','floordry','tube',[('N',33.245),('S',29.10)],None),('armoury',40,49,2,11,'w_armoury','floordry','tube',[('N',44.315)],None),('interrogation',53,64,2,11,'w_interr','floordark','inter',[('N',58.285)],None),('holding',64,71,2,11,'w_holding','floordark','bulb',[('N',67.355)],None),('exam',83,95,2,11,'w_exam','floortile','tube',[('N',88.755)],None),('admission',95,105,2,11,'adminwall','floordry','tube',[('N',99.805)],None),
('kitchen',27,40,-11,-2,'tilewall','floorserv','tube',[('S',33.245),('N',38.5)],None),('washup',40,49,-11,-2,'tilewall','floortile','tube',[('S',44.315)],None),('bath',53,64,-11,-2,'tilewall','floortile','bulb',[('S',58.285)],None),('changing',64,71,-11,-2,'w_changing','floordry','bulb',[('S',67.355)],None),('visiting',83,95,-11,-2,'w_visit','floordry','tube',[('S',88.755),('N',89.005)],None),('parcel',95,105,-11,-2,'adminwall','floordry','tube',[('S',99.805)],None),
('dry',27,35,-23,-14,'blockdry','floordry','bulb',[('N',30.845)],(28.92,33.08)),('cold',35,43,-23,-14,'tilewall','floortile','tube',[('N',38.845)],(36.92,41.08)),('waste',43,49,-23,-14,'blockraw','flooragg','bulb',[('N',45.885)],(44.44,47.56)),('laundry',53,62,-23,-14,'block','floorserv','bulb',[('N',57.315)],(55.16,59.84)),('latrines',62,71,-23,-14,'tilewall','floortile','bulb',[('N',66.315)],(64.16,68.84)),('waiting',83,94,-23,-14,'w_waiting','floordry','tube',[('N',88.285)],(85.64,91.36)),('registration',94,105,-23,-14,'w_reg','floordry','tube',[('N',99.285)],(96.64,102.36))]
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
def ext_(a,b,op,inn): wall(m,a,b,z0,HT+.25,tk,op,inn,'extrender',step=.5,jit=.012)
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
for a,b,mt,op in((23.3,14,'w_kit',[]),(14,11,CORR,[]),(11,2,'w_guard',[]),(2,-2,CORR,[(.15,3.85,0,3.2)]),(-2,-11,'tilewall',[]),(-11,-14,CORR,[]),(-14,-23.3,'blockdry',[])): ext_((xw,a),(xw,b),op,mt)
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
n=72; R=5.63; ring=[(77+R*math.cos(2*pi*k/n),R*math.sin(2*pi*k/n)) for k in range(n)]; poly(m,ring,.004,'floordry')
for a,b in((R-.02,R+.16),(1.9,2.05)): 
    for k in range(n): q=[(77+r_*math.cos(2*pi*kk/n),r_*math.sin(2*pi*kk/n),.008) for r_,kk in((a,k),(b,k),(b,k+1),(a,k+1))]; m.raw(q,[(0,1,2,3)],'inlay')
q5=[(77+(1.7 if k%2==0 else .68)*math.cos(pi/2+k*pi/5),(1.7 if k%2==0 else .68)*math.sin(pi/2+k*pi/5),.009) for k in range(10)]; m.raw([(77,0,.009)]+q5,[(0,1+k,1+(k+1)%10) for k in range(10)],'inlayred')
def rb(u,w): a=2*pi*u; c=[(5.40,3.25),(5.86,3.25),(5.86,3.6),(5.40,3.6),(5.40,3.25)][min(4,int(w*4+.01))]; return (77+c[0]*math.cos(a),c[0]*math.sin(a),c[1])
m.grid(lambda u,w:rb(1-u,w),96,4,'conc',uv=lambda u,w,p:(u*18,w*.8)); put(m.mesh('SM_RoundHall'),c=ec)
for k in range(8): a=pi/8+k*pi/4; EF.put(P('RoundColumn'),77+R*math.cos(a),R*math.sin(a),0,k*1.3)
[EF.put(mark('K14'+'abc'[k%3],1.5,4.0,True),x_,y_,.0105,a_) for k,(x_,y_,a_) in enumerate(((73.6,-.5,pi/2+.08),(77,.35,pi/2-.05),(80.5,-.1,pi/2)))]
def tubeL(x,y,z=HB,rz=0,v=0,e=80): EF.put(P('FluorescentFixture',v),x,y,z,rz); v<2 and setattr(light((x,y,z-.24),'AREA',e if v==0 else e*.55,COOL,c=LC,shape='RECTANGLE',size=1.2,size_y=.12),'rotation_euler',(0,0,rz))
for x in(30,36.5,43,51,57.5,64,70,84.5,91,97.5,104.5): 
    tubeL(x,0,v=0 if int(x)%3 else 1,e=62 if x<60 else 85)
for i,x in enumerate((31,39,47,55,63,71.5,83,91,99,106)): tubeL(x,12.5,v=[0,1,0,2,0][i%5]); tubeL(x+1,-12.5,v=[0,2,0,1,0][i%5])
for y in(18.5,6.5,-6.5,-18.5): EF.put(P('CagedLamp'),51,y,HB); light((51,y,HB-.3),e=85,col=(1,.84,.62),r=.05,c=LC); EF.put(P('CagedLamp'),106.5,y,HB); light((106.5,y,HB-.3),e=85,col=(1,.84,.62),r=.05,c=LC)
for a in range(6): t_=a*pi/3; EF.put(P('CagedLamp'),77+3.4*math.cos(t_),3.4*math.sin(t_),HB); light((77+3.4*math.cos(t_),3.4*math.sin(t_),HB-.3),e=(78 if a in(0,1) else 40),col=(1,.84,.64),r=.05,c=LC)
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
light((107.0,0,2.1),'AREA',55,(1,.86,.66),c=LC,shape='RECTANGLE',size=2.4,size_y=1.6).rotation_euler=(0,-pi/2,0); light((71.8,0,3.1),e=70,col=(1,.84,.62),r=.05,c=LC)
for x,y in((40,-.3),(67,-.2),(90,.3),(45,-12.6),(60,-12.4),(95,-12.6),(38,12.3),(66,12.6),(51,6),(51,-7),(77,10.5)): EF.put(P('DrainGrate'),x,y,.003)
EF.put(sign('slogan_s2',4.2),45,1.895,2.72,pi); EF.put(sign('slogan_s3',4.2),58.6,-1.895,2.72,0); EF.put(sign('slogan_s1',4.2),94,1.895,2.72,pi); EF.put(sign('poster_star',1.3),71.12,6.5,2.0,-pi/2); EF.put(sign('poster_star',1.3),82.88,-6.5,2.0,pi/2); EF.put(P('Loudspeaker'),53.5,-1.88,2.9); EF.put(P('Loudspeaker'),84,1.88,2.9,pi); EF.put(P('WallClock'),82.88,6.5,2.7,pi/2)
for x,y,rz in((49.12,8,-pi/2),(70.9,-4,0)): EF.put(P('FireBucketStand'),x if x<60 else 68.9,y if x<60 else -1.89,0,rz)
EF.put(P('HandCart'),51.2,-17.5,0,pi/2+.1); EF.put(P('SackPile',0),52.4,-15.6,0,pi/2)
# ---------------------------------------------------------------- room contents
class Room(Frame):
    def __init__(f,k): r=RMD[k]; Frame.__init__(f,(r[1],r[3]),0,1,coll('Room_'+k,ec)); f.W=r[2]-r[1]; f.D=r[4]-r[3]; f.k=k; f.ws=(.1,.1,.1)
    def wl(f,side,u,n,v=0,d=0,z=0,rz=0,name=None):
        me=P(n,v) if isinstance(n,str) else n; S_,N_,W_=f.ws
        x,y,r={'S':(u,S_+d,0),'N':(u,f.D-N_-d,pi),'W':(W_+d,u,-pi/2),'E':(f.W-.1-d,u,pi/2)}[side]; return f.put(me,x,y,z,r+rz,name=name)
    def at(f,x,y,n,v=0,rz=0,z=0): return f.put(P(n,v) if isinstance(n,str) else n,x,y,z,rz)
    def tubes(f,L,rz=0,v=(0,),e=92): [ (f.at(x,y,'FluorescentFixture',v[i%len(v)],rz,HB), v[i%len(v)]<2 and setattr(f.lamp(x,y,HB-.24,kind='AREA',e=e if v[i%len(v)]==0 else e*.5,col=COOL,shape='RECTANGLE',size=1.2,size_y=.12),'rotation_euler',(0,0,rz))) for i,(x,y) in enumerate(L)]
    def wm(f,side,u,key,w,h,z,d=.012): o=f.wl(side,u,mark(key,w,h),0,d,z,pi); return o
    def fm(f,x,y,key,w,h,rz=0,z=.0045): return f.put(mark(key,w,h,True),x,y,z,rz)
    def bay(f,side,u,key,w=3.,u0=0.,h=None): return bayon(f.wl(side,u,panel(key,w,h or 2.99,u0),0,.011,0,pi),RMD[f.k][5])
    def bulbs(f,L,e=48):
        e*=1.9; [(f.at(x,y,'BareBulb',0,x,HB),f.lamp(x,y,HB-.62,e=e,col=WARM,r=.03)) for x,y in L]
ES=lambda grp,name,on=False:state(grp,name,on)
def inst(f,c): f.c0=f.c; f.c=c; return f
def back(f): f.c=f.c0; return f
r=Room('kit')   # one gap in the stock, paired hooks over the bench they serve
r.wl('N',1.45,'Lockers',2); r.wl('W',3.2,'Lockers',0); r.wl('W',5.6,'Lockers',1); r.wl('E',2.2,'Shelving',4); r.wl('E',4.4,'Shelving',3); r.wl('E',6.9,'CoatHooks'); r.wl('E',6.9,'Bench',1,d=.3); r.wl('E',6.9,'BootPairs',d=.3); r.at(3.4,4.9,'Bench',1,pi/2); r.bulbs([(4,2.6),(4,6.4)]); r.wl('S',6.6,'Radiator'); r.wl('N',5.0,'WoodenCrate',0,d=.4); r.wl('N',5.05,'BlanketFolded',1,d=.4,z=.52); r.wm('E',6.9,'K05a',1.6,.4,.98); r.fm(3.845,1.4,'K14a',1.1,2.2)
r=Room('duty')   # the ledger sits under the hand of whoever is in the chair
r.wl('N',1.45,'Lockers',1); r.wl('N',6.3,'Lockers',2); r.at(4.6,4.2,'Desk',rz=pi); r.at(5.15,4.25,'DeskClutter',0,pi,.774); r.at(4.45,3.98,'Ledger',0,.04,.774); r.at(4.45,3.42,'WoodChair',rz=.06); r.at(3.95,4.4,'RotaryPhone',rz=.3,z=.774); r.at(4.6,5.35,'WoodChair',rz=pi+.5); r.wl('E',5.0,'LongTable',d=.45); r.wl('E',4.6,'FieldRadio',d=.35,z=.77); r.wl('E',5.6,'Typewriter',d=.45,z=.77); r.wl('E',5.55,'WoodChair',d=1.15,rz=pi); r.wl('W',3.0,'FilingCabinet',0); r.wl('W',3.55,'FilingCabinet',1); r.bay('W',5.6,'W22'); r.wl('W',5.4,sign('map_block',1.4),z=1.85,d=.02); r.wl('E',2.0,'Radiator'); r.wl('S',6.6,'WallClock',z=2.4); r.tubes([(4,3),(4,6.4)]); r.lamp(4.5,4.0,1.9,e=16,col=WARM,r=.06); r.wl('S',1.0,sign('doc_rules',.45),z=1.6); r.fm(3.6,2.0,'K14b',1.1,3.0,.2)
r=Room('staffwc'); [r.wl('N',1.0+i*1.16,'LatrineRow') for i in range(4)]; [r.wl('W',1.6+i*1.1,'WashBasin') for i in range(3)]; r.tubes([(3,3),(3,6.6)],v=(0,0)); r.at(3,4,'DrainGrate',z=.003); r.wl('E',2.4,'Radiator'); r.wl('W',4.75,'TowelHung',z=1.25); r.wl('E',4.4,'Bench',1,d=.3); r.wl('E',4.2,'TowelFolded',d=.3,z=.47); r.wm('W',2.7,'K15b',1.0,.25,.72)
r=Room('property')   # least used bundles go high, the active shelf has a hole in it
r.wl('N',1.6,'Shelving',1); r.wl('N',7.2,'Shelving',4); r.wl('W',2.0,'Shelving',1); r.wl('W',4.3,'Shelving',4); r.wl('W',6.6,'Shelving',1); r.wl('E',1.6,'Shelving',4); r.wl('E',3.9,'Shelving',1); r.wl('E',6.2,'Shelving',3); r.at(4.5,2.9,'LongTable'); r.at(3.9,2.9,'Parcels',1,.35,.77); r.at(5.0,2.78,'Ledger',0,.05,.77); r.at(5.5,3.05,'InTray',z=.77); r.at(4.9,2.15,'WoodChair',rz=.08); r.at(4.5,5.9,'Shelving',1); r.at(4.5,5.88,'Shelving',4,pi); r.tubes([(4.5,3),(4.5,7.7)]); r.at(2.3,7.3,'WoodenCrate',1,.3); r.at(2.32,7.3,'Parcels',1,1.2,.52); r.wm('W',4.3,'K05b',1.6,.35,1.02); r.fm(4.3,1.2,'K14c',1.2,2.0)
r=Room('search')   # bare table, bare standing patch in front of it, clothes go to the side
r.wl('N',1.6,'Shelving',3); r.wl('W',5.4,'CoatHooks'); r.at(4.5,5.2,'LongTable'); r.wl('E',3.2,'Bench',1,d=.3); r.wl('E',3.0,'BlanketFolded',1,d=.3,z=.47); r.wl('E',6.0,'Lockers',2); r.at(3.6,6.1,'WoodChair',rz=pi-.1); r.at(5.4,6.1,'WoodChair',rz=pi+.15); r.at(5.5,5.3,'Ledger',0,pi,.77); r.tubes([(4.5,4.1),(4.5,6.9)],v=(0,1)); r.at(.9,2.0,'WoodenCrate',2,.2); r.wl('S',7.6,'Radiator'); r.fm(4.5,3.75,'K14a',1.25,1.1); r.fm(4.45,2.0,'K14b',1.0,2.6)
r=Room('reception')   # standing counter with a queue on one side only
r.wl('N',1.85,'Shelving',0); r.wl('N',4.4,'Shelving',0); r.wl('W',6.6,'Shelving',0); [r.at(2.9+i*2.64,4.2,'IssueCounter') for i in range(3)]; r.at(5.2,4.25,'Ledger',0,pi,1.0); r.at(4.3,4.35,'RotaryPhone',rz=pi+.2,z=1.0); r.at(6.6,4.3,'InTray',z=1.0); r.at(5.2,5.5,'Desk',rz=0); r.at(5.2,5.5,'Typewriter',z=.774); r.at(5.9,5.6,'DeskClutter',1,0,.774); r.at(5.2,6.3,'WoodChair',rz=pi+.1); [r.wl('E',5.4+i*.5,'FilingCabinet',i%2) for i in range(4)]; r.wl('E',2.6,sign('doc_rules',.6),z=1.7); r.wl('S',8.9,'Bench',0,d=.3); r.tubes([(3.4,4.4),(7.6,4.4),(5.5,7)]); r.wl('S',2.2,'Radiator'); r.wl('W',4.0,sign('poster_star',.8),z=2.1); r.fm(5.25,2.9,'K14b',1.0,2.6); r.fm(5.25,3.45,'K06a',.8,.5)
r=Room('intake')   # the grille is the picture : light comes from behind it and throws bars across the waiting side
r.wl('N',1.85,'Lockers',2); [r.wl('E',5.4+i*2.5,'Bench',1,d=.25) for i in range(2)]; [r.wl('W',5.2+i*2.5,'Bench',1,d=.25) for i in range(2)]; r.at(9.6,8.1,'SlopBucket',2); r.at(9.9,1.0,'WasteBin',1); r.bay('W',6.4,'W01'); r.wl('E',6.8,decal('tally2',.42),d=.012,z=.72); r.at(5.5,2.6,'DrainGrate',z=.003); m=MB(501); [m.cyl(.012,3.55,(x,0,1.78),mat='iron',seg=10) for x in np.arange(.2,10.8,.13) if not 5.0<x<6.0]; [m.box((4.8,.01,.05),(x,0,z),'iron',b=.001) for x in(2.55,8.45) for z in(.1,1.1,2.1,3.3)]; m.box((1.1,.05,.06),(5.5,0,2.2),'iron'); r.put(m.mesh('SM_HoldingBars'),0,3.9); r.at(5.5,2.2,'BareBulb',0,0,HB); r.lamp(5.5,2.2,HB-.62,e=170,col=WARM,r=.012); r.at(5.5,7.2,'BareBulb',1,0,HB); r.at(2.6,2.0,'Desk'); r.at(2.6,2.0,'Ledger',0,0,.774); r.at(2.6,1.2,'WoodChair'); r.fm(5.5,3.9,'K06b',.9,.6); r.fm(5.3,1.5,'K14c',1.1,2.6)
r=Room('guard')   # the card game owns the south end; everything else is put away against the walls
tx,ty=6.5,2.45; r.at(tx,ty,'CardTable'); r.at(6.25,ty-.78,'WoodChair',rz=.06); r.at(6.75,ty+.80,'WoodChair',rz=pi-.08); r.at(tx+1.02,ty+.05,'WoodChair',rz=pi/2+.05); r.at(tx-1.48,ty-.14,'WoodChair',rz=-pi/2-.42); r.at(tx-1.48,ty-.14,'CoatOnChair',rz=-pi/2-.42)
g1,g2,g3=ES('GuardRoom','01_CardGame',True),ES('GuardRoom','02_AlarmHeard_HandsDown'),ES('GuardRoom','03_Abandoned')
for gg in(g1,g2,g3):
    inst(r,gg); r.at(tx+.14,ty+.02,'CardScatter',0,.3,.7605); r.at(tx-.12,ty+.13,'CardDeck',0,.2,.7605); r.at(tx+.36,ty-.24,'LiquorBottle',0,.7,.7605); r.at(tx-.22,ty+.25,'Ashtray',0,.7,.7605); [r.at(tx+a,ty+b,'DrinkCup',0,a,.7605) for a,b in((-.02,-.34),(.02,.36),(.62,-.18))]; r.at(tx-.56,ty+.22,'TinMug',1,.4,.7605)
    if gg is g1: r.at(tx-.60,ty-.10,'CardHand',1,-pi/2,.7605); r.at(tx+.10,ty-.03,'CardSingle',0,.5,.767).name='PlayableCard'
    if gg is g2: [r.at(tx+a,ty+b,'CardHand',1,c_,.7605) for a,b,c_ in((-.60,-.10,-pi/2),(-.27,-.30,.1),(.30,.33,pi),(.63,.08,pi/2))]
    if gg is g3: [r.at(tx+a,ty+b,'CardSingle',0,c_,.0052 if abs(b)>.5 else .7605) for a,b,c_ in((-.3,-.95,.5),(.45,-1.05,2.1),(.95,.55,1.2),(-.3,-.27,.8),(.4,.3,2.4),(.55,.05,.3))]
    back(r)
r.wl('W',4.0,'RifleRack'); r.wl('W',6.8,'Lockers',1); r.wl('E',2.0,'Lockers',2); r.wl('E',4.4,'Shelving',4); r.wl('N',10.4,'Desk',d=.55); r.wl('N',10.6,'DeskClutter',1,d=.55,z=.774); r.at(10.4,7.45,'WoodChair',rz=.1); r.wl('N',9.85,'RotaryPhone',d=.5,z=.774); r.wl('N',10.6,sign('map_block',1.6),z=1.95); r.wl('N',8.6,sign('poster_star',.9),z=2.0); r.wl('N',2.6,'CoatHooks'); r.wl('E',7.0,'CastIronStove',d=.45); r.at(11.9,5.9,'CoalScuttle'); r.wl('S',10.9,'Bench',1,d=.25); [r.wl('N',x_,'WoodChair',d=.32) for x_ in(4.3,4.85)]; r.wl('S',4.3,'WallClock',z=2.5); r.bay('S',6.5,'W22'); r.wl('S',8.9,sign('doc_rules',.5),z=1.6); r.wl('E',5.7,'SlopBucket',0,d=.3); r.at(12.1,5.0,'Kettle') if 0 else r.at(11.95,7.0,'Kettle',z=.80)
r.tubes([(3.0,6.2),(9.8,6.4)],v=(1,0),e=34); r.at(tx,ty,'BareBulb',0,0,HB); r.lamp(tx,ty,HB-1.05,kind='SPOT',e=420,col=(1,.80,.54),r=.05,spot_size=1.75,spot_blend=.75); r.lamp(tx,ty,HB-.66,e=26,col=WARM,r=.04); r.at(9.2,.75,'WasteBin',1); r.fm(4.6,3.6,'K14a',1.2,3.4,-.5); r.fm(2.0,1.8,'K14c',1.2,2.6)
r=Room('armoury')   # everything passes over one counter; racks stand against the walls behind it
[r.at(3.1+i*2.64,5.7,'IssueCounter') for i in range(2)]; r.at(4.6,5.72,'Ledger',0,pi,1.0); r.at(5.6,5.75,'InTray',z=1.0); r.at(4.6,4.6,'WoodChair',rz=.1) ; [r.wl('W',1.75+i*2.5,'RifleRack') for i in range(2)]; [r.wl('E',1.75+i*2.5,'RifleRack') for i in range(2)]; r.wl('S',4.5,'RifleRack'); [r.wl('W',1.6+i*2.3,'AmmoCrates',d=1.05,rz=pi/2) for i in range(1)]; r.at(7.3,1.0,'AmmoCrates',0,0); r.at(7.3,2.4,'AmmoCrates',0,.04) if 0 else None; r.tubes([(4.5,3),(4.5,6.7)],v=(0,0)); r.at(8.2,8.1,'WoodenCrate',0,.1); r.wl('N',1.4,sign('nosmoke',.6),z=1.8); r.fm(4.5,7.2,'K14b',1.2,2.4); r.fm(2.3,1.4,'K04n',.9,.7); r.wm('S',4.5,'K05a',1.8,.4,1.0)
r=Room('interrogation')   # chair kept, lamp gets its feed, wall behind stays quiet, guard gets one thin strip
r.at(5.5,4.4,'RestraintChair',rz=.12); r.at(5.5,5.6,'DrainGrate',z=.003); r.at(5.5,2.2,'PlankTable'); r.at(5.15,2.2,'Ledger',0,.05,.78); r.at(6.0,2.3,'InTray',z=.78); r.at(5.4,1.3,'WoodChair'); r.at(3.6,1.6,'WoodChair',rz=-.5); r.at(8.3,5.6,'CeilingChain',z=HB); r.wl('E',4.4,'WaterTrough',d=.45); r.wl('N',1.7,'Shelving',4); r.wl('W',3.2,'InstrumentTrolley',d=.35); r.at(9.6,2.6,'SlopBucket',0); r.at(8.3,8.0,'WoodenCrate',2,.2); r.wl('W',6.0,'Bench',0,d=.25)
r.at(5.5,3.4,'BareBulb',0,0,HB); m=MB(520); m.tube([(0,0,0),(.02,.6,-.05),(0,1.4,-.02),(-.01,2.2,-.05),(0,3.27,-.02)],.006,'rubber',8); [m.box((.05,.02,.014),(0,y_,-.012),'steel') for y_ in(.05,1.4,2.8)]; r.put(m.mesh('SM_InterrogationLampFeed'),5.5,.10,HB-.004); r.wl('S',5.5,'ConduitDrop',d=.02,z=HB-.02); r.wl('S',5.5,'JunctionBox',d=.0,z=HB-1.05)
r.lamp(5.5,3.4,HB-.75,kind='SPOT',e=430,col=(1,.80,.56),r=.09,spot_size=2.0,spot_blend=.85); r.lamp(5.5,3.4,HB-.64,e=60,col=WARM,r=.04); r.lamp(5.5,7.6,2.7,kind='AREA',e=14,col=(1,.80,.60),shape='RECTANGLE',size=4.0,size_y=.3).rotation_euler=(pi/2-.35,0,0); r.lamp(1.2,1.75,1.72,kind='AREA',e=9,col=COOL,shape='RECTANGLE',size=.10,size_y=.9).rotation_euler=(0,-pi/2,0)
r.wm('S',3.6,'K05b',.7,.4,1.05); r.fm(5.5,3.55,'K06c',.8,.6); r.fm(5.5,7.2,'K14a',1.1,3.0,.05)
r=Room('holding')   # no personal items at all : a bench, the polish of shoulders, one shaft from the corridor
[r.wl('W',2.0+i*2.5,'Bench',1,d=.25) for i in range(2)]; r.wl('E',4.5,'Bench',1,d=.25); r.at(.7,8.2,'SlopBucket',2); r.bulbs([(3.5,2.6)],34); r.at(3.5,6.6,'BareBulb',1,0,HB); r.at(3.5,4.6,'DrainGrate',z=.003); [r.wm('W',2.0+i*2.5,'K05'+'ab'[i],1.7,.45,.98) for i in range(2)]; r.wm('E',4.5,'K05c',1.7,.45,.98); [r.fm(.62,2.0+i*2.5,'K14'+'bc'[i],.8,1.7) for i in range(2)]; r.lamp(3.35,9.3,2.4,kind='SPOT',e=360,col=(1,.86,.64),r=.04,spot_size=.55,spot_blend=.3).rotation_euler=(math.radians(52),0,pi)
r=Room('exam')   # four different beds, a desk that faces the aisle, matte floor
[r.at(x,7.58,'ExamBed',i,pi) for i,x in enumerate((1.30,3.06,8.34,10.1))]; [r.at(x,7.6,'IVStand',rz=x) for x in(2.2,)]; r.wl('W',2.2,'MedicineCabinet'); r.wl('W',3.4,'MedicineCabinet'); r.at(5.9,2.4,'Desk'); r.at(6.3,2.4,'DeskClutter',2,0,.774); r.at(5.55,2.25,'Ledger',0,0,.774); r.at(5.8,1.55,'WoodChair'); r.at(6.9,3.5,'Stool',1); r.at(4.35,6.9,'InstrumentTrolley',rz=-.3); r.wl('E',2.2,'WashBasin'); r.wl('E',3.4,'WashBasin'); r.wl('E',4.3,'TowelHung',z=1.25); r.wl('S',9.2,'HeightChart'); r.tubes([(3.5,3),(8.5,3),(3,6.6),(9,6.6)],v=(0,0,1,0)); r.at(11.2,1.0,'WasteBin',1); r.wl('S',3.0,'Bench',0,d=.25); r.bay('N',2.2,'W23') if 0 else None; r.wm('N',9.2,'K04n',.7,.5,.80); r.fm(5.8,5.6,'K14a',1.2,4.2)
r=Room('admission')   # camera, seat, backdrop and foot mark share one axis at x=5
r.wl('N',1.7,'Shelving',0); r.wl('S',5.0,'HeightChart'); r.at(5,4.4,'PlateCamera',rz=pi); r.at(3.3,3.0,'PhotoFlood',rz=pi-.7); r.at(6.7,3.0,'PhotoFlood',rz=pi+.7); r.at(7.4,.9,'Stool',1); r.at(8.6,6.4,'Desk',rz=pi/2); r.at(8.6,6.2,'DeskClutter',0,pi/2,.774); r.at(7.75,6.4,'WoodChair',rz=-pi/2); r.wl('E',2.0,'FilingCabinet',0); r.wl('E',2.5,'FilingCabinet',1); r.wl('E',3.0,'FilingCabinet',0); r.wl('W',3.6,'Bench',1,d=.25); r.bay('W',6.3,'W02'); r.tubes([(5,6.6)],v=(0,)); [r.lamp(x,3.0,1.95,kind='SPOT',e=130,col=(1,.86,.68),r=.1,spot_size=1.2,spot_blend=.6).__setattr__('rotation_euler',(Vector((5,.6,1.4))-Vector((x,3.0,1.95))).to_track_quat('-Z','Y').to_euler()) for x in(3.4,6.6)]; r.wl('W',7.9,sign('doc_rules',.5),z=1.7)
m=MB(530); [m.box((.05,.30,.002),(s_*.17,0,.001),'white',b=0) for s_ in(-1,1)]; [m.box((.12,.05,.002),(s_*.13,.125,.001),'white',b=0) for s_ in(-1,1)]; m.box((.90,.05,.002),(0,-.24,.001),'white',b=0); r.put(m.mesh('SM_AdmissionFootMark'),5,.72,.004); r.fm(5,1.3,'K14b',1.0,1.6)
r=Room('kitchen')   # west wall cooks, middle prepares, east hatch sends out
r.wl('W',4.4,'CookingRange'); [r.wm('W',4.4+u_,'K07s',w_,h_,z_,.012+k_*.0015) for k_,(u_,w_,h_,z_) in enumerate(((-1.35,2.6,2.6,1.9),(.1,3.0,3.0,2.0),(1.3,2.6,2.8,1.9),(0,4.6,2.2,1.6)))]; r.at(5.4,3.2,'LongTable',rz=pi/2); r.at(5.4,5.65,'LongTable',rz=pi/2); r.at(5.45,2.6,'BowlStack',z=.77); r.at(5.4,5.9,'Kettle',z=.77); [r.at(5.3+.24*(i%2),3.3+i*.13,'EnamelBowl',i%3,i,.77) for i in range(5)]; r.wl('E',3.4,'ServingCounter',d=1.7); r.wl('N',2.2,'Shelving',2); r.wl('N',5.0,'Shelving',4); r.wl('N',7.6,'SinkTrough',0); r.wl('S',10.4,'SackPile',2); r.at(2.0,1.0,'WasteBin',0); r.at(3.3,.8,'OilDrum',1); r.tubes([(4,3),(9.4,3),(4,6.6),(9.4,6.6)],v=(0,0,1,0),e=74); r.at(7.4,6.9,'DrainGrate',z=.003); r.at(3.7,7.2,'CoalScuttle'); r.wl('E',7.2,'Shelving',4); r.fm(7.35,7.35,'K09a',.8,1.0); r.fm(4.55,4.4,'K14a',1.0,4.4); r.fm(8.0,3.0,'K14c',1.1,3.6)
r=Room('washup'); r.wl('N',1.55,'Shelving',4); [r.wl('E',2+i*2.5,'SinkTrough',i%2) for i in range(3)]; r.wl('W',2.6,'LongTable',d=.45); [r.wl('W',1.75+i*.55,'BowlStack',d=.42,z=.77) for i in range(4)]; r.wl('W',5.6,'Shelving',4); r.tubes([(4.5,3),(4.5,6.6)],v=(1,0)); r.at(4.5,2.8,'DrainGrate',z=.003); r.fm(5.6,2.9,'K09b',2.0,.8); r.fm(1.55,2.6,'K09c',.6,1.7); r.at(3.4,8.2,'WasteBin',0); r.wl('S',7.6,'Shelving',4); r.wm('E',4.5,'K15a',2.0,.4,.85)
r=Room('bath')   # bare on purpose; the hose has a home and its spray has a direction
r.wl('N',5.5,'ShowerRun'); r.wl('W',3.0,'WaterTrough',d=.45); r.wl('E',4.4,'HoseHung'); r.at(5.5,4.2,'DrainGrate',z=.003); [r.at(2+i*2.3,7.2,'DrainGrate',z=.003) for i in range(4)]; r.fm(7.6,4.6,'K09a',2.8,1.7,.1); r.fm(6.15,4.35,'K09b',1.7,1.1,.1); r.wl('S',8.8,'Bench',1,d=.25); r.at(1.0,4.6,'SlopBucket',1); r.bulbs([(3,3.4),(8,3.4),(5.5,6.6)],58); r.wl('S',2.2,'Radiator'); r.wm('N',5.5,'K15b',4.0,.45,.55); r.wm('N',2.4,'K15c',2.2,.35,.40); r.wm('E',4.4,'K13a',.4,.8,.70)
r=Room('changing'); r.wl('N',1.3,'Lockers',1); r.wl('W',3.2,'CoatHooks'); r.wl('W',5.4,'CoatHooks'); r.wl('W',3.0,'Bench',1,d=.35); r.wl('W',5.5,'Bench',1,d=.35); r.wl('E',5.6,'Shelving',3); r.at(4.3,4.4,'Bench',1,pi/2); r.wl('E',2.6,'Radiator'); r.bulbs([(3.5,3),(3.5,6.6)]); r.at(6.3,.8,'WasteBin',1); [r.fm(.62,3.0+i*2.5,'K14'+'ab'[i],.9,1.7) for i in range(2)]; [r.fm(3.35-.35*(i%2)-.25*i,1.0+i*.55,'K09'+'abc'[i%3],.13,.27,.3) for i in range(5)]
r=Room('visiting')   # three screened tables and one contact station where hands can meet
CX,CY=2.33,7.7
for i,(x,y) in enumerate(((2.33,7.7),(9.4,7.7),(2.33,1.3),(9.4,1.3))):
    r.at(x,y,'VisitTable',0 if i else 1,name=None) if 0 else r.at(x,y,'VisitTable',0 if i else 1); r.at(x,y,'VisitScreen',0 if i else 1)
    for dx in((-.8,.8) if i else ()):
        for dy in(-.82,.82):
            if .35<y+dy<8.65: r.at(x+dx,y+dy,'WoodChair',rz=(pi if dy>0 else 0)+.12*(i-1.5))
HX=CX+.95; r.at(HX-.12,CY-.68,'WoodChair',rz=0).name='Contact_Chair_Prisoner'; r.at(HX+.12,CY+.68,'WoodChair',rz=pi).name='Contact_Chair_Official'; r.at(CX-.8,CY-.66,'WoodChair',rz=.1); r.at(CX-.75,CY+.66,'WoodChair',rz=pi-.1)
v1,v2,v3=ES('Visiting','01_FirstVisit_TableClear',True),ES('Visiting','02_SecondVisit_WrappedDish'),ES('Visiting','03_AfterVisit_EmptyPlace')
r.put(P('WrappedDish'),HX,CY+.05,.7605,.2,v2,'Contact_WrappedDish'); r.put(P('EmptyPlaceCloth'),HX,CY+.05,.7605,.1,v3,'Contact_EmptyPlace')
r.at(6,4.4,'Desk'); r.at(6.3,4.4,'DeskClutter',1,0,.774); r.at(5.7,4.6,'Ledger',0,pi,.774); r.at(5.8,5.25,'WoodChair',rz=pi+.06); r.bay('W',5.7,'W21'); r.wl('W',4.0,sign('doc_rules',.7),z=1.7); r.wl('E',4.5,sign('slogan_s3',3.0),z=2.5); r.wl('E',4.5,'Bench',1,d=.25); r.wl('W',4.5,'WallClock',z=2.6); r.tubes([(2.3,6.0),(9.4,6.4),(2.3,2.6),(9.4,2.6)],v=(0,0,1,0),e=62); r.lamp(HX,CY,2.5,kind='SPOT',e=95,col=(1,.86,.68),r=.12,spot_size=1.3,spot_blend=.8); r.fm(4.7,8.2,'K14b',.9,2.4,1.2); r.fm(HX,CY-.55,'K06a',.8,.5)
r=Room('parcel')   # one opened wrapping beside the scale, string next to the hand that cut it
r.wl('N',1.7,'Shelving',4); r.wl('N',4.2,'Shelving',1); [r.at(3.8+i*2.45,4.0,'LongTable') for i in range(2)]; r.at(3.3,4.0,'Parcels',0,0,.77); r.at(4.9,4.05,'ParcelScale',z=.77); r.at(5.75,3.95,'EmptyPlaceCloth',0,.3,.7705); m=MB(540); m.tube([(-.2,0,.003),(-.1,.06,.003),(.02,.02,.004),(.05,-.06,.003),(-.04,-.07,.006),(-.06,.03,.008),(.10,.09,.003),(.24,.05,.003)],.0018,'rag',6); r.put(m.mesh('SM_CutString'),6.2,3.88,.7705); r.at(6.9,4.0,'Ledger',0,pi,.77); r.at(5.6,4.85,'WoodChair',rz=pi); r.at(6.9,4.85,'WoodChair',rz=pi-.3); r.wl('E',3.0,'Shelving',1); r.wl('E',5.4,'Shelving',4); r.wl('W',3.0,'Bench',1,d=.25); r.tubes([(3.5,4.2),(6.8,4.2),(5,7)],v=(0,0,1)); r.at(8.4,8.0,'WoodenCrate',0,.1); r.wl('S',8.4,sign('doc_parcel',.45),z=1.6); r.fm(4.9,2.2,'K14c',1.1,2.8)
r=Room('dry')   # stock lives on shelves and one pallet; the empty pallet has been dragged off its dry rectangle
r.wl('N',1.45,'Shelving',2); r.wl('W',3.3,'Shelving',2); r.wl('W',5.6,'Shelving',2); r.wl('E',2.6,'Shelving',2); r.at(6.4,5.6,'PalletBunk',0,pi/2); r.at(6.4,5.1,'SackPile',0,pi/2,.14); r.at(6.45,6.2,'SackPile',1,pi/2,.14); r.at(3.2,3.6,'PalletBunk',0,.28); r.fm(4.3,4.9,'K04n',1.1,2.0,.02); r.at(5.0,1.0,'WoodenCrate',0,.2); r.at(4.0,.95,'WoodenCrate',1,.1); r.bulbs([(4,2.8),(4,6.6)]); r.at(1.0,.9,'OilDrum',2); r.fm(3.85,7.4,'K14a',1.1,2.6)
r=Room('cold'); r.wl('N',1.45,'Shelving',4); [r.at(4.2,1.8+i*1.7,'MeatRail') for i in range(4)]; r.wl('W',4.2,'Shelving',2); r.wl('E',4.2,'Shelving',4); r.tubes([(4,2.7),(4,6.2)],v=(0,1)); r.at(4,4.4,'DrainGrate',z=.003); r.at(1.2,1.1,'WoodenCrate',2,.1); [r.wm('N',3.845+s_*.95,'K08'+'ab'[s_>0],.30,2.0,1.15) for s_ in(-1,1)]; r.wm('N',3.845,'K08c',1.7,.35,2.36); r.fm(3.845,8.35,'K09a',1.3,.5)
r=Room('waste')   # bins line both walls, the wheel route runs door to bins and nowhere else
[r.at(.65,1.2+i*.78,'WasteBin',i%2,i) for i in range(5)]; [r.at(5.35,1.0+i*.8,'WasteBin',(i+1)%2,i) for i in range(4)]; r.wl('N',1.0,'Shelving',4); r.at(3,3.6,'DrainGrate',z=.003); r.bulbs([(3,3.0),(3,6.6)],50); r.wl('W',6.5,'SinkTrough',1); r.at(2.9,1.1,'HandCart',0,pi/2+.1); r.fm(2.95,6.6,'K10a',.9,3.6,.02); r.fm(2.8,3.8,'K10b',.9,3.0,.12); r.fm(3.0,8.6,'K10c',.9,.8); r.wm('E',2.2,'K12b',2.4,.6,.35)
r=Room('laundry')   # three lines, three different loads; drip marks sit under the lowest hems
r.wl('N',1.6,'Shelving',3); [r.at(1.3+i*1.5,1.6,'LaundryTub',0,i) for i in range(4)]; r.wl('W',3.6,'SinkTrough',1); [r.at(5.2+[0,.25,-.1][i],4.0+i*1.25,'LaundryLine',i,0,2.35) for i in range(3)]; [r.fm(x_,y_,'K08'+k_ if 0 else 'K09'+k_,.75,.5,a_) for x_,y_,k_,a_ in((3.6,4.0,'a',0),(6.4,5.25,'b',1),(4.9,6.5,'c',2))]; r.wl('E',2.2,'Shelving',3); r.bulbs([(4.5,2.6),(4.5,7.4)],62); r.at(4.5,2.7,'DrainGrate',z=.003); r.fm(4.0,2.45,'K09a',1.6,.6); r.wl('S',4.6,'Radiator')
r=Room('latrines'); [r.wl('S',.75+i*1.16,'LatrineRow') for i in range(7)]; r.wl('N',1.9,'SinkTrough',1); r.wl('N',7.2,'SinkTrough',0); r.at(4.4,3.2,'DrainGrate',z=.003); r.bulbs([(3,3.4),(6.5,5.6)],52); r.at(8.2,4,'WasteBin',0); r.at(.8,4.4,'SlopBucket',2); [r.fm(1.33+i*1.16,1.45,'K15'+'abc'[i%3],.5,.22) for i in range(6)]; r.wm('N',7.2,'K15b',1.6,.35,.5); r.wm('N',1.9,'K15c',1.6,.35,.5); r.fm(4.4,3.25,'K15a',.7,.6)
r=Room('waiting')   # benches face the call point on the north side; one is where people always sit
[r.at(x,y,'Bench',1) for x in(2.6,) for y in(2.0,3.5,5.0)]; [r.at(x,y,'Bench',1) for x in(8.0,) for y in(2.0,3.5)]; r.wl('N',8.4,'Desk',d=.6); r.wl('N',8.4,'Ledger',d=.65,z=.774,rz=pi); r.wl('N',8.4,'WoodChair',d=.12) if 0 else None; r.wl('N',9.6,sign('doc_visit',.45),z=1.6); r.bay('W',4.0,'W15'); r.wm('W',7.0,'K04n',.8,1.0,1.65,.013); r.wl('W',4.5,sign('slogan_s2',3.2),z=2.75,d=.02); r.wl('E',4.5,sign('doc_rules',.7),z=1.7); r.wl('E',2.2,'Radiator'); r.wl('S',5.4,'CastIronStove',d=.45); r.tubes([(3,3.4),(8,3.4),(5.5,6.8)],v=(0,1,0)); r.wl('E',6.0,'WallClock',z=2.5); [r.fm(2.1+i*.5,5.42,'K06'+'abc'[i],.42,.30,.1*i) for i in range(3)]; r.fm(5.25,6.2,'K14a',1.2,4.0)
r=Room('registration')   # seated writing, papers move left to right into the tray
r.wl('N',1.85,'Shelving',0); r.at(3.3,3.6,'Desk'); r.at(3.3,3.55,'Ledger',0,pi,.774); r.at(3.3,4.35,'WoodChair',rz=pi+.05); r.at(3.1,2.8,'WoodChair',rz=.1); r.at(3.85,3.7,'InTray',z=.774); r.at(6.8,3.6,'Desk'); r.at(6.75,3.7,'Typewriter',rz=0,z=.774); r.at(6.8,4.4,'WoodChair',rz=pi-.1); r.at(7.35,3.6,'InTray',z=.774); r.at(6.2,3.75,'RotaryPhone',rz=pi,z=.774); [r.wl('E',3+i*.5,'FilingCabinet',i%2) for i in range(5)]; r.wl('W',4.6,'Shelving',0); r.wl('E',7.2,sign('poster_star',.9),z=2.0); r.tubes([(3.3,3.8),(7,3.8),(5.5,7)],v=(0,0,1)); r.wl('W',7.0,sign('doc_visit',.45),z=1.6); r.wl('S',5.5,'Radiator'); r.fm(4.4,6.2,'K14b',1.1,4.0,-.35)
# blocking tests : people-sized stand-ins on the poses the cutscenes need (render hidden)
bt=BT('Visit_Handshake'); V_=Frame((83,-11),0,1,bt); V_.put(P('StandIn',1),HX-.12,CY-.65,0,0,name='TEST_Prisoner_RightHand'); V_.put(P('StandIn',1),HX+.12,CY+.65,0,pi,name='TEST_Official_RightHand'); V_.put(P('WristCuffs'),HX-.16,CY-.45,.74,0,name='TEST_Cuffs')
bt=BT('Guard_Cards'); V_=Frame((27,2),0,1,bt); V_.put(P('StandIn',2),6.25,ty-.68,0,.06,name='TEST_Player_S'); V_.put(P('StandIn',2),6.75,ty+.70,0,pi,name='TEST_Player_N'); V_.put(P('StandIn',2),tx+.93,ty+.05,0,pi/2,name='TEST_Player_E'); V_.put(P('CardHand',0),6.33,ty-.22,.90,0,name='TEST_Hand_S')
