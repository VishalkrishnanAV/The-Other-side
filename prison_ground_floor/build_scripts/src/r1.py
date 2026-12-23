import __main__,sys
G=sys.modules['ra'] if 'ra' in sys.modules else __main__
globals().update({k:v for k,v in vars(G).items() if not k.startswith('__')})
def doorleaf(W,H,mt='doorblue',win=False):
    n=f'SM_DoorLeaf_{mt}_{int(W*100)}x{int(H*100)}{"w" if win else ""}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(6); w,h=W-.13,H-.08; m.box((w,.045,h),(w/2,0,.02+h/2),mt,b=.004); [m.box((w-.24,.006,z1-z0),(w/2,s*.0245,(z0+z1)/2),mt,b=.002) for s in(-1,1) for z0,z1 in((.16,.92),(1.06,(1.40 if win else h-.12)))]
    for s in(-1,1): m.box((.05,.008,.20),(w-.07,s*.026,1.02),'iron',b=.003); m.tube([(w-.07,s*.028,1.05),(w-.07,s*.07,1.05),(w-.17,s*.072,1.05)],.008,'steel',8,3)
    if win: (m.box((w-.20,.052,.52),(w/2,0,h-.42),'leafglass',b=0),m.box((.022,.058,.52),(w/2,0,h-.42),mt,b=.002),m.box((w-.2,.058,.022),(w/2,0,h-.42),mt,b=.002)) if 'glazed' in mt else m.box((.20,.052,.26),(w/2,0,1.62),'dirtyglass',b=0); 'glazed' in mt or ([m.box((.24,.056,.02),(w/2,0,1.62+s*.14),mt,b=.002) for s in(-1,1)],[m.box((.02,.056,.30),(w/2+s*.11,0,1.62),mt,b=.002) for s in(-1,1)])
    [m.cyl(.011,.10,(-.004,.026,z),mat='iron') for z in(.25,1.05,1.85)]; return m.mesh(n)
def dolly(r,d,dx=0.,dz=0.):
    """move the fitted camera d metres along its heading, dx to the right, dz up"""
    p=r.p; y=p.get('yaw',0.); o=np.array(r.w(p['cx'],p['cy'],0)); c=r.cam; f=c.matrix_basis.to_quaternion()@Vector((0,0,-1)); f.z=0; f.normalize(); s=Vector((f.y,-f.x,0)); c.location=c.location+f*d+s*dx+Vector((0,0,dz))
def doorframe(W,H,mt='doorblue'):
    n=f'SM_DoorFrame_{mt}_{int(W*100)}x{int(H*100)}'; me=bpy.data.meshes.get(n)
    if me: return me
    m=MB(5); [m.box((.06,.24,H),(s*(W/2-.03),-.10,H/2),mt,b=.004) for s in(-1,1)]; m.box((W,.24,.06),(0,-.10,H-.03),mt,b=.004); [m.box((.08,.014,H+.05),(s*(W/2+.02),.006,(H+.05)/2),mt,b=.003) for s in(-1,1)]; m.box((W+.12,.014,.08),(0,.006,H+.03),mt,b=.003); m.box((W,.26,.012),(0,-.10,.004),'iron',b=.002); return m.mesh(n)
def door(r,sd,u,W=1.0,H=2.1,open_=0.,mt='doorblue',hinge=1,win=False,leaf=None,gap=0):
    """leaf and frame are separate objects. hinge=1: hinged on the viewer's left. open_>0 swings into this room"""
    r.wl(sd,u,doorframe(W,H,mt)); me=leaf or doorleaf(W,H,mt,win); x,y,a={'F':(u,.0,pi),'B':(u,-r.D,0),'L':(0,-u,-pi/2),'R':(r.W,-u,pi/2)}[sd]; ca,sa=math.cos(a),math.sin(a); hx_=hinge*(W/2-.062)
    return r.at(me,x+hx_*ca,y+hx_*sa,a+(pi if hinge>0 else 0)-hinge*open_,gap,name=f'Door_{r.k}_{sd}')
