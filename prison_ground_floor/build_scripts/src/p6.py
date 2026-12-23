from p5 import *
import p5; _mn=p5._mn
def P_(n): return REG[n]
# ---------------- table-top things
@prop(1)
def Thermos(v): 
    m=MB(1400); m.lathe([(.058,0),(.060,.006),(.060,.03),(.0585,.035),(.0585,.245),(.060,.25),(.058,.262),(.046,.285),(.043,.292)],40,'thermos',dent=.003); m.lathe([(.062,.0),(.062,.018),(.060,.02)],40,'thermos',cap=(0,0)); m.lathe([(.046,.288),(.047,.295),(.044,.30),(.044,.312),(.041,.318),(.0405,.365),(.036,.374),(.001,.376)],36,'chrome',cap=(0,0)); [m.lathe([(.0445,z),(.0465,z+.004),(.0445,z+.008)],36,'chrome',cap=(0,0)) for z in(.296,.306)]
    m.tube([(-.056,0,.235),(-.075,0,.24),(-.092,0,.225),(-.094,0,.17),(-.090,0,.11),(-.075,0,.09),(-.057,0,.095)],.007,'bakelite',10,4); m.box((.004,.03,.05),(-.059,0,.235),'chrome',b=.001); return m
@prop(2)
def EnamelMug(v):   # .09 dia x .085, rolled dark rim. v1 bare tin
    m=MB(1410+v); r,h=.045,.088; mt=['enamelw','galv'][v]; rim=['bakelite','galv'][v]; m.lathe([(.001,.002),(r-.005,.002),(r-.002,0),(r,.005),(r+.001,h*.5),(r,h-.003)],48,mt,cap=(0,0),dent=.006); m.lathe([(r-.002,h-.003),(r-.002,.006),(.001,.005)],48,mt,cap=(0,0)); m.tube([((r)*math.cos(t),(r)*math.sin(t),h-.002) for t in np.linspace(0,2*pi,41)[:-1]],.0026,rim,8,1,True)
    m.tube([(r-.001,0,h-.014),(r+.012,0,h-.010),(r+.026,0,h-.020),(r+.029,0,h-.042),(r+.020,0,h-.060),(r-.001,0,h-.066)],lambda t:.0042,mt,10,5); return m
def dish(m,R,h,mt,rim='bakelite',seg=44,p=(0,0,0),flat=.55): m.lathe([(.001,.002),(R*flat,.002),(R*(flat+.06),0),(R*.88,h*.55),(R,h)],seg,mt,p,cap=(0,0)); m.lathe([(R*.985,h),(R*.86,h*.55+.002),(R*flat,.0045),(.001,.0045)],seg,mt,p,cap=(0,0)); rim and m.tube([(p[0]+R*math.cos(t),p[1]+R*math.sin(t),p[2]+h) for t in np.linspace(0,2*pi,seg+1)[:-1]],.0022,rim,6,1,True)
@prop(1)
def AshDish(v): m=MB(1420); dish(m,.045,.024,'enamelw',flat=.9); return m
@prop(1)
def GooseLamp(v):   # desk lamp, arm bends toward +X
    m=MB(1430); m.lathe([(.085,0),(.087,.008),(.075,.018),(.03,.028),(.014,.04)],36,'enamelw'); P=[(0,0,.035),(-.01,0,.14),(-.02,0,.25),(.0,0,.35),(.06,0,.41),(.13,0,.42)]; m.tube(P,.008,'steel',12,8); 
    for i in range(46):
        t=i/45*(len(P)-1); k=min(int(t),len(P)-2); f=t-k; p=Vector(P[k]).lerp(Vector(P[k+1]),f)
    m.push((.15,0,.42),(0,.55,0)); m.lathe([(.012,.05),(.022,.045),(.026,0),(.035,-.01),(.07,-.05),(.088,-.10),(.09,-.12)][::-1],36,'enamelw',cap=(0,0)); m.lathe([(.032,-.012),(.067,-.052),(.085,-.10),(.088,-.12)],36,'whitemetal',cap=(0,0)); m.lathe([(.001,-.10),(.022,-.09),(.028,-.07),(.012,-.03)],16,'glow',cap=(0,0)); m.cyl(.008,.03,(0,0,.06),mat='brass'); m.pop(); return m
@prop(1)
def PencilCup(v): m=MB(1440); m.lathe([(.034,0),(.035,.09),(.0365,.093),(.033,.092),(.033,.004),(.001,.004)],28,'enamelw',cap=(1,0)); [m.tube([(x*.5,y*.5,.006),(x*1.5,y*1.5,.14+.02*k)],.0036,'strawtick' if k%2 else 'inkred',6,1) for k,(x,y) in enumerate(((.02,.0),(-.012,.017),(-.01,-.018)))]; return m
@prop(1)
def Pencil(v): m=MB(1441); m.cyl(.0036,.15,(0,0,.0037),(0,pi/2,0),'strawtick',6); m.lathe([(.0036,0),(.0005,.016)],6,'paper',(.075,0,.0037),(0,pi/2,0),cap=(0,0)); return m
@prop(1)
def StampSet(v): m=MB(1450); m.box((.11,.08,.016),(0,0,.008),'leather',b=.004); m.box((.095,.065,.004),(0,0,.017),'inkred',b=.001); m.box((.11,.012,.075),(0,.046,.045),'inkred',(-.25,0,0),b=.004); m.lathe([(.016,0),(.016,.012),(.008,.02),(.007,.035),(.013,.05),(.010,.066),(.001,.07)],20,'wood',(.11,-.01,0)); return m
def pages(m,W,D,H,open_=True,ruled=True,mt='paper'):
    s0=m.r.random()*20
    if open_:
        for s in(-1,1):
            f=lambda u,v,s=s:(s*u*W/2,(v-.5)*D,.004+H*min(1,(u*7)**.5)*(1-.45*u)+.006*math.sin(u*3)*(1-u)+.002*_mn.noise(Vector((u*3+s0,v*2,s))))
            m.grid(f if s>0 else (lambda u,v:f(1-u,v)),20,8,'ledger',uv=(lambda u,v,p,s=s:((p[0]*s)/(W/2),v)))
            [m.box((W/2-.004-.002*k,D-.003*(k%2),.0025),(s*(W/4+.001*k),0,.004+k*.0028),mt,(0,s*-.004*k,0),b=0) for k in range(int(H/.003))]
        m.box((W+.02,D+.014,.004),(0,0,.002),'leather',b=.001)
