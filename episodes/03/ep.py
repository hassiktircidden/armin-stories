import sys,re,math,subprocess,os,numpy as np,cv2
import cairocffi as cairo
import rig,bg,base as B
from rig import *
from bg import T,txt
from parts import *
S=B.S;R=B.R;TOT=B.TOT;W,H,FPS=1920,1080,30;ease,back=B.ease,B.back
NAT=dict(Spanish='es',Mexican='mx',Japanese='jp',Polish='pl',Thai='th',British='gb',American='us',Canadian='ca',Italian='it',Brazilian='br',Turkish='tr',Argentinian='ar')
LAND=dict(Spanish='Spain',Mexican='Mexico',Japanese='Japan',Polish='Poland',Thai='Thailand',British='the UK',American='the US',Canadian='Canada',Italian='Italy',Brazilian='Brazil',Turkish='Turkey',Argentinian='Argentina')
B.CW=set(NAT)|{'Poland'};B.NW={'We','we','You','you','They','they','Were','were','Youre','youre','Theyre','theyre','Are','are','arent'}
for s in S: s['card']=None
def tt(sub,n=0,k='t0'): return [s for s in S if sub in s['text']][n][k]
def sh0(name,k='t0'): return [s for s in S if s['shot']==name][0][k]
P=lambda n,x,y=900,s=1,face=0,pose='rest',mood='happy',**k:dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,**k)
A='Armin';O='Omar';E='Enzo';C_='Carla';L='Leo'
G1=[P(n,x,y,.84) for n,x,y in(('Es1',150,840),('Mx1',330,850),('Jp2',1590,850),('Pl1',1770,840))]
SH=dict(
 open=('field',[],(960,560,1.3)),
 taxi=('street',[],(960,600,1.06)),
 cab=('cab',[P(O,560,1010,1.25,1,'rest',legs=False),P(A,1360,1010,1.25,-1,legs=False)],(960,540,1)),
 cafe=('cafe',[P(E,430,900,1.02,1),P(C_,740,900,1.02,1),P(A,1200,905,1.03,-1),P(O,1500,905,1.02,-1)],(960,540,1.08)),
 slip=('cafe',[P(C_,640,900,1.0,1,mood='wow')],(1000,520,1.06)),
 cafe2=('cafe',[P(E,430,862,1.02,1,'rest','sad',sit=True,bandage=1),P(C_,730,900,1.02,-1,mood='nervous'),P(A,1200,905,1.03,-1,mood='happy'),P(O,1500,905,1.02,-1)],(960,520,1.06)),
 field=('fieldside',[P(O,330,950,1.0,1),P(C_,560,940,.98,1)]+[P(n,900+i*165,930+(i%2)*18,.96,-1,mood='happy' if i in(1,4) else 'serious') for i,n in enumerate(('Bl1','Bl2','Bl3','Bl4','Bl5','Bl6'))],(1000,560,1.06)),
 leo2=('fieldside',[P(C_,430,940,1.0,1,mood='sad'),P(L,1330,950,1.04,-1,mood='serious')],(900,560,1.1)),
 face=('fieldside',[P(A,620,950,1.04,1,gloves=1),P(L,1290,950,1.04,-1,mood='serious')],(960,560,1.1)),
 ref=('fieldside',[P(A,650,950,1.03,1,mood='nervous',gloves=1),P('Ref',1220,950,1.03,-1,mood='serious')],(940,560,1.12)),
 room=('locker',[P('Es1',200,880,.92,1,mood='sad',sit=True),P(E,520,900,1.0,1,mood='sad',sit=True,bandage=1),P(C_,840,905,1.0,1,mood='sad'),P(A,1240,905,1.03,-1,gloves=1),P('Pl2',1540,880,.92,-1,mood='sad',sit=True),P('Th1',1750,880,.92,-1,mood='sad',sit=True)],(980,560,1.1)),
 side=('fieldside',[P(E,440,950,1.0,1,'up','happy',sit=True,bandage=1),P(C_,900,940,1.0,1),P(O,1230,950,1.02,-1)],(900,570,1.1)),
 meet=('fieldside',[P(E,560,950,1.02,1,'rest','nervous',sit=True,bandage=1),P(C_,860,935,1.0,1,mood='nervous'),P(L,1200,950,1.04,-1,mood='nervous')],(890,570,1.14)),
 full=('cafenight',[P(E,470,985,1.0,1,mood='laugh',sit=True,bandage=1),P(L,800,985,1.03,1,mood='laugh'),P(A,1130,985,1.02,-1),P(O,1430,985,1.02,-1,mood='laugh')],(960,512,1.05)),
 end=('cafenight',[P(E,330,985,1.0,1,'open','laugh',sit=True,bandage=1),P(C_,620,975,1.0,1,'wave','laugh'),P(A,960,1000,1.08,0,'wave','laugh'),P(L,1300,980,1.03,-1,'open','laugh'),P(O,1610,975,1.0,-1,'wave')],None))
B.SH=SH
# ---- score board ----
TG1,TG2,TA,TB=tt('Goal! One for the blue')-.2,tt('Goal again! Two for the blue')-.2,tt('Goal! One for the green')-.2,tt('And goal again')-.2
HON,HOFF=sh0('run')-.3,tt('Leo walks to Enzo')-.3
def score_(t): return (t>=TA)+(t>=TB),(t>=TG1)+(t>=TG2)
def board(c,x,y,g,b,s=1,pop=0):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-250,-46,500,92,26,'#101a33',.94);rr(c,-238,-34,158,68,16,'#1f8a5b');T(c,'GREEN',-159,14,38,'#ffffff');rr(c,80,-34,158,68,16,'#2f6fc4');T(c,'BLUE',159,14,38,'#ffffff');T(c,'%d : %d'%(g,b),0,20,58,'#ffd84d');c.restore()
def hud(c,t):
    if HON<t<HOFF:
        z=max([0]+[1-(t-a)/.6 for a in(TG1,TG2,TA,TB) if 0<=t-a<.6]);g,b=score_(t);board(c,285,72,g,b,1+.16*z)
def goaltext(c,t,a,cl):
    u=(t-a)/.35
    if u<=0 or t>a+2.6: return
    g=back(u);c.save();c.translate(960,330);c.rotate(-.05);c.scale(g,g);c.select_font_face('Poppins',0,1);c.set_font_size(230);w=c.text_extents('GOAL!')[4];c.move_to(-w/2,0);c.text_path('GOAL!');c.set_line_join(1);col(c,'#101a33');c.set_line_width(38);c.stroke_preserve();col(c,cl);c.fill();c.restore()
