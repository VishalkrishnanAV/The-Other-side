import numpy as np, cv2, os, scipy.fft as F
OUT='/home/user/w/out/textures/'; UP='/mnt/user-data/uploads/'
cv2.setNumThreads(2)
def noise(n,beta=1.6,lo=1,hi=None,seed=0,ax=1.,ay=1.):
    """tileable spectral noise, normalised to mean 0, std 1. ax>1 => stretched along x."""
    r=np.random.default_rng(seed)
    w=F.rfft2(r.standard_normal((n,n),dtype=np.float32),workers=2)
    fy=np.fft.fftfreq(n,1/n).astype(np.float32)[:,None]*ay; fx=np.arange(n//2+1,dtype=np.float32)[None]*ax
    k=np.sqrt(fx*fx+fy*fy); k[0,0]=1
    a=k**(-beta); a[k<lo]=0
    if hi: a*=np.exp(-(k/hi)**2)
    a[0,0]=0
    o=F.irfft2(w*a,s=(n,n),workers=2).astype(np.float32); return (o-o.mean())/o.std()
def ss(a,b,x):
    t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def blur(x,s):
    if s>12:  # wide blur at reduced size
        f=max(1,int(s//6)); n=x.shape[0]//f
        y=cv2.resize(x,(n,n),interpolation=cv2.INTER_AREA); y=blur(y,s/f)
        return cv2.resize(y,(x.shape[1],x.shape[0]),interpolation=cv2.INTER_CUBIC)
    p=int(s*3)+1; y=cv2.copyMakeBorder(x,p,p,p,p,cv2.BORDER_WRAP); return cv2.GaussianBlur(y,(0,0),s)[p:-p,p:-p]
def lerp(a,b,m):
    if a.ndim==3 or (hasattr(b,'ndim') and b.ndim in(1,3)): m=m[...,None]
    return a+(b-a)*m
def col(h):  # srgb hex -> srgb float
    return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def full(n,c): return np.broadcast_to(col(c),(n,n,3)).copy()
def normal(h,px):  # h metres, px metres per pixel ; OpenGL (+Y up)
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px)
    l=1/np.sqrt(gx*gx+gy*gy+1); return np.stack([-gx*l,gy*l,l],-1)
def ao(h,px,k=1.):
    o=np.ones_like(h)
    for r in(3,8,22): o-=np.clip((blur(h,r)-h)/(r*px)*.55*k,0,.4)
    return np.clip(o,.12,1)
def save(name,rgb,h,rough,px,wet=None,metal=None,aok=1.,nstr=1.,hrange=None):
    """rgb sRGB 0..1 ; h metres"""
    n=rgb.shape[0]; J=[cv2.IMWRITE_JPEG_QUALITY,93]; JN=[cv2.IMWRITE_JPEG_QUALITY,96,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]
    u=lambda x:np.clip(x*255+.5,0,255).astype(np.uint8)
    cv2.imwrite(f'{OUT}T_{name}_BaseColor.jpg',u(rgb[...,::-1]),J)
    cv2.imwrite(f'{OUT}T_{name}_Normal.jpg',u(normal(h*nstr,px)[...,::-1]*.5+.5),JN)
    cv2.imwrite(f'{OUT}T_{name}_Roughness.jpg',u(rough),J)
    cv2.imwrite(f'{OUT}T_{name}_AO.jpg',u(ao(h,px,aok)),J)
    lo,hi=(h.min(),h.max()) if hrange is None else hrange
    hh=np.clip((h-lo)/(hi-lo),0,1); hh=cv2.resize(hh,(min(n,2048),)*2,interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{OUT}T_{name}_Height.png',(hh*65535).astype(np.uint16))
    if wet is not None: cv2.imwrite(f'{OUT}T_{name}_Wetness.jpg',u(wet),J)
    if metal is not None: cv2.imwrite(f'{OUT}T_{name}_Metallic.jpg',u(metal),J)
    print(name,'height range mm',round(lo*1000,2),round(hi*1000,2),flush=True)
def user(fn,star,n,detail=.05,seed=5):
    """load a supplied texture, remove watermark, close seams, upscale with added micro detail"""
    im=cv2.imread(UP+fn)
    x,y,r=star; m=np.zeros(im.shape[:2],np.uint8); 
    # clone-patch the watermark from a clean neighbouring area
    for dx,dy in((-2.6*r,0),):
        sx,sy=int(x+dx),int(y+dy); src=im[sy-r:sy+r,sx-r:sx+r].copy()
        im=cv2.seamlessClone(src,im,np.full(src.shape[:2],255,np.uint8),(x,y),cv2.NORMAL_CLONE)
    f=im[...,::-1].astype(np.float32)/255
    N=f.shape[0]
    # seam repair: only the border strip is corrected with a smooth offset, so features stay crisp
    for ax in(0,1):
        g=np.moveaxis(f,ax,0); d=(g[0]-g[-1]); d=cv2.GaussianBlur(d,(1,31),0); w=np.exp(-np.arange(N)/10.)[:,None,None]
        g-=d*.5*w; g+=d*.5*w[::-1]; f=np.moveaxis(g,0,ax)
    f=np.clip(f,0,1); low=np.stack([blur(f[...,c],140) for c in range(3)],-1); f=np.clip(f*(1-.6*(1-low.mean((0,1))/low)),0,1)
    p=16; q=cv2.copyMakeBorder(f,p,p,p,p,cv2.BORDER_WRAP); k=n//N
    q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4)[p*k:-p*k,p*k:-p*k]
    if detail:
        g=q.mean(-1); loc=np.sqrt(blur((g-blur(g,6))**2,24)); loc=loc/loc.mean()
        q=q*(1+detail*np.clip(loc,.4,1.8)*noise(n,.55,n/16,seed=seed))[...,None]
    return np.clip(q,0,1).astype(np.float32)
