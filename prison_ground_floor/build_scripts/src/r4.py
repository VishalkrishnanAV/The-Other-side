"""atlas views 49 to 64: lift, three long halls, four west links, four round hall links, four end links"""
from r1 import dolly
from r3 import *
import r3
from p11 import stairs
def recol(o,mt):
    """give one placed object its own copy of the mesh in another finish"""
    k=o.data.name+'_'+mt; me=bpy.data.meshes.get(k)
    if not me: me=o.data.copy(); me.name=k; me.materials[0]=material(mt)
    o.data=me; return o
_n=r3._n
def chipedge(r,p,da,db,z0,z1,w=.05,seed=0,mt='plasterraw'):
    """spalled arris: ragged bare plaster wrapped round an outside corner. p corner, da/db unit directions along the two faces, away from the corner"""
    p,da,db=[np.array(q,float) for q in(p,da,db)]; na,nb=-db,-da; m=MB(seed+60); n=max(12,int((z1-z0)/.02)); R=lambda z,k:max(.004,w*(.25+1.7*max(0,_n(k*3.1,z*2.3,seed)+.28)+.9*_n(k,z*11,seed+2)+.35*_n(k,z*31,seed+4)))*math.sin(pi*min(1,max(.0,(z-z0)/(z1-z0)*8,))/2)**.5*(1 if z1-z0>2 else math.sin(pi*(z-z0)/(z1-z0)))
    def f(u,q):
        z=z0+(z1-z0)*q; s=2*u-1; a,b=R(z,1),R(z,2); k=abs(s); d=da*a*k if s<0 else db*b*k; o=(na*.004*(1 if s<=0 else 0)+nb*.004*(1 if s>=0 else 0))*(1-.6*k); return r.w(*(p+d+o),z+.006*_n(u*5,z*20,3))
    m.grid(f,8,n,mt); put(m.mesh('SM_ChippedCorner_'+r.k),c=r.c)
def W_(r,pts,mt,z0=0,z1=None,dado=1.17,t=.2,ops=(),name='Pier'):
    """free standing wall run through room points, seen from its right hand side when walking along it"""
    m=MB(len(pts)*7+int(pts[0][0]*10)%50); mm=matdado(mt,dado); P=[np.array(p[:2],float) for p in pts]; N=[]   # the visible face lies on the line, the thickness goes behind it
    for a,b in zip(P,P[1:]): d=(b-a)/np.linalg.norm(b-a); N.append(np.array([-d[1],d[0]]))
    Q=[]
    for i,q in enumerate(P):
        k=[N[j] for j in(i-1,i) if 0<=j<len(N)]; n=sum(k); n=n/max(.35,np.dot(n,k[0])) if len(k)>1 else n; Q.append(tuple(q+n*t/2))
    pts=Q if np.linalg.norm(P[0]-P[-1])>.01 or len(P)<3 else pts
    E=[0]*len(P)   # outside corners: run both faces on to the arris so no slot shows
    for i in range(1,len(P)-1):
        d0,d1=[(P[j+1]-P[j])/np.linalg.norm(P[j+1]-P[j]) for j in(i-1,i)]; c_=d0[0]*d1[1]-d0[1]*d1[0]; E[i]=t/2*math.tan(min(2.4,math.acos(max(-1,min(1,float(d0@d1)))))/2)-.0008 if c_>.05 else 0
    for i,(a,b) in enumerate(zip(pts,pts[1:])): wall(m,r.w(*b)[:2],r.w(*a)[:2],z0,z1 or r.H,t,[(math.dist(a,b)-o[1],math.dist(a,b)-o[0],o[2],o[3]) for o in ops if o[4:]in((),(i,))],mm,mm,step=.5,disp=1,ext=(E[i+1],E[i]))
    return put(m.mesh(f'SM_{name}_{r.k}'),c=r.c)
