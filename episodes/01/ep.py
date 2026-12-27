import sys,re,math,subprocess,os,numpy as np,cv2
import cairocffi as cairo
import rig,bg,base as B
from rig import *
from bg import T,txt
S=B.S;R=B.R;TOT=B.TOT;W,H,FPS=1920,1080,30;ease,back=B.ease,B.back
B.NW={'Im','am','are','Are','Am','Youre','youre','arent','I'}
B.CW=set(B.CN)|set()
ST=['jp','br','ca','it','mx','pl','es','th','gb','us'];SN=['Japan','Brazil','Canada','Italy','Mexico','Poland','Spain','Thailand','the UK','the US']
P=lambda n,x,y=870,s=1,face=0,pose='rest',mood='happy',**k:dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,**k)
A='Armin'
bs=[P('x4',700,850,.8,0,sit=True),P('x9',930,850,.8,0,sit=True),P('Rosa',1240,870,.92,-1,'desk','serious',sit=True),P('x15',1760,850,.8,0,sit=True)]
SH=dict(
 open=('baggage',[P(A,960,900,1.08,0,'desk','happy')],(960,520,1.25)),
 shock=('baggage',[P(A,960,900,1.08,0,'up','wow')],(960,430,1.55)),
 carousel=('baggage',[P(A,800,920,1.08,0)],(960,560,1.1)),
 shock2=('baggage',[P(A,960,900,1.08,0,'shy','nervous')],(960,430,1.5)),
 yuki=('hallA',[P(A,640,880,1,1),P('Yuki',1150,880,1,-1)],None),
 adam=('hallB',[P(A,640,880,1,1),P('Adam',1130,880,1.02,-1,'rest','serious')],None),
 desk=('infodesk',[P('Ana',1190,870,.98,-1,'desk',legs=False),P(A,560,900,1.02,1,'open','nervous')],None),
 run=('hallA',[P(A,300,900,1.05,1,'open','nervous',walk=1)],None),
 busgo=('street',[],None),
 bus=('businside',bs+[P(A,400,980,1.12,1,'rest','nervous')],None),
 nose=('businside',[dict(p,mood='happy' if p['n']=='Rosa' else 'laugh') for p in bs]+[P(A,400,980,1.12,1,'rest','wow')],None),
 end=('plain',[P('Yuki',330,950,1,1,'wave'),P('Ana',620,950,1,1,'open','laugh'),P(A,960,985,1.15,0,'wave','laugh',nose=True),P('Rosa',1300,950,1,-1,'wave',nose=True),P('Adam',1600,950,.98,-1,'open','happy',nose=True)],None))
B.SH=SH
for s in S: s['card']=None
last=None
for s in S:
    m=[w for w in re.findall(r'\w+',s['text']) if w in B.CN];k=(s['scene'],s['shot'].split(':')[0])
    if m and s['scene'] in(1,2,3,4,6) and s['shot'] not in('stickers',) and "isn't" not in s['text'] and s['text']!='Argentina?': last=(m[-1],k,s['t0'])
    s['card']=(last[0],last[2]) if last and last[1]==k and s['t0']-last[2]<7 else None
def tt(sub,n=0,k='t0'): return [s for s in S if sub in s['text']][n][k]
# story clock
KP=[(tt('It is two forty'),40),(tt('A young woman'),44),(tt('That man has'),48),(tt('very tall'),49),(tt('very, very sorry'),53),(tt('It is two fifty-five'),55),(tt('Run, Armin'),57),(tt('Two fifty-eight'),58),(tt('Two fifty-nine'),59),(tt("Three o'clock"),60)]
def clock(t):
    m=40
    for a,v in KP:
        if t>=a: m=v
    for (a,v),(b,w) in zip(KP,KP[1:]):
        if a<=t<b: m=v+int((w-v)*(t-a)/(b-a))
    return m