def hall(r,sd,u,W=2.4,L=9,mat='z_guard',col=(.70,.95,1.),lights=(2.,5.),e=45,off=0,floor='z_floorwet'):
    """stub of the space behind an open door, only when a room is built alone"""
    if PLACE: return
    x,y,z=r.pt(sd,u,0,-.2); q=Fr(r.w(x,y)[:2],r.a+{'F':0,'B':pi,'L':pi/2,'R':-pi/2}[sd]); m=MB(9); a,b=off-W/2,off+W/2; [wall(m,q.w(*A)[:2],q.w(*B)[:2],0,2.9,.1,(),mat,mat) for A,B in(((a,0),(a,L)),((b,0),(b,L)),((a,L),(b,L)))]; P4=[q.w(*p)[:2] for p in((a,0),(b,0),(b,L),(a,L))]; poly(m,P4,0,floor); poly(m,P4,2.9,'z_ceil',False); put(m.mesh('SM_StubHall'))
    for y in lights: q.at('TubeLight',off,y,pi/2,2.9); o=q.lamp(off,y,2.7,e,col,kind='AREA',shape='RECTANGLE',size=1.25,size_y=.1); o.rotation_euler=(0,0,q.a+pi/2)

def sit(r,n,x,y,rz=0,v=0,z=0,dx=0,dy=0,**k):
    """stand something where the picture shows it, by the pixel of its foot"""
    X,Y=r.g(x,y,z); return r.at(n,X+dx,Y+dy,rz,z,v,**k)
def winpx(sd,x0,y0,x1,y1): return (sd,x0,y0,x1,y1)
class RV(Room):
    """Room whose windows and doors are given in picture pixels. wins (side,x0,y0,x1,y1,nx,ny,opts), doors (side,x0,x1,y_floor or None,W,H)"""
    def __init__(f,n,k,obs,wall_,wins=(),doors=(),fov=62,**k2):
        init,fix=k2.get('init',{}),k2.get('fix',{}); p,sk=rescale(n,FT.fitauto(obs,init,fix,fov)); W=(k2.get('W') or 0)*sk or p['W']; Ws=[]
        def on(sd,x,y): q=FT.back(p,x*SC,y*SC,*{'F':('Y',.06),'L':('X',-.06),'R':('X',W+.06)}[sd]); return (q[0] if sd=='F' else -q[1]),q[2]
        for w in wins: a=on(w[0],w[1],w[2]); b=on(w[0],w[3],w[4]); Ws.append((w[0],(a[0]+b[0])/2,(a[1]+b[1])/2,abs(a[0]-b[0]),abs(a[1]-b[1]),w[5],w[6],w[7] if len(w)>7 else {}))
        Ds=[]
        for d in doors:
            if len(d)==4: Ds.append(d); continue
            q=lambda x,y:FT.back(p,x*SC,y*SC,'Z',0) ; a=on(d[0],d[1],d[3]); b=on(d[0],d[2],d[3]); wd=d[4] if len(d)>4 and d[4] else abs(a[0]-b[0]); Ds.append((d[0],(a[0]+b[0])/2,wd,d[5] if len(d)>5 else 2.1))
        Room.__init__(f,n,k,obs,wall_,wins=Ws,doors=Ds,fov=fov,**k2); f.dr=Ds
@view(1)
def kit():
    r=RV(1,'kit',[(330,352,0,0,0),(330,57,0,0,'H'),(722,58,'W0',0,'H'),(330,228,0,0,1.17),(0,197,0,'?',1.17),(250,0,0,'?','H'),(478,352,'?',0,0)],'z_kit',floor='z_floorwarm',W=3.95,wins=(('F',360,90,465,240,3,3),('F',502,90,607,240,3,3),('L',188,-8,224,42,2,2),('L',265,50,290,93,2,2)))
    u=r.on('F',467,345)[0]; r.wl('F',u,'RadPanel',0)
    y0=-r.on('L',0,75)[0]; hz=r.on('L',110,112)[1]; uc=r.on('L',110,112)[0]; r.wl('L',uc,'HookRail',0,z=hz)
    for i,(n,v) in enumerate((('Satchel',0),('Satchel',1),('StrapHung',1),('StrapHung',0))): k=-1.7/2+.14+i*(1.42)/3; r.wl('L',uc+k,n,v,d=.09,z=hz+(.10 if n!='Satchel' else .09),s=(1.55,1.4,1.22) if n=='Satchel' else (1.75,1.3,1.25))
    u1=r.g(330,332,.45)[1]; r.at('BenchLong',.33,u1-2.0,pi/2,0,0,s=(1.33,1.25,1)); r.at('BootPair',.42,r.g(240,515)[1],-1.5,0,0)
    r.hang('L',143,45,'BracketLamp'); u_,z_=r.on('L',143,45); x,y,z=r.pt('L',u_,z_,.24); r.lamp(x+.04,y,z-.10,75,WARM,r=.035)
    r.cond([('L',u_+3,z_+.42),('L',u_,z_+.02),('L',.03,r.H-.62),('L',.03,r.H-.30),('F',.03,r.H-.05),('F',r.W-.75,r.H-.05),('F',r.W-.75,r.H-1.1)],name='SM_Conduit_kit_A'); r.cond([('F',.05,r.H-.62),('F',.05,.62),('F',u-.6,.62)],.017,mat='pipe'); r.cond([(1.0,-.02,r.H-.03),(1.05,-1.6,r.H-.03),(.9,-5,r.H-.03)]); r.cond([(2.9,-.02,r.H-.03),(2.6,-.8,r.H-.03),(3.6,-3.5,r.H-.03)])
    xk,yk=r.g(697,395); r.at('TimberRack',r.W-.02,yk+.70,pi/2,0,0,s=(1.05,1.75,1)); r.at('FoldPile',r.W-.55,yk+.55,pi/2,1.315,1,s=(1.3,1.2,1.5)); r.at('FoldPile',r.W-.55,yk+.95,pi/2,1.315,3); r.at('BootPair',r.W-.55,yk+.35,pi+.6,.145,1,s=1.25); 
    yc=r.g(788,432)[1]; r.at('CubbyShelf',r.W,yc-1.06,pi/2); [r.at('FoldPile',r.W-.25,yc-1.06+du,pi/2,z,v,s=(1.2,1.25,1.7)) for du,z,v in((.78,1.095,3),(.78,1.56,0),(.26,1.56,1),(.26,.62,4),(-.26,2.03,1))]
    r.winlight(9); r.fill(16,(1,.90,.76)); return r
