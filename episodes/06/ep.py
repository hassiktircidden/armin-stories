from kit import *
import kit
from things import *
import things
HA='Hanna';LI='Liam';DO='Dora'
NO='book phone desk key table clock photo computer box chair cup pen ring teeth cake'.split()
B.CW=set(NO)|{w+'s' for w in NO}|{'boxes'};DE='this that these those'.split();B.NW=set(DE)|{w.capitalize() for w in DE}|{'Thats','thats'}
OPT.update(armin='ArminT',caption_les=('teach1','teach2'))
GN,OR,NV,YE='#0a8577','#d9541e','#1d2b45','#ffd84d'
def folks(c,L,t,**kw):
    for p in L: k=dict(p);k.pop('n');w=k.pop('who');x,y,s=k.pop('x'),k.pop('y'),k.pop('s');k.update(kw);person(c,w,x,y,s,t=t,**k)
def mins(c,x,y,n,g=1,cl='#d6293a',s=1):
    """time left: small clock and a number of minutes"""
    if g<=0: return
    c.save();c.translate(x,y);c.scale(s*g,s*g);rr(c,-205,-66,420,142,66,'#10182c',.25);rr(c,-205,-72,420,142,66,cl);ell(c,-134,0,54,54,'#fffdf7');line(c,[(-134,0),(-134,-38)],NV,8);line(c,[(-134,0),(-108,16)],NV,8);T(c,'%d min'%n,62,26,76,'#ffffff');c.restore()
def glowring(c,x,y,r,t,cl=YE):
    for i in range(10): a=i*PI/5+t*.5;line(c,[(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*r*1.22,y+math.sin(a)*r*1.22)],cl,9,.9)
def heart(c,x,y,z,a=1):
    if z<=0: return
    c.save();c.translate(x,y);c.scale(z,z);c.new_path();c.move_to(0,46);c.curve_to(-90,-20,-46,-80,0,-34);c.curve_to(46,-80,90,-20,0,46);c.close_path();col(c,'#e0486a',a);c.fill();c.restore()
def cross(c,x,y,r,g,cl='#d6293a'):
    if g>0: r*=g;line(c,[(x-r,y-r),(x+r,y+r)],'#ffffff',44);line(c,[(x+r,y-r),(x-r,y+r)],'#ffffff',44);line(c,[(x-r,y-r),(x+r,y+r)],cl,28);line(c,[(x+r,y-r),(x-r,y+r)],cl,28)
def arrow(c,x0,y0,x1,y1,cl=YE,w=16,g=1):
    if g<=0: return
    x1,y1=x0+(x1-x0)*min(1,g),y0+(y1-y0)*min(1,g);a=math.atan2(y1-y0,x1-x0);line(c,[(x0,y0),(x1,y1)],'#10182c',w+10,.35);line(c,[(x0,y0),(x1,y1)],cl,w);[line(c,[(x1,y1),(x1-math.cos(a+d)*w*2.6,y1-math.sin(a+d)*w*2.6)],cl,w) for d in(-.6,.6)]
TRIO=[P(LI,210,1000,1.03,1,who='LiamT'),P(HA,480,1005,1.03,1,who='HannaT'),P(A,790,1000,1.05,1,who='ArminT')]
SH.update(
 open=('station',[P(HA,560,985,1.05,1,who='HannaT'),P(A,930,985,1.07,0,who='ArminT'),P(LI,1300,985,1.05,-1,who='LiamT')],(930,570,1.12)),
 hall=('station',[P(HA,560,985,1.05,1,who='HannaT'),P(A,930,985,1.07,0,who='ArminT'),P(LI,1300,985,1.05,-1,who='LiamT')],(930,570,1.12)),
 sign=('lostfront',[P(LI,120,1000,.92,1,who='LiamT'),P(HA,320,1005,.92,1,who='HannaT'),P(A,520,1000,.94,1,who='ArminT')],(960,520,1.03)),
 desk=('lostoffice',TRIO+[P(DO,1340,1000,1.05,-1,mood='serious')],(970,560,1.05)),
 inside=('longroom',[P(HA,400,985,1.03,1,who='HannaT'),P(LI,710,985,1.03,1,who='LiamT'),P(A,1050,985,1.05,1,who='ArminT'),P(DO,1420,985,1.03,-1)],(930,560,1.08)),
 pair=('longroom',[P(HA,800,1000,1.1,1,who='HannaT'),P(LI,1120,1000,1.1,-1,who='LiamT')],(960,560,1.12)),
 alone=('lostoffice',[P(A,700,1000,1.08,1,who='ArminT',sit=True),P(DO,1130,1000,1.06,-1)],(930,580,1.2)),
 end=('platform',[P(A,560,1000,1.08,1,who='ArminT',sit=True,bandage=1),P(DO,960,1000,1.05,-1)],None))
