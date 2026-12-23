from p7 import *
import p7; _mn=p7._mn
@prop(1)
def HeavyLock(v):   # rim lock case with keyhole and a big pull handle, faces +Y
    m=MB(2200); m.box((.20,.05,.26),(0,.025,-.34),'doorblue',b=.005); m.box((.05,.006,.11),(0,.052,-.34),'iron',b=.002); m.box((.012,.004,.04),(0,.056,-.35),'black',b=0); [m.rivet((sx*.08,.05,-.34+sz*.11),.008) for sx in(-1,1) for sz in(-1,1)]; m.tube([(0,.0,.14),(0,.055,.14),(0,.075,.11),(0,.075,-.09),(0,.055,-.12),(0,0,-.12)],.013,'iron',12,3); [m.box((.05,.012,.08),(0,.006,z),'iron',b=.003) for z in(.14,-.12)]; return m
@prop(2)
def DoorSlot(v): m=MB(2205+v); w,h=[(.22,.055),(.20,.24)][v]; m.box((w+.05,.014,h+.05),(0,0,0),'doornavy',b=.003); m.box((w,.004,h),(0,.009,0),'panelit' if v==0 else 'black',b=0); v and [m.cyl(.006,h,(-w/2+.03+k*.047,.012,0),mat='iron',seg=8) for k in range(4)]; return m
DEF('panelit','@flat',1,c='a9b4c0',emit=1.4); DEF('warmdim','@flat',1,c='8d7462',emit=.32)
@prop(1)
def BackGlow(v): m=MB(1); m.quad([(-.5,.034,-.5),(.5,.034,-.5),(.5,.034,.5),(-.5,.034,.5)][::-1],'warmdim'); return m
@prop(1)
def BackDark(v): m=MB(1); m.quad([(-.5,.032,-.5),(.5,.032,-.5),(.5,.032,.5),(-.5,.032,.5)][::-1],'black'); return m
@prop(1)
def SinkConc(v):   # single deep sink on two slab legs, 1.35 x .62 x .88, wall y=0
    m=MB(2210); m.push((0,0,.50)); tub(m,1.35,.62,.38,.08,.27,'stone',water=.03); m.pop(); [m.box((.13,.52,.50),(s*.52,.29,.25),'stone',b=.012) for s in(-1,1)]; tap(m,(.1,0,1.12),.15); m.tube([(0,.3,.5),(0,.3,.30),(0,.2,.22),(0,.02,.22)],.022,'pipe',10,3); return m
@prop(1)
def LockerDoorLoose(v):   # narrow locker leaf off its hinges, origin at foot, faces +Y
    m=MB(2215); m.box((.35,.02,1.68),(0,0,.84),'green',b=.004); [m.box((.14,.014,.005),(0,.012,zz+k*.036),'green',(-.5,0,0),b=.0015) for zz in(1.42,.16) for k in range(4)]; [m.box((.02,.03,1.66),(s*.165,-.018,.84),'green',b=.003) for s in(-1,1)]; m.box((.03,.012,.12),(.12,.014,.85),'steel',b=.003); return m
def clockface(m,R,sq=False,y=.0,t=(10,8)):
    m.lathe([(R*.93,0),(.001,.0005)],56,'dial',(0,y,0),(-pi/2,0,0),cap=(0,0)); 
    for k in range(60): a=k*pi/30; L=R*(.10 if k%5==0 else .045); m.box((R*(.028 if k%5==0 else .012),.001,L),((R*.86-L/2)*math.sin(a),y+.002,(R*.86-L/2)*math.cos(a)),'black',(0,a,0),b=0)
    h=(t[0]+t[1]/60)*pi/6; q=t[1]*pi/30; m.box((R*.05,.0015,R*.58),(-R*.22*math.sin(h),y+.004,R*.22*math.cos(h)),'black',(0,-h,0),b=0); m.box((R*.035,.0015,R*.86),(-R*.34*math.sin(q),y+.006,R*.34*math.cos(q)),'black',(0,-q,0),b=0); m.cyl(R*.05,.008,(0,y+.005,0),(pi/2,0,0),'black')
DEF('dial','@worn',.5,c='c2b795',T='A08_Dust',chip='8a7a55',wear=.3,rough=.4)
@prop(1)
def ClockSquare(v): m=MB(2220); m.box((.34,.07,.36),(0,.035,0),'darkplank',b=.012); m.box((.28,.012,.30),(0,.068,0),'black',b=.004); m.box((.26,.004,.28),(0,.074,0),'dial',b=0); clockface(m,.125,y=.078); return m
@prop(2)
def ClockRound(v): R=[.24,.20][v]; m=MB(2225+v); m.lathe([(R,0),(R*1.04,.02),(R*1.04,.05),(R*.98,.065),(R*.93,.06),(R*.93,.045)],64,'bakelite',(0,0,0),(-pi/2,0,0),cap=(1,0)); clockface(m,R,y=.048,t=[(4,25),(4,23)][v]); return m
@prop(1)
def ScreenTable(v):   # visiting table 2.1 x 1.0 along X with a framed mesh screen across the length
    m=MB(2230); L,W=2.1,1.0; boards(m,L,W,.765,.04,6,'cardwood'); leg4(m,L,W,.745,.085,'darkplank',.05); [m.plank(L-.25,.10,.028,(0,s*(W/2-.10),.68),(pi/2,0,0),'darkplank',seg=6) for s in(-1,1)]; [m.plank(W-.25,.10,.028,(s*(L/2-.10),0,.68),(pi/2,0,pi/2),'darkplank',seg=4) for s in(-1,1)]
    h=.72; x=L/2-.03; m.tube([(-x,0,.79),(-x,0,.79+h-.06),(-x+.06,0,.79+h),(x-.06,0,.79+h),(x,0,.79+h-.06),(x,0,.79)],.018,'iron',12,3); m.tube([(-x,0,.80),(x,0,.80)],.014,'iron',8,1); m.cyl(.014,h,(0,0,.79+h/2),mat='iron'); wiremesh(m,-x,x,.80,.79+h-.01,0,.032,.0013); [m.box((.05,.17,.008),(sx*x,0,.79),'iron',b=.002) for sx in(-1,1)]; m.box((.06,.22,.06),(L/2+.0,0,.755),'iron',b=.004); return m
