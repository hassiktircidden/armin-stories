from kit import *
import kit
G='Grace';M='Mary';BL='Black';HA='Hanna';LI='Liam'
FAM='mother father parents son daughter children brother sister brothers sisters husband wife uncle family'.split()
B.CW=set(FAM)|{w+'s' for w in FAM};B.NW={'my','your','his','her','My','Your','His','Her','their','our'}|{n+'s' for n in('Liam','Hanna','Armin','Mary','Arthur')}
_c0=B.color
def color(w): return '#0a8577' if re.match(r"(Liam|Hanna|Armin|Mary|Arthur)'s",w) else _c0(re.sub(r"'s\b",'',w))
B.color=color
OPT.update(armin='ArminB',caption_les=('teach1','teach2'))
MEL=[(0,62,1),(1,67,1),(2,71,1),(3,74,2),(5,71,1),(6,72,1),(7,69,1),(8,66,1),(9,67,3)];MQ=.42   # the song of Mary and Arthur (same numbers in mix.py)
# ---- people for the family photo ----
def famcast(son=True,armx=1265,black=False,mood='happy',kid=True):
    L=[P('LiMom',130,890,.84,1),P('LiDad',285,890,.84,1),P('LiSis',470,890,.84,1),P('LiHus',625,890,.84,-1)]
    L+=[P('LiDau',385,960,.95,1)]+([P('LiSon',545,960,.95,1)] if son else [])
    L+=[P(LI,860,925,.95,1,who='Groom'),P(HA,1062,930,.95,-1,who='Bride'),P(A,armx,935,.93,-1,who='ArminB')]
    if black: L+=[P(BL,1700,905,.9,-1,who='BlackJ')]
    for p in L: p['mood']=mood
    return L
def minphoto(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-34,-30,68,58,3,'#f3e6cc');rr(c,-29,-25,58,42,2,'#a98a62');ell(c,0,-8,9,10,'#e9cda0');rr(c,-14,2,28,15,6,'#7d6a50');c.restore()
def chairphone(c,x,t,s=1,mood='happy',talk=0):
    """Mary on a phone that stands on the chair at x"""
    c.save();c.translate(x,694);c.scale(s,s);rr(c,-52,-92,104,164,16,'#05080f');c.save();rr(c,-45,-82,90,144,10);c.clip();bg.grad(c,-45,-82,90,144,'#f3dcc4','#e0b890');person(c,'Mama',0,196,.44,mood=mood,t=t,legs=False,talk=talk);c.restore();c.restore()
PAIR=[P(LI,640,1010,1.1,1,who='Groom'),P(HA,960,1015,1.1,-1,who='Bride'),P(A,1330,1010,1.1,-1,who='ArminB')]
FARM=[P('Omar',190,930,.9,1),P('Rosa',400,935,.9,1),P('Yuki',1790,935,.92,-1,who='YukiP'),P(G,1590,960,1.0,-1,who='GraceP'),P(LI,800,985,1.06,1,who='Groom'),P(HA,1050,990,1.06,-1,who='Bride'),P(A,1350,985,1.05,-1,who='ArminB')]
SH.update(
 wide=('farm',FARM,(960,560,1.04)),
 sides=('photoplace',famcast(False),(960,560,1.03)),sides2=('photoplace',famcast(True),(960,560,1.03)),sides3=('photoplace',famcast(True,black=True),(960,560,1.03)),flash=('photoplace',famcast(True,1425,True,'laugh'),(960,560,1.03)),
 pair=('photoplace',PAIR,(960,600,1.2)),couple=('photoplace',PAIR,(980,600,1.2)),
 uncle=('photoplace',[P(BL,700,1000,1.1,1,who='BlackJ'),P(HA,1080,1010,1.1,-1,who='Bride'),P(LI,1370,1005,1.08,-1,who='Groom')],(1010,600,1.25)),
 room=('blackroom',[P(BL,640,1000,1.08,1),P(A,1330,1000,1.06,-1,who='ArminB')],(960,560,1.08)),
 end=('farm',[P('Omar',190,930,.9,1,'open'),P('Rosa',400,935,.9,1,'open','laugh'),P('Yuki',1790,935,.92,-1,'wave','laugh',who='YukiP'),P(BL,1590,960,.96,-1,'open',who='BlackJ'),P(LI,700,985,1.04,1,'open','nervous',who='Groom'),P(HA,920,990,1.04,-1,'open','serious',who='Bride'),P(A,1240,990,1.08,0,'wave','happy',who='ArminB')],None))
def folks(c,L,t,**kw):
    for p in L: k=dict(p);k.pop('n');w=k.pop('who');x,y,s=k.pop('x'),k.pop('y'),k.pop('s');k.update(kw);person(c,w,x,y,s,t=t,**k)
def world(c,name,cx,cy,z,fn): c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,name);fn();c.restore()
def clampc(cx,cy,z): return min(max(cx,960/z),1920-960/z),min(max(cy,540/z),1080-540/z)
# ---- the old photo, front and back ----
def photo_(c,x,y,s,rot=0,back=False,sx=1,prog=99):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*max(.01,sx),s);rr(c,-430,-350,860,730,8,'#1c2340',.3)
    if not back:
        rr(c,-430,-362,860,730,8,'#f3e6cc');c.save();c.rectangle(-390,-322,780,600);c.clip();bg.grad(c,-390,-322,780,600,'#cbb089','#a98a62');c.new_path();c.arc(0,900,760,PI,2*PI);col(c,'#8f7350');c.fill();person(c,'Young',0,520,1.28,t=.6);col(c,'#a8763e',.42);c.rectangle(-390,-322,780,600);c.fill();c.restore();T(c,'For M., from A.',0,342,48,'#5d4030')
    else: rr(c,-430,-362,860,730,8,'#efe0c0');staff(c,-360,-110,720,prog,'#5d4030')
    c.restore()
def staff(c,x,y,w,prog=99,cl='#1d2b45',hi='#d9541e'):
    """five lines and the song; prog: seconds since the first note"""
    for i in range(5): line(c,[(x,y+i*34),(x+w,y+i*34)],cl,4,.7)
    line(c,[(x+w,y),(x+w,y+136)],cl,7);line(c,[(x,y),(x,y+136)],cl,7)
    for b_,m,d in MEL:
        st={62:0,64:1,66:2,67:3,69:4,71:5,72:6,74:7}[m];X=x+60+b_*(w-90)/12;Y=y+136+17-st*17;now=0<=prog-b_*MQ<d*MQ;k=hi if now else cl;z=1.3 if now else 1
        c.save();c.translate(X,Y);c.scale(z,z);ell(c,0,0,19,14,k,1,-.35)
        if d==3: ell(c,0,0,10,6,'#efe0c0',1,-.35)
        line(c,[(17,-4),(17,-86)],k,6) if st<5 else line(c,[(-17,4),(-17,86)],k,6);c.restore()
def horn(c,n,x,y,s,f,t,mood='happy',blow=True,**k):
    """a person who plays the trumpet"""
    person(c,n,x,y,s,face=f,pose='horn' if f>0 else 'horn',mood=mood if not blow else 'happy',t=t,**k);h=s*K[n][6];r_=.07*math.sin(t*4);trumpet(c,x+f*22*h,y-452*h,h*1.0,f,-.10+r_)
    for q in(70,104): ell(c,x+f*(22+q)*h,y-(452-14)*h,15*h,15*h,K[n][0])
def heart(c,x,y,z,a=1): c.save();c.translate(x,y);c.scale(z,z);c.new_path();c.move_to(0,46);c.curve_to(-90,-20,-46,-80,0,-34);c.curve_to(46,-80,90,-20,0,46);c.close_path();col(c,'#e0486a',a);c.fill();c.restore()
# ---- inserts ----
def find(c,r,t):
    q=segs(r);la=t-r['a'];cs=now_(q,t);scene(c,'farm',-420,-330,1.5);person(c,'Bride',430,1250,1.55,face=1,pose='open',mood='wow' if t>q[1]['t0']-.3 and not tkof(cs,HA,t) else 'happy' if cs['spk']=='N' else 'serious',talk=tkof(cs,HA,t),t=t);g=back((la-.1)/.45)
    if g>0: photo_(c,1290,400,.98*g,.03+.012*math.sin(t*1.3))
    g=pop(t,q[1]['t0'])
    if g>0: c.save();c.translate(820,250);c.scale(g,g);T(c,'?',0,90,280,'#ffd84d');c.restore()
