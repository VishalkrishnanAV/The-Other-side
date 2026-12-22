import sys; from tl import *
def bricks(n,px,seed):
    r=np.random.default_rng(seed); y,x=np.mgrid[0:n,0:n].astype(np.float32); X=x*px; Y=(n-1-y)*px
    wob=.0025; X=X+wob*noise(n,1.6,4,seed=seed+1); Y=Y+wob*noise(n,1.6,4,seed=seed+2)
    ch=4./53; row=np.floor(Y/ch).astype(int); off=(row%2)*.125; bw=.25; c=np.floor((X+off)/bw).astype(int)%16
    fx=np.mod(X+off,bw); fy=np.mod(Y,ch); d=np.minimum(np.minimum(fx,bw-fx),np.minimum(fy,ch-fy))
    d=d+.0016*noise(n,1.1,30,seed=seed+3); b=ss(.0045,.0085,d)
    t=r.random((80,16)).astype(np.float32); t2=r.random((80,16)).astype(np.float32); ri=np.clip(row,0,79)
    v=t[ri,c]; w=t2[ri,c]
    cc=lerp(lerp(full(n,'80503f'),col('5e3b31'),v),col('97705f'),np.clip(w*1.4-.7,0,1))
    cc*= (1+.10*noise(n,1.0,8,seed=seed+4)+.05*noise(n,.4,200,seed=seed+5))[...,None]
    mort=lerp(full(n,'8a8073'),col('5f574d'),ss(-1,1.5,noise(n,1.3,6,seed=seed+6)))
    spall=ss(1.1,1.6,noise(n,1.4,20,seed=seed+7))*b
    rgb=lerp(mort,cc,b); h=b*.006+(v-.5)*.004*b-spall*.005+.0005*noise(n,.9,40,seed=seed+8)
    white=ss(.4,2.,noise(n,1.5,6,seed=seed+9)); rgb=lerp(rgb,col('b9b0a2'),white*.7)
    return np.clip(rgb,0,1),h