@view(2)
def duty():
    r=RV(2,'duty',[(480,340,0,0,0),(480,85,0,0,'H'),(480,210,0,0,1.32),(0,210,0,'?',1.32),(230,0,0,'?','H'),(915,60,'?',0,'H'),(870,365,'?',0,0),(870,218,'?',0,1.32)],'z_duty',dado=1.32,init=dict(yaw=.3),W=4.6,wins=(('L',42,18,203,262,4,4,dict(bars=False)),('L',330,82,404,250,4,4,dict(bars=False))),doors=(('F',885,980,360,1.0,2.05),),D=8.2)
    door(r,'F',r.dr[0][1],1.0,2.05,1.25,win=True,hinge=1); hall(r,'F',r.dr[0][1],lights=(2.5,))
    u=r.on('L',375,335)[0]; r.wl('L',u,'RadPanel',0); x=r.on('F',520,335)[0]; r.wl('F',x,'FileCab',0,s=(1.1,1,1.27)); r.at('PaperPile',x,-.25,.2,1.72,1); x=r.on('F',605,345)[0]; r.wl('F',x,'FileCab',0); r.at('PaperPile',x-.05,-.3,.1,1.32,1); r.at('PaperPile',x+.1,-.33,-.2,1.375,0); x=r.on('F',705,355)[0]; r.wl('F',x,'Bookcase')
    a=np.array(r.g(445,328,.78)); b=np.array(r.g(728,355,.78)); c=np.array(r.g(300,538,.78)); dx,dy=b-a; rz=math.atan2(dy,dx); n=np.array([math.sin(rz),-math.cos(rz)]); L=2.15; e=np.array([math.cos(rz),math.sin(rz)]); q=b-e*.45; cen=b+n*1.02-e*.47; d=np.array(r.g(20,402,.78))-a; n=d/np.linalg.norm(d); e=np.array([-n[1],n[0]]); e=e if (b-a)@e>0 else -e; w_=float((b-a)@e)+.12; a=a-e*.10; cen=a+e*w_/2+n*1.5; r.at('BigDesk',*cen,math.atan2(-n[1],-n[0]),0,3,s=(1.12,w_,1),name='Duty_Desk'); z=.782
    T=lambda n_,x,y,rz_=0,v=0,h=z,**k:sit(r,n_,x,y,rz_,v,h,**k)
    T('RotaryPhone',115,405,pi-.35); T('GooseLamp',195,372,-.6); X,Y=r.g(195,372,z); r.lamp(X+.15,Y+.02,z+.36,9,WARM,r=.03,kind='SPOT',spot_size=2.1,spot_blend=.5); T('PencilCup',272,365); T('LedgerOpen',392,425,-.12); T('Pencil',270,454,-.35); T('LedgerClosed',90,485,-.45,1); T('StampSet',482,360,-.1); T('LedgerClosed',607,362,-1.3,1); T('SlatChair',690,560,2.2,0,0) if 0 else r.at('SlatChair',*r.g(668,470,.80),pi/2+.75)
    r.tube(*r.g(562,22,r.H-.15),r.on('F',0,0)[0]*0-.05,75); r.at('BareBulb2',*r.g(832,25,r.H-.2),0,r.H); H=r.H
    r.cond([('L',2.9,H-.25),('L',.05,H-.2),('F',.05,H-.2),('F',1.7,H-.2),('F',4.2,H-.02)]); r.cond([('L',3.1,H-.22),('L',3.1,.9)],.018); r.hang('L',240,186,'SwitchBox',0); r.cond([('L',1.0,H-.2),('L',1.0,.8)]); r.at('SwitchBox',r.on('F',710,72)[0],-.0,pi,H-.2,1,s=.6)
    r.winlight(24); r.fill(16); return r
