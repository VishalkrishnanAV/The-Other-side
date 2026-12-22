import json; from PIL import Image,ImageDraw,ImageFont,ImageFilter; from tl import *
R=np.random.default_rng(4); S=4096; F=lambda n,s:ImageFont.truetype(f'/home/user/w/fonts/{n}.ttf',s)
at=Image.new('RGB',(S,S),(90,86,78)); rect={}; cur=[8,8,0]
def place(k,im):
    w,h=im.size
    if cur[0]+w+8>S: cur[0]=8; cur[1]+=cur[2]+8; cur[2]=0
    assert cur[1]+h<S,k
    at.paste(im,(cur[0],cur[1])); rect[k]=[cur[0]/S,1-(cur[1]+h)/S,(cur[0]+w)/S,1-cur[1]/S,w/h]; cur[0]+=w+8; cur[2]=max(cur[2],h)
def fit(d,t,box,fn,fill):
    s=int(box[3]-box[1]); 
    while True:
        f=F(fn,s); b=d.textbbox((0,0),t,font=f)
        if b[2]-b[0]<=box[2]-box[0] and b[3]-b[1]<=box[3]-box[1] or s<8: break
        s-=3
    d.text(((box[0]+box[2]-b[0]-b[2])/2,(box[1]+box[3]-b[1]-b[3])/2),t,font=f,fill=fill)
N=noise(1024,1.8,3,seed=900); N2=noise(1024,1.3,12,seed=901)
def age(im,rust=.5):
    a=np.asarray(im).astype(np.float32)/255; h,w=a.shape[:2]; ox,oy=R.integers(0,1024,2); n=np.roll(N,(ox,oy),(0,1)); m=np.roll(N2,(oy,ox),(0,1)); n=np.tile(n,(3,3))[:h,:w]; m=np.tile(m,(3,3))[:h,:w]
    y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-x),np.minimum(y,h-y))/min(w,h); r=ss(1.25-rust,1.45-rust,.5*n+.5*m+.9*np.exp(-e/.05)); a=a*(1-.18*ss(-.5,2,n))[...,None]; a=lerp(a,np.array([.27,.145,.08],np.float32)*(1+.25*m)[...,None],r); return Image.fromarray((a.clip(0,1)*255).astype(np.uint8))
rooms=dict(kit='장비고',duty='당직실',staffwc='직원 위생실',property='압수품 보관실',search='몸수색실',reception='접수실',intake='입소 대기실',guard='경비실',armoury='무기고',interrogation='심문실',holding='대기감방',exam='진찰실',admission='사진실',kitchen='취사장',washup='세척실',bath='목욕실',changing='탈의실',visiting='면회실',parcel='소포 검사실',dry='식량창고',cold='랭동고',waste='오물처리실',laundry='세탁실',latrines='변소',waiting='대기실',registration='등록실',store='창고',post='제1초소',gate='A구역 철문',lift='화물승강기',boiler='보이라실',generator='발전기실',workshop='수리소',transfer='호송차고',refuse='오물장',delivery='하역장')
for k,t in rooms.items():
    im=Image.new('RGB',(560,170),(186,178,152)); d=ImageDraw.Draw(im); d.rectangle((8,8,551,161),outline=(40,52,60),width=7); fit(d,t,(40,30,520,140),'NanumGothicExtraBold',(38,44,50)); place('room_'+k,age(im,.45))
for i in range(1,6): 
    im=Image.new('RGB',(400,400),(44,62,60)); d=ImageDraw.Draw(im); d.ellipse((22,22,378,378),outline=(190,184,160),width=12); fit(d,f'A{i}',(80,90,320,310),'Stencil',(196,190,166)); place(f'arm_A{i}',age(im,.4))
for k,t in dict(s1='규률을 철저히 지키라!',s2='로동으로 속죄하라!',s3='침묵은 의무이다',s4='명령에 절대 복종하라!').items():
    im=Image.new('RGB',(2000,250),(122,24,20)); d=ImageDraw.Draw(im); fit(d,t,(60,45,1940,205),'BlackHan',(212,200,170)); place('slogan_'+k,age(im,.12))
for k,t,c in(('danger','고압! 위험',(168,130,30)),('stop','정지! 접근금지',(140,30,24)),('nosmoke','화기엄금',(140,30,24))):
    im=Image.new('RGB',(520,330),(196,188,162) if k!='danger' else c); d=ImageDraw.Draw(im); d.rectangle((10,10,509,319),outline=(30,28,26) if k=='danger' else c,width=12)
    if k=='danger': d.polygon([(250,40),(200,150),(245,150),(215,215),(320,115),(268,115),(300,40)],fill=(25,22,20)); fit(d,t,(40,220,480,300),'NanumGothicExtraBold',(25,22,20))
    else: fit(d,t,(40,70,480,260),'NanumGothicExtraBold',c)
    place(k,age(im,.4))