def m_ledger(m):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); u,v=s.outputs[0],s.outputs[1]; ln=lambda x,n,w:g.m('LESS_THAN',g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',g.m('MULTIPLY',x,n)),.5)),w); base=g.mix(g.noise(9,6),hx('cabf9f'),hx('b7a884')); edge=g.sm(g.m('ABSOLUTE',g.m('SUBTRACT',v,.5)),.44,.5); base=g.mix(g.m('MULTIPLY',edge,.5),base,hx('8d7a55')); inb=g.m('MULTIPLY',g.m('GREATER_THAN',u,.07),g.m('LESS_THAN',u,.95)); c=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',ln(v,24,.045),inb),.42),base,hx('6f7f86')); c=g.mix(g.m('MULTIPLY',g.m('MULTIPLY',ln(u,5,.010),inb),.4),c,hx('8d4a44'))
    w=g.n('ShaderNodeMapping'); g.l(uv,w.inputs[0]); w.inputs['Scale'].default_value=(46,24,1); sc=g.noise(1.,2,w.outputs[0]); ink=g.m('MULTIPLY',g.m('MULTIPLY',g.sm(sc,.60,.64),g.m('SUBTRACT',1.,ln(v,24,.22))),g.sm(g.noise(4,2,uv),.47,.50)); c=g.mix(g.m('MULTIPLY',ink,.75),c,hx('2d2e3c')); g.done(c,.85,g.bump(g.noise(60,3),.1,.001))
KIND['@ledger']=m_ledger; DEF('ledger','@ledger',1)
@prop(2)
def LedgerOpen(v): m=MB(1460+v); pages(m,[.50,.42][v],[.34,.29][v],.022); return m
@prop(2)
def LedgerClosed(v):   # v1 tied with tape
    m=MB(1465+v); W,D,H=.26,.36,.04; m.box((W-.01,D-.012,H-.008),(0,0,H/2),'paper',b=.002); [m.box((W-.006,D-.010,.0012),(0,0,.007+k*.0055),'kraft',b=0) for k in range(6)]; [m.box((W+.006,D+.004,.0035),(0,0,z),'leather' if v else 'canvas',b=.001) for z in(.002,H)]; m.cyl(H/2+.001,D+.003,(-W/2+.0,0,H/2+.001),(pi/2,0,0),'leather',20)
    if v: m.box((.018,D+.012,.002),(.02,0,H+.003),'strap',b=0); m.box((W+.012,.018,.002),(0,.02,H+.004),'strap',b=0); [m.tube([(.02,.02,H+.006),(.02+s*.03,.045,H+.016),(.02+s*.055,.03,H+.008),(.02,.02,H+.007)],.004,'strap',6,4) for s in(-1,1)]; [m.tube([(.02,.02,H+.006),(.03+s*.02,-.03,H+.006),(.04+s*.05,-.08,H+.004)],.004,'strap',6,4) for s in(-1,1)]
    return m
@prop(3)
def PaperPile(v): m=MB(1470+v); [m.box((.215,.30,.0012),(rr(m,-.006,.006),rr(m,-.006,.006),.0008+k*.0017),'paper',(0,0,rr(m,-.07,.07)),b=0) for k in range([14,28,8][v])]; H=[14,28,8][v]*.0017; v==1 and [m.tube([(-.11,0,.001),(-.11,0,H+.002),(.11,0,H+.002),(.11,0,.001)],.0016,'strawtick',5,1),m.tube([(0,-.152,.001),(0,-.152,H+.002),(0,.152,H+.002),(0,.152,.001)],.0016,'strawtick',5,1)]; return m
@prop(2)
def TrayWood(v): m=MB(1480+v); W,D=.36,.27; [m.box((W,.014,.10),(0,s*D/2,.05),'darkplank',b=.003) for s in(-1,1)]; [m.box((.014,D,.10 if s<0 else .045),(s*W/2,0,.05 if s<0 else .024),'darkplank',b=.003) for s in(-1,1)]; m.box((W,D,.010),(0,0,.006),'darkplank',b=.002); [m.box((.215,.18,.001),(rr(m,-.03,.03),rr(m,-.02,.02),.013+k*.002),'paper',(rr(m,-.02,.02),rr(m,-.02,.02),rr(m,-.25,.25)),b=0) for k in range(9)]; return m
@prop(1)
def TrayWire(v):   # punched steel letter tray
    m=MB(1485); W,D,H=.34,.25,.065; m.box((W,D,.002),(0,0,.003),'steel',b=0)
    for s in(-1,1): [m.box((L,.0018,.012),(0,s*D/2,z),'steel',b=0) for L,z in((W,.008),(W,H-.004))]; [m.box((.0018,D,.012),(s*W/2,0,z),'steel',b=0) for z in(.008,H-.004)]; [m.box((.006,.0016,H-.014),(-W/2+.008+k*.0163,s*D/2,H/2),'steel',b=0) for k in range(21)]; [m.box((.0016,.006,H-.014),(s*W/2,-D/2+.008+k*.0165,H/2),'steel',b=0) for k in range(15)]
    return m
@prop(1)
def EnamelTray(v):
    m=MB(1490); 
    def f(u,w):
        a=2*pi*u; k=(abs(math.cos(a))**7+abs(math.sin(a))**7)**(-1/7); q=[(.02,.006),(.86,.006),(.93,.012),(.99,.042),(1.03,.046),(1.03,.043),(.97,.036),(.92,.004),(.02,.001)]; t=w*8; i=min(int(t),7); g=t-i; s=q[i][0]*(1-g)+q[i+1][0]*g; z=q[i][1]*(1-g)+q[i+1][1]*g; return (.17*k*s*math.cos(a),.115*k*s*math.sin(a),z)
    m.grid(f,64,24,'enamelw',uv=lambda u,w,p:(p[0]/.4,p[1]/.4)); m.tube([(1.035*.17*(abs(math.cos(a))**7+abs(math.sin(a))**7)**(-1/7)*math.cos(a),1.035*.115*(abs(math.cos(a))**7+abs(math.sin(a))**7)**(-1/7)*math.sin(a),.046) for a in np.linspace(0,2*pi,65)[:-1]],.0024,'bakelite',6,1,True); return m