@view(3)
def staffwc():
    r=RV(3,'staffwc',[(365,395,0,0,0),(365,90,0,0,'H'),(620,395,'?',0,0),(0,530,0,'?',0),(230,0,0,'?','H')],'z_twc',floor='z_floorgreen',fix=dict(H=2.6,yaw=.05,cz=1.12),W=4.3,D=6.9,wins=(('F',450,105,610,205,6,3,dict(pane='paneblue')),))
    for x,y,v in((255,335,1),(120,378,0)): r.hang('L',x,y,'BasinWall',v) if 0 else r.wl('L',-r.bk({255:252,120:122}[x],{255:345,120:385}[x],'X',.27)[1],'BasinWall',v)
    r.hang('L',198,167,'MirrorOld'); r.hang('L',125,108,'RagHung',0); r.at('SoilStack',.13,-.02,pi,s=(1.0,1.0,.84)) ; r.wl('L',.35,'SoilStack') if 0 else None
    A=np.array(r.g(636,395)); B=np.array(r.g(946,538)); A[1]=min(A[1],-.12); e=(B-A)/np.linalg.norm(B-A); rz=math.atan2(e[1],e[0]); n=np.array([-e[1],e[0]]); k=np.linalg.norm(B-A)/2.44; at=lambda s,d=0:A+e*s*k+n*d
    r.at('StallFrame',*at(1.24),rz,s=(k,1,1)); r.at('PlankDoor',*at(.06,-.03),rz-.34,0,1,s=(min(1.15,k),1,1)); r.at('PlankDoor',*at(1.42,-.03),rz,0,0,s=(min(1.2,k*1.12),1,1)); [(r.at('SquatPan',*at(s,.62),rz+pi/2,.0)) for s in(.66,1.85)]; m=MB(4); [m.box((1.3,.06,2.05),(*at(s,.68),1.05),'stallgrey',(0,0,rz+pi/2),b=.004) for s in(1.33,)]; r.at(m.mesh('SM_StallDivider'),0,0)
    r.at('TinPail',*r.g(252,502)); r.tube(*r.g(545,45,r.H-.15),0,70); H=r.H; r.cond([('F',.5,H-.10),(1.35,-.6,H-.03),(1.3,-3.4,H-.03)]); r.cond([(.45,-.12,H-.03),(.5,-4,H-.03)],.03,mat='pipe'); r.cond([(.55,-1.5,H-.05),(3.4,-1.45,H-.05)],.02); r.cond([('L',2.6,.46),('L',.05,.46)],.028,mat='pipe'); r.winlight(20,(.6,.66,1)); r.fill(12); return r