# ---- props ----
def gbag(c,x,y,s=1,rot=0,open_=False):
    """the green football bag, base at y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ell(c,0,4,170,12,'#1c2340',.18)
    c.new_path();c.arc(0,-150,92,PI*1.05,PI*1.95);col(c,'#176b46');c.set_line_width(17);c.stroke()
    rr(c,-170,-150,340,150,44,'#1f8a5b');rr(c,-170,-150,340,34,17,'#176b46' if not open_ else '#0f3d29');rr(c,-170,-86,340,20,0,'#ffffff',.9);ball(c,0,-76,40);c.restore()
def stick(c,k,x,y,w,t,rot=0,L_=None):
    """flag on a stick held at x,y"""
    L_=L_ or w*1.25;c.save();c.translate(x,y);c.rotate(rot+math.sin(t*3+x)*.04);line(c,[(0,20),(0,-L_)],'#e3cfa0',max(5,w*.05));B.dflag(c,k,2 if rot>=0 else -w-2,-L_+4,w);c.restore()
def field_(c,name='field'):
    s_=cairo.ImageSurface.create_for_data(memoryview(B.getbg(name).copy().data).cast('B'),cairo.FORMAT_RGB24,2880,1620,2880*4);c.save();c.scale(1/1.5,1/1.5);c.set_source_surface(s_);c.paint();c.restore()
def lying(c,n,x,y,s,rot,t,**k):
    """person turned round the hips"""
    c.save();c.translate(x,y);c.rotate(rot);c.translate(0,300*s);person(c,n,0,0,s,t=t,**k);c.restore()
def euro(c,x,y,s=1,cl='#8fc79b'):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-90,-44,180,96,8,'#1c2340',.16);rr(c,-90,-50,180,96,8,cl);rr(c,-80,-40,160,76,5,shade(cl,1.14));ell(c,0,-2,28,28,cl);T(c,'€',0,14,44,'#2b5b3c');c.restore()
def head_(c,n,x,y,r,t=0,mood='happy',bgc='#ffffff',talk=0):
    """round picture of one face"""
    ell(c,x,y+5,r+7,r+7,'#1c2340',.16);ell(c,x,y,r+7,r+7,'#ffffff');c.save();c.new_path();c.arc(x,y,r,0,2*PI);c.clip();col(c,bgc);c.paint();s=r/118;person(c,n,x,y+478*s*K[n][6],s,mood=mood,t=t,legs=False,talk=talk);c.restore()
PAIR=dict(Spanish=('Es1','Es2'),Mexican=('Mx1','Mx2'),Japanese=('Jp1','Jp2'),Polish=('Pl1','Pl2'),Thai=('Th1','Th2'),British=('Bl1','Bl2'),American=('Bl3','Bl4'),Canadian=('Bl5','Bl6'),Italian=(E,),Brazilian=(C_,),Turkish=(A,),Argentinian=('Ref',))
def duo(c,nat,x,y,w,h,t=0,mood='happy',frame=True,fl=True,who=None):
    """two people of one country in front of their colours"""
    if frame: rr(c,x-10,y+4,w+20,h+20,34,'#1c2340',.16);rr(c,x-10,y-10,w+20,h+20,34,'#ffffff')
    c.save();rr(c,x,y,w,h,26);c.clip();bg.grad(c,x,y,w,h,'#dcecf7','#bcd8e8');rr(c,x,y+h*.8,w,h*.3,0,'#5bb064')
    q=who or PAIR[nat];s=h/560
    for i,n in enumerate(q): person(c,n,x+w/2+(0 if len(q)==1 else (-1 if not i else 1)*w*.225),y+h*1.27,s*(1.0 if len(q)>1 else 1.05),face=0 if len(q)==1 else (1 if not i else -1),mood=mood,t=t+i,pose='rest')
    if fl: q_=min(w*.34,h*.3);rr(c,x+w/2-q_/2-9,y+h-q_*.75-27,q_+18,q_*.75+18,12,'#ffffff');B.dflag(c,NAT[nat],x+w/2-q_/2,y+h-q_*.75-18,q_)
    c.restore()
# ---- inserts ----
def twoflags(c,r,t):
    field_(c,'fieldside');la=t-r['a']
    for i,n in enumerate(('Mx2','Jp1','Pl2','Th1')): person(c,n,(560,820,1100,1360)[i],930,1.0,t=t+i,pose='rest' if i%3 else 'up',mood='laugh' if i%2 else 'happy')
    person(c,'Es1',200,960,1.06,face=1,pose='up',mood='laugh',t=0);person(c,'Pl1',1720,960,1.0,face=-1,pose='up',mood='laugh',t=0)
    stick(c,'it',330,520,330,t,.05,430);stick(c,'br',1590,520,330,t,-.05,430)
    g=back((la-2.0)/.35)
    if g>0: c.save();c.translate(960,330);c.scale(g,g);T(c,'?',0,90,330,'#ffd84d');c.restore()
def bagin(c,r,t):
    wood(c,'#7f8a9c');rr(c,120,110,1680,800,80,'#5d687c');a=S[r['seg'][0]]['t0'];b=tt('One is Italian',0,'t0');b=a;l=ease((t-a-.2)/.7);x,y=960,890;z=S[r['seg'][0]];D=z['t1']-z['t0']
    for k,sg,w_,f in(('it',-1,'Italian',.45),('br',1,'Brazilian',.74)):
        if l>0:
            c.save();c.translate(x+sg*120,y-170);c.rotate(sg*.27+math.sin(t*2+sg)*.02);c.translate(0,60-380*l);line(c,[(0,-60),(0,360)],'#e3cfa0',15);B.dflag(c,k,0 if sg>0 else -370,-60,370);c.restore()
        label(c,w_,x+sg*640,y-130,70,back((t-z['t0']-D*f)/.35))
    c.save();c.translate(x,y);c.scale(1.9,1.9);gbag(c,0,0,1,0,l>0);c.restore()
def note(c,r,t):
    wood(c,'#c9a077');la=t-r['a'];c.save();c.translate(960,430);c.rotate(-.025);z=.96+.02*la/5;c.scale(z,z);rr(c,-560,-360,1120,750,16,'#1c2340',.25);rr(c,-560,-376,1120,750,16,'#fffdf7');rr(c,-560,-376,1120,150,16,'#7a2f2a');T(c,'CAFÉ MONDO',0,-268,92,'#ffe6b0')
    s=S[r['seg'][0]];D=s['t1']-s['t0']
    for i,(tx,y,h_,f) in enumerate((('Football match',-90,'#1f8a5b',.25),('Tuesday',60,'#1d2b45',.55),('6:00',250,'#d9541e',.75))):
        g=back((t-s['t0']-D*f+.1)/.3)
        if g>0: c.save();c.translate(0,y);c.scale(g,g);T(c,tx,0,0,[100,92,170][i],h_);c.restore()
    ball(c,-400,190,84);B.dflag(c,'it',270,100,110);B.dflag(c,'br',400,100,110);c.restore()
PC={'pair1':'Spanish','pair2':'Mexican','pair3':'Japanese','pair4':'Polish','pair5':'Thai'}
def paircard(c,b,t,la):
    n=PC[b];bg.grad(c,0,0,1920,1080,'#1f8a5b','#176b46')
    for i in range(0,1920,240): rr(c,i,0,120,1080,0,'#ffffff',.05)
    g=back(la/.35);c.save();c.translate(560,500);c.rotate(-.015);c.scale(max(.01,g),max(.01,g));duo(c,n,-440,-400,880,800,t,mood='happy',fl=False);c.restore()
    T(c,'They',1420,300,190,'#ffe08a');T(c,'are',1420,440,120,'#ffffff');T(c,n,1420,630,170 if len(n)<7 else 138,'#ffc9a8')
    k=back((la-.9)/.35)
    if k>0: c.save();c.translate(1420,800);c.scale(k,k);rr(c,-250,-62,500,110,40,'#fffdf7');B.dflag(c,NAT[n],-225,-48,108);T(c,LAND[n],60,18,56,'#1d2b45');c.restore()
def team(c,r,t):
    field=B.getbg('cafe');field_(c,'cafe');q=['Es1','Es2','Mx1','Mx2','Jp1','Jp2','Pl1','Pl2','Th1','Th2']
    for i,n in enumerate(q): person(c,n,(150+i*180)-(20 if i<5 else -20),850 if i%2 else 880,.92,t=t+i*.7,mood='laugh' if i%3==0 else 'happy',face=1 if i<5 else -1)
    s=S[r['seg'][0]];talk=B.env[min(len(B.env)-1,int(t*FPS))]
    person(c,E,960,1030,1.14,pose='open' if t<s['t1'] else 'rest',mood='happy',talk=talk if talk>.1 and t<s['t1'] else 0,t=t);g=back((t-tt("And I'm the goalkeeper",0,'t1')+1.2)/.35);label(c,'goalkeeper',1370,700,66,g)
    rr(c,385,176,1150,150,40,'#fffdf7',min(1,max(0,(t-s['t0']-.9)/.3)))
    for i,k in enumerate(('es','mx','jp','pl','th')):
        g=back((t-s['t0']-1.1-i*.16)/.3)
        if g>0: w=150*g;B.dflag(c,k,500+i*230-w/2,250-w*.37,w)
def letter(c,r,t):
    wood(c,'#a9744b');la=t-r['a'];c.save();c.translate(960,450);c.rotate(.02);rr(c,-500,-390,1000,800,12,'#1c2340',.25);rr(c,-500,-406,1000,800,12,'#fffdf7');rr(c,-500,-406,1000,130,12,'#34405c');T(c,'CITY BANK',0,-314,72,'#ffffff')
    T(c,'Café Mondo',0,-160,62,'#1d2b45');[rr(c,-400,-110+i*42,[800,700,760][i],12,6,'#cfd6e2') for i in range(3)];b=tt('Five thousand euros! And we')
    g=back((t-b+.1)/.35)
    if g>0: c.save();c.translate(0,130);c.scale(g,g);rr(c,-330,-100,660,170,30,'#ffe3dc');T(c,'€ 5,000',0,40,140,'#d6293a');c.restore()
    g=(t-b-(tt('Five thousand euros! And we',0,'t1')-b)*.6)/.25
    if g>0: z=1+1.1*(1-ease(g));c.save();c.translate(230,300);c.rotate(-.14);c.scale(z,z);rr(c,-190,-66,380,124,18,'#d6293a');rr(c,-178,-54,356,100,14,'#fffdf7');T(c,'LATE!',0,30,94,'#d6293a');c.restore()
    c.restore()
def cup(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s)
    for sg in(-1,1): c.new_path();c.arc(sg*92,-150,44,0,2*PI);col(c,'#d99a1e');c.set_line_width(17);c.stroke()
    c.new_path();c.move_to(-100,-215);c.line_to(100,-215);c.curve_to(96,-90,50,-50,16,-40);c.line_to(16,10);c.line_to(-16,10);c.line_to(-16,-40);c.curve_to(-50,-50,-96,-90,-100,-215);c.close_path();col(c,'#f2b632');c.fill();rr(c,-104,-226,208,24,10,'#ffd86b');rr(c,-70,4,140,34,8,'#7a4a33');rr(c,-90,34,180,30,8,'#5d3626');T(c,'1',0,-105,96,'#ffffff');c.restore()
def poster(c,r,t):
    bg.grad(c,0,0,1920,1080,'#ead2ac','#dcbf92');la=t-r['a'];g=back(la/.4);c.save();c.translate(960,440);c.rotate(-.02);c.scale(max(.01,g),max(.01,g));rr(c,-600,-390,1200,800,18,'#1c2340',.22);rr(c,-600,-406,1200,800,18,'#1d2b45');T(c,'CITY CUP',0,-270,130,'#ffd84d');T(c,'Today, 6:00',0,-180,64,'#ffffff');cup(c,-360,190,1.4);T(c,'1st prize',180,-20,84,'#ffffff')
    k=back((t-tt('But look at the first prize',0,'t1')+1.7)/.35)
    if k>0: c.save();c.translate(180,150);c.scale(k,k);rr(c,-310,-110,620,190,36,'#ffd84d');T(c,'€ 5,000',0,44,140,'#1d2b45');c.restore()
    ball(c,470,300,70);c.restore()
def glovesin(c,r,t):
    wood(c,'#b98a5c');s=S[r['seg'][0]];g=back((t-r['a'])/.4)
    for sg in(-1,1):
        c.save();c.translate(960+sg*430,430);c.rotate(sg*.12+math.sin(t*2)*.01);z=max(.01,g)*5.4;c.scale(z*sg,z);ell(c,4,8,34,40,'#1c2340',.2)
        for q in range(4): line(c,[(-18+q*13,-10),(-24+q*16.5,-46)],'#e8432f',17)
        line(c,[(-24,8),(-46,-12)],'#e8432f',17);ell(c,0,2,31,32,'#e8432f');ell(c,0,0,18,18,'#ffffff',.92);rr(c,-24,28,48,26,8,'#1d2b45');c.restore()
    k=back((t-s['t1']+1.5)/.35)
    if k>0: head_(c,A,960,470,170*k,t,'wow','#ffe9c2')
def blue(c,r,t):
    bg.grad(c,0,0,1920,1080,'#2f6fc4','#1f4f9c');s=S[r['seg'][0]];D=s['t1']-s['t0']
    for i in range(0,1920,240): rr(c,i,0,120,1080,0,'#ffffff',.05)
    for k,(nat,n,f) in enumerate((('British',5,0),('American',4,.34),('Canadian',2,.67))):
        g=back((t-s['t0']-D*f+.1)/.35);x=340+k*620
        if g<=0: continue
        c.save();c.translate(x,480);c.scale(g,g);panel(c,-285,-400,570,780);T(c,str(n),-170,-240,150,'#1d2b45');B.dflag(c,NAT[nat],-40,-355,270);duo(c,nat,-245,-130,490,340,t,frame=False,fl=False);T(c,nat,0,320,76 if len(nat)<9 else 72,'#d9541e');c.restore()
def leo(c,r,t):
    la=t-r['a'];field_(c,'fieldside');rr(c,0,0,1920,1080,0,'#12204a',.35);s=S[r['seg'][0]];person(c,L,720,1500,2.0,face=1,mood='serious',t=t);label(c,'captain',1330,380,84,back((t-s['t0']-1.3)/.35))
    g=back((t-s['t1']+1.1)/.35)
    if g>0: c.save();c.translate(1330,590);c.scale(g,g);rr(c,-260,-120,520,250,50,'#1d2b45');T(c,'Leo',0,72,200,'#ffd84d');c.restore()
def run(c,r,t):
    la=t-r['a'];sc=(la*900)%1920;sf=B.getbg('fieldrun');s_=cairo.ImageSurface.create_for_data(memoryview(sf.copy().data).cast('B'),cairo.FORMAT_RGB24,2880,1620,2880*4)
    c.save();c.scale(1/1.5,1/1.5)
    for k in(0,1): c.set_source_surface(s_,-sc*1.5+k*2880,0);c.paint()
    c.restore()
    for n,x,v in(('Es2',560,-46),('Jp1',300,-70)): person(c,n,x+v*la,930,.98,face=1,walk=1,t=t*2.1+x,mood='wow')
    person(c,L,1050+20*math.sin(t*3),950,1.12,face=1,walk=1,mood='serious',t=t*2.2);bx=1240+34*math.sin(t*9);ell(c,bx,962,50,9,'#1c2340',.25);ball(c,bx,920-abs(math.sin(t*9))*16,42)
    for i in range(6): y=380+i*96;x=(i*331-la*2600)%2300-200;line(c,[(x,y),(x+230,y)],'#ffffff',6,.35)
def goalkick(c,r,t,sg,a):
    """blue scores: Armin jumps to the wrong side"""
    field_(c);u=ease((t-a+.75)/.55);bx=960-sg*(0)+(-sg*330)*u;by=1100+(-660)*u;rad=95-52*u;fall=max(0,min(1,(t-a+.55)/.5));f=ease(fall)
    if fall<=0: person(c,A,960,800,.86,pose='open',mood='nervous',t=t,gloves=1)
    else: lying(c,A,960+sg*300*f,540+(140*f if f>.5 else -90*math.sin(f*PI)),.86,sg*1.45*f,t,pose='up',mood='wow',gloves=1)
    if u>=1: by=440+min(1,(t-a+.2)/.5)**2*150;q=.5+.5*math.sin(min(1,(t-a+.2)/.5)*PI)
    if t<a-.2 and u<.3: person(c,L,520,1120,1.25,face=1,mood='serious',t=t)
    ball(c,bx,by,rad);goaltext(c,t,a,'#6fb1ff')
def grass_(c,r,t):
    la=t-r['a'];field_(c);z=1.75+.05*la;c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-720)
    lying(c,A,1050,790,.95,-PI/2-.1,t,pose='up',mood='sad',gloves=1)
    for i in range(16): x=700+i*17;poly(c,[(x-10,868),(x+10,868),(x+((i%3)-1)*8,800-(i*37%28))],['#3f9150','#57ab5f','#6cc074'][i%3])
    ball(c,1330,800,26);c.restore()
    g=back((la-2.0)/.35);label(c,'grass',560,310,76,g)
def goalgood(c,r,t,nat,a):
    field_(c);u=ease((t-a+.7)/.5);person(c,'BlK',1090,800,.86,pose='up',mood='wow',t=t);bx=960-250*u;by=1100-640*u
    if u>=1: by=460+min(1,(t-a+.2)/.5)**2*150
    ball(c,bx,by,95-52*u);k=ease((t-a-.1)/.4)
    if k>0:
        for i,n in enumerate(PAIR[nat]): person(c,n,[560,1360][i],1010+(1-k)*500-abs(math.sin(t*6+i))*46,1.12,face=[1,-1][i],pose='up',mood='laugh',t=t)
        g=back((t-tt('The Mexican players' if nat=='Mexican' else 'And goal again')-(1.6 if nat=='Mexican' else 1.3) if 0 else (t-(S[r['seg'][0]]['t0']+(S[r['seg'][0]]['t1']-S[r['seg'][0]]['t0'])*.58)))/.3)
        if g>0: c.save();c.translate(1690,170);c.scale(g,g);panel(c,-190,-140,380,330);B.dflag(c,NAT[nat],-120,-110,240);T(c,nat,0,150,58,'#d9541e');c.restore()
    goaltext(c,t,a,'#7fe0a8')
def shirt(c,r,t):
    wood(c,'#d9a56c');s=S[r['seg'][0]];g=back((t-r['a'])/.4);c.save();c.translate(700,470);c.rotate(-.04);c.scale(max(.01,g)*1.25,max(.01,g)*1.25)
    poly(c,[(-60,-138),(60,-138),(170,-68),(130,12),(98,-16),(98,172),(-98,172),(-98,-16),(-130,12),(-170,-68)],'#1c2340',.16);poly(c,[(-60,-150),(60,-150),(170,-80),(130,0),(98,-28),(98,160),(-98,160),(-98,-28),(-130,0),(-170,-80)],'#1f8a5b')
    line(c,[(-160,-72),(-126,-8)],'#ffffff',9);line(c,[(160,-72),(126,-8)],'#ffffff',9);line(c,[(-54,-150),(0,-108),(54,-150)],'#ffffff',12);T(c,'10',0,110,140,'#ffffff');k=back((t-s['t1']+.9)/.35)
    if k>0: c.save();c.translate(0,-48);c.scale(k,k);rr(c,-82,-46,164,66,10,'#ffd84d');T(c,'LEO',0,6,56,'#1d2b45');c.restore()
    c.restore();q=back((t-s['t0']-1.9)/.4)
    if q>0:
        c.save();c.translate(1330,470);c.scale(q,q);ell(c,0,0,330,330,'#fff3cf',.55);person(c,A,-90,360,1.12,face=0,pose='show',mood='wow',t=t,gloves=1);c.translate(110,-90);c.scale(.34,.34);poly(c,[(-60,-150),(60,-150),(170,-80),(130,0),(98,-28),(98,160),(-98,160),(-98,-28),(-130,0),(-170,-80)],'#1f8a5b');T(c,'10',0,110,150,'#ffffff');c.restore()
        label(c,'very small',1600,190,60,q)
def photo(c,r,t):
    la=t-r['a'];wood(c,'#7d6a5c');z=.95+.025*la/8;c.save();c.translate(960,430);c.rotate(.018);c.scale(z,z);rr(c,-600,-385,1200,790,10,'#1c2340',.3);rr(c,-600,-400,1200,790,10,'#ffffff');c.save();c.rectangle(-560,-360,1120,710);c.clip();c.translate(-960,-560);field_(c,'cafe');c.translate(960,560)
    person(c,E,-330,470,1.16,face=1,mood='happy',t=t);person(c,C_,330,470,1.16,face=-1,mood='happy',t=t+2);person(c,'LeoB',0,480,1.12,pose='up',mood='laugh',t=0);stick(c,'it',-105,30,98,0,.0,190);stick(c,'br',105,30,98,0,-.01,190);c.restore();c.restore()
    s=S[r['seg'][0]];D=s['t1']-s['t0'];label(c,'Brazilian',1560,760,64,back((t-s['t0']-.7)/.35));label(c,'Italian',370,760,64,back((t-s['t0']-D*.33)/.35));label(c,'our son',960,800,60,back((t-s['t0']-D*.6)/.35))
def memory(c,r,t):
    q=[S[i] for i in r['seg']];m=[s for s in q if 'angry' in s['text']][0]['t0']-.2;b2=[s for s in q if "isn't a cook" in s['text']][0];cr=b2['t1']-1.3;ft=[s for s in q if 'He\'s a football player' in s['text']][0]['t0']
    if t<m:
        c.save();c.rectangle(0,0,960,1080);c.clip();c.translate(-520,0);field_(c,'cafe');c.restore();person(c,'LeoC',480,1010,1.25,mood='sad',t=t,face=0)
        if t>cr: u=ease((t-cr)/.25);line(c,[(250,300),(250+460*u,300+520*u)],'#d6293a',34);line(c,[(710,300),(710-460*max(0,min(1,(t-cr-.2)/.25)),300+520*max(0,min(1,(t-cr-.2)/.25)))],'#d6293a',34) if t>cr+.2 else None
        c.save();c.rectangle(960,0,960,1080);c.clip()
        if t>ft-.2: c.translate(200,0);field_(c);c.translate(-200,0);person(c,L,1440,1010,1.25,mood='laugh',pose='up',t=t);ball(c,1650,960,50)
        else: rr(c,960,0,960,1080,0,'#26356b');T(c,'?',1440,640,420,'#ffd84d')
        c.restore();rr(c,951,0,18,1080,0,'#ffffff');label(c,'a cook',480,830,72,back((t-q[0]['t0']-1.0)/.35));label(c,'a football player',1440,830,72,back((t-ft-.3)/.35))
    else:
        bg.grad(c,0,0,1920,1080,'#28395e','#182440')
        for x,n,f in((420,E,-1),(1500,L,1)): person(c,n,x,1080,1.3,face=f,mood='serious' if n==L else 'sad',t=t)
        c.save();c.translate(960,440);rr(c,-190,-350,380,700,50,'#0d1322');rr(c,-168,-326,336,652,34,'#dff1f5');T(c,'Phone calls',0,-190,50,'#1d2b45');T(c,'0',0,40,230,'#d6293a');T(c,'2 years',0,180,68,'#1d2b45');c.restore()
def duel(c,r,t):
    la=t-r['a'];field_(c);person(c,A,960,800,.86,pose='open',mood='nervous',t=t,gloves=1);person(c,L,560,1040,1.25,face=1,mood='serious',t=t);ell(c,760,942,60,10,'#1c2340',.25);ball(c,760,890,54)
    s=S[r['seg'][0]];m=(t-r['a'])/3;tx='Last minute!';rr(c,1390,30,490,84,42,'#d6293a');T(c,tx,1635,90,50,'#ffffff')
def shot(c,r,t):
    a=S[r['seg'][0]]['t1']-.1;hit=a+1.0;b=S[r['seg'][1]]['t0'];u=max(0,min(1,(t-a)/(hit-a)))
    if t<b-.3:
        field_(c);z=1+.5*ease(u);c.save();c.translate(960,560);c.scale(z,z);c.translate(-960,-560)
        Y=800;fy=Y-498*.86;k=min(1,max(0,(t-hit)/.5))
        if t<hit: person(c,A,960,Y,.86,pose='open' if u<.5 else 'up',mood='wow',t=t,gloves=1)
        else: lying(c,A,960,Y-258+30*k,.86,-.32*ease(k)*0+.28*ease(k),t,pose='up',mood='wow',gloves=1)
        c.restore()
        if u<=0: person(c,L,560,1040,1.25,face=1,mood='serious',t=t);ell(c,760,942,60,10,'#1c2340',.25);ball(c,760,890,54)
        else:
            x=760+(960-760)*u;y=890+(560+(fy-560)*z-890)*u-150*math.sin(u*PI);rad=(56+60*math.sin(u*PI))*(1-u)+44*z*u if u<1 else 44*z
            if u>=1: w=min(1,(t-hit)/.35);x+=70*ease(k)*z*.9;y+=20*k
            ball(c,x,y,rad)
            if u>=1 and t<hit+.6: [line(c,[(x+math.cos(q)*90*z,y+math.sin(q)*90*z),(x+math.cos(q)*140*z,y+math.sin(q)*140*z)],'#ffd84d',12) for q in [i*PI/4 for i in range(8)]]
    else:
        field_(c);la=t-b+.3;rr(c,0,0,1920,1080,0,'#12204a',.18);v=t-[s for s in S if "It's in Armin's face" in s['text']][0]['t1'];person(c,A,960,1560,2.05,pose='rest',mood='wow',t=t,gloves=1);w=max(0,(v+.55)/.6);y=1560-505*2.05+(w*w*760)
        if y<1200: ball(c,960,y+14,112)
        label(c,'no goal!',400,330,86,back((t-b-.5)/.35))
def half(c,r,t):
    wood(c,'#8fb8c9');s=S[r['seg'][0]];D=s['t1']-s['t0'];u=ease((t-s['t0']-.5)/.5);T(c,'€ 5,000',960,190,130,'#1d2b45',a=1)
    for sg,cl,nm,f in((-1,'#2f6fc4','BLUE',.3),(1,'#1f8a5b','GREEN',.68)):
        x=960+sg*(110+330*u)
        for k in range(5): euro(c,x+(k%2)*10*sg,560-k*52,1.45)
        g=back((t-s['t0']-D*f)/.35)
        if g>0: c.save();c.translate(960+sg*440,770);c.scale(g,g);rr(c,-270,-92,540,170,40,cl);T(c,nm,0,-18,62,'#ffffff');T(c,'€ 2,500',0,52,62,'#ffe08a');c.restore()
def money(c,r,t):
    wood(c,'#b9794f');s=S[r['seg'][0]];D=s['t1']-s['t0'];T1=s['t0']+D*.18
    for k in range(5):
        g=back((t-r['a']-k*.08)/.3)
        if g>0: euro(c,420+(k%2)*10,640-k*50,1.4*g)
    label(c,'half the prize',420,800,56,back((t-r['a']-.4)/.35));g=back((t-s['t0']-D*.32)/.35);T(c,'+',760,600,170,'#ffe6b0',a=min(1,max(0,g)))
    for k in range(6):
        g=back((t-s['t0']-D*.32-k*.08)/.3)
        if g>0: euro(c,1080+((k*37)%60-30),640-k*42,1.15*g,['#8fc79b','#e8b48c','#9fc3e0'][k%3])
    label(c,'tonight',1080,800,56,back((t-s['t0']-D*.45)/.35));f=back((t-s['t1']+1.2)/.35);T(c,'=',1335,600,150,'#ffe6b0',a=min(1,max(0,f)))
    if f>0: c.save();c.translate(1625,520);c.scale(f,f);rr(c,-215,-130,430,250,40,'#fffdf7');T(c,'€ 5,000',0,-10,92,'#2f9e63');T(c,'for the bank',0,72,46,'#1d2b45');c.restore()
def message(c,r,t):
    bg.grad(c,0,0,1920,1080,'#1d2747','#10162c');[ell(c,(i*337)%1920,(i*91)%900,2.5,2.5,'#ffffff',.5) for i in range(40)];q=[S[i] for i in r['seg']];person(c,A,1480,1200,1.5,face=-1,pose='rest',mood='wow' if t>q[1]['t0'] else 'happy',t=t)
    c.save();c.translate(700,430);c.rotate(-.03);rr(c,-290,-400,580,860,64,'#05080f');rr(c,-264,-372,528,804,44,'#eaf4f6');rr(c,-60,-358,120,24,12,'#05080f')
    nb=[s for s in q if 'only a number' in s['text']][0]['t0']-.1;ell(c,0,-262,52,52,'#b9c4d2');T(c,'?',0,-238,70,'#ffffff');T(c,'No name',0,-160,46,'#1d2b45');T(c,'0 5 5 5  0 1 4 7',0,-108,40,'#d6293a' if t>nb else '#5d6b78')
    g=back((t-q[1]['t0']+.1)/.35)
    if g>0:
        c.save();c.translate(-10,40);c.scale(g,g);rr(c,-225,-90,450,210,34,'#ffffff');T(c,"I am at your door.",0,-6,46,'#1d2b45');T(c,'Where are you?',0,72,46,'#1d2b45');c.restore()
    c.restore()
INS=dict(twoflags=twoflags,bagin=bagin,note=note,team=team,letter=letter,poster=poster,gloves=glovesin,blue=blue,leo=leo,run=run,goal1=lambda c,r,t:goalkick(c,r,t,1,TG1),goal2=lambda c,r,t:goalkick(c,r,t,-1,TG2),grass=grass_,goalA=lambda c,r,t:goalgood(c,r,t,'Mexican',TA),goalB=lambda c,r,t:goalgood(c,r,t,'Thai',TB),shirt=shirt,photo=photo,memory=memory,duel=duel,shot=shot,half=half,money=money,message=message)
for k_ in PC: INS[k_]=(lambda k:lambda c,r,t:paircard(c,k,t,t-r['a']))(k_)
# ---- the five question test ----
Q={'quiz1':("They're from Poland.  They're ___.",['Spanish','Polish','Poland'],1,'Polish'),'quiz2':('We ___ a team.',['is','am','are'],2,'Thai'),'quiz3':('Are they Brazilian?  No, they ___.',["aren't","isn't",'are'],0,'it2'),'quiz4':('___ are in the café.',['He','They','She'],1,'EC'),'quiz5':('Two flags. Why?',['Leo is Italian and Brazilian.','Armin is Turkish.','The team is British.'],0,'leo')}
def qpic(c,p,t,mood):
    if p=='it2': duo(c,'Italian',170,320,620,580,t,mood,who=('Jp1','Pl2') if 0 else ('It1','It2'))
    elif p=='EC': duo(c,'Italian',170,320,620,580,t,mood,fl=False,who=(E,C_))
    elif p=='leo':
        duo(c,'Italian',170,320,620,580,t,mood,fl=False,who=(L,));B.dflag(c,'it',200,350,150);B.dflag(c,'br',610,350,150)
    elif p=='Thai': duo(c,'Thai',170,320,620,580,t,mood,fl=False,who=('Th1','Mx2'))
    else: duo(c,p,170,320,620,580,t,mood)
K['It1']=('#e6b48e','#2b1d18','side','#3f7fb8','shirt','#2f3a55',1.03,'glasses');K['It2']=('#f0c3a0','#4a2c20','long','#c8453c','sweater','#2f3a55',.97,'')
def quiz(c,b,r,t):
    q,op,an,pn=Q[b];z=S[r['seg'][-1]];bg.plain(c,'#ffe3a8','#fff6df');dn=t>=z['t0']-.05
    rr(c,120,56,1680,190,44,'#1d2b45');tag(c,'TEST  %s / 5'%b[-1],310,136,'#ffd84d','#1d2b45',300);T(c,q,1130,172,74 if len(q)<22 else 58,'#ffffff');qpic(c,pn,t,'laugh' if dn else 'happy')
    for i,o in enumerate(op):
        g=back((t-r['a']-.5-i*.2)/.35)
        if g<=0: continue
        c.save();c.translate(1330,390+i*190);w=1.04 if dn and i==an else 1;c.scale(g*w,g*w);cl='#ffffff' if not dn else ('#2f9e63' if i==an else '#efe6d2')
        rr(c,-460,-68,920,156,40,'#1c2340',.13);rr(c,-460,-78,920,156,40,cl);tc='#1d2b45' if not dn else ('#ffffff' if i==an else '#b0a898');ell(c,-385,0,42,42,'#ffd84d' if not dn or i==an else '#e2d8c2');T(c,'ABC'[i],-385,17,48,'#1d2b45' if not dn or i==an else '#b0a898');T(c,o,45,26 if len(o)<16 else 18,76 if len(o)<16 else 50,tc);c.restore()
    if not dn:
        t1=S[r['seg'][-2]]['t1'];u=(t-t1)/(z['t0']-t1-.05)
        if u>0: bar(c,900,945,840,u);T(c,str(max(1,math.ceil((1-u)*4))),1800,985,72,'#e0483c')
    else: rich(c,z['text'],1330,985,62)
SPL=(tt('And why is Armin here',0,'t1')+.55,tt('It is Tuesday')-.4)
def splash(c,t):
    a,b=SPL
    if not a<t<b: return
    u=ease((t-a)/.3);v=ease((t-(b-.3))/.3);x0=W*v;x1=W*u;c.save();c.rectangle(x0,0,max(1,x1-x0),H);c.clip();rr(c,0,0,W,H,0,'#176b46');ell(c,1500,600,480,480,'#1f8a5b')
    for i,k in enumerate(('it','br','es','mx','jp','pl','th','gb','us','ca','tr','ar')): B.dflag(c,k,1110+(i%3)*250,150+(i//3)*195,200)
    rr(c,120,150,640,88,44,'#ffd84d');T(c,'LESSON 3 OF 40  |  A1',440,210,46,'#1d2b45');T(c,"Armin's A1 English Course",120,1000,44,'#ffffff','l');T(c,'One Team,',120,430,150,'#ffffff','l');T(c,'Two Flags',120,600,150,'#ffffff','l');T(c,'Nationalities',120,760,76,'#ffc9a8','l');T(c,'We are / You are / They are',120,860,58,'#ffe08a','l');c.restore()
LES=('teach1','teach1a','teach1b','teach2','teach2b','sum1','sum2','say0','say1','say2','say3','say4','say5','talk0','talk1','talk2','talk3','talk4','score','bigtest')
SAY={'say1':'Who are they?','say2':"They're Spanish.",'say3':'Are you Italian?','say4':"No, we aren't.",'say5':"We're a good team!"}
SAYP={'say1':('Polish',None),'say2':('Spanish',None),'say3':('Italian',('It1','It2')),'say4':('Japanese',None),'say5':('Thai',('Th1','Mx2'))}
def stopbar(c,la): rr(c,690,34,540,92,46,'#d6293a');rr(c,735,56,14,48,4,'#ffffff');rr(c,760,56,14,48,4,'#ffffff');T(c,'STOP AND LOOK',990,98,50,'#ffffff')
def people(c,x,y,n,r_,t,mood='happy'):
    q=['Es1','Es2','Mx1','Mx2','Jp1','Jp2','Pl1','Pl2','Th1','Th2'][:n];w=min(n,5)
    for i,k in enumerate(q): head_(c,k,x+((i%w)-(w-1)/2)*r_*1.9,y+(i//w)*r_*2.0-(0 if n<=w else r_),r_,t+i,mood,'#cfe6d6')
def lesson(c,b,r,t,talk,spk):
    q=[S[i] for i in r['seg']];i=max([k for k,s in enumerate(q) if s['t0']-.15<=t] or [0]);s=q[i];la=t-r['a'];on=t<=s['t1']+.05
    nxt=next((z['t0'] for z in S if z['t0']>s['t0']+.01),TOT);u=min(1,max(0,(t-s['t1'])/max(.1,nxt-s['t1']-.3)))
    bg.plain(c,'#cfe8ec' if b[:3]!='tea' else '#d9ecd2','#fdf6e3')
    ar=lambda x=430,pose='open',mood='happy',f=1,z=1.15:person(c,A,x,1010,z,face=f,pose=pose,mood=mood,talk=talk if spk==A and talk>.1 else 0,t=t)
    if b=='teach1': stopbar(c,la);g=ease(la/.45);ar(-300+1260*g,'up' if la<1.2 else 'open','happy',0,1.3)
    elif b=='teach1a':
        stopbar(c,la);D=q[0]['t1']-q[0]['t0']
        for k,(n,p,w,x,a) in enumerate((('Es1','he','1 man',330,q[0]['t0']),('Es2','she','1 woman',820,q[0]['t0']+D*.5))):
            g=back((t-a+.1)/.35)
            if g>0: c.save();c.translate(x,520);c.scale(g,g);panel(c,-215,-340,430,700);head_(c,n,0,-150,135,t,'happy','#cfe6d6');T(c,w,0,70,56,'#5d6b78');T(c,p,0,240,140,'#7c869c');c.restore()
        g=back((t-q[1]['t0']+.1)/.35)
        if g>0:
            c.save();c.translate(1430,520);c.scale(g,g);panel(c,-350,-340,700,700);n=2 if t<q[1]['t0']+1.3 else 10
            people(c,0,-170 if n==2 else -125,n,110 if n==2 else 62,t);T(c,'%d people'%n,0,70 if n==2 else 76,56,'#5d6b78');T(c,'they',0,220,150,'#0a8577');k=back((t-q[1]['t1']+1.5)/.3)
            if k>0: c.save();c.translate(0,310);c.scale(k,k);rich(c,'They are Spanish.',0,0,58);c.restore()
            c.restore()
    elif b=='teach1b':
        stopbar(c,la);g=back((t-q[0]['t0']+.1)/.35);D=q[0]['t1']-q[0]['t0']
        if g>0:
            c.save();c.translate(500,530);c.scale(g,g);panel(c,-400,-370,800,750);head_(c,O,-160,-160,140,t,'happy','#ffe9a3');head_(c,A,160,-160,140,t,'laugh','#ffe9c2',talk if spk==A and i==0 and talk>.1 else 0);T(c,'+',0,-135,90,'#5d6b78');T(c,'you + I',0,70,64,'#5d6b78');T(c,'we',0,220,150,'#0a8577');k=back((t-q[0]['t0']-D*.5)/.3)
            if k>0: c.save();c.translate(0,315);c.scale(k,k);rich(c,'We are a team.',0,0,62);c.restore()
            c.restore()
        g=back((t-q[1]['t0']+.1)/.35)
        if g>0:
            D=q[1]['t1']-q[1]['t0'];c.save();c.translate(1420,530);c.scale(g,g);panel(c,-400,-370,800,750);head_(c,'Mx2',-240,-175,105,t,'happy','#cfe6d6');T(c,'1',-240,0,60,'#5d6b78');k=back((t-q[1]['t0']-D*.38)/.3)
            if k>0: c.save();c.translate(120,-175);c.scale(k,k);people(c,0,0,10,48,t);T(c,'10',0,175,60,'#5d6b78');c.restore()
            T(c,'you',0,160,150,'#0a8577');k=back((t-q[1]['t1']+1.1)/.3)
            if k>0: c.save();c.translate(0,290);c.scale(k,k);rich(c,'you are',0,0,84);c.restore()
            c.restore()
    elif b in('teach2','teach2b'):
        stopbar(c,la);duo(c,'British',110,230,540,560,t);panel(c,700,210,1120,600);ta,tb=[z for z in S if z['shot']=='teach2'][-2:]
        if b=='teach2':
            mv=ease((t-ta['t1']-.25)/.8);T(c,'A sentence' if mv<.5 else 'A question',1260,310,52,'#7c869c')
            if t>ta['t0']-.3:
                hop=120*math.sin(PI*mv);X0,X1=855,1130
                for wd,xa,xb,sg,w,cl in(('They',X0,X1,-1,270,'#1d2b45'),('are',X1,X0,1,250,'#0a8577')): tile(c,(wd if mv<.5 else {'They':'they','are':'Are'}[wd]),xa*(1-mv)+xb*mv,510+sg*hop,w,cl,92)
                rr(c,1282,415,480,150,30,'#f3e3d3');T(c,'British'+('?' if mv>.5 else '.'),1522,516,96,'#d9541e')
                if mv>=1: T(c,'Are comes first!',1260,720,62,'#0a8577')
        else:
            T(c,'Are they British?',1260,340,80,'#1d2b45');D=q[0]['t1']-q[0]['t0']
            for k,(s_,cl) in enumerate((('Yes, they are.','#2f9e63'),("No, they aren't.",'#d6293a'))):
                g=back((t-q[0]['t0']-k*D*.5+.1)/.35)
                if g>0: c.save();c.translate(1260,480+k*190);c.scale(g,g);rr(c,-430,-85,860,150,40,cl);T(c,s_,0,18,88,'#ffffff');c.restore()
    elif b=='sum1':
        head(c,'Today you learned')
        if i==0 and t<q[1]['t0']-.2: g=back(la/.4);c.save();c.translate(960,560);c.scale(max(.01,g),max(.01,g));T(c,'12 nationalities',0,50,190,'#d9541e');c.restore()
        for k,z in enumerate(q[1:]):
            n=z['text'][:-1];g=back((t-z['t0']+.1)/.3);x=275+(k%4)*457;y=318+(k//4)*290
            if g>0:
                now=z['t0']-.1<t<z['t1']+.4;zz=g*(1.07 if now else 1);c.save();c.translate(x,y);c.scale(zz,zz);panel(c,-212,-130,424,264);B.dflag(c,NAT[n],-185,-105,165);head_(c,PAIR[n][0],110,-44,62,t,'laugh' if now else 'happy','#e6eef2');T(c,n,0,104,56 if len(n)<10 else 50,'#d9541e');c.restore()
    elif b=='sum2':
        head(c,'Today you learned')
        for k,(a,z,ex_,who) in enumerate((('We are',"We're",'a team.',(O,A)),('You are',"You're",'Italian.',('It1','It2')),('They are',"They're",'Thai.',('Th1','Th2')))):
            if k>i: continue
            sg=q[k];hf=sg['t0']+(sg['t1']-sg['t0'])*.55;x=350+k*610;g=back((t-sg['t0']+.1)/.3);c.save();c.translate(x,560);c.scale(max(.01,g),max(.01,g));panel(c,-285,-370,570,760);duo(c,{0:'Turkish',1:'Italian',2:'Thai'}[k],-245,-335,490,340,t,frame=False,fl=k>0,who=who);rich(c,a,0,110,92);T(c,ex_,0,190,58,'#d9541e');g2=back((t-hf)/.3)
            if g2>0: c.save();c.translate(0,300);c.scale(g2,g2);rr(c,-235,-68,470,116,34,'#d5f0ea');rich(c,'= '+z,0,22,82);c.restore()
            c.restore()
    elif b in('say0','talk0'):
        ar(520,'open','laugh');g=back(la/.4);c.save();c.translate(1230,480);c.scale(max(.01,g),max(.01,g));panel(c,-480,-230,960,460);T(c,'Now you speak!' if b=='say0' else 'Now answer me!',0,-20,104,'#d9541e');T(c,'Listen and repeat.' if b=='say0' else 'Say it out loud.',0,120,64,'#1d2b45');c.restore()
    elif b in SAY:
        ar(290,'open' if on else 'rest',z=1.1);head(c,'Listen and repeat   %s / 5'%b[-1]);n,w=SAYP[b];panel(c,540,230,800,600);duo(c,n,1380,240,440,560,t,who=w,fl=b!='say5');rich(c,SAY[b],940,540,80 if len(SAY[b])<17 else 74)
        if on: tag(c,'LISTEN',940,370,'#1d2b45')
        else: tag(c,'YOUR TURN!',940,370,'#d9541e');bar(c,620,690,640,u)
    elif b[:4]=='talk':
        ar(290,('wave' if b=='talk1' and t<s['t0']+1.2 else 'open') if on else 'rest','laugh' if b=='talk4' else 'happy',z=1.1);head(c,'Talk to Armin');last=i==len(q)-1
        qx={'talk1':"I'm Turkish. And you?",'talk2':'Are they Japanese?','talk3':'And these two people?','talk4':"They're Canadian!"}[b];pn={'talk2':'Mexican','talk3':'Canadian','talk4':'Canadian'}.get(b)
        if b=='talk3' and t<s['t0']+(s['t1']-s['t0'])*.5 and "They're Mexican" in s['text']: pn='Mexican';qx="They're Mexican."
        x=1180 if not pn else 920;w=1200 if not pn else 820
        panel(c,x-w/2,220,w,240);poly(c,[(x-w/2+15,330),(x-w/2-60,380),(x-w/2+15,400)],'#fffdf7');rich(c,qx,x,372,84 if not pn else 66)
        if pn: duo(c,pn,1390,220,450,600,t)
        if b!='talk4' and last and not on:
            g=back((t-s['t1'])/.35);c.save();c.translate(x,690);c.scale(max(.01,g),max(.01,g));rr(c,-w/2,-170,w,380,44,'#1d2b45');T(c,'YOU',0,-88,46,'#ffd84d')
            if b=='talk1': T(c,"I'm ____________.",0,40,96,'#ffffff')
            elif b=='talk2': T(c,'Yes, they are.',0,5,62,'#ffffff');T(c,"No, they aren't.",0,85,62,'#ffffff')
            else: T(c,"They're _____.",0,40,84,'#ffffff')
            c.restore();bar(c,x-330,835,660,u)
    elif b=='bigtest':
        ar(430,'open','laugh' if i==0 else 'happy');g=back(la/.4);c.save();c.translate(1240,500);c.scale(max(.01,g),max(.01,g));panel(c,-500,-330,1000,660);rr(c,-250,-290,500,84,42,'#d6293a');T(c,'BIG TEST',0,-228,58,'#ffffff');T(c,'20 questions',0,-60,118,'#1d2b45');T(c,'Free. No account.',0,40,54,'#0a8577');k=min(1,max(0,(t-q[-1]['t0']+.1)/.35)) if len(q)>1 else 0
        if k>0: rr(c,-430,110,860,170,40,'#ffd84d',k);T(c,'The link is under the video',0,190,52,'#1d2b45','c',k);y=228+math.sin(t*5)*8;line(c,[(0,y-14),(0,y+22)],'#1d2b45',9);line(c,[(-22,y+4),(0,y+26),(22,y+4)],'#1d2b45',9)
        c.restore()
    elif b=='score':
        ar(420,'open','laugh');g=back(la/.4);c.save();c.translate(1230,520);c.scale(max(.01,g),max(.01,g));panel(c,-500,-270,1000,540);T(c,'Your points',0,-130,66,'#1d2b45');T(c,'? / 5',0,70,190,'#d9541e');T(c,'Write it in the comments!',0,195,58,'#0a8577');c.restore()
# small card with flag and nationality for the words in the dialogue
def smallcard(c,cs,b,t):
    if not cs or b not in('cab','cafe','field','face','ref','full'): return
    x=cs['text'];m=[(x.find(n),n) for n in NAT if n in x]
    if not m or not cs['t0']<=t<=cs['t1']+.5: return
    m.sort();vis=[(p_,n,cs['t0']+(cs['t1']-cs['t0'])*p_/len(x)*.92) for p_,n in m];wide=len(m)>2
    if wide and t>=vis[0][2]-.1: rr(c,40,28,1840,240,40,'#1d2b45',.96)
    for k,(p_,n,a) in enumerate(vis):
        g=back((t-a+.1)/.3)
        if g<=0: continue
        if wide: X,Y,z=210+k*300,150,.68
        else: X,Y,z=1735-(len(m)-1-k)*300,130,(1 if len(m)==1 else .74)
        if len(m)==1: X,Y=1700,160
        c.save();c.translate(X,Y);c.scale(g*z,g*z);rr(c,-190,-126,380,300,30,'#1c2340',.18);rr(c,-190,-134,380,300,30,'#fffdf7');B.dflag(c,NAT[n],-122,-112,244);T(c,n,0,138,58 if len(n)<10 else 50,'#d9541e');c.restore()
def frame(t):
    r=next(q for q in R if q['a']<=t<q['b']);idx=[i for i in r['seg'] if S[i]['t0']-.2<=t];ci=idx[-1] if idx else None;cs=S[ci] if idx else None
    talk=B.env[min(len(B.env)-1,int(t*FPS))];spk=cs['spk'] if cs and t<=cs['t1']+.05 else None;b=r['shot'].split(':')[0];la=t-r['a']
    buf=np.zeros((H,W,4),np.uint8);mk=lambda:cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4)
    if b in LES or b in INS or b in Q:
        sf=mk();c=cairo.Context(sf)
        if b in LES: lesson(c,b,r,t,talk,spk)
        elif b in INS: INS[b](c,r,t)
        else: quiz(c,b,r,t)
    else:
        bgn,cast,_=SH[b];cu=':' in r['shot'];j=R.index(r);u=la/max(.1,r['b']-r['a'])
        def camof(sh):
            if sh=='open:Armin': return (960,500,1.6)
            q=B.cam(sh)
            if ':' in sh:
                if b=='cab': return (q[0],560,1.35)
                return (q[0],max(q[1],566) if b in('cafe','cafe2','full') else min(q[1],600),1.5)
            return q
        cx,cy,z=camof(r['shot']);z*=1+.045*u
        if b=='cafe' and not cu and la>0 and j and R[j-1]['scene']!=r['scene']: z=1.02+.08*u
        if j and R[j-1]['shot'].split(':')[0]==b and R[j-1]['scene']==r['scene']:
            q=camof(R[j-1]['shot']);e=ease(la/.55);z=q[2]*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        if b=='cafe2' and not cu and cs and 'looks at Armin' in cs['text']: e=ease((t-tt('Then everyone looks')-1.9)/.8);cx=cx*(1-e)+1200*e;z=z*(1-e)+1.5*e;cy=cy*(1-e)+566*e
        if b=='cafe' and cu and 0: pass
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        cv2.warpAffine(B.getbg(bgn),np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]]),(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sf=mk();c=cairo.Context(sf);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);tx=cs['text'] if cs else ''
        if b=='open':
            sp=spk==A;person(c,A,960,800,.9,pose='open' if not sp else 'up',mood='wow' if not sp else 'nervous',talk=talk if sp and talk>.1 else 0,t=t,gloves=1)
            if not cu:
                k=(la*.55)%1;x=1500-900*k;y=1150-820*k+300*k*k;ball(c,x,y,95-60*k)
        if b=='taxi': bg.taxi(c,350+la*150,900,t,True,((78,O),(34,A)),1.05,False)
        if b=='cab': pass
        if b=='side':
            for sg,k in((-1,'it'),(1,'br')): pass
        if b=='slip':
            ell(c,1240,925,170,20,'#9fd3e6',.8);ell(c,1290,915,60,8,'#ffffff',.6)
            f0=S[r['seg'][0]]['t1']-.1;X=430+max(0,min(1,(t-r['a'])/(f0-r['a'])))*790
            if t<f0: person(c,E,X,905,1.02,face=1,walk=1,t=t*1.6,mood='happy');gbag(c,X+105,700,.5,.1)
            else:
                k=ease((t-f0)/.4);sp=spk==E;Y=610+k*220-90*math.sin(k*PI);lying(c,E,1230,Y,1.02,-1.42*k,t,mood='wow' if not sp else 'nervous',pose='up' if k<1 else 'open',talk=talk if sp and talk>.1 else 0);gbag(c,1330+400*k,905 if k>=1 else 700+205*k,.6,.5*k*(k<1))
        if b in('cafe2','side','meet','full','end'): bg.chair(c,[p for p in cast if p['n']==E][0]['x'],[p for p in cast if p['n']==E][0]['y']+4,1.02,'#c8453c' if b!='side' and b!='meet' else '#5d8fc9')
        if b=='room':
            c.save();c.restore()
        for p in cast:
            k=dict(p);nm=k.pop('n');X=k.pop('x');Y=k.pop('y');sc=k.pop('s');sp=spk==nm
            if b=='cafe':
                if t>tt("It isn't so easy")-.3 and t<tt('Come! This is our')-.4 and nm==C_: k['mood']='sad';k['pose']='shy';k['face']=1
                if nm in(E,C_) and t<tt('No, Armin. It')-.5: k['mood']='laugh' if 'Our bag' in tx else 'happy'
                if nm==A and 'Two people' in tx and sp: k['pose']='show'
                if nm in(A,O) and 'She is sad' in tx: k['mood']='nervous'
                if nm==E and 'Come' in tx: k['pose']='up'
            if b=='cafe2':
                la2=tt('Then everyone looks')
                if nm==A and t>la2+1.8: k['mood']='wow' if not sp else 'nervous'
                if t>la2-.2 and nm in(C_,): k['face']=1;k['mood']='happy' if t>la2+2 else 'nervous'
                if nm==E and t>la2+1: k['mood']='happy'
                if nm==O and t>la2+1: k['mood']='laugh' if not sp else 'happy'
            if b=='field' and nm in(O,C_): k['mood']='nervous'
            if b=='leo2':
                if cs and cs['scene']==3: k['face']=(-1 if nm==L else 1)
                if nm==L and cs and cs['scene']==5: k['mood']='wow' if t<cs['t0']+2 else 'nervous'
                if nm==C_ and cs and cs['scene']==5: k['mood']='happy'
            if b=='face':
                if nm==A: k['mood']='happy' if (cs and cs['scene']==3) else 'nervous'
                if nm==L and cs and cs['scene']==5: k['mood']='nervous' if t<tt("I'm Italian. And I'm Brazilian")-.3 else 'happy'
                if nm==L and 'I\'m Italian. And' in tx and sp: k['pose']='up'
            if b=='ref' and nm==A and sp: k['mood']='happy'
            if b=='room':
                if nm==A and 'opens the green bag' in tx: k['pose']='shy'
                if nm==A and 'The captain of' in tx: k['pose']='show' if 0 else 'open'
                if nm==A: k['mood']='happy' if 'here today' in tx else 'wow' if t<tt('Leo is our son') else 'nervous'
                if nm in(E,C_) and t>tt('Where are our flags')-.5: k['mood']='happy'
            if b=='side' and nm!=E and t>tt("We're good! We're")-.3: k['mood']='laugh'
            if b=='meet':
                if nm==L:
                    e=max(0,tt('Everyone is quiet')-0+.2-t);m1=cs['t1'] if cs else 0;w0=r['a'];X=1200+max(0,(w0+3.0-t))*190 if r['shot']=='meet' else 1200;k['walk']=1 if X>1201 else 0
                    if t>tt("I'm sorry, too, Papa")-.4: X=960+0;X=1200-250*ease((t-tt("I'm sorry, too, Papa")+.4)/.6);
                    if t>tt('Now I\'m OK')+3: k['mood']='happy'
                    if 'hungry' in tx: k['mood']='laugh' if not sp else 'happy'
                if nm==C_:
                    X=860 if t<tt("I'm sorry, too, Papa")-.9 else 860-560*ease((t-tt("I'm sorry, too, Papa")+.9)/.6);k['face']=1
                    if t>tt("Now I'm OK"): k['mood']='happy'
                if nm==E and t>tt("Now I'm OK")-.3: k['mood']='happy' if 'sorry' not in tx or t>tt("I'm sorry, too") else 'nervous'
            if b=='full':
                if nm==A and sp: k['pose']='up';k['mood']='nervous'
                if nm==A and 'new goalkeeper' in tx: k['mood']='wow'
                if nm!=A and t>tt("No! I'm a teacher!",0)-.2: k['mood']='laugh'
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose'] in('rest','shy'): k['pose']='wave' if re.match('Hello',tx) else 'self' if re.search(r"^(Yes, )?I'm |I am|[Mm]y |sorry",tx) else 'open'
                if b=='cab' and nm==O: k['pose']='open'
                if k['mood']=='wow': k['mood']='happy' if b!='cafe2' else 'nervous'
                if k['mood']=='laugh': k['mood']='happy'
            if b=='leo2' and nm==C_ and cs and cs['scene']==5: nm=E;X=430;Y=950;k.update(sit=True,bandage=1,pose='up',mood='happy',face=1);bg.chair(c,X,Y+4,1.02,'#5d8fc9')
            person(c,nm,X,Y,sc,t=t,**k)
            if (b=='side' or b=='leo2') and nm==E:
                for sg,fk in((-1,'it'),(1,'br')): stick(c,fk,X+sg*130*sc,Y+105-560*sc+math.sin(t*5+(sum((i+3)*ord(ch)*7 for i,ch in enumerate(E))%100)/100*6.28+(0 if sg>0 else 2))*24,215,t,sg*.1,228)
        if b=='cab': bg.cabfg(c,t);gbag(c,960,960,1.15)
        if b=='cafe': gbag(c,970,905,.72)
        if b=='leo2':
            if cs and cs['scene']==5: pass
            else: gbag(c,650,845,.72)
        if b=='room': gbag(c,1010,905,.72,0,t>tt('Armin opens the green bag')+1.2 if any('Armin opens the green' in s['text'] for s in S) else False)
        if b=='meet':
            for sg,fk in((-1,'it'),(1,'br')): stick(c,fk,428,960,190,0,-.05,330 if sg<0 else 485)
        c.restore()
        if b=='taxi':
            g=back((la-.5)/.35)
            if g>0: c.save();c.translate(960,150);c.scale(g,g);rr(c,-370,-72,740,130,50,'#1d2b45');T(c,'Tuesday, 4:00',0,18,84,'#ffd84d');c.restore()
        if b=='ref':
            label(c,'referee',1700,400,62,back((la-.9)/.35) if not cu else 0)
            g=back((t-tt('Half-time!',0,'t1')+1.1)/.35) if 'Half-time' in tx or t>tt('Half-time!',0,'t1') else 0
            if g>0 and r['shot']=='ref' and t<tt('Half-time!',0,'t1')+1: c.save();c.translate(1010,150);c.scale(g,g);rr(c,-330,-90,660,160,50,'#d6293a');T(c,'HALF-TIME',0,24,104,'#ffffff');c.restore()
        if b=='full' and not cu and la<4:
            g=back((la-.6)/.35)
            if g>0: c.save();c.translate(260,110);c.scale(g,g);rr(c,-160,-60,320,112,44,'#1d2b45');T(c,'9:00',0,22,80,'#ffd84d');c.restore()
        if b=='end':
            g=back((t-tt('Next lesson')+.1)/.4)
            if g>0: c.save();c.translate(960,130);c.scale(g*.78,g*.78);rr(c,-760,-130,1520,260,40,'#1d2b45');T(c,'NEXT: LESSON 4 OF 40',0,-55,42,'#ffd84d');T(c,'Names and phone numbers',0,55,92,'#ffffff');c.restore()
            else: rr(c,330,40,1260,190,60,'#1d2b45');T(c,"I'm Turkish. And YOU?",960,168,96,'#ffd84d')
        smallcard(c,cs,b,t)
        if b=='face' and cs and 'looks at the two flags' in cs['text']:
            for k_,f_ in((0,'it'),(1,'br')): B.dflag(c,f_,1330+k_*290,60,250)
    if ci is not None and b not in Q and (b not in LES or b=='teach1') and b not in PC and t<=cs['t1']+.8 and not(SPL[0]<t<SPL[1]): B.caption(c,ci,t)
    if b not in LES and b not in Q and b not in('leo','shirt','photo','memory'): 
        if not(cs and cs['scene']==4): hud(c,t)
    splash(c,t)
    if t>TOT-.8: rr(c,0,0,W,H,0,'#ffffff',min(1,(t-TOT+.8)/.7))
    sf.finish();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        os.makedirs('st',exist_ok=True)
        for t in sys.argv[2:]: cv2.imwrite(f'st/{float(t):07.2f}.jpg',frame(float(t))[:,:,:3])
    else:
        k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 22 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):
            p.stdin.write(frame(f/FPS).tobytes())
            if f%900==0: print(k,f,b,flush=True)
        p.stdin.close()
        if p.wait()==0: os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4');print(k,'OK',flush=True)