def paper(w,h): 
    n=noise(1024,1.6,3,seed=int(R.integers(1e6)))[:h,:w] if h<=1024 and w<=1024 else 0; a=np.array([.78,.72,.58],np.float32)*(1-.06*n)[...,None]; return Image.fromarray((a.clip(0,1)*255).astype(np.uint8))
def form(title,rows,photo=False,hand=True):
    im=paper(560,790); d=ImageDraw.Draw(im); ink=(40,38,44); fit(d,title,(90,34,470,96),'NanumMyeongjo',ink); d.line((50,112,510,112),fill=ink,width=3)
    y=140
    for r in rows:
        d.rectangle((50,y,510,y+52),outline=ink,width=2); d.line((190,y,190,y+52),fill=ink,width=2); d.text((62,y+13),r[0],font=F('NanumMyeongjo',22),fill=ink); 
        if hand and r[1]: d.text((206,y+6),r[1],font=F('NanumPen',38),fill=(30,40,92))
        y+=52
    for k in range(9):
        if y+40+k*34<740: d.line((60,y+40+k*34,500,y+40+k*34),fill=(120,112,96),width=1); d.text((66+R.integers(0,20),y+12+k*34),'  '.join('가나다라마바사아자차'[R.integers(0,10)]*R.integers(1,3) for _ in range(R.integers(3,8))),font=F('NanumPen',26),fill=(52,54,84))
    if photo: d.rectangle((370,250,500,420),fill=(150,140,118)); d.ellipse((407,275,463,345),fill=(60,55,48)); d.pieslice((385,345,485,480),180,360,fill=(60,55,48)); 
    st=Image.new('L',(200,200),0); q=ImageDraw.Draw(st); q.ellipse((8,8,192,192),outline=230,width=8); fit(q,'검열',(45,60,155,140),'NanumMyeongjo',230); st=st.rotate(float(R.uniform(-30,30))); im.paste((150,28,26),(330,590),st); return im
place('doc_register',form('수감자 등록표',[('번호','A-107'),('이름','리 ○ ○'),('죄명','불법 의약품 소지'),('형기','무기'),('감방','A3 - 107')],True)); place('doc_log',form('근무일지',[('날자','12월 3일'),('근무조','야간'),('책임자',''),('특이사항','없음')])); place('doc_visit',form('면회 신청서',[('신청인',''),('관계','친구'),('대상','A-107'),('시간','10분')])); place('doc_parcel',form('소포 검사표',[('내용','주먹밥, 두부'),('검사','확인'),('수취인','A-107')]))
im=paper(560,790); d=ImageDraw.Draw(im); fit(d,'규 률',(150,30,410,110),'NanumMyeongjo',(120,24,20))
for i,t in enumerate(['명령에 즉시 복종한다','허가없이 말하지 않는다','벽을 등지고 앉는다','창문에 접근하지 않는다','도주자는 처벌한다','서로 감시하고 보고한다','시를 완전히 암송한다']): d.text((50,150+i*82),f'{i+1}. {t}',font=F('NanumMyeongjo',34),fill=(36,34,38))
place('doc_rules',im)
im=Image.new('RGB',(200,1000),(196,188,164)); d=ImageDraw.Draw(im)
for i in range(101):
    y=990-i*9.8; L=110 if i%10==0 else 70 if i%5==0 else 38; d.line((0,y,L,y),fill=(28,26,26),width=3); 
    if i%10==0: d.text((116,y-20),str(100+i),font=F('NanumGothicExtraBold',34),fill=(28,26,26))
place('heightchart',age(im,.1))
for r,c in(('A',0),('7',1),('K',0),('10',1),('Q',1),('3',0)):
    im=Image.new('RGB',(150,220),(205,196,170)); d=ImageDraw.Draw(im); k=(150,26,22) if c else (26,24,24); d.text((10,6),r,font=F('NanumMyeongjo',40),fill=k); d.text((104,168),r,font=F('NanumMyeongjo',40),fill=k)
    if c: d.polygon([(75,65),(110,110),(75,155),(40,110)],fill=k)
    else: d.ellipse((38,95,78,135),fill=k); d.ellipse((72,95,112,135),fill=k); d.polygon([(75,58),(108,112),(42,112)],fill=k); d.polygon([(75,120),(60,160),(90,160)],fill=k)
    d.rectangle((2,2,147,217),outline=(120,110,90),width=3); place('card_'+r,im)
im=Image.new('RGB',(150,220),(110,30,28)); d=ImageDraw.Draw(im); 
for i in range(-220,300,18): d.line((i,0,i+220,220),fill=(180,150,120),width=2); d.line((i+220,0,i,220),fill=(180,150,120),width=2)
d.rectangle((2,2,147,217),outline=(200,190,160),width=9); place('card_back',im)
im=Image.new('RGB',(700,900),(96,92,80)); d=ImageDraw.Draw(im); fit(d,'★',(200,200,500,560),'NanumGothicExtraBold',(128,30,24)); d.rectangle((60,60,640,840),outline=(140,120,70),width=8); place('poster_star',age(im,.12))
im=Image.new('RGB',(900,640),(176,164,130)); d=ImageDraw.Draw(im)   # block map kept on the guard's wall
for a in range(5): 
    t=np.radians([60,120,180,240,300][a]); p=(300+130*np.cos(t),320-130*np.sin(t)); d.line((300,320,*p),fill=(60,58,60),width=16)
    for s in(-.45,.45): d.line((*p,p[0]+130*np.cos(t+s),p[1]-130*np.sin(t+s)),fill=(60,58,60),width=26)
