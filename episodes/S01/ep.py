from kit import *
import kit,home
from home import *
BE,BT,KA,NI,ST,SK='Ben','BenT','Kate','Nina','Stone','ArminSk'
B.CW={'shirt','tie','jacket','pyjamas','trousers','skirt','hoodie','clothes'};B.NW={'wearing'}
OPT.update(caption_les=('teach1','teach2'))
GN,OR,NV,YE,RD='#0a8577','#d9541e','#1d2b45','#ffd84d','#d6293a'
def cross(c,x,y,r,g,cl=RD):
    if g>0: r*=g;line(c,[(x-r,y-r),(x+r,y+r)],'#ffffff',44);line(c,[(x+r,y-r),(x-r,y+r)],'#ffffff',44);line(c,[(x-r,y-r),(x+r,y+r)],cl,28);line(c,[(x+r,y-r),(x-r,y+r)],cl,28)
def check(c,x,y,r,g,cl='#2f9e63'):
    if g>0: r*=g;P_=[(x-r,y),(x-r*.3,y+r*.7),(x+r,y-r*.7)];line(c,P_,'#ffffff',r*.62);line(c,P_,cl,r*.4)
def arrow(c,x0,y0,x1,y1,cl=YE,w=16,g=1):
    if g<=0: return
    x1,y1=x0+(x1-x0)*min(1,g),y0+(y1-y0)*min(1,g);a=math.atan2(y1-y0,x1-x0);line(c,[(x0,y0),(x1,y1)],'#10182c',w+10,.35);line(c,[(x0,y0),(x1,y1)],cl,w);[line(c,[(x1,y1),(x1-math.cos(a+d)*w*2.6,y1-math.sin(a+d)*w*2.6)],cl,w) for d in(-.6,.6)]
def confetti(c,t,t0,n=70,seed=1):
    u=t-t0
    if u<0: return
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(40,1880);v=r.uniform(170,330);y=-60-r.uniform(0,500)+v*u;cl=r.choice([YE,RD,'#3f7fb8','#2f9a7a','#e58aa0','#ffffff'])
        if y<1100: c.save();c.translate(x+math.sin(u*3+i)*26,y);c.rotate(u*r.uniform(-4,4)+i);rr(c,-11,-6,22,12,2,cl);c.restore()
_f0=kit.frac
def frac(s,sub):
    if sub in s['text']: return _f0(s,sub)
    z=[k for k in S if k['shot']==s['shot'] and k['scene']==s['scene'] and sub in k['text']]
    if not z: raise ValueError((sub,s['text']))
    return _f0(z[0],sub)
def at(sub,word=None,n=0): return frac([s for s in S if sub in s['text']][n],word or sub)
def dim(c,a=.3): rr(c,0,0,W,H,0,'#10182c',a)
def world(c,cx,cy,z,fn):
    cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);fn();c.restore()
mix_=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a,b))
def talk_(s,w,t): v=tkof(s,w,t);return dict(talk=v)
# ---- places ----
def desk_(c,t,x=900,who=BE,laptop_=1,ben=True,cat_=None,roll=0,photo=1,**k):
    """Ben at his table, seen with his legs. floor 940"""
    field_(c,'benroom' if photo else 'benroom0')
    if ben: chairback(c,x,945,1.12,t,roll);person(c,who,x,930,1.22,sit=True,t=t,**k)
    if cat_: home.cat(c,*cat_[:4],t=t,mode=cat_[4])
    for q in(700,1330): rr(c,q,716,26,226,5,'#7d4f33')
    rr(c,650,692,760,34,8,'#a9714b');rr(c,650,692,760,12,6,'#c98f5b')
    if laptop_: laptop(c,1240,694,1.05)
def stone_(c,w,h,t,s=None,z=1.0,dx=0,mood='happy',pose='rest',wall=1,who=ST,look=0):
    """what the camera of Miss Stone sees, in a box w x h; z 1: only she, a piece of the wall; smaller z: the whole wall"""
    k=w/1920;c.save();c.scale(k,k);c.translate(960,560);c.scale(1.9*z,1.9*z);c.translate(-960,-470 if z>.8 else -470-(1-z)*100);scene(c,'swwall')
    person_x=960+dx;rr(c,person_x-150,520,300,600,60,'#46506a');person(c,who,person_x,1230,1.55,mood=mood,pose=pose,legs=False,t=t,talk=tkof(s,ST,t) if s else 0,look=look);c.restore()
def screen(c,t,x,y,w,s,**k): laptopfront(c,x,y,w,lambda:stone_(c,w,w*.6,t,s,**k))
def bigleg(c,t,s,**k): pass
# ---- opening ----
def openx(c,r,t):
    q=segs(r);s=q[0];la=t-r['a'];world(c,940,470,1.42+.02*la,lambda:(desk_(c,t,mood='happy',face=1,pose='rest')));rr(c,0,850,W,230,0,'#a9714b');rr(c,0,850,W,26,0,'#c98f5b')
    g=pop(t,at('job interview','job'));label(c,'job interview',1430,150,84,g);g2=pop(t,at('job interview','computer'));label(c,'9:00',1430,290,72,g2,NV)
def topx(c,r,t):
    q=segs(r);s=q[0];la=t-r['a'];world(c,900,520,1.75+.02*la,lambda:desk_(c,t,mood='happy',pose='rest',laptop_=0));rr(c,0,930,W,150,0,'#a9714b');rr(c,0,930,W,22,0,'#c98f5b')
    for w,a,x,y,x1,y1 in(('a white shirt','shirt',350,330,850,560),('a blue tie','tie',1560,420,960,620),('a black jacket','jacket',360,640,780,700)):
        k=frac(s,'white' if a=='shirt' else 'blue' if a=='tie' else 'black');g=pop(t,k)
        if g>0: label(c,w,x,y,78,g);arrow(c,x+(300 if x<900 else -240),y,x1,y1,YE,13,(t-k-.2)/.3)
    check(c,1560,190,90,pop(t,at('white shirt','Perfect')))
def downx(c,r,t):
    q=segs(r);b=q[1];u=ease((t-q[0]['t1']-.05)/.9);cx,cy,z=mix_((900,520,1.77),(900,835,1.9),u);world(c,cx,cy,z,lambda:desk_(c,t,mood='happy',pose='rest',laptop_=0))
    g=pop(t,frac(b,'yellow'));label(c,'yellow pyjamas',400,200,84,g);k=frac(b,'With');g=pop(t,k)
    if g>0:
        for i in range(3): c.save();c.translate(1500+i*110,200+math.sin(t*6+i)*10);c.scale(3.0*g,3.0*g);duck(c,0,0,1,1,'#ffcf3f');c.restore()
        label(c,'ducks!',1600,330,84,g)
