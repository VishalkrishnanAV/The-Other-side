"""last word on shared surfaces: old painted steel everywhere uses the layered rust shader, so every metal prop carries its own wear"""
from ra import DEF
R=lambda n,**k:DEF(n,'@rusty',1,**k)
R('binzinc',c='7d8079',r1='5e4a3a',rust=.30,dirt=.8,rough=.42,streak=.9); R('zinccrush',c='8d908c',r1='5e4a3a',rust=.22,dirt=.7,rough=.38,streak=.8); R('drumpaint',c='4c5550',rust=.55,dirt=.7,rough=.48)
R('green',c='535c36',rust=.16,dirt=.65,rough=.42,streak=.4); R('grey',c='6a6f67',rust=.24,dirt=.55,rough=.45,streak=.5); R('lockerold',c='56564a',rust=.34,dirt=.6,rough=.5); R('racksteel',c='4a4a45',rust=.34,dirt=.5,rough=.5)
R('doorblue',c='3b4650',rust=.20,dirt=.5,rough=.42,streak=.6); R('ochredoor',c='75623a',rust=.22,dirt=.6,rough=.45); R('steelrust',c='44342b',rust=.72,dirt=.4,rough=.65); R('flue',c='4b433c',rust=.50,dirt=.6,rough=.6); R('coldskin',c='8f9698',r1='6a4a34',rust=.24,dirt=.6,rough=.36,streak=.9)
R('pipe',c='55544c',rust=.36,dirt=.5,rough=.48,streak=.3); R('radpaint',c='68645a',rust=.30,dirt=.6,rough=.5,streak=.4)
DEF('pane','@window',1,c1='4a66a8',c2='7894cc',e=.58); DEF('oakdesk','@worn',1,c='7a5634',T='F05_OilyBoard',chip='a2835a',wear=.55,rough=.5,wood=True) if __import__('os').path.exists('/home/user/w/tex/T_F05_OilyBoard_BaseColor.jpg') else None

R('gatesteel',c='5b6167',r1='5a3f30',rust=.13,dirt=.45,rough=.5,streak=.7); R('dooroliv',c='5a5f4e',r1='5a3f30',rust=.14,dirt=.5,rough=.55,streak=.6)
R('truckgreen',c='4b4f37',r1='5a4332',rust=.14,dirt=.85,rough=.5,streak=.4)
DEF('z_ext','@peel',2,a='d6c8b2',b='8d857a',ln=.75,peel=.85,damp=1.9,A='C08_Render',B='C08_Render',gloss=.85,grime=.7); DEF('z_wallc','@peel',2,a='ab9f90',b='8a8073',ln=.6,peel=.62,damp=1.5,A='C01_Cast',B='C01_Cast',gloss=.88,grime=.7)

DEF('truckcanvas','@worn',1,c='3e3829',T='G04_Canvas',chip='2b2519',wear=.35,rough=.92,grime=1.2); DEF('bumperrust','@rusty',1,c='44443a',r1='5a3f2c',rust=.34,dirt=.8,rough=.6)

R('truckgreen',c='4d5135',r1='5a4332',rust=.17,dirt=.9,rough=.5,streak=.6,frost=.75); R('tyre',c='2b2a28',r1='4a3c2f',r2='2f2720',rust=.62,dirt=.4,rough=.85,flake=.1,frost=.5)
DEF('cabglass','@flat',1,c='20262b',rough=.10); DEF('lampglass','@flat',1,c='b9bfbd',rough=.08,trans=.6)
DEF('panedark','@window',1,c1='3a424d',c2='7a8596',e=.08)

for n_,c_,ch_,r_ in(('wood','4e321f','8a6844',.56),('deskwood','472d1e','86643f',.50),('cardwood','492e1d','86643f',.52),('oakdesk','60402a','94724a',.55),('darkplank','5f4a37','9a8263',.7)): DEF(n_,'@worn',1.2,c=c_,T={'cardwood':'F05_CardTable','darkplank':'F02_Fir'}.get(n_,'F04_Desk'),wood=True,chip=ch_,wear=.46,grime=1.2,rough=r_,bump=.35)
R('green',c='424b30',rust=.17,dirt=.75,rough=.45,streak=.4); R('whitemetal',c='99947f',r1='5b3a25',rust=.20,dirt=.7,rough=.5,streak=.7)