def lcard(c,r,t):
    la=lessoncard(c,r,t,5,'Family','words',"Hanna's mother",'my, your, his, her',bgc='#1f6f78',ring='#2c8b93',z1=170,z2=140,who='ArminB')
    for k,(n,w,x,y) in enumerate((('LiMom','mother',1130,200),('LiDad','father',1760,200),('LiSis','sister',1130,800),('LiHus','brother',1750,790))):
        g=back((t-at('Family words',w+(':' if 0 else ''))+.1)/.3);X=x
        if g>0: c.save();c.translate(X,y+math.sin(t*2+k)*8);c.scale(g,g);head_(c,n,0,0,84,t,'laugh','#ffe9c2');label(c,w,0,130,46,1);c.restore()
def close2(c,t,A_,B_,la,S_=None,talk=0,z=1.45,yy=1150):
    """two people of Liam's family, Liam explains from the right side"""
    c.save();scene(c,'photoplain',-60-12*la,-210,1.5);c.restore()
    for n,x,s,f,m,ps in(A_,B_):
        if n: person(c,n,x,yy,s,face=f,mood=m,pose=ps,t=t)
    person(c,'Groom',1560,1180,1.42,face=-1,pose='point',mood='happy',talk=talk,t=t)
def parents(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];p=at("They're my parents",'parents');close2(c,t,('LiMom',430,1.42,1,'laugh' if t>p else 'happy','rest'),('LiDad',860,1.42,-1,'happy','wave' if q[0]['t1']-1<t<q[0]['t1']+.6 else 'rest'),la,talk=tkof(cs,LI,t))
    a,b=at('This is my mother','mother'),at('This is my mother','father')
    label(c,'mother',420,310,80,pop(t,a));label(c,'father',870,196,80,pop(t,b));g=pop(t,p-.1)
    if g>0: line(c,[(420,150),(420,80),(870,80),(870,130)],'#ffd84d',12);label(c,'parents',640,72,84,g,'#1d2b45')
def sister(c,r,t):
    q=segs(r);la=t-r['a'];close2(c,t,('LiSis',440,1.4,1,'happy','wave' if la<2 else 'rest'),('LiHus',900,1.38,-1,'laugh' if t>q[1]['t0'] else 'happy','rest'),la,talk=tkof(now_(q,t),LI,t));label(c,'his wife' if t>at('So my sister is his wife','his wife') else 'my sister',430,250,84,pop(t,at('This is my sister','sister')));label(c,'her husband',920,130,84,pop(t,at('this is her husband','her')))
def children(c,r,t):
    q=segs(r);la=t-r['a'];cs=now_(q,t);go=at('the son is not ready','But');u=ease((t-go)/.8);sx=960-1500*u
    scene(c,'photoplain',-60-10*la,-210,1.5);person(c,'Groom',1600,1180,1.42,face=-1,pose='point' if t<go else 'open',mood='happy' if t<go else 'wow',talk=tkof(cs,LI,t),t=t)
    if u<1: person(c,'LiSon',sx,1130,1.95,face=1 if u<=0 else -1,mood='laugh',pose='rest' if la>.6 else 'up',walk=1 if 0<u else 0,t=t)
    person(c,'LiDau',500,1130,1.85,face=1,mood='laugh' if t<go+.3 else 'wow',t=t)
    if u>.05 and u<1: [ell(c,sx+190+i*70,1010-i*14,46-i*9,34-i*7,'#ffffff',.6) for i in range(4)]
    ch=at('here are their children','children');label(c,'children',730,90,88,pop(t,ch),'#1d2b45')
    if u<=0: label(c,'son',960,300,80,pop(t,at('one son','one son')))
    label(c,'daughter',480,210,80,pop(t,at('one daughter','one daughter')))
def cake(c,r,t):
    la=t-r['a'];q=segs(r);scene(c,'farm',-700,-620,1.9);ell(c,960,1010,860,60,'#1c2340',.2);rr(c,240,330,1440,40,16,'#fdf8ee')
    # inside, under the table
    rr(c,250,364,1420,640,0,'#4a3a44');o=ease((la-.5)/.7)
    c.save();rr(c,250,364,1420,640,0);c.clip();person(c,'LiSon',960,1010,1.75,face=1,pose='eat',mood='laugh' if t>q[0]['t0']+1.8 else 'wow',sit=True,t=t,nose=False);h=1.75*.6
    for x,y,a,b in((-36,-352,20,11),(34,-344,24,13),(4,-330,28,12),(-8,-362,12,9)): ell(c,960+x*h,1010+y*h,a*1.3,b*1.3,'#fff6ea')
    c.save();c.translate(1120,985);poly(c,[(-70,0),(80,0),(80,-90),(-70,-60)],'#fff6ea');poly(c,[(-70,-24),(80,-34),(80,-54),(-70,-40)],'#f09aae');c.restore();c.restore()
    for sg in(-1,1):
        w=720*(1-o)+330*o;X=960+sg*720
        c.new_path();c.move_to(X,360);c.line_to(960+sg*(720-w),360);c.curve_to(960+sg*(720-w*.95),600,960+sg*(720-w*.7),800,960+sg*(720-w*.66),1000);c.line_to(X+sg*14,1000);c.close_path();col(c,'#fffaf0');c.fill()
        for k in range(1,5): line(c,[(X-sg*k*w/6,380),(X-sg*k*w/7.5,990)],'#e6dccb',6)
    rr(c,232,322,1456,54,20,'#ffffff')
    # the wedding cake, one piece is gone
    for k,(w,y) in enumerate(((400,322),(290,230),(180,146))): rr(c,960-w/2,y-92,w,94,14,'#fffaf0');[ell(c,960-w/2+24+i*(w-48)/6,y-88,20,16,'#f6b7c4') for i in range(7)];rr(c,960-w/2,y-14,w,14,5,'#f0e2cf')
    poly(c,[(1100,322),(1170,322),(1170,226),(1070,226)],'#e6b877');line(c,[(1086,274),(1168,274)],'#f09aae',10);heart(c,960,40,.42)
    label(c,'son',1330,560,90,pop(t,q[0]['t0']+.3))
def empty(c,r,t):
    q=segs(r);cs=now_(q,t);a=at('Now look at Hanna','Now');u=ease((t-a)/1.6);z=1.5;cx,cy=clampc(420+1150*u,565,z)
    def fn():
        L=famcast(True)[:6];folks(c,L,t,mood='laugh')
    world(c,'photoplace',cx,cy,z,fn)
    if t>a+.6:
        g=pop(t,at('There is no one','There'));
        if g>0: label(c,'no one',1040,470,120,g,'#d6293a')
    if t<a+.2: label(c,'full!',1240,330,100,pop(t,at('side is full','full')),'#2f9e63')
def teachA(c,b,r,t,q,la,ar):
    stopbar(c,la)
    if b=='teach1': g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3);card_(c,1290,500,900,330,back((la-1.0)/.35),lambda:(head_(c,'Groom',-250,0,110,t,'happy','#ffe9c2'),line(c,[(-110,0),(60,0)],'#d9541e',14),head_(c,'LiMom',210,0,110,t,'happy','#dcecf7')));return
    if b=='teach1a':
        s=q
        def row(y,h1,h2,wrong,right,w1,w2,g,ok): card_(c,960,y,1640,360,g,lambda:(head_(c,h1,-690,0,100,t,'happy','#ffe9c2') if h1 else None,h2(),T(c,wrong,170,-40,72,'#a7a0ad'),(line(c,[(-230,-64),(570,-64)],'#d6293a',10,min(1,max(0,(t-ok[0])/.3))) if t>ok[0] else None),(rich2(c,right,170,96,110) if t>ok[1] else None)))
        n0=at('The mother of Liam?','No');n1=at("Liam's mother.","Liam's mother") if [x for x in q if "We say: Liam's mother" in x['text']] else n0+1
        d0=at('The dress of Hanna?','The dress of Hanna?');nn=[x for x in q if "Hanna's dress." in x['text']][0];d1=frac(nn,"Hanna's dress")
        row(330,'Groom',lambda:head_(c,'LiMom',-450,0,100,t,'happy','#dcecf7'),'the mother of Liam',("Liam's",'mother'),0,0,pop(t,q[0]['t0']-.1),(n0,n1))
        row(730,'Bride',lambda:gown(c,-450,-140,.5),'the dress of Hanna',("Hanna's",'dress'),0,0,pop(t,d0-.1),(d1-.7,d1))
    elif b=='teach1b':
        for k,(h1,h2,w1,w2,sub,cl) in enumerate((('Groom','LiMom','a man','his mother','Liam is a man','#2f6fc4'),('Bride','Mama','a woman','her mother','Hanna is a woman','#d9507a'))):
            s=[x for x in S if sub in x['text']][0];a=frac(s,sub);d=frac(s,w2)
            card_(c,500+k*920,560,860,720,pop(t,a-.1),lambda:(head_(c,h1,-200,-130,140,t,'happy','#ffe9c2'),T(c,w1,-200,90,66,cl),(line(c,[(-40,-130),(40,-130)],cl,14),head_(c,h2,200,-130,140,t,'happy','#dcecf7'),T(c,w2.split()[0],-235,260,130,cl),T(c,'mother',120,260,108,'#d9541e')) if t>d-.1 else None))