def slab(r,x0,x1,y0,y1,floor='z_floor',ceil='z_ceil',H=None):
    P4=[r.w(*q)[:2] for q in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; m=MB(1); poly(m,P4,.0,floor); put(m.mesh('SM_Floor_'+r.k),c=r.c); m=MB(1); poly(m,P4,H or r.H,ceil,False); put(m.mesh('SM_Ceiling_'+r.k),c=r.c)
def bay(r,u,w,L,mt,h=2.3,dado=1.17,sd='F',win=None,lamp=None,floor='z_floor',H=None,open_=None):
    """the next space seen through an opening"""
    x,y,_=r.pt(sd,u,0,-.2); q=Fr(r.w(x,y)[:2],r.a+{'F':0,'L':pi/2,'R':-pi/2,'B':pi}[sd],r.c); q.k=r.k+'_next'; q.H=H or r.H; q.W=w
    W_(q,[(-w/2,0),(-w/2,L)],mt,dado=dado,name='WallL'); W_(q,[(w/2,L),(w/2,0)],mt,dado=dado,name='WallR'); W_(q,[(-w/2,L),(w/2,L)],mt,dado=dado,name='WallF',ops=[(w/2+win[0]-win[2]/2,w/2+win[0]+win[2]/2,win[1]-win[3]/2,win[1]+win[3]/2)] if win else ([open_] if open_ else [])); slab(q,-w/2,w/2,-.21,L,floor)
    if win: q.at(window(win[2],win[3],win[4],win[5],pane='paneblue',bars=len(win)>6),win[0],L,pi,win[1])
    if lamp: q.at('CageLamp',lamp[0],lamp[1],0,q.H); q.lamp(lamp[0],lamp[1],q.H-.34,lamp[2],lamp[3] if len(lamp)>3 else WARM)
    return q
def swag(r,sd,L,rad=.009,n=3,mat='cable'):
    """bundle of cables sagging between clips. L = [(u,z)...]"""
    mat=mat if mat in M else 'rubber' if 'rubber' in M else 'black'
    for k in range(n):
        P_=[]
        for (u0,z0),(u1,z1) in zip(L,L[1:]):
            for t in np.linspace(0,1,14)[:-1]: P_.append(r.w(*r.pt(sd,u0+(u1-u0)*t,z0+(z1-z0)*t-(.05+.035*k)*4*t*(1-t)*abs(u1-u0)-k*.02,.03+.012*k)))
        P_.append(r.w(*r.pt(sd,*L[-1],.03+.012*k))); m=MB(k); m.tube(P_,rad,mat,10,2); put(m.mesh('SM_SwagCable'),c=r.c)
def grate(r,x,y,w,d,rz=0,n=9):
    m=MB(5); [m.box((w+.12,.06,.016),(0,s*(d/2+.03),.004),'steelrust',b=.003) for s in(-1,1)]; [m.box((.06,d,.016),(s*(w/2+.03),0,.004),'steelrust',b=.003) for s in(-1,1)]; [m.box((w/n*.42,d,.012),(-w/2+w/n*(k+.5),0,.004),'steeldark',b=.002) for k in range(n)]; m.box((w,d,.002),(0,0,.0015),'black',b=0); return r.at(m.mesh(f'SM_DrainGrate_{int(w*100)}'),x,y,rz)
def longgrate(r,a,b,w=.16):
    L=math.dist(a,b); return grate(r,(a[0]+b[0])/2,(a[1]+b[1])/2,L,w,math.atan2(b[1]-a[1],b[0]-a[0]),max(6,int(L/.032)))
def drops(r,sd,u,z0,rad=.012,n='SwitchBox',v=0,top=None): r.cond([(sd,u,top or r.H-.08),(sd,u,z0+.08)],rad); return r.wl(sd,u,n,v,z=z0)
def ds(r,sd,u,mt='doorblue',W=.95,H=2.1): r.wl(sd,u,doorframe(W,H,mt),d=.10); q=r.wl(sd,u,doorleaf(W,H,mt),d=.05); q.location=Vector(r.w(*r.pt(sd,u+(-W/2+.062 if sd in 'FL' else W/2-.062)*(1 if sd!='L' else 1),0,.05))); return q
# ---------------------------------------------------------------- 49
DEF('gateiron','@rusty',1,c='4a4844',rust=.45,dirt=.3,rough=.45)
@view(49)
def lift():
    r=RV(49,'lift',[(205,432,'XL',0,0),(280,432,'X1',0,0),(672,432,'X2',0,0),(205,175,'XL',0,1.60),(672,176,'X2',0,1.60),(895,395,'?',0,0) if 0 else (890,176,'?',0,1.60)],'z_eSIx' if 0 else 'z_lNO',dado=1.6,W=7,D=6,fix=dict(H=3.5,cz=1.45,yaw=0.),init=dict(XL=2.4,X1=2.9,X2=5.),skip='LRBF')
    p=r.p; XL,X1,X2=p['XL'],p['X1'],p['X2']; mt=M and ('z_eSIx' if 0 else 'z_lNO'); w=X2-X1; c=(X1+X2)/2; R_=X2+2.35
    W_(r,[(XL,9),(XL,0),(X1,0)],mt,dado=1.6); W_(r,[(X2,0),(R_,0),(R_,-7)],mt,dado=1.6,name='WallR'); xl=XL-2.1; wa=min(5.2,max(1.6,r.bk(48,300,'X',xl)[1])); wb=wa+1.15; W_(r,[(xl,-7),(xl,9)],mt,dado=1.3,name='SideWall',ops=[(7+wa,7+wb,1.05,2.35)]); W_(r,[(xl,9),(XL,9)],mt,dado=1.3,name='SideEnd'); r.at(window(1.15,1.3,2,3,pane='paneblue',bars=False,barn=9),xl-.10,(wa+wb)/2,pi/2,1.70)
    [slab(r,*q,'z_floorwet') for q in(((xl-.1,R_+.1,-7,.1),(xl-.1,XL+.1,.1,9.1)) if ra.J else ((xl-.1,R_+.1,-7,9.1),))]; s=w/2.30; r.at('LiftFrame',c,0,pi,0,s=(s,1,1)); r.at('LiftCar',c,.18,pi,0,s=(s,1,1)); r.at('LiftGate',c,-.03,pi,0,s=(s,1,1)); q=sit(r,'CheckerPlate',482,470,0); 
    r.at('PalletFlat',c-.1,1.0,0,.03); r.at('CrateOld',c-.1,1.0,0,.17,0,s=1.25); 
    X,Y=r.g(782,440); r.at('PlatformTrolley',X,Y,-.12); u=r.on('F',722,220)[0]; r.at('PushBox',u,-.02,pi,r.on('F',722,220)[1]); r.cond([(u,-.03,r.on('F',722,200)[1]),(u,-.03,2.75),(R_-.05,-.03,2.75),(R_-.03,-3,2.75)],.016)
    r.at('PendantTin',c,-.55,0,3.5); r.lamp(c,-.55,2.72,75,(1,.86,.68)); m=MB(1); m.box((.9,.5,3.5),(0,0,0),'black',b=0) if 0 else None; m.box((w,.2,.5),(c,.35,3.25),'black',b=0); m.box((w+.4,.05,3.5),(c,2.15,1.75),'steeldark',b=0); [m.box((.05,2.1,3.5),(c+s_*(w/2+.12),1.1,1.75),'steeldark',b=0) for s_ in(-1,1)]; r.at(m.mesh('SM_LiftShaftShade'),0,0)
    r.at('CageLamp',XL-.5,3.2,0,3.5); r.lamp(XL-.5,3.2,3.1,30,(.8,.9,1)); r.cond([(xl+.12,-3,3.1),(xl+.12,8,3.1)],.03,mat='pipe'); r.cond([(xl+.12,-3,2.95),(xl+.12,8,2.95)],.018); r.at(doorleaf(.95,2.1,'doorgreen'),xl+.08,6.2,pi/2,0); o=r.lamp(xl+.15,(wa+wb)/2,1.7,9,(.6,.75,1),kind='AREA',size=1.); o.rotation_euler=(0,-pi/2,r.a); dtracks(r,[(c-.55,-.3),(c-.55,-1.5)],.12,None,'d_scuff',.012); dtracks(r,[(c+.55,-.3),(c+.55,-1.5)],.12,None,'d_scuff',.012); r.fill(9); return r
# ---------------------------------------------------------------- long halls
def tubes(r,L,rz=0,e=46,n='TubeCaged' ,x=None):
    for y in L: r.at(n,x or r.W/2,y,rz,r.H); o=r.lamp(x or r.W/2,y,r.H-.22,e,(.88,.95,1),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.12); o.rotation_euler=(0,0,r.a+rz)
DEF('hatchview','@window',1,c1='3d5560',c2='6c8b96',e=.32); DEF('steeldoorold','@rusty',1,c='565b5e',rust=.32,dirt=.55,rough=.5,streak=.8)
@view(50)
def central():
    r=RV(50,'central',[(356,338,0,0,0),(605,338,'W',0,0),(356,254,0,0,1.17),(605,254,'W',0,1.17),(108,243,0,'?',1.17),(890,255,'W','?',1.17),(108,505,0,'?',0),(890,490,'W','?',0)],'z_central',fix=dict(H=2.95),D=8.6,skip='LF')
    W,H,O=r.W,r.H,r.on; a,b=sorted((O('L',197,440)[0],O('L',222,400)[0])); b=max(b,a+.95); D=r.D; W_(r,[(0,-D),(0,0)],'z_central',name='WallL',ops=[(D-b,D-a,0,2.12)]); w0,w1=r.on('F',395,300)[0],r.on('F',583,300)[0]; W_(r,[(0,0),(W,0)],'z_central',name='WallF',ops=[(w0,w1,0,2.42)])
    q=bay(r,(w0+w1)/2,W,7.5,'z_central',open_=(W*.18,W*.82,0,2.35)); tubes(q,[2.,5.4],e=34,x=1e-6)
    if not ra.J: q2=Fr(q.w(0,7.6)[:2],q.a,r.c); q2.k=r.k+'_n2'; q2.H=H; q2.W=W+2; W_(q2,[(-W/2-1,0),(-W/2-1,6),(W/2+1,6),(W/2+1,0)],'z_round',name='Round'); slab(q2,-W/2-1,W/2+1,0,6); q2.at('HallColumn',.45,2.2); q2.at('HallColumn',-1.6,3.6); q2.lamp(0,2,2.6,45,(.85,.95,1))
    k=bay(r,(a+b)/2,3,3.4,'z_kit','',sd='L') if 0 else bay(r,(a+b)/2,3.,3.4,'z_kit',sd='L'); k.lamp(.2,1.6,2.5,190,(1,.62,.24)); k.lamp(-.1,.7,2.0,60,(1,.62,.24)); k.at('SinkConc',-1.1,2.2,-pi/2); r.wl('L',(a+b)/2,doorframe(b-a+.02,2.12,'ochredoor')); r.at(doorleaf(b-a,2.1,'ochredoor'),.03,-(a+.05),.12-0*pi,0,name='Door_central_ochre'); u=O('L',327,320)[0]; ds(r,'L',u,'doorgreen')
    beams(r,[-.6,-2.3,-4.0,-6.6],.30,.24); tubes(r,[-1.4,-4.9],e=70); 
    x0,z1=O('R',728,170); x1,z0=O('R',817,285); uh=(x0+x1)/2; wh=abs(x1-x0); m=MB(4); m.box((wh,.02,.95),(0,.004,0),'hatchview',b=0); [m.box((.012,.01,.95),(wh*t,.016,0),'steeldark',b=0) for t in(-.17,.17)]; m.box((wh,.01,.02),(0,.016,.12),'steeldark',b=0); r.wl('R',uh,m.mesh('SM_HatchGlow'),z=1.62); m=MB(5); [m.box((.07,.10,1.05),(s*wh/2,.04,0),'steeldark',b=.005) for s in(-1,1)]; [m.box((wh+.07,.10,.07),(0,.04,s*.5),'steeldoorold',b=.005) for s in(-1,1)]; m.box((wh,.03,.30),(0,.05,.34),'steeldoorold',b=.004); m.box((wh+.24,.36,.04),(0,.20,-.52),'steeldoorold',b=.006); r.wl('R',uh,m.mesh('SM_ServingHatch'),z=1.62); r.wl('R',uh,'PotAlu',0,z=1.12,d=.20,s=.8)
    X,Y=r.g(683,400); r.at('KitchenCart',min(W-.32,X),Y,pi/2); drops(r,'R',O('R',862,195)[0],O('R',862,198)[1]); pipes(r,'R',.3,D-1,((.10,.02,.05),(.17,.016,.04),(.24,.012,.04))); pipes(r,'L',.3,D-1,((.12,.02,.05),))
    dtracks(r,[(W*.42,-.2),(W*.40,-4),(W*.46,-8)],.5,.55,'d_scuff'); dtracks(r,[(W*.7,-.4),(W*.62,-3),(W*.72,-6.5)],.03,.5)
    p=p_=r.p; y=p['cy']+.8; xl=r.bk(100,300,'Y',y)[0]; xr=r.bk(893,300,'Y',y)[0]; recol(r.at('YardLeaf',xl,y,pi-.25,0,name='SteelGateLeaf_L'),'gategreen'); r.at(doorframe(1.,2.4,'gategreen'),xr+.52,y,pi); m=MB(6); [m.box((.07,.05,.15),(xl-.03,y-.03,z),'gategreen',(0,0,0),b=.006) for z in(.6,1.62)]; m.tube([(xl-.07,y-.03,1.05),(xl-.07,y-.11,1.06),(xl-.07,y-.11,1.31),(xl-.07,y-.03,1.32)],.011,'steel',14,4); m.box((.05,.012,.33),(xl-.07,y-.03,1.18),'steel',b=.004); r.at(m.mesh('SM_GateFittings'),0,0); r.fill(9); return r
@view(51)
def north():
    r=RV(51,'north',[(540,286,0,0,0),(632,286,'W',0,0),(540,251,0,0,1.17),(632,251,'W',0,1.17),(250,500,0,'?',0),(868,455,'W','?',0),(220,234,0,'?',1.17),(957,221,'W','?',1.17)],'z_north',fix=dict(H=2.95),D=20,skip='LF')
    W,H,O,D=r.W,r.H,r.on,r.D; q=lambda x,y:O('L',x,y); a0,z0=q(8,322); a1,z1=q(222,90); a,b=sorted((max(-D,a1),min(a0,D-.15))); W_(r,[(0,-D),(0,0)],'z_north',name='WallL',ops=[(D-b,D-a,1.02,2.32)]); d0,d1=O('F',564,250)[0],O('F',603,250)[0]; W_(r,[(0,0),(W,0)],'z_north',name='WallF',ops=[(d0,d1,0,2.15)]); yardback(r,'F',(d0+d1)/2)
    uw=(a+b)/2; w=b-a; m=MB(3); [m.box((.05,.07,1.32),(-w/2+w*t,-.0,0),'browndoor' if 0 else 'greyplank',b=.004) for t in(0,.33,.66,1)]; [m.box((w,.07,.05),(0,-.0,s*.64),'greyplank',b=.004) for s in(-1,1)]; m.box((w,.05,.04),(0,-.0,.30),'greyplank',b=.004); m.box((w+.1,.22,.045),(0,.05,-.68),'greyplank',b=.005); m.box((w,.004,1.28),(0,-.05,0),'paneglass',b=0); r.wl('L',uw,m.mesh('SM_OfficeWindow'),z=1.67)
    o=bay(r,uw,max(w+.6,3.),3.2,'z_duty',sd='L'); o.lamp(.3,1.8,2.0,60,(1,.86,.66)); o.at('BareBulb2',.3,1.8,0,H); o.at('FileCab',.9,2.8,pi,0,0,s=(1.2,1,1.3)); o.at('DeskOak',.2,.62,pi); o.at('PaperPile',.5,.62,.3,.785); o.at('SlatChair',-.7,1.4,2.4,0,2); o.at('TinMug',.85,.5,0,.785)
    ds(r,'L',O('L',282,300)[0],'steeldoorold',1.0,2.1); u,z=O('L',360,217); r.wl('L',u,'VentGrille',z=z,s=1.3); X,Y=r.g(404,395); r.at('BenchLong',.30,Y,pi/2,0,1,s=(.8,1,1)); X,Y=r.g(800,430); r.wl('R',-Y,'RadPanel',0,z=0,d=.02); ds(r,'R',O('R',897,300)[0],'browndoor',1.0,2.1); u=O('R',738,300)[0]; m=MB(1); m.box((.92,.012,2.05),(0,.006,1.03),'backlitblue',b=0); r.wl('R',u,m.mesh('SM_ColdDoorGlow')); r.wl('R',u,doorframe(.95,2.1,'doorgreen')); l=r.lamp(W-.12,-u,1.3,30,(.45,.8,1),kind='AREA',size=.9); l.rotation_euler=(0,pi/2,r.a)
    for sd,xs in(('L',(460,497,520)),('R',(690,665,645))):
        for x in xs: u=O(sd,x,270)[0]; 0<u<D-1 and ds(r,sd,u,'browndoor' if sd=='R' else 'doorgreen')
    n=max(3,int(D/3.1)); beams(r,[-.9-3.1*i for i in range(n)],.30,.28); X,Y=r.g(596,565-541,H-.3); ys=[Y,-D*.55,-D*.32,-2.2]
    for i,y in enumerate(ys): r.at('CageLamp',W*.52,y,0,H,1); r.lamp(W*.52,y,H-.34,55 if i else 80,(1,.93,.82))
    pipes(r,'L',.2,D-.5,((.10,.022,.05),(.18,.03,.06),(.27,.012,.04))); pipes(r,'R',.2,D-.5,((.12,.055,.09),(.26,.035,.07))); r.at(mark('K16a',.9,.6,True),*r.g(432,483),.3,.004); r.fill(8,front=.9); return r
DEF('backlitblue','@flat',1,c='4f86a8',emit=.8)
@view(52)
def south():
    r=RV(52,'south',[(283,268,0,0,0),(347,268,'W',0,0),(100,500,0,'?',0),(560,345,'W','?',0),(930,470,'W','?',0),(0,222,0,'?',1.17),(925,229,'W','?',1.17)],'z_south',fix=dict(H=2.95),D=20,skip='R')
    W,H,O,D=r.W,r.H,r.on,r.D; a,b=sorted((O('R',835,200)[0],O('R',932,200)[0])); b=min(max(b,a+.95),D-.05); W_(r,[(W,0),(W,-D)],'z_south',name='WallR',ops=[(a,b,0,2.12)]); k=bay(r,(a+b)/2,3.2,3.2,'z_twash',sd='R',floor='z_floortile'); k.lamp(-.3,1.3,2.4,230,(1,.80,.52)); r.wl('R',(a+b)/2,doorframe(b-a+.02,2.12,'doorgreen')); r.at(doorleaf(b-a,2.1,'doorgreen'),W-.05,-(a+.03),pi/2+pi/2+.35,0,name='Door_south_wash'); [k.at(n,x,y,rz,z,v) for n,x,y,rz,z,v in(('SinkConc',-1.28,1.3,-pi/2,0,0),('EnamelBowl',-1.25,.75,0,.86,0),('EnamelBowl',-1.25,1.15,0,.86,0),('EnamelBowl',-1.25,1.55,0,.86,0),('WallTap',-1.58,1.35,-pi/2,1.2,0))]
    X,Y=r.g(125,460); r.wl('L',-Y,'RadPanel',1,s=(1.15,1.15,1.25)); r.cond([(.09,Y-.62,.0),(.09,Y-.62,H)],.045,mat='pipe'); r.cond([(.09,Y+.62,.0),(.09,Y+.62,H)],.045,mat='pipe'); X,Y=r.g(215,470); r.at('BenchLong',max(.62,X),Y+1.1,pi/2,0,0,s=(.8,1,1)); X,Y=r.g(480,322); r.at('BenchLong',W-.3,Y,pi/2,0,1,s=(.75,1,1)); p0=r.g(505,515); p1=r.g(330,275); longgrate(r,p0,p1,.17); drops(r,'L',O('L',165,200)[0],O('L',165,200)[1])
    ds(r,'R',O('R',467,240)[0],'doorgreen'); [ds(r,'L',O('L',x,260)[0],'doorgreen') for x in(243,268) if 0<O('L',x,260)[0]<D]; beams(r,[-2.5-3.5*i for i in range(int(D/3.5))],.24,.2,steel=True); X,Y=r.g(495,24,H-.15); 
    for i,y in enumerate((Y,-D*.62,-D*.4,-D*.2)): r.at('TubeLight',W*.56,y,pi/2*(i>0)+.05,H); o=r.lamp(W*.56,y,H-.2,75 if i==0 else 45,(.84,.96,1),kind='AREA',shape='RECTANGLE',size=1.25,size_y=.12); o.rotation_euler=(0,0,r.a+pi/2*(i>0))
    pipes(r,'L',.2,D-.5,((.10,.03,.06),(.20,.022,.05))); swag(r,'R',[(O('R',925,30)[0],H-.10),(O('R',690,90)[0],H-.12),(O('R',600,130)[0],H-.10),(3,H-.1)]); dtracks(r,[(W*.8,-D+3.2),(W*.72,-D+6),(W*.7,-6)],.03,.5); r.fill(8); return r
# ---------------------------------------------------------------- west links
@view(53)
def lNO():
    r=RV(53,'lNO',[(377,315,0,0,0),(577,315,'W',0,0),(218,450,0,'Y1',0),(745,450,'W','Y1',0),(377,240,0,0,1.17),(577,240,'W',0,1.17),(218,240,0,'Y1',1.17),(377,155,0,0,'H')],'z_lNO',D=8,init=dict(Y1=-4.5,cy=-8.,cx=1.8,W=3.6,cz=1.5),skip='LRB',fix=dict(yaw=0.,f=1190.),wins=(('F',405,163,550,206,4,1,dict(pane='paneblue',bars=False)),))
    W,H,O=r.W,r.H,r.on; y1=r.p['Y1']; g_=lambda x:r.bk(x,300,'Y',y1)[0]; xa,xb=g_(90),g_(872); D=r.D
    W_(r,[(-3.4,y1),(xa-1.0,y1),(xa,y1),(0,y1),(0,0)],'z_lNO',name='PierL',ops=[(0,1.0,0,2.12,1)]); W_(r,[(W,0),(W,y1),(xb,y1),(xb+1.0,y1),(xb+3.4,y1)],'z_lNO',name='PierR',ops=[(0,1.0,0,2.12,2)]); W_(r,[(-3.4,-D),(-3.4,y1)],'z_lNO',name='EndL'); W_(r,[(xb+3.4,y1),(xb+3.4,-D)],'z_lNO',name='EndR'); t_=y1+3.1 if ra.J else 3; slab(r,-3.4,0,-D,t_); slab(r,W,xb+3.4,-D,t_)
    for x0,x1,n in((-3.4,-.15,'L'),(W+.15,xb+3.4,'R')): W_(r,[(x0,y1+3),(x1,y1+3)],'z_lNO',name='Side'+n); r.lamp((x0+x1)/2,y1+1.6,H-.45,60,(.6,.76,1))
    r.at(doorframe(1.0,2.12,'doorgreen'),xa-.5,y1,pi); r.at(doorframe(1.0,2.12,'doorgreen'),xb+.5,y1,pi); r.at('WashBasin' if 0 else 'BasinWall',xa-.62,y1+2.9,pi); r.cond([(xa-.55,y1+2.85,0),(xa-.55,y1+2.85,H)],.04,mat='pipe'); r.at('SteelShelf',xb+.7,y1+2.6,pi); [r.at('FoldPile',xb+.6+.35*i,y1+2.6,.1*i,z) for i in(0,1) for z in(.75,1.25)]; r.at('Trunk',xb+.8,y1+2.5,pi,.12)
    m=MB(2); m.box((xb+6.8,.35,.36),((W)/2,y1-.05,H-.18),'z_ceil',b=.012); r.at(m.mesh('SM_LinkBeam'),0,0); r.cond([(-3.3,y1-.30,H-.40),(-.05,y1-.30,H-.40),(-.05,y1-.30,H-.10),(W+.05,y1-.30,H-.10),(W+.05,y1-.30,H-.40),(xb+3.3,y1-.30,H-.40)],.036,mat='pipe'); m=MB(3); [m.lathe([(.040,-.05),(.055,-.045),(.055,.045),(.040,.05)],20,'pipe',(x,y1-.30,z),(0,pi/2,0) if h else (0,0,0)) for x,z,h in((-.14,H-.4,1),(-.05,H-.2,0),(W+.05,H-.2,0),(W+.14,H-.4,1),(-.05+.12,H-.1,1),(W-.07,H-.1,1))]; r.at(m.mesh('SM_PipeElbows'),0,0)
    X,Y=r.g(476,95,H-.45); r.at('CageLamp',X,Y,0,H-.18); r.cond([(X,Y,H),(X,Y,H-.18)],.012); r.lamp(X,Y,H-.52,85,(1,.70,.40)); r.cond([(X,Y,H-.03),(W-.35,Y,H-.03),(W-.35,y1+.4,H-.03)],.012); r.at('LowCrate',W-.42,-.32,pi,0); u=r.bk(780,200,'Y',y1); r.cond([(u[0],y1-.02,H-.4),(u[0],y1-.02,1.6)],.012); r.at('SwitchBox',u[0],y1-.0,pi,1.5); pipes(r,'L',.1,-y1-.2,((.45,.02,.05),)); pipes(r,'R',.1,-y1-.2,((.45,.02,.05),)); r.winlight(40); r.lamp(W/2,y1-2.2,H-.1,14,(.85,.9,1),kind='AREA',size=2.2); r.fill(12); return r
@view(54)
def lNI():
    r=RV(54,'lNI',[(305,380,0,0,0),(742,388,'W',0,0),(305,258,0,0,1.17),(742,260,'W',0,1.17),(40,500,0,'?',0),(900,500,'W','?',0),(0,262,0,'?',1.17),(957,268,'W','?',1.17)],'z_lNI',fix=dict(H=2.75),D=6,skip='F')
    W,H,O=r.W,r.H,r.on; a,b=O('F',433,300)[0],O('F',711,300)[0]; W_(r,[(0,0),(W,0)],'z_lNI',name='WallF',ops=[(a,b,0,2.28)]); q=bay(r,(a+b)/2,b-a+1.6,ra.J.get('lNI',5.2),'z_lNI',win=(.35,1.75,1.25,.55,4,1),lamp=(.2,2.2,26,(.95,.95,1)))
    m=MB(1); m.box((W,.32,.32),(W/2,-1.1,H-.16),'z_ceil',b=.012); r.at(m.mesh('SM_LinkBeam54'),0,0); X,Y=r.g(160,470); r.at('FireStand',.50,Y+.35,pi/2-.35); X,Y=r.g(475,24,H-.1); r.at('CageLamp',X,Y,0,H,1); r.lamp(X,Y,H-.3,95,(1,.80,.52)); grate(r,*r.g(520,432),.62,.42); pipes(r,'L',.1,5.5,((.10,.045,.08),(.22,.03,.06))); pipes(r,'R',.1,5.5,((.10,.03,.06),(.2,.022,.05))); r.cond([(X,Y,H-.03),(W-.05,Y+.1,H-.03)],.013); r.fill(8); return r
@view(55)
def lSI():
    r=RV(55,'lSI',[(455,332,0,0,0),(783,350,'W',0,0),(455,270,0,0,1.17),(783,276,'W',0,1.17),(957,500,'W','?',0),(957,318,'W','?',1.17),(278,382,'?','?',0),(360,375,'?','?',0)],'z_lSI',fix=dict(H=2.8),D=7,skip='LF')
    W,H,O=r.W,r.H,r.on; a,b=O('F',568,300)[0],O('F',760,300)[0]; W_(r,[(0,0),(W,0)],'z_lSI',name='WallF',ops=[(a,b,0,2.15)]); k=bay(r,(a+b)/2+.0,b-a+1.2,4.6,'z_kit',win=(-.1,1.5,.72,.95,2,2),floor='z_floortile'); k.lamp(.6,2.5,2.45,130,(.80,.95,1),kind='AREA',size=.9); w=b-a; k.at('CookingRange',w/2+.0,2.6,-pi/2) ; k.at('RadPanel',-.1,4.55,pi); m=MB(4); m.box((1.0,1.7,.30),(w/2,2.6,2.05),'galv',b=.01); k.at(m.mesh('SM_KitchenHood'),0,0); k.at('PotAlu',w/2-.1,2.2,0,.92); k.at('PotAlu',w/2-.1,2.9,0,.92)
    x1,y1=r.g(278,382); x2,y2=r.g(360,375); xp,yp=r.g(208,455); D=r.D; y1=min(y1,-.6); W_(r,[(0,y2-.0),(0,0)],'z_lSI',name='WallL'); W_(r,[(x1,y1),(0,y1),(0,y2+.02)],'z_lSI',name='PierL'); W_(r,[(xp,-D),(xp,yp),(xp-2.5,yp)],'z_lSI',name='PierNear'); slab(r,-3.6,0,-D,1.2,'z_floorwet'); W_(r,[(-3.6,-D),(-3.6,1.2),(0,1.2)],'z_twash',name='WashFar'); r.at('StoneTrough',-2.2,.85,pi); r.at('PipeTaps',-2.2,1.08,pi,1.15,0,s=.8); r.lamp(-2,-.6,2.4,26,(.7,.9,1))
    m=MB(5); y=-2.0; m.box((W+.6,.16,.02),(W/2,y,H-.02),'steelrust'); m.box((W+.6,.16,.02),(W/2,y,H-.27),'steelrust'); m.box((W+.6,.012,.25),(W/2,y,H-.145),'steelrust'); r.at(m.mesh('SM_RustBeam55'),0,0); r.cond([(.18,-.4,H-.38),(.18,-D+.2,H-.38)],.10,mat='ragwrap' if 'ragwrap' in M else 'pipe')
    for i,(x,z,R_) in enumerate(((W-.18,H-.20,.075),(W-.40,H-.16,.065),(W-.14,H-.40,.06),(W-.60,H-.14,.045))): r.cond([(x,-.3,z),(x,-D+.3,z)],R_,mat='ragwrap' if i%2 and 'ragwrap' in M else 'pipe')
    X=xp+.20; _,Y,Z=r.bk(80,140,'X',X); r.cond([(X,Y+.35,H),(X,Y+.35,Z),(X,Y-.9,Z)],.085,mat='soot'); m=MB(8); m.tube([(.15*math.cos(t),0,.15*math.sin(t)) for t in np.linspace(0,6.2832,33)[:-1]],.013,'iron',10,1,True); [m.tube([(0,0,0),(.15*math.cos(t),0,.15*math.sin(t))],.009,'iron',8,1) for t in np.arange(5)*1.2566]; m.cyl(.03,.16,(0,.07,0),(pi/2,0,0),'iron'); m.lathe([(.088,-.05),(.115,-.045),(.115,.045),(.088,.05)],28,'soot',(-.12,.16,0),(0,pi/2,0)); r.at(m.mesh('SM_HandWheel'),X+.18,Y,-pi/2+pi,Z); r.at('CrateArmy',*r.g(70,512),.15,0,0,s=1.45); grate(r,*r.g(523,430),.42,.55); X,Y=r.g(490,45,H-.35); r.at('CageLamp',X,Y,0,H); r.lamp(X,Y,H-.36,85,(1,.87,.68)); swag(r,'F',[(.2,H-.25),(W*.5,H-.22),(W-.2,H-.2)]); r.fill(9); return r
@view(56)
def lSO():
    r=RV(56,'lSO',[(300,342,0,0,0),(663,345,'W',0,0),(300,257,0,0,1.17),(663,255,'W',0,1.17),(0,530,0,'?',0) if 0 else (60,500,0,'?',0),(860,455,'W','?',0),(0,205,0,'?',1.17),(957,238,'W','?',1.17)],'z_lSO',fix=dict(H=3.1),D=7,skip='F')
    W,H,O=r.W,r.H,r.on; a,b=O('F',378,300)[0],O('F',612,300)[0]; c=(a+b)/2; W_(r,[(0,0),(W,0)],'z_lSO',name='WallF',ops=[(a,b,0,2.38)]); w=(b-a)/2; s=w/1.45; r.at('YardLeaf',b,-.02,pi+1.05+pi*0-2.1+0,0,s=(s,1,1),name='YardDoor_R') if 0 else r.at('YardLeaf',b,-.03,pi+1.2,0,s=(s,1,1),name='YardDoor_R'); r.at('YardLeaf',a,.02,0,0,s=(s,-1,1),name='YardDoor_L'); yardback(r,'F',c)
    X,Y=r.g(255,430); r.at('BarrowCart',X+.1,Y+.25,-.22,0,0,s=1.0); r.at('CrateArmy',W-.42,-.45,pi,0,1,s=.85); r.at('CrateArmy',W-.42,-.45,pi+.05,.50,0,s=.55); r.at('SackGrain',*r.g(722,398),.2,0,0,r=(.0,.14,.2),s=(1.15,1.05,1.15)); r.at('SackGrain',*r.g(772,418),1.2,0,0,r=(-.12,-.12,1.2),s=(1.2,1.1,1.2)); m=MB(5)
    for x in(.09,W-.09): [m.box((.16,.016,H),(x,-2.6+q*.08,H/2),'steelrust',b=.002) for q in(-1,1)]; m.box((.012,.16,H),(x,-2.6,H/2),'steelrust',b=.002)
    [m.box((W,.18,.02),(W/2,-2.6,H-z),'steelrust',b=.002) for z in(.02,.32)]; m.box((W,.014,.3),(W/2,-2.6,H-.17),'steelrust',b=.002); [m.lathe([(0,.009),(.011,.007),(.013,0)],10,'steelrust',(x,-2.692,z),(pi/2,0,0),cap=(1,0)) for x in(.04,.14,W-.04,W-.14) for z in np.arange(.2,H-.3,.22)]; r.at(m.mesh('SM_RivetedPortal'),0,0)
    X,Y=r.g(490,88,H-.4); r.at('CageLamp',X,Y,0,H); r.lamp(X,Y,H-.38,85,(1,.80,.50)); r.cond([(.4,Y,H-.03),(W-.3,Y,H-.03)],.013); pipes(r,'L',.3,6.5,((.30,.075,.12),)); swag(r,'R',[(.2,H-.75),(2.6,H-.45),(6.5,H-.35)],n=4); drops(r,'F',O('F',345,200)[0],1.45); r.cond([('F',O('F',338,200)[0]-.12,H-.3),('F',O('F',338,200)[0]-.12,.95)],.03,mat='pipe')
    for x0,x1,sd_ in((c-.75,c-.25,1),(c+.25,c+.70,2)): slushpatch(r,[(x0,-6.2),(x1,-6.2),(x1,-.02),(x0,-.02)],.018,sd_,'slush',.40)
    slushpatch(r,[(.8,-1.6),(W-.9,-1.6),(W-.9,-.02),(.8,-.02)],.016,7,'slush',.46); dtracks(r,[(c-.55,0),(c-.6,-3),(c-.9,-6.5)],.13,None,'d_wettrack',.006); dtracks(r,[(c+.55,0),(c+.6,-3),(c+.75,-6.5)],.13,None,'d_wettrack',.006); r.lamp(c,-.3,1.6,40,(.6,.76,1),kind='AREA',size=1.2).rotation_euler=(-pi/2.4,0,r.a); r.fill(8); return r
# ---------------------------------------------------------------- round hall links
@view(57)
def rNO():
    r=RV(57,'rNO',[(260,405,'XL',0,0),(833,395,'W',0,0),(260,265,'XL',0,1.17),(833,257,'W',0,1.17),(957,470,'W','?',0),(957,243,'W','?',1.17),(345,120,'?',0,2.4),(738,120,'?',0,2.4)],'z_rNO',fix=dict(H=2.85,yaw=0.),init=dict(XL=1.5,W=5.),D=6,skip='LF')
    W,H,O,D=r.W,r.H,r.on,r.D; XL=r.p['XL']; a,b=O('F',345,300)[0],O('F',738,300)[0]; c=(a+b)/2; xl=XL-3.; W_(r,[(XL,0),(W,0)],'z_rNO',name='WallF',ops=[(a-XL,b-XL,.10,2.45)]); W_(r,[(xl,-D),(xl,.55),(XL,.55),(XL,0)],'z_rNO',name='SideL',ops=[(1.05,2.35,1.05,2.28,1)]); r.at(window(1.3,1.23,2,3,pane='paneblue',bars=False,barn=9),xl+1.7,.55,pi,1.66); slab(r,xl,0,-D,.6); slab(r,0,XL,0,.6)
    px_=r.bk(88,300,'Y',-2.9)[0]; W_(r,[(px_-.5,-2.9-.0),(px_,-2.9),(px_,-2.45)],'z_rNO',name='NearPier') if 0 else W_(r,[(px_-.6,-3.3),(px_,-3.3),(px_,-2.7)],'z_rNO',name='NearPier'); m=MB(1); m.box((.30,3.6,.34),(XL-.1,-1.7,H-.17),'z_ceil',b=.012); m.box((b-a+.3,.55,.10),(c,.02,.05),'stairconc',b=.008); r.at(m.mesh('SM_LinkBeamSill'),0,0)
    w=(b-a)/2; s=w/1.45; r.at('YardLeaf',a,.02,0,.10,s=(s,-1,1),name='YardDoor_L'); r.at('YardLeaf',b,-.06,pi+1.15,.10,s=(s,1,1),name='YardDoor_R'); yardback(r,'F',c); ra.PLACE or r.at('FloodlightMast',c+1.1,34,0,0,s=1.1)
    X,Y=r.g(565,65,H-.45); r.at('PendantTin',X,Y,0,H); r.lamp(X,Y,H-.62,110,(1,.78,.48)); r.cond([(XL,Y+.05,H-.06),(W-.05,Y+.05,H-.06)],.028,mat='pipe'); X,Y=r.g(885,470); r.at('CrateArmy',min(X,W-.5),Y,pi-.25,0,0,s=1.45); r.at('SackFold',min(X,W-.5),Y,.4,.70); u,z=O('F',780,228); drops(r,'F',u,z); r.cond([('F',u,H-.35),('F',W-.05,H-.35),('R',2.4,H-.2)],.016)
    slushpatch(r,[(c-1.4,-3.6),(c+1.0,-3.6),(c+1.3,-.1),(c-1.0,-.1)],.007,3,'slush',.50); slushpatch(r,[(a,-.3),(b,-.3),(b,.25),(a,.25)],.035,4,'snowclean',.34); r.lamp(c+.6,-.25,1.7,55,(.55,.70,1),kind='AREA',size=1.2).rotation_euler=(-pi/2.4,0,r.a); r.fill(8); return r
@view(58)
def rNI():
    r=RV(58,'rNI',[(365,350,0,0,0),(855,354,'W',0,0),(365,262,0,0,1.17),(855,262,'W',0,1.17),(105,480,0,'?',0),(105,268,0,'?',1.17)],'z_rNI',fix=dict(H=2.75,yaw=0.),D=5.4,skip='F')
    dolly(r,1.8); W,H,O,D=r.W,r.H,r.on,r.D; a,b=O('F',518,300)[0],O('F',738,300)[0]; W_(r,[(0,0),(W,0)],'z_rNI',name='WallF',ops=[(a,b,0,2.32)]); q=bay(r,(a+b)/2,b-a,ra.J.get('rNI',5.6),'z_rNI',win=(.0,1.60,1.6,1.4,3,2),lamp=(0,3.9,5,(.7,.85,1))); q.at('GuardRail',0,min(3.4,ra.J.get('rNI',5.6)-1.3),0,0,s=((b-a)/1.92,1,1)); q.lamp(0,ra.J.get('rNI',5.6)-.4,1.6,90,(.5,.7,1),kind='AREA',size=1.1).rotation_euler=(-pi/2,0,q.a)
    p=r.p; [r.at('HallColumn',r.bk(x,300,'Y',p['cy']+dy)[0],p['cy']+dy+1.8) for x,dy in((42,1.75),(915,1.75))]; u,z=O('L',218,170); u-=1.9; r.wl('L',u,'StarNotice',z=z-.05,s=(1.35,1,1.35)); X,Y=r.g(220,430); r.at('BenchLong',.30,Y+1.5,pi/2,0,0,s=(1.15,1.1,1.05)); X,Y=r.g(375,345); r.wl('L',.72,'RadPanel',0,.03) ; u=O('L',312,290)[0]; r.cond([(.55,-1.42,.22),(.14,-1.42,.24),(.14,-1.42,.5),(.14,-1.42,H-.36),(.18,-1.2,H-.24),(.20,-.2,H-.24)],.085,mat='ragwrap' if 'ragwrap' in M else 'pipe')
    r.cond([(.9,-D+.5,H-.05),(2.2,-.4,H-.05)],.036,mat='pipe'); pipes(r,'L',.2,D-.6,((.12,.035,.07),(.22,.018,.05))); X,Y=r.g(500,75,H-.35); Y=min(-.9,Y+1.8); r.at('CageLamp',X,Y,0,H,s=.8); r.lamp(X,Y,H-.34,80,(1,.92,.80)); r.cond([(X,Y,H-.03),(W-1.2,Y,H-.03),(W-1.2,-.05,H-.03)],.013); r.at('JunctionBox',W-1.2,Y,0,H-.09); longgrate(r,(1.,-.66),(W-.2,-.66),.13)
    m=MB(8); [m.quad([(x0,y0,.006),(x1,y0,.006),(x1,y1,.006),(x0,y1,.006)],mt) for x0,y0,x1,y1,mt in((1.0,-3.6,2.4,-1.45,'linored'),(1.7,-1.4,3.5,-.86,'linored'),(2.45,-3.6,4.,-1.45,'linogrey'),(1.0,-1.4,1.66,-.86,'linopale'),(3.55,-1.4,W-.3,-.86,'linopale'))]; r.at(m.mesh('SM_FloorPanels'),0,0); r.fill(12,(.70,.82,1)); return r
for n_,c_ in(('linored','5f4541'),('linogrey','63686b'),('linopale','8a8a80')): DEF(n_,'@floor',2,c=c_,wet=.25)
@view(59)
def rSI():
    r=RV(59,'rSI',[(437,352,0,0,0),(760,340,'W',0,0),(437,250,0,0,1.17),(760,250,'W',0,1.17),(957,470,'W','?',0),(957,308-0,'W','?',1.17)],'z_rSI',fix=dict(H=2.75,cz=1.6,pitch=-.05),D=6,skip='LF')
    W,H,O,D=r.W,r.H,r.on,r.D; b=W-.25; W_(r,[(-.0,0),(W,0)],'z_rSI',name='WallF',ops=[(.30,b,0,2.35)]); q=bay(r,(.30+b)/2,b-.3,ra.J.get('rSI',7.),'z_rSI',open_=(.35,b-.3-.35,0,2.2)); q3=Fr(q.w(0,7.2)[:2],q.a,r.c); q3.k='rSI_n2'; q3.H=H; ra.J or (W_(q3,[(-2,0),(-2,3),(2,3),(2,0)],'z_rSI',name='End'),slab(q3,-2,2,0,3),q3.lamp(0,1.5,2.4,20,(.8,.9,1))); q.lamp(0,3.5,2.5,14,(.8,.9,1)); m=MB(1); m.box((.012,.8,2.05),(-(b-.3)/2+.01,2.4,1.02),'backlitblue',b=0); q.at(m.mesh('SM_SideDoorGlow'),0,0); q.lamp(-(b-.3)/2+.2,2.4,1.,5,(.6,.8,1))
    W_(r,[(-2.63,-D),(-2.63,.0),(-.0,.0)],'z_rSI',name='StairBay',z1=5.2,dado=1.17); slab(r,-2.63,0,-D,.1,H=5.2); xs,ys=r.g(206,432); xs=min(-1.25,max(-2.2,xs)); n1=11; ri=.158; go=min(.28,(-ys-1.0)/n1); zl=(n1+1)*ri; ye=ys+n1*go; w1=1.35; print('STAIR',xs,ys,go,ye,zl)
    r.at(stairs(w1,n1,ri,go),xs-w1/2,ys); m=MB(12); m.box((-xs+w1+.02,-ye,.17),((xs-w1)/2,ye/2,zl-.085),'stairconc',b=.012); r.at(m.mesh('SM_StairLanding59'),0,0)
    # solid balustrade of the first flight, plaster faces, concrete cope, square foot
    m=MB(13); zt=lambda y:min(zl,max(0,(y-ys)/go*ri+ri))+.88; Y0,Y1=ys+.02,ye+.12
    for x,sg in((xs+.13,1),(xs,-1)): m.grid(lambda u,q,x=x:(x,Y0+(Y1-Y0)*(u if sg>0 else 1-u),zt(Y0+(Y1-Y0)*(u if sg>0 else 1-u))*q),40,16,'z_rSI')
    m.grid(lambda u,q:(xs+.13*u,Y0,zt(Y0)*q),6,12,'z_rSI'); m.grid(lambda u,q:(xs-.015+.16*u,Y0-.015+(Y1-Y0)*q,zt(Y0+(Y1-Y0)*q)+.004),4,40,'stairconc'); m.box((.17,.20,.16),(xs+.065,Y0-.02,.08),'stairconc',b=.02); r.at(m.mesh('SM_StairBalustrade59'),0,0)
    # second flight comes back toward the viewer over the radiator: only its plaster soffit and side are seen
    m=MB(14); n2=max(4,int((5.0-zl)/ri)); xa,xb=xs+.13,-.02; Yf=lambda k:ye-k*go; Zf=lambda k:zl+k*ri; k2=min(n2,int((H+.9-zl)/ri)); [m.box((xb-xa,go+.02,ri),((xa+xb)/2,Yf(k+.5),Zf(k+.5)),'stairconc',b=.008) for k in range(k2)]
    m.grid(lambda u,q:(xa+(xb-xa)*u,Yf(k2*q),Zf(k2*q)-.17),12,24,'z_ceil'); m.grid(lambda u,q:(xb-(xb-xa)*u,Yf(k2*q),Zf(k2*q)-.17),12,24,'z_ceil'); [m.grid(lambda u,q,x=x:(x,Yf(k2*u),Zf(k2*u)-.17+1.05*q),24,6,'z_ceil') for x in(xa,xb)]; r.at(m.mesh('SM_StairFlightUpper59'),0,0)
    # curved trimmer beam along the well
    from mathutils.geometry import interpolate_bezier as B_; q=[Vector((*r.g(x,y,H),0)) for x,y in((150,3),(330,30),(450,72),(505,118))]; q[-1]=Vector((.02,min(-.25,q[-1].y),0)); C_=B_(q[0],q[1],q[2],q[3],40); m=MB(15); hb=.34; f=lambda u:C_[min(39,int(round(u*39)))]
    m.grid(lambda u,q_:(f(u).x,f(u).y,H-hb+(hb+.4)*q_),39,6,'z_ceil'); m.grid(lambda u,q_:(f(1-u).x-.26,f(1-u).y+.10,H-hb+(hb+.4)*q_),39,6,'z_ceil'); m.grid(lambda u,q_:(f(u).x-.26*q_,f(u).y+.10*q_,H-hb),39,3,'z_ceil'); m.grid(lambda u,q_:(f(u).x-.26*(1-q_),f(u).y+.10*(1-q_),H-hb),39,3,'z_ceil'); m.grid(lambda u,q_:(f(u).x*(1-q_)+.01*q_,f(u).y,H-.002),39,6,'z_ceil'); m.grid(lambda u,q_:(f(u).x*q_+.01*(1-q_),f(u).y,H-.002),39,6,'z_ceil'); r.at(m.mesh('SM_CurvedBeam'),0,0); r.lamp(xs-w1/2,ye-.4,4.6,60,(.62,.78,1),kind='AREA',size=1.2)
    r.at('RadPanel',-.72,-.03,pi); r.cond([(-.10,-.06,.0),(-.10,-.06,1.7),(-.5,-.06,1.75)],.028,mat='pipe'); X,Y=r.g(582,60,H-.42); r.at('PendantTin',X,Y,0,H+.62,s=.8); r.at('CageLamp',X,Y,0,H-.2,1,s=.6); r.at('PendantTin',X,Y,0,H) if 0 else None; r.lamp(X,Y,H-.48,75,(1,.80,.52)); r.cond([(.1,Y+.05,H-.06),(W-.05,Y+.05,H-.06)],.026,mat='pipe'); X,Y=r.g(845,430); r.at('BenchLong',W-.34,Y,pi/2,0,0,s=(1.1,1.15,1.05)); r.at('SplintLeg',W-.55,Y-.9,pi/2); pipes(r,'R',.1,D-1,((.14,.018,.04),)); r.fill(7,(.72,.84,1)); return r
@view(60)
def rSO():
    r=RV(60,'rSO',[(158,330,0,0,0),(683,318,'W',0,0),(158,246,0,0,1.17),(75,362,0,'?',0),(75,246,0,'?',1.17),(158,140,0,0,'H'),(683,140,'W',0,'H')],'z_rSO',D=6.4,fix=dict(cz=1.45),wins=(('F',288,145,603,190,5,1,dict(pane='paneblue',bars=False,barn=9)),))
    W,H,O,D=r.W,r.H,r.on,r.D; p=r.p; y=-1.6; ug=(O('R',690,330)[0]+O('R',885,400)[0])/2; r.at('LiftBarGate',W-.10,-ug,pi/2,0,s=(max(1.15,(O('R',885,400)[0]-O('R',690,330)[0])/1.9),1,H/2.55)); X,Y=r.g(178,330); recol(r.at('CrateArmy',max(.55,X),-.46,pi,0,1,s=.8),'cratepale'); slushpatch(r,[(max(.45,X)-.45,-.72),(max(.45,X)+.45,-.72),(max(.45,X)+.45,-.12),(max(.45,X)-.45,-.12)],.012,2,'snowclean',.3)
    for x,s in((70,-1),(893,1)): q=r.bk(x,300,'Y',p['cy']+2.2)[0]; W_(r,[(q-(1.2 if s<0 else 0),p['cy']+2.2),(q+(0 if s<0 else 1.2),p['cy']+2.2)],'z_rSO',t=.12,name=f'Pier{s+1}')
    X,Y=r.g(560,75,H-.42); r.at('CageLamp',X,Y,0,H-.12,1,s=.85); r.lamp(X,Y,H-.46,70,(1,.60,.25)); r.cond([(.1,Y+.1,H-.14),(W-.1,Y+.1,H-.14)],.05,mat='pipe'); r.cond([(.4,-D+1,H-.05),(1.2,-.05,H-.05)],.03,mat='pipe'); r.cond([(X,Y,H-.03),(X-.8,-.1,H-.03)],.013); r.cond([(.55,-.06,H-.4),(.55,-.06,.4)],.03,mat='pipe'); beams(r,[-1.1],.22,.24); sp=light(r.w(W-.03,-ug+.0,H-.10),'SPOT',500,(1,.66,.30),c=r.c); sp.data.spot_size=1.6; sp.data.shadow_soft_size=.02; sp.rotation_euler=(Vector(r.w(W-1.5,-ug-.5,0))-Vector(r.w(W-.03,-ug+.0,H-.10))).to_track_quat('-Z','Y').to_euler()
    y=p['cy']+2.35; m=MB(4); m.box((W-.5,.30,.010),(W/2,y,.004),'checker',b=.002); r.at(m.mesh('SM_CheckerStrip'),0,0); dtracks(r,[(1.9,y+.3),(2.1,-2.4),(3.4,-1.2)],.05,.18); dtracks(r,[(3.3,y+.3),(2.9,-2.2),(3.2,-1.0)],.05,.18); slushpatch(r,[(.1,-.22),(W-.2,-.22),(W-.2,-.01),(.1,-.01)],.05,5,'snowclean',.30); slushpatch(r,[(.02,-3.),(.3,-3.),(.3,0),(.02,0)],.04,6,'snowclean',.4); r.at('Icicles',*r.pt('F',O('F',445,190)[0],0,.12)[:2],0,O('F',445,191)[1]) ; r.winlight(40); r.fill(6,(.80,.86,1)); return r
# ---------------------------------------------------------------- end links
@view(61)
def eNO():
    r=RV(61,'eNO',[(337,362,0,0,0),(612,360,'W',0,0),(337,220,0,0,1.17),(612,221,'W',0,1.17),(337,100,0,0,'H'),(612,100,'W',0,'H'),(170,530,0,'?',0),(825,488,'W','Y1',0),(0,112,0,'?',1.17),(825,172,'W','Y1',1.17)],'z_eNO',init=dict(Y1=-2.5),D=5.6,skip='R',wins=(('F',412,122,530,162,3,1,dict(pane='paneblue',bars=False,barn=9)),))
    W,H,O,D=r.W,r.H,r.on,r.D; y1=r.p['Y1']; W_(r,[(W,0),(W,y1),(W+.55,y1),(W+.55,y1+.6)],'z_eNO',name='BrokenPier'); slab(r,W,W+4,-D,1,'z_floorwet'); yardback(r,'R',-y1+.9); chipedge(r,(W,y1),(0,1),(1,0),.02,H-.02,.055,3); m=MB(3); [m.box((rr(m,.03,.08),rr(m,.02,.05),rr(m,.05,.16)),(W+rr(m,-.012,.012),y1-.01,z),'d_none' if 0 else 'plasterraw',(rr(m,-.4,.4),rr(m,-.4,.4),rr(m,-.4,.4)),b=.012) for z in ()]
    X,Y=r.g(612,398); recol(r.at('CrateArmy',min(X,W-.52),Y+.25,pi+.05,0,1,s=1.05),'cratepale'); r.cond([(min(X,W-.52)-.5,Y+.25-.36,.55),(min(X,W-.52)+.1,Y+.25-.37,.50),(min(X,W-.52)+.5,Y+.25-.36,.56)],.007,mat='rope' if 'rope' in M else 'strawtick'); r.cond([(min(X,W-.52)-.5,Y+.25-.36,.50),(min(X,W-.52)+.5,Y+.25-.36,.52)],.007,mat='rope' if 'rope' in M else 'strawtick'); X,Y=r.g(480,60,H-.3); r.at('CageLamp',X,Y,0,H,1,s=.62); r.lamp(X,Y,H-.26,30,(1,.74,.44)); r.cond([('L',.3,H-.1),('L',D-1,H-.1)],.03,mat='pipe'); r.cond([('R',.1,H-.1),('R',-y1-.1,H-.1)],.026,mat='pipe'); r.cond([(.05,Y,H-.03),(X,Y,H-.03)],.013); drops(r,'R',O('R',788,110)[0],O('R',788,112)[1]); slushpatch(r,[(W+.4,y1-1.6),(W+2.5,y1-1.6),(W+2.5,y1+1.),(W+.4,y1+1.)],.16,3,'snowclean',.18); slushpatch(r,[(W-.6,y1-1.3),(W+.5,y1-1.3),(W+.5,y1-.1),(W-.6,y1-.1)],.03,6,'snowclean',.56); r.lamp(W+1.2,y1-.4,2.2,150,(.55,.72,1),kind='AREA',size=2.).rotation_euler=(0,pi/2.6,r.a); r.winlight(20); r.fill(7,(.56,.74,1)); return r
DEF('plasterraw','@flat',1,c='7d776c',rough=.95)
def endslab(r,C,d1,n1,n2,d2,wq,L1,L2,B):
    """floor and ceiling of the L shaped end link, cut to its walls"""
    P0=C-d1*(2.7/abs(float(d1@n2))); E=C+d2*L2+n2*2.7; k_=lambda q:tuple(q); W_(r,[k_(C-d1*7),k_(P0)],'z_eNI',name='SideNear'); W_(r,[k_(P0),k_(E)],'z_eNI',name='BranchNear')
    for i,P in enumerate(([C-d1*7,C-d1*7+n1*wq,B+n1*max(wq,2.3),B],[C,C+d2*L2,E,P0])):
        P=[r.w(*q)[:2] for q in P]; ar=sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1])); P=P if ar>0 else P[::-1]; m=MB(1); poly(m,P,.001*i,'z_floor'); put(m.mesh('SM_Floor_eNI'),c=r.c); m=MB(1); poly(m,P,r.H-.001*i,'z_ceil',False); put(m.mesh('SM_Ceiling_eNI'),c=r.c)
    r.eni=dict(C=C,d1=d1,n1=n1,n2=n2,d2=d2,wq=wq,L1=L1,L2=L2)