def ask(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.2;la=t-r['a'];u=ease((t-n)/.6);world(c,900,600+40*u,1.25+.15*u,lambda:desk_(c,t,mood='laugh' if t<n else 'nervous',pose='open' if s['spk']==BE else 'rest',talk=tkof(s,BE,t)))
    if t<n:
        g=pop(t,at("The boss can't",'boss'))
        if g>0: head_(c,ST,1560,250,150*g,t,'happy','#cfd8f0');label(c,'the boss',1560,480,64,g,NV)
        label(c,'my legs',420,800,70,pop(t,at("The boss can't",'legs')))
    else: label(c,"Don't stand up!",1480,150,84,pop(t,n+.2),RD)
def lcard(c,r,t):
    la=t-r['a'];q=segs(r);s=q[0];rr(c,0,0,W,H,0,'#b98410');ell(c,1470,560,480,480,'#d9a12a');rr(c,120,150,640,88,44,'#1d2b45');T(c,'ENGLISH STORY  |  A1',440,210,46,'#ffd84d');T(c,'Clothes',120,420,170,'#ffffff','l');T(c,'What is he wearing?',120,560,72,'#ffffff','l')
    T(c,"Armin's English Stories",120,1000,44,'#ffffff','l');c.save();c.new_path();c.arc(1470,560,480,0,2*PI);c.clip();person(c,A,1470,1400,1.72,face=-1,pose='wave' if la<2 else 'open',talk=tkof(s,A,t),t=t);c.restore();a=at("Today's story is about",'clothes')
    for i,(x,y,fn) in enumerate(((210,770,lambda:trousers(c,0,-95,.46,'#ffcf3f',0,1)),(450,770,lambda:tie_(c,0,0,.9)),(690,770,lambda:skirt_(c,0,0,.8)))):
        g=pop(t,a+i*.3)
        if g>0: c.save();c.translate(x,y);c.scale(g,g);ell(c,0,0,108,108,'#fffdf7');fn();c.restore()
def tie_(c,x,y,s=1): c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-26,-84),(26,-84),(18,-46),(44,60),(0,96),(-44,60),(-18,-46)],'#2f6fc4');line(c,[(-20,-46),(20,-46)],'#1d4f94',7);[line(c,[(-27+q*0-abs(q)*2,-4+q*34),(27,-22+q*34)],'#7fb0ea',7) for q in range(3)];c.restore()
def skirt_(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-48,-84);c.line_to(48,-84);c.curve_to(64,-20,92,40,100,84);c.curve_to(40,100,-40,100,-100,84);c.curve_to(-92,40,-64,-20,-48,-84);c.close_path();col(c,'#d9486e');c.fill();rr(c,-52,-92,104,22,6,'#b93359')
    for i,(a,b) in enumerate(((-24,-44),(22,-28),(-46,10),(4,18),(50,30),(-66,62),(-18,64),(34,70),(76,66))): [ell(c,a+math.cos(k*1.257)*9,b+math.sin(k*1.257)*9,8,8,'#ffffff' if i%2 else '#ffd84d') for k in range(5)];ell(c,a,b,5,5,'#e8752a')
    c.restore()
def shirt_(c,x,y,s=1,cl='#ffffff'):
    c.save();c.translate(x,y);c.scale(s,s);d='#c9d2dc' if cl=='#ffffff' else shade(cl,.8);poly(c,[(-40,-84),(40,-84),(100,-40),(74,8),(56,-6),(56,88),(-56,88),(-56,-6),(-74,8),(-100,-40)],d);poly(c,[(-38,-79),(38,-79),(92,-39),(72,-1),(51,-15),(51,83),(-51,83),(-51,-15),(-72,-1),(-92,-39)],cl);poly(c,[(-36,-86),(0,-50),(36,-86),(20,-92),(-20,-92)],d);line(c,[(0,-46),(0,80)],d,4);[ell(c,8,-24+q*30,4,4,d) for q in range(4)];c.restore()
def jacket_(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-44,-88),(44,-88),(104,-44),(96,74),(66,74),(64,0),(62,92),(-62,92),(-64,0),(-66,74),(-96,74),(-104,-44)],'#262d3d');poly(c,[(-28,-88),(28,-88),(0,10)],'#fbf6ee');line(c,[(-30,-88),(0,10),(30,-88)],'#46506a',9);line(c,[(0,10),(0,90)],'#46506a',4);[ell(c,10,30+q*28,5,5,'#8d98a4') for q in range(2)];c.restore()
# ---- before nine ----
def kate(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];w=at("washing machine",'washing')
    world(c,1000,560,1.04+.005*la,lambda:(desk_(c,t,x=940,mood='happy' if 'interview' not in s['text'] else 'nervous',face=-1,talk=tkof(s,BE,t),pose='open' if s['spk']==BE and tkof(s,BE,t) else 'rest'),person(c,KA,400,1000,1.2,face=1,mood='wow' if s['spk']==KA else 'happy',talk=tkof(s,KA,t),pose='point' if 'trousers' in s['text'] and s['spk']==KA else 'up' if 'interview' in s['text'] else 'rest',t=t)))
    if s is q[0]: clockcard(c,1560,170,1.1,8,55,'8:55',pop(t,frac(s,'five')));label(c,'wife',420,150 if 0 else 230,80,pop(t,frac(s,'wife')))
    if t>w-.15 and s['spk']==BE:
        g=pop(t,w);c.save();c.translate(1590,300);c.scale(g,g);ell(c,0,0,245,245,'#ffffff');c.save();c.new_path();c.arc(0,0,232,0,2*PI);c.clip();bg.grad(c,-240,-240,480,480,'#dcefee','#a9cfcd');washer(c,20,195,1.0,op=0);c.save();c.translate(20,45);c.rotate(t*4);trousers(c,0,-60,.26);c.restore();c.restore();c.restore();label(c,'washing machine',1500,610,66,g)
    if 'nine' in s['text'] and s['spk']==KA: clockcard(c,1560,170,1.1,9,0,'9:00',pop(t,frac(s,'nine')),RD)
def plan(c,r,t):
    q=segs(r);s=q[0];d=frac(s,'Down');u=ease((t-d+.2)/.6);cx,cy,z=mix_((900,500,1.6),(900,800,1.75),u);world(c,cx,cy,z,lambda:desk_(c,t,mood='laugh' if not tkof(s,BE,t) else 'happy',talk=tkof(s,BE,t),pose='open',laptop_=0))
    label(c,'a boss',1500,300,110,pop(t,frac(s,'boss')) if t<d-.1 else 0,NV);label(c,'a duck',1560,300,110,pop(t,s['t1']-.45))
def nina(c,r,t):
    q=segs(r);s=now_(q,t);b=q[1]['t0']-.2
    if t<b:
        la=t-r['a'];world(c,960,560,1.05+.01*la,lambda:(field_(c,'kitchen1'),toaster(c,1240,592,.95,t),person(c,NI,760,960,1.5,face=1,mood='happy',pose='point',t=t)));label(c,'daughter',420,300,88,pop(t,frac(q[0],'daughter')));label(c,'toast',1560,330,88,pop(t,frac(q[0],'toast')))
    else:
        world(c,960,580,1.08,lambda:(desk_(c,t,x=980,face=-1,mood='nervous',talk=tkof(s,BE,t),pose='shh' if s['spk']==BE else 'rest'),person(c,NI,480,1000,1.4,face=1,mood='laugh' if not tkof(s,NI,t) else 'happy',pose='point' if s['spk']==NI else 'rest',talk=tkof(s,NI,t),t=t)))
        if s['spk']==BE: clockcard(c,1560,170,1.1,9,0,'9:00',pop(t,frac(s,'nine')),RD)