@prop(1)
def TwineSpool(v): m=MB(1500); [m.cyl(.032,.008,(0,0,z),mat='kraft') for z in(.004,.126)]; m.lathe([(.018,.008),(.030,.012),(.034,.03),(.034,.10),(.030,.118),(.018,.122)],24,'strawtick'); [m.tube([((.0345)*math.cos(t),.0345*math.sin(t),.018+k*.0055+.002*math.sin(t*2+k)) for t in np.linspace(0,2*pi,17)[:-1]],.0022,'strawtick',5,1,True) for k in range(18)]; m.tube([(.034,0,.03),(.05,.02,.003),(.02,.09,.002),(-.09,.10,.002),(-.14,.03,.002)],.0015,'strawtick',5,6); return m
@prop(1)
def Handset(v): return P('RotaryPhone').copy()
@prop(3)
def PlayingCard(v):   # v0 back, v1 number, v2 court. single card with printed art
    m=MB(1510+v); W,H=.063,.089; m.box((W,H,.0006),(0,0,.0005),'paper',b=0); m.quad([(-W/2+.003,-H/2+.003,.0009),(W/2-.003,-H/2+.003,.0009),(W/2-.003,H/2-.003,.0009),(-W/2+.003,H/2-.003,.0009)],['cardback','cardpip','cardcourt'][v]); return m
def m_card(m,k=0):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); u,v=s.outputs[0],s.outputs[1]; pp=hx('cdbd97'); fr=lambda x,n:g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',g.m('MULTIPLY',x,n)),.5))
    if k==0: d=g.m('GREATER_THAN',g.m('ADD',fr(g.m('ADD',u,v),9),fr(g.m('SUBTRACT',u,v),9)),.52); c=g.mix(g.m('MULTIPLY',d,.8),pp,hx('4b4a50'))
    elif k==1: d=g.m('LESS_THAN',g.m('ADD',g.m('POWER',fr(u,3),2.),g.m('POWER',fr(v,4),2.)),.045); c=g.mix(g.m('MULTIPLY',d,.9),pp,hx('2a2322'))
    else: d=g.sm(g.noise(7,3,uv),.48,.52); inb=g.m('MULTIPLY',g.m('LESS_THAN',g.m('ABSOLUTE',g.m('SUBTRACT',u,.5)),.33),g.m('LESS_THAN',g.m('ABSOLUTE',g.m('SUBTRACT',v,.5)),.40)); c=g.mix(g.m('MULTIPLY',inb,.85),pp,g.mix(d,hx('8f2f22'),hx('b08a3a')))
    g.done(c,.55)
KIND['@card']=m_card; [DEF(n,'@card',1,k=i) for i,n in enumerate(('cardback','cardpip','cardcourt'))]
@prop(1)
def CardStack(v): m=MB(1515); [m.box((.063,.089,.0006),(rr(m,-.002,.002),rr(m,-.002,.002),.0005+k*.0009),'paper',(0,0,rr(m,-.05,.05)),b=0) for k in range(16)]; W,H=.06,.086; m.quad([(-W/2,-H/2,.0150),(W/2,-H/2,.0150),(W/2,H/2,.0150),(-W/2,H/2,.0150)],'cardback'); return m
@prop(1)
def CupRing(v): m=MB(1516); m.lathe([(.034,.0006),(.043,.0006)],40,'ringstain',cap=(0,0)); return m
DEF('ringstain','@flat',1,c='1d120c',rough=.35)
# ---------------- wall hung
@prop(2)
def HookRail(v):   # board with forged hooks, origin at board centre. v0 1.6 m 5 hooks, v1 1.0 m
    L,n=[(1.7,4),(1.05,5)][v]; m=MB(1520+v); m.plank(L,.13,.026,(0,.013,0),(pi/2,0,0),'darkplank',seg=8)
    for k in range(n): x=-L/2+.14+k*(L-.28)/(n-1); m.box((.03,.006,.10),(x,.029,.0),'iron',b=.002); m.tube([(x,.03,-.02),(x,.06,-.05),(x,.095,-.035),(x,.10,.0)],.006,'iron',8,4); m.tube([(x,.03,.03),(x,.07,.05),(x,.115,.10)],.006,'iron',8,4); m.lathe([(.001,0),(.010,.004),(.010,.012),(.001,.016)],10,'iron',(x,.115,.095))
    return m
@prop(2)
def StrapHung(v):   # webbing belt folded over a hook, origin at hook
    m=MB(1530+v); L=[1.0,.85][v]
    for s,l in((-1,L),(1,L*.86)): m.grid(lambda u,q:((u-.5)*.055+s*.018*min(1,q*3)+.012*math.sin(q*5+s),.018+.012*s+.006*math.sin(q*9),.02-l*q),4,30,'strap',uv=lambda u,q,p:(u*.1,q*l/.5),two=0); m.grid(lambda u,q:((.5-u)*.055+s*.018*min(1,q*3)+.012*math.sin(q*5+s),.014+.012*s+.006*math.sin(q*9),.02-l*q),4,30,'strap',uv=lambda u,q,p:(u*.1,q*l/.5))
    for z,s in((-.55*L,-1),(-.80*L,1)): m.push((s*.018+.012*math.sin(-z/L*5+s),.034+.012*s,z)); [m.box((.07,.006,.008),(0,0,e),'steel',b=.002) for e in(-.025,0,.025)]; [m.box((.008,.006,.058),(e,0,0),'steel',b=.002) for e in(-.033,.033)]; m.pop()
    return m