def hud(c,t):
    if not(KP[0][0]+2.8<t<tt('Armin is on the bus')-.4): return
    m=clock(t);h='2:%02d'%m if m<60 else '3:00';hot=m>=55;p=1+(.05*math.sin(t*9) if hot else 0)
    c.save();c.translate(170,72);c.scale(p,p);rr(c,-142,-44,284,88,44,'#d6293a' if hot else '#1d2b45',.95);ell(c,-98,0,27,27,'#ffffff');line(c,[(-98,-15),(-98,0),(-87,7)],'#1d2b45',5);T(c,h,26,20,56,'#ffffff');c.restore()
    T(c,'Bus 3:00',170,152,30,'#d6293a' if hot else '#1d2b45')
def card(c,k,t0,t,dx=0):
    u=back((t-t0+.05)/.4)
    if u<=0:return
    nm=B.NAMES.get(k,k);z=54 if len(nm)<8 else 42;c.save();c.translate(1650+dx,150);c.scale(u,u);c.translate(-1650,-150)
    rr(c,1410,46,480,184,26,'#1c2340',.18);rr(c,1410,40,480,184,26,'#fffdf7',.98);B.dflag(c,B.CN[k][0],1430,64,182);T(c,nm,1756,150,z,'#d9541e');c.restore()
def wood(c):
    c.set_source_rgb(*rgb('#8fb8c9'));c.paint()
    for i in range(12): rr(c,0,i*92,1920,3,0,'#7fa9bb',.7)
def shoe(c,x,y,s,fl=1):
    c.save();c.translate(x,y);c.scale(s*fl,s);rr(c,-150,-20,310,46,22,'#ffffff');c.new_path();c.move_to(-145,-15);c.line_to(-140,-120);c.curve_to(-90,-140,-50,-130,-30,-95);c.curve_to(30,-120,150,-130,160,-15);c.close_path();col(c,'#d92f36');c.fill();ell(c,105,-60,46,40,'#ef5a5a')
    for q in range(3): line(c,[(-48+q*26,-108+q*6),(-28+q*26,-74+q*3)],'#ffe08a',9)
    c.restore()
def chicken(c,x,y,s,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);line(c,[(-22,90),(-30,165)],'#e88a2a',12);line(c,[(18,90),(24,165)],'#e88a2a',12)
    ell(c,0,40,56,72,'#f7cf3d');rr(c,-22,-120,44,130,22,'#f7cf3d');ell(c,0,-120,36,36,'#f7cf3d')
    for q in(-18,0,18): ell(c,q,-158,13,16,'#d92f36')
    poly(c,[(-14,-112),(14,-112),(0,-84)],'#e88a2a');ell(c,-14,-128,8,8,'#ffffff');ell(c,14,-128,8,8,'#ffffff');ell(c,-13,-127,4,4,'#222222');ell(c,13,-127,4,4,'#222222');ell(c,-50,40,16,40,'#e8b92c');ell(c,50,40,16,40,'#e8b92c');c.restore()
def openbag(c,lid=1):
    rr(c,400,90,1120,390*lid,40,'#23262f');rr(c,430,115,1060,max(4,350*lid),26,'#b7a98f')
    rr(c,380,470,1160,520,44,'#1c2340',.25);rr(c,380,455,1160,520,44,'#2c2f3a');rr(c,416,490,1088,450,28,'#d9ccb4')