# ---- the call ----
def callx(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];b=r['shot'];scene(c,'benroom0',-180,-60,1.25);dim(c,.12);md='happy'
    screen(c,t,840,110,960,s,mood='serious' if b=='ready' and s['spk']==ST else 'happy',pose='open' if tkof(s,ST,t) else 'rest')
    person(c,BE,400,1290,1.62,face=1,mood='laugh' if s['spk']==ST and 'tie' in s['text'] else 'nervous' if b=='ready' and not tkof(s,BE,t) else 'happy',pose='self' if s['spk']==BE and 'new' in s['text'] else 'open' if tkof(s,BE,t) else 'rest',talk=tkof(s,BE,t),legs=False,t=t)
    if 'tie' in s['text']: c.save();g=pop(t,frac(s,'tie'));c.translate(720,300);c.scale(g,g) if g>0 else c.scale(.01,.01);ell(c,0,0,118,118,'#ffffff');tie_(c,0,0,.95);c.restore()
    if b=='ready' and s['spk']==BE:
        g=pop(t,s['t0']+.5)
        if g>0: c.save();c.translate(700,250);c.scale(g,g);ell(c,0,0,170,170,'#ffffff');trousers(c,0,-125,.6,'#ffcf3f',0,1);c.restore()
def catx(c,r,t):
    q=segs(r);s=now_(q,t);b=q[1]['t0']-.1;u=ease((t-r['a']-1.2)/1.2);j=math.sin(t*22)*5 if t>b else 0
    world(c,930,740 if t<b else 690,1.55 if t<b else 1.35,lambda:(desk_(c,t,x=900+j,mood='wow' if t<b else 'laugh' if not tkof(s,BE,t) else 'happy',talk=tkof(s,BE,t),pose='rest' if t<b else 'up',laptop_=t>b,cat_=(1500-420*u,955,.86,-1,'sit' if t<b-.4 else 'paw')),))
    label(c,'a cat',1500,330,96,pop(t,frac(q[0],'cat')) if t<b else 0)
def okay(c,r,t):
    q=segs(r);s=now_(q,t);scene(c,'benroom0',-180,-60,1.25);dim(c,.12);screen(c,t,840,110,960,s,mood='wow' if 'Stop?' in s['text'] and not tkof(s,ST,t) else 'serious' if s['spk']==ST else 'happy',pose='open' if tkof(s,ST,t) else 'rest');j=math.sin(t*22)*4
    person(c,BE,400+j,1290,1.62,face=1,mood='laugh' if s['spk']==ST else 'happy',pose='open',talk=tkof(s,BE,t),legs=False,t=t)