@prop(1)
def Satchel(v):   # canvas bag hanging from its strap, origin at hook
    m=MB(1540); W,H,D=.32,.27,.11; z0=-.62
    def body(u,w):
        a=2*pi*u; k=(abs(math.cos(a))**4.5+abs(math.sin(a))**4.5)**(-1/4.5); b=.94+.10*math.sin(pi*w)+.03*_mn.noise(Vector((math.cos(a)*2,math.sin(a)*2,w*3))); return (W/2*k*b*math.cos(a),D/2+.012+D/2*k*b*math.sin(a),z0+H*w+.004*math.sin(3*a))
    m.grid(body,48,16,'canvas',uv=lambda u,w,p:(u*1.7,w*.55)); q=[body(k/48,0) for k in range(48)]; m.raw(q,[tuple(range(48))[::-1]],'canvas'); q=[body(k/48,1) for k in range(48)]; m.raw(q,[tuple(range(48))],'canvas')
    def flap(u,q): y=D+.024+.006*math.sin(q*3); return ((u-.5)*(W+.02)*(1-.03*q),(.01+(y-.01)*min(1,q*3.2)),z0+H+.008-(max(0,q-.31)*.26)+.004*math.sin(u*9)) 
    m.grid(flap,24,18,'canvas',uv=lambda u,q,p:(u*.68,q*.6)); m.grid(lambda u,q:flap(1-u,q)[:1]+(flap(1-u,q)[1]-.005,flap(1-u,q)[2]-.004),24,18,'canvas')
    for s in(-1,1): m.box((.028,.006,.20),(s*.085,D+.033,z0+.13),'strap',b=.001); m.box((.04,.008,.03),(s*.085,D+.037,z0+.10),'steel',b=.003)
    for s in(-1,1): m.grid(lambda u,q:((u-.5)*.036+s*(W/2-.01)*(1-q)**.8,.05*(1-q)+.02+.0,z0+H-.03+(-z0-H+.05)*q),3,20,'strap',uv=lambda u,q,p:(u*.08,q),two=.004); m.grid(lambda u,q:((.5-u)*.036+s*(W/2-.01)*(1-q)**.8,.046*(1-q)+.016,z0+H-.03+(-z0-H+.05)*q),3,20,'strap')
    return m
@prop(2)
def RagHung(v):   # towel bunched on a nail, origin at nail. v1 pale
    m=MB(1550+v); L=.62; mt=['cottonbrown','cottonpale'][v]
    def f(u,q): a=2*pi*u; R=.018+.075*q**.55; k=1+.38*math.sin(6*a+1.3)+.18*math.sin(11*a+q*2); return (R*1.25*k*math.cos(a),.05+R*.55*k*math.sin(a)*.9,-.0-L*q*(1+.06*math.sin(3*a)))
    m.grid(f,84,26,mt,uv=lambda u,q,p:(u*1.3,q*1.2)); m.tube([(0,0,0),(0,.05,.01),(0,.07,.03)],.004,'iron',6); m.cyl(.02,.03,(0,.05,.0),mat=mt); return m
@prop(1)
def MirrorOld(v): m=MB(1560); W,H=.34,.72; m.quad([(-W/2,.012,-H/2),(W/2,.012,-H/2),(W/2,.012,H/2),(-W/2,.012,H/2)][::-1],'mirror'); [m.box((.022,.022,H),(s*W/2,.011,0),'whitemetal',b=.004) for s in(-1,1)]; [m.box((W+.02,.022,.022),(0,.011,s*H/2),'whitemetal',b=.004) for s in(-1,1)]; return m
@prop(1)
def NoticeGhostFrame(v):   # 1.25 x .92 patch where sheets were pasted, dark tape line around it
    m=MB(1570); W,H=1.3,.92; m.box((W,.003,H),(0,.0016,0),'noticebed',b=0); [m.box((W,.005,.018),(0,.003,s*H/2),'black',b=0) for s in(-1,1)]; [m.box((.018,.005,H),(s*W/2,.003,0),'black',b=0) for s in(-1,1)]; r=m.r
    for k in range(26): w,h=rr(m,.08,.26),rr(m,.10,.34); x,z=rr(m,-W/2+w/2+.02,W/2-w/2-.02),rr(m,-H/2+h/2+.02,H/2-h/2-.02); m.box((w,.0012,h),(x,.0036+k*.00012,z),r.choice(['oldpaste','noticebed','paper2']),b=0)
    return m
DEF('noticebed','@worn',1,c='7d6a57',T='A08_Dust',chip='a99c89',wear=.7,rough=.9); DEF('oldpaste','@worn',.7,c='8f7a64',T='A08_Dust',chip='b4a793',wear=.8,rough=.9); DEF('paper2','@worn',.7,c='a89a86',T='A08_Dust',chip='7c6a58',wear=.7,rough=.9)
# ---------------- stove, scuttle, coat
@prop(1)
def PotStove(v):   # box stove on legs, straight flue with one offset, into the ceiling. floor origin, faces +Y, H = room height
    m=MB(1580); W,D=.56,.50; z0=.17; H=.66; [m.tube([(sx*.21,sy*.18,z0+.02),(sx*.24,sy*.21,.09),(sx*.245,sy*.215,0)],lambda t:.03-.008*t,'soot',10) for sx in(-1,1) for sy in(-1,1)]; rbox(m,(W,D,H),(0,0,z0+H/2),'soot',.02); rbox(m,(W+.08,D+.07,.035),(0,.0,z0+H+.01),'soot',.012); rbox(m,(W+.06,D+.05,.05),(0,0,z0+.02),'soot',.015)
    rbox(m,(.34,.03,.36),(0,D/2+.010,z0+.37),'soot',.01); m.push((0,D/2+.026,z0+.55)); m.lathe([(.165,-.01),(.165,.004),(.001,.006)],32,'soot',(0,0,-.02),(-pi/2,0,0),cap=(0,0)); m.pop()
    for k in(-1,0,1): m.box((.028,.006,.19),(k*.085,D/2+.030,z0+.40),'black',b=.0); m.box((.020,.003,.17),(k*.085,D/2+.028,z0+.39),'embr',b=0); [m.box((.012,.016,.22),(k*.085+e*.022,D/2+.028,z0+.40),'soot',b=.004) for e in(-1,1)]
    for z in(z0+.25,z0+.48): m.cyl(.013,.07,(-.185,D/2+.02,z),mat='iron'); 
    m.tube([(.17,D/2+.02,z0+.40),(.19,D/2+.055,z0+.40),(.19,D/2+.06,z0+.33)],.008,'iron',8); rbox(m,(.40,.02,.05),(0,D/2+.008,z0+.12),'soot',.006)
    fy=-.06; m.tube([(0,fy,z0+H),(0,fy,1.55),(0,fy,1.90),(-.02,fy-.02,2.02),(-.10,fy-.08,2.20),(-.13,fy-.10,2.34),(-.13,fy-.10,3.2)],.085,'soot',28,3); [m.lathe([(.086,0),(.094,.006),(.094,.03),(.086,.036)],28,'soot',(x,y,z),cap=(0,0)) for x,y,z in((0,fy,z0+H+.03),(0,fy,1.42),(0,fy,1.86),(-.13,fy-.10,2.40),(-.13,fy-.10,2.86))]; return m