# ---- the counter of the office ----
def counter(c,t=0,x=1010,w=960,y=700,teeth=True,phone_=True):
    rr(c,x+14,y+30,w,420,0,'#10182c',.25);rr(c,x,y,w,400,0,'#7a4f33');[rr(c,x+22+i*160,y+58,138,300,8,shade('#7a4f33',.86)) for i in range(w//160+1)];rr(c,x-26,y-26,w+60,44,12,'#c78f5b');rr(c,x-26,y-26,w+60,14,8,'#dcaa77')
    thing(c,'cup',x+92,y-88,.55,stuff=CUP)
    if teeth: thing(c,'box',x+560,y-112,.74,cl='#c9824a')
    thing(c,'computer',x+790,y-118,.85)
    if phone_: rr(c,x+190,y-46,80,18,8,'#10151f');rr(c,x+196,y-44,68,7,3,'#5fb5c9')
CUP=(('#2f6fc4',-36,-.28),('key',2,.10),('#d6293a',34,.26))
def behind(c,name='lostoffice',x=0,y=0,z=1.4,dim=.12): scene(c,name,x,y,z);rr(c,0,0,W,H,0,'#10182c',dim) if dim else None
def tabletop(c,y=760,h='#c78f5b'): rr(c,0,y,W,H-y,0,h);rr(c,0,y,W,16,0,shade(h,1.14));[rr(c,0,y+60+i*70,W,3,0,shade(h,.9)) for i in range(5)]
# ---- inserts ----
def noring(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'station',-700,-300,1.6);rr(c,0,0,W,H,0,'#fff3d6',.55);sk=K['LiamT'][0];sd=shade(sk,.84);c.save();c.translate(960,540);c.rotate(.02*math.sin(t*2));rr(c,-175,250,350,420,50,K['LiamT'][3]);rr(c,-160,215,320,64,24,shade(K['LiamT'][3],.8))
    for x,h_,a in((-135,300,-.16),(-46,365,-.04),(46,350,.05),(132,280,.17)): c.save();c.translate(x,-60);c.rotate(a);rr(c,-41,-h_,82,h_+90,41,sk);line(c,[(-24,-h_*.5),(24,-h_*.5)],sd,5);line(c,[(-20,-h_*.24),(20,-h_*.24)],sd,4,.7);c.restore()
    c.save();c.translate(150,120);c.rotate(.95);rr(c,-44,-250,88,290,44,sk);c.restore();rr(c,-178,-90,356,340,90,sk);curve(c,[(-110,60),(-60,20),(40,20),(120,-20)],sd,6);curve(c,[(-100,120),(-40,80),(30,90),(70,150)],sd,6)
    c.save();c.translate(46,-60);c.rotate(.05);k=.55+.45*math.sin(t*6);c.set_dash([18,14]);c.new_path();c.save();c.translate(0,-95);c.scale(1,.42);c.arc(0,0,62,0,2*PI);c.restore();col(c,'#d99a1a',k);c.set_line_width(14);c.stroke();c.set_dash([]);c.restore();c.restore()
    head_(c,'LiamT',1590,360,200,t,'nervous','#bfe0c8',tkof(cs,LI,t));head_(c,'HannaT',330,360,200,t,'wow' if t>q[-1]['t0']-.4 else 'serious','#f6dbe2',tkof(cs,HA,t));g=pop(t,at('ring is lost','lost'));label(c,'lost!',1590,650,96,g,'#d6293a')
    g=pop(t,at("My father's ring",'My father'));
    if g>0: head_(c,'HanF',330,690,92*g,t,'happy','#e6d6b8');label(c,'my father',330,830 if 0 else 560,1,0)
def lcard(c,r,t):
    la=lessoncard(c,r,t,6,'This, that,','these, those','this box, that box','these keys, those keys',bgc='#7d3344',ring='#9a4a5a',z1=130,z2=130,who='ArminT',pose='open')
    for k,(n,w,x,y) in enumerate((('box','This',1130,230),('phone','that',1760,250),('keys','these',1120,850),('clock','those',1790,840))):
        g=back((t-at('This, that, these',w)+.1)/.3)
        if g>0: ell(c,x,y,118*g,118*g,'#fffdf7');thing(c,n,x,y,.62*g,.06*math.sin(t*2+k))
def msg(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'station',-200,-120,1.25);rr(c,0,0,W,H,0,'#10182c',.38);person(c,'ArminT',430,1230,1.5,face=1,pose='open' if tkof(cs,A,t) else 'rest',mood='wow' if t>q[-1]['t0'] else 'serious',talk=tkof(cs,A,t),t=t);g=ease(la/.4)
    phone(c,1230,410+500*(1-g),.98,.02);rr(c,-264,-432,528,120,44,'#1f7f8c');rr(c,-264,-370,528,58,0,'#1f7f8c');head_(c,'Omar',-190,-372,44,t,'happy','#ffe9c2');T(c,'Omar',-120,-355,50,'#ffffff','l')
    m=[s for s in q if s['spk']==A];g1=pop(t,m[0]['t0']-.2);g2=pop(t,m[1]['t0']-.2)
    if g1>0:
        c.save();c.translate(-240,-290);c.scale(g1,g1);rr(c,0,0,440,250,26,'#ffffff');rr(c,16,16,408,218,16,'#3a4152');rr(c,40,120,360,110,30,'#5a4a44');rr(c,60,60,320,90,26,'#6b5a52');bluebox(c,220,196,.72);c.restore();bubble(c,-240,-20,['There is a blue','box in my taxi.'],False,g1,42)
    bubble(c,-240,140,['Now it is in the','Lost and Found','office.'],False,g2,42);c.restore()
def tour(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];bh=at('behind me','behind');behind(c,'lostoffice',-900,-260,1.5,.10);person(c,DO,960,1120,1.5,face=-1 if t<at('This is my computer','This') else 1,pose='rest' if t<bh-.6 else 'point',mood='serious',talk=tkof(cs,DO,t),t=t);tabletop(c,770);thing(c,'computer',420,610,1.35);thing(c,'cup',1490,640,1.15,stuff=CUP);rr(c,1050,826,150,30,12,'#10151f')
    a=at('This is my desk','my desk');label(c,'desk',960,890,1,0);g=pop(t,a)
    if g>0 and t<at('This is my computer','This')+.0: label(c,'desk',960,700,100,g,OR)
    label(c,'computer',420,330,92,pop(t,at('This is my computer','computer')));label(c,'cup',1700,560,92,pop(t,at('this is my cup','cup')));label(c,'pens',1500,300,84,pop(t,at('my pens','my pens')) if t<bh-.2 else 0)
    if t>bh-.2: arrow(c,1180,250,1420,140,YE,18,(t-bh+.2)/.4)
def farbox(c):
    """shelf at the far end of the long room with the wrong blue box on top"""
    bg.racks(c,872,190,330,560,2,4);bg.carton(c,966,330,74,52,'#2f6fc4')
def view(c,r,t):
    q=segs(r);la=t-r['a'];fz=at('And there, far','And there');u=ease((t-fz)/1.8);z=1.02+.02*la+1.35*u;cx,cy=clampc(960,540-200*u,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'longroom');farbox(c);c.restore()
    for k,(n,w,x,y,s) in enumerate((('books','books',330,640,1.05),('phone','phones',700,660,.8),('chair','chairs',1210,660,1.0),('clock','clocks',1590,620,1.0))):
        a=at('There are books',w);g=pop(t,a-.1)*(1-u)
        if g>0:
            c.save();c.translate(x,y);c.scale(g,g)
            if n=='phone': thing(c,n,-70,20,.8);thing(c,n,80,0,.8)
            elif n=='clock': thing(c,n,-70,30,.72);thing(c,n,90,-10,.72)
            elif n=='chair': thing(c,n,-90,10,.85);thing(c,n,90,0,.85)
            else: thing(c,n,0,0,1)
            c.restore();label(c,w,x,y-200,78,g)
    if u>.9: g=pop(t,at('is a blue box','blue')) ;X,Y=960+(966-cx)*z,540+(304-cy)*z;glowring(c,X,Y,120,t) if g>0 else None;label(c,'a blue box',X,Y-190,88,g,'#2f6fc4')
def clampc(cx,cy,z): return min(max(cx,960/z),1920-960/z),min(max(cy,540/z),1080-540/z)
def rule(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];behind(c,'lostoffice',-1100,-300,1.6,.2);person(c,DO,560,1180,1.62,face=1,pose='up' if t<at("don't touch","touch")+.6 else 'open',mood='serious',talk=tkof(cs,DO,t),t=t);tabletop(c,850)
    a=at("don't touch","don't");b=at('You speak','You');d=at('I bring it','I bring');g=pop(t,at('Rule number one','Rule'))
    if t<b-.1:
        c.save();c.translate(1370,400);c.scale(max(.01,g),max(.01,g));panel(c,-380,-330,760,640);T(c,'RULE 1',0,-215,96,NV)
        k=pop(t,a)
        c.save();c.translate(0,60);sk='#e8b48c';[rr(c,x,-110-h,40,150+h,20,sk) for x,h in((-88,20),(-42,46),(4,40),(50,10))];rr(c,-90,0,182,120,50,sk);c.save();c.translate(92,60);c.rotate(.7);rr(c,-22,-100,44,130,22,sk);c.restore();c.restore()
        if k>0: c.new_path();c.arc(0,40,190*k,0,2*PI);col(c,'#d6293a');c.set_line_width(26);c.stroke();line(c,[(-134*k,-94*k+40-0),(134*k,174*k)],'#d6293a',26)
        c.restore()
    else:
        for x,g,f in((1130,pop(t,b),0),(1620,pop(t,d),1)): card_(c,x,400,430,420,g,(lambda:(rr(c,-140,-110,280,170,50,'#2f9e63'),poly(c,[(-60,50),(-90,120),(0,56)],'#2f9e63'),[ell(c,k*70,-25,20,20,'#ffffff') for k in(-1,0,1)],T(c,'You speak',0,180,56,NV))) if not f else (lambda:(thing(c,'box',0,-40,.95),T(c,'I bring it',0,180,56,NV))))
        arrow(c,1350,400,1400,400,OR,16,(t-d)/.3)
def teethx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot']
    if b=='teeth2':
        behind(c,'lostoffice',-400,-300,1.6,.15);person(c,'LiamT',900,1935,3.0+.02*la,face=0,pose='rest',mood='laugh' if not tkof(cs,LI,t) else 'happy',talk=tkof(cs,LI,t),t=t);a=at('These are my teeth','These')
        g=pop(t,a)
        if g>0: arrow(c,1390,610,1010,512,YE,20,(t-a)/.3);label(c,'MY teeth!',1570,650,100,g,OR)
        head_(c,DO,1640,250,150,t,'wow' if t<a+.6 else 'happy','#e6d6b8');return
    behind(c,'lostoffice',-500,-200,1.45,.12);ask=t>at('What are these','What')-.2
    person(c,'HannaT',360,1130,1.4,face=1,mood='wow',pose='open' if tkof(cs,HA,t) else 'rest',talk=tkof(cs,HA,t),t=t);person(c,'LiamT',90,1150,1.36,face=1,mood='wow',t=t);person(c,DO,1590,1130,1.45,face=-1,mood='serious',pose='open' if tkof(cs,DO,t) else 'rest',talk=tkof(cs,DO,t),t=t);tabletop(c,800);u=ease((la-.5)/.6);rise=ease((la-1.0)/.8)
    if rise<=0 or 1:
        op=u>.1;d=300*.16
        if op:
            c.save();c.rectangle(500,0,900,752-300-d*.5+70);c.clip();thing(c,'teeth',960,540-190*rise+4*math.sin(t*3),1.55*(.6+.4*rise),.05*math.sin(t*2),o=max(0,math.sin(t*13))*.9*rise if not tkof(cs,DO,t) else .35);c.restore()
        bg.carton(c,960,860,470,300,'#c9824a',open_=op)
    label(c,'teeth',960,140,100,pop(t,at('These are teeth','teeth')))
def ladder(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];up=min(1,max(0,(la-.4)/(q[-2]['t0']-r['a']-.6)));y=1010-300*up;pan=ease((la-1.2)/3)*0
    grad_=bg.grad;grad_(c,0,0,W,H,'#e4d3b0','#a8895e');bg.racks(c,-20,1960,-90,1010,5,23);rr(c,0,1004,W,80,0,'#7d583b')
    rr(c,900,142,470,202,0,'#455056');bg.carton(c,1130,344,330,165,'#2f6fc4');bg.lampglow(c,960,60,900,.3)
    for X in(1385,1585): line(c,[(X,1040),(X+20,60)],'#b98a56',22);line(c,[(X-4,1040),(X+16,60)],'#d9ae78',8)
    for k in range(11): yy=1000-k*90;line(c,[(1387+(1040-yy)*.02,yy),(1587+(1040-yy)*.02,yy)],'#b98a56',18)
    person(c,DO,1497+6*up,y+10,1.12,face=-1,pose='up' if 0<up<1 else 'point' if t<cs['t1'] else 'rest',mood='nervous' if up<1 else 'serious',talk=tkof(cs,DO,t),walk=.6 if 0<up<1 else 0,t=t*.55 if up<1 else t)
    head_(c,'ArminT',330,330,185,t,'laugh' if t>q[-1]['t0'] and not tkof(cs,A,t) else 'happy','#ffe9c2',tkof(cs,A,t));0
    a=q[-2]['t0'];b=at('Yes! That box','That box') if [s for s in S if 'Yes! That box' in s['text']] else q[-1]['t0']
    label(c,'this box?',1130,95,88,pop(t,a),GN);g=pop(t,b);label(c,'that box!',330,630,88,g,GN);arrow(c,540,300,930,270,YE,16,(t-b)/.4) if g>0 else None
def booksx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];behind(c,'lostoffice',-500,-200,1.45,.12);person(c,'LiamT',200,1130,1.4,face=1,mood='sad',t=t);person(c,'HannaT',480,1140,1.38,face=1,mood='sad',t=t);person(c,DO,1640,1130,1.45,face=-1,mood='happy' if tkof(cs,DO,t) else 'serious',pose='open' if tkof(cs,DO,t) else 'rest',talk=tkof(cs,DO,t),t=t);tabletop(c,800);u=ease((la-.3)/.5)
    if u>.1:
        for k,(x,cl,h) in enumerate(((900,'#c8553d',200),(975,'#e0a23c',170),(1050,'#4b9a78',215),(1125,'#d9d0ba',180),(1200,'#8a4f9e',195))): rr(c,x,560-h*u,64,h+60,6,cl);rr(c,x+10,582-h*u,44,14,3,'#ffffff',.7);rr(c,x+10,606-h*u,44,7,3,'#ffffff',.5)
    bg.carton(c,1085,880,560,330,'#2f6fc4',open_=u>.1);g=pop(t,at('there is no ring','no ring'))
    if t<at('These are books','These')-.1: label(c,'no ring!',1085,210,96,g,'#d6293a')
    label(c,'books',1085,210,100,pop(t,at('These are books','books')))
def shoes_(c,x,y,s=1):
    for dx in(-50,50): c.save();c.translate(x+dx*s,y);c.scale(s,s);ell(c,0,52,46,9,'#10182c',.15);rr(c,-36,-20,72,68,30,'#d6293a');ell(c,0,-14,26,14,'#8a1f2b');line(c,[(-32,6),(32,6)],'#a81f2d',10);ell(c,24,6,6,6,'#ffd84d');c.restore()
def quiet(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'longroom',-300-8*la,-160,1.3);rr(c,0,0,W,H,0,'#10182c',.22);a=at('That chair is','That');b=at('Those shoes','Those');p=at('They are people','They');mo='sad' if t<a else 'happy' if t>p-.2 else 'serious'
    person(c,DO,430,1180,1.62,face=1,mood=mo,pose='point' if a-.3<t<p-.3 else 'self' if t>=p-.3 else 'rest',talk=tkof(cs,DO,t),t=t)
    for x,g,n,w in((1030,pop(t,a),'chair','that chair'),(1560,pop(t,b),'shoes','those shoes')):
        def fn():
            thing(c,'chair',0,105,1.0) if n=='chair' else shoes_(c,0,70,1.5)
            k=pop(t,p+(0 if n=='chair' else .3))
            if k>0: head_(c,'OldM' if n=='chair' else 'GirlL',0,-190,105*k,t,'laugh','#e6d6b8')
            T(c,w,0,290,66,GN)
        card_(c,x,420,480,680,g,fn)
def rule2(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];come=at('Come in','Come');u=ease((t-come+.1)/.7);behind(c,'lostoffice',-860,-180,1.45,.05);person(c,DO,1080,1130,1.5,face=-1,pose='self' if t<come-.3 else 'open',mood='laugh' if t>come+.7 else 'happy',talk=tkof(cs,DO,t),t=t)
    rr(c,1330,800,700,300,0,'#7a4f33');rr(c,1310,776,700,44,12,'#c78f5b');rr(c,0,800,560,300,0,'#7a4f33');rr(c,-20,776,600,44,12,'#c78f5b')
    c.save();c.translate(1330,798);c.rotate(1.45*u);rr(c,-770,-22,770,44,12,'#dcaa77');c.restore()
    head_(c,'HannaT',330,330,170,t,'laugh' if u>0 else 'wow','#f6dbe2');head_(c,'LiamT',110,620,0.01,t);heart(c,560,190,1.1*pop(t,at("father's ring, there",'father')))
def boxes(c,r,t):
    b=r['shot'];q=segs(r);cs=now_(q,t);la=t-r['a']
    if b=='cups':
        behind(c,'longroom',-500-10*la,-300,1.5,.10);o=t>at('Hanna opens a box','opens');person(c,'HannaT',560,1160,1.55,face=1,pose='open' if o else 'rest',mood='happy' if t>q[-1]['t0'] else 'wow',talk=tkof(cs,HA,t),t=t);tabletop(c,850,'#a9825a')
        if o: u=ease((t-at('Hanna opens a box','opens'))/.5);[c.save() or c.translate(x,520-70*u) or c.scale(.85,.85) or c.rotate(rt) or cup_(c,cl) or c.restore() for x,cl,rt in((1130,'#d9604a',-.1),(1290,'#3f7fb8',.05),(1450,'#e0a23c',.12))]
        bg.carton(c,1290,910,620,330,'#c99a63',open_=o);label(c,'cups',1290,200,100,pop(t,at('These are cups','cups')))
        bg.carton(c,150,930,300,220,'#8fa39a');bg.carton(c,1800,930,260,300,'#b7746a')
    elif b=='pens':
        behind(c,'longroom',-300,-300,1.5,.10);person(c,'ArminT',1440,1160,1.55,face=-1,pose='open',mood='laugh',talk=tkof(cs,A,t),t=t);tabletop(c,850,'#a9825a');random.seed(4)
        for i in range(34): x=470+i*15;c.save();c.translate(x,600);c.rotate((random.random()-.5)*.7);k=random.choice(['#2f6fc4','#d6293a','#2f9e63','#1d2b45','#8a4f9e','#e0a23c']);rr(c,-9,-190-random.random()*60,18,260,7,k);c.restore()
        bg.carton(c,725,910,640,300,'#c99a63',open_=True,lab=True);label(c,'pens',725,200,100,pop(t,at('these are pens','pens')));g=pop(t,at('A thousand','A thousand'));label(c,'1,000!',1080,330,74,g,'#d6293a')
    else:
        behind(c,'longroom',-480,-260,1.5,.08);c.save();c.translate(1330,690);c.scale(1.5,1.35);thing(c,'table',0,0,1);c.restore();[thing(c,'photo',x,y,s,ro,a=a_,b=b_) for x,y,s,ro,a_,b_ in((1170,565,.62,-.04,'ParF','ParM'),(1340,560,.66,.02,'LiHus','LiSis'),(1510,566,.6,.05,'OldM','GirlL'))]
        person(c,'HannaT',700,1190,1.62,face=1,pose='point',mood='wow' if not tkof(cs,HA,t) else 'happy',talk=tkof(cs,HA,t),t=t);person(c,'ArminT',280,1200,1.6,face=1,mood='happy',pose='open' if tkof(cs,A,t) else 'rest',talk=tkof(cs,A,t),t=t);a=at('What are those','those');label(c,'table',1330,930 if 0 else 800,70,pop(t,at('on that table','table')));label(c,'photos',1340,330,96,pop(t,at('Those are photos','photos')))
def chairx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];behind(c,'longroom',-300,-330,1.4,.08);X,Y=960,985;end=q[-1]['t1'] if b=='chair' else 0;S_=1.45
    broke=b=='crash' or t>=end+1.05
    if not broke:
        u=ease((la-.2)/.9);fall=ease((t-end-.75)/.30);wob=math.sin(t*38)*.035 if t>end+.25 else 0;c.save();c.translate(X,Y);c.rotate(wob-.10*fall)
        c.save();c.translate(0,-300+0);c.restore();thing(c,'chair',0,-255,2.0);c.restore();sit=u>=1
        if fall<1:
            if not sit: person(c,'LiamT',X-560+560*u,Y+10,S_,face=1,walk=1,mood='happy',t=t)
            else: person(c,'LiamT',X,Y+4+190*fall,S_,face=0,sit=True,pose='open' if tkof(cs,LI,t) else 'wow' and 'rest',mood='wow' if t>end+.2 else 'laugh',talk=tkof(cs,LI,t),t=t)
        label(c,'chair',1330,430,96,pop(t,at('This is a good chair','chair')) if t<end+.6 else 0)
        if t>end+.35: k=pop(t,end+.35);label(c,'CRACK!',560,260,110,k,'#d6293a')
        return
    c.save();c.translate(1440,850);c.rotate(1.35);thing(c,'chair',0,0,1.25);c.restore();c.save();c.translate(440,850);c.rotate(-.5);[line(c,[(-100,k*38),(90,k*38-10)],'#8a5a3c',26) for k in(0,1)];rr(c,-60,-70,190,40,14,'#d9604a');c.restore()
    la=t-(end+1.05) if b=='chair' else la+.35
    if la<1: [ell(c,960+math.cos(k)*(260+la*160),960+math.sin(k)*40,(70-50*la),(46-34*la),'#e6d8bd',.7*(1-la)) for k in range(8)]
    person(c,'LiamT',960,1150,1.5,face=1,sit=True,legs=False,pose='open' if tkof(cs,LI,t) else 'rest',mood='wow' if b=='chair' else 'nervous',talk=tkof(cs,LI,t),t=t)
    if b=='chair': return label(c,'CRACK!',560,260,110,1,'#d6293a')
    head_(c,DO,1640,300,180,t,'serious' if t<q[-1]['t1'] else 'happy','#e6d6b8',tkof(cs,DO,t));g=pop(t,at('two chairs','two'))
    if g>0: label(c,'1',440,640,96,g);label(c,'2',1440,600,96,g)