def make(name,seed,dado,upper,loss=.9,brick=1.7,paint=.65,damp=.5,dirt=1.,n=4096,line=1.42):
    px=4./n; y=(n-1-np.arange(n,dtype=np.float32))[:,None]*px; z=np.repeat(y,n,1)
    conc=user('f673d7bd-Gemini_Generated_Image__9_.png',(905,901,30),n//2,.05); conc=np.tile(conc,(2,2,1))
    lum=conc.mean(-1); lum=(lum-blur(lum,40)); 
    br,hb=bricks(n,px,seed+100)
    # nested loss masks : same field, deeper threshold
    f=noise(n,2.5,3,seed=seed)*.86+.24*noise(n,2.1,14,seed=seed+1)+.05*noise(n,1.6,70,seed=seed+2)
    low=np.exp(-z/.45)*.55*damp; f=f+low
    pl=ss(loss,loss+.03,f); bk=ss(brick,brick+.035,f+.14*noise(n,1.9,14,seed=seed+3))*pl
    dp=blur(pl,30)
    fp=noise(n,2.2,7,seed=seed+4)*.75+.42*noise(n,2.0,30,seed=seed+5)+.07*noise(n,1.5,120,seed=seed+15)+.9*dp+low*.8
    pt=1-ss(paint,paint+.05,fp); pt*=(1-pl)
    coat=1-ss(paint-.42,paint-.36,fp+.05*noise(n,1.6,60,seed=seed+6)); coat*=(1-pl)   # older top coat
    lineN=line+.004*noise(n,1.8,2,seed=seed+7)+.0012*noise(n,1.,40,seed=seed+17)
    lowr=1-ss(-.0015,.0015,z-lineN)
    # colours
    plaster=lerp(full(n,'b3a78f'),col('8d8371'),ss(-1.2,1.6,noise(n,1.5,3,seed=seed+8)))
    plaster*=(1+.35*lum+.03*noise(n,.7,100,seed=seed+9))[...,None]
    up=lerp(full(n,upper[0]),col(upper[1]),ss(-1,1.4,noise(n,1.6,2,seed=seed+10)))
    dn=lerp(full(n,dado[0]),col(dado[1]),ss(-1,1.4,noise(n,1.5,3,seed=seed+11)))
    old=lerp(full(n,upper[1]),col(dado[2]),lowr)
    paintc=lerp(up,dn,lowr); paintc=lerp(old,paintc,coat); paintc*=(1+.022*noise(n,.8,60,seed=seed+12))[...,None]
    rgb=lerp(plaster,paintc,pt); render=conc*np.array([1.06,.98,.88],np.float32)*.92
    rgb=lerp(rgb,render,pl); rgb=lerp(rgb,br,bk)
    # heights (metres)
    curlE=blur(pt,3.)-pt; edge=np.clip(blur(1-pt,5.)*2,0,1)*pt
    curl=edge*np.clip(noise(n,1.3,12,seed=seed+13),0,2)*.0011
    crack=np.exp(-(noise(n,1.9,3,seed=seed+14)/.006)**2)*ss(-.1,.8,noise(n,1.6,3,seed=seed+15))
    crack2=np.exp(-(noise(n,1.7,6,seed=seed+16)/.005)**2)*ss(.3,1.1,noise(n,1.6,3,seed=seed+18)); crack=np.maximum(crack,crack2*.8)
    base=.0011*noise(n,1.9,2,seed=seed+19)+.00012*noise(n,.9,100,seed=seed+20)
    h=base+pt*.0004+coat*.0003*pt+curl-crack*.0018*(1-pl)
    hr=-.007+.004*lum*2+.0011*noise(n,1.1,30,seed=seed+21); h=h*(1-pl)+hr*pl; h=h*(1-bk)+(hb-.021)*bk
    rgb*=(1-.62*crack*(1-pl))[...,None]
    # damp streaks running from the ceiling and around losses
    sx=noise(n,1.2,6,hi=700,seed=seed+22,ay=14.)   # vertically stretched
    st=ss(.7,2.3,sx+.4*noise(n,1.5,2,seed=seed+23))*(.35+.65*ss(.2,3.2,z)); st*=damp*1.5; st=np.clip(st,0,1)
    seep=ss(.2,1.8,noise(n,1.7,2,seed=seed+24)+.9*np.exp(-z/.35)*1.6-.35)*damp
    wet=np.clip(st*.85+seep*.75,0,1)
    rgb=lerp(rgb,rgb*np.array([.50,.44,.36],np.float32),np.clip(st*.95,0,1)); rgb=lerp(rgb,rgb*np.array([.66,.63,.55],np.float32),seep*.8)
    mould=ss(.9,2.2,noise(n,1.2,20,seed=seed+25)*.7+1.2*wet)*.55; rgb=lerp(rgb,col('2c2e22'),mould*.7)
    salt=ss(.8,2.0,noise(n,1.25,14,seed=seed+26)*.8+1.5*np.exp(-((z-.42)/.22)**2)-.15)*damp; rgb=lerp(rgb,col('cfcabd'),salt*.6); h+=salt*.0004
    grime=np.clip(.55*np.exp(-z/.16)+.28*np.exp(-np.abs(z-1.05)/.35)*ss(-.6,1.5,noise(n,1.4,4,seed=seed+27)),0,1)*dirt
    rgb=lerp(rgb,col('2f2a22'),grime*.72)
    rust=ss(1.75,2.6,noise(n,1.2,8,seed=seed+28,ay=5.)); rgb=lerp(rgb,col('6b3a1c'),rust*.45*damp)
    a=ao(h,px); rgb*=(.45+.55*a)[...,None]
    rough=.86+.04*noise(n,.8,60,seed=seed+29)-.16*pt*lowr*coat; rough=np.maximum(rough,.0)+.06*pl; rough=lerp(rough,np.full_like(rough,.36),np.clip(wet*1.1,0,1)); rough=np.clip(rough+salt*.3,.28,.97)
    save(name,np.clip(rgb,0,1),h,rough,px,wet=wet,hrange=(-.030,.005))
V={ # dado colours: coat, faded, older coat
 'PlasterDado_A':dict(seed=11,dado=('6d7c6e','85917f','5d6f75'),upper=('b7a98a','9c927d'),loss=.95,brick=1.75,paint=.62,damp=.55),
 'PlasterDado_B':dict(seed=57,dado=('66776d','7f8c7d','50636a'),upper=('b09f7e','8f8672'),loss=.62,brick=1.25,paint=.38,damp=.8,dirt=1.15),
 'PlasterDado_C':dict(seed=91,dado=('6b7478','818883','53605c'),upper=('a9a291','8c8778'),loss=.85,brick=1.45,paint=.5,damp=.7),
 'PlasterDado_D':dict(seed=133,dado=('5f7a72','78908a','6d7c6e'),upper=('c2b799','aca288'),loss=1.45,brick=2.4,paint=1.15,damp=.32,dirt=.75)}
if __name__=='__main__':
    for k in sys.argv[1:]: make(k,**V[k])
