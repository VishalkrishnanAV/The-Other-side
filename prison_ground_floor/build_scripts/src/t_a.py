import sys; from tl import *
def photo(name,fn,star,n,px,hf,rf,detail=.05,wetf=None,metalf=None,post=None,aok=1.):
    c=user(fn,star,n,detail); L=c.mean(-1); h=hf(c,L); 
    if post: c=post(c,L,h)
    save(name,c,h,np.clip(rf(c,L,h),.02,1),px,wet=None if not wetf else wetf(c,L),metal=None if not metalf else metalf(c,L),aok=aok)
def concrete():
    n=4096; px=2./n
    def hf(c,L): 
        d=L-blur(L,60); m=L-blur(L,10)
        return -.007*np.clip(-d-.05,0,.25)*4+.0022*m*2+.0006*noise(n,1.9,3,seed=1)
    def wet(c,L):
        r=(c[...,0]-c[...,2]); return ss(.10,.2,blur(r,8)+.35*np.clip(.36-blur(L,8),0,.3))
    photo('ConcreteFloor','f673d7bd-Gemini_Generated_Image__9_.png',(905,901,30),n,px,hf,lambda c,L,h:.92-.45*wet(c,L)-.08*np.clip(L-.5,0,.3),wetf=wet)
def rust():
    n=4096; px=1./n
    pa=lambda c:ss(.0,.10,blur(c[...,2]-c[...,0]*.72,1.5))  # paint (grey or red) versus rust
    def red(c): return ss(.09,.16,blur(c[...,0]-c[...,1],3))*ss(-.045,.02,blur(c[...,2]-c[...,1],3))
    def hf(c,L): p=np.maximum(pa(c),red(c)); return .0006*blur(p,1.5)+.0011*(L-blur(L,9))+.0009*(L-blur(L,40))+.0001*noise(n,.9,80,seed=2)
    photo('RustedPaint','d8daf93b-Gemini_Generated_Image__8_.png',(905,901,30),n,px,hf,lambda c,L,h:.86-.34*np.maximum(pa(c),red(c)),metalf=lambda c,L:np.zeros_like(L))
def wood():
    n=4096; px=1.2/n
    hf=lambda c,L:-.004*np.clip(-(L-blur(L,30))-.05,0,.3)*2.5+.0014*(L-blur(L,8))
    photo('WeatheredPlanks','cac8ad07-Gemini_Generated_Image__7_.png',(903,901,30),n,px,hf,lambda c,L,h:.9-.25*np.clip(.33-blur(L,14),0,.2)*4,
      post=lambda c,L,h:c*.82)
def block():
    n=4096; px=2.4/n
    def hf(c,L):
        g=ss(.02,.07,blur(c[...,1]-c[...,2]-.0*L,2))*ss(-.03,.0,blur(c[...,1]-c[...,0],2)); pale=ss(.5,.62,blur(L,2)); p=np.maximum(g,pale)
        return .0028*blur(p,2)-.009*np.clip(-(L-blur(L,50))-.04,0,.3)+.002*(L-blur(L,8))
    wet=lambda c,L:ss(.36,.22,blur(L,20))
    photo('PaintedBlock','670323db-Gemini_Generated_Image__10_.png',(897,905,30),n,px,hf,lambda c,L,h:.88-.35*wet(c,L),wetf=wet)
def ceiling():
    n=4096;px=4./n
    conc=np.tile(user('f673d7bd-Gemini_Generated_Image__9_.png',(905,901,30),2048,.05),(2,2,1)); lum=conc.mean(-1); lum-=blur(lum,40)
    f=noise(n,2.4,2,seed=301)*.85+.28*noise(n,2.,12,seed=302)+.05*noise(n,1.5,60,seed=303)
    lo=ss(.8,.83,f); fl=ss(.25,.29,f+.1*noise(n,1.8,24,seed=304))*(1-lo)
    c=lerp(full(n,'a59c88'),col('857b67'),ss(-1,1.3,noise(n,1.6,2,seed=305))); c=lerp(c,col('9a8f79'),fl); c=lerp(c,conc*np.array([.9,.82,.72],np.float32),lo)
    ring=0*f
    for s in range(3):
        g=noise(n,2.6,2,seed=310+s); ring=np.maximum(ring,np.exp(-((g-1.0)/.06)**2)*.9); c=lerp(c,c*np.array([.78,.66,.5],np.float32),ss(.85,1.1,g)*.7)
    c=lerp(c,col('5d4327'),ring*.55); m=ss(1.,2.2,noise(n,1.3,10,seed=320)+.5*noise(n,2.4,2,seed=321)); c=lerp(c,col('25251d'),m*.7)
    cr=np.exp(-(noise(n,1.9,3,seed=322)/.005)**2)*ss(-.2,.8,noise(n,1.6,3,seed=323)); c*=(1-.6*cr)[...,None]
    h=(1-lo)*.0+lo*(-.009+.008*lum)-fl*.0005+.0012*noise(n,1.9,2,seed=324)-cr*.0015+.0001*noise(n,.9,90,seed=325)
    e=np.clip(blur(1-lo,5)-(1-lo),-1,1); h+=np.clip(-e,0,1)*(1-lo)*.002
    wet=ss(.9,1.4,noise(n,2.6,2,seed=310)); c*=(.5+.5*ao(h,px))[...,None]
    save('CeilingPlaster',np.clip(c,0,1),h,np.clip(.92-.4*wet,0,1),px,wet=wet)
def mudsnow():
    n=4096;px=4./n
    h=.022*noise(n,2.2,3,seed=401)+.004*noise(n,1.6,24,seed=402)+.0009*noise(n,.8,200,seed=403)
    d=ss(.9,2.,-noise(n,1.8,5,seed=404)); c=full(n,'d9dee4')*(1+.02*noise(n,1.4,6,seed=405))[...,None]; c=lerp(c,col('a9a8a4'),d*.22)
    spk=ss(2.4,3.2,noise(n,.6,220,seed=406)); c=lerp(c,col('4a4238'),spk*.3)
    save('Snow',np.clip(c,0,1),h,np.clip(.72+.1*noise(n,1,40,seed=407)-.1*d,.3,1),px)
def ground():
    n=4096;px=4./n
    tr=noise(n,1.8,3,seed=421); h=.012*tr+.006*noise(n,1.4,20,seed=422)
    st=noise(n,1.,60,hi=420,seed=423); peb=ss(.7,1.5,st); h+=peb*.006+.0008*noise(n,.8,250,seed=424)
    c=lerp(full(n,'4c443a'),col('6a6053'),ss(-1,1.5,noise(n,1.4,5,seed=425))); c=lerp(c,col('86807a'),peb*.7)
    wet=ss(.5,1.1,-tr); c*=(1-.45*wet)[...,None]; sn=ss(.5,.95,noise(n,1.9,3,seed=426)+.35*st*.4+.35*tr); c=lerp(c,col('d3d8de'),sn*.93); h+=sn*.008
    save('YardMud',np.clip(c,0,1),h,np.clip(.93-.75*wet*(1-sn),.08,1),px,wet=wet*(1-sn))
J=dict(concrete=concrete,rust=rust,wood=wood,block=block,ceiling=ceiling,snow=mudsnow,ground=ground)
if __name__=='__main__':
    for k in sys.argv[1:]: J[k]()