def under(c,r,t):
    q=segs(r);la=t-r['a'];w=at("What's that, behind",'What');u=ease((t-w+.2)/1.2);z=1.0+.45*u;cx,cy=clampc(960+260*u,560+120*u,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);scene(c,'longroom',-300,-330,1.35);rr(c,250,300,1420,700,0,'#1d1a26',.62)
    bluebox(c,1420,962,.95);thing(c,'computer',1230,840,1.35);person(c,'HannaT',640,1330,1.55,face=1,legs=False,mood='happy' if t<w-.3 else 'wow',pose='rest',look=1,t=t)
    rr(c,170,200,1580,60,14,'#d9a06a');rr(c,190,256,1540,54,6,'#a9714b');[rr(c,x,300,64,720,8,'#8a5a3c') for x in(210,1650)];thing(c,'books',520,90,.9);thing(c,'cup',1350,95,.75,cl='#3f7fb8');bg.carton(c,930,204,240,150);c.restore()
    label(c,'under a table',560,180,80,pop(t,at('is under a table','under')) if t<w-.2 else 0,NV);label(c,'old computer',760,150,80,pop(t,at('the old computer','old')),NV)
    if t>w: g=pop(t,w+.2);T(c,'?',1330+90,430,190*max(.01,g),YE)
def found(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];behind(c,'longroom',-480,-280,1.5,.06);person(c,'LiamT',330,1160,1.45,face=1,mood='laugh',pose='up',t=t);person(c,'ArminT',1610,1150,1.45,face=-1,mood='laugh',pose='clap',t=t);y=1190;person(c,'HannaT',960,y,1.62,face=0,pose='rest' if 0 else 'hold0',mood='happy' if tkof(cs,HA,t) else 'laugh',talk=tkof(cs,HA,t),t=t)
    glowring(c,960,720,300,t);bluebox(c,960,800,1.25);[ell(c,960+sg*168,745,32,32,K['HannaT'][0]) for sg in(-1,1)];label(c,'this box!',960,170,100,pop(t,at('This is the box','This')),GN)
