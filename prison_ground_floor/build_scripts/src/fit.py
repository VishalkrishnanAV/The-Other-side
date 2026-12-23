"""camera and room size from one atlas picture. origin = far-left floor corner, X right, Y away from the viewer (room is y<0), Z up. pixels in 1672x941"""
import numpy as np, json, os
from scipy.optimize import least_squares
def cammat(yaw,pitch):
    cy,sy,cp,sp=np.cos(yaw),np.sin(yaw),np.cos(pitch),np.sin(pitch); fw=np.array([-sy*cp,cy*cp,sp]); rt=np.array([cy,sy,0]); up=np.cross(rt,fw); return rt,up,fw   # yaw>0 looks left
def proj(p,P):
    rt,up,fw=cammat(p['yaw'],p['pitch']); d=np.asarray(P,float)-[p['cx'],p['cy'],p['cz']]; z=max(d@fw,.05); return np.array([836+p['f']*(d@rt)/z,470.5-p['f']*(d@up)/z])
def fit(obs,init={},fix={},fov=70,wf=.02):
    """obs: (px,py,X,Y,Z) each coord a number, a name such as 'W' 'H', or '?' for a free value"""
    p0=dict(cx=2.,cy=-5.,cz=1.4,yaw=0.,pitch=0.,f=836/np.tan(np.radians(fov/2)),W=4.5,H=2.8); p0.update(init); p0.update(fix); f0=p0['f']; k=[q for q in p0 if q not in fix]; fr=[]
    for i,o in enumerate(obs):
        for j in(2,3,4):
            if o[j]=='?': fr.append((i,j))
            elif isinstance(o[j],str) and o[j].lstrip('-') not in p0: p0[o[j].lstrip('-')]=2.; k.append(o[j].lstrip('-'))
    p0.update(fix); x0=np.array([p0[q] for q in k]+[{2:2.,3:-2.,4:1.}[j] for i,j in fr])
    def un(x): p=dict(p0); p.update(zip(k,x)); return p,{a:b for a,b in zip(fr,x[len(k):])}
    def res(x):
        p,q=un(x); r=[]
        for i,o in enumerate(obs):
            P=[q[(i,j)] if o[j]=='?' else ((-1 if o[j][0]=='-' else 1)*p[o[j].lstrip('-')] if isinstance(o[j],str) else o[j]) for j in(2,3,4)]; r+=list((proj(p,P)-o[:2]))
        r+=[(p['f']-f0)*wf*3,(p['pitch'])*8]; return np.array(r,float)
    s=least_squares(res,x0,loss='soft_l1',f_scale=6,max_nfev=3000); p,q=un(s.x); p={a:float(b) for a,b in p.items()}; p['rms']=float(np.sqrt(np.mean(res(s.x)**2))); return p
def back(p,px,py,ax,val):
    """where the ray through a pixel meets the plane X/Y/Z = val"""
    rt,up,fw=cammat(p['yaw'],p['pitch']); d=fw*p['f']+rt*(px-836)-up*(py-470.5); o=np.array([p['cx'],p['cy'],p['cz']]); i='XYZ'.index(ax); t=(val-o[i])/d[i]; return [round(float(v),2) for v in o+d*t]
def show(n,p): print(n,{a:round(b,3) for a,b in p.items()},'fov',round(2*np.degrees(np.arctan(836/p['f'])),1))

def fitauto(obs,init={},fix={},fov=62):
    """normal lens first; if that puts the camera more than 9 m back, a wider one, so rooms stay a believable depth"""
    o=[(x*1.747,y*1.747,*r) for x,y,*r in obs]; p=fit(o,init,fix,fov)
    for fv in(70,78):
        if -p['cy']>8.6: p=fit(o,init,fix,fv,wf=.05)
    return p