@view(62)
def eNI():
    r=RV(62,'eNI',[(820,290,'W',0,0)],'z_eNI',W=3.,D=8,fix=dict(H=2.75,cz=1.50,cx=0.,cy=-9.,yaw=-.36*0+.0,pitch=-.03,f=1190.,W=3.),skip='LRBFZ')
    H=r.H; p=r.p; cx,cy=p['cx'],p['cy']; C=np.array(r.g(543,520)); vp=(826-478.5)*SC/p['f']; d1=np.array([vp,1.]); d1/=np.linalg.norm(d1); n1=np.array([d1[1],-d1[0]]); d2=np.array([-n1[0],-n1[1]]); e2=np.array(r.g(168,375))-C; L2=max(np.linalg.norm(e2),4.2); d2=e2/np.linalg.norm(e2); L1=ra.J.get('eNI',17.); A=C+d2*L2; B=C+d1*L1; K=lambda q:tuple(q); on2=lambda x:(lambda q:float(np.linalg.norm(np.array(q)-C)))(np.linalg.solve(np.column_stack([[(x-478.5)*SC/p['f'],1.],-d2]),C-[cx,cy])[1]*d2+C)
    s0,s1=on2(355),on2(258); s0,s1=min(s0,s1),max(s0,s1); W_(r,[K(A),K(C),K(B)],'z_eNI',name='Corner',ops=[(L2-s1,L2-s0,0,2.12,0)]); n2=np.array([d2[1],-d2[0]]); n2=n2 if n2@(np.array([cx,cy])-C)>0 else -n2; wq=float((np.array(r.g(945,322))-C)@n1); wq=min(2.8,max(1.5,wq)); Q=C+n1*wq; W_(r,[K(Q+d1*L1),K(Q-d1*7)],'z_eNI',name='Opp'); W_(r,[K(B),K(B+n1*(wq+.4))],'z_eNI',name='End',ops=[(.55,1.75,0,2.15)]); E2=A+n2*2.6; W_(r,[K(A-d2*0+n2*0+d2*1.5),K(A)],'z_eNI',name='Left0') if 0 else None; W_(r,[K(A+n2*2.6+d2*.0),K(A)],'z_eNI',name='LeftEnd',ops=[(.75,2.0,.12,2.25)]); slab(r,min(A[0],E2[0])-3,Q[0]+4*0+11,cy-2,L1+C[1]+2) if not ra.J else endslab(r,C,d1,n1,n2,d2,wq,L1,L2,B); ax=math.atan2(-n2[1],-n2[0]); mid=A+n2*(2.6-1.375); r.at(bargate(1.25,2.13,7,7),*mid,ax,.12)
    a2=math.atan2(d2[1],d2[0]); cd=C+d2*(s0+s1)/2; r.at(doorframe(s1-s0,2.12,'steeldoorold'),*cd,a2); q=C+d2*(s1-.04)-n2*.02; r.at(doorleaf(s1-s0,2.1,'doorgreen'),*q,a2+pi,.02,name='Door_eNI'); m=MB(1); m.box((s1-s0-.1,.02,.02),(0,0,.01),'glowstrip',b=0); r.at(m.mesh('SM_LightUnderDoor'),*(cd-n2*.02),a2); r.lamp(*(cd+n2*.06),.04,.5,(1,.95,.85),r=.02)
    X,Y=r.g(848,50,H-.35); r.at('CageLamp',X,Y,0,H,1,s=.8); r.lamp(X,Y,H-.34,60,(1,.90,.74)); r.lamp(*(mid-d2*.5),1.7,10,(.62,.78,1),kind='AREA',size=.9); w=C+n1*.09; r.cond([(*(w+d1*.1),H-.10),(*(w+d1*14),H-.10)],.022); r.cond([(*(w+d1*.1),H-.17),(*(w+d1*14),H-.17)],.014); w=C+n2*.09; r.cond([(*(w+d2*.3),H-.10),(*(w+d2*(L2-.2)),H-.10)],.02); r.at('SwitchBox',*(C+n1*.02+d1*.2),math.atan2(-n1[0]*-1,-n1[1]*-1) if 0 else math.atan2(n1[1],n1[0])-pi/2,H-.36,1); r.cond([(*(C+n1*.2+d1*.2),H-.03),(X,Y,H-.03)],.012); e=B+n1*1.15+d1*1.6; r.lamp(*e,2.4,40,(.85,.92,1)); ra.J or W_(r,[K(B+d1*3+n1*-.5),K(B+d1*3+n1*3)],'z_eNI',name='Beyond')
    mo=mid-(-n2*0)-d2*-0; sp=light(r.w(*(mid+d2*1.5-n2*.3),2.5),'SPOT',200,(.66,.80,1),c=r.c); sp.data.spot_size=1.3; sp.data.shadow_soft_size=.02; sp.rotation_euler=(Vector(r.w(*(A-d2*1.4+n2*.7),.3))-sp.location).to_track_quat('-Z','Y').to_euler(); backd=MB(1); backd.box((4,.02,4),(0,0,1.5),'gatebackdrop',b=0); r.at(backd.mesh('SM_NightBackdrop62'),*(mid+d2*2.6),ax); m=MB(6); [m.box((rr(m,.04,.13),rr(m,.04,.10),rr(m,.03,.08)),(rr(m,-.05,.05),rr(m,-.05,.05),1.17+rr(m,-.09,.09)),'plasterraw',(rr(m,-1,1),rr(m,-1,1),rr(m,-1,1)),b=.015) for _ in ()]; chipedge(r,C,d1,d2,.95,1.40,.16,5,'plasterraw'); chipedge(r,C,d1,d2,.02,H-.3,.018,8); beams2=MB(2); beams2.box((.3,3.4,.3),(0,0,H-.15),'z_ceil',b=.01); r.at(beams2.mesh('SM_Beam62'),*(C+n2*1.5),a2+0); r.W=6; r.D=8; r.fill(20,(.80,.88,1)); return r