POSES['hold0']=((100,-262),(-100,-262))
def closed(c,r,t):
    q=segs(r);la=t-r['a'];behind(c,'longroom',-480,-280,1.5,.35);tabletop(c,800,'#a9825a');wob=.03*math.sin(t*26) if .5<la<1.3 or 2<la<2.6 else 0;c.save();c.translate(960,860);c.rotate(wob);bluebox(c,0,0,3.0);c.restore();label(c,'closed',430,250,104,pop(t,at('the box is closed','closed')),'#d6293a')
    g=pop(t,at('where is the key','where'))
    if g>0: c.new_path();c.arc(960,640,120*g+6*math.sin(t*6),0,2*PI);col(c,YE);c.set_line_width(16);c.stroke();ell(c,1510,280,170*g,170*g,'#fffdf7');c.save();c.translate(1510,280);c.scale(g,g);thing(c,'key',0,-10,.95);c.restore();T(c,'?',1700,480,170*g,YE)
def keyboard(c,x,y,w,h,seed=2,skip=None,st=82):
    rr(c,x-26,y-18,w+52,h+46,14,'#10182c',.28);rr(c,x-26,y-26,w+52,h+46,14,'#6b4a34');rr(c,x,y,w,h,6,'#a87f56');r=random.Random(seed)
    for j in range(int(h//118)):
        yy=y+22+j*118;rr(c,x+10,yy-6,w-20,9,3,'#7d583b')
        for i in range(int((w-40)//st)): X=x+44+i*st;key_(c,X,yy+26,r.uniform(.40,.50),PI/2+r.uniform(-.07,.07),r.choice(['#c9ced8','#d8b04a','#b98a56','#aab4c4','#e0c06a','#9aa4b4']));ell(c,X,yy,5,5,'#3a2a20')
def wallx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];n=at('So many keys','So') if [s for s in S if s['text'].startswith('So many')] else at('Oh no! So many','So');u=ease((t-n+.6)/1.2);z=1.45-.45*u;cx,cy=clampc(1200-240*u,430+110*u,z);bg.grad(c,0,0,W,H,'#d9c49c','#b89a6c');c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);keyboard(c,60,50,1800,960,st=78);c.restore()
    person(c,DO,430-520*u,1200,1.6,face=1,pose='point',mood='serious',talk=tkof(cs,DO,t),t=t);label(c,'those keys',1330,150,92,pop(t,at('Those are the lost keys','Those')) if t<n-.6 else 0,GN)
    if u>.5: [head_(c,h,x,840,120*max(.01,pop(t,n+.1+i*.12)),t,'wow',k) for i,(h,x,k) in enumerate((('HannaT',600,'#f6dbe2'),('ArminT',960,'#ffe9c2'),('LiamT',1320,'#bfe0c8')))]
def tryx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];bg.grad(c,0,0,W,H,'#d9c49c','#b89a6c');keyboard(c,60,30,1800,960);rr(c,0,0,W,H,0,'#10182c',.38);person(c,'LiamT',420,1210,1.62,face=1,mood='nervous',pose='rest',talk=tkof(cs,LI,t),t=t);tabletop(c,870,'#a9825a');bluebox(c,1330,930,2.35)
    L=[('This key','this key?',1),('That key','that key?',1),('These keys','these keys?',3)];ks=[at('This key? No',"This key"),at('That key? No','That key'),at('These keys? No','These keys')];i=max([k for k,a in enumerate(ks) if t>=a-.15] or [0]);a=ks[i];v=t-a;x=960+260*ease((v+.1)/.6)
    for j in range(L[i][2]): key_(c,x-120-j*26,728-j*58+(j and 6),1.25,(.03*math.sin(t*30) if v>.6 else 0)-.12*j,['#c9ced8','#d8b04a','#b98a56'][(i+j)%3])
    label(c,L[i][1],1330,180,96,pop(t,a),GN);no=a+.95;g=pop(t,no,.25);cross(c,1330,440,90,g)
def go(c,r,t):
    q=segs(r);la=t-r['a'];x=la*330;c.save();c.translate(-min(660,x*.55),-60);c.scale(1.35,1.35);field_(c,'station');c.restore();u=x*.75;[c.save() or c.rotate(0) or bag(c,X+u,1050,1.0,cl) or c.restore() for X,cl in((40,'#7a3f5a'),(760,'#3f5f8a'))];person(c,'HannaT',240+u,1050,1.3,face=1,walk=1.4,mood='nervous',t=t*1.5);person(c,'LiamT',600+u,1050,1.3,face=1,walk=1.4,mood='nervous',pose='hold0',t=t*1.5);bluebox(c,600+u+8,1050-300,.62);mins(c,1560,130,4,pop(t,r['a']+.3),s=.95)
def look(c,r,t):
    q=segs(r);la=t-r['a'];z=at('The computer, the phone','The computer');c1,c2,c3=at('The computer, the phone','computer'),at('The computer, the phone','phone'),at('The computer, the phone','cup');behind(c,'lostoffice',-900,-260,1.5,.16);px=250*ease((t-z+.3)/.6)-250*0;pan=-330*ease((t-c3+.5)/.7)
    c.save();c.translate(pan+120,0);person(c,'ArminT',180,1190,1.55,face=1,mood='sad' if t<c3 else 'serious',t=t);tabletop(c,770);rr(c,-600,770,600,400,0,'#c78f5b');rr(c,-600,770,600,16,0,shade('#c78f5b',1.14));rr(c,1920,770,600,400,0,'#c78f5b');rr(c,1920,770,600,16,0,shade('#c78f5b',1.14));thing(c,'computer',680,600,1.35);thing(c,'phone',1180,650,.95);thing(c,'cup',1640,640,1.15,stuff=CUP);[label(c,w,x,y,86,pop(t,a)) for w,x,y,a in(('computer',680,320,c1),('phone',1180,410,c2),('cup',1640,300 if 0 else 330,c3))];c.restore()
def cupx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];behind(c,'lostoffice',-900,-260,1.5,.2);person(c,'ArminT',330,1190,1.6,face=1,pose='point' if t<q[-1]['t1'] else 'rest',mood='wow' if not tkof(cs,A,t) else 'serious',talk=tkof(cs,A,t),t=t);person(c,DO,1600,1180,1.6,face=-1,mood='happy' if not tkof(cs,DO,t) else 'wow',pose='open' if tkof(cs,DO,t) else 'rest',talk=tkof(cs,DO,t),t=t);tabletop(c,820);z=1.75+.02*la;a=[s for s in q if 'Not those' in s['text']][0];th=frac(a,'That!') if 'That!' in a['text'] else a['t1']
    thing(c,'cup',960,630,z,stuff=CUP);p=at('These are my pens','These')
    if t>=p-.1 and t<a['t0']-.1: g=pop(t,p);label(c,'these pens',960,130,84,g,GN)
    if t>=th-.05: glowring(c,965,330,125,t);label(c,'that!',1230,170,110,pop(t,th),GN)
