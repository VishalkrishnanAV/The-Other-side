import sys; from tl import *
# 2K sets for props. px = metre size
def rustmix(n,s,amt,base,px,scr=1.,rough=(.45,.86),metal=.9,name=None,hs=1.,bump=.00012):
    f=noise(n,2.,3,seed=s)*.7+.4*noise(n,1.5,16,seed=s+1)+.12*noise(n,1.,80,seed=s+2)
    r=ss(amt,amt+.22,f); halo=ss(amt-.6,amt,f)
    c=lerp(full(n,base),col(base)*.72,ss(-1,1.5,noise(n,1.5,3,seed=s+3)))
    rc=lerp(full(n,'5e3320'),col('8a5128'),ss(-1,1.6,noise(n,1.2,12,seed=s+4))); rc=lerp(rc,col('2f1c14'),ss(.2,1.6,noise(n,1.4,8,seed=s+5)))
    c=lerp(c,col('6a4a30'),halo*.35); c=lerp(c,rc,r)
    sc=np.zeros((n,n),np.float32); g=np.random.default_rng(s)
    for i in range(int(120*scr)):
        x,y=g.random(2)*n; a=g.random()*6.28; l=g.random()*n*.12
        cv2.line(sc,(int(x),int(y)),(int(x+l*np.cos(a)),int(y+l*np.sin(a))),float(g.random()),1,cv2.LINE_AA)
    c=lerp(c,np.clip(col(base)*1.5,0,1),sc*(1-r)*.45)
    st=ss(.8,2.4,noise(n,1.2,6,hi=300,seed=s+6,ay=12.)); c=lerp(c,col('2b2119'),st*.45)
    h=bump*noise(n,1.7,3,seed=s+7)*3-r*.0004+r*.0003*noise(n,.9,60,seed=s+8)-sc*.00005
    save(name,np.clip(c,0,1),h*hs,np.clip(lerp(np.full_like(r,rough[0])+.05*noise(n,1.2,20,seed=s+9),np.full_like(r,rough[1]),r),.1,1),px,metal=(1-r)*metal)
def cellDoor():  # grey-green flaking paint over rust, photo based detail
    n=4096;px=2./n
    ph=np.tile(user('d8daf93b-Gemini_Generated_Image__8_.png',(905,901,30),2048,.05),(2,2,1)); L=ph.mean(-1); rustc=lerp(full(n,'4b2c1d'),col('74462a'),ss(.15,.45,L)); rustc*=(1+1.3*(L-blur(L,12)))[...,None]
    f=noise(n,2.3,3,seed=501)*.7+.4*noise(n,2.,20,seed=502)+.07*noise(n,1.5,90,seed=503); edge=0
    y=np.linspace(1,0,n,dtype=np.float32)[:,None]; r=ss(.42,.47,f); o=ss(.1,.15,f)*(1-r)
    p=lerp(full(n,'565d57'),col('6b716a'),ss(-1,1.3,noise(n,1.5,3,seed=504))); old=lerp(full(n,'6d6a5c'),col('7d4a42'),ss(.3,.5,noise(n,2.2,4,seed=505)))
    c=lerp(lerp(p,old,o),rustc,r); st=ss(.5,2.2,noise(n,1.2,8,hi=600,seed=506,ay=13.)); c=lerp(c,col('4f2f1b'),st*.6); g=ss(.4,2,noise(n,1.4,3,seed=507)); c=lerp(c,col('211b15'),g*.45)
    h=(1-r)*.0005+(1-r)*(1-o)*.0003+.0008*(L-blur(L,8))*r+.0006*noise(n,2.,2,seed=508); ed=np.clip(blur(r,4)*2,0,1)*(1-r); h+=ed*.0006*np.clip(noise(n,1.4,20,seed=509),0,2)
    c*=(.55+.45*ao(h,px,2.))[...,None]; save('CellDoorSteel',np.clip(c,0,1),h,np.clip(.58+.3*r+.1*g,.2,1),px,metal=np.zeros((n,n),np.float32))