@prop(1)
def AshBucket(v): m=MB(1590); m.lathe([(.11,0),(.115,.005),(.15,.30),(.156,.305),(.148,.302),(.112,.012),(.001,.012)],32,'soot',cap=(1,0),dent=.01); m.tube([(-.152,0,.29),(-.16,.05,.25),(-.10,.14,.21),(0,.17,.20),(.10,.14,.21),(.16,.05,.25),(.152,0,.29)],.004,'iron',8,4); return m
@prop(2)
def Bucket(v):   # galvanised pail .29 high. v1 handle up
    m=MB(1595+v); m.lathe([(.10,0),(.105,.006),(.145,.285),(.151,.29),(.143,.288),(.102,.012),(.001,.012)],36,'galv',cap=(1,0),dent=.008); [m.lathe([(.105+.04*z/.285+.001,z),(.105+.04*z/.285+.005,z+.006),(.105+.04*z/.285+.001,z+.012)],36,'galv',cap=(0,0)) for z in(.09,.20)]; [m.box((.006,.03,.045),(s*.147,0,.265),'galv',b=.002) for s in(-1,1)]
    a=0 if v else 1.35; m.tube([(.15*math.cos(t),.15*math.sin(t)*math.sin(a) ,.27+.15*math.sin(t)*math.cos(a)) for t in np.linspace(0,pi,13)],.0035,'steel',8,2); return m
@prop(1)
def FireTools(v): m=MB(1600); m.tube([(0,0,.03),(.0,.10,.92)],.006,'iron',8,1); m.tube([(0,.10,.92),(.02,.105,.95),(0,.11,.98),(-.02,.105,.95),(0,.10,.92)],.005,'iron',8,3); m.grid(lambda u,q:((u-.5)*.12,-.02+.05*q+.03*(2*u-1)**2,.0+.2*q),8,6,'iron',two=.003); m.grid(lambda u,q:((.5-u)*.12,-.016+.05*q+.03*(2*u-1)**2,.0+.2*q),8,6,'iron'); m.tube([(.10,.02,.0),(.06,.12,.88),(.05,.12,.92)],.005,'iron',8,1); return m
def _coat():
    """greatcoat thrown over a chair back: cloth solver over the chair, collar and buttons added"""
    ch=P('SlatChair',0).copy(); k=MB(1); k.box((.44,.07,.10),(0,-.262,.85),'black',b=.03); k.box((.42,.05,.4),(0,-.222,.62),'black',b=.02); k.box((.44,.42,.06),(0,0,.44),'black',b=.02); k.box((3,3,.02),(0,0,-.01),'black',b=0)
    f=lambda u,v:((u-.5)*1.02*(1-.22*abs(2*v-1)**1.5)+.02*math.sin(v*7),-.95+1.32*v,1.00+.012*math.sin(u*9)*math.sin(v*8))
    return simcloth('SM_CoatDraped',f,64,80,'coat',[k],frames=42,thick=.007,quality=6,stiff=1.2,mass=.55,uvs=lambda u,v,p:(u*2,v*2.6))
@prop(1)
def CoatDraped(v): return _coat()
@prop(1)
def CoatTrim(v):   # collar and buttons, sits on CoatDraped
    m=MB(1610); 
    for s in(-1,1): m.grid(lambda u,q:(s*(.02+.17*u),-.345-.035*q-.02*math.sin(u*pi),.915+.02*math.sin(u*3)-.115*q*(1-.4*u)),14,8,'coat',uv=lambda u,q,p:(u*.4,q*.25),two=0); m.grid(lambda u,q:(s*(.02+.17*(1-u)),-.345-.035*q-.02*math.sin(u*pi),.915+.02*math.sin((1-u)*3)-.115*q*(1-.4*(1-u))),14,8,'coat',uv=lambda u,q,p:(u*.4,q*.25))
    [m.lathe([(.001,.007),(.008,.006),(.0125,.002),(.0125,0)][::-1],18,'brass',(-.05,-.372-.012*k,.74-.125*k),(pi/2,0,0),cap=(0,0)) for k in range(3)]; return m
# ---------------- plumbing
def tap(m,p,L=.12): m.push(p); m.cyl(.022,.012,(0,.006,0),(pi/2,0,0),'brass'); m.tube([(0,0,0),(0,L*.7,0),(0,L,-.01),(0,L+.012,-.05)],.0105,'steel',10,4); m.cyl(.014,.05,(0,L*.45,.02),mat='steel'); m.tube([(-.03,L*.45,.055),(0,L*.45,.05),(.03,L*.45,.055)],.0055,'steel',8,2); m.pop()
@prop(2)
def BasinWall(v):   # white basin on iron brackets, rim at .82, wall y=0. v1 rust-streaked with dripping tap
    m=MB(1620+v); W,D=.56,.42
    def f(u,w):
        a=2*pi*u; k=(abs(math.cos(a))**4+abs(math.sin(a))**4)**(-.25); q=[(.42,-.17),(.80,-.13),(.97,-.045),(1.,-.006),(.985,0),(.86,-.002),(.80,-.02),(.66,-.10),(.40,-.125),(.03,-.128)]; t=w*9; i=min(int(t),8); g=t-i; s=q[i][0]*(1-g)+q[i+1][0]*g; z=q[i][1]*(1-g)+q[i+1][1]*g; return (W/2*k*s*math.cos(a),D/2+.01+D/2*k*s*math.sin(a),.82+z)
    m.grid(f,72,36,'porcelain',uv=lambda u,w,p:(p[0]*2,p[2]*2+w)); m.box((W*.9,.05,.05),(0,.03,.83),'porcelain',b=.015); m.lathe([(.022,0),(.022,.003),(.001,.003)],20,'steel',(0,D/2,.694),cap=(0,0)); m.tube([(0,D/2,.69),(0,D/2,.60),(0,D/2-.03,.55),(0,D/2-.10,.56),(0,.0,.57)],.019,'pipe',12,3)
    for s in(-1,1): m.box((.03,D-.06,.03),(s*.2,D/2-.02,.655),'iron',b=.003); m.push((s*.2,.17,.54),(-.72,0,0)); m.box((.022,.42,.012),(0,0,0),'iron',b=.002); m.pop(); m.box((.03,.01,.34),(s*.2,.006,.52),'iron',b=.002)
    m.cyl(.03,.02,(0,.055,.86),mat='steel'); m.tube([(0,.055,.86),(0,.055,.95),(0,.075,.975),(0,.14,.975),(0,.165,.94)],.011,'steel',10,4); m.cyl(.013,.03,(0,.055,.985),mat='steel'); m.tube([(-.035,.055,1.005),(.035,.055,1.005)],.006,'steel',8,1); v and m.rod((0,.165,.70),(0,.165,.94),.0012,'water'); return m