def keyx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];g0=at('And look','And look') if [s for s in S if s['text'].startswith('And look')] else q[-1]['t0'];gr=at('The key is on a gold ring','gold');u=ease((t-g0)/1.0);bg.grad(c,0,0,W,H,'#6a4a3a','#3a2a2c');bg.lampglow(c,960,480,900,.5);z=1+.22*u;c.save();c.translate(960,560);c.scale(z,z);c.translate(-960+60*u,-560);openhand(c,900,640,1.35,K[DO][0],K[DO][3]);key_(c,900,560,2.0,.08+.02*math.sin(t*2),'#cfd4dc','#f0b93a');c.restore()
    if t<g0: label(c,'key',1230,300,110,pop(t,at('This is a key','a key')))
    if t>gr-.1: glowring(c,960+(900-124-960+60)*z,560+(552-560)*z,150,t);label(c,'a gold ring',760,190,100,pop(t,gr),'#b87a10')
def bigring(c,x,y,s,t,tx='H + L'):
    c.save();c.translate(x,y);c.scale(s,s)
    c.save();c.scale(1,.62)
    for w,k,dy in((120,'#9a6c10',46),(120,'#e2a92c',0)): c.new_path();c.arc(0,dy,330,0,2*PI);col(c,k);c.set_line_width(w);c.stroke()
    c.new_path();c.arc(0,-16,372,PI*1.05,PI*1.95);col(c,'#ffe7a0');c.set_line_width(16);c.stroke();c.new_path();c.arc(0,30,292,PI*1.02,PI*1.98);col(c,'#8a5e0c');c.set_line_width(64);c.stroke();c.restore();T(c,tx,0,-126,78,'#ffe9b0');c.restore()
def letters(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];bg.grad(c,0,0,W,H,'#4a3a55','#241c33');bg.lampglow(c,960,480,900,.45);a=at("This isn't a key ring","This isn't");b=at("It's the wedding ring","It's the");n=q[0];e=[s for s in q if 'Hanna and Liam!' in s['text']][0]
    bigring(c,960,430,1.0,t,'H + L');hh=frac(e,'Hanna');ll=frac(e,'Liam')
    if t<a-.1: g=pop(t,hh);head_(c,'HannaT',330,430,175*g,t,'laugh','#f6dbe2') if g>0 else None;g=pop(t,ll);head_(c,'LiamT',1590,430,175*g,t,'laugh','#bfe0c8') if g>0 else None;T(c,'H',330,150,130,YE,a=ease((t-n['t0'])/.3));T(c,'L',1590,150,130,YE,a=ease((t-frac(n,'L'))/.3))
    else:
        head_(c,'ArminT',290,560,190,t,'wow','#ffe9c2',tkof(cs,A,t));g=pop(t,frac([s for s in q if 'a key ring' in s['text']][0],'a key ring'));label(c,'key ring',1540,300,86,g,'#7c869c')
        if t>b-.1: line(c,[(1340,300),(1740,300)],'#d6293a',14);label(c,'WEDDING RING',1450 if 0 else 960,140,110,pop(t,b),'#b87a10')
def run(c,r,t):
    q=segs(r);la=t-r['a'];o=(la*620)%1920;c.save();c.translate(-60,-130);c.scale(1.2,1.2);[(c.save(),c.translate(k*1920-o,0),field_(c,'station'),c.restore()) for k in(0,1)];c.restore();person(c,'ArminT',860,1080,1.5,face=1,walk=1.6,mood='nervous',pose='rest',t=t*1.7);[line(c,[(100+((i*337-la*2300)%700),380+i*80),(300+((i*337-la*2300)%700),380+i*80)],'#ffffff',8,.55) for i in range(6)]
    mins(c,330,120,2,pop(t,q[0]['t0']-.1),s=1.1);s_=[s for s in q if s['spk']=='Station']
    if s_ and t>s_[0]['t0']-.2: speaker(c,1560,200,t,s_[0]['t0']-.2)
def speaker(c,x,y,t,a):
    g=pop(t,a)
    if g<=0: return
    c.save();c.translate(x,y);c.scale(g,g);rr(c,-190,-110,380,220,40,'#1c2536');poly(c,[(-120,-34),(-70,-34),(0,-80),(0,80),(-70,34),(-120,34)],YE)
    for k in range(3): c.new_path();c.arc(10,0,46+k*34,-.7,.7);col(c,'#ffffff',.35+.65*max(0,math.sin(t*9-k)));c.set_line_width(11);c.stroke()
    c.restore()
