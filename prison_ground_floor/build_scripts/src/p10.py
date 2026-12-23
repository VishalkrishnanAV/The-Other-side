"""damage pass: dented sheet metal, hanging locker door, and wall and floor damage placed where the atlas pictures show it"""
from p9 import *
import p9; _mn=p9._mn
# ---------------- placed decals. mask is broken up in world space, so no two patches share an outline
def m_decal(m,c='8b8983',c2=None,mode='patch',amt=1.,rough=.92,edge=.55,rim=None,depth=1.):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); u=g.m('SUBTRACT',g.m('MULTIPLY',s.outputs[0],2.),1.); v=g.m('SUBTRACT',g.m('MULTIPLY',s.outputs[1],2.),1.); P=g.pos
    n1=g.noise(5.5,3,P,.5); n2=g.noise(24,8,P,.72,.4); col=g.mix(g.noise(60,5,P,.7),hx(c),hx(c2 or c)); nm=None
    if mode=='tile': n1=g.noise(4.6,3,g.snap(P,.152),.5); edge=.32; mode='patch'
    if mode=='patch':     # hard broken edge: cement under lost tiles, bare plaster under lost paint
        d=g.m('POWER',g.m('ADD',g.m('POWER',g.m('ABSOLUTE',u),2.4),g.m('POWER',g.m('ABSOLUTE',v),2.4)),.42); f=g.m('ADD',g.m('SUBTRACT',1.,d),g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',n1,.5),2.3),g.m('MULTIPLY',g.m('SUBTRACT',n2,.5),1.05*edge*2))); a=g.sm(f,.30,.315); r_=g.m('SUBTRACT',a,g.sm(f,.345,.375),True); col=g.mix(g.m('MULTIPLY',g.sm(n2,.42,.62),.55),col,g.mix(1.,col,(.50,.47,.43,1),'MULTIPLY')); col=g.mix(g.m('MULTIPLY',r_,.8),col,hx(rim)) if rim else col; nm=g.bump(g.m('ADD',g.m('MULTIPLY',g.sm(f,.30,.37),-1.),g.m('MULTIPLY',n2,.5)),.7*depth,.006)
    elif mode=='run':     # liquid run-off: narrow streaks, dense at the top, thinning down
        k=g.noise(1.,7,g.scale(P,(11,11,.8)),.74,.35); k2=g.noise(1.,4,g.scale(P,(5,5,.5)),.6); f=g.m('ADD',g.m('MULTIPLY',k,.55),g.m('MULTIPLY',k2,.45)); w=g.m('MULTIPLY',g.sm(g.m('ABSOLUTE',u),1.,.45),g.m('MULTIPLY',g.sm(v,1.,.72),g.sm(g.m('ADD',v,g.m('MULTIPLY',k,.9)),-.62,.35))); a=g.m('MULTIPLY',g.m('MULTIPLY',g.sm(f,.38,.74),w),g.lerp(g.sm(g.noise(2.3,3,P),.38,.62),.35,1.))
    else:                 # soft bloom: damp, mould, soot, frost
        d=g.m('POWER',g.m('ADD',g.m('MULTIPLY',u,u),g.m('MULTIPLY',v,v)),.5); f=g.m('ADD',g.m('SUBTRACT',1.,d),g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',n1,.5),1.1),g.m('MULTIPLY',g.m('SUBTRACT',n2,.5),.9))); a=g.m('MULTIPLY',g.sm(f,.12,.95),g.sm(d,1.,.75))
    a=g.m('MULTIPLY',a,amt); fade=g.m('MULTIPLY',g.sm(g.m('ABSOLUTE',u),1.,.94),g.sm(g.m('ABSOLUTE',v),1.,.94)); a=g.m('MULTIPLY',a,fade); g.done(col,rough,nm); g.set(g.b.inputs['Alpha'],a)
KIND['@decal']=m_decal
for n,k in {'cement':dict(c='6f6e69',c2='5a5955',mode='tile'),'plaster':dict(c='908775',c2='736b5d',rim='b0a793'),'graypl':dict(c='77736a',c2='5f5b54',rim='9a9384'),'darkpl':dict(c='6a645a',c2='4f4a42',rim='8d8575'),'rustrun':dict(c='6a3c18',c2='3e2512',mode='run',amt=.85,rough=.6),'damprun':dict(c='2b231a',c2='3a2f22',mode='run',amt=.8,rough=.45),'mossrun':dict(c='262a18',c2='3a3520',mode='run',amt=.85,rough=.5),'limerun':dict(c='b9b4a4',c2='9b9585',mode='run',amt=.65,rough=.8),
 'damp':dict(c='2e261c',c2='3d3225',mode='soft',amt=.72,rough=.4),'mould':dict(c='0d0e0b',c2='1c1d16',mode='soft',amt=.92),'sootb':dict(c='0b0a09',c2='171411',mode='soft',amt=.95),'yellow':dict(c='6d4f22',c2='4b3416',mode='soft',amt=.6,rough=.5),'frost':dict(c='c3cedb',c2='e2e9f0',mode='soft',amt=.8,rough=.55),'salt':dict(c='b5b0a4',c2='d0ccc2',mode='patch',edge=1.2,depth=.5),'dustpale':dict(c='978f80',c2='7f786b',mode='soft',amt=.55),'wetdark':dict(c='1c1916',c2='28231d',mode='soft',amt=.75,rough=.06)}.items(): DEF('d_'+n,'@decal',1,**k)
def damage(r,n):
    """hang every patch, run and bloom listed for this picture. boxes are picture pixels"""
    for i,(sd,x0,y0,x1,y1,k) in enumerate(DMG.get(n,())):
        if sd=='Z': a=r.g(x0,y1); b=r.g(x1,y0); c=r.g((x0+x1)/2,(y0+y1)/2); w=max(.1,min(4,abs(r.g(x1,(y0+y1)/2)[0]-r.g(x0,(y0+y1)/2)[0]))); h=max(.1,min(4,abs(a[1]-b[1]))); r.at(cloud('d_'+k,w,h,True),c[0],c[1],0,.0035+.0004*i)
        else:
            a=r.on(sd,x0,y0); b=r.on(sd,x1,y1); w,h=abs(a[0]-b[0]),abs(a[1]-b[1]); 
            if w<.03 or h<.03 or w>6: continue
            r.wl(sd,(a[0]+b[0])/2,cloud('d_'+k,w,h),z=(a[1]+b[1])/2,d=.008+.0005*(i%9))
DMG={
1:(('L',20,250,110,400,'plaster'),('L',0,300,70,440,'salt'),('L',120,240,200,330,'graypl'),('F',545,285,635,350,'plaster'),('F',340,290,410,345,'damp'),('F',440,238,560,300,'damprun'),('F',560,300,632,345,'graypl'),('L',225,190,300,345,'damprun'),('Z',300,360,560,470,'dustpale')),
2:(('L',5,275,45,330,'plaster'),('L',0,200,35,300,'graypl'),('L',205,85,240,220,'damprun'),('F',480,90,560,170,'yellow'),('F',480,240,560,350,'damp'),('L',250,150,290,220,'graypl'),('F',620,60,760,130,'damprun')),
3:(('L',72,120,118,205,'cement'),('L',12,198,75,330,'cement'),('L',0,90,60,130,'damp'),('L',255,350,300,480,'rustrun'),('L',62,340,110,400,'rustrun'),('F',408,262,478,350,'cement'),('F',560,325,600,352,'cement'),('F',398,120,450,215,'graypl'),('F',450,205,620,300,'damprun'),('F',370,300,470,400,'yellow'),('L',300,140,335,390,'damprun'),('L',130,40,240,130,'damprun'),('Z',600,480,700,535,'cement'),('Z',300,420,420,500,'damp')),
4:(('F',600,210,650,232,'plaster'),('F',540,205,610,300,'graypl'),('F',610,232,660,300,'plaster'),('F',520,280,700,335,'damp'),('F',690,200,790,260,'graypl')),
5:(('L',35,190,82,280,'plaster'),('L',0,440,40,520,'salt'),('F',575,212,642,238,'plaster'),('F',540,250,600,290,'graypl'),('F',240,240,290,300,'graypl'),('R',660,285,720,340,'plaster'),('R',868,350,940,410,'plaster'),('R',820,215,950,330,'damprun'),('R',690,215,760,300,'damprun'),('L',100,60,190,150,'damprun'),('Z',330,340,540,372,'dustpale')),
6:(('R',935,150,957,175,'plaster'),('F',640,230,700,300,'damp'),('F',745,235,850,300,'damprun'),('F',600,180,640,230,'graypl')),
7:(('F',665,105,710,290,'damprun'),('F',715,170,745,270,'rustrun'),('F',500,205,580,240,'plaster'),('F',600,205,660,235,'graypl'),('F',580,250,740,295,'damp'),('F',870,200,957,295,'graypl')),
8:(('L',10,240,70,330,'plaster'),('L',90,210,200,260,'graypl'),('F',590,45,690,225,'sootb'),('F',560,60,620,220,'damprun'),('F',720,230,790,330,'graypl'),('L',240,130,320,220,'damprun'),('Z',560,350,740,385,'sootb')),
9:(('F',180,140,300,220,'damprun'),('F',320,245,345,320,'plaster'),('F',210,205,300,230,'plaster'),('L',30,30,170,130,'yellow'),('R',700,100,800,190,'damprun'),('R',670,150,740,210,'yellow'),('R',860,90,950,160,'yellow'),('F',420,130,650,190,'yellow')),
10:(('F',65,235,140,345,'plaster'),('F',170,250,215,325,'graypl'),('F',90,0,160,110,'damprun'),('F',240,80,290,260,'damprun'),('F',560,230,640,305,'plaster'),('F',535,260,590,310,'graypl'),('F',330,190,440,300,'graypl'),('R',720,220,850,290,'plaster'),('Z',740,330,950,410,'wetdark')),
11:(('F',352,205,480,240,'graypl'),('F',480,212,585,238,'graypl'),('F',695,130,738,240,'graypl'),('F',355,115,520,205,'damprun'),('L',150,190,335,255,'yellow'),('R',850,175,910,345,'mossrun'),('R',865,190,905,350,'damprun'),('R',880,300,950,370,'plaster'),('R',750,120,820,220,'damprun'),('R',905,225,957,300,'graypl'),('Z',420,340,760,520,'wetdark'),('Z',700,350,900,420,'wetdark')),
12:(('L',240,70,300,330,'rustrun'),('L',200,190,260,330,'rustrun'),('F',360,180,440,260,'yellow'),('F',705,182,782,212,'cement'),('F',560,240,700,310,'damp'),('L',120,330,240,350,'rustrun')),
13:(('L',0,300,60,430,'plaster'),('L',35,250,75,330,'graypl'),('L',0,210,40,300,'plaster'),('F',85,230,135,345,'graypl'),('F',440,230,530,340,'graypl'),('F',445,205,530,235,'plaster'),('R',870,215,957,290,'plaster'),('F',440,90,560,210,'damprun')),
14:(('L',95,25,260,240,'sootb'),('L',140,60,240,215,'sootb'),('L',40,150,140,240,'rustrun'),('L',230,60,330,230,'rustrun'),('F',560,150,640,300,'yellow'),('F',600,225,800,300,'damprun'),('F',400,90,640,140,'graypl'),('R',835,120,920,240,'rustrun')),
15:(('L',390,20,440,85,'cement'),('L',0,180,30,215,'cement'),('L',0,310,30,350,'cement'),('L',120,240,400,330,'mossrun'),('L',150,150,460,290,'rustrun'),('L',400,230,560,300,'mossrun'),('F',650,205,730,260,'graypl'),('F',565,200,700,240,'plaster'),('F',570,230,720,360,'graypl'),('F',730,265,950,360,'damprun')),
16:(('F',270,150,650,275,'rustrun'),('F',330,220,460,265,'yellow'),('F',470,215,640,268,'yellow'),('F',330,240,650,268,'graypl'),('L',115,70,200,170,'graypl'),('L',150,250,250,320,'yellow'),('R',850,30,885,300,'cement'),('R',820,240,880,440,'graypl'),('R',890,140,957,200,'cement'),('R',900,310,957,370,'cement'),('R',740,320,900,470,'salt'),('F',265,110,360,175,'damprun'),('Z',480,390,700,535,'wetdark')),
17:(('L',235,285,270,340,'plaster'),('L',110,280,140,315,'plaster'),('L',300,180,340,240,'graypl'),('F',595,285,612,330,'plaster'),('F',545,240,590,270,'graypl'),('L',40,60,200,230,'damprun'),('F',550,130,730,235,'damprun')),
18:(('F',425,225,450,250,'plaster'),('F',425,215,540,240,'graypl'),('F',650,225,765,280,'plaster'),('L',0,240,60,320,'plaster'),('L',30,80,140,190,'damprun'),('F',160,90,560,200,'damprun'),('F',570,90,760,200,'damprun'),('R',915,190,957,260,'plaster')),
19:(('L',150,55,275,150,'yellow'),('L',0,30,180,175,'damprun'),('L',178,270,245,325,'plaster'),('L',0,160,60,200,'graypl'),('F',705,280,745,320,'plaster'),('R',880,270,905,345,'plaster'),('R',920,210,950,260,'plaster'),('F',500,90,640,150,'yellow'),('L',140,190,170,220,'plaster')),
20:(('F',455,130,490,180,'cement'),('F',560,180,585,225,'cement'),('F',450,160,560,176,'cement'),('F',710,155,780,180,'cement'),('F',620,205,700,228,'cement'),('F',330,200,420,260,'plaster'),('R',830,150,860,250,'graypl'),('F',420,270,560,330,'damp')),
21:(('F',525,75,580,240,'mould'),('F',470,150,575,225,'mould'),('F',300,255,340,310,'cement'),('F',405,262,445,305,'cement'),('F',340,320,420,365,'cement'),('F',230,80,370,220,'damprun'),('F',385,165,520,235,'damp'),('R',582,110,640,250,'damprun'),('R',590,300,720,390,'cement'),('F',240,325,580,365,'salt'),('R',600,240,650,280,'cement'),('L',0,250,60,290,'cement'),('R',935,30,957,240,'mould')),
22:(('L',30,60,260,200,'damprun'),('L',0,190,280,330,'graypl'),('L',60,170,200,300,'damprun'),('L',240,40,360,200,'damp'),('F',400,170,560,240,'damprun'),('F',400,240,540,320,'damp'),('F',620,170,750,260,'damprun'),('R',780,60,957,230,'damprun'),('R',800,100,900,200,'graypl'),('F',520,170,650,230,'mossrun'),('Z',580,330,690,365,'wetdark'),('Z',470,380,640,520,'damp')),
23:(('L',60,30,140,200,'rustrun'),('L',160,60,240,240,'damprun'),('L',30,165,120,260,'graypl'),('F',600,300,700,370,'graypl'),('F',555,250,620,340,'plaster'),('F',640,90,690,160,'graypl'),('R',895,110,945,330,'plaster'),('R',930,300,957,400,'graypl'),('L',290,190,440,300,'mossrun'),('F',445,250,600,370,'damp')),
24:(('L',10,50,110,108,'cement'),('L',125,0,190,70,'cement'),('L',368,140,410,185,'cement'),('L',150,40,420,190,'damprun'),('F',705,235,790,300,'graypl'),('F',590,300,770,335,'graypl'),('F',455,160,540,300,'damprun'),('L',0,300,80,440,'yellow'),('R',830,60,900,180,'damprun'),('F',540,155,800,220,'damprun')),
25:(('L',205,140,228,165,'cement'),('L',130,248,160,280,'plaster'),('L',225,190,265,225,'plaster'),('L',0,240,220,310,'damprun'),('L',185,280,215,330,'plaster'),('F',405,85,560,190,'yellow'),('F',470,215,520,270,'damp'),('F',640,240,720,330,'graypl'),('F',835,300,870,330,'plaster'),('F',620,190,720,215,'graypl'),('L',170,120,230,240,'damprun')),
26:(('L',290,100,345,175,'graypl'),('F',480,150,530,180,'graypl'),('F',680,195,750,260,'plaster'),('F',690,245,780,280,'graypl'),('R',925,180,957,250,'plaster'),('F',610,70,760,180,'damprun'),('L',0,200,90,330,'plaster'),('F',785,340,910,345,'damp'))}
# ---------------- crushed sheet metal
def dentsheet(m,prof,mt,dents,seg=132,rows=84,two=0,wob=.004,seed=0):
    """revolved skin with real dents. dents = (angle, height, half width, depth, crease)"""
    L=[0]
    for a,b in zip(prof,prof[1:]): L.append(L[-1]+math.dist(a,b))
    def at(q):
        s=q*L[-1]; i=max(0,min(len(L)-2,next((k for k in range(len(L)-1) if L[k+1]>=s),len(L)-2))); t=(s-L[i])/max(1e-9,L[i+1]-L[i]); return prof[i][0]+(prof[i+1][0]-prof[i][0])*t,prof[i][1]+(prof[i+1][1]-prof[i][1])*t
    def f(u,q):
        a=2*pi*u; R,z=at(q); d=wob*_mn.noise(Vector((math.cos(a)*2.2,math.sin(a)*2.2,z*4+seed)))
        for A,Z,w,dp,cr in dents:
            x=((a-A+pi)%(2*pi)-pi)*R; y=z-Z; e=math.hypot(x/w,y/(w*1.15)); n_=_mn.noise(Vector((x*9,y*9,A*3+seed))); e+=.35*n_
            if e<1: k=(1-e*e)**1.3; d-=dp*1.55*((1-e)**.85*(1+.9*cr*(abs(((x*.8+y)*6+A*3)%1-.5)-.25)))
            elif e<1.45: d+=dp*.16*math.sin((e-1)/.45*pi)
        return ((R+d)*math.cos(a),(R+d)*math.sin(a),z)
    m.grid(f,seg,rows,mt,uv=lambda u,q,p:(u*2*pi*prof[len(prof)//2][0],at(q)[1]))
    if two: m.grid(lambda u,q:(lambda p:(p[0]*(1-two),p[1]*(1-two),p[2]))(f(1-u,q)),seg//2,rows//2,mt)
def hoop(m,R,z,w,t,mt): m.lathe([(R,z-w/2),(R+t,z-w/2+.002),(R+t,z+w/2-.002),(R,z+w/2)],72,mt,cap=(0,0),dent=.004)
@prop(5)
def BinCrushed(v):
    """galvanised kitchen bins .56 x .84. v0 big lidded bin, soft knocks. v1 open with peelings and roots. v2 crushed, rusty flat hoops, lid sprung. v3 narrow lidded. v4 rusty open"""
    m=MB(2700+v); R,H=[(.29,.86),(.29,.84),(.285,.88),(.235,.74),(.265,.80)][v]; mt={4:'drumpaint',2:'zinccrush'}.get(v,'binzinc')
    D=[((1.2,.45,.16,.018,.3),(-1.9,.30,.13,.014,.2),(-.6,.62,.10,.010,.2)),((-1.3,.35,.15,.016,.4),(.4,.55,.12,.012,.2)),((-2.05,.52,.17,.052,.75),(-1.45,.20,.15,.046,.9),(-2.75,.22,.13,.034,.6),(-1.05,.60,.13,.030,.7),(-2.45,.72,.10,.022,.5),(.8,.4,.18,.03,.5)),((-1.6,.4,.12,.018,.4),(1.,.3,.1,.012,.2)),((-1.8,.3,.14,.022,.5),(-.7,.55,.1,.016,.3))][v]
    dentsheet(m,[(R*.95,0),(R*.965,H*.30),(R*.985,H*.68),(R,H)],mt,D,two=.012,seed=v*3,wob=.006 if v!=2 else .010); m.lathe([(R*.93,.02),(.001,.02)],48,mt,cap=(0,0)); m.tube([((R+.004)*math.cos(t),(R+.004)*math.sin(t),H+.003*math.sin(3*t+v)) for t in np.linspace(0,2*pi,65)[:-1]],.010,'galv' if v!=4 else 'rustpaint',10,1,True)
    if v==2: [hoop(m,R*k,z,.040,.004,'rustpaint') for k,z in((.965,.025),(.978,H*.52),(1.,H-.035))]
    else: [m.lathe([(R*k,z-.012),(R*k+.008,z-.004),(R*k+.008,z+.004),(R*k,z+.012)],72,mt,cap=(0,0)) for k,z in((.97,H*.33),(.985,H*.70))]
    for s in(-1,1): m.tube([(s*(R*.985),-.075,H*.80),(s*(R+.045),-.07,H*.775),(s*(R+.050),.0,H*.768),(s*(R+.045),.07,H*.775),(s*(R*.985),.075,H*.80)],.0075,'steel',10,3); [m.box((.012,.04,.05),(s*R*.99,e*.075,H*.80),mt,b=.003) for e in(-1,1)]
    if v in(0,2,3):
        m.push((.006*v,0,H+.012),(.0 if v!=2 else .030,-.02 if v!=2 else .035,0)); dentsheet(m,[(R+.022,-.040),(R+.026,-.004),(R+.018,.006),(R*.93,.020),(R*.90,.022),(R*.86,.034),(R*.45,.058),(.006,.064)],mt,((.6,.03,.14,.020,.3),(3.9,.02,.12,.016,.3)),rows=30,seed=9+v); m.tube([(-.085,0,.050),(-.085,0,.100),(-.065,0,.122),(.065,0,.122),(.085,0,.100),(.085,0,.050)],.010,'steel',12,4); [m.box((.035,.03,.008),(s*.085,0,.060),'steel',b=.002) for s in(-1,1)]; m.pop()
    if v==1:
        m.grid(lambda u,q:(R*.95*q*math.cos(6.283*u),R*.95*q*math.sin(6.283*u),H-.10+.07*_mn.noise(Vector((q*4*math.cos(6.283*u),q*4*math.sin(6.283*u),1)))+.03*(1-q)),48,16,'coalm')
        for k in range(8): m.push((rr(m,-.17,.17),rr(m,-.17,.17),H-.045+rr(m,-.02,.02)),(rr(m,-.5,.5),rr(m,-.5,.5),k*1.3)); leaf(m,.15+.05*(k%2),.11,seed=k); m.pop()
        for k,A in enumerate((-1.50,-1.38,-1.12,-.98,-.80)): m.push((R*1.01*math.cos(A),R*1.01*math.sin(A),H+.010),(.15*(k%3-1),1.45,A)); leaf(m,.10+.035*(k%3),.034+.010*(k%2),seed=31+k*7,curl=.012); m.pop()
        for k in range(13): A=-1.62+.026*k; l=rr(m,.10,.24); m.tube([(R*.9*math.cos(A),R*.9*math.sin(A),H+.01),((R+.018)*math.cos(A),(R+.018)*math.sin(A),H+.005),((R+.022)*math.cos(A+.03*math.sin(k)),(R+.022)*math.sin(A+.03*math.sin(k)),H-l*.5),((R+.016)*math.cos(A+.05*math.sin(k*2)),(R+.016)*math.sin(A+.05*math.sin(k*2)),H-l)],lambda t:.0022*(1-.7*t),'strawtick',5,4)
    return m
def Drum2(v):   # 200 litre drum, really dented, rust at the seams
    m=MB(2720+v); R,H=.292,.88; D=[((-1.7,.62,.17,.038,.6),(-1.1,.22,.14,.030,.7),(-2.5,.35,.12,.020,.4),(.9,.5,.16,.02,.3)),((-1.4,.28,.18,.042,.7),(-2.2,.68,.12,.026,.5),(1.6,.4,.15,.02,.3))][v%2]
    dentsheet(m,[(R,0),(R,H*.32),(R+.011,H*.335),(R,H*.35),(R,H*.65),(R+.011,H*.665),(R,H*.68),(R,H)],'drumpaint',D,rows=110,seed=v+5); [m.lathe([(R-.002,z-.013),(R+.011,z-.010),(R+.011,z+.010),(R-.002,z+.013)],64,'rustpaint',cap=(0,0),dent=.004) for z in(.013,H-.010)]; m.lathe([(R-.004,H-.020),(R*.6,H-.016),(.001,H-.022)],56,'drumpaint',cap=(0,0),dent=.004); m.cyl(.036,.020,(.17,.0,H-.012),mat='iron'); m.cyl(.018,.016,(-.18,.05,H-.012),mat='iron'); return m
REG['Drum']=(Drum2,)+tuple(REG['Drum'][1:])
# ---------------- changing room lockers, one bay each so a door can come off
@prop(4)
def LockerBay(v):
    """one bay .42 x .50 x 1.92 on a plinth, wall y=0. v0, v1 shut (v1 dented), v2 door gone: shelf, hooks and dark inside, v3 shut, big paint loss"""
    m=MB(2740+v); W,D,H=.42,.50,1.92; mt='lockerold'; z0=.10; m.box((W,D-.04,z0),(0,D/2-.02,z0/2),mt,b=.003)
    for s in(-1,1): m.box((.016,D,H-z0),(s*(W/2-.008),D/2,z0+(H-z0)/2),mt,b=.002)
    for z in(z0+.008,H-.008): m.box((W-.03,D,.016),(0,D/2,z),mt,b=.002)
    m.box((W-.03,.008,H-z0),(0,.006,z0+(H-z0)/2),mt,b=0)
    if v==2:
        m.box((W-.034,D-.06,.012),(0,D/2-.02,1.62),mt,b=.002); m.cyl(.008,W-.04,(0,.24,1.52),(0,pi/2,0),'iron',10); [m.tube([(x,.24,1.51),(x,.25,1.47),(x,.27,1.45),(x,.285,1.475)],.004,'steel',7) for x in(-.08,.07)]; [m.box((.03,.02,.07),(-W/2+.022,D-.012,z),mt,b=.003) for z in(.42,1.60)]
    else:
        def f(u,q,b=0):
            x=(u-.5)*(W-.022); z=z0+.012+q*(H-z0-.024); d=0
            for cx,cz,w,dp in(((-.05,.95,.16,.016),(.08,.45,.12,.010)) if v==1 else ((.04,1.2,.13,.006),) if v==0 else ((-.03,.7,.18,.012),)): e=math.hypot((x-cx)/w,(z-cz)/(w*1.5)); d+=dp*(1-e*e)**1.4 if e<1 else 0
            return (x,D+.016-d,z)
        m.grid(lambda u,q:f(1-u,q),30,90,mt,uv=lambda u,q,p:(p[0],p[2])); [m.box((.010,.020,H-z0-.024),(s*(W/2-.013),D+.006,z0+(H-z0)/2),mt,b=.002) for s in(-1,1)]; [m.box((W-.02,.020,.010),(0,D+.006,z),mt,b=.002) for z in(z0+.016,H-.016)]
        for zz in(1.62,.26): [(m.box((.17,.020,.006),(0,D+.020,zz+k*.034),mt,(-.55,0,0),b=.002),m.box((.17,.003,.012),(0,D+.0175,zz+k*.034-.010),'black',b=0)) for k in range(5)]
        m.box((.036,.006,.15),(W/2-.075,D+.019,1.02),'steel',b=.003); m.box((.020,.004,.09),(W/2-.075,D+.0225,1.03),'black',b=0); m.tube([(W/2-.075,D+.022,1.07),(W/2-.075,D+.036,1.06),(W/2-.075,D+.036,1.01),(W/2-.075,D+.022,1.00)],.005,'steel',8); [m.cyl(.008,.075,(-W/2+.010,D+.016,z),mat=mt,seg=10) for z in(.42,1.02,1.60)]
    return m
DEF('zinccrush','@worn',1,c='8f9290',T='E06_Galvanized',chip='55493b',wear=.45,rust=.5,rough=.30,met=.9)
DEF('lockerold','@worn',1,c='5d5b4d',T='E02_OliveLocker',chip='8a7c66',wear=.62,rust=.45,rough=.38,grime=.9)
@prop(1)
def LockerLeafHung(v):
    """the door that came off: buckled leaf .40 x 1.72, one torn hinge still on its bottom pin. origin at that pin (bottom +X corner), faces +Y"""
    m=MB(2750); W,H=.40,1.72; mt='lockerold'; f=lambda u,q:(-W+u*W,.012*math.sin(q*pi)*1.6+.018*(u-.5)*(q-.4)*2-.014*max(0,1-math.hypot((u-.5)/.4,(q-.55)/.2)**2),q*H)
    m.grid(lambda u,q:f(1-u,q),24,80,mt,uv=lambda u,q,p:(p[0],p[2])); m.grid(lambda u,q:(lambda p:(p[0],p[1]-.016,p[2]))(f(u,q)),24,80,mt,uv=lambda u,q,p:(p[0],p[2])); [m.grid((lambda a,q,x=x,s=s:(lambda p:(p[0],p[1]-.016*(a if s>0 else 1-a),p[2]))(f(x,q))),1,80,mt) for x,s in((0.,-1),(1.,1))]; [m.grid((lambda u,a,z=z,s=s:(lambda p:(p[0],p[1]-.016*(a if s<0 else 1-a),p[2]))(f(u,z))),24,1,mt) for z,s in((0.,-1),(1.,1))]
    for zz in(1.42,.16): [(m.box((.17,.022,.006),(-W/2,.022+.012*(zz>1),zz+k*.034),mt,(-.55,0,0),b=.002)) for k in range(5 if zz>1 else 1)]
    m.box((.036,.008,.15),(-W+.07,.030,.86),'steel',b=.003); m.box((.02,.004,.09),(-W+.07,.035,.87),'black',b=0); m.box((.05,.004,.07),(.012,.0,.10),'steel',(0,.25,.5),b=.001); m.tube([(.03,.01,.06),(.035,.012,.14)],.007,'steel',8); return m
@prop(1)
def SplinterEdge(v):   # torn board edge: lifted veneer and pale raw wood, .45 long along X, hangs from z=0
    m=MB(2760); r=random.Random(4)
    for i in range(34): x=r.uniform(-.21,.21); l=r.uniform(.03,.15)*(1-abs(x)/.3); w=r.uniform(.006,.022); m.box((w,.004,l),(x,.004+r.uniform(0,.012),-l/2),r.choice(('newwood','planks','cardwood')),(r.uniform(-.25,.05),r.uniform(-.12,.12),0),b=.001)
    return m

def SackGrain(v):
    """hessian sack ~.9 m. v0 open, rolled mouth. v1 open leaning, stitched seam. v2 slumped, tied. Slack folds, belly over the base, creased corners"""
    m=MB(2030+v); H=[.74,.80,.80][v]; A,B=[(.31,.26),(.30,.23),(.30,.22)][v]; sd=v*7.3
    pr=[(.02,.0),(.72,.0),(.96,.035),(1.07,.14),(1.10,.28),(1.05,.45),(.98,.62),(.90,.76),(.80,.86),(.84,.93),(.93,.97),(.96,1.01),(.90,1.05),(.80,1.03),(.74,.97),(.70,.86)] if v<2 else [(.02,0),(.72,0),(.97,.035),(1.08,.14),(1.11,.30),(1.02,.50),(.88,.66),(.64,.80),(.36,.90),(.15,.955),(.12,.98),(.22,1.03),(.34,1.09),(.30,1.11),(.02,1.06)]
    def f(u,q):
        a=2*pi*u; t=q*(len(pr)-1); i=min(int(t),len(pr)-2); g=t-i; g=g*g*(3-2*g)*.5+g*.5; r=pr[i][0]*(1-g)+pr[i+1][0]*g; z=pr[i][1]*(1-g)+pr[i+1][1]*g; c,s=math.cos(a),math.sin(a); n=_mn.noise
        k=(abs(c)**2.8+abs(s)**2.8)**(-1/2.8); up=min(1,max(0,(z-.30)*1.8)); lo=max(0,1-z*3.2)
        rd=lambda x:1-abs(n(x))*2.4
        fo=.055*up*rd(Vector((c*3.2+sd,s*3.2,z*.7)))+.040*rd(Vector((c*1.9+z*2.2,s*1.9+sd,z*2.6)))+.030*lo*rd(Vector((c*4.5,s*4.5+sd,z*7)))+.018*n(Vector((c*7,s*7+sd,z*9)))+.07*n(Vector((c*1.2+sd,s*1.2,z*1.6)))
        lean=0. if v==0 else -.13*z*z
        return (A*k*r*(1+fo)*c+.03*z*math.sin(sd),B*k*r*(1+fo)*s+lean,H*z+(.022*math.sin(3*a+sd)+.016*n(Vector((c*4,s*4,sd))))*up+.012*n(Vector((c*5,s*5,z*8)))*min(1,z*8))
    m.grid(f,150,96,'burlap',uv=lambda u,q,p:(u*3.6,q*3.2))
    if v<2: m.grid(lambda u,q:(A*.80*q*math.cos(2*pi*u),B*.80*q*math.sin(2*pi*u)+(0 if v==0 else -.10),H*(.88+.07*(1-q*q))+.012*_mn.noise(Vector((q*9*math.cos(u*6.28),q*9*math.sin(u*6.28),1)))),48,18,'grain',uv=lambda u,q,p:(p[0]*3,p[1]*3))
    else: [m.tube([(A*.135*math.cos(t),B*.17*math.sin(t)-.125,H*(.965+.008*j)+.004*math.sin(3*t)) for t in np.linspace(0,2*pi,25)[:-1]],.0045,'strawtick',6,1,True) for j in range(3)]
    return m
REG['SackGrain']=(SackGrain,)+tuple(REG['SackGrain'][1:]) if isinstance(REG['SackGrain'],tuple) else SackGrain