@view(4)
def prop_():
    r=RV(4,'property',[(490,330,'?',0,0),(800,335,'?',0,0),(490,80,'?',0,'H'),(490,230,'?',0,1.17),(800,230,'?',0,1.17),(530,362,'X1','?',0),(465,425,'X1','?',0),(325,530,'X1','?',0)],'z_property',init=dict(X1=2.,cx=3.4),wins=(('F',515,95,618,178,6,2,dict(pane='paneblue')),('F',680,88,803,178,6,2,dict(pane='paneblue'))),W=6.4,D=9.2)
    def bay(x,y,rz,seed):
        r.at('SlotRack',x,y,rz,s=(1.3,1.3,1.3)); q=Fr((x,y),rz); R=random.Random(seed)
        for j,z in enumerate(RACKZ):
            u=-.55
            while u<.50:
                k=R.random(); n,v,w=(('FoldPile',R.choice((0,1,2,4)),.40) if k<.55 else ('KnotBundle',R.randrange(4),.36) if k<.82 else ('ParcelWrapped',R.randrange(3),.34)); 
                if R.random()<.10: u+=w; continue
                if j==4 and n=='FoldPile' and v==2: v=0
                X,Y,_=q.w((u+w/2-.02)*1.3,.40+R.uniform(-.03,.03)); r.at(n,X,Y,rz+R.uniform(-.12,.12)+(pi if n=='FoldPile' else 0),z*1.3+.003,v,s=(1.3,1.35,R.uniform(1.5,2.0)) if n=='FoldPile' else R.uniform(1.25,1.5)); u+=w
    xl=r.p['X1']; yl=-1.3
    for i in range(6): bay(xl-.55,yl-.82-i*1.64,-pi/2,40+i)
    xr=r.g(800,362)[0]+.62; 
    for i in range(6): bay(min(xr+.50,r.W-.02),-.95-i*1.64,pi/2,60+i)
    r.at('CrateOld',*r.g(720,336),.03); X,Y=r.g(655,345,.76); r.at('HeavyTable',X+.62,Y-.98,pi/2-.03,0,2,s=(1.25,1.45,1)); T=lambda n_,x,y,rz_=0,v=0,**k:sit(r,n_,x,y,rz_,v,.79,**k); T('LedgerOpen',868,468,-.12); T('TwineSpool',728,410); T('ParcelWrapped',825,412,.1,2)
    r.tube(*r.g(685,33,r.H-.15),.06,70); r.tube(xl+1.2,-6.2,0,35); H=r.H; r.cond([(xl+.9,-3.,H-.03),(xl+1.5,-1.9,H-.03),(xl+3,-1.9,H-.03)]); r.at('SwitchBox',xl+1.5,-1.95,0,H-.05,0,r=(-pi/2,0,0)); r.cond([('F',.4,H-.12),('F',6.3,H-.12)]); r.winlight(26,(.6,.68,1)); r.fill(10); return r
@view(5)
def search():
    r=RV(5,'search',[(230,335,0,0,0),(230,90,0,0,'H'),(645,325,'W',0,0),(645,95,'W',0,'H'),(230,220,0,0,1.17),(645,220,'W',0,1.17),(0,217,0,'?',1.17),(100,0,0,'?','H'),(957,222,'W','?',1.17),(805,0,'W','?','H'),(0,520,0,'?',0)],'z_search',dado=1.17,wins=(('R',697,68,752,215,3,3,dict(pane='paneblue')),('R',852,5,970,210,3,3,dict(pane='paneblue'))))
    x=r.on('F',407,335)[0]; [r.wl('F',x+d,'LockerTall',1,s=(1,1,.93)) for d in(-.53,.53)]; r.at('StoolWood',r.g(570,330)[0]-.12,-.30,.1,v=0); r.wl('L',r.on('L',98,155)[0],'HookRail',1,z=r.on('L',98,155)[1],s=(1.45,1,1)); yb=(r.g(20,488)[1]+r.g(240,372)[1])/2; r.at('BenchBack',.0,yb,-pi/2,0,1); r.at('FoldPile',.25,yb+.18,-pi/2,.466,3,s=(1.35,1.15,1.1)); r.wl('R',r.on('R',788,330)[0],'RadPanel',1)
    a=r.g(182,381,.8); b=r.g(775,379,.8); c=r.g(500,478,.8); L=b[0]-a[0]; r.at('MetalTable',(a[0]+b[0])/2,(a[1]+c[1])/2,0,s=(L/2.05,abs(a[1]-c[1])/.95,1)); sit(r,'EnamelTray',680,408,.05,0,.80); r.tube(*r.g(480,48,r.H-.16),0,95); r.cond([('L',3.2,r.H-.12),('L',.6,r.H-.12),('L',.6,r.H-.35),('L',.03,r.H-.35),('F',.03,r.H-.12) ,('F',r.on('F',549,0)[0],r.H-.05),('F',r.on('F',549,0)[0],1.25)]); r.hang('F',549,215,'SwitchBox',0,s=.8); r.cond([(.8,-1.7,r.H-.03),(1.3,-1.7,r.H-.03),(1.1,-4,r.H-.03)]); [r.cond([('R',.25,z,.07),('R',6,z,.07)],.02,mat='radpaint') for z in(.18,.80)]
    x,y=r.g(430,355); r.at(mark('K16a',1.7,.7,True),x,y,0,.004); r.winlight(24,(.6,.68,1)); sunbars(r,(r.W-.12,-(-yb)*1+.35 if 0 else yb+.4,1.72),(.0,yb+.1,.80),3000,.62,.42); r.fill(14); return r