def ghost():
    """where a sign used to hang: four broken paint and rust lines, screw stubs and holes, wall left bare between them"""
    m=MB(4); W,H=.70,.34; R=m.r
    for s in(-1,1):
        for L,ax in((W,0),(H,1)):
            x=-L/2
            while x<L/2:
                l=R.uniform(.015,.09); o=s*(H if ax==0 else W)/2+R.gauss(0,.0015); t=R.uniform(.003,.009); c=x+l/2
                if R.random()<.78: m.box((l,.0016,t) if ax==0 else (t,.0016,l),(c,.0012,o) if ax==0 else (o,.0012,c),'ghostdark',b=0)
                x+=l*R.uniform(.9,1.5)
    [m.cyl(.006,.010,(sx*(W/2-.03),.005,sz*(H/2-.03)),(pi/2,0,0),'iron') for sx in(-1,1) for sz in(-1,1)]; return m.mesh('SM_SignGhost')
def bargate(W,H,nx,nz_):
    n=f'SM_BarGrille_{int(W*100)}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(5); [m.box((.05,.06,H),(s*(W/2-.025),0,H/2),'steelrust',b=.004) for s in(-1,1)]; [m.box((W,.06,.05),(0,0,z),'steelrust',b=.004) for z in(.025,H-.025)]; [m.cyl(.010,H,(-W/2+W*(k+1)/(nx+1),.0,H/2),mat='steelrust') for k in range(nx)]; [m.box((W,.012,.035),(0,.012,H*(k+1)/(nz_+1)),'steelrust',b=.002) for k in range(nz_)]; m.box((.12,.09,.2),(W/2-.09,.03,1.0),'steelrust',b=.006); return m.mesh(n)
