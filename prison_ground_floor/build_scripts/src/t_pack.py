"""Imports the TOS texture packs: DirectX normals are rebuilt from the 16-bit height as OpenGL, micro detail is added so walls hold up at 30 cm"""
import sys,glob,re; from tl import *
P='/home/user/qa/packs/'; TILE=dict(A=2,B=2,C=2,D=2,E=1,F=1,G=.5,H=2)
def up(a,n):   # wrap-safe cubic upscale
    p=8; k=n//a.shape[0]; q=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP); return cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)[p*k:-p*k,p*k:-p*k]
def load(f): 
    a=cv2.imread(f,-1); return a.astype(np.float32)/(65535 if a.dtype==np.uint16 else 255)
def enrich(f,n=2048):
    b=f[:-7]; nm=b.split('/')[-1]; c=nm[0]; i=int(nm[1:3]); px=TILE[c]/n; s=ord(c)*100+i
    bc=np.clip(up(load(f)[...,:3],n)[...,::-1],0,1); orm=np.clip(up(load(b+'_ORM.png')[...,:3],n)[...,::-1],0,1); h=blur((up(load(b+'_H16.png'),n)-.5)*.064,1.6)
    if c=='F': bc,orm,h=[np.ascontiguousarray(np.rot90(q)) for q in(bc,orm,h)]   # grain runs along U like every board UV in the build
    N=lambda be,lo,hi=None,ax=1.,ay=1.,k=0:noise(n,be,lo,hi,seed=s*20+k,ax=ax,ay=ay)
    fine=N(.6,120,900,k=1); mid=N(1.3,14,k=2); mul=np.zeros((n,n),np.float32); dh=np.zeros_like(mul); r=orm[...,1]; m=orm[...,2]; crack=0
    if c in 'AB':     # limewash and paint : brush drag, trowel chatter, pinholes, hairline cracks, rare flakes
        br=N(1.0,30,700,ay=9. if c=='B' else 1.,ax=1. if c=='B' else 6.,k=3); pin=ss(2.7,3.4,N(.35,160,700,k=4)); dh+=.00010*br+.00035*mid+.00007*fine-pin*.0006
        cr=np.exp(-(N(1.8,4,k=5)/.0055)**2)*ss(.55,1.5,N(1.5,2,k=6)); fl=ss(2.15,2.22,N(1.5,9,k=7)+.18*N(1.2,60,k=8)); e=np.clip(blur(fl,4)-fl,0,1)
        dh+=-cr*.0009-fl*.0007+e*.0005; mul+=.030*br+.028*mid+.018*fine-.40*cr-.30*pin; und=np.array([.70,.67,.60] if c=='B' else [.60,.57,.51],np.float32)
        bc=lerp(bc,np.broadcast_to(und,bc.shape)*(1+.08*fine[...,None]),fl*.8); gr=ss(.6,2.6,N(1.7,3,k=9)); mul-=.10*gr; r=r+.03*fine-.06*(c=='B')+.12*fl
    elif c=='C':
        pore=ss(2.1,2.8,N(.5,70,500,k=3)); dh+=.0007*mid+.00025*fine-pore*.0022; mul+=.05*mid+.05*fine-.38*pore+.05*N(1.7,2,k=5); cr=np.exp(-(N(1.8,3,k=6)/.005)**2)*ss(.9,1.8,N(1.5,2,k=7)); dh-=cr*.0015; mul-=.4*cr; r=r+.03*fine
    elif c=='D':
        if i<=4:
            pore=ss(2.2,2.9,N(.5,60,500,k=3)); agg=ss(1.6,2.1,N(.4,90,400,k=4)); cr=np.exp(-(N(1.85,2,k=5)/.0045)**2)*ss(.35,1.3,N(1.4,2,k=6)); dh+=.0006*mid+.0002*fine-pore*.0016-cr*.0024; mul+=.05*mid+.05*fine+.10*agg-.35*pore-.52*cr; bc=np.clip((bc-.5)*.86+.5,0,1)*1.18; r=r-.05*ss(.5,2,N(1.7,3,k=8))
        else: dh+=.00012*mid+.00003*fine; mul+=.02*mid; hair=np.exp(-(N(1.7,8,k=5)/.005)**2)*ss(1.,1.8,N(1.4,5,k=6)); mul-=.35*hair; r=r+.05*mid
    elif c=='E': dh+=.00006*N(1.1,20,k=3)+.00003*fine; sc=ss(2.2,3.,N(.7,60,900,ax=14.,k=4))*.6; ch=ss(2.3,2.38,N(1.35,12,k=7)+.2*N(1.1,80,k=8)); mul+=.03*mid+.02*fine-.12*sc; bc=lerp(bc,np.broadcast_to(np.array([.29,.17,.10],np.float32),bc.shape)*(1+.25*fine[...,None]),ch*(.9 if i<=4 else .4)); dh-=ch*.0003; r=r+.2*ch-.08*sc; m=m*(1-ch)
    elif c=='F': g=N(.8,40,900,ax=26.,k=3); g2=N(1.2,14,300,ax=18.,k=4); ck=ss(2.,2.7,g2); dh+=.00012*g+.0002*g2-ck*.0012; mul+=.055*g+.06*g2-.45*ck; r=r+.03*g
    elif c=='G': yy,xx=np.mgrid[0:n,0:n].astype(np.float32); k=2*np.pi*160/n; w=np.sin(xx*k)*np.sin(yy*k); wb=N(1.2,6,k=3); dh+=.00016*w*(1+.3*wb)+.00006*fine; mul+=.055*w+.05*mid+.05*fine
    elif c=='H': dh+=.0016*mid+.0007*fine; mul+=(.02 if i<=2 else .08)*fine+(.015 if i<=2 else .06)*mid
    rgb=np.clip(bc*(1+mul)[...,None],0,1); h=h+dh; h-=h.mean(); r=np.clip(r,.2,.98)
    save(nm,rgb,h,r,px,metal=m if m.max()>.05 else None)
if __name__=='__main__':
    F=[f for k in sys.argv[1:] for f in sorted(glob.glob(P+f'*/*/{k}*_BC.png')) if '/WallBays/' not in f]; [enrich(f) for f in F]