def photo(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.25
    if t<n: scene(c,'benroom0',-180,-60,1.25);dim(c,.12);screen(c,t,840,110,960,s,mood='happy',pose='point' if t<s['t0']+3 else 'open');person(c,BE,400,1290,1.62,face=1 if t<frac(s,'Is that') else -1,mood='happy' if t<frac(s,'Show') else 'wow',legs=False,t=t);g=pop(t,frac(s,'photo'));(c.save(),c.translate(700,230),c.scale(max(.01,g),max(.01,g)),frame_(c,0,0,1.05),c.restore()) if g>0 else None;label(c,'photo',700,430,64,g)
    else:
        world(c,820,570,1.12,lambda:desk_(c,t,x=960,face=-1,mood='nervous',pose='rest'));k=frac(q[1],'on the wall');label(c,'on the wall',560,400,72,pop(t,k));k=frac(q[1],"can't");label(c,"can't stand up!",1500,160 if 0 else 460,70,pop(t,k),RD)
def rollx(c,r,t):
    q=segs(r);a=q[0]['t1']+.1;b=q[1]['t0']-.15;s=now_(q,t);L=b-a;v=(t-a)/L
    x=960-270*ease(v/.38)+270*ease((v-.6)/.38) if t>a else 960;has=v>.5;mv=(-1 if v<.4 else 1 if v>.6 else 0) if 0<v<1 else 0
    cx,cy,z=mix_((860,560,1.12),(940,560,1.42),ease((t-b)/.5));f=-1 if v<.6 else 0
    if t<a: cx,cy,z=mix_((900,560,1.12),(900,790,1.5),ease((t-q[0]['t0'])/.7)*(1-ease((t-q[0]['t1']+.25)/.35)))
    def fn():
        desk_(c,t,x=x,roll=mv,photo=not has,face=f if t<b else 1,mood='nervous' if v<1 else 'happy',pose=('point' if .3<v<.5 else 'rest') if t<b and not has else 'hold2' if 0 else 'give' if has else 'rest',talk=tkof(s,BE,t))
        if has: frame_(c,x+215 if f>=0 else x-215,520,.72)
    world(c,cx,cy,z,fn);label(c,'wheels',1480,330,96,pop(t,frac(q[0],'wheels')) if t<a+.1 else 0)
    if a<t<b: [line(c,[(x*1.12-0+(-1 if mv>0 else 1)*(150+k*20)+(-60),720+k*40),(x*1.12+(-1 if mv>0 else 1)*(250+k*26)-60,720+k*40)],'#ffffff',8,.7) for k in range(4)] if mv else None
def tea(c,r,t):
    q=segs(r);s=now_(q,t);a=q[0]['t1']+.05;b=q[1]['t0'];v=(t-a)/(b-a+.6);dx=620*ease(v) if v>0 else 0;bk=ease((t-frac(q[1],'Her'))/1.2);dx=620*ease(v)*(1-bk) if v>0 else 0
    bg.grad(c,0,0,W,H,'#e6d3b4','#c9a97a');screen(c,t,310,70,1300,s,dx=dx,mood='happy',pose='open' if tkof(s,ST,t) else 'rest',z=1.0-.12*ease(v) if v>0 else 1.0)
    k=frac(q[1],'Her');label(c,'wheels, too!',960,150,96,pop(t,k+.4));T(c,'?',960,470,300*max(.01,pop(t,b+.2)),'#ffffff') if b<t<k else None
# ---- the trousers ----
def wash(c,r,t):
    q=segs(r);s=now_(q,t);sm=q[1]['t0']-.15;la=t-r['a']
    def fn():
        field_(c,'laundry');person(c,KA,820,1000,1.35,face=0,mood='happy' if t<sm else 'wow' if not tkof(s,KA,t) else 'sad',pose='hold2',talk=tkof(s,KA,t),t=t);n3=q[-1]['t0']-.2
        if t>n3-.6: person(c,NI,380 ,1010,1.35,face=1,mood='laugh' if not tkof(s,NI,t) else 'happy',pose='point' if tkof(s,NI,t) else 'rest',talk=tkof(s,NI,t),t=t);home.cat(c,1200,1005,.9,-1,t,'sit')
    world(c,960,560,1.05+.01*la,fn);u=ease((t-sm)/.35);S_=1.0-.72*u;x,y=880*1.0,560
    bx=lambda:(c.save(),c.translate(813,590),trousers(c,0,-30,S_,'#22262f',.03*math.sin(t*5)),c.restore())
    bx();label(c,'clean',1240,430,88,pop(t,frac(q[0],'clean')) if t<sm else 0);label(c,'very small!',1300,420,100,pop(t,frac(q[1],'very')) if t<q[-1]['t0']-.2 else 0,RD)
def bell(c,r,t):
    q=segs(r);s=now_(q,t);op=ease((t-q[0]['t0']+.6)/.5);X,Y0,w,h=1040,130,560,750;tr=q[1]['t0']-.1;la=t-r['a']
    def fn():
        scene(c,'benroom1',0,0,1.0);rr(c,X-34,Y0-34,w+68,h+34,8,'#5d4030');c.save();c.rectangle(X,Y0,w,h);c.clip();scene(c,'daystreet',500,150,.8)
        if op>0: person(c,A,X+290,905,1.2,face=-1,mood='happy' if t<q[3]['t0'] else 'nervous' if s is not q[-1] else 'wow',talk=tkof(s,A,t),pose=('wave' if s is q[0] and t<s['t0']+1.3 else 'open') if tkof(s,A,t) else 'rest',t=t)
        c.restore()
        if op<1: hh=w*(1-.86*op);bg.grad(c,X,Y0,hh,h,'#c8553d','#a13f2b');rr(c,X+hh*.14,Y0+60,hh*.72,250,6,'#b34a34');rr(c,X+hh*.14,Y0+370,hh*.72,300,6,'#b34a34');ell(c,X+hh*.9,Y0+390,13,13,'#f4d06a')
        else: bg.grad(c,X,Y0,w*.14,h,'#c8553d','#a13f2b')
        person(c,KA,600,1000,1.32,face=1,mood='happy' if t<tr else 'wow' if not tkof(s,KA,t) else 'happy',pose='point' if t>tr and s['spk']==KA else 'rest',talk=tkof(s,KA,t),t=t)
    z,cy=(1.03,560)
    if tr<t<q[2]['t0']-.1: u=ease((t-frac(q[1],'trousers')+.35)/.5);cx,cy,z=mix_((960,560,1.03),(1330,740,1.7),u)
    else: cx=1000
    world(c,cx,cy,z,fn);label(c,'Ding dong!',560,150,96,pop(t,r['a']+.25) if t<q[0]['t0']-.5 else 0);g=pop(t,frac(q[0],'milk')) if t<tr else 0
    if g>0: c.save();c.translate(1780,330);c.scale(g,g);ell(c,0,0,120,120,'#ffffff');poly(c,[(-44,-70),(44,-70),(36,76),(-36,76)],'#c9dbe6');poly(c,[(-40,-34),(40,-34),(35,70),(-35,70)],'#ffffff');line(c,[(-44,-70),(-36,76),(36,76),(44,-70)],'#8fb0c4',6);T(c,'?',0,38,70,OR);c.restore()
    label(c,'trousers!',520,190,110,pop(t,frac(q[1],'trousers')) if tr<t<q[2]['t0']-.1 else 0)
def skirtx(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a']
    def fn(): scene(c,'benroom1',0,0,1.0);shadowbox(c,1450,150,330,420,10);rr(c,1450,150,330,420,10,'#8a5a3c');rr(c,1470,170,290,380,6,'#cfe3ea');person(c,SK,1080,985,1.35,face=-1 if t>q[1]['t0']-.2 else 0,mood='nervous' if s is q[0] else 'happy',talk=tkof(s,A,t),pose='open' if tkof(s,A,t) else 'shy' if s is q[0] else 'rest',t=t);person(c,NI,500,985,1.35,face=1,mood='laugh' if not tkof(s,NI,t) else 'happy',pose='point' if tkof(s,NI,t) else 'rest',talk=tkof(s,NI,t),t=t)
    world(c,960,560,1.04+.006*la,fn);label(c,'a long skirt',1540,740 if 0 else 640,84,pop(t,frac(q[0],'long')) if s is q[0] else 0)
    if s is q[-1]: label(c,'milk?',1500,400,90,pop(t,frac(s,'milk')))
def under(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];b=q[1]['t0']-.2
    def fn():
        desk_(c,t,ben=False,cat_=(1290,955,.72,-1,'sit'));c.save();c.rectangle(0,726,1920,400);c.clip();person(c,BE,960,1172,.72,face=1 if t>b else -1,mood='nervous' if t<q[2]['t0'] else 'happy',talk=tkof(s,BE,t),pose='open' if tkof(s,BE,t) else 'rest',legs=False,t=t);c.restore();trousers(c,1090,935,.62,'#2c3240',PI/2)
    world(c,960,740,1.55+.01*la,fn)
    g=pop(t,b+.05)
    if g>0: head_(c,ST,300,250,165*g,t,'wow' if not tkof(s,ST,t) else 'happy','#cfd8f0',tkof(s,ST,t));T(c,'?',540,310,190*g,'#ffffff')
    label(c,'under the table',1480,150,78,pop(t,frac(q[0],'under')) if t<b else 0);k=pop(t,frac(q[2],'pen')) if t>q[2]['t0'] else 0;label(c,'my pen?',1480,170,84,k)
def leg(c,r,t):
    q=segs(r);s=q[0];one=frac(s,'One');o2=frac(s,'And');world(c,900,820,1.95,lambda:(desk_(c,t,x=900+math.sin(t*9)*3,who='BenH' if t>one else BE,mood='nervous',laptop_=0),));label(c,'1',420,330,150,pop(t,one),GN);check(c,560,300,60,pop(t,one+.5));label(c,'2 ...',1500,330,150,pop(t,o2+.3),OR)
# ---- the toast ----
def toastx(c,r,t):
    la=t-r['a'];q=segs(r);world(c,960,480,1.25+.03*la,lambda:(field_(c,'kitchen1'),toaster(c,960,592,1.25,t,min(1,la/3.2),la>1.2)));label(c,'Nobody!',480,330,110,pop(t,frac(q[0],'Nobody')),RD)
def alarm(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];j=math.sin(t*50)*4;f=.5+.5*math.sin(t*12)
    def fn(): field_(c,'kitchen1');toaster(c,1000,592,1.05,t,1,1);person(c,NI,420,1000,1.5,face=1,mood='wow' if not tkof(s,NI,t) else 'nervous',pose='point' if s['spk']==NI else 'up',talk=tkof(s,NI,t),t=t);person(c,KA,1500,1000,1.35,face=-1,mood='wow' if not tkof(s,KA,t) else 'serious',pose='up',talk=tkof(s,KA,t),t=t)
    world(c,960+j,560,1.06,fn);rr(c,0,0,W,H,0,'#e0301e',.16*f);x,y=960,130;ell(c,x,y,86,86,'#10182c',.2);ell(c,x,y-4,82,82,'#ffffff');ell(c,x,y-4,46,46,'#e8edf2');ell(c,x,y-4,20,20,RD if f>.5 else '#7a1c1c');[(c.new_path(),c.arc(x,y,110+k*34,-.5,.5),col(c,RD,f),c.set_line_width(10),c.stroke(),c.new_path(),c.arc(x,y,110+k*34,PI-.5,PI+.5),c.stroke()) for k in range(3)]
    label(c,'BEEP! BEEP!',960,300,80,pop(t,r['a']+.2) if t<q[0]['t0']-.1 or f>.3 else .9,RD)
def standup(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.3;f=.5+.5*math.sin(t*12)
    if t<n: scene(c,'benroom0',-180,-60,1.25);dim(c,.12);screen(c,t,840,110,960,s,mood='serious',pose='up' if t>frac(s,'Now') else 'open');person(c,BE,400,1290,1.62,face=1,mood='wow',pose='up',legs=False,t=t);rr(c,0,0,W,H,0,'#e0301e',.12*f);return
    u=back((t-q[1]['t0']-.1)/.6);y=900+150*(1-u)
    def fn():
        field_(c,'benroom');chairback(c,1330,945,1.1,t);c.save();person(c,BE,820,y+30,1.2,mood='wow',pose='up',t=t);c.restore();trousers(c,600,905,.3,'#22262f',1.5);rr(c,470,915,170,36,16,'#22262f');rr(c,380,694,0,0,1,NV)
    world(c,900,580,1.1,fn);rr(c,0,0,W,H,0,'#e0301e',.10*f)
CR=(('x3',150,.92),('Pj_',0,0),('Tom',330,1.0),('x12',1600,1.0),('Bea_',0,0),('x20',1780,.95),('x7',500,.9),('x27',1430,.95))
def crowd_(c,t,mood='laugh',only=None):
    for w,x,s in CR:
        if w in K: person(c,w,x,900 if s<.95 else 940,s,face=1 if x<900 else -1,mood=mood,t=t+x)
def openlap(c,x,y,s=1,rot=0):
    """an open laptop that somebody carries: we see its back"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-130,0),(130,0),(118,-150),(-118,-150)],'#8d98a8');poly(c,[(-122,-6),(122,-6),(111,-143),(-111,-143)],'#aab3c0');ell(c,0,-78,18,18,'#dfe5ec');rr(c,-134,-4,268,16,6,'#6d7888');c.restore()
def benst(c,x,y,s,t,**k): person(c,k.pop('who',BE),x,y,s,t=t,pose=k.pop('pose','lap'),**k);h=1.06*s;openlap(c,x,y-262*h,.72*s)
def street(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.2;u=ease((t-frac(q[0],'looking'))/.8);dn=ease((t-frac(q[1],'And yellow')+.2)/.5) if t>n else 0;cx,cy,z=mix_(mix_((960,560,1.03),(960,520,1.5),u),(960,760,1.9),dn)
    if n>t: cx,cy,z=mix_((960,560,1.03),(960,560,1.25),u)
    elif dn==0: cx,cy,z=960,440,1.7
    else: cx,cy,z=mix_((960,440,1.7),(960,760,1.9),dn)
    world(c,cx,cy,z,lambda:(field_(c,'daystreet'),crowd_(c,t),person(c,KA,700,930,1.05,face=1,mood='nervous',t=t),person(c,NI,1230,930,1.05,face=-1,mood='laugh',t=t),benst(c,960,960,1.25,t,mood='nervous',look=math.sin(t*3))))
    if t>n:
        for w,k,x,y in(('a black jacket','jacket',400,330),('a blue tie','tie',1520,330)): label(c,w,x,y,80,pop(t,frac(q[1],'black' if k=='jacket' else 'blue')) if dn<=0 else 0)
        label(c,'yellow ducks!',400,300,100,pop(t,frac(q[1],'yellow')))
def behind(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];u=ease((t-r['a']-1.0)/.7);x=1180
    world(c,*mix_((960,560,1.2),(1190,560,1.45),u),lambda:(field_(c,'daystreet'),crowd_(c,t,'laugh' if u>.5 else 'happy'),person(c,SK,960+300*u,945,1.12,face=-1 if t<q[1]['t0'] else 0,mood='happy',talk=tkof(s,A,t),pose='wave' if s['spk']==A else 'rest',t=t),benst(c,860,965,1.2,t,mood='wow' if u>.8 else 'nervous',face=1 if u>.8 else 0)));label(c,'in a skirt',1560,120,84,pop(t,frac(q[0],'in a')))
def computer(c,r,t):
    q=segs(r);s=q[0];b=frac(s,'But')-.2;o=frac(s,'And')
    if t<b: la=t-r['a'];world(c,960,560,1.1,lambda:(field_(c,'daystreet'),person(c,NI,900,980,1.5,face=0,mood='laugh',pose='show',t=t),person(c,KA,1330,960,1.25,face=-1,mood='happy',t=t)));c.save();c.translate(1090,500);c.rotate(.1);rr(c,-70,-70,140,140,24,'#3a2a22');rr(c,-52,-52,104,104,16,'#1f1613');c.restore();label(c,'only toast',480,300,96,pop(t,frac(s,'toast')));return
    scene(c,'daystreet',-300,-150,1.4);dim(c,.15);screen(c,t,400,60,1120,None,mood='wow' if t>o else 'serious',look=0)
    for sg in(-1,1): line(c,[(960+sg*1100,1150),(960+sg*640,640)],'#262d3d',130);ell(c,960+sg*610,560,62,72,K[BE][0]);[line(c,[(960+sg*600,520+k*34),(960+sg*545,516+k*34)],K[BE][0],30) for k in range(4)]
    label(c,'open!',960,150,130,pop(t,frac(s,'open')),RD)
def see(c,r,t):
    q=segs(r);s=now_(q,t);l=frac(q[0],'And');u=ease((t-l+.1)/.6);scene(c,'daystreet',-200,-120,1.2);crowd_(c,t,'nervous') if 0 else None;dim(c,.1)
    screen(c,t,840,110,960,s,mood='serious',pose='open' if tkof(s,ST,t) and s is q[1] else 'rest');c.save();c.rectangle(0,0,800,1080);c.clip();benst(c,400,940-140*u,1.2+.35*u if 0 else 1.25,t,mood='nervous',face=1);c.restore()
    label(c,'your legs',420,870,72,pop(t,frac(q[0],'legs')) if s is q[0] else 0,RD);T(c,'?',705,260,190*max(.01,pop(t,s['t0']+.3)),RD) if s is q[1] else None
def tell(c,r,t):
    q=segs(r);s=q[0];z=1.12;p=frac(s,'And');u=ease((t-p+.1)/.5);scene(c,'daystreet',-300,-120,1.35);dim(c,.18);benst(c,960,960,1.45,t,mood='sad' if not tkof(s,BE,t) else 'nervous',talk=tkof(s,BE,t),pose='lap')
    for w,k,x,y,fn in(('a shirt','shirt',330,240,shirt_),('a tie','tie',330,600,tie_),('a jacket','jacket',1590,240,jacket_)):
        g=pop(t,frac(s,k))
        if g>0: c.save();c.translate(x,y);c.scale(g,g);ell(c,0,0,140,140,'#fffdf7');fn(c,0,0,1.0);c.restore();label(c,w,x,y+185,62,g)
    g=pop(t,frac(s,'pyjamas'))
    if g>0: c.save();c.translate(1590,600);c.scale(g,g);ell(c,0,0,140,140,'#fffdf7');trousers(c,0,-112,.55,'#ffcf3f',0,1);c.restore();label(c,'pyjamas',1590,785,62,g)
def quiet(c,r,t):
    q=segs(r);s=now_(q,t);la=t-r['a'];n=q[1]['t0']-.35
    if t<n: world(c,960,560,1.05+.03*la,lambda:(field_(c,'daystreet'),crowd_(c,0,'wow'),person(c,KA,680,930,1.05,face=1,mood='nervous',t=0),person(c,NI,1240,930,1.05,face=-1,mood='nervous',t=0),person(c,SK,470,970,1.1,face=1,mood='nervous',t=0),benst(c,960,965,1.25,0,mood='nervous')));label(c,'very quiet',960,80,72,pop(t,frac(q[0],'quiet')),NV)
    else: scene(c,'daystreet',-300,-150,1.4);dim(c,.3);screen(c,t,310,70,1300,s,mood='serious',pose='rest',z=1.12);c.save();c.translate(1440,300);k=pop(t,frac(s,'around'));c.scale(max(.01,k),max(.01,k));[(c.new_path(),c.arc(0,40,70,.3,1.6*PI),col(c,h,1),c.set_line_width(w_),c.stroke()) for h,w_ in(('#ffffff',34),(OR,20))];poly(c,[(-4,-64),(-4,6),(48,-34)],OR);c.restore()
def back_(c,x,y,s,t):
    """Ben from behind: the end of the jacket, the pyjamas with the moon of Sleep Well"""
    c.save();c.translate(x,y);c.scale(s,s);cl='#ffcf3f'
    for sg in(-1,1): poly(c,[(sg*4,60),(sg*150,20),(sg*140,560),(sg*24,560)],shade(cl,.96 if sg<0 else 1));rr(c,sg*82-70,540,140,60,28,'#d9604a')
    poly(c,[(-150,10),(150,10),(150,170),(0,240),(-150,170)],cl);line(c,[(0,130),(0,240)],shade(cl,.75),7)
    for i in range(14): sg=-1 if i%2 else 1;q_=i//2;duck(c,sg*(62+(q_%2)*42),200+q_*54,1.9,sg)
    rr(c,-104,62,208,92,22,'#23386b');ell(c,-66,108,26,26,'#fff6d0');ell(c,-54,102,21,21,'#23386b');T(c,'Sleep Well',26,120,30,'#fff6d0')
    c.new_path();c.move_to(-190,-420);c.line_to(190,-420);c.line_to(176,20);c.curve_to(80,44,-80,44,-176,20);c.close_path();col(c,'#262d3d');c.fill();line(c,[(0,-120),(0,34)],'#171c28',6);[line(c,[(sg*210,-420),(sg*214,-60)],'#1d2330',96) or ell(c,sg*216,0,46,46,K[BE][0]) for sg in(-1,1)];c.restore()
def turn(c,r,t):
    q=segs(r);s=now_(q,t);a=r['a']+.35;u=min(1,max(0,(t-a)/.9));z=1.35
    scene(c,'daystreet',-300,-250,1.4);dim(c,.12);k=math.cos(u*PI) if u<1 else -1;c.save();c.translate(960,0);c.scale(max(.06,abs(k)),1);c.translate(-960,0)
    if k>0: benst(c,960,1000,1.6,t,mood='nervous')
    else: back_(c,960,410,1.05,t)
    c.restore();g=pop(t,q[0]['t0']-.2)
    if g>0: head_(c,ST,330,300,190*g,t,'wow' if not tkof(s,ST,t) else 'happy','#cfd8f0',tkof(s,ST,t))
    label(c,'our ducks!',400,620,90,pop(t,frac(q[0],'our')))
    if t>q[1]['t0']-.2: head_(c,BE,1590,300,190*pop(t,q[1]['t0']-.2),t,'wow' if not tkof(s,BE,t) else 'nervous','#ffe9b0',tkof(s,BE,t))
def sleepx(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.2;u=ease((t-q[0]['t0']+.3)/1.0);bg.grad(c,0,0,W,H,'#cfd8f0','#aebbe0');z=1.0-.47*u
    c.save();stone_(c,W,H,t,s,z=z,mood='laugh' if not tkof(s,ST,t) else 'happy',pose='open' if t<n else 'rest');c.restore()
    k=.99
    for w,sub,x,y,x1,y1 in(('the moon','moon',300,120,700,150),('the beds','beds',560,570,400,690),('the pyjamas','the pyjamas',1420,540,1690,400)):
        a=frac(q[1],sub if sub!='the pyjamas' else 'the pyjamas');label(c,w,x,y,72,pop(t,a) if t>n else 0);arrow(c,*{'the moon':(500,125),'the beds':(480,625),'the pyjamas':(1560,480)}[w],x1,y1,OR,13,(t-a-.15)/.3)
def job(c,r,t):
    q=segs(r);s=now_(q,t);h=q[1]['t0']-.2
    if t<h: scene(c,'daystreet',-200,-120,1.2);dim(c,.1);screen(c,t,840,110,960,s,mood='laugh' if not tkof(s,ST,t) else 'happy',pose='open',z=.8);c.save();c.rectangle(0,0,800,1080);c.clip();benst(c,400,940,1.25,t,mood='wow' if t<frac(s,'The job') else 'laugh',face=1);c.restore();label(c,'The job is yours!',420,75,62,pop(t,frac(s,'The job')),GN)
    else: world(c,960,560,1.08,lambda:(field_(c,'daystreet'),[person(c,w,x,(900 if z<.95 else 940)-abs(math.sin(t*7+x))*16,z,face=1 if x<900 else -1,mood='laugh',pose='up',t=t+x) for w,x,z in CR if w in K],person(c,KA,690,940,1.1,face=1,mood='laugh',pose='up',t=t),person(c,NI,1240,940,1.15,face=-1,mood='laugh',pose='up',t=t),benst(c,960,965-abs(math.sin(t*7))*14,1.25,t,mood='laugh')));confetti(c,t,h-.5);label(c,'Hooray!',960,82,96,pop(t,q[1]['t0']-.1))
def where(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.15;world(c,900,560,1.12,lambda:(field_(c,'daystreet'),person(c,SK,960 if t<n else 860,975,1.4,face=0 if t<n else -1,mood='happy' if t<n else 'wow',pose='open',talk=tkof(s,A,t),t=t),person(c,NI,400,975,1.35,face=1,mood='laugh' if not tkof(s,NI,t) else 'happy',talk=tkof(s,NI,t),t=t)))
    g=pop(t,frac(q[1],'cat')-.15) if t>n else 0
    if g>0: [ell(c,x,y,w_*g,w_*g,'#ffffff') for x,y,w_ in((1090,500,16),(1150,440,28))];c.save();c.translate(1510,370);c.scale(g,g);ell(c,0,0,340,290,'#ffffff');c.save();c.new_path();c.save();c.scale(328,278);c.arc(0,0,1,0,2*PI);c.restore();c.clip();bg.grad(c,-340,-300,680,600,'#f4e3c8','#e0bd8c');rr(c,-340,130,680,200,0,'#b98a5c');rr(c,-230,120,460,70,30,'#22262f');rr(c,-250,150,300,56,26,'#2f3542');home.cat(c,0,140,1.25,1,t,'sleep');T(c,'z',190,-60-10*math.sin(t*2),70,NV);T(c,'z',235,-120-10*math.sin(t*2+1),50,NV);c.restore();c.restore()
# ---- monday ----
def monday(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.15;la=t-r['a']
    if t<n: world(c,960,560,1.05,lambda:(field_(c,'daystreet'),person(c,BT,500+la*85,960,1.3,face=1,mood='happy',walk=1,t=t)));label(c,'Monday',1400,180,120,pop(t,frac(q[0],'Monday')),NV);label(c,'first day at work',1400,340,70,pop(t,frac(q[0],'first')));return
    scene(c,'daystreet',-300,-150,1.35);dim(c,.12);person(c,BT,960,960,1.5,mood='happy',t=t)
    for w,k,x,y,x1,y1 in(('a white shirt','white',360,250,905,470),('a blue tie','blue',1560,310,985,520),('a black jacket','black jacket',350,520,840,590),('black trousers','black trousers',1560,680,1010,780)):
        a=frac(q[1],k);g=pop(t,a);label(c,w,x,y,70,g);arrow(c,x+(280 if x<900 else -290),y,x1,y1,YE,12,(t-a-.2)/.3)
    check(c,1500,150,80,pop(t,frac(q[1],'Everything')))
PJ=(('Pj1',210,.98),('Pj2',470,1.0),('Pj5',1440,1.0),('Pj4',1700,.98),('Pj3',690,.9),('Pj6',1230,.9))
def officex(c,r,t):
    q=segs(r);s=now_(q,t);a=q[0]['t1']-.3;op=ease((t-a)/1.0);z=1.0+.10*ease((t-a-.6)/2)
    def fn():
        if op>0: field_(c,'office');[person(c,w,x,900 if z_<.95 else 950,z_*1.12,face=1 if x<900 else -1,mood='laugh' if t>q[1]['t0']-.3 else 'happy',pose='wave' if i%2 else 'rest',t=t+i) for i,(w,x,z_) in enumerate(PJ)]
        for sg in(-1,1): x=960+sg*(480)+sg*980*op-480;rr(c,x,0,960,1080,0,'#d3dcf3' if 0 else '#5a6ea8');rr(c,x+50,60,860,900,14,'#6b80bd');rr(c,x+(880 if sg<0 else 40),480,40,170,16,'#f2c230')
        if op<.95: c.save();c.translate(-0,0);swlogo(c,960,88-420*op,.72);person(c,BT,960,1010+500*op,1.35,mood='happy',t=t);c.restore()
    world(c,960,540,z,fn)
def office2(c,r,t):
    q=segs(r);s=now_(q,t);n=q[1]['t0']-.3
    if t<n: world(c,960,560,1.06,lambda:(field_(c,'office'),[person(c,w,x,900 if z_<.95 else 940,z_*1.05,face=1 if x<900 else -1,mood='happy',t=t+i) for i,(w,x,z_) in enumerate(PJ)],person(c,'StoneP',780,985,1.38,face=1,mood='happy',talk=tkof(s,ST,t),pose='open',t=t),person(c,BT,1180,985,1.32,face=-1,mood='wow',t=t)));c.save();g=pop(t,frac(s,'ducks'));c.translate(1500,240);c.scale(4*max(.01,g),4*max(.01,g));duck(c,0,0,1,-1,'#ffcf3f') if g>0 else None;c.restore();T(c,'?',1650,300,150*max(.01,g),OR)
    else: scene(c,'office',-300,-200,1.4);dim(c,.2);person(c,BT,960,1420,2.1,mood='wow' if not tkof(s,BE,t) else 'sad',pose='up',talk=tkof(s,BE,t),legs=False,t=t);label(c,'Oh no!',1560,260,130,pop(t,s['t0']),RD)
def endx(c,r,t):
    q=segs(r);s=now_(q,t);n=frac(q[1],'Start')-.2;scene(c,'daystreet',-200,-100,1.2);dim(c,.12);person(c,A,420,1010,1.3,face=1,mood='happy',pose='open',t=t)
    if t<q[1]['t0']-.2:
        g=pop(t,r['a']+.3);card_(c,1220,420,1180,420,g,lambda:(T(c,"What are you wearing today?",0,-70,70,NV),T(c,"I'm wearing ...",0,50,92,OR),T(c,'Write it in the comments!',0,150,50,GN)))
    else:
        g=pop(t,q[1]['t0']-.1);card_(c,1220,420,1180,470,g,lambda:(rr(c,-300,-200,600,84,42,YE),T(c,'FREE A1 COURSE',0,-140,50,NV),T(c,'Start with Lesson 1',0,0,96,OR),T(c,"Armin's A1 English Course",0,95,56,NV),T(c,'step by step, from zero',0,170,46,GN)))
INS.update(open=openx,top=topx,down=downx,ask=ask,lcard=lcard,kate=kate,plan=plan,nina=nina,call=callx,ready=callx,cat=catx,okay=okay,photo=photo,roll=rollx,tea=tea,wash=wash,bell=bell,skirt=skirtx,under=under,leg=leg,toast=toastx,alarm=alarm,standup=standup,street=street,behind=behind,computer=computer,see=see,tell=tell,quiet=quiet,turn=turn,sleep=sleepx,job=job,where=where,monday=monday,office=officex,office2=office2,end=endx)
# ---- lesson ----
PICS=dict(shirt=lambda c:shirt_(c,0,0,1.25),tie=lambda c:tie_(c,0,0,1.2),jacket=lambda c:jacket_(c,0,0,1.2),trousers=lambda c:trousers(c,0,-125,.62),pyjamas=lambda c:trousers(c,0,-125,.62,'#ffcf3f',0,1),skirt=lambda c:skirt_(c,0,0,1.15))
def itemcard(c,x,y,w,h,n,txt_,g,fc=OR,z=64): card_(c,x,y,w,h,g,lambda:(c.save(),c.translate(0,-60),PICS[n](c),c.restore(),T(c,txt_,0,h/2-34,z,fc)))
def teachx(c,b,r,t,q,la,ar):
    if b=='teach1':
        stopbar(c,la);s=q[0];ar(-300+760*ease(la/.45),'up' if la<1.2 else 'open','happy',1,1.3);card_(c,1330,470,960,560,pop(t,frac(s,'What')),lambda:(T(c,'What is Ben',0,-130,96,NV),T(c,'wearing?',0,0,130,GN),T(c,'He is wearing ...',0,170,80,OR)));return
    if b=='teach1a':
        d=q[1]['t0']-.3
        if t<d:
            head(c,'One thing:  a');[itemcard(c,560+i*800,500,720,600,n,w,pop(t,frac(q[0],k)),z=76) for i,(n,w,k) in enumerate((('shirt','a shirt','a shirt'),('tie','a tie','a tie')))]
        else:
            head(c,'Two legs:  no "a"!');[itemcard(c,560+i*800,500,720,600,n,w,pop(t,frac(q[1],k)),GN,76) for i,(n,w,k) in enumerate((('trousers','trousers','wearing trousers'),('pyjamas','pyjamas','wearing pyjamas')))];k=frac(q[1],'No');[(T(c,'a',300+i*800,330,130*pop(t,k),NV),cross(c,300+i*800,296,46,pop(t,k+.25))) for i in(0,1)] if t>k else None
        g=T(c,'He is wearing ...',960,930,72,NV) if 1 else None;return
    s=now_(q,t);AR=SK
    if b=='teach2':
        stopbar(c,la);person(c,SK,-300+760*ease(la/.45),985,1.25,face=1,mood='happy',pose='up' if la<1.2 else 'open',talk=tkof(s,A,t),t=t);card_(c,1330,250,960,200,pop(t,frac(s,'What are')),lambda:T(c,'What are you wearing?',0,26,76,NV));k=frac(s,"I'm");card_(c,1330,600,960,460,pop(t,k),lambda:(T(c,"I'm wearing",0,-140,92,GN),c.save(),c.translate(-200,40),c.scale(.85,.85),shirt_(c,0,0,1.2,'#f2b632'),c.restore(),c.save(),c.translate(200,40),c.scale(.85,.85),skirt_(c,0,0,1.1),c.restore(),T(c,'a hoodie',-200,205,58,OR),T(c,'a skirt',200,205,58,OR)));return
    w0=q[0]['t1'];w1=q[1]['t0'];on=t<w0;person(c,SK,330,985,1.25,face=1,mood='laugh' if t>w1-.1 and not tkof(s,A,t) else 'happy',pose='open' if tkof(s,A,t) else 'rest',talk=tkof(s,A,t),t=t);panel(c,620,130,1180,240);T(c,'What are you wearing?',1210,280,88,NV);g=pop(t,w0-.6)
    if g>0: card_(c,1210,590,1180,330,g,lambda:(T(c,'YOU',0,-90,46,OR),T(c,"I'm wearing ...",0,20,100,GN),T(c,'a T-shirt?  a dress?  jeans?',0,115,56,NV)))
    if w0<t<w1: bar(c,880,810,660,(t-w0)/(w1-w0))
def sumx(c,b,r,t,q,la,ar):
    head(c,'Today you learned');s=q[-1]
    if b=='sum1': [itemcard(c,330+i*630,480,590,560,n,'a '+n,pop(t,frac(s,'a '+n)),z=76) for i,n in enumerate(('shirt','tie','jacket'))];T(c,'He is wearing ...',960,900,84,GN)
    elif b=='sum2': [itemcard(c,560+i*800,480,720,560,n,n,pop(t,frac(s,'wearing '+n)),z=76) for i,n in enumerate(('trousers','pyjamas'))];T(c,'He is wearing ...',960,900,84,GN);k=frac(s,'No a');T(c,'no "a"',1720 if 0 else 960,980,60*max(.01,pop(t,k)),RD)
    else: person(c,SK,380,985,1.25,face=1,mood='happy',pose='open',t=t);card_(c,1250,370,1080,250,pop(t,s['t0']),lambda:T(c,'What are you wearing?',0,28,84,NV));card_(c,1250,690,1080,250,pop(t,frac(s,"I'm")),lambda:T(c,"I'm wearing a skirt!",0,28,84,GN))
LES.update(teach1=teachx,teach1a=teachx,teach2=teachx,teach2a=teachx,sum1=sumx,sum2=sumx,sum3=sumx)
def pc_(n,s=.95): return lambda c,t:(c.save(),c.translate(0,10),c.scale(s,s),PICS[n](c),c.restore())
SAY.update(say1=('He is wearing a blue tie.',pc_('tie')),say2=('Where are your trousers?',lambda c,t:(c.save(),c.translate(-60,0),c.scale(.95,.95),PICS['trousers'](c),c.restore(),T(c,'?',150,50,170,OR))),say3=('What are you wearing?',lambda c,t:(c.save(),c.scale(.7,.7),[(c.save(),c.translate(x,0),PICS[n](c),c.restore()) for n,x in(('shirt',-330),('jacket',0),('skirt',330))],c.restore())),say4=("I'm wearing a white shirt.",pc_('shirt',.9)))
TALK.update(talk1=("What's your name?",['My name is ________.'],None),talk2=('What are you wearing today?',["I'm wearing ________."],None),talk3=('The job is yours!',None,lambda c,t:(card_(c,0,20,900,400,1,lambda:(swlogo(c,0,-60,1.0),T(c,'Welcome!',0,140,100,OR))),)))
_l0=kit.lesson
def lesson2(c,b,r,t,talk,spk):
    if b[:4]=='talk': OPT['armin']='ArminTie'
    else: OPT['armin']=A
    if b[:3]=='say' and b!='say0':
        kit.head=lambda c,s,cl=NV:_h(c,s.replace('/ 5','/ 4'),cl);_l0(c,b,r,t,talk,spk);kit.head=_h
    else: _l0(c,b,r,t,talk,spk)
_h=kit.head;kit.lesson=lesson2
rig.K['ArminTie']=K[A][:3]+('#262d3d','blazer','#34507a',1.0,'uTie');rig.K['ArminTie']=(K[A][0],K[A][1],K[A][2],'#262d3d','blazer','#34507a',1.0,'uTie')
Q.update({'quiz1':('What is Ben wearing under the table?',['black trousers','pyjamas','a skirt'],1,'ben'),'quiz2':("What's the right sentence?",['He wearing a tie.','He is wear a tie.','He is wearing a tie.'],2,'tie'),'quiz3':("Where are Ben's trousers?",['in the washing machine','under the bed','in the office'],0,'wash'),'quiz4':('Armin is wearing a hoodie, and ...?',['a tie','a skirt','a jacket'],1,'arm'),'quiz5':('What does Sleep Well make?',['computers','toast','pyjamas'],2,'sw')})
def qpic(c,p,t,mood,dn):
    if p=='ben':
        chairback(c,480,895,.88,t);person(c,BE,480,880,.95,sit=True,mood=mood,t=t);rr(c,190,695,580,28,8,'#a9714b')
        if not dn: rr(c,215,723,530,180,0,'#7d4f33');T(c,'?',480,860,140,YE)
    elif p=='tie': person(c,BE,480,1230,1.5,mood=mood,t=t,legs=False)
    elif p=='wash': washer(c,480,850,1.2,op=0);(c.save(),c.translate(480,660),c.rotate(t*3),trousers(c,0,-62,.29),c.restore()) if dn else T(c,'?',480,725,150,YE)
    elif p=='arm':
        person(c,SK,480,885,.92,mood=mood,t=t)
        if not dn: rr(c,320,650,320,248,30,NV);T(c,'?',480,825,150,YE)
    elif p=='sw': swlogo(c,480,460,.8);[person(c,w,300+i*180,885,.62,mood=mood,t=t+i) for i,w in enumerate(('Pj2','StoneP','Pj1'))] if dn else T(c,'?',480,790,230,OR)
QPIC[0]=qpic
B.SH=SH
if __name__=='__main__': main(22)