def seat(c,x,who,mood,talk,t,pose='rest',**k): pass
def cabin(c,t,mv=0):
    """inside the train"""
    bg.grad(c,0,0,W,H,'#e9e4d8','#c9c2b2');rr(c,560,70,800,480,40,'#8b94a3');c.save();rr(c,580,90,760,440,28);c.clip();o=mv*t*300%1920;c.save();c.translate(100,-150);c.scale(.9,.9);[(c.save(),c.translate(k*1920-o,0),field_(c,'platform'),c.restore()) for k in((0,1) if mv else (0,))];c.restore();c.restore()
    for x in(0,1430): rr(c,x,280,490,900,70,'#2f5f7a');rr(c,x+30,310,430,600,50,'#3f7a98');rr(c,x+60,250,370,130,40,'#e8e2d4')
    rr(c,0,0,W,50,0,'#b5ad9c');line(c,[(0,60),(W,60)],'#8b94a3',10)
def cakep(c,x,y,s=1): c.save();c.translate(x,y);c.scale(s,s);poly(c,[(-96,0),(100,0),(100,-110),(-96,-70)],'#fff6ea');poly(c,[(-96,-28),(100,-44),(100,-66),(-96,-46)],'#f09aae');poly(c,[(-96,-70),(100,-110),(70,-134),(-70,-92)],'#fffdf8');ell(c,30,-124,18,16,'#f6b7c4');c.restore()
def cake(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];cabin(c,t);op=ease((t-at('The box is open','The box')+.1)/.6);li=at('Oh no! There','Oh no') if [s for s in S if s['text'].startswith('Oh no! There')] else q[1]['t0'];sad=t>li-.4;ck=at('There is only cake','cake')
    person(c,'LiamT',330,1160,1.45,face=1,mood='sad' if sad else 'laugh' if op>0 else 'happy',talk=tkof(cs,LI,t),t=t);person(c,'HannaT',1590,1160,1.45,face=-1,mood=('wow' if t<q[-1]['t0'] else 'laugh') if sad else 'laugh' if op>0 else 'happy',pose='open' if tkof(cs,HA,t) else 'rest',talk=tkof(cs,HA,t),t=t);rr(c,470,840,980,60,20,'#a9714b');rr(c,480,836,960,24,12,'#d9a06a')
    bluebox(c,960,842,1.75,op,(lambda:cakep(c,0,-20-110*ease((t-li+.8)/.5),.95)) if t>li-.95 else None)
    if op<=0: key_(c,820+90*ease((la-.6)/.8),692,1.1,0,'#cfd4dc','#f0b93a')
    k=at("your sister's son","your sister")if [s for s in S if "your sister's son" in s['text']] else 1e9
    if t<k-.1: label(c,'cake!',960,210,110,pop(t,ck))
    if t>k-.1: head_(c,'LiSon',960,300,150*pop(t,k),t,'laugh','#ffe9c2')
    if t<li: label(c,'open!',960,210,110,pop(t,at('The box is open','open')),'#2f9e63')
def doorx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];c.save();c.translate(-190,-190);c.scale(1.24,1.24);field_(c,'platform');w=[None]*5
    def two_(X,W_): rr(c,X,-470,W_,230,0,'#4a5a68');person(c,'LiamT',X+66,-60,.72,face=1,mood='wow',t=t,legs=False);person(c,'HannaT',X+176,-60,.70,face=-1,mood='wow',t=t,legs=False)
    w[2]=two_;bg.traincar(c,40,806,1780,1.06,win=w);c.restore();wn=at('But that window is open','that');kv=q[-1]['t0'];u=ease((t-r['a']-.1)/1.2)
    X=250+430*u;person(c,'ArminT',X,1130,1.35,face=1,walk=1 if u<1 else 0,pose='point' if t>kv-.3 else 'rest',mood='nervous',talk=tkof(cs,A,t),t=t);k=at('This is your key','This') if [s for s in S if 'This is your key' in s['text']] else kv
    if t>kv-.3: v=ease((t-k-.3)/.7);key_(c,X+240+90*v,1130-500-170*v,.62,-.5,'#cfd4dc','#f0b93a')
    label(c,'closed',1600,190,80,pop(t,at('The door is closed','closed')) if t<wn+.4 else 0,'#d6293a');label(c,'open',1290,230,80,pop(t,wn+.3),'#2f9e63');mins(c,230,120,1,1)
def windowx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];thr=at('This is a key ring','This is')
    def L():
        c.save();c.translate(-960+470,0);cabin(c,t);c.restore();rr(c,0,0,954,1080,0,'#10182c',.05);n=at("It's in your hand","It's") if [s for s in S if "It's in your hand" in s['text']] else 0;person(c,'LiamT',430,1230,1.65,face=1,mood='wow' if t>q[0]['t0']+1 else 'sad',pose='open',talk=tkof(cs,LI,t),t=t);h=1.65*1.05;key_(c,430+158*h+40,1230-352*h,1.2,-.1,'#cfd4dc','#f0b93a')
    def R_(): c.save();c.translate(700,-190);c.scale(1.24,1.24);field_(c,'platform');c.restore();person(c,'ArminT',1500,1170,1.5,face=-1,mood='happy' if t<q[-1]['t0'] else 'laugh',pose='point',talk=tkof(cs,A,t),t=t)
    half(c,0,954,L);half(c,966,954,R_);rr(c,954,0,12,1080,0,'#fffdf7');label(c,'this?',330,150,96,pop(t,at('This? This is','This?')),GN);b=at("That's your ring","That's");label(c,'THAT!',1450,150,100,pop(t,b),GN)
    if t>b-.1: glowring(c,430+158*1.7325-34,1230-350*1.7325,84,t)
def ringx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];cabin(c,t);f=q[-1]['t0'];mv=ease((t-f+.7)/.8);person(c,'LiamT',650,1200,1.6,face=1,pose='show',mood='laugh' if not tkof(cs,LI,t) else 'happy',talk=tkof(cs,LI,t),t=t);person(c,'HannaT',1270,1200,1.58,face=-1,pose='self',mood='happy' if t>f-.6 else 'laugh',talk=tkof(cs,HA,t),t=t);h=1.6*1.05;x,y=650+95*h,1200-400*h
    c.new_path();c.save();c.translate(x,y-34);c.scale(1,.7);c.arc(0,0,34,0,2*PI);c.restore();col(c,'#9a6c10');c.set_line_width(20);c.stroke_preserve();col(c,'#f0b93a');c.set_line_width(13);c.stroke();glowring(c,x,y-34,74,t)
    label(c,'our ring!',500,150,100,pop(t,at('This is our ring','our')),'#b87a10') if t<f-.5 else None
    if mv>0:
        c.save();c.translate(960,250);c.scale(max(.01,mv),max(.01,mv));ell(c,0,0,205,205,'#ffffff',.9);head_(c,'HanF',0,0,180,t,'happy','#e6d6b8');c.restore();heart(c,1200,150,.8*pop(t,f+.5));h=1.58*.98;[ell(c,1270-13+sg*25*h,1200-468*h+((t*46+sg*19)%64),8,12,'#8fc3e8',.95) for sg in(-1,1)]
def bye(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];field_(c,'platform');X=-300+(la**1.6)*70 if b=='bye' else 4000
    def two_(X_,W_): rr(c,X_,-470,W_,230,0,'#4a5a68');person(c,'LiamT',X_+66,-60,.72,face=-1,mood='laugh',pose='wave',t=t,legs=False);person(c,'HannaT',X_+176,-60,.70,face=-1,mood='laugh',t=t,legs=False)
    if X<2200: bg.traincar(c,X,806,1900,1.0,win=[None,two_,None,None,None]);[(rr(c,0,790,W,16,0,'#e8e0d2')) for _ in(0,)]
    bx=560
    if b=='bye': bag(c,bx,1000,1.05,'#7a3f5a');person(c,'ArminT',980,1010,1.2,face=1,pose='up',mood='laugh' if not tkof(cs,A,t) else 'happy',talk=tkof(cs,A,t),t=t);return
    if b=='fall':
        e=q[0]['t1'];ow=q[-1]['t0'];st=ease((t-e-.1)/.9);f=ease((t-e-.95)/.35);px=980-300*st;g=pop(t,at("But what's that",'that'))*(1-st)
        if f<1:
            c.save();bag(c,bx,1000,1.05,'#7a3f5a');c.translate(px,1010);c.rotate(-1.25*f);person(c,'ArminT',0,0,1.2,face=1,pose='up',mood='laugh' if f<=0 else 'wow',walk=1 if 0<st<1 else 0,t=t);c.restore()
            if g>0: glowring(c,bx,880,190,t);label(c,'?',bx,620,120,g)
        else:
            [ell(c,520+k*70,1010,46-(t-e-1.3)*30,30-(t-e-1.3)*20,'#e6dccb',.6) for k in range(8)] if t-e-1.3<1.2 else None;fallen(c,t,'nervous',tkof(cs,A,t));label(c,'my foot!',1080,480,96,pop(t,at('My foot','My')))
        return
    fallen(c,t,'wow' if tkof(cs,DO,t) else 'nervous',0);person(c,DO,1420,1010,1.2,face=-1,pose='point' if t>at("Don't touch that",'Don')-.2 else 'up',mood='serious',talk=tkof(cs,DO,t),t=t);label(c,'LOST',420,560,80,pop(t,at("It's lost","It's") if [s for s in S if "It's lost" in s['text']] else q[-1]['t0']),'#d6293a')