@prop(1)
def SoilStack(v):   # cast stack floor to ceiling with one rag-wrapped joint, side branch along +X
    m=MB(1630); m.cyl(.058,3.1,(0,.09,1.55),mat='soot',seg=24); [m.lathe([(.060,0),(.078,.008),(.078,.07),(.062,.09)],24,'soot',(0,.09,z),cap=(0,0)) for z in(.08,.55,1.55,2.55)]; [m.lathe([(.06+.018*math.sin(pi*k/12)+rr(m,0,.012),1.72+k*.035),(.064+.018*math.sin(pi*k/12)+rr(m,0,.014),1.74+k*.035)],24,'ragwrap',(0,.09,0),dent=.05) for k in range(12)]; m.lathe([(.062,1.71),(.082,1.75),(.085,1.95),(.08,2.12),(.062,2.16)],24,'ragwrap',(0,.09,0),dent=.05,cap=(0,0)); m.tube([(0,.09,.36),(.10,.09,.36),(1.75,.09,.36)],.045,'soot',18,1); [m.lathe([(.046,0),(.060,.006),(.060,.05),(.046,.06)],18,'soot',(x,.09,.36),(0,pi/2,0),cap=(0,0)) for x in(.12,1.0)]; return m
@prop(1)
def StallFrame(v):   # toilet partition front for two stalls, along X 2.5 m, doors hung separately. floor origin at front line
    m=MB(1640); H=2.15; [m.plank(H,.10,.07,(x,0,H/2),(0,pi/2,0),'stallgrey',seg=6) for x in(-1.22,-.98 if 0 else -1.05,.0,.17,1.18)]; m.plank(2.5,.13,.05,(0,0,H-.05),(pi/2,0,0),'stallgrey',seg=10); [m.plank(2.0,1.35/9-.004,.022,(x,.06+.075+i*.15,.20+1.0),(0,pi/2,0),'stallgrey',seg=5) for x in(-1.20,.09,1.20) for i in range(9)]; return m
@prop(2)
def PlankDoor(v):   # stall door .86 x 1.9, hinge at x=0, bottom .14 off floor
    m=MB(1650+v); W,H,z0=.86,1.92,.13; n=6; [m.plank(H,W/n-.003,.024,((i+.5)*W/n,0,z0+H/2+(rr(m,-.012,.012))),(0,-pi/2,-pi/2),'stallgrey',seg=8) for i in range(n)]; [m.plank(W-.01,.12,.022,(W/2,s*.022,z),(pi/2,0,0),'stallgrey',seg=5) for z in(.36,1.06,1.86) for s in(-1,)]
    [m.box((.05,.012,.10),(.02,-.036,z),'iron',b=.003) for z in(.36,1.86)]; 
    if v==0: m.tube([(W-.10,-.036,1.10),(W-.10,-.075,1.09),(W-.10,-.075,.94),(W-.10,-.036,.93)],.008,'iron',8,3)
    else: m.box((.16,.02,.10),(W-.10,-.045,1.10),'planks',b=.003); m.cyl(.008,.17,(W-.08,-.065,1.11),(0,pi/2,0),'steel'); m.box((.03,.02,.04),(W-.13,-.06,1.11),'steel',b=.003); m.box((.03,.02,.04),(W-.05,-.06,1.11),'steel',b=.003)
    return m
@prop(1)
def TinPail(v): m=MB(1660); m.lathe([(.075,0),(.078,.006),(.078,.03),(.080,.034),(.078,.038),(.079,.09),(.081,.094),(.079,.098),(.080,.17),(.084,.175),(.077,.172),(.075,.008),(.001,.008)],32,'galv',cap=(1,0),dent=.01); return m
# ---------------- bars, mesh, counter
def bars(m,x0,x1,z0,z1,rails,st=.115,r=.0095,fr=.03,y=0):
    n=max(1,round((x1-x0)/st)); [m.cyl(r,z1-z0,(x0+(i+.5)*(x1-x0)/n,y,(z0+z1)/2),mat='iron',seg=10) for i in range(n)]; [m.box((x1-x0,.012,.042),(( x0+x1)/2,y,z),'iron',b=.002) for z in rails]
@prop(1)
def BarScreen(v):   # intake screen 4.0 m wide x 3.1, opening 1.0 m at x 1.0..2.0 (centre origin), overhead bars
    m=MB(1670); H=3.1; bars(m,-2.6,-.05,.06,2.72,(.42,1.10,2.30)); bars(m,-2.6,1.45,2.72,H,()); m.box((4.05,.05,.05),(-.575,0,2.72),'iron',b=.003); m.box((2.6,.05,.05),(-1.32,0,.04),'iron',b=.003); [m.box((.07,.07,H),(x,0,H/2),'iron',b=.004) for x in(-2.6,0,1.45)]; return m
@prop(1)
def BarGateLeaf(v):   # 1.38 x 2.6 leaf, hinge x=0
    m=MB(1675); W,H=1.36,2.62; [m.box((.05,.05,H),(x,0,.05+H/2),'iron',b=.003) for x in(.025,W-.025)]; [m.box((W,.05,.05),(W/2,0,z),'iron',b=.003) for z in(.075,H+.025)]; bars(m,.05,W-.05,.08,H,(.42,1.05,1.9)); rbox(m,(.20,.07,.24),(W-.13,0,1.14),'iron',.005); m.cyl(.012,.02,(W-.13,-.04,1.12),(pi/2,0,0),'black'); [m.cyl(.022,.12,(-.012,0,z),mat='iron') for z in(.4,1.3,2.3)]; return m