def cornerskin(r,C,da,db,mt,H,L=.6,dado=1.17):
    m=MB(5); mm=matdado(mt,dado)
    for d,o in((da,db),(db,da)):
        for k in(0,1): m.grid(lambda u,q:r.w(*(C+d*L*(u if k else 1-u)-o*.0025),H*q),12,20,mm,uv=lambda u,q,p:(p[0]+p[1],p[2]))
    put(m.mesh('SM_CornerFace_'+r.k),c=r.c)
DEF('gatebackdrop','@flat',1,c='1d2836',emit=.12); DEF('glazedgreen','@rusty',1,c='4c6e4e',r1='4a3a2c',rust=.03,dirt=.5,rough=.4); DEF('cratepale','@worn',1.2,c='6a5236',T='F04_Desk',wood=True,chip='8f7450',wear=.5,grime=1.1,rough=.7,bump=.35)
DEF('ghostpale','@flat',1,c='a8a294',rough=.9); DEF('ghostdark','@flat',1,c='6a6458',rough=.95)
DEF('glowstrip','@flat',1,c='ffeed0',emit=1.6)
@view(63)
def eSI():
    r=RV(63,'eSI',[(318,400,0,0,0),(597,395,'W',0,0),(318,277,0,0,1.17),(597,270,'W',0,1.17),(240,530,0,'?',0) if 0 else (250,480,0,'?',0),(700,490,'W','?',0),(0,325,0,'?',1.17),(957,309,'W','?',1.17),(318,115,0,0,'H') if 0 else (318,140,0,0,2.5)],'z_eSI',fix=dict(H=2.75),D=5,skip='F')
    W,H,O,D=r.W,r.H,r.on,r.D; wd=6.; W_(r,[(-2.,.0),(0,0),(0,-.05)],'z_eSI',name='CornerL') if 0 else None; q=Fr(r.w(W/2,.0)[:2],r.a,r.c); q.k='eSI_next'; q.H=H; q.cond=lambda L,rad,mat='cond':put(conduit([q.w(*v) for v in L],rad,mat,seed=3,name='SM_Conduit_next'),c=r.c); W_(q,[(-W/2-2.2,0.0),(-W/2-2.2,3.2),(W/2+1.4,3.2),(W/2+1.4,0)],'z_eSI',name='Beyond',dado=1.17); slab(q,-W/2-2.2,W/2+1.4,0,3.2); u=lambda x,y=300:r.bk(x,y,'Y',3.2-.1)[0]-W/2
    W_(q,[(u(365)-.0,3.2),(u(365),2.75),(u(438),2.75),(u(438),3.2)],'z_eSI',name='Pier'); q.at('RadPanel',u(483),3.08,pi); q.at(doorleaf(.98,2.1,'glazedgreen',True),u(538)+.94,3.04,pi); q.at(doorframe(1.05,2.15,'doorgreen'),u(538)+.45,3.1,pi); q.at('BenchBack',u(322),2.72,pi); q.cond([(u(442),3.06,0),(u(442),3.06,H)],.03,mat='pipe'); q.at('TubeLight',u(362)+.2,1.7,.15,H); o=q.lamp(u(362)+.2,1.7,H-.2,75,(.88,.96,1),kind='AREA',shape='RECTANGLE',size=1.2,size_y=.1)
    X,Y=r.g(486,62,H-.35); r.at('CageLamp',X,Y,0,H,1,s=.95); r.lamp(X,Y,H-.34,60,(1,.52,.14)); r.cond([(X,Y,H-.03),(X+.4,-.2,H-.03)],.014); pipes(r,'R',.02,D-.6,((.08,.025,.06),(.15,.02,.05),(.22,.025,.05),(.29,.014,.04))); u_,z=O('R',790,155); drops(r,'R',u_,z).scale=(1.6,1.4,1.7); pipes(r,'L',.05,D-.6,((.10,.022,.05),)); m=MB(1); m.box((W,.2,H-2.5),(W/2,.05,2.5+(H-2.5)/2),'z_ceil',b=.01); r.at(m.mesh('SM_Lintel63'),0,0); r.fill(17,(.52,.72,1)); return r