def inserts(c,b,r,t):
    s0=S[r['seg'][0]];wood(c)
    if b=='inside':
        d=(s0['t1']-s0['t0']);openbag(c)
        def pop(k): return back((t-s0['t0']-d*k)/.35)
        g=pop(.17)
        if g>0: c.save();c.translate(690,800);c.scale(g,g);shoe(c,-60,-20,1.05);shoe(c,20,110,1.05);c.restore()
        g=pop(.5)
        if g>0: ell(c,1060,700,78*g,78*g,'#e02b2b');ell(c,1036,672,20*g,17*g,'#ffffff',.8)
        g=pop(.78)
        if g>0: chicken(c,1330,700,1.15*g,.2+.12*math.sin(t*12))
    elif b=='cheese':
        openbag(c)
        for i,(x,y) in enumerate(((560,760),(800,700),(1040,770),(1290,710),(680,890),(940,890),(1210,890))):
            g=back((t-r['a']-.05-i*.12)/.35)
            if g>0:
                c.save();c.translate(x,y);c.scale(g*1.25,g*1.25);poly(c,[(-100,30),(100,30),(100,-20)],'#f4c03c');poly(c,[(-100,30),(100,-20),(60,-52)],'#fbd96a');poly(c,[(-100,30),(100,30),(100,64),(-100,64)],'#e8ab2c')
                for a,b_,q in((-30,46,11),(30,44,14),(74,8,9),(66,50,8)): ell(c,a,b_,q,q*.8,'#cf9220')
                c.restore()
    elif b in('clock1','clock2'):
        c.set_source_rgb(*rgb('#dbe7ee'));c.paint();m=clock(t) if b=='clock2' else 40;cx,cy=620,470
        if b=='clock2': m=55
        ell(c,cx,cy+14,340,340,'#1c2340',.2);ell(c,cx,cy,340,340,'#1d2b45');ell(c,cx,cy,306,306,'#fffdf7')
        a0=-PI/2+m/60*2*PI
        c.new_path();c.move_to(cx,cy);c.arc(cx,cy,290,a0,1.5*PI);c.close_path();col(c,'#f2b632' if b=='clock1' else '#e0483c',.55);c.fill()
        for i in range(12): an=i*PI/6-PI/2;T(c,str(i or 12),cx+math.cos(an)*250,cy+math.sin(an)*250+20,58,'#1d2b45')
        ah=-PI/2+(2+m/60)/12*2*PI;line(c,[(cx,cy),(cx+150*math.cos(ah),cy+150*math.sin(ah))],'#1d2b45',20);line(c,[(cx,cy),(cx+225*math.cos(a0),cy+225*math.sin(a0))],'#1d2b45',12);sa=t*2*PI/60*6;line(c,[(cx,cy),(cx+235*math.sin(sa),cy-235*math.cos(sa))],'#e0483c',5);ell(c,cx,cy,17,17,'#1d2b45')
        T(c,'2:%02d'%m,1420,330,190,'#1d2b45' if b=='clock1' else '#d6293a');c.save();c.translate(1420,690);c.scale(.68,.68);bg.bus(c,0,0,0,0);c.restore();T(c,'Bus: 3:00',1420,790,70,'#1d2b45')
    elif b in('stickers','newsticker'):
        c.save()
        if b=='newsticker': c.translate(960,20);c.scale(.84,.84);c.translate(-960,-20)
        rr(c,190,60,1540,900,70,'#1c2340',.25);rr(c,190,45,1540,900,70,'#2c2f3a')
        for q in range(6): rr(c,300+q*250,80,10,830,5,'#ffffff',.06)
        for i,k in enumerate(ST):
            x=285+(i%4)*355;y=[90,365,640][i//4]
            if i>=8: x=285+(i-8)*355
            g=1 if b=='newsticker' else back((t-S[r['seg'][i]]['t0']+.05)/.3) if i<len(r['seg']) else 0
            if g>0:
                now=b=='stickers' and S[r['seg'][i]]['t0']-.05<=t<S[r['seg'][i]]['t1']+.3
                c.save();c.translate(x+140,y+120);c.rotate([-.06,.05,-.03,.07,.05,-.05,.04,-.06,.03,-.04][i]);z=g*(1.13 if now else 1);c.scale(z,z);rr(c,-140,-118,280,246,24,'#ffffff');B.dflag(c,k,-112,-102,224);T(c,SN[i][0].upper()+SN[i][1:],0,112,40,'#d9541e');c.restore()
        if b=='newsticker':
            u=(t-tt('Turkey! Welcome')+.15 if any('Turkey! Welcome' in q['text'] for q in S) else t-tt('Now it is')-1.6)/.4
            x,y=1175,760
            c.new_path();rr(c,x-150,y-125,300,255,26);col(c,'#ffffff',.5);c.set_dash([18,14]);c.set_line_width(6);c.stroke();c.set_dash([])
            if u>0:
                z=1+1.6*(1-ease(u));c.save();c.translate(x,y);c.rotate(.05);c.scale(z,z);rr(c,-150,-125,300,258,24,'#ffffff');B.dflag(c,'tr',-120,-108,240);T(c,'Turkey',0,116,46,'#d9541e');c.restore()
                if u>1:
                    for a in range(12): an=a*PI/6;q=min(1,(u-1)/1.5);line(c,[(x+math.cos(an)*(190+40*q),y+math.sin(an)*(165+40*q)),(x+math.cos(an)*(225+50*q),y+math.sin(an)*(200+50*q))],'#ffd84d',10,1-q)
        c.restore()
_=0
Q={'quiz1':('Where is Rosa from?',['Spain','Argentina','Mexico'],1,['es','ar','mx']),'quiz2':('Are you from Japan?  Yes, I ___.',['is','are','am'],2,None),'quiz3':('Where ___ you from?',['are','am','is'],0,None),'quiz4':('You ___ from Poland.',['am','is','are'],2,None),'quiz5':("Are you a clown?  No, I'm ___.",['not','no','are'],0,None)}
def quiz(c,b,r,t):
    q,op,an,fl=Q[b];a,z=S[r['seg'][0]],S[r['seg'][-1]];bg.plain(c,'#ffe3a8','#fff6df')
    rr(c,140,70,1640,300,44,'#1d2b45');T(c,'TEST  %s / 5'%b[-1],960,150,46,'#ffd84d');T(c,q,960,280,92 if len(q)<26 else 74,'#ffffff');dn=t>=z['t0']-.05
    for i,o in enumerate(op):
        x=170+i*540;g=back((t-r['a']-.5-i*.2)/.35)
        if g<=0: continue
        c.save();c.translate(x+250,600);w=1.07 if dn and i==an else 1;c.scale(g*w,g*w);cl='#ffffff' if not dn else ('#2f9e63' if i==an else '#e9e4da')
        rr(c,-250,-150,500,310,40,'#1c2340',.15);rr(c,-250,-160,500,310,40,cl);tc='#1d2b45' if not dn else ('#ffffff' if i==an else '#b0a898')
        if fl: B.dflag(c,fl[i],-95,-135,190);T(c,o,0,105,64,tc)
        else: T(c,o,0,30,120,tc)
        c.restore()
    if not dn:
        t1=S[r['seg'][-2]]['t1'];u=(t-t1)/(z['t0']-t1-.05)
        if u>0: rr(c,460,850,1000,34,17,'#e8d3a0');rr(c,460,850,max(34,1000*(1-u)),34,17,'#e0483c');T(c,str(max(1,math.ceil((1-u)*4))),1540,888,72,'#e0483c')
SPL=(tt('in twenty minutes','0'=='1','t1')+.35,tt('This is Armin')-.35)
def splash(c,t):
    a,b=SPL
    if not a<t<b: return
    u=ease((t-a)/.3);v=ease((t-(b-.3))/.3);x0=W*v;x1=W*u;c.save();c.rectangle(x0,0,max(1,x1-x0),H);c.clip();rr(c,0,0,W,H,0,'#1f7f8c');ell(c,1560,640,430,430,'#2a94a2');bag(c,1530,1000,3.4,'#2c2f3a',ST)
    rr(c,130,190,640,88,44,'#ffd84d');T(c,'LESSON 1 OF 40  |  A1',450,250,46,'#1d2b45');T(c,"Armin's A1 English Course",130,1010,44,'#ffffff','l');T(c,'The Wrong',130,470,150,'#ffffff','l');T(c,'Suitcase',130,640,150,'#ffffff','l');T(c,'Countries',130,780,62,'#ffd84d','l');T(c,'I am / You are',130,860,62,'#ffd84d','l');c.restore()
LES=('sum1','sum2','sum3','say0','say1','say2','say3','say4','say5','talk0','talk1','talk2','talk3','score','bigtest')
SAY={'say1':'Where are you from?','say2':"I'm from Turkey.",'say3':'Are you from Spain?','say4':"No, I'm not.",'say5':'Yes, I am!'}
FL12=ST+['ar','tr'];FN12=['Japan','Brazil','Canada','Italy','Mexico','Poland','Spain','Thailand','The UK','The US','Argentina','Turkey']
def rich(c,s,x,y,z,al=1):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);sp=z*.28;ws=s.split();wd=[c.text_extents(w)[4] for w in ws];xx=x-(sum(wd)+sp*(len(ws)-1))/2
    for w,d in zip(ws,wd): T(c,w,xx,y,z,B.color(w),'l',al);xx+=d+sp