def rich2(c,ww,x,y,z):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);a=[c.text_extents(w)[4] for w in ww];X=x-(a[0]+a[1]+z*.3)/2;b0,b1=ww[0][:-2],ww[0][-2:];w0=c.text_extents(b0)[4];T(c,b0,X,y,z,'#0a8577','l');T(c,b1,X+w0,y,z,'#d6293a','l');T(c,ww[1],X+a[0]+z*.3,y,z,'#d9541e' if ww[1] in FAM else '#1d2b45','l')
def gown(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-64,0);c.curve_to(-40,34,40,34,64,0);c.line_to(92,64);c.line_to(62,84);c.curve_to(56,130,52,160,54,186);c.curve_to(90,320,170,430,190,520);c.curve_to(70,546,-70,546,-190,520);c.curve_to(-170,430,-90,320,-54,186);c.curve_to(-52,160,-56,130,-62,84);c.line_to(-92,64);c.close_path();col(c,'#fbf8f2');c.fill_preserve();col(c,'#cfc4b2');c.set_line_width(7);c.stroke();rr(c,-56,172,112,20,10,'#f6b7c4');c.restore()
def maryscreen(c,x,y,w,h,t,mood,talk,zoom=1.32,tears=False,pose='rest'):
    """landscape phone with Mary at home, centre x,y"""
    rr(c,x-w/2-30,y-h/2-30,w+60,h+60,60,'#05080f');c.save();rr(c,x-w/2,y-h/2,w,h,36);c.clip();c.save();k=max(w/1920,h/1080)*1.25;c.translate(x-960*k,y-500*k);c.scale(k,k);field_(c,'maryroom');c.restore();person(c,'Mama',x,y+h/2+190*zoom,zoom,face=-1,mood=mood,pose=pose,talk=talk,t=t)
    if tears: [ell(c,x+sg*44*zoom/1.32-10,y+h/2+190*zoom-468*zoom*.94+((t*60+sg*17)%60),6,9,'#8fc3e8',.95) for sg in(-1,1)]
    c.restore()
def call(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'photoplain',-700,-360,1.5);z=.97+.015*la/6;sh=t>at('Mama, look','Who')
    c.save();c.translate(1250,400);c.scale(z,z);on=t>q[0]['t1']-.1
    if on: maryscreen(c,0,0,1060,630,t,'wow' if at('Who is he?','Who')+.8<t<q[3]['t0'] else 'serious' if t>q[2]['t0']-.1 and not tkof(cs,M,t) else 'happy',tkof(cs,M,t),pose='wave' if t<q[1]['t0']+1 else 'rest')
    else: rr(c,-560,-345,1120,690,60,'#05080f');rr(c,-530,-315,1060,630,36,'#2a4a5a');[ell(c,0,-50,(k*100+(t*150)%100),(k*100+(t*150)%100),'#ffffff',.07) for k in range(1,4)];head_(c,'Mama',0,-50,130,t,'happy','#f3dcc4');T(c,'Mama',0,190,80,'#ffffff')
    c.restore();person(c,'Bride',360,1230,1.5,face=1,mood='happy' if t<at('Mama, look','Who') else 'nervous',pose='show' if sh else 'open',talk=tkof(cs,HA,t),t=t)
    if sh: minphoto(c,360+97*1.47,1230-428*1.47,2.1,.05)
def callm(c,r,t):
    q=segs(r);cs=now_(q,t);tx=cs['text'];mood='happy';tears=False;pose='rest'
    if "He's my brother" in tx or "isn't there" in tx or 'his photo' in tx: mood='sad'
    if 'our song' in tx or "brother's song" in tx: mood='laugh';pose='up'
    if 'Black?' in tx: mood='wow'
    tl=tkof(cs,M,t);maryscreen(c,960,480,1800,900,t,'happy' if tl and mood=='laugh' else mood,tl,1.62,pose=pose if not tl else 'open');head_(c,'Bride',1660,230,135,t,'wow' if mood in('sad','wow') else 'laugh','#bfe0c8')
    if "That's Arthur" in tx: label(c,'my brother',470,200,96,pop(t,at("He's my brother",'my brother')))
    g=pop(t,at('that\'s my father\'s family name','Black?')) if 'Black?' in tx or 'Mary Bell' in tx or 'Bell is' in tx else 0
    if g>0:
        n=[s for s in S if "I'm Mary Bell now" in s['text']][0];a=frac(n,'Mary Bell');w=t>a-.05;c.save();c.translate(480,260);c.scale(g,g);panel(c,-330,-150,660,320 if w else 190);T(c,'Mary Black',0,-20,96,'#1d2b45')
        if w: line(c,[(5,-52),(265,-52)],'#d6293a',12);T(c,'Mary Bell',0,110,96,'#d9541e')
        c.restore()
    if 'wedding day' in tx or 'his photo' in tx: g=back((t-r['a']-.3)/.35);c.save();c.translate(470,300);c.rotate(-.05);c.scale(max(.01,g),max(.01,g));gown(c,-190,-190,.72);c.restore();photo_(c,560,320,.36*max(.03,pop(t,at('So his photo','his photo'))),.06)
def oldhouse(c,r,t):
    q=segs(r);la=t-r['a'];wood(c,'#8a6a50');c.save();c.translate(960,470);c.rotate(-.008);z=.92+.01*la;c.scale(z,z);rr(c,-900,-480,1800,900,10,'#1c2340',.3);rr(c,-900,-492,1800,900,10,'#f7eedb');c.save();c.rectangle(-860,-452,1720,820);c.clip();c.translate(-960,-530);field_(c,'parkday');rr(c,904,288,112,60,10,'#1d2b45');T(c,'12',960,332,46,'#ffd84d')
    for n,x,s,f in(('ParM',560,.92,1),('ParF',770,.92,-1),('ArtY',1130,.92,1),('MaryG',1330,.95,-1)): person(c,n,x,900,s,face=f,mood='laugh' if n in('ArtY','MaryG') else 'happy',t=t)
    c.rectangle(0,0,1920,1080);col(c,'#c8955a',.20);c.fill();c.restore()
    c.restore();a=q[0];L=[s for s in q if 'My mother' in s['text']][0];z2=[s for s in q if 'One son' in s['text']][0];l2=t>z2['t0']-.2
    label(c,'our house',960,118,70,0 if t>L['t0']-.1 else pop(t,frac([s for s in q if 'our house' in s['text']][0],'our house')),'#1d2b45')
    label(c,'mother',545,265,62,pop(t,frac(L,'My mother')));label(c,'father',790,180,62,pop(t,frac(L,'my father')))
    if not l2: label(c,'Arthur',1130,230,62,pop(t,frac(L,'Arthur')),'#1d2b45');label(c,'me',1330,370,62,pop(t,frac(L,'me.')),'#1d2b45')
    else: label(c,'son',1130,205,74,pop(t,frac(z2,'One son')));label(c,'daughter',1590,650,74,pop(t,frac(z2,'one daughter')))
def ship_(c,x,y,s,t):
    c.save();c.translate(x,y+math.sin(t*1.6)*8);c.rotate(math.sin(t*1.3)*.015);c.scale(s,s);poly(c,[(-420,0),(430,0),(340,170),(-350,170)],'#c8553d');rr(c,-420,-14,850,22,6,'#ffffff');rr(c,-120,-150,380,140,8,'#fdf8ee');[ell(c,-60+k*80,-80,22,22,'#8fc6dc') for k in range(4)];rr(c,60,-270,80,124,6,'#1d2b45');rr(c,60,-240,80,26,0,'#ffd84d')
    for k in range(4): u=(t*.3+k/4)%1;ell(c,100-u*260,-290-u*90,26+u*50,20+u*34,'#ffffff',.6*(1-u))
    c.restore()