@view(64)
def eSO():
    r=RV(64,'eSO',[(166,345,0,0,0),(328,345,'W',0,0),(166,266,0,0,1.17) if 0 else (328,277,'W',0,1.17),(640,530,'W','?',0),(957,455,'W','?',1.17),(85,425,0,'?',0)],'z_eSO',fix=dict(H=2.75,cz=1.5,f=1190.),D=6,skip='LF')
    W,H,O,D=r.W,r.H,r.on,r.D; a,b=sorted((O('L',88,300)[0],O('L',122,300)[0])); b=max(b,a+1.0); W_(r,[(0,-D),(0,0)],'z_eSO',name='WallL',ops=[(D-b,D-a,0,2.15)]); yardback(r,'L',(a+b)/2,e=45); q0,q1=O('F',168,300)[0],O('F',290,300)[0]; W_(r,[(0,0),(W,0)],'z_eSO',name='WallF',ops=[(max(.05,q0),q1,0,2.35)]); q=bay(r,(q0+q1)/2+.3,q1-q0+1.4,3.4,'z_eSO',lamp=(0,1.2,60,(.8,.9,1)),open_=((q1-q0)*.9,(q1-q0)*.9+.9,0,2.1)); bk_=MB(1); bk_.box((4,.02,3),(0,3.4+.9,1.5),'gatebackdrop',b=0); q.at(bk_.mesh('SM_Dark64'),0,0); r.at(doorleaf(1.0,2.12,'doornavy',True),.03,-(a+.04),-.35,0,name='Door_eSO'); r.wl('L',(a+b)/2,doorframe(b-a,2.15,'doorgreen'))
    X,Y=r.g(253,82,H-.35); r.at('CageLamp',X,Y,0,H,1,s=.8); r.lamp(X,Y,H-.34,65,(1,.93,.80)); u,z=O('R',573,110); r.wl('R',u,'SwitchBox',1,.03,z=H-.52,s=1.35); r.cond([('R',u,H-.06),('R',u,z+.1)],.028); r.cond([(X,Y,H-.03),(W-.05,Y-.2,H-.03)],.013); pipes(r,'R',.05,D-.6,((.09,.022,.05),(.16,.022,.05))); pipes(r,'L',.05,D-.6,((.10,.022,.05),)); u,z=O('R',783,115); r.wl('R',u,ghost(),z=z-.12)
    slushpatch(r,[(.03,-(b+1.6)),(.9,-(b+1.6)),(1.1,-a+.6),(.03,-a+.6)],.016,2,'snowclean',.42); r.lamp(.12,-(a+b)/2,1.3,34,(.52,.70,1),kind='AREA',size=1.2).rotation_euler=(0,-pi/2.4,r.a); r.fill(10,(.66,.80,1)); return r