def panel(c,x,y,w,h): rr(c,x,y+10,w,h,44,'#1c2340',.16);rr(c,x,y,w,h,44,'#fffdf7')
def tag(c,s,x,y,bgc,fc='#ffffff',w=420): rr(c,x-w/2,y-52,w,76,38,bgc);T(c,s,x,y+3,42,fc)
def head(c,s): rr(c,460,44,1000,104,52,'#1d2b45');T(c,s,960,116,56,'#ffd84d')
def bar(c,x,y,w,u): rr(c,x,y,w,30,15,'#d8e6e4');rr(c,x,y,max(30,w*(1-u)),30,15,'#2f9e63')
def lesson(c,b,r,t,talk,spk):
    q=[S[i] for i in r['seg']];i=max([k for k,s in enumerate(q) if s['t0']-.15<=t] or [0]);s=q[i];la=t-r['a'];on=t<=s['t1']+.05
    nxt=next((z['t0'] for z in S if z['t0']>s['t0']+.01),TOT);u=min(1,max(0,(t-s['t1'])/max(.1,nxt-s['t1']-.3)))
    bg.plain(c,'#cfe8ec','#fdf6e3')
    ar=lambda x=430,pose='open',mood='happy',f=1:person(c,A,x,1010,1.15,face=f,pose=pose,mood=mood,talk=talk if spk==A and talk>.1 else 0,t=t)
    if b=='sum1':
        head(c,'Today you learned')
        for k,(f,n) in enumerate(zip(FL12,FN12)):
            g=back((la-.5-k*.17)/.3);x=330+(k%4)*420;y=300+(k//4)*270
            if g>0: c.save();c.translate(x,y);c.scale(g,g);panel(c,-165,-110,330,236);B.dflag(c,f,-84,-92,168);T(c,n,0,96,42,'#d9541e');c.restore()
    elif b=='sum2':
        head(c,'Today you learned');me=i==0
        ar(420,'self' if me else 'point','happy',0 if me else 1);person(c,'Yuki',1500,990,1.12,face=-1 if not me else 0,pose='rest',mood='happy',t=t)
        x=960;panel(c,640,250,640,560)
        for k,(a,z) in enumerate((('I am',"I'm"),('You are',"You're"))):
            if k>i: continue
            sg=q[k];y=400+k*260;half=sg['t0']+(sg['t1']-sg['t0'])*.42;g=back((t-sg['t0']+.1)/.3)
            if g>0: c.save();c.translate(x,y-20);c.scale(g,g);rich(c,a,-170,20,60);c.restore()
            g=back((t-half)/.3)
            if g>0: c.save();c.translate(x,y-20);c.scale(g,g);T(c,'=',12,20,60,'#1d2b45');rich(c,z,175,20,60);c.restore()
            if k==0 and i: line(c,[(700,510),(1220,510)],'#e4dccb',5)
    elif b=='sum3':
        head(c,'How do you make a question?');panel(c,230,250,1460,640);mv=ease((t-q[0]['t1']-.15)/.7);qq=mv>=1
        T(c,'A sentence',960,350,46,'#7c869c') if mv<.5 else T(c,'A question',960,350,46,'#7c869c')
        X0,X1=560,860;y=590;hop=120*math.sin(PI*mv)
        for wd_,xa,xb,sg,w,cl in (('You','l','r',-1,250,'#1d2b45'),('are','r','l',1,250,'#0a8577')):
            xx=(X0*(1-mv)+X1*mv) if wd_=='You' else (X1*(1-mv)+X0*mv)
            w_=(wd_.lower() if wd_=='You' else 'Are') if mv>.5 else wd_
            yy=y+sg*hop;rr(c,xx-w/2,yy-95,w,150,30,cl);T(c,w_,xx,yy+8,96,'#ffffff')
        rr(c,1010,y-95,560,150,30,'#f3e3d3');T(c,'from Japan'+('?' if mv>.5 else '.'),1290,y+6,78,'#d9541e')
        if qq: T(c,'Change the two words!',960,800,54,'#0a8577')
    elif b in('say0','talk0'):
        ar(520,'open','laugh');g=back(la/.4)
        c.save();c.translate(1230,480);c.scale(max(.01,g),max(.01,g));panel(c,-480,-230,960,460);T(c,'Now you speak!' if b=='say0' else 'Now answer me!',0,-20,104,'#d9541e');T(c,'Listen and repeat.' if b=='say0' else 'Say it out loud.',0,120,64,'#1d2b45');c.restore()
    elif b in SAY:
        ar(400,'open' if on else 'rest');head(c,'Listen and repeat   %s / 5'%b[-1]);panel(c,700,290,1120,480);rich(c,SAY[b],1260,540,86)
        if on: tag(c,'LISTEN',1260,390,'#1d2b45')
        else: tag(c,'YOUR TURN!',1260,390,'#d9541e');bar(c,860,670,800,u)
    elif b in('talk1','talk2','talk3'):
        ar(400,('wave' if b=='talk1' and t<s['t0']+1.2 else 'open') if on else 'rest','laugh' if b=='talk3' else 'happy');head(c,'Talk to Armin')
        qx={'talk1':'Where are you from?','talk2':'Are you a student?','talk3':'Nice to meet you!'}[b]
        panel(c,700,220,1120,240);poly(c,[(715,330),(640,380),(715,400)],'#fffdf7');rich(c,qx,1260,372,88)
        if b!='talk3' and not on:
            g=back((t-s['t1'])/.35);c.save();c.translate(1260,690);c.scale(max(.01,g),max(.01,g));rr(c,-560,-170,1120,380,44,'#1d2b45');T(c,'YOU',0,-88,46,'#ffd84d')
            if b=='talk1': T(c,"I'm from ______.",0,40,92,'#ffffff')
            else: T(c,'Yes, I am.',-275,40,76,'#ffffff');T(c,'/',0,40,76,'#ffd84d');T(c,"No, I'm not.",285,40,76,'#ffffff')
            c.restore();bar(c,860,825,800,u)
    elif b=='bigtest':
        ar(430,'open','laugh' if i==0 else 'happy');g=back(la/.4);c.save();c.translate(1240,500);c.scale(max(.01,g),max(.01,g));panel(c,-500,-330,1000,660);rr(c,-250,-290,500,84,42,'#d6293a');T(c,'BIG TEST',0,-228,58,'#ffffff');T(c,'20 questions',0,-60,118,'#1d2b45');T(c,'Free. No account.',0,40,54,'#0a8577')
        k=min(1,max(0,(t-q[1]['t0']+.1)/.35)) if len(q)>1 else 0
        if k>0: rr(c,-430,110,860,170,40,'#ffd84d',k);T(c,'The link is under the video',0,190,52,'#1d2b45','c',k);y=228+math.sin(t*5)*8;line(c,[(0,y-14),(0,y+22)],'#1d2b45',9);line(c,[(-22,y+4),(0,y+26),(22,y+4)],'#1d2b45',9)
        c.restore()
    elif b=='score':
        ar(420,'open','laugh');g=back(la/.4);c.save();c.translate(1230,520);c.scale(max(.01,g),max(.01,g));panel(c,-500,-270,1000,540);T(c,'Your points',0,-130,66,'#1d2b45');T(c,'? / 5',0,70,190,'#d9541e');T(c,'Write it in the comments!',0,195,58,'#0a8577');c.restore()
INS=('inside','cheese','clock1','clock2','stickers','newsticker')
def frame(t):
    r=next(q for q in R if q['a']<=t<q['b']);idx=[i for i in r['seg'] if S[i]['t0']-.2<=t];ci=idx[-1] if idx else None;cs=S[ci] if idx else None
    talk=B.env[min(len(B.env)-1,int(t*FPS))];spk=cs['spk'] if cs and t<=cs['t1']+.05 else None;b=r['shot'].split(':')[0]
    buf=np.zeros((H,W,4),np.uint8);mk=lambda:cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4);la=t-r['a']
    if b in LES: sf=mk();c=cairo.Context(sf);lesson(c,b,r,t,talk,spk)
    elif b in INS or b in Q:
        sf=mk();c=cairo.Context(sf);inserts(c,b,r,t) if b in INS else quiz(c,b,r,t)
    else:
        bgn,cast,_=SH[b];cm=B.cam(r['shot']);j=R.index(r);u=la/max(.1,r['b']-r['a']);z=cm[2]*(1+.04*u);cx,cy=cm[0],cm[1]
        if ':' in r['shot']: cy=min(cy,540 if b not in('bus','nose') else 560);z=1.45*(1+.03*u)
        if b in('bus','nose') and r['shot'].endswith('Armin'): cy=600;cx=560
        if b in('bus','nose') and r['shot'].endswith('Rosa'): cy=600;cx=1190
        if b=='adam': cy=430
        if b=='shock': z=1.55+.25*(1-ease(la/.25))
        if j and R[j-1]['shot'].split(':')[0]==b:
            q=B.cam(R[j-1]['shot']);e=ease(la/.55);q=(q[0],430 if b=='adam' else min(q[1],540),1.45 if ':' in R[j-1]['shot'] else q[2]);z=q[2]*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        if b=='run': cx=960
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        ox=0
        if b=='run':
            src=B.getbg(bgn);sh=int(la*900)%2880;src=np.roll(src,-sh,1);src=np.ascontiguousarray(src)
        else: src=B.getbg(bgn)
        cv2.warpAffine(src,np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]]),(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sf=mk();c=cairo.Context(sf);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z)
        if b=='busgo':
            go=tt('Stop! Please')-.9;stp=tt('The bus stops');mv=go<t<stp
            pos=1050 if t<go else 1050+260*ease((min(t,stp)-go)/(stp-go))
            bg.bus(c,pos,890,t,mv,1 if t<tt("The bus doors",0)+1.1 else 0)
            ax=150+min(1,(t-r['a'])/(stp-r['a']))*430
            if 'Stop' in cs['text'] if cs else False: pose='up'
            else: pose='open'
            person(c,A,ax,960,1.0,face=1,pose=pose if t<stp else 'rest',mood='nervous' if t<stp else 'happy',talk=talk if spk==A and talk>.1 else 0,t=t,walk=1 if t<stp else 0)
            bag(c,ax-125,965,.8,flags=ST)
        if b=='carousel': bag(c,1060,925,1.25,flags=ST)
        if b=='yuki': bag(c,500,890,1.0,flags=ST);bag(c,1300,890,1.0)
        if b=='adam': bag(c,500,890,1.0,flags=ST);bag(c,1330,890,1.08)
        if b=='desk': bag(c,400,910,1.0,flags=ST)
        if b in('bus','nose'): bag(c,240,990,1.05,flags=None if 0 else ST);bag(c,1460,800,.95)
        for p in cast:
            k=dict(p);nm=k.pop('n');X=k.pop('x');Y=k.pop('y');sc=k.pop('s');sp=spk==nm;tx=cs['text'] if cs else ''
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose']=='rest' or (k['pose']=='desk' and nm=='Ana'): k['pose']='wave' if re.match('Hi|Hello|Excuse',tx) else 'self' if re.search(r"I'm |[Mm]y ",tx) else 'open'
                if k['mood']=='wow' and b!='shock': k['mood']='happy'
            if b=='shock' and cs and cs['spk']=='N': k['mood']='nervous';k['pose']='shy'
            if b=='carousel' and spk==A: k['mood']='nervous'
            if b=='yuki' and nm==A and 'OK' not in tx: k['mood']='nervous' if t<tt("I'm sorry. Where") else 'happy'
            if b=='yuki' and nm=='Yuki' and ('clown?' in tx): k['mood']='wow'
            if b=='yuki' and 'That man' in tx and nm=='Yuki': k['pose']='point';k['face']=1
            if b=='adam' and nm==A: k['mood']='nervous'
            if b=='desk' and nm=='Ana' and 'Run' in tx: k['pose']='up';k['mood']='wow'
            if b=='run': X=880+math.sin(t*2)*60
            if b=='bus' and 'takes the red' in tx and nm=='Rosa': k['pose']='desk'
            if b=='nose' and nm=='Rosa':
                k['nose']=True;k['pose']='open' if t<tt("I'm Rosa. And")-.3 else ('self' if sp else 'desk');k['mood']='laugh' if not sp else 'happy'
            if b=='nose' and nm==A:
                k['mood']='wow' if t<tt('Everyone laughs')-.4 else 'laugh' if t<tt("I'm Rosa. And") else 'happy'
                if t>tt('your boss')+1: k['mood']='sad' if 'Oh no' in tx else 'wow';k['blush']=1
            person(c,nm,X,Y,sc,t=t,**k)
        if b=='run': bag(c,740+math.sin(t*2)*60,905+math.sin(t*14)*4,.95,flags=ST)
        if b=='open':
            rr(c,560,720,800,40,14,'#6b4a34');rr(c,600,750,720,200,0,'#59402f');l=ease((la-.5)/.8)
            rr(c,760,720-190*l,400,max(6,190*l),20,'#23262f');rr(c,778,734-190*l if l>.2 else 716,364,max(2,160*l),12,'#b7a98f')
            rr(c,740,618,440,116,18,'#2c2f3a')
            for i,k_ in enumerate(ST[:7]): B.dflag(c,k_,762+i*58,655+(i%2)*18,46)
            if l>0:
                for a in range(5): line(c,[(860+a*50,600-60*l),(840+a*60,540-90*l)],'#ffd84d',7,.8*l)
        if b=='desk': bg.deskfg(c,t)
        if b=='shock2':
            for i in range(3):
                g=back((la-.4-i*.25)/.3)
                if g>0: T(c,'?',1160+i*105,340-i*50+math.sin(t*3+i)*10,130*g,'#e0483c')
        c.restore()
        if b=='run':
            for i in range(14): y=(i*173)%800+60;x=(i*631-t*2600)%2400-300;line(c,[(x,y),(x+170,y)],'#ffffff',5,.55)
        if b=='end':
            g=back((t-tt('Next time')+.1)/.4)
            if g>0:
                c.save();c.translate(960,130);c.scale(g*.78,g*.78);rr(c,-620,-130,1240,260,40,'#1d2b45');T(c,'NEXT: LESSON 2 OF 40',0,-55,42,'#ffd84d');T(c,'Who is the teacher?',0,55,92,'#ffffff');c.restore()
            else: T(c,'Where are YOU from?',960,200,120,'#1f4f9c')
        if cs and cs.get('card'): card(c,*cs['card'],t,-1050 if b=='adam' else 0)
    if ci is not None and b not in Q and b not in LES and b!='stickers' and t<=cs['t1']+.8 and not(SPL[0]<t<SPL[1]): B.caption(c,ci,t)
    hud(c,t) if b not in('clock1','clock2','stickers') else None
    if b in Q or b in('stickers',) or t<KP[0][0]: pass
    splash(c,t)
    if t>TOT-.8: rr(c,0,0,W,H,0,'#ffffff',min(1,(t-TOT+.8)/.7))
    sf.finish();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        for t in sys.argv[2:]: cv2.imwrite(f'st/{float(t):07.2f}.jpg',frame(float(t))[:,:,:3])
    else:
        k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 20 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(frame(f/FPS).tobytes())
        p.stdin.close()
        if p.wait()==0: os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4');print(k,'OK',flush=True)