def letter_(c,x,y,s,rot=0,a=1): c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-90,-58,180,118,8,'#1c2340',.16*a);rr(c,-90,-62,180,118,8,'#fff3d6',a);line(c,[(-88,-58),(0,8),(88,-58)],'#d9b47a',6,a);rr(c,-14,-10,28,26,13,'#d6293a',a);c.restore()
def ship(c,r,t):
    q=segs(r);h=[s for s in q if 'He writes' in s['text']][0];n=[s for s in q if 'No house' in s['text']][0];f=[s for s in q if 'forty years' in s['text']][0];la=t-r['a']
    if t<h['t0']-.3:
        bg.grad(c,0,0,1920,620,'#8fd0f0','#fdf0cf');cloud=bg.cloud;cloud(c,400,150,1.4);cloud(c,1300,110,1.1);bg.grad(c,0,600,1920,480,'#3f8fb4','#2a6a92');X=760+la*95;c.save();ship_(c,X,600,1.0,t);c.restore();person(c,'ArtY',X-260,596,.62,face=-1,pose='wave',mood='sad',t=t)
        c.save();ship_front(c,X,t);c.restore()
        for k in range(16): line(c,[((k*260+t*30)%2200-200,760+k*20),((k*260+t*30)%2200-60,760+k*20)],'#ffffff',6,.35)
        rr(c,0,900,560,180,0,'#8a7a5c');rr(c,0,890,560,18,4,'#a9764c');person(c,'MaryG',330,1010,1.05,face=1,pose='up',mood='sad',t=t);return
    scene(c,'parkday');g=at("the house isn't there",'But the house') if [s for s in S if "But the house isn't there" in s['text']] else h['t0']+2.5;u=ease((t-g)/1.2)
    rr(c,904,288,112,60,10,'#1d2b45');T(c,'12',960,332,46,'#ffd84d')
    if u>0:
        c.save();c.rectangle(410,0,1090,726);c.clip();c.push_group();bg.grad(c,410,0,1090,726,'#a9daf2','#fdf3da');bg.cloud(c,900,140,1.2);rr(c,410,640,1090,90,0,'#a88f6a');[rr(c,430+i*68,480,54,200,4,['#c9a06a','#b98f5c'][i%2]) for i in range(16)];rr(c,410,520,1090,16,0,'#a37c4c');rr(c,780,500,360,110,12,'#ffd84d');T(c,'NO HOUSE',960,574,60,'#1d2b45');c.pop_group_to_source();c.paint_with_alpha(u);c.restore()
    for k in range(9):
        a=h['t0']+.3+k*.75;v=(t-a)/1.5
        if 0<v<1: e=ease(v);X=2000+(960-2000)*e;Y=200+k%3*70+math.sin(v*PI)*-120+300*e;letter_(c,X,Y,1.0,.3*math.sin(v*6+k))
        elif v>=1: letter_(c,700+(k*97)%520,770-(k*31)%50,.8,(k%5-2)*.2)
    g=pop(t,frac(f,'forty years')-.1) if t>n['t0']-.3 else 0
    if g>0: label(c,'40 years',960,250,190,g,'#d6293a')
def ship_front(c,X,t): c.translate(X,600+math.sin(t*1.6)*8);rr(c,-420,-14,850,22,6,'#ffffff');[line(c,[(-400+k*56,-60),(-400+k*56,-10)],'#ffffff',6) for k in range(6)];line(c,[(-410,-60),(-120,-60)],'#ffffff',8)
def backx(c,r,t):
    q=segs(r);la=t-r['a'];wood(c,'#8a6a50');fl=[s for s in q if 'on the back' in s['text']][0]['t0']+.9;u=min(1,max(0,(t-fl)/.6));sx=abs(math.cos(u*PI));bk=u>.5
    x=960-330*ease((t-q[1]['t0']+.3)/.6) if not bk or u<1 else 960;x=x if not bk else 630+330*ease((t-fl-.5)/.5);z=.95+.05*ease(la/2) if not bk else 1.0+.12*ease((t-fl-.5)/.6);photo_(c,x,400,z,-.02,bk,sx,prog=99)
    if not bk:
        z_=[(at('M is for Mary','M is for'),'M','Mary',270,'#d9541e'),(at('A is for Arthur','A is for'),'A','Arthur',560,'#0a8577')]
        for a,l,w,y,cl in z_: card_(c,1460,y,640,230,pop(t,a-.1),lambda:(T(c,l,-210,50,150,cl),T(c,'=',-90,36,90,'#7c869c'),T(c,w,120,36,100,'#1d2b45')))
        if q[1]['t0']-.1<t<z_[0][0]: g=.5+.5*math.sin(t*8);rr(c,370,690,520,96,30);col(c,'#ffd84d',g);c.set_line_width(10);c.stroke()
    else: head_(c,'ArminB',1730,300,130,t,'wow','#ffe9c2',tkof(now_(q,t),A,t));label(c,'music',420,130,90,pop(t,at("It's music",'music')));label(c,'a song!',1560,690,90,pop(t,at("It's a song",'a song')))
def rosa(c,r,t):
    q=segs(r);la=t-r['a'];cl=at("she's a clown",'clown');tr=at('There is always a trumpet','trumpet');m0=q[-1]['t1']+.55;pl=t-m0;scene(c,'farm',-560,-330,1.5)
    person(c,'Omar',250,1040,1.15,face=1,mood='laugh' if pl>0 else 'happy',pose='clap' if pl>1.2 else 'rest',t=t);person(c,'YukiP',1770,1040,1.15,face=-1,mood='laugh' if pl>0 else 'happy',dance=.6 if pl>0 else 0,t=t)
    if t<tr: person(c,'Rosa',960,1150,1.5,face=1,pose='open' if t>cl else 'rest',mood='laugh' if t>cl else 'happy',nose=t>cl,t=t)
    else: horn(c,'Rosa',900,1150,1.5,1,t,blow=0<=pl<5.2,mood='laugh',nose=True)
    if t<tr+.2: c.save();c.translate(1290,1010);rr(c,-120,-160,240,170,30,'#7a3f94');c.new_path();c.arc(0,-160,60,PI,2*PI);col(c,'#5a2f70');c.set_line_width(14);c.stroke();[ell(c,x,y,18,18,k) for x,y,k in((-60,-90,'#ffd84d'),(10,-50,'#e8708a'),(60,-110,'#5fd3c0'))];c.restore()
    label(c,'trumpet',1420,250,84,pop(t,tr) if t<m0+.2 else 0)
    if pl>0: rr(c,250,16,1420,290,40,'#fffdf7',.96);staff(c,310,76,1300,pl);notes(c,1290,560,t,5,270,-150,'#7a3f94',1.1)
def wall(c,r,t):
    q=segs(r);la=t-r['a'];seven=at('seven o\'clock in the morning','seven')if 0 else at("Every Sunday, at seven",'at seven');pl=t-r['a']-.2
    rr(c,0,0,985,1080,0,'#e9c6cf');rr(c,985,0,935,1080,0,'#b9c8d0');rr(c,0,860,1920,220,0,'#9a7256');bg.window(c,90,110,220,260,'#f8d7a0');bg.window(c,1610,110,220,260,'#f8d7a0')
    # Hanna's bed
    rr(c,150,520,70,380,20,'#8a5a3c');rr(c,170,700,760,150,26,'#8a5a3c');rr(c,190,640,730,110,40,'#ffffff');k=.5+.5*math.sin(t*9)
    c.save();c.translate(330,618);c.rotate(-1.25);person(c,'HannaE',0,470,1.0,mood='nervous' if la<9 else 'sad',t=t,legs=False,look=0);c.restore()
    c.save();c.translate(330+k*4,560);c.rotate(-.25+.03*k);rr(c,-110,-60,230,120,50,'#1c2340',.12);rr(c,-110,-66,230,120,50,'#fffdf7');c.restore();line(c,[(400,640),(420,560),(350,530)],'#e58aa0',34);ell(c,346,528,20,20,'#f7d3bb')
    rr(c,470,610,460,200,50,'#6fa3b8');[line(c,[(520+i*80,616),(520+i*80,800)],'#8fbccd',8) for i in range(5)]
    ell(c,700,300,96,96,'#ffffff');ell(c,700,300,82,82,'#fdf6e3');ell(c,660,206,26,22,'#d6293a');ell(c,740,206,26,22,'#d6293a');line(c,[(700,300),(700-24,342)],'#1d2b45',12);line(c,[(700,300),(700,240)],'#1d2b45',8);T(c,'7:00',875,322,56,'#1d2b45')
    rr(c,955,0,60,1080,0,'#8a5a48');[line(c,[(955,y),(1015,y)],'#6f4538',4) for y in range(0,1080,54)]
    horn(c,'BlackP',1500,1010,1.35,-1,t,mood='serious');notes(c,1130,450,t,7,-700,40,'#d6293a',1.25)
    label(c,'Hanna',420,60,60,1,'#1d2b45');label(c,'the neighbour',1420,60,60,pop(t,at("my neighbour's song",'my')),'#1d2b45')
    g=pop(t,at('Every Sunday, at','Every'));label(c,'SUNDAY',700,140,60,g,'#d6293a')