@prop(1)
def Counter(v):   # reception counter 4.4 x .75 x 1.08, boarded, public side +Y, broken corner at -X
    m=MB(1680); L,D,H=4.6,.78,1.08; n=4; [m.plank(L,D/n-.002,.045,(0,-D/2+(i+.5)*D/n,H-.022),mat='deskwood',seg=30) for i in range(n)]; m.tube([(-L/2,D/2,H-.022),(L/2,D/2,H-.022)],.0225,'deskwood',12,1); nb=int(L/.098); [m.plank(H-.05,.096,.018,(-L/2+.02+(i+.5)*(L-.04)/nb,D/2-.07,(H-.05)/2),(pi/2,pi/2,0),'paneldado',seg=6,b=.004) for i in range(nb)]; ne=7; [m.plank(H-.05,(D-.10)/ne-.002,.018,(-L/2+.03,-D/2+.04+(i+.5)*(D-.10)/ne,(H-.05)/2),(0,pi/2,0),'paneldado',seg=6,b=.004) for i in range(ne)]
    for k in range(16): h=rr(m,.10,.45); m.plank(h,rr(m,.012,.035),.008,(-L/2+.02+rr(m,-.02,.09),D/2-.05+rr(m,0,.02),H-.05-h/2-rr(m,0,.12)),(rr(m,-.12,.12)+pi/2,pi/2+rr(m,-.12,.12),0),'planks',seg=3,warp=.004)
    m.box((L-.04,.03,.12),(0,D/2-.06,.06),'darkplank',b=.004); return m
def wiremesh(m,x0,x1,z0,z1,y=0,s=.055,r=.0016): 
    for i in range(int((x1-x0)/s)+1): m.rod((x0+i*s,y,z0),(x0+i*s,y,z1),r,'iron',5)
    for j in range(int((z1-z0)/s)+1): m.rod((x0,y+.003,z0+j*s),(x1,y+.003,z0+j*s),r,'iron',5)
@prop(1)
def CounterScreen(v):   # mesh screen standing on the counter to the ceiling, hatch 1.0 m. origin on counter top centre
    m=MB(1690); L,H=4.6,2.02; xs=[-2.28,-1.0,.05,1.15,2.28]; [m.box((.05,.05,H),(x,0,H/2),'iron',b=.003) for x in xs]; [m.box((L,.045,.045),(0,0,z),'iron',b=.003) for z in(H-.02,)]; wiremesh(m,-2.28,-1.0,.03,H); wiremesh(m,-1.0,.05,.95,H) ; wiremesh(m,.05,2.28,.03,H); m.box((1.0,.045,.045),(-.47,0,.95),'iron',b=.003); [m.box((1.2,.04,.04),(x,0,.02),'iron',b=.003) for x in(-1.65,.6,1.7)]; m.box((L,.03,.03),(0,0,1.30),'iron',b=.002); m.quad([(-.98,-.02,.42),(.03,-.02,.42),(.03,-.02,.93),(-.98,-.02,.93)],'dirtyglass'); m.quad([(-.98,-.02,.42),(.03,-.02,.42),(.03,-.02,.93),(-.98,-.02,.93)][::-1],'dirtyglass'); return m
DEF('dirtyglass','@flat',1,c='8f9791',rough=.4,trans=.4,alpha=.55,ior=1.05)
@prop(1)
def QueueRail(v):   # 3.4 m pipe rail with posts, along X
    m=MB(1700); m.tube([(-1.7,0,.0),(-1.7,0,.88),(-1.62,0,.95),(1.62,0,.95),(1.7,0,.88),(1.7,0,0)],.027,'whitemetal',16,2); [m.cyl(.022,.95,(x,0,.475),mat='whitemetal') for x in(-.55,.6)]; [m.cyl(.065,.012,(x,0,.006),mat='iron') for x in(-1.7,-.55,.6,1.7)]; return m
@prop(1)
def TypewriterOld(v):
    m=MB(1710); m.box((.36,.34,.03),(0,0,.025),'bakelite',b=.01); m.box((.34,.15,.14),(0,.08,.11),'bakelite',b=.02); m.box((.10,.10,.06),(-.11,.04,.19),'bakelite',b=.02); m.box((.10,.10,.06),(.11,.04,.19),'bakelite',b=.02); m.cyl(.022,.40,(0,.13,.205),(0,pi/2,0),'rubber',24); [m.cyl(.026,.02,(s*.215,.13,.205),(0,pi/2,0),'bakelite') for s in(-1,1)]; m.box((.43,.05,.02),(0,.16,.175),'steel',b=.004); m.tube([(-.21,.12,.22),(-.25,.08,.25),(-.26,.05,.25)],.004,'steel',8)
    for r_ in range(4): 
        for k in range(11): x=-.15+k*.029+r_*.006; y=-.14+r_*.032; z=.055+r_*.018; m.cyl(.0095,.004,(x,y,z),(.2,0,0),'bakelite',14); m.lathe([(.0075,.0025),(.001,.0027)],12,'paper',(x,y,z),(.2,0,0),cap=(0,0)); m.rod((x,y,z),(x*.8,y+.07,z-.02),.0014,'steel',5)
    m.cyl(.007,.18,(.0,-.165,.045),(0,pi/2,0),'bakelite'); [m.tube([(.10*math.sin(a),.02,.12),(.05*math.sin(a),.07-.03*math.cos(a),.175)],.0015,'steel',5,1) for a in np.linspace(-1.2,1.2,22)]; m.box((.20,.001,.16),(0,.145,.29),'paper',(-.25,0,0),b=0); return m
@prop(1)
def SlotDrain(v): m=MB(1720); [m.box((.46,.018,.018),(0,-.14+k*.04,.004),'iron',b=.002) for k in range(8)]; [m.box((.02,.32,.02),(s*.235,0,.004),'iron',b=.002) for s in(-1,1)]; m.box((.46,.30,.002),(0,0,-.012),'black',b=0); return m