def m_plaid(m,a='a59b90',b='7d2f33',c='5a5f6c'):
    g=NG(m); uv=g.n('ShaderNodeUVMap').outputs[0]; s=g.n('ShaderNodeSeparateXYZ'); g.l(uv,s.inputs[0]); band=lambda x,w,o:g.m('LESS_THAN',g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',g.m('ADD',g.m('MULTIPLY',x,5.),o)),.5)),w); u,v=s.outputs[0],s.outputs[1]; r=g.m('MULTIPLY',g.m('ADD',band(u,.17,0.),band(v,.17,0.)),.42); k=g.m('MULTIPLY',g.m('ADD',band(u,.035,.42),band(v,.035,.42)),.4); q=g.mix(r,hx(a),hx(b)); q=g.mix(k,q,hx(c)); q=g.mix(g.m('MULTIPLY',g.noise(6,5),.35),q,(.10,.09,.08,1)); g.done(q,.93,g.bump(g.noise(160,3),.2,.001))
KIND['@plaid']=m_plaid; DEF('checkred','@plaid',.3); DEF('checkgrey','@plaid',.3,a='a39c8c',b='6d6a60',c='4d5044')
@prop(1)
def BundleCheck(v): m=MB(2240); m.push((0,0,0),s=(1.12,1.0,1)) if 0 else None; knot(m,(0,0,0),.175,.185,'checkred'); return m
@prop(1)
def TubeHung(v):   # reflector batten on two chains, .28 drop
    m=MB(2245); m.box((1.36,.07,.05),(0,0,-.27),'enamelL',b=.005); m.raw([(-.69,-.11,-.315),(.69,-.11,-.315),(.69,-.03,-.285),(-.69,-.03,-.285),(-.69,.11,-.315),(.69,.11,-.315),(.69,.03,-.285),(-.69,.03,-.285)],[(0,1,2,3),(3,2,1,0),(5,4,7,6),(6,7,4,5)],'enamelL'); [m.cyl(.0165,1.24,(0,s*.026,-.312),(0,pi/2,0),'glowtube',12) for s in(-1,1)]; [m.box((.03,.09,.05),(e*.64,0,-.305),'whitemetal',b=.004) for e in(-1,1)]
    for e in(-.5,.5): [m.tube([(e+.006*(k%2)*math.cos(t),.006*((k+1)%2)*math.cos(t),-.012-k*.017+.011*math.sin(t)) for t in np.linspace(0,2*pi,9)[:-1]],.0018,'steel',5,1,True) for k in range(14)]; m.cyl(.03,.008,(e,0,-.004),mat='cond')
    return m
@prop(1)
def TubeCaged(v): 
    m=MB(2248); m.box((1.36,.13,.05),(0,0,-.05),'enamelL',b=.006); [m.cyl(.0165,1.24,(0,s*.03,-.105),(0,pi/2,0),'glowtube',12) for s in(-1,1)]; [m.tube([(-.67+k*.067,-.085,-.07),(-.67+k*.067,-.08,-.13),(-.67+k*.067,-.04,-.155),(-.67+k*.067,.04,-.155),(-.67+k*.067,.08,-.13),(-.67+k*.067,.085,-.07)],.0022,'steel',5,2) for k in range(21)]; [m.tube([(-.68,y,z),(.68,y,z)],.0025,'steel',5,1) for y,z in((-.085,-.08),(.085,-.08),(-.045,-.155),(0,-.157),(.045,-.155))]; return m
@prop(1)
def DialScale(v):   # counter scale with pan, dial faces +Y
    m=MB(2250); m.box((.26,.20,.03),(0,0,.018),'green',b=.01)
    m.grid(lambda u,q:((.105-.030*q**1.5)*(abs(math.cos(2*pi*u))**6+abs(math.sin(2*pi*u))**6)**(-1/6)*math.cos(2*pi*u),(.075-.02*q)*(abs(math.cos(2*pi*u))**6+abs(math.sin(2*pi*u))**6)**(-1/6)*math.sin(2*pi*u),.03+.225*q),48,12,'green',uv=lambda u,q,p:(u*.7,q*.25)); m.box((.15,.11,.012),(0,0,.255),'green',b=.004); m.lathe([(.088,0),(.092,.006),(.092,.018),(.085,.024),(.082,.018)],48,'steel',(0,.062,.145),(-pi/2+.08,0,0),cap=(1,0)); m.push((0,.082,.145),(.08,0,0)); clockface(m,.086,t=(6,0)); m.box((.003,.002,.10),(-.008,.007,.02),'black',(0,-.2,0),b=0); m.pop()
    m.cyl(.012,.05,(0,0,.285),mat='steel'); [m.rod((0,0,.29),(.07*math.cos(a),.07*math.sin(a),.315),.005,'steel') for a in np.arange(4)*pi/2]; m.lathe([(.001,.312),(.10,.314),(.148,.335),(.168,.355),(.166,.357),(.146,.339),(.10,.319),(.001,.317)],48,'steel',cap=(0,0)); return m
def crumple(m,W,D,mt,h=.03,seed=0,rise=.09,cut=.04):
    n=46; m.grid(lambda u,q:((u-.5)*W*(1+cut*math.sin(q*31+seed)),(q-.5)*D*(1+cut*math.sin(u*27+seed)),.004+rise*max(0,max(abs(2*u-1),abs(2*q-1))-.45)**1.3*(1.+.6*_mn.noise(Vector((u*3,q*3,seed))))+h*abs(_mn.noise(Vector((u*8,q*8,seed+3))))*min(1,2*max(abs(u-.5),abs(q-.5))+.1)),n,n,mt,uv=lambda u,q,p:(u,q)); m.grid(lambda u,q:((.5-u)*W*(1+cut*math.sin(q*31+seed)),(q-.5)*D*(1+cut*math.sin((1-u)*27+seed)),.003+rise*max(0,max(abs(2*u-1),abs(2*q-1))-.45)**1.3*(1.+.6*_mn.noise(Vector(((1-u)*3,q*3,seed))))+h*abs(_mn.noise(Vector(((1-u)*8,q*8,seed+3))))*min(1,2*max(abs(u-.5),abs(q-.5))+.1)),n,n,mt)
@prop(1)
def ParcelOpen(v):   # kraft paper opened round a cloth and a lunch tin
    m=MB(2255); m.push((0,.05,0)); crumple(m,.52,.42,'kraft',.06,2,.17); m.pop(); m.push((.05,-.03,.012),(0,0,.4)); crumple(m,.36,.32,'ragred',.035,7,.06); m.pop(); m.box((.19,.125,.062),(.03,.0,.055),'steel',b=.016); m.box((.196,.131,.024),(.03,.0,.088),'steel',b=.011); m.tube([(-.04,-.066,.08),(.03,-.072,.078),(.10,-.066,.08)],.003,'steel',6); return m
DEF('ragred','@worn',.5,c='8f5a45',T='G01_Rag',cloth=True)
@prop(1)
def RopeBit(v): m=MB(2258); m.tube([(-.20,.02,.007),(-.17,-.05,.007),(-.08,-.06,.007),(-.03,0,.007),(-.09,.05,.012),(-.12,-.02,.018),(-.02,-.05,.008),(.08,.01,.007),(.15,-.03,.007),(.20,-.02,.007)],.0055,'strawtick',8,7); return m
@prop(1)
def LowCrate(v):
    m=MB(2260); W,D,H=.72,.42,.38; [m.plank(W,.105,.018,(0,s*D/2,.06+k*.128),(pi/2,0,0),'greyplank',seg=6) for s in(-1,1) for k in range(3)]; [m.plank(D,.105,.018,(s*W/2,0,.06+k*.128),(pi/2,0,pi/2),'greyplank',seg=4) for s in(-1,1) for k in range(3)]; [m.box((.04,.04,H),(sx*(W/2-.03),sy*(D/2-.03),H/2),'planks',b=.003) for sx in(-1,1) for sy in(-1,1)]; [m.plank(W,.13,.015,(0,-.14+k*.14,.012),mat='greyplank',seg=4) for k in range(3)]; return m
@prop(2)
def Drum(v): m=MB(2265+v); R,H=.292,.88; m.lathe([(R,0),(R+.012,.012),(R,.025),(R,H*.32),(R+.012,H*.335),(R,H*.35),(R,H*.65),(R+.012,H*.665),(R,H*.68),(R,H-.025),(R+.012,H-.012),(R,H),(R-.012,H-.01),(R-.014,H-.025)],56,'drumpaint',dent=.004); m.lathe([(R-.012,H-.024),(.001,H-.022)],56,'drumpaint',cap=(0,0)); m.cyl(.035,.018,(.16,0,H-.012),mat='iron'); return m
DEF('drumpaint','@worn',1,c='5a625c',T='E07_Oxide',chip='5b3a26',wear=.75,rust=.8,rough=.55)
@prop(1)
def PalletFlat(v): m=MB(2270); L,W=1.6,.95; [m.plank(L,.10,.10,(0,y,.05),mat='greyplank',seg=6) for y in(-W/2+.05,0,W/2-.05)]; [m.plank(W,.13,.022,(-L/2+.07+k*(L-.14)/9,0,.111),(0,0,pi/2),'greyplank',seg=5) for k in range(10)]; return m
@prop(1)
def Scoop(v): m=MB(2275); m.grid(lambda u,q:((q-.5)*.16,.05*math.cos(pi*u)*(1-.15*q),.05-.05*math.sin(pi*u)*(1-.1*q)),18,8,'galv',two=.0015); m.grid(lambda u,q:((q-.5)*.16,-.05*math.cos(pi*u)*(1-.15*q),.0515-.05*math.sin(pi*u)*(1-.1*q)),18,8,'galv'); m.lathe([(.05,0),(.001,.001)],18,'galv',(-.08,0,.045),(0,-pi/2,0),cap=(0,0)); m.tube([(-.08,0,.04),(-.13,0,.06),(-.20,0,.09)],.012,'planks',10); return m
@prop(1)
def BunkRack(v):   # heavy timber store rack 1.4 wide (x) x 2.1 deep (y), four levels, 2.6 m high
    m=MB(2280); W,L,H=1.4,2.1,2.62; [m.plank(H,.13,.12,(sx*(W/2-.06),sy*(L/2-.06),H/2),(0,pi/2,0),'darkplank',seg=8,b=.006) for sx in(-1,1) for sy in(-1,1)]
    for z in(.28,.92,1.55,2.18): [m.plank(L-.0,.12,.05,(s*(W/2-.0),0,z),(pi/2,0,pi/2),'darkplank',seg=8) for s in(-1,1)]; [m.plank(W,.12,.05,(0,s*(L/2-.0),z),(pi/2,0,0),'darkplank',seg=6) for s in(-1,1)]; [m.plank(L-.05,.215,.028,(-W/2+.13+k*.228,0,z+.075),(0,0,pi/2),'darkplank',seg=8) for k in range(6)]
    return m
@prop(1)
def ColdDoor(v):   # insulated door 1.3 x 2.2 with frost gasket, strap hinges at +X, lever at -X. wall y=0
    m=MB(2290); W,H=1.3,2.2; m.box((W+.20,.05,H+.12),(0,.025,H/2+.04),'whitemetal',b=.01); m.box((W,.11,H),(0,.085,H/2+.02),'coldskin',b=.012); m.tube([(-W/2-.02,.09,.02),(-W/2-.02,.09,H+.04),(W/2+.02,.09,H+.04),(W/2+.02,.09,.02)],lambda t:.034+.006*math.sin(t*90),'gasket',12,20)
    for z in(.42,1.80): m.box((.30,.022,.09),(W/2-.10,.152,z),'steel',b=.005); m.cyl(.026,.16,(W/2+.075,.145,z),mat='steel'); [m.rivet((W/2-.22+k*.07,.163,z),.010) for k in range(3)]; m.box((.10,.07,.13),(W/2+.11,.10,z),'steel',b=.008)
    m.box((.16,.03,.12),(-W/2+.09,.155,1.12),'steel',b=.006); m.tube([(-W/2-.05,.19,1.14),(-W/2+.06,.20,1.13),(-W/2+.26,.20,1.10)],.014,'steel',12); m.box((.07,.10,.12),(-W/2-.07,.12,1.12),'steel',b=.008); [m.rivet((-W/2+.04+k*(W-.08)/9,.141,z),.007) for k in range(10) for z in(.07,H-.03)]; return m
DEF('coldskin','@worn',1,c='a0a4a6',T='E06_Galvanized',chip='5c4635',wear=.28,rust=.25,rough=.34,met=.55); DEF('gasket','@worn',.4,c='a59a80',T='G07_Cotton',chip='6d634d',wear=.5,rough=.85)
@prop(1)
def SteelShelf(v):   # painted angle-iron rack 1.7 x .75 x 1.95, four trays. wall y=0
    m=MB(2300); W,D,H=1.7,.78,1.95; [m.box((.06,.06,H),(sx*(W/2-.03),y,H/2),'racksteel',b=.004) for sx in(-1,1) for y in(.04,D-.03)]; [(m.box((W,D,.006),(0,D/2,z),'racksteel',b=0),[m.box((W,.006,.06),(0,y,z-.03),'racksteel',b=.001) for y in(.004,D)],[m.box((.006,D,.06),(s*W/2,D/2,z-.03),'racksteel',b=.001) for s in(-1,1)]) for z in(.16,.62,1.18,H)]; return m
@prop(1)
def JarCrock(v): m=MB(2305); m.lathe([(.10,0),(.13,.01),(.165,.09),(.17,.17),(.155,.235),(.13,.255),(.135,.265),(.125,.27)],48,'enamelL',cap=(1,0)); m.lathe([(.14,.268),(.143,.278),(.12,.30),(.05,.315),(.02,.32),(.016,.335),(.024,.35),(.001,.36)],48,'enamelL',cap=(1,0)); return m
@prop(1)
def VegCrate(v):   # field crate 1.0 x .62 x .42 on straw with cabbage and radishes
    m=MB(2310); W,D,H=1.05,.62,.42; [m.plank(W,.10,.022,(0,s*D/2,.06+k*.128),(pi/2,0,0),'greyplank',seg=8) for s in(-1,1) for k in range(3)]; [m.plank(D,.10,.022,(s*W/2,0,.06+k*.128),(pi/2,0,pi/2),'greyplank',seg=6) for s in(-1,1) for k in range(3)]; [m.box((.05,.05,H),(sx*(W/2-.04),sy*(D/2-.04),H/2),'planks',b=.004) for sx in(-1,1) for sy in(-1,1)]; m.box((W,D,.02),(0,0,.02),'greyplank',b=0); m.grid(lambda u,q:((u-.5)*(W-.04),(q-.5)*(D-.04),.15+.03*_mn.noise(Vector((u*6,q*5,1)))),30,20,'strawtick'); r=m.r
    for _ in range(900): x,y=rr(m,-W/2+.05,W/2-.05),rr(m,-D/2+.05,D/2-.05); a=rr(m,0,6.3); l=rr(m,.04,.10); m.rod((x,y,.155+rr(m,0,.02)),(x+l*math.cos(a),y+l*math.sin(a),.16+rr(m,0,.035)),.0011,'strawtick',4)
    for nm,p,rz in(('CabbageHead',(-.22,-.05,.16),.2),('Radish',(.12,-.12,.175),.45),('Radish',(.12,.02,.18),.62),('CabbageLeaf',(-.05,.12,.17),2.)):
        me=P(nm,0); V=[tuple(q.co) for q in me.vertices]; U=me.uv_layers[0].data; T=TR(p,(0,0,rz)); base=m.n
        for mi_,mt in enumerate(me.materials):
            fs=[pl for pl in me.polygons if pl.material_index==mi_]
            for pl in fs: m.raw([V[i] for i in pl.vertices],[tuple(range(len(pl.vertices)))],mt.name[2:],uv=[tuple(U[l].uv) for l in pl.loop_indices],T=T)
    return m
@prop(1)
def MeatHooks(v):   # ceiling rail 2.6 m with S hooks, origin at ceiling
    m=MB(2320); z=-.16; m.box((2.9,.035,.07),(0,0,z),'iron',b=.004); [m.box((.03,.03,.16),(x,0,z/2),'iron',b=.003) for x in(-1.2,.0,1.2)]
    for x,s in((-.95,1.),(-.55,1.2),(-.30,.75),(.05,1.3),(.42,1.15)): m.tube([(x+.04*s,.0,z-.05*s),(x+.03*s,.01,z+.045),(x-.03*s,-.01,z+.045),(x-.025*s,.03,z-.06*s),(x+.01*s,.02,z-.14*s),(x+.045*s,.02,z-.19*s),(x+.02*s,.02,z-.24*s),(x-.035*s,.02,z-.21*s),(x-.045*s,.02,z-.17*s)],lambda t:.0105*(1-.75*max(0,t-.85)/.15),'steel',10,5)
    return m
@prop(1)
def SinkLegs(v):   # chipped enamel sink on slab legs, wall y=0
    m=MB(2325); m.push((0,0,.60)); tub(m,.78,.46,.20,.035,.15,'enamelL'); m.pop(); m.box((.80,.05,.14),(0,.03,.86),'enamelL',b=.015); [m.box((.08,.36,.60),(s*.31,.22,.30),'stone',b=.008) for s in(-1,1)]; m.tube([(0,.22,.60),(0,.22,.42),(.05,.22,.34),(.10,.22,.40),(.12,.16,.44),(.12,.02,.44)],.022,'pipe',12,4); m.tube([(0,.22,.42),(0,.22,0)],.02,'pipe',10,1); tap(m,(0,0,1.02),.13); return m
@prop(3)
def Dustbin(v):   # ribbed galvanised bin .52 dia x .72. v0 lidded, v1 open with peelings, v2 rusted barrel
    m=MB(2330+v); R,H=.26,.74; mt='binzinc' if v<2 else 'drumpaint'; m.lathe([(R*.88,0),(R*.90,.02),(R*.93,H*.30),(R*.945+.012,H*.32),(R*.935,H*.34),(R*.97,H*.68),(R*.985+.012,H*.70),(R*.975,H*.72),(R,H-.02),(R+.014,H-.01),(R+.012,H)],56,mt,cap=(1,0),dent=[.012,.010,.006][v])
    m.lathe([(R*.99,H-.004),(R*.9,.05),(.001,.05)],48,mt,cap=(0,0)); [m.tube([(s*(R*.98),-.07,H*.80),(s*(R*.98+.045),-.06,H*.78),(s*(R*.98+.045),.06,H*.78),(s*(R*.98),.07,H*.80)],.007,'steel',8) for s in(-1,1)]
    if v==0: m.lathe([(R+.026,H-.035),(R+.028,H+.004),(R+.01,H+.014),(R*.85,H+.035),(R*.3,H+.07),(.001,H+.072)],56,mt,cap=(0,0),dent=.006); m.tube([(-.07,0,H+.066),(-.07,0,H+.11),(-.04,0,H+.125),(.04,0,H+.125),(.07,0,H+.11),(.07,0,H+.066)],.008,'steel',10,3)
    if v==1: m.grid(lambda u,q:(R*.93*q*math.cos(6.283*u),R*.93*q*math.sin(6.283*u),H-.12+.08*_mn.noise(Vector((q*5*math.cos(6.283*u),q*5*math.sin(6.283*u),1)))),40,14,'coal'); [ (m.push((rr(m,-.13,.13),rr(m,-.13,.13),H-.07),(rr(m,-.4,.4),rr(m,-.4,.4),k)),leaf(m,.16,.11,seed=k),m.pop()) for k in range(5)]; m.push((.18,.16,H-.02),(0,1.1,.8)); leaf(m,.20,.12,seed=9); m.pop()
    return m
DEF('binzinc','@worn',1,c='8a8c84',T='E06_Galvanized',chip='5a4f40',wear=.5,rust=.35,rough=.42,met=.5)
@prop(1)
def BarrowCart(v):   # two wheeled hand cart, body 1.35 x .75, shafts toward -Y
    m=MB(2340); z=.56; [m.plank(1.35,.145,.03,(-.29+k*.147,0,z),(0,0,pi/2),'cartwood',seg=8) for k in range(5)]
    for s in(-1,1): [m.plank(1.38,.15,.025,(s*(.375+.03*k),0,z+.10+k*.155),(pi/2-s*.0,s*0,pi/2),'cartwood',seg=8) for k in range(2)]; m.tube([(s*.33,.70,z-.05),(s*.33,-.70,z-.05),(s*.36,-1.15,z-.12),(s*.39,-1.62,z-.27)],.028,'cartwood',12,3); [m.tube([(s*.366,-1.12-k*.018,z-.115-k*.003),(s*.366+.03,-1.12-k*.018,z-.10),(s*.366,-1.125-k*.018,z-.085),(s*.366-.03,-1.12-k*.018,z-.10)],.0045,'strawtick' if s<0 else 'ragwrap',6,3,True) for k in range(9)]
    m.plank(.76,.17,.025,(0,-.68,z+.10),(pi/2,0,0),'cartwood',seg=5); [m.plank(.80,.15,.025,(0,.69,z+.10+k*.155),(pi/2,0,0),'cartwood',seg=5) for k in range(2)]; m.cyl(.022,1.12,(0,.12,.38),(0,pi/2,0),'iron'); [m.box((.05,.10,.20),(s*.33,.12,.44),'cartwood',b=.004) for s in(-1,1)]
    for s in(-1,1):
        m.push((s*.50,.12,.38),(0,pi/2,0)); m.lathe([(.32,-.028),(.375,-.028),(.38,0),(.375,.028),(.32,.028)],44,'cartwood',cap=(0,0)); m.lathe([(.32,.028),(.315,0),(.32,-.028)],44,'cartwood',cap=(0,0)); m.lathe([(.376,-.024),(.386,-.024),(.386,.024),(.376,.024)],44,'iron',cap=(0,0)); m.cyl(.055,.13,mat='cartwood'); m.cyl(.03,.16,mat='iron'); [m.tube([(.04*math.cos(a),.04*math.sin(a),0),(.325*math.cos(a),.325*math.sin(a),0)],.016,'cartwood',8,1) for a in np.arange(8)*pi/4]; m.pop()
    for x,y,k in((-.05,-.2,1),(.14,.18,2)): m.push((x,y,z+.018),(0,0,k*2.)); leaf(m,.15,.09,seed=k); m.pop()
    return m
DEF('cartwood','@worn',1.2,c='5d4a3b',T='F06_Pallet',wood=True,chip='8a7558',wear=.4,rough=.78)
# ---------------- laundry
@prop(1)
def WashBoard(v): 
    m=MB(2350); W,H=.34,.60; [m.box((.035,.028,H),(s*W/2,0,H/2),'planks',b=.004) for s in(-1,1)]; m.box((W,.026,.11),(0,0,H-.07),'planks',b=.004); m.box((W,.026,.04),(0,0,.12),'planks',b=.004); m.grid(lambda u,q:((u-.5)*(W-.03),.010+.006*math.sin(q*2*pi*17),.13+q*(H-.25)),4,136,'galv',uv=lambda u,q,p:(u*.3,q*.4)); m.grid(lambda u,q:((.5-u)*(W-.03),-.006+.006*math.sin(q*2*pi*17),.13+q*(H-.25)),4,136,'galv'); return m
@prop(2)
def ClothHung(v):   # towel over the line, origin on the line
    m=MB(2355+v); W,L=[(.40,.42),(.34,.5)][v]
    for s,l in((1,L),(-1,L*.8)):
        f=lambda u,q,s=s,l=l:((u-.5)*W*(1-.10*q)+.02*math.sin(q*4+u*3),s*(.006+.02*min(1,q*3))+.018*math.sin(u*15+s)*q,.006-q*l*(1+.05*math.sin(u*21)+.03*math.sin(u*47))); m.grid(f if s<0 else (lambda u,q:f(1-u,q)),44,34,'cottonpale',uv=lambda u,q,p:(p[0]*2,p[2]*2)); g=f; m.grid((lambda u,q:g(1-u,q)) if s<0 else g,44,34,'cottonpale',uv=lambda u,q,p:(p[0]*2,p[2]*2))
    [m.lathe([(.001,-.05-.02*k%.03),(.004,-.03),(.006,0)],6,'ice',(rr(m,-W*.4,W*.4),.02,-L*.99),cap=(0,0)) for k in range(9)]; return m
@prop(2)
def JacketHung(v):   # patched work jacket pegged upside right by the shoulders, origin on the line
    m=MB(2360+v); mt=['greywool','cotton'][0 if v==0 else 0]; mt='jackgrey'; s0=v*7+1
    def body(u,q): # tube: front half u 0-.5
        a=2*pi*u; w=(.225+.02*q)*(1-.32*max(0,.10-q)/.10); d=.055+.045*q; k=(abs(math.cos(a))**2.6+abs(math.sin(a))**2.6)**(-1/2.6); fo=1+.05*_mn.noise(Vector((math.cos(a)*2,math.sin(a)*2,q*4+s0)))+.05*q*math.sin(7*a+s0); return (w*k*fo*math.cos(a),d*k*fo*math.sin(a)+.012*math.sin(q*9),-.02-.66*q-.05*(abs(math.cos(a))**3)*(1-q)*.9)
    m.grid(body,80,48,mt,uv=lambda u,q,p:(u*1.8,q*1.3)); m.grid(lambda u,q:tuple(c*.985 if i<2 else c for i,c in enumerate(body(1-u,q))),80,48,mt,uv=lambda u,q,p:(u*1.8,q*1.3))
    for s in(-1,1):
        P_=[(s*.17,0,-.075),(s*.235,.0,-.16),(s*.285,.01,-.32),(s*.31,.02,-.50),(s*.325+.0,.03,-.64)]; m.tube(P_,lambda t:.078-.022*t+.005*math.sin(t*37+s0),mt,20,8,cap=False); m.tube([(s*.324,.028,-.625),(s*.327,.031,-.65)],.0585,mt,20,2,cap=False); m.box((.13,.006,.14),(s*.115,.108,-.50),'patchgrey' if s<0 else mt,(0,s*.04,0),b=.003); m.box((.125,.008,.035),(s*.115,.111,-.435),mt,b=.003)
        m.grid(lambda u,q,s=s:(s*(.012+.095*q*(1-u*.75)),.074+.012*math.sin(q*pi)+.028*u,-.045-.20*u-.0*q),10,8,mt,uv=lambda u,q,p:(u*.3,q*.2)); m.grid(lambda u,q,s=s:(s*(.012+.095*(1-q)*(1-u*.75)),.074+.012*math.sin(q*pi)+.028*u,-.045-.20*u),10,8,mt); m.tube([(s*.075,-.01,-.035),(s*.06,.05,-.05),(s*.02,.08,-.09)],.012,mt,8,4)
    m.tube([(.0,.105,-.25),(.0,.118,-.45),(.0,.122,-.66)],.004,mt,6); [m.lathe([(.009,0),(.009,.004),(.001,.005)],14,'bakelite',(.018,.112+.012*k*.3,-.29-.11*k),(-pi/2,0,0),cap=(0,0)) for k in range(4)]; [m.lathe([(.001,-.035),(.003,-.02),(.005,0)],6,'ice',(rr(m,-.2,.2),rr(m,-.06,.09),-.685),cap=(0,0)) for k in range(12)]; return m
DEF('jackgrey','@worn',.5,c='4c4c4e',T='G06_Uniform',cloth=True); DEF('patchgrey','@worn',.5,c='7b7a74',T='G07_Cotton',cloth=True)
@prop(1)
def TrousersHung(v):   # folded over the line
    m=MB(2370); mt='cotton'
    for y,L in((.022,.62),(-.018,.48)):
        for s in(-1,1): m.grid(lambda u,q,s=s:(s*.095+.105*math.cos(2*pi*u)*(1+.03*math.sin(q*9)),y+.024*math.sin(2*pi*u)*(.4+q)+.006*math.sin(q*12+s),.01-L*q),28,30,mt,uv=lambda u,q,p:(u*.9,q*1.2))
    return m
@prop(1)
def Peg(v): m=MB(2375); [m.box((.011,.007,.075),(0,s*.007,-.012),'strawtick',(s*.05,0,0),b=.002) for s in(-1,1)]; return m
@prop(1)
def TubTin(v): m=MB(2380); R,H=.30,.24; m.lathe([(R*.76,0),(R*.79,.01),(R*.97,H-.015),(R+.006,H-.006),(R,H+.003),(R*.96,H-.012),(R*.78,.014),(.001,.014)],56,'galv',cap=(1,0),dent=.006); m.lathe([(R*.90,H*.62),(.001,H*.62)],48,'water',cap=(0,0)); [m.tube([(s*R*.93,-.06,H*.75),(s*(R*.93+.04),-.05,H*.74),(s*(R*.93+.04),.05,H*.74),(s*R*.93,.06,H*.75)],.006,'steel',8) for s in(-1,1)]; return m
# ---------------- latrines
@prop(2)
def StallWall(v):   # broken-edged concrete partition 1.15 x .11 x 1.25 along +X from the wall
    m=MB(2390+v); L,H,T=1.12,1.28,.11; s0=v*9
    def e(z): return .03*abs(_mn.noise(Vector((z*7,s0,2))))+.025*max(0,_mn.noise(Vector((z*19,s0,5))))
    nz=30; nx=14
    for s in(-1,1): m.grid(lambda u,q,s=s:((u if s<0 else 1-u)*(L-e(q*H)*((u if s<0 else 1-u)>.98)),s*(T/2)*(1-.25*((u if s<0 else 1-u)>.98))+.004*_mn.noise(Vector((u*5,q*5,s))),q*H),nx*3,nz,'stallplaster',uv=lambda u,q,p:(p[0]/1.,p[2]/1.))
    m.grid(lambda u,q:(L-e(q*H)-.012*abs(math.sin(u*pi*3))+.012*_mn.noise(Vector((u*4,q*30,s0))),(u-.5)*T*.78,q*H),8,nz*2,'stone'); m.box((L-.03,T,.03),(L/2-.015,0,H+.005),'stallplaster',b=.012); m.box((L+.01,T+.05,.05),(L/2,0,.018),'stone',b=.02); return m
DEF('stallplaster','@worn',1,c='a19c8f',T='C08_Render',chip='5f5a50',wear=.75,rough=.86,grime=1.)
@prop(1)
def SquatPanSet(v):   # pan let into the tiled step, long axis X
    m=MB(2395); f_=REG['SquatPan'][0](9); m.v=[a for a in f_.v]; m.f=f_.f; m.m=f_.m; m.uv=f_.uv; m.mats=f_.mats; m.n=f_.n; m.v=[a-np.array([0,0,.142]) for a in m.v]; return m
@prop(1)
def WallTap(v): m=MB(2400); tap(m,(0,0,0),.16); return m
@prop(1)
def BucketDark(v): m=MB(2405); m.lathe([(.11,0),(.115,.006),(.15,.29),(.156,.295),(.147,.292),(.112,.012),(.001,.012)],36,'bakelite',cap=(1,0)); m.tube([(-.15,0,.28),(-.14,.10,.20),(0,.17,.15),(.14,.10,.20),(.15,0,.28)],.003,'steel',8,4); return m
@prop(1)
def SoapBar(v): m=MB(2408); m.box((.085,.052,.026),(0,0,.013),'gasket',b=.010); return m
# ---------------- waiting, registration
@prop(1)
def StoveRound(v):   # cylindrical coal stove .42 dia x .95, straight flue to 2.7. faces -Y
    m=MB(2410); R=.20; z=.18; [m.tube([(.13*math.cos(a),.13*math.sin(a),z+.03),(.19*math.cos(a),.19*math.sin(a),.08),(.20*math.cos(a),.20*math.sin(a),0)],.018,'soot',8) for a in np.arange(3)*2*pi/3+.5]; m.lathe([(R*.9,z),(R*1.05,z+.01),(R*1.05,z+.05),(R,z+.06),(R,z+.27),(R*1.05,z+.28),(R*1.05,z+.31),(R,z+.32),(R,z+.64),(R*1.12,z+.66),(R*1.12,z+.69),(R*.6,z+.715),(.001,z+.72)],48,'soot'); 
    for h,w,c in((.42,.20,.17),(.20,.0,.12)): 
        if w: m.box((.18,.03,.20),(0,-R-.0,z+.46),'soot',b=.008); [m.box((.13,.004,.012),(0,-R-.017,z+.42+k*.028),'black',b=0) for k in range(4)]; m.tube([(.07,-R-.015,z+.46),(.10,-R-.045,z+.46),(.10,-R-.045,z+.41)],.006,'steel',8)
        else: m.box((.17,.03,.09),(0,-R,z+.17),'soot',b=.006); m.box((.13,.004,.05),(0,-R-.017,z+.17),'black',b=0)
    m.lathe([(.075,z+.70),(.075,2.75)],28,'flue',cap=(0,0)); [m.lathe([(.076,h),(.085,h+.006),(.085,h+.03),(.076,h+.036)],28,'soot',cap=(0,0)) for h in(z+.72,1.55,2.25)]; m.lathe([(.16,2.545),(.16,2.555),(.076,2.565)],32,'soot',cap=(0,0)); return m
@prop(3)
def Pew(v):   # 2.4 m bench with plank back, faces +Y. v0 pale, v1 dark, v2 weathered
    m=MB(2420+v); mt=['greyplank','darkplank','greyplank'][v]; L=2.4; [m.plank(L,.19,.036,(0,.10+k*.195,.44),mat=mt,seg=14) for k in range(2)]; m.plank(L,.20,.036,(0,-.06,.80),(pi/2-.12,0,0),mt,seg=14,b=.008); m.plank(L,.09,.03,(0,-.02,.60),(pi/2-.12,0,0),mt,seg=14)
    for x in((-L/2+.10,0,L/2-.10) if v==1 else (-L/2+.10,L/2-.10)): m.push((x,-.045,.46),(-.0,0,0)); m.box((.075,.055,.92),mat=mt,b=.006); m.pop(); m.box((.07,.07,.42),(x,.25,.21),mt,b=.006); m.box((.05,.32,.06),(x,.11,.39),mt,b=.004); m.box((.045,.30,.05),(x,.10,.15),mt,b=.004)
    v==0 and m.box((.17,.14,.025),(L/2-.10,-.045,.012),'planks',b=.004); return m
@prop(1)
def RubberMat(v): m=MB(2430); W,L=.95,2.3; f=lambda u,q:((u-.5)*W,(q-.5)*L,.006+.0025*(math.sin(u*W*2*pi/.045)*math.sin(q*L*2*pi/.045)>.1)+.10*max(0,(.16-math.hypot((1-u)*W,q*L*1.0)/2.2))**1.3*4); m.grid(f,150,300,'rubber',uv=lambda u,q,p:(u*W/.4,q*L/.4)); return m
@prop(1)
def SpindleChair(v):   # bow top spindle back, one spindle replaced in new wood. faces +Y
    m=MB(2440); m.grid(lambda u,q:((u-.5)*.42*(1-.12*(1-q)),(q-.5)*.41,.462-.012*(1-(2*u-1)**2)*(1-(2*q-1)**2)),12,12,'wood'); m.box((.41,.40,.028),(0,0,.442),'wood',b=.012); [m.tube([(sx*.15,sy*.15,.44),(sx*.19,sy*.19,0)],lambda t:.019-.005*abs(2*t-1),'wood',12,3) for sx in(-1,1) for sy in(-1,1)]; [m.tube([(s*.17,-.17,.19),(s*.17,.17,.19)],.011,'wood',8,1) for s in(-1,1)]; m.tube([(-.17,0,.19),(.17,0,.19)],.011,'wood',8,1)
    [m.tube([(s*.185,-.18,.45),(s*.195,-.24,.90)],.017,'wood',10,1) for s in(-1,1)]; [m.tube([(x,-.185,.45),(x*1.05,-.245,.86)],.0105,'wood' if k!=3 else 'newwood',10,1) for k,x in enumerate((-.115,-.04,.04,.115))]; m.push((0,-.248,.90)); m.box((.44,.026,.09),mat='wood',b=.012); m.pop(); return m
DEF('newwood','@worn',1.2,c='a8804f',T='F01_Pine',wood=True,wear=.1,rough=.5)
@prop(1)
def InkBottle(v): m=MB(2450); m.box((.052,.052,.050),(0,0,.025),'bakelite',b=.007); m.cyl(.015,.018,(0,0,.058),mat='bakelite'); m.cyl(.019,.016,(0,0,.074),mat='bakelite'); return m
@prop(1)
def InkPad(v): m=MB(2455); m.box((.075,.05,.018),(0,0,.009),'inkred',b=.003); m.box((.077,.052,.010),(0,0,.020),'inkred',b=.003); return m
@prop(1)
def ChairBack(v):   # leatherette office chair back and seat, stuffing showing at the top edge, faces +Y (toward the desk)
    m=MB(2460); m.grid(lambda u,q:(.24*(abs(math.cos(2*pi*u))**5+abs(math.sin(2*pi*u))**5)**(-.2)*math.cos(2*pi*u)*(1 if .05<q<.95 else .86),-.03+.06*q+.035*(math.cos(2*pi*u)**2),-.02+.17*(abs(math.cos(2*pi*u))**5+abs(math.sin(2*pi*u))**5)**(-.2)*math.sin(2*pi*u)*(1 if .05<q<.95 else .86)),64,10,'leather'); [m.grid(lambda u,q,y=y,s=s:(.235*(2*u-1)*s,y+.035*(2*u-1)**2,-.02+.165*(2*q-1)),18,12,'leather') for y,s in((-.032,1),(.034,-1))]
    [m.box((rr(m,.02,.05),.045,.008),(-.10+k*.035,.012,.150+rr(m,-.003,.004)),'strawtick',(0,rr(m,-.2,.2),0),b=.003) for k in range(8)]; m.box((.05,.012,.35),(0,-.05,-.28),'iron',b=.003); m.box((.46,.44,.09),(0,.24,-.40),'leather',b=.03); m.cyl(.03,.32,(0,.24,-.60),mat='iron'); return m
@prop(1)
def PendantTin(v):   # blackened tin dome .36 wide, drop .62
    m=MB(2470); m.rod((0,0,0),(0,0,-.40),.006,'soot'); m.lathe([(.018,0),(.03,-.03),(.035,-.09),(.06,-.11)][::-1],24,'soot',(0,0,-.38)); p=[(.055,-.48),(.10,-.50),(.155,-.545),(.185,-.60),(.195,-.625)]; m.lathe(p[::-1],44,'soot',cap=(0,0)); m.lathe([(a-.003,b-.001) for a,b in p],44,'chrome',cap=(0,0)); m.lathe([(.001,-.64),(.022,-.63),(.030,-.60),(.024,-.565),(.013,-.54),(.013,-.5)],18,'glow',cap=(0,0)); return m