d.ellipse((240,260,360,380),fill=(60,58,60)); d.rectangle((420,220,860,420),outline=(60,58,60),width=8); fit(d,'A구역 배치도',(420,40,860,130),'NanumMyeongjo',(50,46,48))
for x in(300,600): d.line((x,0,x,640),fill=(150,136,104),width=4)
d.line((0,320,900,320),fill=(150,136,104),width=4); place('map_block',age(im,.05))
at.save(OUT+'T_SignsAtlas_BaseColor.jpg',quality=93)
# ---- alpha decals
al=np.zeros((2048,2048),np.uint8); dr={}
def dplace(k,im,x,y,wear=.6):
    a=np.asarray(im).astype(np.float32)/255; h,w=a.shape; n=np.roll(N,int(R.integers(1024)),0)[:h,:w] if h<=1024 and w<=1024 else np.tile(N,(2,3))[:h,:w]; m=np.tile(N2,(2,3))[:h,:w]; a=a*(1-ss(wear,wear+.35,.7*n+.6*m)); al[y:y+h,x:x+w]=np.maximum(al[y:y+h,x:x+w],(a*255).astype(np.uint8)); dr[k]=[x/2048,1-(y+h)/2048,(x+w)/2048,1-y/2048,w/h]
for i,c in enumerate('0123456789A-'):
    im=Image.new('L',(160,220),0); fit(ImageDraw.Draw(im),c,(18,20,142,200) if c!='-' else (40,90,120,130),'Stencil',255); dplace('d'+c,im,8+i*168,8)
for i,t in enumerate(['규률을 철저히 지키라','로동으로 속죄하라','침묵은 의무이다']):
    im=Image.new('L',(2000,230),0); fit(ImageDraw.Draw(im),t,(20,15,1980,215),'BlackHan',255); dplace(f'wall{i}',im,8,240+i*240)
def scr(k,fn,x,y,w=480,h=330):
    im=Image.new('L',(w*2,h*2),0); fn(ImageDraw.Draw(im)); im=im.resize((w,h),Image.LANCZOS); dplace(k,im,x,y,1.5)
def tally(d):
    for r in range(3):
        for g in range(6):
            for s in range(5): x=40+g*150+s*22; y=60+r*190; j=R.integers(-8,8,4); d.line((x+j[0],y+j[1],x+j[2],y+130+j[3]),fill=int(R.integers(150,255)),width=int(R.integers(3,7))) if s<4 else d.line((40+g*150-12,y+100,40+g*150+88,y+20),fill=220,width=5)
def words(ts,s=110):
    def f(d):
        for i,t in enumerate(ts): d.text((30+i*30,20+i*160),t,font=F('NanumPen',s),fill=235)
    return f
def key(d):   # memorised key profile : story prop on the wall of A-107
    d.ellipse((60,220,260,420),outline=240,width=10); d.line((260,320,840,320),fill=240,width=10)
    for x,h in((620,110),(680,60),(740,130),(800,80)): d.line((x,320,x,320+h,x+36,320+h,x+36,320),fill=240,width=8)
scr('tally1',tally,8,970); scr('tally2',tally,500,970); scr('msg1',words(['엄마','집에 가고싶다'],150),990,970); scr('msg2',words(['잊지 말라','1987. 4. 2.']),1480,970); scr('msg3',words(['여기 있었다','김 ○ ○'],140),8,1320); scr('key',key,500,1320); scr('msg4',words(['배고프다','춥다'],170),990,1320); scr('sun',lambda d:(d.ellipse((380,220,560,400),outline=230,width=8),[d.line((470+120*np.cos(a),310+120*np.sin(a),470+210*np.cos(a),310+210*np.sin(a)),fill=220,width=7) for a in np.arange(0,6.28,.62)]),1480,1320)
y,x=np.mgrid[0:330,0:480]; q=noise(1024,1.8,3,seed=77)
for i in range(4):  # hand smears / leak stains
    a=ss(.1,1.,1.25-(((x-240)/200.)**2+((y-165)/140.)**2)**.5+.35*q[:330,i*100:i*100+480]-.25); dplace(f'stain{i}',Image.fromarray((a*200).astype(np.uint8)),8+i*492,1670,1.2)
Image.fromarray(al).save(OUT+'T_DecalAtlas_Opacity.png'); json.dump(dict(signs=rect,decals=dr),open('/home/user/w/atlas.json','w')); print(cur,len(rect))