DEF('stone','@worn',1.5,c='827d72',T='C08_Render',chip='4b463d',wear=.62,rough=.8,grime=1.5,bump=.4); DEF('rangeface','@worn',1.5,c='a39a8b',T='C08_Render',chip='2f2822',wear=.60,rough=.85,grime=1.4)

DEF('warmdim','@window',1,c1='2e2219',c2='6b4a2c',e=.18); DEF('burlap','@worn',.5,c='6f5d42',T='G02_Sacking',cloth=True); R('doornavy',c='252c33',rust=.10,dirt=.6,rough=.45)
R('binzinc',c='6a6c64',r1='5e4634',rust=.38,dirt=.9,rough=.45,streak=1.)

DEF('warmdim','@window',1,c1='1c1512',c2='4a321f',e=.07); DEF('burlap','@worn',.5,c='54422c',T='G02_Sacking',cloth=True)

R('binzinc',c='74776f',r1='5e4634',rust=.36,dirt=1.,rough=.40,streak=1.4); R('zinccrush',c='8a8a84',r1='5e4a3a',rust=.30,dirt=.9,rough=.36,streak=1.2)

DEF('porcelain','@worn',1,c='b9b19c',T='E03_UtilityGrey',chip='5a4a38',wear=.34,rough=.22,grime=1.4); DEF('stallplaster','@peel',2,a='a39c8f',b='a39c8f',ln=9,peel=.95,damp=1.1)

# paint read too dark beside the pictures: lighter blue-grey, olive and navy door paint, thinner grime
R('doorblue',c='5f6669',r1='5a4133',rust=.045,dirt=.42,rough=.46,streak=.6); R('doornavy',c='3c4248',rust=.04,dirt=.5,rough=.45); R('dooroliv',c='6b705c',r1='5a3f30',rust=.14,dirt=.45,rough=.55,streak=.6); R('gatesteel',c='6d747b',r1='5a3f30',rust=.05,dirt=.4,rough=.5,streak=.7)

DEF('paneblue','@window',1,c1='445fa2',c2='738ecb',e=.58)
R('whitemetal',c='b3b0a2',r1='6a4630',rust=.14,dirt=.55,rough=.42,streak=.8)

from ra import M
M['z_texam'][2].update(jd=.38,lost=.35,peel=.12,damp=.35,grime=.6); M['z_twc'][2].update(jd=.75)
DEF('z_floorgrid','@floor',1.2,ts=.46,c='55565a',T='D05_DrainTile',tile=False,wet=.30)
DEF('jackgrey','@worn',.5,c='34353a',T='G06_Uniform',cloth=True); DEF('cnavy','@worn',.5,c='242a3a',T='G06_Uniform',cloth=True); DEF('backcloth','@worn',.5,c='5f5142',T='G04_Canvas',cloth=True)
R('bedpaint',c='8d8672',r1='5a3a26',rust=.30,dirt=.7,rough=.5,streak=.6)

R('green',c='454a2c',rust=.05,dirt=.7,rough=.42,streak=.4); DEF('enamelw','@worn',1,c='a39a80',T='E03_UtilityGrey',chip='2a221c',wear=.30,rough=.28,grime=.9); DEF('kraft','@worn',.5,c='8f7450',T='G07_Cotton',cloth=True)

M['z_ceil'][2].update(a='aaa598',b='aaa598')
for n_,c_ in(('cardwood','47382b'),('deskwood','45342a'),('vardesk','43332a'),('wood','4b3a2d'),('darkplank','4f4235'),('oakdesk','59432f')): M[n_][2].update(c=c_)
DEF('paper','@worn',.5,c='a8987a',T='G07_Cotton',cloth=True); DEF('cottonpale','@worn',.5,c='7f7867',T='G07_Cotton',cloth=True); R('grey',c='5f665c',rust=.06,dirt=.6,rough=.45,streak=.5)