@prop(3)
def RadPanel(v):   # column radiator 1.05 m, two pipes. wall y=0. v1 1.3 m
    m=MB(1730+v); n=[13,16,13][v]; rp='radpaint' if v<2 else 'radbrown'; p=.078
    for i in range(n):
        x=(i-(n-1)/2)*p; 
        for y in(.075,.125,.175): m.lathe([(.012,.13),(.019,.15),(.0165,.19),(.0165,.70),(.019,.74),(.012,.76)],10,rp,(x,y,0),cap=(0,0))
        for z in(.145,.745): m.box((.066,.15,.055),(x,.125,z),rp,b=.022)
        if i in(0,n-1): [m.lathe([(.024,0),(.017,.03),(.018,.14)],10,rp,(x,y,0)) for y in(.075,.175)]
    e=(n-1)/2*p; m.tube([(-e,.125,.735),(-e-.12,.125,.735),(-e-.16,.09,.735),(-e-.32,.07,.735)],.015,rp,12,3); m.cyl(.028,.05,(-e-.07,.125,.735),(0,pi/2,0),'brass'); m.tube([(e,.125,.155),(e+.12,.125,.155),(e+.2,.07,.155),(e+.32,.07,.155)],.015,rp,12,3); return m
@prop(2)
def BootPair(v):   # laced leather boots standing side by side, toes +Y. v1 stuffed with straw
    m=MB(1740+v)
    for s in(-1,1):
        m.push((s*.075,rr(m,-.02,.02),0),(0,0,-s*.10+rr(m,-.08,.08)))
        def f(u,w,s=s):   # w: sole edge -> vamp -> shaft top
            a=2*pi*u; c,q=math.cos(a),math.sin(a); K=[(.050,.145,.02,.018),(.053,.150,.02,.035),(.050,.142,.018,.060),(.046,.115,.0,.085),(.043,.080,-.035,.110),(.043,.062,-.058,.145),(.046,.062,-.062,.20),(.050,.066,-.065,.27),(.052,.068,-.066,.285)]; t=w*(len(K)-1); i=min(int(t),len(K)-2); g=t-i; g=g*g*(3-2*g); A,B,o,z=[K[i][j]*(1-g)+K[i+1][j]*g for j in range(4)]; n=.004*_mn.noise(Vector((c*2+s,q*2,z*30)))+.003*math.sin(z*160)*(1 if .11<z<.2 else 0)*max(0,q)
            return ((A+n)*c*(1-.18*max(0,q)**3),o+(B+n)*q,z)
        m.grid(f,36,26,'bootleather',uv=lambda u,w,p:(u*.6,w*.8)); q=[(x*1.06,y*1.03+.001,.017) for x,y,z in[f(k/36,0) for k in range(36)]]; b=[(x,y,0) for x,y,z in q]; m.raw(b+q,[(k,(k+1)%36,(k+1)%36+36,k+36) for k in range(36)]+[tuple(range(36))[::-1],tuple(range(36,72))],'rubber'); q=[f(k/36,1) for k in range(36)]; m.raw([(x*.92,y*.94-.003,.262) for x,y,z in q],[tuple(range(36))],'black')
        for k in range(6): z=.105+k*.027; y=.055-.0+(.03 if k==0 else 0)-min(k,2)*.018; [m.tube([(-.02,y,z),(0,y+.007,z+.008),(.02,y,z+.016)],.0018,'rubber',5,2),m.tube([(.02,y,z),(0,y+.007,z+.008),(-.02,y,z+.016)],.0018,'rubber',5,2)]
        if v: strawblades(m,70,lambda r:((r.uniform(-.035,.035),-.065+r.uniform(-.045,.045),.27+r.uniform(0,.03)),(r.uniform(-.7,.7),r.uniform(-1.4,-.5),r.uniform(0,6))),l=(.05,.12)) if 0 else [m.rod((x:=rr(m,-.03,.03),y:=-.065+rr(m,-.04,.04),.24),(x+rr(m,-.05,.05),y+rr(m,-.05,.05),.30+rr(m,.0,.06)),.0013,'strawtick',4) for _ in range(60)]
        m.pop()
    return m
@prop(1)
def SquatPan(v):   # porcelain squat pan on a raised step, long axis X
    m=MB(1750); v!=9 and m.box((.95,.86,.14),(0,0,.07),'mortar',b=.01)
    def f(u,w):
        a=2*pi*u; e=[1,1,.95,.80,.74,.60,.30,.04][min(7,int(w*7+.01))]; z=[0,.022,.034,.030,.0,-.09,-.13,-.13][min(7,int(w*7+.01))]; k=(abs(math.cos(a))**(4 if e>.9 else 2.4)+abs(math.sin(a))**(4 if e>.9 else 2.4))**(-1/(4 if e>.9 else 2.4)); return (.29*e*k*math.cos(a),.21*e*k*(.72 if e<.85 else 1)*math.sin(a),.14+z)
    m.grid(f,56,7,'porcelain',uv=lambda u,w,p:(u*2,w)); m.lathe([(.09,.045),(.001,.045)],24,'water',cap=(0,0)); [m.box((.30,.09,.014),(.0,s*.155,.178),'porcelain',b=.006) for s in(-1,1)]; [m.box((.012,.08,.004),(-.12+k*.03,s*.155,.187),'porcelain',b=.001) for s in(-1,1) for k in range(9)]; return m
@prop(1)
def CrateOld(v):   # nailed board crate .85 x .55 x .6
    m=MB(1760); W,D,H=.85,.55,.60
    for s in(-1,1):
        for k in range(4): m.plank(W,.14,.02,(0,s*D/2,.075+k*.147),(pi/2,0,0),'greyplank',seg=6)
        for k in range(4): m.plank(D,.14,.02,(s*W/2,0,.075+k*.147),(pi/2,0,pi/2),'greyplank',seg=4)
        for x in(-W/2+.05,W/2-.05): m.plank(H,.08,.02,(x,s*(D/2+.02),H/2),(pi/2,pi/2,0),'planks',seg=4); [m.rivet((x+e,s*(D/2+.032),.075+k*.147),.004,sg=s) for k in range(4) for e in(-.02,.02)]
    [m.plank(W+.02,.107,.02,(0,-.225+k*.1125,H+.005),mat='greyplank',seg=6) for k in range(5)]; return m