def galv():
    n=2048; g=np.random.default_rng(6); pts=(g.random((900,2))*n).astype(np.float32); im=np.zeros((n,n),np.float32); val=g.random(900)
    from scipy.spatial import cKDTree
    P=np.vstack([pts+[i*n,j*n] for i in(-1,0,1) for j in(-1,0,1)]); yy,xx=np.mgrid[0:n,0:n]; w=6*noise(n,1.4,8,seed=61),6*noise(n,1.4,8,seed=62)
    _,ix=cKDTree(P).query(np.stack([xx+w[0],yy+w[1]],-1).reshape(-1,2),workers=2); v=val[ix%900].reshape(n,n).astype(np.float32)
    f=noise(n,1.9,3,seed=63)+.3*noise(n,1.2,30,seed=64); r=ss(.9,1.3,f); c=lerp(full(n,'7e8283'),col('a0a4a4'),v); c=lerp(c,col('b5b3aa'),ss(.0,.8,f)*.5); c=lerp(c,col('5c3820'),r)
    save('Galvanised',c,-.0003*r+.00004*v+.0003*noise(n,2.,2,seed=65),np.clip(.38+.15*v+.45*r+.2*ss(0,.8,f),0,1),.6/n,metal=1-ss(.2,.9,f)*.7)
def enamel(name,c1,s):
    n=2048; f=noise(n,2.2,4,seed=s)*.7+.35*noise(n,1.9,20,seed=s+1)+.05*noise(n,1.3,90,seed=s+2); ch=ss(1.05,1.08,f); ha=ss(.75,1.05,f)
    c=lerp(full(n,c1),col(c1)*.86,ss(-1,1,noise(n,1.4,4,seed=s+3))); c=lerp(c,col('8a5a30'),ha*.45); c=lerp(c,col('1e1613'),ch); c=lerp(c,col('6d4322'),ch*ss(-.3,.6,noise(n,1.1,40,seed=s+4)))
    d=ss(.3,2.2,noise(n,1.3,6,seed=s+5)); c=lerp(c,col('4e4431'),d*.4); save(name,c,-.0005*ch+.0001*noise(n,2,2,seed=s+6),np.clip(.16+.6*ch+.3*d,0,1),.4/n)
def cloth(name,c1,c2,s,thread,weave=1.,stain=.5,quilt=0,fuzz=1.):
    n=2048; N=thread; y,x=np.mgrid[0:n,0:n].astype(np.float32); wx=2.2*noise(n,1.4,6,seed=s),2.2*noise(n,1.4,6,seed=s+1); u=(x+wx[0])*N/n; v=(y+wx[1])*N/n
    a=np.abs(np.sin(np.pi*u)); b=np.abs(np.sin(np.pi*v)); chk=((np.floor(u)+np.floor(v))%2); t=np.where(chk>0,a*(.6+.4*b),b*(.6+.4*a)); irr=noise(n,.6,N/3,seed=s+2)
    c=lerp(full(n,c1),col(c2),np.clip(.5+.35*noise(n,1.4,4,seed=s+3)+.12*irr,0,1)); c*=(.55+.5*t)[...,None]
    q=ss(.2,1.9,noise(n,1.8,2,seed=s+4)); ring=np.exp(-((noise(n,2.4,2,seed=s+5)-.8)/.07)**2); c=lerp(c,col('2a2118'),(q*.55+ring*.4)*stain)
    h=t*.0005*weave*(1+.3*irr)+.0002*fuzz*noise(n,.8,200,seed=s+6)
    if quilt:
        Q=quilt; f1=np.abs(np.mod((x+y)*Q/n,1)-.5)*2; f2=np.abs(np.mod((x-y)*Q/n,1)-.5)*2; e=np.maximum(f1,f2); h+=.007*np.sqrt(np.clip(1-e**2,0,1)); 
        s1=(e>.965); c=lerp(c,np.clip(col(c1)*1.9,0,1),s1*(np.mod((x)*Q*9/n,1)>.4)*.6); h-=s1*.0008
        h+=.0018*noise(n,2.,6,seed=s+7); c*=(.6+.4*ss(1,.6,e))[...,None]
    save(name,np.clip(c,0,1),h,np.clip(.93-.12*q*stain,0,1),1./n)