@view(8)
def guard():
    r=RV(8,'guard',[(396,352,0,0,0),(396,79,0,0,'H'),(798,362,'?',0,0),(798,45,'?',0,'H'),(396,222,0,0,1.25),(0,226,0,'?',1.25),(189,0,0,'?','H'),(798,221,'?',0,1.25)],'z_guard',dado=1.25,init=dict(yaw=.35),W=5.6,D=8.0,doors=(('F',808,940,368,None,2.2),))
    d=r.dr[0]; door(r,'F',d[1],d[2],2.2,1.45,hinge=1); hall(r,'F',d[1],W=2.2,L=11,off=-.3,lights=(3,6.5),e=95)
    X,Y=r.g(655,366); r.at('PotStove',X,Y+.05,pi,0,0,s=(1,1,(r.H)/3.2)); r.at(mark('K07b',1.0,1.6),X+.0,-.012,0,r.H-.75); r.at(mark('K12b',1.3,.8,True),X,Y-.35,0,.004); r.at('AshBucket',*r.g(718,362)); xq,yq=r.g(742,362); r.at('FireTools',xq,yq+.05,pi)
    [r.at('LockerTall',.42+k*.76,-.75,pi,s=(.85,1,1)) for k in(0,1)]; r.at('CrateOld',.42,-1.0,0,1.86,s=(.62,.5,.34)); r.at('BlanketRolls',1.12,-1.0,pi,1.86,0); r.at('BlanketRolls',1.09,-1.0,pi+.1,2.02,1)
    z=.79; a=np.array(r.g(250,338,z)) if 0 else None; P1=np.array(r.g(478,355,z)); P2=np.array(r.g(300,538,z)); e=(P1-P2); e/=np.linalg.norm(e); rz=math.atan2(e[1],e[0]); n=np.array([-e[1],e[0]]); L,W=1.95,1.25; cen=P1-e*L/2+n*W/2; r.at('HeavyTable',*cen,rz,0,0,s=(L/1.75,W/1.05,1),name='Guard_CardTable')
    T=lambda n_,x,y,rz_=0,v=0,**k:sit(r,n_,x,y,rz_,v,z,**k); T('Thermos',115,378,2.9); T('EnamelMug',248,471,-.2,0); T('EnamelMug',77,420,-.3,0); T('EnamelMug',217,355,.4,0); T('CardStack',322,361,1.4); T('CardStack',184,380,-1.3,s=(1,1,.5)); [T('PlayingCard',x,y,rz_,v,s=1.35) for x,y,rz_,v in((244,385,-1.2,2),(220,396,-1.4,1),(277,391,-1.25,1),(190,407,-1.4,1),(343,410,.25,0))]; T('CupRing',175,457)
    bx,by=r.g(552,322,.9); r.at('SlatChair',bx-.26*math.sin(2.5)-.02,by+.26*math.cos(2.5)-.0,2.5,0,1,s=1.08); q=np.array(r.bk(318,300,'Y',max(P1[1],P2[1])+.42)[:2]); o=r.at('SlatChair',*q,pi+.35,0,0); r.at('CoatDraped',*q,pi+.35); r.at('CoatTrim',*q,pi+.35); r.at('SlatChair',*(cen-e*.75+n*1.0),rz+pi-.2,0,2)
    X,Y=r.g(258,112,1.98); r.at('Pendant',X,Y,0,1.98+.77+.0,0); r.cond([(X,Y,2.745),(X,Y,r.H)],.006) ; r.lamp(X,Y,1.99,85,WARM,r=.04); r.hang('L',168,146,'NoticeGhostFrame'); H=r.H; u=r.on('L',33,150)[0]; r.hang('L',31,152,'SwitchBox',1); r.cond([('L',u+.05,1.75),('L',u+.05,H-.1),('L',1.0,H-.1),('L',1.0,H-.18),('L',.02,H-.3)]); r.cond([('L',u-.06,1.75),('L',u-.06,H-.17),('L',u+.05,H-.17)]); r.cond([('L',.9,H-.03),(1.4,-1.0,H-.03),(r.g(742,2,H)[0],r.g(742,2,H)[1],H-.03),('F',r.on('F',760,60)[0],H-.03),('F',r.on('F',760,60)[0],1.75)]); r.hang('F',760,162,'SwitchBox',0); r.fill(20); return r