R('coldskin',c='62686f',r1='4a3428',rust=.03,dirt=.5,rough=.34,streak=.7); R('binzinc',c='5f605b',r1='4e3a2c',rust=.12,dirt=1.,rough=.38,streak=1.2); R('zinccrush',c='77766f',r1='4e3a2c',rust=.14,dirt=.9,rough=.34,streak=1.)
DEF('burlap','@worn',.5,c='6b5a40',T='G02_Sacking',cloth=True); M['d_mould'][2].update(amt=.75); M['checkred'][2].update(a='8b7d70',b='6a2c2e',c='474a55'); M['galv'][2].update(c='6d6f6b')

M['cardwood'][2].update(T='F04_Desk')

R('soot',c='2b2623',r1='4a2f22',rust=.30,dirt=.4,rough=.55); R('gateiron',c='3b3c3c',r1='4a3428',rust=.16,dirt=.4,rough=.42); R('steeldoorold',c='565d63',r1='553c2e',rust=.07,dirt=.5,rough=.46,streak=.7); R('gategreen',c='434e45',r1='4a3a2c',rust=.04,dirt=.6,rough=.42,streak=.6)
R('ochredoor',c='7d6a38',r1='4c3a26',rust=.08,dirt=.5,rough=.48,streak=.5); M['panenight'][2].update(c1='07090b',c2='10151a',e=.02); M['backlitblue'][2].update(c='3d6a88',emit=.35); M['inlaystar'][2].update(c='5e3029'); M['browndoor'][2].update(c='5a4130'); M['oakdesk'][2].update(c='64492e'); R('whitemetal',c='7f7c72',r1='4c3a2c',rust=.12,dirt=.7,rough=.5)

DEF('panenight','@flat',1,c='06080a',rough=.5); R('ochredoor',c='665630',r1='4c3a26',rust=.10,dirt=.6,rough=.5,streak=.6)

M['inlaystar'][2].update(c='7e3a30'); M['inlayring'][2].update(c='75705e'); M['hillyard'][2].update(c='9aa6bc')
for n_,c_ in(('greyplank','5a4b3c'),('planks','65523e')): M[n_][2].update(c=c_)
if 'ragwrap' in M: M['ragwrap'][2].update(c='4c463d')

R('gatesteel',c='383e42',r1='4d3829',rust=.10,dirt=.5,rough=.5,streak=.8); R('truckgreen',c='474a34',r1='4a3626',rust=.04,dirt=1.,rough=.5,streak=.6); 'bark' in M and M['bark'][2].update(c='4a3f38')
if 'panedark' in M: DEF('panedark','@flat',1,c='15181b',rough=.28)

M['radpaint'][2].update(c='8b877b',r1='5a4030',rust=.12)
DEF('leafglass','@window',1,c1='7f96b4',c2='a7b6c4',e=.22)
if 'ghostdark' in M: M['ghostdark'][2].update(c='4f463c')

R('boilerplate',c='3f3b36',r1='4a3325',rust=.45,dirt=.9,rough=.62,streak=1.2); R('soothead',c='25211f',r1='3a271c',rust=.25,dirt=.5,rough=.65); R('cabgrey',c='6f746e',r1='54402f',rust=.05,dirt=.6,rough=.45,streak=.8); R('genset',c='4f5c37',r1='4a3a28',rust=.05,dirt=.9,rough=.45,streak=.9); R('skiprust',c='45473f',r1='4a3526',rust=.40,dirt=1.,rough=.6,streak=1.3); R('coalcart',c='4d4a46',r1='4a3526',rust=.35,dirt=.8,rough=.6,streak=1.)
DEF('oldbench','@worn',1.2,c='4a3c2e',T='F02_Fir',wood=True,chip='7f6a50',wear=.6,grime=1.4,rough=.78,bump=.6); DEF('slushdark','@snow',1,dirt=1.0,c='8f949c')
M['newwood'][2].update(c='6f5a40'); M['lagcloth'][2].update(a='a89c84',b='a89c84'); M['coalblk'][2].update(rough=.75) if 'coalblk' in M and M['coalblk'][0]=='@flat' else None; M['emberglow'][2].update(emit=.7) if 'emberglow' in M else None