def names(c,r,t):
    q=segs(r);bg.plain(c,'#dfe8f6','#fdf3e0');a=at('Mary Black is the sister','Mary');b=at('So Mr Black is','Mr');e=[s for s in q if s['text']=='Her brother!'][0]['t0'];ok=t>e-.05
    if ok: line(c,[(560,330),(1360,330)],'#ffd84d',26)
    card_(c,480,440,660,660,pop(t,a-.1),lambda:(head_(c,'Mama',0,-110,180,t,'laugh' if ok else 'happy','#f3dcc4'),T(c,'Mary Black',0,180,92,'#1d2b45'),T(c,'sister',0,290,76,'#d9541e')))
    card_(c,1440,440,660,660,pop(t,b-.1),lambda:(head_(c,BL,0,-110,180,t,'serious','#b9c8d0'),T(c,'Mr Black',0,180,92,'#1d2b45'),T(c,'brother' if ok else '???',0,290,76,'#d9541e')))
    head_(c,'ArminB',960,640,110,t,'wow' if ok else 'serious','#ffe9c2',tkof(now_(q,t),A,t))
    if ok: heart(c,960,320,1.25*pop(t,e)+.05*math.sin(t*6))
def dayscroll(c,t,v):
    bg.grad(c,0,0,1920,760,'#8fd0f0','#fdf3da');r_=random.Random(5);x=0;H_=[]
    while x<2880: w=min(r_.randint(200,330),2880-x);H_.append((x,w,r_.randint(260,520),r_.choice(['#d9b7a0','#b9c7dc','#c98f86','#c9c0dc','#a9c7b4'])));x+=w
    o=(t*v)%2880
    for k in(-1,0,1):
        for i,(x,w,h_,cl) in enumerate(H_):
            X=x-o+k*2880
            if X<1920 and X+w>0: rr(c,X,730-h_,w+2,h_,0,cl);rr(c,X-6,724-h_,w+12,18,3,shade(cl,.75));[rr(c,X+30+a*70,760-h_+b*100,40,62,2,'#eaf6fb') for a in range((w-30)//70) for b in range((h_-60)//100)]
    rr(c,0,728,1920,90,0,'#d3d0c6');rr(c,0,810,1920,270,0,'#767d8a');rr(c,0,806,1920,10,0,'#f1ede2');o2=(t*v*1.5)%320;[rr(c,k*320-o2,975,150,14,5,'#f1ede2',.8) for k in range(-1,8)];o3=(t*v)%960
    for k in range(-1,4): bg.tree(c,k*960-o3+300,790,1.1)
def drive(c,r,t):
    q=segs(r);la=t-r['a'];h=at('The photo is in his hand','The photo')
    if t<h-.1: dayscroll(c,la,-760);carvan(c,960,955,t,1,G,'happy',1.75,'ArminB',beam=False);[line(c,[(1560+((i*331+la*2600)%500),420+i*70),(1760+((i*331+la*2600)%500),420+i*70)],'#ffffff',7,.6) for i in range(6)]
    else: bg.grad(c,0,0,1920,1080,'#5a6272','#3a404e');c.save();rr(c,120,60,1680,520,80);c.clip();c.translate(0,-160);dayscroll(c,la,-760);c.restore();rr(c,120,60,1680,520,80);col(c,'#2a2f3a');c.set_line_width(28);c.stroke();person(c,'ArminB',640,1200,1.5,face=1,pose='show',mood='nervous',t=t);photo_(c,1180,470,.62,.05+.02*math.sin(t*9));ell(c,905,560,30,30,K[A][0])
    clockcard(c,1640,120,.9,11,35,'11:35',pop(t,q[0]['t0']+.5),'#d6293a')
T_OPEN=tt("This is Mr Black's door",0,'t1')+.55;T_SHUT=tt('Goodbye!',0,'t1')+.15;W2=[s for s in S if s['text']=='Where is this photo from?'][1];T_OP2=W2['t0']-1.0
def doorstate(t): return ease((t-T_OPEN)/.35) if t<T_SHUT else 1-ease((t-T_SHUT)/.16) if t<T_OP2 else ease((t-T_OP2)/.6)
def hallx(c,r,t):
    q=segs(r);cs=now_(q,t);b=r['shot'];la=t-r['a'];o=doorstate(t);under=b=='shut' and t>at('He puts it under','He')-.1
    if under: return underdoor(c,t,at('He puts it under','He'))
    cx,cy,z={'hall':(960,560,1.04),'hallb':(1300,520,1.6),'shut':(1060,560,1.12),'wait':(1000,560,1.08+.03*la),'open':(1130,540,1.25)}[b];cx,cy=clampc(cx,cy,z)
    def fn():
        if o>0:
            c.save();c.rectangle(1086,146,428,664);c.clip();c.save();c.translate(300,-20);field_(c,'blackroom');c.restore();rr(c,1086,146,428,664,0,'#1a1f38',.12);m='serious';p='rest'
            if b=='hallb' and la>.2: m='sad' if t<at('Goodbye','Goodbye') else 'serious'
            if b=='open': m='wow' if not tkof(cs,BL,t) else 'nervous';p='show'
            if t<T_SHUT or t>T_OP2: person(c,BL,1300,880,1.0,face=-1,mood=m,pose=p if p!='rest' or not tkof(cs,BL,t) else 'open',talk=tkof(cs,BL,t),t=t)
            if b=='open': minphoto(c,1300-97,880-428,1.7,-.06)
            c.restore();w=428*(1-o)+60*o;poly(c,[(1514,146),(1514-w,146-24*o),(1514-w,810+34*o),(1514,810)],'#7a4a33');poly(c,[(1514-w*.12,190),(1514-w*.88,190-14*o),(1514-w*.88,740+18*o),(1514-w*.12,740)],'#8c5a40')
            if o<.6: ell(c,1514-w+30,470,15,15,'#f4d06a')
        am='happy';ap='rest';gm='nervous'
        if 'police' in cs['text']: am='wow'
        if b=='shut': am='sad';gm='sad'
        if b=='wait': am='nervous'
        if b=='open': am='happy';gm='happy'
        if b=='hall' and t<T_OPEN: ap='point'
        tk=tkof(cs,A,t);person(c,G,470,985,1.0,face=1,mood=gm,t=t);person(c,'ArminB',800,990,1.03,face=1,mood='happy' if tk else am,pose='open' if tk else ap,talk=tk,t=t)
    world(c,'hallway',cx,cy,z,fn)
    if b=='hall' and t<T_OPEN and la>.2: k=[x for x in(0,.28,.56) if T_OPEN-1.15+x<t<T_OPEN-1.15+x+.16];[label(c,'KNOCK!',1180,300,80,1.05,'#7a4a33')] if k else None
    if b=='shut': clockcard(c,330,130,.95,11,45,'11:45',pop(t,at('only fifteen','only')),'#d6293a')
    if b=='hall': label(c,'You again?',1000,120,1,0)
    if b=='wait':
        for k,w in enumerate(('One minute','Two minutes')): label(c,'%d min'%(k+1),420+k*330,150,84,pop(t,at(w,w)),'#1d2b45')
def underdoor(c,t,a):
    rr(c,0,0,1920,640,0,'#7a4a33');rr(c,120,-40,760,600,10,'#8c5a40');rr(c,1040,-40,760,600,10,'#8c5a40');rr(c,0,640,1920,34,0,'#1b1210');bg.grad(c,0,670,1920,410,'#a9845f','#8a6848');[line(c,[(960+(i-8)*180,674),(960+(i-8)*330,1080)],'#94714e',5) for i in range(17)]
    u=ease((t-a-.5)/1.7);y=880-330*u;c.save();c.rectangle(0,656,1920,430);c.clip();photo_(c,960,y,.52,0);c.restore()
    if u<1: X,Y=1240,min(1010,y+170);line(c,[(1700,1200),(X+70,Y+30)],'#d29a22',120);line(c,[(X+90,Y+40),(X+40,Y+16)],K[A][0],84);[line(c,[(X+40,Y-20+i*24),(X-66,Y-30+i*22)],K[A][0],25) for i in range(4)]
def letters(c,r,t):
    q=segs(r);la=t-r['a'];wood(c,'#7a5a44');random.seed(3);bx=[s for s in q if 'Mary Bell now' in s['text']];a=frac(bx[0],'Mary Bell') if bx else 1e9;e=at('And on every letter','And')
    rr(c,150,470,1620,520,20,'#5a3f2e');rr(c,170,440,1580,520,16,'#8a6446')
    for i in range(26): letter_(c,260+(i*173)%1400,520+(i*61)%300,1.25,(i%7-3)*.09)
    u=ease((t-e+.6)/.5) if t<1e9 else 0
    if u>0:
        c.save();c.translate(960,400+260*(1-u));c.rotate(-.03);c.scale(.7+.3*u,.7+.3*u);rr(c,-560,-310,1120,650,14,'#1c2340',.3);rr(c,-560,-322,1120,650,14,'#fff6df');rr(c,370,-290,150,180,4,'#3f7fa8');poly(c,[(400,-190),(490,-190),(475,-165),(415,-165)],'#ffffff');T(c,'Mary Black',-120,-60,110,'#2a3d78');T(c,'12 Park Street',-120,60,72,'#2a3d78')
        g=pop(t,at('No Mary Black here','No Mary')-.05,.25)
        if g>0 and t<a-.1: c.save();c.translate(60,190);c.rotate(-.07);c.scale(g*(1+.4*(1-min(1,g))),g);rr(c,-450,-84,900,150,18);col(c,'#d6293a');c.set_line_width(13);c.stroke();T(c,'NO MARY BLACK HERE',0,18,74,'#d6293a');c.restore()
        if t>a-.1: line(c,[(-108,-96),(178,-96)],'#d6293a',14);T(c,'Mary Bell',-60,240,130*max(.02,pop(t,a)),'#d9541e')
        c.restore()
    if t<e-.4: label(c,'40 letters',960,240,110,pop(t,at('forty letters','forty')),'#1d2b45')
    if t>tt('Mary Black. But')-.2: head_(c,'ArminB',210,220,140,t,'wow','#ffe9c2',tkof(now_(q,t),A,t))
def teachB(c,b,r,t,q,la,ar):
    stopbar(c,la)
    if b=='teach2':
        g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3)
        for k,(n,x,y) in enumerate((('ParM',1140,330),('ParF',1420,330),('Black',1140,680),('Mama',1420,680))): 
            z=back((la-.9-k*.15)/.3)
            if z>0: head_(c,n,x,y,105*z,t,'happy','#dcecf7')
        return
    a=q[0];L1=[s for s in q if 'Here are the parents' in s['text']][0];L2=[s for s in q if 'Here are their children' in s['text']][0];a1=[s for s in q if 'Arthur is Mary' in s['text']][0];h=frac([s for s in q if 'And Hanna is her' in s['text']][0],'And Hanna');0
    on2=t>a1['t0']-.1;dx=0
    line(c,[(600,300),(1060,300)],'#c9b48a',12)
    k2=t>frac(L2,'Here are')
    if k2: line(c,[(830,300),(830,440),(600,440),(600,560)],'#c9b48a',12);line(c,[(830,440),(1060,440),(1060,560)],'#c9b48a',12)
    if t>h: line(c,[(1060,560),(1060,860)],'#c9b48a',12)
    def node(n,x,y,g,w,side,hot=False,z=1,nm=None):
        if g<=0: return
        if hot: ell(c,x,y,132,132,'#ffd84d')
        head_(c,n,x,y,108*g*z,t,'laugh' if hot else 'happy','#dcecf7')
        def lw(s_,z_): c.select_font_face('Poppins',0,1);c.set_font_size(z_);return c.text_extents(s_)[4]/2+35
        if w: label(c,w,x+side*(126+lw(w,49)),y-14,49,g)
        if nm: label(c,nm,x+side*(126+lw(nm,44)),y+76,44,g,'#1d2b45')
    node('ParM',600,300,pop(t,frac(L1,'Here')),None if t<frac(L1,'the mother') else 'mother',-1);node('ParF',1060,300,pop(t,frac(L1,'Here')+.15),None if t<frac(L1,'the father') else 'father',1)
    if t>frac(L1,'the parents'): label(c,'parents',830,300,46,pop(t,frac(L1,'the parents')),'#1d2b45')
    br=[s for s in q if 'Arthur is' in s['text']][0];si=[s for s in q if 'Mary is his' in s['text']][0];b0=frac(br,"Arthur is");s0=frac(si,'Mary is his')
    node('Black',600,600,pop(t,frac(L2,'a son')),"Mary's brother" if t>b0+.4 else 'son',-1,b0<t<s0,nm='Arthur');node('Mama',1060,600,pop(t,frac(L2,'a daughter')),'his sister' if t>s0 else 'daughter',1,s0<t<h,nm='Mary');node('Bride',1060,890,pop(t,h),'her daughter',1,True,.9,nm='Hanna')
    ar(1710,'open',f=-1,z=1.0)
def road(c,r,t):
    q=segs(r);la=t-r['a'];m0=q[0]['t1']+.5;pl=t-m0;scene(c,'farm',-560,-330,1.5);u=ease(la/2.4);X=2500-1050*u;out=la>2.7;carvan(c,X,985,t,1 if u<.98 else 0,G,'laugh',1.35,'ArminB' if not out or 1 else None,beam=False)
    if out: v=ease((la-2.7)/1.6);w=v<1;horn(c,'BlackJ',1000-330*v,1075,1.35,-1,t,walk=1 if w else 0)
    if pl>-.2: notes(c,(1000-330*ease((la-2.7)/1.6)-330 if out else X-430),430 if out else 560,t,7,-420,-110,'#1d2b45',1.2)
    else: notes(c,X-430,560,t,5,-420,-160,'#1d2b45',1.2,min(1,la))
    if pl>2.2: head_(c,'Bride',200,190,130*max(.01,pop(t,m0+2.2)),t,'wow','#bfe0c8');head_(c,'Groom',470,150,105*max(.01,pop(t,m0+2.6)),t,'wow','#bfe0c8')
def arrive(c,r,t):
    q=segs(r);la=t-r['a'];scene(c,'photoplain',-700,-420,1.6);c.save();person(c,'BlackJ',960,1280,1.75,face=-1,mood='happy' if t<at('here is her uncle','uncle') else 'nervous',pose='open',t=t);h=1.75*1.02;trumpet(c,960+158*h-30,1280-338*h-10,1.5,1,.35);ell(c,960+158*h,1280-338*h,34,34,K[BL][0]);c.restore();person(c,'ArminB',300,1230,1.4,face=1,mood='laugh',pose='clap',t=t)
    g=pop(t,at('here is her uncle','her'));label(c,'her uncle',1480,190,96,g);label(c,"her mother's brother",1480,330,62,pop(t,at('here is her uncle','her')+.5),'#1d2b45')
def meet(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'photoplain',-900,-420,1.55);k=[s for s in q if s['text']=='Arthur!'][0];b0=q[0]
    m='nervous' if t<k['t0'] else 'happy' if t<tt('hair is white, too') else 'laugh';mm='wow' if t<k['t0']-.1 else 'laugh' if t>tt('hair is white, too',0,'t1')-.1 else 'happy'
    z=.98+.02*la/8;c.save();c.translate(1270,400);c.scale(z,z);maryscreen(c,0,0,1060,640,t,mm,tkof(cs,M,t),1.4,tears=t>k['t1'],pose='wave' if k['t0']-.1<t<k['t1']+1.2 else 'rest');c.restore();person(c,'BlackJ',370,1250,1.55,face=1,mood=m,pose='rest',talk=tkof(cs,BL,t),t=t)
def meet2(c,r,t):
    q=segs(r);qt=at('And then, they are','And then');lau=t<qt;la=t-r['a']
    def L(): scene(c,'photoplain',-900,-420,1.55);person(c,'BlackJ',480,1370,1.95,face=1,mood='laugh' if lau else 'happy',t=t,look=1);h=1.95*1.02;None if lau else [ell(c,480+13+sg*25*h,1370-468*h+((t*46+sg*19)%64),8,12,'#8fc3e8',.95) for sg in(-1,1)]
    def R_(): c.save();c.translate(560,-40);c.scale(1.12,1.12);field_(c,'maryroom');c.restore();person(c,'Mama',1440,1330,2.05,face=-1,mood='laugh' if lau else 'happy',t=t,look=-1);h=2.05*.94;None if lau else [ell(c,1440-13+sg*25*h,1330-468*h+((t*50+sg*23)%64),8,12,'#8fc3e8',.95) for sg in(-1,1)]
    half(c,0,954,L);half(c,966,954,R_);rr(c,954,0,12,1080,0,'#fffdf7')
    if not lau: heart(c,960,300,1.7*pop(t,qt+.5)*(1+.04*math.sin(t*4)))
def printx(c,r,t):
    q=segs(r);la=t-r['a'];z0=at("But look at Liam's hand",'But');u=ease((t-z0-.2)/1.2);wood(c,'#9a6f50');z=.88;s=z*(1+2.6*u);px,py=(860+84-960)*z,(925-198*.95*1.05-560)*z   # Liam's left hand, the hand for the ring
    c.save();c.translate(960-px*(s/z)*u,450-py*(s/z)*u);c.rotate(-.015*(1-u));c.scale(s/z,s/z);rr(c,-860,-440,1720,900,10,'#1c2340',.3);rr(c,-860,-452,1720,900,10,'#fffdf7');c.save();c.rectangle(-820,-412,1640,820);c.clip();c.scale(z,z);c.translate(-960,-560);field_(c,'photoplace');chairphone(c,1570,3,1,'laugh');folks(c,famcast(True,1425,True,'laugh'),3.3);c.restore();c.restore()
    if u>=.9: g=pop(t,z0+1.3);c.new_path();c.arc(960,450,170*max(.01,g),0,2*PI);col(c,'#d6293a');c.set_line_width(18);c.stroke()
def hand(c,r,t):
    q=segs(r);la=t-r['a'];bg.plain(c,'#ffe3a8','#fff6df');sk=K['Groom'][0];sd=shade(sk,.84);c.save();c.translate(960,560);c.rotate(.02*math.sin(t*2));rr(c,-170,250,340,400,40,'#34507a');rr(c,-150,210,300,70,20,'#ffffff')
    for x,h_,a in((-135,300,-.16),(-46,365,-.04),(46,350,.05),(132,280,.17)): c.save();c.translate(x,-60);c.rotate(a);rr(c,-41,-h_,82,h_+90,41,sk);line(c,[(-24,-h_*.5),(24,-h_*.5)],sd,5);c.restore()
    c.save();c.translate(150,120);c.rotate(.95);rr(c,-44,-250,88,290,44,sk);c.restore();rr(c,-178,-90,356,340,90,sk)
    c.save();c.translate(46,-60);c.rotate(.05);k=.55+.45*math.sin(t*6);c.set_dash([18,14]);c.new_path();c.save();c.translate(0,-95);c.scale(1,.42);c.arc(0,0,62,0,2*PI);c.restore();col(c,'#d99a1a',k);c.set_line_width(14);c.stroke();c.set_dash([]);c.restore();c.restore()
    head_(c,'Groom',1590,330,190,t,'wow','#bfe0c8');cs=now_(q,t);head_(c,'Bride',330,330,190,t,'serious' if la>.4 else 'happy','#f6dbe2',tkof(cs,HA,t));g=pop(t,at("Where's your ring",'ring'))
    if g>0: c.save();c.translate(1330,650);c.scale(g,g);T(c,'?',0,90,260,'#d6293a');c.restore()
INS.update(find=find,lcard=lcard,parents=parents,sister=sister,children=children,cake=cake,empty=empty,call=call,callm=callm,oldhouse=oldhouse,ship=ship,back=backx,rosa=rosa,wall=wall,names=names,drive=drive,hall=hallx,hallb=hallx,shut=hallx,wait=hallx,open=hallx,letters=letters,road=road,arrive=arrive,meet=meet,meet2=meet2,print=printx,hand=hand)
# ---- lesson ----
def two(c,a,b,la_,lb,g,t,mid=None,cl='#d9541e'): pass
def sumA(c,b,r,t,q,la,ar):
    head(c,'Today you learned')
    if b=='sum1':
        if t<q[1]['t0']-.15: card_(c,960,560,1300,430,back(la/.4),lambda:(T(c,'Family words',0,-10,140,'#d9541e'),T(c,'my, your, his, her',0,130,90,'#0a8577')));return
        for k,(z,(n1,w1,n2,w2,bt)) in enumerate(zip(q[1:],(('ParM','mother','ParF','father','parents'),('ArtY','son','MaryG','daughter','children'),('Black','brother','Mama','sister',''),('Groom','husband','Bride','wife','')))):
            now=z['t0']-.1<t<z['t1']+.3;h=(bt!='')
            card_(c,520+(k%2)*880,375+(k//2)*385,840,350,pop(t,z['t0']-.1)*(1.04 if now else 1),lambda:(head_(c,n1,-210,-62 if h else -40,82,t,'happy','#dcecf7'),head_(c,n2,210,-62 if h else -40,82,t,'happy','#ffe9c2'),T(c,w1,-210,76 if h else 116,56,'#d9541e'),T(c,w2,210,76 if h else 116,56,'#d9541e'),(rr(c,-170,94,340,66,30,'#1d2b45'),T(c,bt,0,143,50,'#ffd84d')) if h else None))
    else:
        L=[('my','ArminB','I'),('your',None,'you'),('his','Groom','a man'),('her','Bride','a woman')];sx=[('My mother','My'),('Your mother','Your'),('His mother','His'),('Her mother','Her')]
        for k,(w,n,sub) in enumerate(L):
            z=[s for s in q if sx[k][0] in s['text']][0];a=frac(z,sx[k][0]);now=a-.05<t<a+1.0
            def fn():
                if n: head_(c,n,0,-120,92,t,'happy','#ffe9c2')
                else: ell(c,0,-120,99,99,'#1d2b45');T(c,'YOU',0,-98,62,'#ffd84d')
                T(c,w,0,62,92,'#0a8577');T(c,'mother',0,150,64,'#d9541e')
            card_(c,270+k*460,430,430,480,pop(t,a-.1)*(1.05 if now else 1),fn)
        z=[s for s in q if 'with a name' in s['text']][0]
        card_(c,960,850,1300,240,pop(t,z['t0']-.1),lambda:(head_(c,'Bride',-500,0,84,t,'happy','#ffe9c2'),head_(c,'Mama',500,0,84,t,'happy','#dcecf7'),rich2(c,("Hanna's",'mother'),0,34,96)))
LES.update(teach1=teachA,teach1a=teachA,teach1b=teachA,teach2=teachB,tree=teachB,sum1=sumA,sum2=sumA)
hd2=lambda *L:(lambda c,t:[head_(c,n,(i-(len(L)-1)/2)*260,0,105,t,'happy',['#ffe9c2','#dcecf7'][i%2]) for i,n in enumerate(L)])
SAY.update(say1=('This is my mother.',hd2('LiMom')),say2=("They're my parents.",hd2('LiMom','LiDad')),say3=('Is he your brother?',lambda c,t:(hd2('LiHus')(c,t),T(c,'?',190,50,150,'#d9541e'))),say4=('Her husband is a farmer.',hd2('Bride','Groom')),say5=("She's my brother's daughter.",hd2('Black','LiDau')))
TALK.update(talk1=('Who is this?',["This is Liam's ________."],None),talk2=("Yes! And is Liam Hanna's brother?",["No, he's her ________."],None),talk3=('Are you a son or a daughter?',["I'm a ________."],None),talk4=("You're one of the family now!",None,lambda c,t:card_(c,0,0,900,260,1,lambda:T(c,'Very good!',0,34,110,'#2f9e63'))))
def talkpic(c,b,t):
    if b=='talk1': head_(c,'LiSis',1640,340,95,t,'happy','#ffe9c2');head_(c,'Groom',1440,340,0.01,t)
    if b=='talk2': 0
_l0=kit.lesson
def lesson2(c,b,r,t,talk,spk):
    _l0(c,b,r,t,talk,spk);s=segs(r)[0];la=t-r['a']
    if b=='talk1' and t>s['t0']: head_(c,'LiSis',1590,340,100,t,'happy','#ffe9c2');label(c,"Liam's s...",1590,470,1,0)
    if b=='talk2' and t<=s['t1']+.05: head_(c,'Bride',1020,690,140,t,'happy','#ffe9c2');head_(c,'Groom',1340,690,140,t,'happy','#dcecf7')
kit.lesson=lesson2
Q.update({'quiz1':('Your mother and your father are your ...',['children','parents','sisters'],1,'par'),'quiz2':('Liam is a man. This is ___ mother.',['her','your','his'],2,'liam'),'quiz3':('the dress of Hanna  =',["Hanna's dress",'Hanna dress','her Hanna dress'],0,'gown'),'quiz4':("Mary is Arthur's ...",['wife','daughter','sister'],2,'mary'),'quiz5':('Who is the man in the old photo?',["Hanna's father","Mary's brother","Liam's brother"],1,'photo')})
def qpic(c,p,t,mood,dn):
    if p=='par': person(c,'LiMom',340,1130,1.05,face=1,mood=mood,t=t);person(c,'LiDad',620,1130,1.05,face=-1,mood=mood,t=t)
    elif p=='liam': person(c,'Groom',330,1130,1.05,face=1,mood=mood,pose='rest',t=t);person(c,'LiMom',630,1130,1.05,face=-1,mood=mood,t=t)
    elif p=='gown': person(c,'Bride',480,900,.95,mood=mood,t=t)
    elif p=='mary': person(c,'Mama',340,1150,1.1,face=1,mood=mood,t=t);person(c,'BlackJ',630,1150,1.1,face=-1,mood=mood,t=t);label(c,'Mary',320,390,50,1,'#1d2b45');label(c,'Arthur',630,390,50,1,'#1d2b45')
    elif p=='photo': photo_(c,480,600,.66,-.02)
QPIC[0]=qpic
# ---- scenes with people ----
def pre(c,b,r,t,cs):
    if b=='sides2': chairphone(c,1570,t,1,'happy')
    if b in('sides3','flash'): chairphone(c,1570,t,1,'laugh')
    if b=='room':
        ell(c,985,1012,250,22,'#1c2340',.2)
        for q in(-150,150): line(c,[(985+q,800),(985+q*1.1,1006)],'#5d4030',18)
        rr(c,765,776,440,34,12,'#8a5a3c');rr(c,765,772,440,16,8,'#a9714b');trumpet(c,775,742,1.05,1,.02);rr(c,1000,690,190,88,8,'#6b4a34');[letter_(c,1030+k*24,690-(k%3)*8,.42,(k-3)*.12) for k in range(6)];rr(c,1000,706,190,72,6,'#8a6446')
def mod(k,nm,b,r,t,cs,sp):
    tx=cs['text'] if cs else ''
    if b=='wide' and nm in(HA,LI): k['mood']='laugh' if nm==HA else 'happy'
    if b in('pair','couple'):
        k['still']=0
        if nm==HA: 
            k['pose']='show';k['still']=1
            if 'father is dead' in tx or 'side is empty' in tx or 'no brothers' in tx: k['mood']='sad'
            if 'Wait.' in tx or 'my uncle' in tx or 'So he' in tx: k['mood']='wow'
            if 'your brother' in tx.lower() and 'Your brother?' in tx: k['mood']='wow'
            if "You're my husband" in tx: k['mood']='serious' if sp else 'laugh'
        if nm==LI: k['mood']='serious' if 'husband, too' in tx else 'laugh' if "You're my husband" in tx or 'enough' in tx else 'nervous' if 'side is empty' in tx or 'dead' in tx or 'Quick' in tx else 'happy'
        if nm==A: k['mood']='nervous' if 'side is empty' in tx or 'dead' in tx or 'no brothers' in tx else 'laugh' if 'enough' in tx else 'happy'
        if nm==A and 'there is a man in your' in tx: k['pose']='up'
    if b=='sides2':
        if nm==HA: k['mood']='nervous'
        if nm==LI: k['mood']='nervous';k['pose']='up' if sp else 'rest'
        if nm==A: k['hide']=1
    if b=='sides3':
        g=ease((t-at('Come here','Come'))/1.2)
        if nm==A: k['X']=1265+160*g;k['walk']=1 if 0<g<1 else 0;k['mood']='laugh' if g>0 else 'happy'
        elif nm not in(HA,): k['mood']='happy' if g<=0 else 'laugh'
    if b=='flash': k['pose']='wave' if nm in('LiSon','LiDau') else 'rest'
    if b=='uncle':
        if nm==BL: k['mood']='nervous' if 'terrible' in tx or "I'm sorry" in tx or "your mother's" in tx else 'laugh'
        if nm==HA: k['mood']='happy' if 'No more' in tx else 'laugh'
        if nm==LI: k['mood']='laugh'
    if b=='room':
        if nm==BL:
            k['mood']='sad' if 'little sister' in tx or 'letters' in tx or 'angry neighbour' in tx else 'wow' if "sister's daughter" in tx else 'nervous'
            if 'angry neighbour' in tx: k['pose']='shy';k['still']=1
        if nm==A: k['mood']='laugh' if 'Hanna Bell' in tx or "sister's daughter" in tx else 'happy'
def post(c,k,nm,X,Y,sc,b,r,t,cs):
    if b in('pair','couple') and nm==HA and k['pose']=='show': h=sc*.98;minphoto(c,X-95*h,Y-430*h,1.25,-.05)
def over(c,b,r,t,cs):
    tx=cs['text'] if cs else '';la=t-r['a']
    if b=='wide':
        label(c,'Armin',1385,250,56,pop(t,at('Armin is at a wedding','Armin'))-.0,'#1d2b45');label(c,'wife',1075,270,66,pop(t,at('Hanna is the wife','the wife')));label(c,'husband',770,270,66,pop(t,at('Hanna is the wife','the husband') if [s for s in S if 'Hanna is the wife' in s['text'] and 'husband' in s['text']] else at('Liam is the husband','the husband')))
    if b=='sides':
        a,d=at("It is eleven o'clock",'eleven'),at("At twelve o'clock",'twelve')
        if t<d: clockcard(c,960,110,.9,11,0,'11:00',pop(t,a))
        else: clockcard(c,740,110,.9,12,0,'12:00',pop(t,d),'#d6293a');label(c,'family photo',1220,128,70,pop(t,at("At twelve o'clock",'family')),'#1d2b45')
    if b=='sides2' and t<at('One more minute','One'): clockcard(c,960,110,.9,12,0,'12:00',pop(t,r['a']+.4),'#d6293a')
    if b=='couple' and 'One husband' in tx: heart(c,960,130,1.3*pop(t,at('One husband','One')))
    if b=='pair' and 'my uncle' in tx: label(c,"my mother's brother",960,120,70,pop(t,cs['t0']+.4),'#1d2b45');label(c,'= my uncle',960,250,92,pop(t,at("He's my uncle",'my uncle')))
    if b=='flash':
        e=tt('One, two, three!',0,'t1')-.15
        if t<e: 
            for k,w in enumerate(('One','two','three')): 
                if t>at('One, two, three!',w): n_=k+1
            ell(c,960,180,130,130,'#1d2b45');T(c,str(n_ if t>at('One, two, three!','One') else 1),960,250,190,'#ffd84d')
        else: rr(c,0,0,W,H,0,'#ffffff',max(0,1-(t-e)/.7))
    if b=='end':
        n=tt('Next lesson');g=back((t-n+.1)/.4)
        if g>0: nextcard(c,t,6,'This, that, these, those',g)
        else: rr(c,260,40,1400,190,60,'#1d2b45');T(c,'I have one brother and two sisters. And YOU?',960,158,56,'#ffd84d')
HOOK.update(pre=pre,mod=mod,post=post,over=over)
B.SH=SH
if __name__=='__main__': main(22)