def tile():
    n=4096;px=2.4/n; y,x=np.mgrid[0:n,0:n].astype(np.float32); T=n/16; X=x+1.5*noise(n,1.6,3,seed=701);Y=y+1.5*noise(n,1.6,3,seed=702)
    fx=np.mod(X,T);fy=np.mod(Y,T); d=np.minimum(np.minimum(fx,T-fx),np.minimum(fy,T-fy)); b=ss(4,8,d); g=np.random.default_rng(7); i=np.clip((Y//T).astype(int)%16,0,15); j=(X//T).astype(int)%16
    v=g.random((16,16)).astype(np.float32)[i,j]; miss=(v>.955).astype(np.float32)*b; f=noise(n,2.3,3,seed=703)+.2*noise(n,1.8,20,seed=704); chip=ss(1.35,1.38,f+.5*ss(24,0,d)-.3)*b
    c=lerp(full(n,'b9b8a8'),col('a2a590'),v); st=ss(.2,2.,noise(n,1.2,5,hi=500,seed=705,ay=8.)); c=lerp(c,col('6b5a38'),st*.55); lime=ss(.4,2,noise(n,1.5,4,seed=706)); c=lerp(c,col('8a8468'),lime*.5)
    cr=np.exp(-(noise(n,2.,3,seed=707)/.004)**2)*ss(0,.6,noise(n,1.7,3,seed=708)); c=lerp(c,col('2a251c'),cr*.8); body=lerp(full(n,'8a7a66'),col('6f6455'),ss(-1,1,noise(n,1,40,seed=709))); c=lerp(c,body,np.maximum(chip,miss)); gr=lerp(full(n,'4e4838'),col('2b271d'),ss(-1,1,noise(n,1.4,5,seed=710))); c=lerp(gr,c,b)
    m=ss(.8,2,noise(n,1.3,8,seed=711))*ss(40,0,d); c=lerp(c,col('1d1c15'),m*.8); h=b*.0016-chip*.002-miss*.006-cr*.0006+.0004*(v-.5)
    save('WallTile',c,h,np.clip(.2+.55*np.maximum(chip,miss)+.5*(1-b)+.3*st+.2*lime,0,1),px)
def roof():
    n=4096;px=3./n; y,x=np.mgrid[0:n,0:n].astype(np.float32); ph=np.tile(user('d8daf93b-Gemini_Generated_Image__8_.png',(905,901,30),2048,.05),(2,2,1)); L=ph.mean(-1); L-=blur(L,20)
    f=noise(n,1.9,3,seed=801,ay=2.)*.8+.35*noise(n,1.5,20,seed=802); r=ss(-.1,.5,f); c=lerp(full(n,'74726c'),col('8c8a83'),ss(-1,1,noise(n,1.3,4,seed=803,ay=6.))); rc=lerp(full(n,'5a3322'),col('7d4a2c'),ss(-1,1,noise(n,1.3,6,seed=804,ay=5.))); c=lerp(c,rc,r); c*=(1+1.1*L)[...,None]
    lap=np.mod(y/n*2,1); c*=(1-.5*np.exp(-lap/.01))[...,None]; h=.0006*L-r*.0002+.002*(lap>.0)*0
    save('CorrugatedRust',np.clip(c,0,1),h,np.clip(.6+.28*r,0,1),px,metal=(1-r)*.6)
def plain(name,c1,c2,s,rough,bump,px,beta=1.4,dirt=.4,dc='2a231a',lo=3,rv=.08,metal=None,hi=None):
    n=2048; a=noise(n,beta,lo,seed=s); c=lerp(full(n,c1),col(c2),ss(-1.3,1.5,a+.3*noise(n,.7,100,seed=s+1))); d=ss(.3,2.1,noise(n,1.5,3,seed=s+2)); c=lerp(c,col(dc),d*dirt)
    h=bump*(noise(n,1.3,10,seed=s+3)+.4*noise(n,.8,100,seed=s+4)); save(name,np.clip(c,0,1),h,np.clip(rough+rv*noise(n,1.3,8,seed=s+5)+.1*d,.03,1),px,metal=metal and np.full((n,n),metal,np.float32))
def straw():
    n=2048; g=np.random.default_rng(9); im=np.full((n,n,3),(52,68,84),np.uint8); hh=np.zeros((n,n),np.uint8)
    for i in range(9000):
        x,y=g.random(2)*n; a=g.normal(0,.9); l=g.uniform(80,420); w=int(g.uniform(2,7)); k=g.uniform(.55,1.15); c=(np.array([92,142,172])*k*np.array([1,g.uniform(.9,1.02),1])).clip(0,255); lev=int(40+200*i/9000)
        for ox in(-n,0,n):
            for oy in(-n,0,n):
                p=(int(x+ox),int(y+oy)); q=(int(x+ox+l*np.cos(a)),int(y+oy+l*np.sin(a)))
                if max(p[0],q[0])<0 or min(p[0],q[0])>n or max(p[1],q[1])<0 or min(p[1],q[1])>n: continue
                cv2.line(im,p,q,tuple(c*.55),w+2,cv2.LINE_AA); cv2.line(im,p,q,tuple(c),w,cv2.LINE_AA); cv2.line(hh,p,q,lev,w,cv2.LINE_AA)
    save('Straw',im[...,::-1].astype(np.float32)/255,blur(hh.astype(np.float32)/255,1.)*.012,np.full((n,n),.85,np.float32),.6/n)
def ice():
    n=2048; f=noise(n,1.7,3,seed=901); feather=np.zeros((n,n),np.uint8); g=np.random.default_rng(3)
    def br(x,y,a,l,d):
        if d==0 or l<6: return
        for k in range(8):
            x2,y2=x+l/8*np.cos(a),y+l/8*np.sin(a); cv2.line(feather,(int(x),int(y)),(int(x2),int(y2)),int(90+40*d),max(1,d-1),cv2.LINE_AA); x,y=x2,y2; a+=g.normal(0,.07)
            for s in(-1,1): br(x,y,a+s*1.0,l*.33*(1-k/9),d-1)
    for i in range(46): br(*(g.random(2)*n),g.random()*6.28,g.uniform(300,800),3)
    m=np.clip(feather.astype(np.float32)/255+.35*ss(-.5,1.5,f),0,1); save('FrostGlass',lerp(full(n,'8f9a9c'),col('e6edf0'),m),m*.0006,np.clip(.2+.6*m,0,1),.8/n)
def floorwood():
    n=2048; c=user('cac8ad07-Gemini_Generated_Image__7_.png',(903,901,30),n,.05); L=c.mean(-1); c=lerp(c*np.array([.62,.46,.32],np.float32)*1.15,col('1f1610'),ss(.4,2,noise(n,1.6,3,seed=71))*.5); w=ss(.2,1.6,noise(n,1.7,3,seed=72)); c=lerp(c,c*1.5,w*.5)
    save('VarnishedWood',np.clip(c,0,1),.0009*(L-blur(L,8)),np.clip(.42+.35*w,0,1),1.2/n)
J=dict(celldoor=cellDoor,galv=galv,tile=tile,roof=roof,straw=straw,ice=ice,vwood=floorwood,
 enamelW=lambda:enamel('EnamelWhite','c9c6b8',21),enamelB=lambda:enamel('EnamelBlue','35506e',31),
 iron=lambda:rustmix(2048,41,.25,'3a3633',.8/2048,name='RustedIron',rough=(.55,.9),metal=.7),
 steel=lambda:rustmix(2048,51,1.2,'6d6e6c',.8/2048,name='WornSteel',rough=(.36,.85),metal=1.,scr=4),
 soot=lambda:rustmix(2048,71,.75,'232120',.8/2048,name='CastIronSoot',rough=(.7,.9),metal=.3,bump=.0003),
 green=lambda:rustmix(2048,81,1.25,'4b5846',1./2048,name='PaintedGreenSteel',rough=(.5,.88),metal=0.,scr=3),
 pipe=lambda:rustmix(2048,86,.55,'7b7a70',.8/2048,name='PaintedPipe',rough=(.55,.88),metal=0.),
 brass=lambda:plain('AgedBrass','8d6f38','5d4a28',91,.42,.00008,.3/2048,metal=1.),
 burlap=lambda:cloth('Burlap','8a7452','6c5a3e',101,150,1.6,.7),
 quilt=lambda:cloth('QuiltedBlanket','35383d','25272b',111,420,.5,.45,quilt=8),
 mat=lambda:cloth('SleepingMat','6f6a58','4f4b3d',121,220,.8,.9),
 wool=lambda:cloth('GreyWool','5b5a52','44443d',131,330,.7,.5),
 cotton=lambda:cloth('PrisonCotton','6a6f72','4e5356',141,460,.35,.6),
 linen=lambda:cloth('StainedLinen','b5ae9b','988f79',151,420,.35,.8),
 rags=lambda:cloth('PipeRagWrap','7c7159','5a5140',161,190,1.6,.9),
 paper=lambda:plain('AgedPaper','cbbf9e','b3a27b',171,.88,.00006,.5/2048,dc='6e5230'),
 bake=lambda:plain('Bakelite','14110f','1f1a17',181,.28,.00002,.3/2048,dirt=.25,dc='4a4238'),
 rubber=lambda:plain('BlackRubber','1a1a19','2a2927',191,.8,.0001,.4/2048,dc='4d473d'),
 leather=lambda:plain('WornLeather','3f2a1c','2a1b12',196,.55,.0002,.4/2048),
 coal=lambda:plain('Coal','0e0e0f','222224',201,.5,.002,.6/2048,dirt=.2),
 porcelain=lambda:plain('StainedPorcelain','c4c0b0','a59c82',211,.22,.00004,.6/2048,dirt=.75,dc='4b3a1f'),
 canvas=lambda:cloth('OliveCanvas','4c4e36','393b28',221,300,.8,.5),
 card=lambda:plain('Cardboard','8a6f4c','745b3c',231,.9,.00015,.6/2048),
 redcloth=lambda:cloth('RedBanner','7c1b18','5e1512',241,520,.3,.35),
 extconc=None)
def ext():
    n=4096;px=4./n; c=np.tile(user('f673d7bd-Gemini_Generated_Image__9_.png',(905,901,30),2048,.05),(2,2,1)); L=c.mean(-1); d=L-blur(L,30); br=__import__('t_dado').bricks(n,px,900)
    f=noise(n,2.4,2,seed=251)*.85+.24*noise(n,2.,14,seed=252)+.05*noise(n,1.5,60,seed=253); b=ss(1.25,1.29,f)
    y=np.linspace(4,0,n,dtype=np.float32)[:,None]; bd=np.exp(-((np.mod(y+.01*noise(n,1.8,3,seed=254),1.)-.5)/.004)**2)
    c=lerp(c*np.array([.88,.87,.85],np.float32),col('5a564c'),ss(.3,2.3,noise(n,1.2,5,hi=500,seed=255,ay=12.))*.75); c=lerp(c,col('3a4030'),ss(.9,2.2,noise(n,1.4,8,seed=256)+.7*np.exp(-y/.5))*.5); c*=(1-.35*bd)[...,None]
    h=.006*d+.0015*noise(n,1.9,2,seed=257)-.003*bd; c=lerp(c,br[0],b); h=h*(1-b)+(br[1]-.03)*b; c*=(.5+.5*ao(h,px))[...,None]
    save('ExteriorConcrete',np.clip(c,0,1),h,np.clip(.93-.1*ss(.3,2,noise(n,1.2,5,seed=255,ay=12.)),0,1),px)
J['extconc']=ext
if __name__=='__main__':
    for k in sys.argv[1:]: J[k]()