def fallen(c,t,mood,talk):
    """Armin on the ground beside the lost bag, one foot up"""
    c.save();c.translate(0,-95);c.save();c.translate(420,985);c.rotate(-1.5);bag(c,0,0,1.05,'#7a3f5a');c.restore();lc=K['ArminT'][5];ell(c,800,1012,260,16,'#10182c',.2);line(c,[(760,960),(900,930),(1010,990)],lc,52);rr(c,985,968,66,30,12,'#2c2a33');person(c,'ArminT',740,1262,1.2,face=1,legs=False,pose='open' if talk else 'rest',mood=mood,talk=talk,t=t);line(c,[(760,970),(880,850+6*math.sin(t*9)),(1000,900+6*math.sin(t*9))],lc,52);c.save();c.translate(1010,890+6*math.sin(t*9));c.rotate(-.9);rr(c,-10,-20,72,32,12,'#2c2a33');c.restore()
    for i in range(3): a=t*4+i*2.1;[line(c,[(1060+math.cos(a)*60-12*math.cos(d),830+math.sin(a)*20-12*math.sin(d)),(1060+math.cos(a)*60+12*math.cos(d),830+math.sin(a)*20+12*math.sin(d))],'#ffb52e',7) for d in(0,PI/3,2*PI/3)]
    c.restore()
INS.update(noring=noring,lcard=lcard,msg=msg,tour=tour,view=view,rule=rule,teeth=teethx,teeth2=teethx,ladder=ladder,books=booksx,quiet=quiet,rule2=rule2,cups=boxes,pens=boxes,photos=boxes,chair=chairx,crash=chairx,under=under,found=found,closed=closed,wall=wallx,go=go,look=look,cup=cupx,key=keyx,letters=letters,run=run,door=doorx,cake=cake,window=windowx,ring=ringx,bye=bye,fall=bye,bag=bye)
INS['try']=tryx
# ---- lesson ----
def zones(c,la):
    """here: a warm circle round Armin; there: a cool field far away"""
    ell(c,520,950,520,120,'#ffd84d',.55*ease(la/.4));rr(c,1230,150,600,640,50,'#2f6f9f',.20*ease(la/.4))
def teachx(c,b,r,t,q,la,ar):
    stopbar(c,la)
    if b in('teach1','teach2'):
        g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3)
        if b=='teach1':
            for w,x,s,a in(('here?',900,120,at('Is it here','here')),('there?',1500,86,at('is it there','there'))): label(c,w,x,430,s,pop(t,a),GN)
        else: k=pop(t,at('look at the wall','the wall'));[thing(c,'clock',1380+i*260,330,.7*k) for i in(0,1)] if k>0 else None;k=pop(t,at('Look at my hands','my hands'));[thing(c,'phone',850+i*190,560,.8*k) for i in(0,1)] if k>0 else None
        return
    zones(c,la);two=b=='teach2a';h,th=[s for s in q if s['text'].startswith('Here' if two else 'The box is here')][0],[s for s in q if s['text'].startswith('There' if two else 'The box is there')][0];far=t>th['t0']-.1
    ar(280,'point' if far else 'open',z=1.12);T(c,'HERE',640,240,70,'#8a6a1a');T(c,'THERE',1530,240,70,'#2f5f8a',a=1 if far else .35)
    if not two:
        a=frac(h,'here');w=frac(h,'this box');k=pop(t,a-.3);thing(c,'box',700,700,1.25*k) if k>0 else None;label(c,'this box',700,410,96,pop(t,w),GN)
        k=pop(t,frac(th,'there')-.3);(rr(c,1400,560,260,18,6,'#8a5a3c'),thing(c,'box',1530,486,.62)) if k>0 else None;arrow(c,900,660,1340,520,'#2f6f9f',14,(t-frac(th,'there'))/.5) if far else None;label(c,'that box',1530,370,96,pop(t,frac(th,'that box')),GN)
    else:
        g1,g2=frac(h,'this phone'),frac(h,'these phones');x1=560;n=2 if t>frac(h,'Two')-.1 else 1;[thing(c,'phone',700+(i-(n-1)/2)*200,700,1.0) for i in range(n)] if t>frac(h,'one phone')-.2 else None
        label(c,'this phone' if t<g2-.1 else 'these phones',700,420,88,pop(t,g2 if t>=g2-.1 else g1),GN);s1,s2=frac(th,'that clock'),frac(th,'those clocks');n=2 if t>frac(th,'Two')-.1 else 1
        if t>frac(th,'one clock')-.2: [thing(c,'clock',1530+(i-(n-1)/2)*220,570,.75) for i in range(n)];arrow(c,900,640,1290,590,'#2f6f9f',14,(t-frac(th,'one clock'))/.5)
        label(c,'that clock' if t<s2-.1 else 'those clocks',1530,370,88,pop(t,s2 if t>=s2-.1 else s1),GN)