DEF('coalblk','@flat',1,c='141313',rough=.82); R('boilerplate',c='4b463f',r1='4a3325',rust=.45,dirt=.9,rough=.66,streak=1.2); R('genset',c='46532f',r1='4a3a28',rust=.05,dirt=.9,rough=.48,streak=.9)

DEF('steel','@worn',1,c='7d7d78',T='E06_Galvanized',chip='3a332c',wear=.35,rust=.10,rough=.30,met=.92,grime=1.); DEF('galv','@worn',1,c='74756f',T='E06_Galvanized',chip='43382e',wear=.4,rust=.18,rough=.38,met=.90,grime=1.2)
DEF('cottonbrown','@worn',.5,c='6b6254',T='G07_Cotton',cloth=True); DEF('burlap','@worn',.5,c='776850',T='G02_Sacking',cloth=True); R('grey',c='4d534d',rust=.10,dirt=.8,rough=.45,streak=.7)
M['cardwood'][2].update(T='F02_Fir'); M['stone'][2].update(c='8a857a')
for n_,c_ in(('greyplank','4d4034'),('wood','513e2f'),('darkplank','574839')): M[n_][2].update(c=c_)

DEF('steel','@worn',1,c='8c8c86',T='E06_Galvanized',chip='4a4038',wear=.35,rust=.10,rough=.34,met=.40,grime=1.); DEF('galv','@worn',1,c='7f807a',T='E06_Galvanized',chip='4c4035',wear=.4,rust=.18,rough=.40,met=.40,grime=1.2)
for n_,c_ in(('greyplank','4a3d31'),('wood','402f23'),('darkplank','41332a'),('cardwood','43342a'),('deskwood','3f2d22'),('vardesk','3d2c23'),('oakdesk','4e3726'),('planks','57483a')): M[n_][2].update(c=c_)
for n_ in('steel','galv'): M[n_][2].update(met=.72)
M['steel'][2].update(c='84847e'); M['galv'][2].update(c='76776f')
# ---- last tone pass, judged on the 880 px renders
DEF('coat','@worn',.5,c='4d4224',T='G06_Uniform',cloth=True); DEF('paper','@worn',.5,c='8f7e5f',T='G07_Cotton',cloth=True); DEF('pane','@window',1,c1='5a6d98',c2='93a3c2',e=.60)
for n_ in('green','grey'): M[n_][2].update(dirt=.6)
M['z_texam'][2].update(damp=.15,jd=.7,grime=.5,b='d0d3cc')
DEF('colive','@worn',.5,c='45422c',T='G04_Canvas',cloth=True); DEF('cweb','@worn',.5,c='3f3a28',T='G04_Canvas',cloth=True); R('green',c='3d4530',rust=.10,dirt=.6,rough=.45,streak=.4)
for n_,c_,ch_,r_ in(('wood','6a4630','a07c56',.54),('deskwood','5c3b27','9a744a',.48),('cardwood','60402a','9a744a',.50),('oakdesk','724d33','a88458',.53),('darkplank','6b5440','a48c6a',.7)): DEF(n_,'@worn',1.2,c=c_,T={'cardwood':'F05_CardTable','darkplank':'F02_Fir'}.get(n_,'F04_Desk'),wood=True,chip=ch_,wear=.6,grime=1.1,rough=r_,bump=.35)
DEF('steel','@worn',1,c='9b9b95',T='E06_Galvanized',chip='4a4038',wear=.35,rust=.10,rough=.32,met=.97,grime=1.2); DEF('galv','@worn',1,c='8f908a',T='E06_Galvanized',chip='4c4035',wear=.4,rust=.18,rough=.42,met=.95,grime=1.3)
M['z_tbath'][2].update(ln=2.05); DEF('warmdim','@window',1,c1='4a2f1c',c2='a06a3c',e=.35)
DEF('steel','@worn',1,c='a5a59f',T='E06_Galvanized',chip='4a4038',wear=.35,rust=.10,rough=.36,met=.92,grime=1.1); DEF('galv','@worn',1,c='979892',T='E06_Galvanized',chip='4c4035',wear=.4,rust=.18,rough=.45,met=.92,grime=1.2)
for n_ in('steel','galv'): M[n_][2]['met']=.68/.55 if .68/.55<.88 else .879   # rooms are dim: part metal, part oxide
for n_,c_ in(('wood','63472f'),('deskwood','563c2a'),('cardwood','5a402b'),('oakdesk','6b4d34')): M[n_][2].update(c=c_)
DEF('warmdim','@window',1,c1='33271f',c2='705642',e=.3)
M['inlaystar'][2].update(c='9c4034')

