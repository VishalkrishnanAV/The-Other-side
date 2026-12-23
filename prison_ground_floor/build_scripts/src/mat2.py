# Atlas pass materials. Three procedural-over-photo shaders: '@peel' walls, '@floor' floors, '@worn' props. Colours are sRGB hex, matched to the atlas pictures.
from lib import *
import lib
SAT=.62
def hx(h): 
    f=lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
    v=[f(int(h[i:i+2],16)/255) for i in(0,2,4)]; g=.2126*v[0]+.7152*v[1]+.0722*v[2]; return tuple(g+(q-g)*SAT for q in v)+(1,)
class NG:
    def __init__(s,m): m.use_nodes=True; s.nt=m.node_tree; s.nt.nodes.clear(); s.x=-1800; s.y=0; s.out=s.n('ShaderNodeOutputMaterial'); s.b=s.n('ShaderNodeBsdfPrincipled'); s.l(s.b.outputs[0],s.out.inputs[0]); s.geo=s.n('ShaderNodeNewGeometry'); s.pos=s.geo.outputs['Position']
    def n(s,t,**k):
        q=s.nt.nodes.new(t); s.x+=40; s.y=(s.y-180)%1600; q.location=(s.x,s.y)
        for a,v in k.items(): setattr(q,a,v)
        return q
    def l(s,a,b): s.nt.links.new(a,b)
    def set(s,i,v): s.l(v,i) if hasattr(v,'node') else setattr(i,'default_value',v)
    def m(s,op,a,b=None,cl=False,c=None):
        q=s.n('ShaderNodeMath',operation=op,use_clamp=cl); s.set(q.inputs[0],a); b is not None and s.set(q.inputs[1],b); c is not None and s.set(q.inputs[2],c); return q.outputs[0]
    def mix(s,f,a,b,mode='MIX'): q=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); s.set(q.inputs[0],f); s.set(q.inputs[6],a); s.set(q.inputs[7],b); return q.outputs[2]
    def lerp(s,f,a,b): q=s.n('ShaderNodeMix'); s.set(q.inputs[0],f); s.set(q.inputs[2],a); s.set(q.inputs[3],b); return q.outputs[0]
    def noise(s,sc,d=4,v=None,r=.55,dist=0.): q=s.n('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=d; q.inputs['Roughness'].default_value=r; q.inputs['Distortion'].default_value=dist; s.l(v or s.pos,q.inputs['Vector']); return q.outputs[0]
    def sm(s,v,a,b): q=s.n('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); s.set(q.inputs[0],v); q.inputs[1].default_value=a; q.inputs[2].default_value=b; return q.outputs[0]
    def scale(s,v,k): q=s.n('ShaderNodeMapping'); s.l(v,q.inputs[0]); q.inputs['Scale'].default_value=k; return q.outputs[0]
    def tex(s,f,nc,v,ext=None): 
        q=s.n('ShaderNodeTexImage'); q.image=img(TEX+f,nc); s.l(v,q.inputs[0]); return q.outputs[0]
    def bw(s,c): q=s.n('ShaderNodeRGBToBW'); s.l(c,q.inputs[0]); return q.outputs[0]
    def tone(s,T,col,uv,amt=.8):   # keep only the light and dark of a photo texture, take the hue from the atlas
        g=s.bw(s.tex(f'T_{T}_BaseColor.jpg',0,uv)); g=s.m('MULTIPLY',g,1/MEAN(T)); g=s.lerp(amt,1.,g); q=s.n('ShaderNodeVectorMath',operation='SCALE'); s.set(q.inputs[0],col[:3]); s.l(g,q.inputs['Scale']); return q.outputs[0]
    def bump(s,h,st,d,nrm=None): q=s.n('ShaderNodeBump'); s.l(h,q.inputs['Height']); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=d; nrm and s.l(nrm,q.inputs['Normal']); return q.outputs[0]
    def nmap(s,T,uv,st=1.): q=s.n('ShaderNodeNormalMap'); s.l(s.tex(f'T_{T}_Normal.jpg',1,uv),q.inputs['Color']); q.inputs['Strength'].default_value=st; return q.outputs[0]
    def done(s,c,r,n=None,met=None): I=s.b.inputs; s.set(I['Base Color'],c); s.set(I['Roughness'],r); n and s.l(n,I['Normal']); met is not None and s.set(I['Metallic'],met)
_mean={}
def MEAN(T):
    if T not in _mean:
        import cv2; a=cv2.resize(cv2.imread(TEX+f'T_{T}_BaseColor.jpg'),(64,64)).astype(float)[...,::-1]/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); _mean[T]=float((a@[.2126,.7152,.0722]).mean())
    return _mean[T]
def _grid(g,w,h=None,floor=False,bond=0.,joint=.0035,wob=.0012):
    """real joints in metres from world position: returns joint mask, a random value per tile, and a random value for lost tiles"""
    h=h or w; s=g.n('ShaderNodeSeparateXYZ'); g.l(g.pos,s.inputs[0]); X,Y,Z=s.outputs
    if floor: a,b=X,Y
    else: q=g.n('ShaderNodeSeparateXYZ'); g.l(g.geo.outputs['True Normal'],q.inputs[0]); a=g.lerp(g.m('GREATER_THAN',g.m('ABSOLUTE',q.outputs[0]),.6),X,Y); b=Z
    wb=g.m('MULTIPLY',g.m('SUBTRACT',g.noise(9,4),.5),wob*2); b=g.m('DIVIDE',g.m('ADD',b,wb),h); row=g.m('FLOOR',b); a=g.m('DIVIDE',g.m('ADD',a,wb),w); a=g.m('ADD',a,g.m('MULTIPLY',g.m('FLOORED_MODULO',row,2.),bond)) if bond else a
    e=lambda t,L: g.m('MULTIPLY',g.m('SUBTRACT',.5,g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',t),.5))),L)
    d=g.m('MINIMUM',e(a,w),e(b,h)); c=g.n('ShaderNodeCombineXYZ'); g.l(g.m('FLOOR',a),c.inputs[0]); g.l(row,c.inputs[1]); n=g.n('ShaderNodeTexWhiteNoise',noise_dimensions='3D'); g.l(c.outputs[0],n.inputs['Vector']); r2=g.n('ShaderNodeSeparateColor'); g.l(n.outputs['Color'],r2.inputs[0]); big=g.noise(.8,3,g.scale(c.outputs[0],(w,h,1)))
    return g.sm(d,joint,joint*.45),n.outputs['Value'],g.m('MULTIPLY',g.m('GREATER_THAN',r2.outputs[1],.80),g.m('GREATER_THAN',big,.60)),d
NG.grid=_grid
def desat(c,k): l=.21*c[0]+.72*c[1]+.07*c[2]; return tuple(q*(1-k)+l*k for q in c[:3])
def m_peel(m,a='c9c0ae',b='5f7466',ln=1.17,peel=.5,damp=.5,A='A08_Dust',B='B06_Lead',under='9b9384',gloss=.46,tile=None,grime=1.,ts=.15,lost=1.,block=None,jd=1.):
    """plaster above, oil paint below. peel, run-off and damp are driven by world position so nothing repeats"""
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; P=g.pos; z=g.n('ShaderNodeSeparateXYZ'); g.l(P,z.inputs[0]); z=z.outputs[2]
    d1=g.noise(9,9,r=.68,dist=.4); d2=g.noise(38,6,r=.7); big=g.noise(.75,3); mid=g.noise(2.6,5,r=.6)
    low=g.sm(g.m('ADD',z,g.m('MULTIPLY',g.m('SUBTRACT',g.noise(14,3),.5),.012)),ln+.003,ln-.003)
    ca=g.tone(A,tuple(q*.80 for q in hx(a)),uv,.9); cb=g.tone(B,tuple(q*.98 for q in desat(hx(b),.30)),uv,.8)
    if tile:   # glazed tile to the paint line (or full height), plaster over it
        cb=g.tone(tile,tuple(q*.80 for q in hx(b)),uv,1.); cb=g.mix(g.m('MULTIPLY',g.sm(g.noise(1.4,8,r=.74),.40,.68),.62),cb,g.mix(1.,cb,(.50,.40,.27,1),'MULTIPLY')); 
    # peel: patches gather in some places, are absent in others, denser near the floor and just below the line
    foot=g.sm(z,.75,.0); near=g.m('MULTIPLY',g.m('MULTIPLY',g.sm(z,ln-.45,ln-.01),g.sm(z,ln+.30,ln+.0)),.9); gate=g.m('ADD',g.m('ADD',big,g.m('MULTIPLY',foot,.17)),g.m('MULTIPLY',near,.12)); f=g.m('ADD',g.m('ADD',g.m('MULTIPLY',mid,.42),g.m('MULTIPLY',d1,.58)),g.m('MULTIPLY',g.m('SUBTRACT',gate,.55),.62)); t=.748-.20*peel
    if tile: f=g.m('MULTIPLY',f,.97)
    gloss+=.06
    chip=g.sm(f,t,t+.008); rim=g.sm(f,t-.022,t); rim=g.m('SUBTRACT',rim,chip,True); core=g.sm(f,t+.05,t+.065)
    ua=g.mix(core,hx('8d8677'),hx('6f6a60')); ub=g.mix(core,hx('b5ab98'),hx(under)); u=g.mix(g.m('MULTIPLY',d2,.6),g.mix(low,ua,ub),(.12,.11,.095,1)); c=g.mix(low,ca,cb); c=g.mix(g.m('MULTIPLY',rim,.55),c,(.62,.58,.50,1)); c=g.mix(chip,c,u)
    rough_t=None
    if tile:
        jn,rn,mi,dd=g.grid(ts); mi=g.m('MULTIPLY',mi,lost); jn=g.m('MULTIPLY',jn,low); c=g.mix(low,c,g.mix(1.,c,g.mix(rn,(.93,.92,.89,1),(1.04,1.04,1.03,1)),'MULTIPLY')); dirt=g.m('MULTIPLY',g.m('MULTIPLY',g.sm(dd,.030,.002),g.sm(g.noise(5,6,r=.7),.42,.62)),low); c=g.mix(g.m('MULTIPLY',dirt,min(.7,.25+.5*damp)),c,g.mix(1.,c,(.42,.31,.19,1),'MULTIPLY')); c=g.mix(g.m('MULTIPLY',jn,jd),c,g.mix(g.noise(3,5),(.030,.024,.017,1),(.13,.11,.085,1))); mm=g.m('MULTIPLY',mi,low); c=g.mix(mm,c,g.mix(d2,(.10,.095,.085,1),(.25,.24,.22,1))); tjoint=g.m('MAXIMUM',jn,mm)
    elif block: jn,rn,mi,dd=g.grid(block[0],block[1],bond=.5,joint=.009,wob=.006); c=g.mix(1.,c,g.mix(rn,(.80,.78,.76,1),(1.08,1.07,1.05,1)),'MULTIPLY'); jn=g.m('MULTIPLY',jn,g.sm(g.noise(1.7,6,r=.65),.34,.52)); c=g.mix(g.m('MULTIPLY',jn,.55),c,g.mix(1.,c,(.30,.27,.24,1),'MULTIPLY')); tjoint=jn
    # fine scratches and rubs, only on paint
    sc=g.sm(g.noise(1.,7,g.scale(P,(26,26,3.2)),.72),.665,.70); c=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',sc,low),g.sm(big,.45,.62)),c,(.40,.38,.33,1))
    # hairline cracks in plaster
    v=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=.9; w=g.n('ShaderNodeVectorMath',operation='ADD'); wn=g.n('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=2.4; wn.inputs['Detail'].default_value=6; g.l(P,wn.inputs[0]); g.l(P,w.inputs[0]); sw=g.n('ShaderNodeVectorMath',operation='SCALE'); sw.inputs['Scale'].default_value=.55; g.l(wn.outputs[1],sw.inputs[0]); g.l(sw.outputs[0],w.inputs[1]); g.l(w.outputs[0],v.inputs['Vector']); cr=g.m('MULTIPLY',g.sm(v.outputs[0],.0045,.0008),g.sm(g.noise(.6,2),.50,.60)); c=g.mix(g.m('MULTIPLY',cr,.75),c,(.05,.045,.04,1))
    # brown run-off from the ceiling, damp from the floor, soot in corners
    st=g.noise(1.,8,g.scale(P,(4.6,4.6,.34)),.70); run=g.m('MULTIPLY',g.sm(st,.50,.74),g.sm(g.noise(.5,2),.36,.62)); c=g.mix(g.m('MULTIPLY',run,.72*damp+.16),c,(.23,.165,.10,1),'MULTIPLY') if 0 else g.mix(g.m('MULTIPLY',run,.62*damp+.22),c,g.mix(1.,c,(.40,.32,.23,1),'MULTIPLY')); s2=g.noise(1.,7,g.scale(P,(9.,9.,.22)),.74); s3=g.noise(1.,6,g.scale(P,(1.5,1.5,.5)),.68); run2=g.m('MULTIPLY',g.sm(s2,.47,.66),g.sm(s3,.42,.60)); c=g.mix(g.m('MULTIPLY',run2,min(.85,.38+.28*damp)*(.4 if tile else 1.)),c,g.mix(1.,c,(.42,.39,.35,1),'MULTIPLY')); blot=g.sm(g.noise(1.9,9,r=.72,dist=.6),.47,.68); c=g.mix(g.m('MULTIPLY',blot,.42),c,g.mix(1.,c,(.60,.56,.50,1),'MULTIPLY'))
    ed=g.sm(g.m('ADD',z,g.m('MULTIPLY',mid,-.5)),.12,-.24); c=g.mix(g.m('MULTIPLY',ed,.85*grime),c,(.045,.040,.034,1)); top=g.sm(g.m('ADD',z,g.m('MULTIPLY',mid,1.2)),3.2,4.3); c=g.mix(g.m('MULTIPLY',top,.55*grime),c,(.10,.085,.065,1)); c=g.mix(g.m('MULTIPLY',g.sm(big,.44,.70),.42*grime),c,g.mix(1.,c,(.50,.46,.40,1),'MULTIPLY'))
    r=g.lerp(low,.88,g.lerp(d1,gloss-.10,gloss+.16)); r=g.lerp(chip,r,.93); h=g.m('ADD',g.m('MULTIPLY',chip,-1.),g.m('ADD',g.m('MULTIPLY',d1,.35),g.m('MULTIPLY',cr,-.6))); h=g.m('ADD',h,g.m('MULTIPLY',mid,1.1)); h=g.m('ADD',h,g.m('MULTIPLY',rim,.25)); h=g.m('ADD',h,g.m('MULTIPLY',tjoint,-1.6)) if (tile or block) else h; nm=g.bump(h,.55,.006,g.nmap(tile,uv,.35) if tile else None); g.done(c,r,nm); g.b.inputs['Specular IOR Level'].default_value=.42
def m_floor(m,c='6b655c',wet=.35,T='D02_OldScreed',tint=.75,tile=False,dust=.4,crack=1.,ts=.10):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; P=g.pos; c0=g.tone(T,hx(c),uv,.9); big=g.noise(.34,5,r=.6); mid=g.noise(2.6,10,r=.72,dist=.3); fine=g.noise(34,8,r=.76)
    c1=g.mix(g.m('MULTIPLY',g.sm(mid,.40,.70),.75),c0,g.mix(1.,c0,(.52,.49,.45,1),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',g.sm(fine,.46,.66),.40),c1,g.mix(1.,c1,(.45,.42,.38,1),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',g.sm(g.noise(90,5,r=.7),.575,.64),.6),c1,hx('857d70')); c1=g.mix(g.m('MULTIPLY',g.sm(g.noise(140,4,r=.7),.44,.38),.7),c1,(.03,.027,.023,1)); c1=g.mix(g.m('MULTIPLY',g.sm(g.m('ADD',mid,g.m('MULTIPLY',fine,.25)),.70,.78),.55*dust),c1,hx('827a6c')); c1=g.mix(g.m('MULTIPLY',g.sm(g.noise(.9,8,r=.7,dist=1.),.56,.66),.26),c1,(.05,.044,.036,1))
    v=g.n('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); v.inputs['Scale'].default_value=.42; wn=g.n('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=1.6; wn.inputs['Detail'].default_value=7; g.l(P,wn.inputs[0]); w=g.n('ShaderNodeVectorMath',operation='ADD'); sw=g.n('ShaderNodeVectorMath',operation='SCALE'); sw.inputs['Scale'].default_value=.9; g.l(wn.outputs[1],sw.inputs[0]); g.l(P,w.inputs[0]); g.l(sw.outputs[0],w.inputs[1]); g.l(w.outputs[0],v.inputs['Vector']); cr=g.m('MULTIPLY',g.sm(v.outputs[0],.0040,.0006),g.sm(g.noise(.4,2),.44,.56)); cr=g.m('MULTIPLY',cr,0. if tile else crack); c1=g.mix(g.m('MULTIPLY',cr,.85),c1,(.012,.011,.010,1))
    if tile: jn,rn,mi,dd=g.grid(ts,floor=True,joint=.0035 if ts<.2 else .005); c1=g.mix(1.,c1,g.mix(rn,(.72,.70,.68,1),(1.18,1.16,1.12,1)),'MULTIPLY'); c1=g.mix(g.m('MULTIPLY',mi,.8),c1,g.mix(fine,hx('5d564b'),hx('8b8474'))); c1=g.mix(jn,c1,(.018,.016,.013,1))
    p=g.m('ADD',big,g.m('ADD',g.m('MULTIPLY',g.m('SUBTRACT',mid,.5),.55),g.m('MULTIPLY',g.m('SUBTRACT',fine,.5),.10))); lo=.66-.20*wet; dm=g.sm(p,lo-.10,lo+.01); pu=g.sm(p,lo+.045,lo+.065); c1=g.mix(dm,c1,g.mix(1.,c1,(.64,.60,.55,1),'MULTIPLY')); polish=g.lerp(g.sm(fine,.38,.6),.36,.66); r=g.lerp(dm,polish,g.lerp(g.sm(fine,.42,.6),.20,.46)); r=g.lerp(pu,r,.05)
    h=g.m('ADD',g.m('MULTIPLY',mid,.8),g.m('ADD',g.m('MULTIPLY',fine,.42),g.m('MULTIPLY',g.m('MAXIMUM',jn,mi) if tile else cr,-1.))); h=g.m('MULTIPLY',h,g.lerp(pu,1.,.0)); nm=g.bump(h,.32,.006,g.nmap(T,uv,.8 if tile else .35)); g.done(c1,r,nm)
def m_worn(m,c='6d6a5a',T='E03_UtilityGrey',chip='4a4038',wear=.5,rough=.5,met=0.,grime=.6,rust=0.,scale=1.,wood=False,bump=.22,cloth=False,under_met=0.,weave=60.,rim=0.,stain=.5):
    """prop shader (metalness is held down so bare metal still reads in dim rooms): photo tone + atlas colour, chips and rust on edges and in patches, dust and grime in object space"""
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; tc=g.n('ShaderNodeTexCoord').outputs['Object']; oi=g.n('ShaderNodeObjectInfo').outputs['Random']; o4=g.n('ShaderNodeVectorMath',operation='ADD'); g.l(tc,o4.inputs[0]); cx=g.n('ShaderNodeCombineXYZ'); g.l(g.m('MULTIPLY',oi,37.),cx.inputs[0]); g.l(cx.outputs[0],o4.inputs[1]); O=o4.outputs[0]
    met=met*.55 if met<.88 else met; k_=(1.5 if cloth else 1.0 if wood else .78) if hx(c)[1]<.42 and not met else .9; c0=g.tone(T,tuple(q*k_ for q in (tuple(1.05*q for q in desat(hx(c),.14)) if wood else hx(c))),uv,.75 if wood else 1. if cloth else .7); n1=g.noise(15*scale,8,O,.70,.3); n2=g.noise(2.2*scale,4,O); pt=g.sm(g.geo.outputs['Pointiness'],.505,.56); 
    q=g.n('ShaderNodeVectorMath',operation='SCALE'); g.l(c0,q.inputs[0]); g.l(g.m('ADD',.86,g.m('MULTIPLY',oi,.26)),q.inputs['Scale']); c0=q.outputs[0]
    c1=g.mix(g.m('MULTIPLY',g.sm(n2,.42,.72),(.62 if wood else .75)*grime),c0,g.mix(1.,c0,(.52,.48,.42,1),'MULTIPLY'))
    if cloth:   # woven thread, soft creases, dirt settled in the folds
        def wv(axis):
            q=g.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction=axis); q.inputs['Scale'].default_value=weave; q.inputs['Distortion'].default_value=1.2; q.inputs['Detail'].default_value=2; g.l(uv,q.inputs['Vector']); return q.outputs[1]
        w=g.m('MULTIPLY',g.m('ADD',wv('X'),wv('Y')),.5); fo=g.n('ShaderNodeTexNoise'); fo.inputs['Scale'].default_value=7.5; fo.inputs['Detail'].default_value=5; fo.inputs['Roughness'].default_value=.62; fo.inputs['Distortion'].default_value=1.4; g.l(O,fo.inputs[0]); rg=g.m('SUBTRACT',1.,g.m('MULTIPLY',g.m('ABSOLUTE',g.m('SUBTRACT',fo.outputs[0],.5)),4.5)); rg=g.m('MAXIMUM',rg,0.)
        c1=g.mix(g.m('MULTIPLY',g.sm(w,.55,.15),.55),c1,g.mix(1.,c1,(.40,.37,.34,1),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',g.sm(rg,.25,.9),.22),c1,g.mix(1.,c1,(1.5,1.46,1.4,1),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',g.sm(n1,.50,.72),.45),c1,g.mix(1.,c1,(.55,.49,.42,1),'MULTIPLY'))
        nb=g.bump(rg,.55,.012,g.nmap(T,uv,1.)); g.done(c1,.94,g.bump(w,.35,.0012,nb)); g.b.inputs['Sheen Weight'].default_value=.12; return
    n3=g.noise(46*scale,6,O,.72,.4); k=g.m('ADD',g.m('ADD',g.m('ADD',g.m('MULTIPLY',n1,.30),g.m('MULTIPLY',n2,.34)),g.m('MULTIPLY',n3,.36)),g.m('MULTIPLY',pt,0. if wood else .17)); t=.745-.155*wear; ch=g.sm(k,t,t+.012); ch=g.m('MULTIPLY',ch,.05) if wood else ch; cc=hx(chip)
    if wood:   # handled timber: grain and drag marks run along the board, wear sits on real edges only
        def st(sx,sy,d,r_):
            q=g.n('ShaderNodeMapping'); g.l(uv,q.inputs['Vector']); q.inputs['Scale'].default_value=(sx,sy,1); t_=g.n('ShaderNodeTexNoise'); t_.inputs['Scale'].default_value=1.; t_.inputs['Detail'].default_value=d; t_.inputs['Roughness'].default_value=r_; g.l(q.outputs[0],t_.inputs[0]); return t_.outputs[0]
        g1=st(60,1.8,7,.72); g2=st(9,.7,5,.6)
        bv=g.n('ShaderNodeBevel',samples=3); bv.inputs['Radius'].default_value=.007; dt=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); g.l(bv.outputs[0],dt.inputs[0]); g.l(g.geo.outputs['Normal'],dt.inputs[1]); ed=g.sm(dt.outputs['Value'],.985,.86)
        dk=lambda f_,x,q: g.mix(f_,x,g.mix(1.,x,q,'MULTIPLY'))
        c1=dk(g.m('MULTIPLY',g.sm(g1,.50,.68),.60),c1,(.42,.37,.32,1)); c1=dk(g.m('MULTIPLY',g.sm(g2,.46,.70),.50),c1,(.50,.45,.40,1)); c1=g.mix(g.m('MULTIPLY',g.sm(g1,.38,.26),.14),c1,cc)
        bl=g.m('ADD',g.m('MULTIPLY',g.noise(3.1,9,O,.74,.2),.6),g.m('MULTIPLY',st(6.,1.1,6,.7),.4)); c1=dk(g.m('MULTIPLY',g.sm(bl,.50,.60),stain),c1,(.34,.29,.25,1)); c1=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',g.sm(bl,.47,.38),g.sm(g1,.56,.40)),.8*stain),c1,cc)
        sc=st(210,2.6,3,.6); c1=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',g.sm(sc,.655,.70),g.sm(n1,.42,.58)),.55),c1,cc); c1=dk(g.m('MULTIPLY',g.sm(g.noise(70,4,O,.7),.64,.69),.7),c1,(.2,.17,.15,1))
        c1=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',ed,g.sm(n1,.34,.60)),.80*wear+.12),c1,cc)
    if rim:
        bv=g.n('ShaderNodeBevel',samples=3); bv.inputs['Radius'].default_value=.006; dt=g.n('ShaderNodeVectorMath',operation='DOT_PRODUCT'); g.l(bv.outputs[0],dt.inputs[0]); g.l(g.geo.outputs['Normal'],dt.inputs[1]); ed=g.sm(dt.outputs['Value'],.992,.90); kn=g.noise(62,5,O,.66,.5); ch=g.m('MAXIMUM',ch,g.m('MULTIPLY',g.sm(g.m('ADD',kn,g.m('MULTIPLY',ed,.085)),.665-.05*rim,.675-.05*rim),1.)); hal=g.sm(g.m('ADD',kn,g.m('MULTIPLY',ed,.085)),.61-.05*rim,.675-.05*rim); c1=g.mix(g.m('MULTIPLY',hal,.55),c1,hx('6a3a1c'))
    c2=g.mix(ch,c1,cc)
    if rust: rr=g.m('MULTIPLY',g.sm(g.m('ADD',g.m('ADD',g.m('MULTIPLY',n1,.40),g.m('MULTIPLY',n2,.30)),g.m('MULTIPLY',n3,.30)),.68-.17*rust,.80-.17*rust),.8); c2=g.mix(rr,c2,g.mix(g.noise(30,4,O),hx('3a2014'),hx('7a4524'))); r=g.lerp(rr,rough,.92)
    else: r=rough
    r=g.lerp(g.sm(n1,.35,.7),g.m('SUBTRACT',r,.08) if hasattr(r,'node') else r-.08,g.m('ADD',r,.14) if hasattr(r,'node') else min(1,r+.14)); mm=met if not under_met else g.lerp(ch,met,under_met)
    h=g.m('ADD',g.m('MULTIPLY',ch,-.6),g.m('MULTIPLY',n1,.35)); g.done(c2,r,g.bump(h,bump,.003,g.nmap(T,uv,.32 if wood else .4)),mm)
    if wood: g.b.inputs['Specular IOR Level'].default_value=.27
def m_flat(m,c='888888',rough=.5,met=0.,trans=0.,emit=0.,ior=1.45,alpha=1.): g=NG(m); I=g.b.inputs; g.done(hx(c),rough,None,met); I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Alpha'].default_value=alpha; (emit and (setattr(I['Emission Color'],'default_value',hx(c)),setattr(I['Emission Strength'],'default_value',emit)))
def m_rusty(m,c='5c6b4a',r1='70462a',r2='2e1c12',rust=.5,dirt=.5,rough=.5,streak=.6,flake=.5,gloss=None,frost=0.):
    """old painted or bare steel: paint worn to primer, rust that starts on edges and runs down, flakes with a raised lip, dust on upward faces"""
    g=NG(m); P=g.pos; oi=g.n('ShaderNodeObjectInfo').outputs['Random']; nz_=g.n('ShaderNodeSeparateXYZ'); g.l(g.geo.outputs['Normal'],nz_.inputs[0]); up=g.sm(nz_.outputs[2],.45,.95); pt=g.sm(g.geo.outputs['Pointiness'],.50,.56)
    a=g.noise(1.7,7,P,.68,.5); b=g.noise(8.,8,P,.72,.4); f=g.noise(55,6,P,.74); s1=g.noise(1.,7,g.scale(P,(13,13,.55)),.72); s2=g.noise(1.,5,g.scale(P,(3.2,3.2,.5)),.6)
    base=g.mix(g.sm(a,.35,.68),hx(c),tuple(q*.66 for q in hx(c)[:3])+(1,)); base=g.mix(g.m('MULTIPLY',g.sm(b,.48,.66),.5),base,tuple(min(1,q*1.35+.02) for q in hx(c)[:3])+(1,)); base=g.mix(g.m('MULTIPLY',g.sm(f,.55,.66),.35),base,tuple(q*.5 for q in hx(c)[:3])+(1,))
    k=g.m('ADD',g.m('ADD',g.m('MULTIPLY',a,.40),g.m('MULTIPLY',b,.38)),g.m('ADD',g.m('MULTIPLY',f,.22),g.m('MULTIPLY',pt,.10))); t=.665-.19*rust; ru=g.sm(k,t,t+.035); lip=g.m('SUBTRACT',g.sm(k,t-.022,t),ru,True)
    rc=g.mix(g.sm(f,.36,.62),hx(r2),hx(r1)); rc=g.mix(g.m('MULTIPLY',g.sm(b,.52,.70),.6),rc,hx('8f5f3a')); c1=g.mix(ru,base,rc); c1=g.mix(g.m('MULTIPLY',lip,.5*flake),c1,tuple(min(1,q*1.6+.05) for q in hx(c)[:3])+(1,))
    run=g.m('MULTIPLY',g.m('MULTIPLY',g.sm(s1,.47,.66),g.sm(s2,.40,.60)),streak); c1=g.mix(run,c1,g.mix(1.,c1,hx('8a5a38'),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',g.sm(g.noise(3.,6,P,.7),.42,.70),.7*dirt),c1,g.mix(1.,c1,(.40,.36,.31,1),'MULTIPLY')); c1=g.mix(g.m('MULTIPLY',up,.40*dirt),c1,hx('6f675a'))
    r=g.lerp(ru,g.lerp(b,rough-.12,rough+.16),.93); r=g.lerp(g.m('MULTIPLY',up,.6*dirt),r,.92); fr=g.m('MULTIPLY',g.sm(g.m('ADD',g.m('MULTIPLY',g.sm(nz_.outputs[2],-.1,.9),.30),g.m('ADD',g.m('MULTIPLY',b,.5),g.m('MULTIPLY',f,.45))),.66,.80),frost) if frost else None
    if frost: c1=g.mix(fr,c1,hx('ccd2dc')); r=g.lerp(fr,r,.75)
    h=g.m('ADD',g.m('MULTIPLY',ru,-.7*flake),g.m('ADD',g.m('MULTIPLY',lip,.6*flake),g.m('ADD',g.m('MULTIPLY',f,.30),g.m('MULTIPLY',b,.25)))); g.done(c1,r,g.bump(h,.55,.004)); g.b.inputs['Specular IOR Level'].default_value=.45
KIND={'@rusty':m_rusty,'@peel':m_peel,'@floor':m_floor,'@worn':m_worn,'@flat':m_flat}
def DEF(n,kind,sc=2,**k): M[n]=(kind,sc,k)
_old=lib.material
def material(n):
    if '@' not in n and M[n][0] in KIND:
        m=bpy.data.materials.get('M_'+n)
        if not m: m=bpy.data.materials.new('M_'+n); KIND[M[n][0]](m,**M[n][2])
        return m
    return _old(n)
lib.material=material
# ---- walls, one per atlas space
for k,(a,b,o) in {'kit':('b9ad98','6b6049',{}),'duty':('b8ae9b','5d7064',{}),'property':('a9a394','6c6b4e',dict(peel=.8)),'search':('bdb3a2','56617a',dict(peel=.7)),'reception':('c4bdac','84a08c',dict(peel=.35)),'intake':('c2b399','5f7a58',dict(peel=.6)),'guard':('b7a898','37503f',dict(peel=.45)),'armoury':('c1b28a','5a656c',dict(damp=1.)),'interr':('bba994','545a68',dict(peel=.6,damp=.9)),'holding':('b9a898','5e463f',dict(peel=.75,damp=1.)),'admission':('b0ab9c','4c7058',{}),'changing':('b09a76','4a4c50',dict(peel=.4)),'visit':('c3c1b6','86a58e',dict(peel=.55)),'parcel':('b9b096','7e8d6d',{}),'waiting':('c4b697','82967c',{}),'reg':('b6b0a2','4f6650',dict(peel=.7)),
 'post':('bdb6a6','3d5a47',dict(peel=.85)),'hub':('b9b1a0','66714c',dict(peel=.75)),'stairA':('b3a894','5d5c5c',dict(peel=.8)),'passA':('a9a79c','3a4f43',dict(peel=.6,damp=1.)),'round':('a9a79f','3f5d68',dict(peel=.8)),
 'A1':('c6c0b0','85a895',dict(peel=.5)),'A1b':('c4b395','8b9a72',{}),'A2':('b9b4a8','587a92',dict(peel=.9)),'A3':('a89d88','5f7257',dict(peel=.7)),'A4':('bcab92','6f7452',dict(peel=.55)),'A5':('b8ac96','8c8450',dict(peel=.7)),'A5a':('b5aca0','6b3f34',dict(peel=.8)),'A5b':('b6a893','79604f',{}),
 'stairE':('b9b8a8','3f6f6c',dict(peel=.6)),'central':('bdb39a','55667f',{}),'north':('bbb7aa','667e74',dict(peel=.8)),'south':('bab6aa','4e8278',dict(peel=.7)),'lNO':('aaa391','4c5f49',dict(peel=.8)),'lNI':('b5a78c','66718a',{}),'lSI':('aaa392','57645c',dict(peel=.9)),'lSO':('a9a394','66735f',dict(peel=.9)),'rNO':('b1a68f','54745a',dict(peel=.7)),'rNI':('b5ac98','50607a',dict(peel=.8)),'rSI':('b0a58f','566f8a',{}),'rSO':('9c9484','4f5c50',dict(peel=.8)),'eNO':('b0a68f','57789a',dict(peel=.8)),'eNI':('a69d8b','5a5b60',{}),'eSI':('b3aa99','4d6070',dict(peel=.7)),'eSO':('aaa9a6','474d58',{})}.items(): DEF('z_'+k,'@peel',2,a=a,b=b,**{'peel':.6,**o})
DEF('z_laundry','@peel',2,a='a59d8c',b='5f6a70',peel=.8,damp=1.); DEF('z_block','@peel',2,a='8b867c',b='837e74',A='A08_Dust',B='A08_Dust',peel=.25,damp=1.,gloss=.8,block=(.44,.215)); DEF('z_dry','@peel',2,a='b5a58b',b='5d5f63',A='A08_Dust',B='A08_Dust',peel=.40,gloss=.7,block=(.52,.25)); DEF('z_store','@peel',2,a='b8ad98',b='5c5c5a',A='A08_Dust',B='A08_Dust',peel=.35,gloss=.7,block=(.40,.20))
for k,(b,ln,o) in {'wc':('cfc9b6',2.05,{}),'exam':('d3d5cd',9,dict(peel=.15,gloss=.24,damp=.6)),'kit':('cfc8ad',2.45,dict(damp=.9)),'wash':('cbc6b2',2.6,{}),'bath':('d2c79f',1.75,dict(damp=1.)),'cold':('c5c9c6',1.35,dict(peel=.7)),'lat':('d3cdb8',1.75,{})}.items(): DEF('z_t'+k,'@peel',1.15,a='a29c8e',b=b,ln=ln,tile='D06_Glaze',**{'peel':.42,'gloss':.30,**o})
DEF('z_ceil','@peel',2,a='8f8878',b='8f8878',ln=-5,peel=.35,damp=.8,A='C08_Render',grime=.6); DEF('z_ext','@peel',2,a='d3cab8',b='98938a',ln=.75,peel=.62,damp=1.6,A='C08_Render',B='C08_Render',gloss=.85,grime=.5); DEF('z_wallc','@peel',2,a='9f998d',b='837e74',ln=.6,peel=.3,damp=1.,A='C01_Cast',B='C01_Cast',gloss=.88,grime=.5)
DEF('z_floor','@floor',2,c='534e4a'); DEF('z_floordry','@floor',2,c='57524c',wet=.05); DEF('z_floorwet','@floor',2,c='4a4641',wet=.62); DEF('z_floorwarm','@floor',2,c='5c5342',wet=.08); DEF('z_floorgreen','@floor',1.2,c='4f6558',T='D08_ServiceTile',tile=True,wet=.45); DEF('z_floortile','@floor',1.2,c='7b7466',T='D05_DrainTile',tile=True,wet=.6)
W_=lambda n,**k:DEF(n,'@worn',1,**k)
# ---- props, colours read off the atlas pictures. Old names are redefined so every earlier prop follows the same look
for n,k in {'green':dict(c='505a3e',T='E02_OliveLocker',chip='5a4a38',wear=.45,rust=.25,rough=.42),'grey':dict(c='6c7069',T='E03_UtilityGrey',chip='5b4636',wear=.5,rust=.3,rough=.45),'doorblue':dict(c='44505a',T='E01_BlueDoor',chip='5a4a3c',wear=.20,rust=.25,rough=.42),
 'iron':dict(c='34322f',T='E05_Steel',chip='54402f',wear=.5,rust=.35,rough=.55,met=.35),'steel':dict(c='8b8880',T='E06_Galvanized',chip='4c4238',wear=.35,rust=.1,rough=.36,met=.85),'galv':dict(c='83857f',T='E06_Galvanized',chip='5b5347',wear=.35,rust=.1,rough=.42,met=.7),
 'soot':dict(c='25231f',T='E05_Steel',chip='3c2c21',wear=.45,rust=.3,rough=.62,met=.3),'pipe':dict(c='5c5a52',T='E04_GreenPipe',chip='4d392b',wear=.5,rust=.35,rough=.5),'radpaint':dict(c='6b665c',T='E04_GreenPipe',chip='4a3529',wear=.6,rust=.4,rough=.5),'cond':dict(c='4a4843',T='E05_Steel',chip='5a4231',wear=.5,rust=.4,rough=.5,met=.2),
 'enamelw':dict(c='cfc7b2',T='E03_UtilityGrey',chip='221c19',wear=.42,rough=.22,grime=.5,scale=3.),'enamelL':dict(c='c4bdaa',T='E03_UtilityGrey',chip='4a3426',wear=.45,rust=.2,rough=.3),'whitemetal':dict(c='bcb8a8',T='E03_UtilityGrey',chip='5b3a25',wear=.30,rust=.18,rough=.4),'porcelain':dict(c='d6d1c2',T='E03_UtilityGrey',chip='3a3028',wear=.18,rough=.16,grime=.7),
 'bakelite':dict(c='17181a',T='E05_Steel',chip='4a4640',wear=.3,rough=.24,grime=.4),'thermos':dict(c='3c5436',T='E02_OliveLocker',chip='8d8a7c',wear=.5,rough=.28,scale=2.),'boilerskin':dict(c='4a4b48',T='E08_Boiler',chip='5a3b28',wear=.5,rust=.5,rough=.5),'rustpaint':dict(c='5c2c22',T='E05_Steel',chip='3b2a20',wear=.6,rust=.5,rough=.55),'stallgrey':dict(c='7b7a73',T='F07_Washed',chip='4b4339',wear=.6,rough=.62,wood=True)}.items(): DEF(n,'@worn',1,**k)
for n,(c,T,o) in {'wood':('4a2f20','F04_Desk',dict(rough=.42)),'deskwood':('432b1f','F04_Desk',dict(rough=.36)),'cardwood':('49301f','F05_CardTable',dict(rough=.42)),'planks':('6d5a45','F01_Pine',dict(rough=.7)),'darkplank':('564033','F02_Fir',dict(rough=.6)),'pallet':('7a6750','F06_Pallet',dict(rough=.8)),'greyplank':('6c6355','F07_Washed',dict(rough=.75)),'paneldado':('6f8270','F07_Washed',dict(rough=.55))}.items(): DEF(n,'@worn',1.2,c=c,T=T,wood=True,chip='8a7558' if n!='paneldado' else '4e4336',wear=.34 if n!='paneldado' else .5,grime=.8,**o)
for n,(c,T) in {'wool':('4d463c','G03_Blanket'),'coat':('4a4430','G06_Uniform'),'canvas':('5c5640','G04_Canvas'),'burlap':('8a7a5d','G02_Sacking'),'linen':('a9a496','G05_Sheet'),'cotton':('3b3e49','G06_Uniform'),'cottonpale':('a59d8a','G07_Cotton'),'cottonbrown':('4b4037','G06_Uniform'),'cottonplum':('5a4650','G06_Uniform'),'strap':('564c38','G04_Canvas'),'greywool':('5b5b58','G03_Blanket'),'ragwrap':('8b8069','G01_Rag'),'strawtick':('8f8264','G02_Sacking')}.items(): DEF(n,'@worn',.5,c=c,T=T,cloth=True)
for n,c,r in(('paper','c9bd9f',.85),('kraft','8d7452',.85),('leather','3a2b22',.5),('rubber','1b1a19',.6),('bootleather','2b2622',.42)): DEF(n,'@worn',.5,c=c,T='G07_Cotton' if n in('paper','kraft') else 'E05_Steel',chip='8b7a5c' if n!='rubber' else '333333',wear=.2,rough=r,grime=.5)
DEF('brass','@worn',.3,c='8d7443',T='E05_Steel',chip='4c3d23',wear=.3,rough=.32,met=.9); DEF('chrome','@worn',.3,c='b4b2ab',T='E05_Steel',chip='6a655c',wear=.2,rough=.18,met=1.)
DEF('inkred','@flat',1,c='6b1d18',rough=.5); DEF('amber','@flat',1,c='7a3a10',rough=.08,trans=.7); DEF('clearglass','@flat',1,c='dfe8e6',rough=.06,trans=1.,ior=1.05); DEF('mirror','@worn',1,c='8f9a9b',T='E05_Steel',chip='3a3a36',wear=.4,rough=.10,met=1.,grime=.5); DEF('glow','@flat',1,c='ffd9a0',emit=26.); DEF('glowtube','@flat',1,c='dcf2ee',emit=11.); DEF('glowoff','@flat',1,c='8f9994',rough=.2); DEF('embr','@flat',1,c='ff5a14',emit=2.)
DEF('mortar','@worn',1,c='8b8578',T='C08_Render',chip='6d675b',wear=.3,rough=.9); DEF('stone','@worn',1,c='7b776b',T='C01_Cast',chip='5d584d',wear=.4,rough=.85)
def _snap(g,P,s):
    v=g.n('ShaderNodeVectorMath',operation='SNAP'); g.l(P,v.inputs[0]); v.inputs[1].default_value=(s,s,s); return v.outputs[0]
NG.snap=_snap
def m_window(m,c1='6f86ad',c2='9db0cc',e=.60,dirt=.5,out=1.):
    """frosted pane. behind the frost: grey sky, a compound wall with snow on its coping, snow on the ground. Ice grows from the bottom edge"""
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); P=g.pos; f=g.noise(34,9,r=.78,dist=1.8); b=g.noise(5,4); v=g.m('ADD',s.outputs[1],g.m('MULTIPLY',g.m('SUBTRACT',f,.5),.05))
    sky=g.mix(g.sm(v,.5,1.),hx(c2),hx(c1)); tr=g.noise(1.,9,g.scale(P,(9,9,4)),.82,1.); wl=g.m('MULTIPLY',g.sm(tr,.50,.62),g.sm(v,1.,.35)); wl=g.m('MULTIPLY',wl,.75); c=g.mix(wl,sky,g.mix(1.,hx(c1),(.50,.52,.55,1),'MULTIPLY')); tw=g.noise(1.,8,g.scale(P,(26,26,2.2)),.78,2.2); tb=g.noise(1.,7,g.scale(P,(5.,5.,3.)),.8,.8); c=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',g.sm(tw,.53,.60),g.sm(tb,.40,.56)),g.m('MULTIPLY',g.sm(v,1.,.55),.62)),c,g.mix(1.,hx(c1),(.22,.23,.27,1),'MULTIPLY')); cop=g.m('MULTIPLY',g.sm(v,.63,.64),g.sm(v,.685,.675)); bw=g.m('MULTIPLY',g.sm(v,.60,.585),g.sm(v,.20,.215)); c=g.mix(g.m('MULTIPLY',bw,.34*out),c,g.mix(1.,hx(c1),(.50,.52,.56,1),'MULTIPLY')); cp=g.m('MULTIPLY',g.sm(v,.585,.60),g.sm(v,.665,.645)); c=g.mix(g.m('MULTIPLY',cp,.50*out),c,hx('c3cfdf')); c=g.mix(g.m('MULTIPLY',g.sm(v,.22,.20),.28*out),c,hx('aebdd2')); ic=g.m('MULTIPLY',g.sm(g.m('ADD',g.m('MULTIPLY',f,.55),g.m('MULTIPLY',g.sm(v,.42,.0),.55)),.46,.66),.60); c=g.mix(ic,c,hx('b4c3d8')); c=g.mix(g.m('MULTIPLY',g.sm(g.noise(6,7,r=.75),.45,.65),dirt*.7),c,g.mix(1.,c,(.42,.46,.52,1),'MULTIPLY')); st=g.noise(1.,5,g.scale(P,(30,30,1.6)),.7); c=g.mix(g.m('MULTIPLY',g.sm(st,.5,.7),.35),c,g.mix(1.,c,(.5,.53,.58,1),'MULTIPLY'))
    em=g.b.inputs; g.l(c,em['Emission Color']); em['Emission Strength'].default_value=e; g.done((.03,.035,.04,1),g.lerp(f,.15,.5),g.bump(f,.4,.002))
KIND['@window']=m_window; DEF('pane','@window',1); DEF('paneblue','@window',1,c1='55699a',c2='7b8cb4',e=.50); DEF('panedim','@window',1,c1='64789a',c2='8c9bb2',e=.40)
DEF('z_washfar','@peel',2,a='b1ac9f',b='7b8388',peel=.75,damp=1.); DEF('z_tlatstep','@peel',2,a='a99f88',b='b3a98f',ln=9,tile='D06_Glaze',peel=.4,gloss=.3)
DEF('z_tlatfar','@peel',2,a='aaa69a',b='969187',peel=.6,damp=1.,gloss=.7); DEF('z_floorgrid','@floor',1.2,ts=.46,c='6d6e6a',T='D05_DrainTile',tile=True,wet=.12); DEF('z_floorbath','@floor',1.2,c='7f7763',T='D05_DrainTile',tile=True,wet=.55)
DEF('doornavy','@worn',1,c='2f333b',T='E01_BlueDoor',chip='565450',wear=.35,rust=.15,rough=.40); DEF('doorgreen','@worn',1,c='56604d',T='E02_OliveLocker',chip='7b7461',wear=.35,rust=.15,rough=.42)