def sumA(c,b,r,t,q,la,ar):
    head(c,'Today you learned')
    if b=='sum1':
        k=0
        for s in q[1:]:
            for w in re.findall(r'an? (\w+)',s['text'].replace('A ','a ')):
                a=frac(s,w);now=a-.05<t<a+.8;g=pop(t,a-.12);x,y=255+(k%4)*470,330+(k//4)*292;card_(c,x,y,430,268,g*(1.05 if now else 1),lambda:(thing(c,w,-105 if len(w)<7 else -125,0,.62 if len(w)<7 else .5),T(c,w,85 if len(w)<7 else 78,16,60 if len(w)<7 else 48,OR)));k+=1
        return
    H_=[s for s in q if s['text'].startswith('Here')][0];Z=[s for s in q if s['text'].startswith('There')][0]
    for x,s,w1,w2,cl,ti in((500,H_,'this key','these keys','#fff3c9','HERE'),(1420,Z,'that key','those keys','#dcebf6','THERE')):
        g=pop(t,s['t0']-.1)
        if g>0:
            panel(c,x-430,200,860,760,cl);T(c,ti,x,290,70,NV);sc=1 if ti=='HERE' else .62
            for j,(w,n) in enumerate(((w1,1),(w2,3))):
                a=frac(s,w);k=pop(t,a-.1);now=a-.05<t<a+1.1
                if k>0:
                    y=450+j*270;card_(c,x,y,780,240,k*(1.04 if now else 1),lambda:([key_(c,-250+(i-(n-1)/2)*20,(i-(n-1)/2)*56,.9*sc,0,['#d8b04a','#c9ced8','#b98a56'][i]) for i in range(n)],rich(c,w,140,28,72)))
    T(c,'1 = this, that     2, 3, 4 ... = these, those',960,1030,46,NV)
LES.update(teach1=teachx,teach1a=teachx,teach2=teachx,teach2a=teachx,sum1=sumA,sum2=sumA)
def pic(*L): return lambda c,t:[thing(c,n,(i-(len(L)-1)/2)*280+dx,0,s) for i,(n,s,dx) in enumerate(L)]
def trainpic(c,t): c.save();c.translate(-430,100);c.scale(.34,.34);bg.traincar(c,0,0,2500,1,n=7);c.restore()
SAY.update(say1=('This is my phone.',lambda c,t:(head_(c,'ArminT',-190,0,95,t,'happy','#ffe9c2'),thing(c,'phone',20,0,.85))),say2=("That's our train!",trainpic),say3=('These are my keys.',lambda c,t:(head_(c,'ArminT',-190,0,95,t,'happy','#ffe9c2'),thing(c,'keys',60,30,.95))),say4=('Are those your books?',lambda c,t:(thing(c,'books',-40,0,.95),T(c,'?',190,50,150,OR))),say5=("What's that, on the table?",lambda c,t:(thing(c,'table',0,20,.72),thing(c,'box',0,-68,.4),T(c,'?',230,40,150,OR))))
TALK.update(talk1=('How can I help you?',['My ________ is lost.'],None),talk2=('Is this your phone?',["Yes, that's my ________."],None),talk3=('What are these?',["They're ________."],None),talk4=("Nothing is lost now!",None,lambda c,t:card_(c,0,0,900,260,1,lambda:T(c,'Very good!',0,34,110,'#2f9e63'))))
_l0=kit.lesson
def lesson2(c,b,r,t,talk,spk):
    _l0(c,b,r,t,talk,spk);s=segs(r)[-1];la=t-r['a']
    if b=='talk1' and t<=s['t1']+.05: card_(c,1180,700,900,330,pop(t,s['t0']),lambda:([thing(c,n,x,0,.8) for n,x in(('phone',-290),('book',0),('key',300))]))
    if b=='talk2': g=pop(t,at('Is this your phone','this'));thing(c,'phone',470,720,.55*g) if g>0 else None;thing(c,'phone',1180,700,1.1*g) if g>0 and t<=s['t1']+.05 else None
    if b=='talk3': g=pop(t,at('And what are these','these'));thing(c,'keys',480,720,.6*g) if g>0 else None;thing(c,'keys',1180,700,1.3*g) if g>0 and t<=s['t1']+.05 else None
kit.lesson=lesson2
Q.update({'quiz1':('Near me: ___ book',['this','those','these'],0,'near'),'quiz2':('Far away: ___ clocks',['that','this','those'],2,'far'),'quiz3':('What ___ ?',['is these','are these','are this'],1,'teeth'),'quiz4':('In the office: where is the key?',['in the blue box','in the taxi',"in Dora's cup"],2,'key'),'quiz5':('What is in the small, blue box?',['a ring','cake','teeth'],1,'box')})
def qpic(c,p,t,mood,dn):
    if p=='near': person(c,'ArminT',360,1150,1.1,face=1,mood=mood,pose='show',t=t);thing(c,'book',620,690,.95)
    elif p=='far': person(c,'ArminT',330,1190,1.1,face=1,mood=mood,pose='point',t=t);[thing(c,'clock',590+i*120,420,.42) for i in(0,1)]
    elif p=='teeth': thing(c,'teeth',480,500,1.4,o=max(0,math.sin(t*8))*.6);T(c,'?',480,840,220,OR)
    elif p=='key':
        if dn: thing(c,'cup',480,650,1.5,stuff=CUP)
        else: key_(c,430,560,1.7,.2,'#cfd4dc');T(c,'?',480,850,190,OR)
    elif p=='box':
        bluebox(c,480,820,1.6,1 if dn else 0,(lambda:cakep(c,0,-130,.95)) if dn else None)
QPIC[0]=qpic
# ---- scenes with people ----
def pre(c,b,r,t,cs):
    if b in('open','hall'): bag(c,360,985,.95,'#7a3f5a');bag(c,1510,985,1.0,'#3f5f8a')
    if b=='alone': thing(c,'chair',700,820,1.45)
    if b=='end': ell(c,560,1006,280,16,'#10182c',.2);[line(c,[(q,820),(q,1000)],'#4a5160',14) for q in(340,780)];rr(c,300,690,520,28,8,'#8a5a3c');rr(c,300,640,520,28,8,'#8a5a3c');rr(c,290,800,540,34,10,'#a9714b')
def infront(c,b,r,t,cs):
    if b=='desk': counter(c,t,teeth=r['scene']==2)
    if b=='pair': bluebox(c,0,0,.01)
def mod(k,nm,b,r,t,cs,sp):
    tx=cs['text'] if cs else ''
    if b=='open' and nm in(HA,LI): k['mood']='laugh' if nm==HA else 'happy'
    if b=='hall': k['mood']='nervous' if nm!=A else ('wow' if 'We are at' in tx else 'happy')
    if b=='hall' and nm==LI and "isn't in my bag" in tx: k['pose']='shy';k['still']=1
    if b=='sign': k['mood']='happy';k['pose']='point' if nm==A else 'rest'
    if b=='desk':
        if nm==DO: k['mood']='serious' if r['scene']==2 or 'wrong' in tx else 'nervous' if "father's" in tx or 'dead' in tx else 'serious'
        if nm==A: k['pose']='point' if 'box, please' in tx and sp else 'rest';k['mood']='happy' if 'wrong' not in tx and 'father' not in tx else 'nervous'
        if nm==HA: k['mood']='sad' if r['scene']==3 else 'happy'
        if nm==LI: k['mood']='nervous'
        if nm==DO and sp and 'Here you are' in tx: k['pose']='open'
    if b=='inside': k['mood']='wow' if nm!=DO else 'happy';k['look']={HA:-1,LI:1}.get(nm,0)
    if b=='pair':
        k['mood']='nervous' if 'Five minutes' in tx or 'train to the sea' in tx else 'happy'
        if nm==LI and 'And you are my wife' not in tx and 'look at me' not in tx: k['mood']='nervous'
    if b=='alone':
        if nm==A: k['mood']='sad'
        if nm==DO: k['mood']='happy' if sp else 'nervous'
    if b=='end' and nm==A: k['mood']='nervous'
def over(c,b,r,t,cs):
    tx=cs['text'] if cs else ''
    if b=='open':
        a=at('Armin is at the train','with');X=lambda x:960+(x-930)*1.12
        label(c,'Armin',X(930),235,60,pop(t,at('Armin is at the train','Armin'))-.0 if t<at('Their train is','Their')-.2 else 0,NV);label(c,'Hanna',X(560),265,60,pop(t,at('Armin is at the train','Hanna')) if t<at('Their train is','Their')-.2 else 0,NV);label(c,'Liam',X(1300),205,60,pop(t,at('Armin is at the train','Liam')) if t<at('Their train is','Their')-.2 else 0,NV);mins(c,960,165,30,pop(t,at('Their train is','thirty')),s=1.25)
    if b=='hall' and 'A small, blue' in tx or b=='hall' and 'small box' in tx: g=pop(t,at('The ring is in a small box','small'));ell(c,1500,280,180*g,180*g,'#fffdf7') if g>0 else None;bluebox(c,1500,345,1.0*g) if g>0 else None
    if b=='desk' and 'twenty minutes' in tx: mins(c,1640,130,20,pop(t,frac(cs,'twenty')))
    if b=='desk' and tx.startswith('Yes') : 0
    if b=='desk' and r['scene']==3 and cs and cs['spk']==HA and 'dead' in tx: head_(c,'HanF',1650,240,170*max(.01,pop(t,cs['t0'])),t,'happy','#e6d6b8')
    if b=='inside': mins(c,1640,130,15,pop(t,r['a']+.8))
    if b=='pair' and cs and cs['spk']=='Station': speaker(c,360,200,t,r['a']+.2);mins(c,1600,140,5,pop(t,at('Five minutes, please','Five')))
    if b=='pair' and 'my wife' in tx: heart(c,960,200,1.4*pop(t,frac(cs,'my wife')))
    if b=='pair' and 'my husband' in tx: heart(c,960,200,1.2*pop(t,frac(cs,'my husband')))
    if b=='end':
        n=tt('Next lesson');g=back((t-n+.1)/.4)
        if g>0:
            nextcard(c,t,7,'Numbers from 1 to 100',g);L=[s for s in S if 'thirteen' in s['text']][0];M=[s for s in S if 'is it thirty' in s['text']][0]
            for x,w,a in((1330,'13',frac(L,'thirteen')),(1660,'30?',frac(M,'thirty'))):
                k=pop(t,a)
                if k>0: c.save();c.translate(x,520);c.rotate(-.05 if x<1500 else .06);c.scale(k,k);rr(c,-140,-170,280,330,18,'#fffdf7');T(c,'NUMBER',0,-90,42,'#8a93a8');T(c,w,0,70,150,OR);c.restore()
        else: rr(c,260,40,1400,190,60,NV);T(c,'This is my phone. These are ... And YOU?',960,158,58,YE)
HOOK.update(pre=pre,mod=mod,infront=infront,over=over)
B.SH=SH
if __name__=='__main__': main(22)