# --- round 3: faults shared by many views
for n_ in('enamelw','enamelL','whitemetal','porcelain'):
    if n_ in M and M[n_][0]=='@worn': M[n_][2].update(rim=1.)
M['enamelw'][2].update(rim=1.5,chip='1d1714'); M['burlap'][2].update(weave=34.,c='6d5b42'); M['cardwood'][2].update(T='F04_Desk')
M['z_floorgreen'][2].update(c='3c4844',wet=.95); M['z_floorbath'][2].update(wet=.85); M['z_floortile'][2].update(c='68655c',wet=.85); M['z_floorwet'][2].update(wet=.85)
M['enamelw'][2].update(rim=.55); 
for n_ in('enamelL','porcelain'):
    if n_ in M and 'rim' in M[n_][2]: M[n_][2].update(rim=.35)
for n_,w_ in(('z_floorgreen',.72),('z_floorbath',.70),('z_floortile',.70),('z_floorwet',.75)): M[n_][2].update(wet=w_)
for n_,c_,h_ in(('wood','4c301e','86643f'),('deskwood','422b1d','7d5c3a'),('cardwood','43291a','80593a'),('oakdesk','573b26','8c6a44')): M[n_][2].update(c=c_,chip=h_)
M['steel'][2].update(c='85857f',rough=.24,grime=1.6); M['galv'][2].update(c='7e7f79',rough=.33,grime=1.6)
M['stone'][2].update(c='837e73',chip='645f55',wear=.45); M['rangeface'][2].update(c='8d8477',chip='4d443b',wear=.45,grime=1.8)
for n_ in('warmdim','backlitblue'):
    if n_ in M and M[n_][0]=='@window': M[n_][2].update(out=0.)
for n_ in('deskwood','oakdesk','vardesk'): M[n_][2].update(rough=.60)
for n_,c_ in(('wood','574232'),('deskwood','48352a'),('cardwood','4b3527'),('oakdesk','5c4432')): M[n_][2].update(c=c_)
for n_ in('stallgrey','paneldado','ochre','browndoor','riflestock','newwood','vardesk'): M[n_][2].update(stain=.12)
for n_ in('enamelL','porcelain'):
    if 'rim' in M[n_][2]: M[n_][2].update(rim=.1)

# round 4: cell doors keep their paint, dark stencilled numbers, black flues, ochre trunk
if 'cellblue' in M: M['cellblue'][2].update(c='4c545e',wear=.07,rust=.07,chip='4a3b30',rough=.52,rim=0.,grime=.75,stain=.5)
if 'ochre' in M: M['ochre'][2].update(c='8f6a26',wear=.16,stain=.3,T='E02_OliveLocker',wood=False)
if 'flue' in M: M['flue'][2].update(c='2a2623')
from mat2 import DEF as _D
_D('radbrown','@worn',.8,c='3a2f27',T='E05_Steel',chip='6a4a34',wear=.18,rust=.25,rough=.6)
