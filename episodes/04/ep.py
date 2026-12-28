import sys,re,math,subprocess,os,random,numpy as np,cv2
import cairocffi as cairo
import rig,bg,base as B
from rig import *
from bg import T,txt
from parts import *
S=B.S;R=B.R;TOT=B.TOT;W,H,FPS=1920,1080,30;ease,back=B.ease,B.back
B.CW={'name','names','phone','number','numbers','email','emails','address','addresses','first','family'};B.NW={'spell','repeat','How','Whats'}
for s in S: s['card']=None
A='Armin';G='Grace'
def tt(sub,n=0,k='t0'): return [s for s in S if sub in s['text']][n][k]
def sh0(name,k='t0'): return [s for s in S if s['shot']==name][0][k]
P=lambda n,x,y=900,s=1,face=0,pose='rest',mood='happy',who=None,**k:dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,who=who or n,**k)
SH=dict(
 home=('flat',[P(A,1130,985,1.12,1)],(960,560,1.04)),
 house=('parkstreet',[P(G,700,975,1.02,1)],(960,560,1.05)),
 face=('parkstreet',[P(G,620,985,1.1,1),P(A,1240,985,1.1,-1,who='ArminS')],(930,590,1.12)),
 farm=('farm',[P('Omar',190,930,.9,1),P('Rosa',400,935,.9,1),P('Yuki',1790,935,.92,-1,who='YukiP'),P(G,1560,960,1.0,-1,who='GraceP'),P('Liam',820,985,1.06,1,who='Groom'),P('Hanna',1050,990,1.06,-1,who='Bride'),P(A,1330,985,1.05,-1,who='ArminB')],(960,560,1.05)),
 end=('farm',[P('Omar',190,930,.9,1,'wave','laugh'),P('Rosa',400,935,.9,1,'open','laugh'),P('Yuki',1790,935,.92,-1,'wave','laugh',who='YukiP'),P(G,1560,960,1.0,-1,'wave','laugh',who='GraceP'),P('Liam',680,985,1.04,1,'wave','laugh',who='Groom'),P('Hanna',900,990,1.04,-1,'open','laugh',who='Bride'),P(A,1230,990,1.08,0,'wave','laugh',who='ArminB')],None))
B.SH=SH
def field_(c,name='field'):
    s_=cairo.ImageSurface.create_for_data(memoryview(B.getbg(name).copy().data).cast('B'),cairo.FORMAT_RGB24,2880,1620,2880*4);c.save();c.scale(1/1.5,1/1.5);c.set_source_surface(s_);c.paint();c.restore()
def head_(c,n,x,y,r,t=0,mood='happy',bgc='#ffffff',talk=0):
    """round picture of one face"""
    ell(c,x,y+5,r+7,r+7,'#1c2340',.16);ell(c,x,y,r+7,r+7,'#ffffff');c.save();c.new_path();c.arc(x,y,r,0,2*PI);c.clip();col(c,bgc);c.paint();s=r/118;person(c,n,x,y+478*s*K[n][6],s,mood=mood,t=t,legs=False,talk=talk);c.restore()
def stopbar(c,la): rr(c,690,34,540,92,46,'#d6293a');rr(c,735,56,14,48,4,'#ffffff');rr(c,760,56,14,48,4,'#ffffff');T(c,'STOP AND LOOK',990,98,50,'#ffffff')
# ---- small tools ----
def tk_(t): return B.env[min(len(B.env)-1,int(t*FPS))]
def frac(s,sub):
    """time at which a part of a line is spoken (by position in the text)"""
    w=lambda x:sum(4 if ch.isdigit() else 3 if re.match('[A-Z]',ch) and i+1<len(x) and x[i+1]=='-' else 1 for i,ch in enumerate(x))
    k=s['text'].index(sub);return s['t0']+(s['t1']-s['t0'])*w(s['text'][:k])/w(s['text'])
def rain(c,x,y,w,h,t,n=70,a=.4):
    c.save();c.rectangle(x,y,w,h);c.clip()
    for i in range(n):
        v=1100+(i*53)%500;X=x+(i*137.5)%w;Y=y+((i*211)+t*v)%(h+120)-80;line(c,[(X,Y),(X-9,Y+46)],'#cfe0ff',2.6,a)
    c.restore()
def tiles(c,word,x,y,w,t0,t1,t,cl='#1d2b45',hi='#d9541e',fc='#fffdf7'):
    """letters or digits that appear one by one between t0 and t1"""
    n=len(word);k=[i for i in range(n) if word[i]!=' '];st=(t1-t0)/max(1,len(k));X=x-(n-1)*w*1.1/2
    for j,i in enumerate(k):
        a=t0+j*st;g=back((t-a+.08)/.22)
        if g<=0: continue
        now=a-.05<t<a+st;z=g*(1.12 if now else 1);c.save();c.translate(X+i*w*1.1,y);c.scale(z,z);rr(c,-w/2,-w*.6+7,w,w*1.2,w*.18,'#1c2340',.2);rr(c,-w/2,-w*.6,w,w*1.2,w*.18,fc);T(c,word[i],0,w*.27,w*.8,hi if now else cl);c.restore()
def phone(c,x,y,s=1,rot=0,bgc='#eaf4f6'):
    """opens a phone; the caller draws on it and calls restore. Screen: -264..264, -432..432"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-296,-452,592,924,66,'#1c2340',.25);rr(c,-290,-460,580,920,64,'#05080f');rr(c,-264,-432,528,864,44,bgc);rr(c,-60,-418,120,24,12,'#05080f')
def bubble(c,x,y,L,mine,g,z=46):
    if g<=0: return
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=max(c.text_extents(l)[4] for l in L)+60;h=len(L)*z*1.32+34;c.save();c.translate(x,y);c.scale(g,g);x0=-w if mine else 0;rr(c,x0,0,w,h,30,'#bfe8d0' if mine else '#ffffff')
    for i,l in enumerate(L): T(c,l,x0+30,z*1.18+i*z*1.32+6,z,'#1d2b45','l')
    c.restore()
def battery(c,x,y,p,s=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s);bad=p<=2;rr(c,-150,-50,300,100,34,'#101a33',.94);rr(c,-126,-26,96,52,12,'#ffffff');rr(c,-120,-20,84,40,8,'#101a33');rr(c,-28,-12,9,24,4,'#ffffff');k=1 if not bad else .55+.45*math.sin(t*9);rr(c,-116,-16,max(10,76*p/8),32,5,'#ff5a4a',k);T(c,'%d%%'%p,62,20,56,'#ff8a7a' if bad else '#ffd84d');c.restore()
TB=[(tt('four percent')-.2,4),(tt('Three percent')-.2,3),(tt('The wrong number, and')-.2,2),(tt("It's for Hanna Bell!")-.3,1)]
def pct(t): return max([(a,p) for a,p in TB if t>=a] or [(0,0)])[1]
def box(c,x,y,s=1,rot=0):
    """the white dress box, base at y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);ell(c,0,4,170,12,'#1c2340',.2);rr(c,-160,-120,320,120,10,'#f6efe2');rr(c,-168,-132,336,34,8,'#fffaf0');rr(c,-16,-132,32,132,0,'#e58aa0');poly(c,[(0,-136),(-52,-170),(-44,-120)],'#e58aa0');poly(c,[(0,-136),(52,-170),(44,-120)],'#e58aa0');ell(c,0,-138,13,13,'#c96a82');rr(c,46,-90,96,56,4,'#ffffff');[rr(c,56,-78+k*14,[70,50,62][k],6,3,'#8a93a8') for k in range(3)];c.restore()
def gown(c,x,y,s=1):
    """the dress alone, shoulders at y, 550 high"""
    c.save();c.translate(x,y);c.scale(s,s);c.new_path();c.move_to(-64,0);c.curve_to(-40,34,40,34,64,0);c.line_to(92,64);c.line_to(62,84);c.curve_to(56,130,52,160,54,186);c.curve_to(90,320,170,430,190,520);c.curve_to(70,546,-70,546,-190,520);c.curve_to(-170,430,-90,320,-54,186);c.curve_to(-52,160,-56,130,-62,84);c.line_to(-92,64);c.close_path();col(c,'#fbf8f2');c.fill_preserve();col(c,'#d8cfc0');c.set_line_width(4);c.stroke()
    for q in(-110,-55,0,55,110): line(c,[(q*.35,200),(q*1.25,512)],'#e4dccd',5)
    rr(c,-56,172,112,20,10,'#f6b7c4')
    for k in range(9): ell(c,-150+k*37.5,488-(k%2)*18,9,9,'#e9d3b0')
    c.restore()
def carvan(c,x,y,t,mv=0,who=None,mood='sad',s=1):
    """Grace's delivery car, front to the left, wheels on y"""
    c.save();c.translate(x,y+(math.sin(t*20)*1.5 if mv else 0));c.scale(s,s);ell(c,0,6,350,20,'#0c1020',.4)
    g=cairo.LinearGradient(-300,0,-900,0);g.add_color_stop_rgba(0,1,.94,.69,.42);g.add_color_stop_rgba(1,1,.94,.69,0);c.new_path();c.move_to(-318,-120);c.line_to(-900,-210);c.line_to(-900,30);c.line_to(-318,-80);c.close_path();c.set_source(g);c.fill()
    c.new_path();c.move_to(-325,-50);c.line_to(-322,-160);c.curve_to(-300,-190,-260,-196,-240,-210);c.curve_to(-200,-300,-170,-330,-110,-330);c.line_to(300,-330);c.curve_to(322,-330,330,-318,330,-296);c.line_to(330,-50);c.close_path();col(c,'#f3efe6');c.fill();rr(c,-325,-110,655,22,0,'#1f7f8c')
    def win(): c.new_path();c.move_to(-222,-206);c.curve_to(-190,-286,-168,-304,-120,-304);c.line_to(-30,-304);c.line_to(-30,-190);c.line_to(-222,-190);c.close_path()
    win();col(c,'#7f94bd');c.fill();c.save();win();c.clip()
    if who: person(c,who,-108,0,.47,face=-1,mood=mood,t=t,legs=False)
    c.restore();T(c,'CITY POST',155,-190,54,'#1f7f8c');line(c,[(-22,-300),(-22,-60)],'#cfc8ba',4);ell(c,-314,-116,14,22,'#fff3c4');rr(c,318,-150,12,44,4,'#d6293a')
    for q in(-205,205):
        ell(c,q,-34,60,60,'#22252e');ell(c,q,-34,30,30,'#c9ced8')
        for a in range(4): an=a*PI/2-(t*8 if mv else 0);line(c,[(q,-34),(q+math.cos(an)*28,-34+math.sin(an)*28)],'#7d8594',5)
    c.restore()
def cyclist(c,x,y,s,t,spin=1,who='ArminS',mood='wow',up=False,talk=0):
    """Armin on a bike, front to the right, wheels on y"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,6,220,14,'#0c1020',.35);w=t*9*spin
    for q in(-130,130):
        c.new_path();c.arc(q,-72,68,0,2*PI);col(c,'#16181f');c.set_line_width(11);c.stroke()
        for a in range(4): an=a*PI/4+w;line(c,[(q-math.cos(an)*64,-72-math.sin(an)*64),(q+math.cos(an)*64,-72+math.sin(an)*64)],'#9aa3b5',2.5)
    pd=lambda k:(math.cos(w*.6+k*PI)*30,-80+math.sin(w*.6+k*PI)*30);hip=(-46,-238)
    def leg(k,cl):
        f=pd(k);kn,_=rig.ik(hip,(f[0],f[1]-8),96,96,-1);line(c,[hip,kn,(f[0],f[1]-10)],cl,36);rr(c,f[0]-18,f[1]-14,50,22,10,'#2c2a33')
    leg(1,'#2a4164')
    for a,b in(((-130,-72),(-52,-190)),((-130,-72),(0,-80)),((0,-80),(-58,-200)),((0,-80),(92,-190)),((-52,-186),(92,-190)),((130,-72),(88,-226))): line(c,[a,b],'#d6293a',11)
    line(c,[(88,-226),(66,-244)],'#16181f',11);rr(c,-92,-214,72,16,8,'#16181f');ell(c,100,-190,14,14,'#fff3c4')
    c.save();c.translate(-46,-22);c.rotate(.1);person(c,who,0,0,1.0,face=1,mood=mood,t=t,legs=False,pose='up' if up else 'hold2',talk=talk);c.restore();leg(0,'#34507a');c.restore()
rig.POSES['hold2']=((128,-262),(96,-262))
def nightgrad(c): bg.grad(c,0,0,1920,1080,'#28325a','#161d38')
def scene(c,name,x=0,y=0,z=1): c.save();c.translate(x,y);c.scale(z,z);field_(c,name);c.restore()
def brick(c):
    c.set_source_rgb(*rgb('#8a4f48'));c.paint()
    for y in range(0,1080,60): line(c,[(0,y),(1920,y)],'#7a443e',4);[line(c,[(x+(y//60%2)*70,y),(x+(y//60%2)*70,y+60)],'#7a443e',4) for x in range(0,1920,140)]
def now_(q,t): z=[s for s in q if s['t0']-.2<=t];return z[-1] if z else q[0]
def tkof(s,w,t): v=tk_(t);return v if s['spk']==w and s['t0']-.05<t<s['t1'] and v>.1 else 0
# ---- inserts ----
def msg1(c,r,t):
    scene(c,'flat',-900,-700,1.9);rr(c,0,0,1920,1080,0,'#1a1f38',.45);q=[S[i] for i in r['seg']];la=t-r['a'];b=.02*math.sin(min(1,la/.5)*PI*6)*max(0,1-la/.6)
    phone(c,960,420,.86,-.02+b);ell(c,0,-318,46,46,'#b9c4d2');T(c,'?',0,-296,62,'#ffffff');T(c,'No name',0,-222,42,'#1d2b45');T(c,'0555 0162',0,-172,38,'#5d6b78')
    bubble(c,-236,-120,['I am at','your door.','Where are you?'],False,back((la-.35)/.35),54);c.restore();g=back((t-q[1]['t0']+.3)/.35)
    if g>0: head_(c,A,1500,430,170*g,t,'wow','#ffe9c2',tkof(q[1],A,t))
def doorway(c,r,t):
    la=t-r['a'];s=S[r['seg'][0]];o=ease((la-.5)/.8);bg.room(c,'#c9b8a2','#9a6a4a',800);bg.nightwin(c,80,160,250,300)
    rr(c,860,60,640,760,8,'#6b4a34');c.save();c.rectangle(890,90,580,730);c.clip();bg.grad(c,890,90,580,730,'#1a2342','#3a4368');rr(c,890,640,580,200,0,'#3b4260');line(c,[(1330,650),(1330,260)],'#1c2136',14);rr(c,1300,214,62,58,12,'#ffe9a8');bg.lampglow(c,1330,250,260,.5)
    for i in range(6): line(c,[(910+i*100,640),(910+i*100,520)],'#1c2136',9)
    line(c,[(890,540),(1290,540)],'#1c2136',9);rain(c,890,90,580,730,t,46,.6);c.restore();rr(c,1010,846,340,70,16,'#7d6a4e');T(c,'HELLO',1180,898,50,'#efe3cf')
    w=580*(1-o)+70*o;poly(c,[(890,90),(890+w,90-26*o),(890+w,820+44*o),(890,820)],'#8f6247');poly(c,[(890+w*.12,150),(890+w*.88,150-20*o),(890+w*.88,440),(890+w*.12,440)],'#7d5439');ell(c,890+w*.9,480,12,12,'#f4d06a')
    person(c,A,560,1040,1.3,face=1,pose='open' if t>s['t0']+1.6 else 'show',mood='wow' if o>.5 else 'happy',t=t);g=back((t-s['t1']+1.2)/.35)
    if g>0: c.save();c.translate(1150,400);c.scale(g,g);T(c,'?',0,100,330,'#ffd84d');c.restore()
def lcard(c,r,t):
    la=t-r['a'];s=S[r['seg'][0]];rr(c,0,0,W,H,0,'#5b3f8c');ell(c,1500,560,470,470,'#6f51a6')
    rr(c,120,150,640,88,44,'#ffd84d');T(c,'LESSON 4 OF 40  |  A1',440,210,46,'#1d2b45');T(c,'Names, Emails',120,430,124,'#ffffff','l');T(c,'and Phone Numbers',120,570,88,'#ffffff','l');T(c,"What's your ...?",120,730,76,'#ffc9a8','l');T(c,'How do you spell that?',120,830,60,'#ffe08a','l');T(c,"Armin's A1 English Course",120,1000,44,'#ffffff','l')
    c.save();c.new_path();c.arc(1500,560,470,0,2*PI);c.clip();person(c,A,1500,1400,1.72,face=-1,pose='open',talk=tkof(s,A,t),t=t);c.restore()
    for k,(z,x,y) in enumerate((('ABC',1130,250),('@',1740,220),('0555',1150,900))):
        g=back((la-.6-k*.5)/.35)
        if g>0: c.save();c.translate(x,y+math.sin(t*2+k)*10);c.rotate([-.1,.08,.06][k]);c.scale(g,g);rr(c,-115,-72,230,140,34,'#fffdf7');T(c,z,0,[26,34,26][k],[72,110,72][k],'#d9541e');c.restore()
def chat1(c,r,t):
    q=[S[i] for i in r['seg']];nightgrad(c);phone(c,960,420,.86,0);T(c,'0555 0162',0,-350,42,'#1d2b45');rr(c,-264,-326,528,3,0,'#b9c4d2')
    bubble(c,-240,-306,['I am at your door.','Where are you?'],False,1,40);bubble(c,240,-140,['Who are you?'],True,back((t-q[0]['t0']+.1)/.3),44)
    bubble(c,-240,-30,["I'm Grace. I'm at",'your door with','the white dress.'],False,back((t-q[1]['t0']+.1)/.3),44);c.restore()
    head_(c,A,430,420,180,t,'happy' if t<q[1]['t0']+1.5 else 'wow','#ffe9c2',tkof(q[0],A,t));k=back((t-q[1]['t0']+.1)/.35)
    if k>0: head_(c,G,1490,420,180*k,t,'happy','#bcd0e6',tkof(q[1],G,t))
def half(c,x0,w,fn): c.save();c.rectangle(x0,0,w,1080);c.clip();fn();c.restore()
def callx(c,r,t,right,spk,talk,cs):
    """split screen: Armin at home, somebody else on the right"""
    tx=cs['text'] if cs else '';tk=lambda n:talk if spk==n and talk>.1 else 0
    def L():
        scene(c,'flat',-420,-60,1.12);m='wow' if any(w in tx for w in('Your number','for Anna!','But that')) else 'nervous' if (right=='h' and "my dress isn't" in tx) or 'wrong address' in tx else 'happy';person(c,A,480,1180,1.5,face=1,pose='phone',mood=m,talk=tk(A),t=t)
    def Rg():
        scene(c,'parkstreet',820,-150,1.18);late=cs and cs['t0']>tt('No one is at home');person(c,G,1440,1180,1.5,face=-1,pose='phone',mood='nervous' if late or any(w in tx for w in('wrong','percent')) else 'happy',talk=tk(G),t=t);rain(c,966,0,954,1080,t)
    def Rh():
        scene(c,'kitchen',760,-40,1.12);person(c,'HannaE',1440,1180,1.5,face=-1,pose='phone',mood='sad' if t<tt('your dress is here')+1.5 else 'happy',talk=tk('Hanna'),t=t)
    half(c,0,954,L)
    if right=='h' and t<tt('Hello?')-.15: half(c,966,954,lambda:(bg.grad(c,966,0,954,1080,'#28325a','#161d38'),[ell(c,1440,470,(k*110+(t*150)%110),(k*110+(t*150)%110),'#ffffff',.07) for k in range(1,5)],head_(c,'HannaE',1440,470,150,t,'happy','#f6dbe2'),T(c,'Hanna',1440,730,84,'#ffffff')))
    else: half(c,966,954,Rg if right=='g' else Rh)
    rr(c,954,0,12,1080,0,'#fffdf7')
    if not cs: return
    m=re.search(r'(?:[A-Z]-)+[A-Z]',tx)
    if m: a=frac(cs,m[0]);tiles(c,m[0].replace('-',''),960,150,112,a,a+(cs['t1']-a)*.62,t)
    n=re.search(r'0555 01\d*',tx)
    if n: a=frac(cs,n[0]);b=cs['t0']+(cs['t1']-cs['t0'])*(.97 if tx.rstrip('.').endswith(n[0]) else .66);tiles(c,n[0],960,150,96,a,b,t)
    if 'example.com' in tx: label(c,'anna@example.com',960,150,84,back((t-frac(cs,'anna'))/.35),'#1d2b45')
    if '14 Park' in tx: label(c,'14 Park Street',960,150,84,back((t-frac(cs,'14'))/.35),'#1d2b45')
    if right=='g' and pct(t) and not n and 'example' not in tx: battery(c,1700,96,pct(t),1.05,t)
def dress(c,r,t):
    la=t-r['a'];q=[S[i] for i in r['seg']];bg.grad(c,0,0,1920,1080,'#7fa3c4','#b7cde0');z=max(.01,back(la/.5));bg.lampglow(c,640,470,520,.55);c.save();c.translate(640,120);c.scale(z,z);c.rotate(math.sin(t*1.4)*.02);c.new_path();c.arc(0,-40,24,PI*.9,PI*2.4);col(c,'#6b7383');c.set_line_width(8);c.stroke();line(c,[(0,-16),(0,2)],'#6b7383',8);line(c,[(-84,42),(0,0),(84,42)],'#a9764c',14);gown(c,0,18,1.2);c.restore()
    label(c,'a wedding dress',1390,250,80,back((t-frac(q[0],'wedding'))/.35));g=back((t-q[1]['t0'])/.4)
    if g>0:
        c.save();c.translate(1390,540);c.scale(g,g);panel(c,-300,-190,600,380);rr(c,-300,-190,600,100,44,'#d6293a');rr(c,-300,-130,600,40,0,'#d6293a');T(c,'TOMORROW',0,-114,64,'#ffffff');T(c,'9:00',0,60,170,'#1d2b45',a=min(1,max(0,(t-frac(q[1],'at nine'))/.3)));T(c,'wedding',0,150,56,'#d9541e');c.restore()
def labelx(c,r,t,two=False):
    q=[S[i] for i in r['seg']];la=t-r['a'];bg.grad(c,0,0,1920,1080,'#efe4d2','#d9c9b0');rr(c,0,60,1920,120,0,'#e58aa0');rr(c,1640,0,130,1080,0,'#e58aa0');e=ease((la-1)/2) if two else 0;c.save();c.translate(850+60*e,470+60*e);c.rotate(-.012);z=1.0+.02*la/8+.22*e;c.scale(z,z)
    rr(c,-620,-340,1240,600,14,'#1c2340',.22);rr(c,-620,-352,1240,600,14,'#fffef9');rr(c,-620,-352,1240,84,14,'#1f7f8c');T(c,'CITY POST',0,-290,56,'#ffffff')
    for tx_,y in(('First name:',-150),('Family name:',-10),('Phone:',105),('Email:',200)): T(c,tx_,-570,y,50,'#7c869c','l')
    T(c,'ANNA',-110,-136,112,'#1d2b45','l');T(c,'B',-110,6,112,'#1d2b45','l');T(c,'0555 0147',-110,112,72,'#1d2b45','l');T(c,'anna@example.com',-110,202,56,'#1d2b45','l')
    for x,y,a,b in((-176,-172,58,60),(170,-26,190,56),(290,2,120,42),(-146,186,30,30)): ell(c,x,y,a,b,'#9fc3e0',.9);ell(c,x-a*.3,y-b*.3,a*.4,b*.28,'#dcecf7',.9)
    if two: k=ease((la-2.0)/.8);line(c,[(-196,-208),(-196,-140)],'#1d2b45',10,.45*k);line(c,[(-158,-208),(-158,-140)],'#1d2b45',10,.28*k)
    g=back((t-q[0]['t0']-1.2)/.35) if two else 0
    if g>0: c.new_path();c.arc(-176,-172,84*g,0,2*PI);col(c,'#d6293a');c.set_line_width(13);c.stroke()
    c.restore();rain(c,0,0,1920,1080,t,36,.55)
    if not two: label(c,'wet',1330,560,70,back((t-frac(q[0],'wet'))/.35),'#2f6fc4')
def batt(c,r,t):
    s=S[r['seg'][0]];nightgrad(c);rain(c,0,0,1920,1080,t,60,.3);phone(c,860,430,.86,0,'#1a2036');g=1+.05*math.sin(t*7);c.save();c.scale(g,g);rr(c,-130,-190,260,430,40,'#ffffff');rr(c,-114,-174,228,398,28,'#1a2036');rr(c,-50,-222,100,30,10,'#ffffff');rr(c,-98,182,196,26,8,'#ff5a4a');T(c,'4%',0,60,130,'#ff8a7a');c.restore();c.restore();person(c,G,1500,1300,1.6,face=-1,mood='nervous',t=t,talk=tkof(s,G,t))
def bells(c,r,t):
    q=[S[i] for i in r['seg']];brick(c);rr(c,390,70,1140,640,36,'#1c2340',.3);rr(c,390,58,1140,640,36,'#c9ced8');bg.lampglow(c,960,60,620,.25)
    for k,n in enumerate(('Black','Brown','Bell')):
        s=q[k+1];y=180+k*195;ell(c,500,y,50,50,'#8d98aa');ell(c,500,y,38,38,'#f4d06a');rr(c,590,y-70,880,140,18,'#fffdf7');w=n.upper();a=frac(s,'-'.join(w))
        if t<a: T(c,n,1030,y+36,100,'#1d2b45')
        else: tiles(c,w,1030,y,92,a,s['t1'],t,fc='#e3ebf3')
        if s['t0']-.1<t<s['t1']+.2: rr(c,590,y-70,880,140,18);col(c,'#d9541e');c.set_line_width(9);c.stroke()
def window(c,r,t):
    q=[S[i] for i in r['seg']];cs=now_(q,t);up=t>q[1]['t0']-.5;on=t>q[0]['t1']+.1;brick(c);rr(c,900,60,640,620,10,'#efe3cf');c.save();c.rectangle(930,90,580,560);c.clip();bg.grad(c,930,90,580,560,'#ffd98a' if on else '#26305a','#f2b85a' if on else '#1a2342')
    if up: person(c,'Black',1220,1000,1.32,face=-1,mood='serious',pose='open',talk=tkof(cs,'Black',t),t=t)
    c.restore()
    if not up: line(c,[(1220,90),(1220,650)],'#efe3cf',14)
    rr(c,870,650,700,36,8,'#d8c9b2');person(c,G,430,1330,1.5,face=1,pose='rest' if t>q[0]['t1'] else 'show',mood='nervous' if up else 'happy',talk=tkof(cs,G,t),t=t);rain(c,0,0,1920,1080,t,70,.4);g=back((t-q[1]['t0']+.1)/.35)
    if g>0: c.save();c.translate(1725,190);c.scale(g,g);ell(c,0,0,118,118,'#fffdf7');line(c,[(0,0),(math.cos(-PI/2-PI/3)*62,math.sin(-PI/2-PI/3)*62)],'#1d2b45',14);line(c,[(0,0),(0,-88)],'#1d2b45',9);ell(c,0,0,10,10,'#d6293a');T(c,'10:00',0,196,64,'#ffd84d');c.restore()
def dog(c,r,t):
    q=[S[i] for i in r['seg']];rr(c,0,0,1920,1080,0,'#23443f');[rr(c,x,90,520,900,10,'#2f5a53') for x in(80,1320)];o=ease((t-frac(q[0],'But there'))/.45);rr(c,640,0,640,1080,0,'#efe3cf');c.save();c.rectangle(670,0,580,1080);c.clip();bg.grad(c,670,0,580,1080,'#ffd98a','#e0a050');bark=q[0]['t1']-.35<t<q[1]['t0']-.05
    if o>0:
        k=abs(math.sin(t*7))*(1 if bark else .12);c.save();c.translate(960,1040+700*(1-o));c.scale(1.5,1.5);br='#9a6a42';dk='#6b4527';ell(c,0,-60,210,230,br);ell(c,0,30,120,150,'#e9d3b0');c.translate(0,-300-k*14)
        for sg in(-1,1): c.save();c.translate(sg*118,-60);c.rotate(-sg*.25);ell(c,0,60,44,104,dk);c.restore()
        ell(c,0,0,140,128,br);ell(c,0,50,86,70,'#e9d3b0');ell(c,0,96+k*20,46,10+26*k,'#7a2430');ell(c,0,106+k*32,28,6+16*k,'#e8707a')
        for sg in(-1,1): ell(c,sg*52,-22,17,20,'#1d1614');ell(c,sg*52+6,-29,6,7,'#ffffff')
        ell(c,0,22,34,24,'#1d1614');rr(c,-120,130,240,30,14,'#d6293a');ell(c,0,168,24,24,'#f4d06a');c.restore()
    c.restore()
    if o<.02: rr(c,670,0,580,1080,0,'#2f5a53');rr(c,730,90,460,380,8,'#28504a');rr(c,730,540,460,420,8,'#28504a');ell(c,1200,505,16,16,'#f4d06a')
    if bark: label(c,'WOOF! WOOF!',960,130,110,1+.08*math.sin(t*22),'#d6293a')
    label(c,'very big!',1580,330,90,back((t-frac(q[1],'very'))/.35))
def mail(c,r,t):
    s=S[r['seg'][0]];scene(c,'flat',-500,-300,1.5);rr(c,0,0,1920,1080,0,'#1a1f38',.35);rr(c,330,40,1260,720,34,'#2a2d38');rr(c,356,66,1208,650,16,'#ffffff');rr(c,230,760,1460,44,20,'#c9ced8');rr(c,356,66,1208,90,16,'#2f6fc4');T(c,'New email',400,128,46,'#ffffff','l');T(c,'To:',400,240,50,'#7c869c','l');T(c,'anna@example.com',500,240,56,'#1d2b45','l');line(c,[(396,270),(1520,270)],'#d5dbe6',4);m='Hello Anna! Your dress is here!';T(c,m[:int(max(0,(t-s['t0'])*14))],400,360,52,'#1d2b45','l');go=s['t0']+2.0;bk=frac(s,'But')
    if t>go: u=ease((t-go)/.6);v=ease((t-bk)/.6);x=960+900*u*(1-v);y=530-380*u*(1-v);c.save();c.translate(x,y);c.rotate(.2*u*(1-v));rr(c,-150,-95,300,190,14,'#1c2340',.2);rr(c,-150,-105,300,190,14,'#ffe9b8');line(c,[(-146,-98),(0,20),(146,-98)],'#d9a94a',9);c.restore()
    g=back((t-bk-.7)/.3)
    if g>0: c.save();c.translate(960,530);c.rotate(-.1);c.scale(g,g);rr(c,-440,-90,880,180,24,'#d6293a');rr(c,-422,-72,844,144,16,'#fffdf7');T(c,'WRONG ADDRESS',0,32,88,'#d6293a');c.restore()
def think(c,r,t):
    q=[S[i] for i in r['seg']];wood(c,'#a9744b');c.save();c.translate(850,430);c.rotate(-.03);rr(c,-560,-330,1120,680,12,'#1c2340',.25);rr(c,-560,-342,1120,680,12,'#fffdf7');[line(c,[(-520,-200+i*110),(520,-200+i*110)],'#cfe0ee',4) for i in range(5)];c.restore();a=frac(q[1],'A-N');w0=q[0]['t0']+2.6;d=(q[1]['t1']-a)/4
    for i,ch in enumerate('ANNA'):
        if t>w0+i*.3: n=a+i*d-.05<t<a+(i+1)*d;T(c,ch,640+i*180,500-i*5,230*(1.1 if n else 1),'#d9541e' if n else '#1d2b45')
    k=min(3.99,max(0,(t-w0)/.3));px,py=(640+k*180,470) if t<w0+1.2 else (1450,640);c.save();c.translate(px+60,py);c.rotate(.6);rr(c,-14,-250,28,230,8,'#ffd84d');poly(c,[(-14,-20),(14,-20),(0,18)],'#e3b27c');c.restore();g=back((t-frac(q[2],'before'))/.35)
    if g>0: c.save();c.translate(440,430);c.scale(g,g);rr(c,-90,-130,180,250,24,'#ffd84d');T(c,'?',0,62,190,'#1d2b45');c.restore()
    head_(c,A,1660,250,150,t,'serious' if t<q[2]['t0'] else 'wow','#ffe9c2',tkof(now_(q,t),A,t))
def letters(c,r,t):
    q=[S[i] for i in r['seg']];nightgrad(c);h=q[1]['t0'];w=170;x0=960-2*w*1.12;L=[(frac(q[0],'Banna')-.1,'B'),(frac(q[0],'Danna')-.1,'D'),(h-.05,'H')];cur='?'
    for a,z in L: cur=z if t>=a else cur
    no=frac(q[0],'No.')
    if no+.7<t<h-.05: cur='FGJKLMPRSTW'[int(t*7)%11]
    ok=t>=h;sp=frac(q[1],'H-A')
    for i,ch in enumerate(cur+'ANNA'):
        n=ok and t>sp and int((t-sp)/((q[1]['t1']-sp)/5))==i;z=(1.12 if n else 1)*(max(.01,back((t-h)/.4)) if ok and i==0 else 1);c.save();c.translate(x0+i*w*1.12,430);c.scale(z,z);rr(c,-w/2,-110,w,240,28,'#0c1020',.4);rr(c,-w/2,-120,w,240,28,('#5fd394' if ok else '#ffd84d') if i==0 else '#fffdf7');T(c,ch,0,54,150,'#d9541e' if n else '#1d2b45');c.restore()
    if ok and t<h+1.2:
        for a in range(12): an=a*PI/6;d=150+260*ease((t-h)/.8);line(c,[(x0+math.cos(an)*d,430+math.sin(an)*d),(x0+math.cos(an)*(d+50),430+math.sin(an)*(d+50))],'#ffd84d',9,max(0,1-(t-h)))
    if no-.1<t<h-.5: T(c,'No.',960,690,100,'#ff8a7a')
    head_(c,A,210,200,120,t,'laugh' if ok else 'serious','#ffe9c2',tkof(now_(q,t),A,t))
def listx(c,r,t):
    q=[S[i] for i in r['seg']];wood(c,'#b98a5c');c.save();c.translate(960,400);c.rotate(.008);rr(c,-820,-350,1640,730,14,'#1c2340',.25);rr(c,-820,-362,1640,730,14,'#fffdf7');T(c,'MY CLASS',0,-276,70,'#1f7f8c');X=(-770,-240,210);[T(c,h_,X[i],-190,44,'#7c869c','l') for i,h_ in enumerate(('First name','Family name','Phone number'))];g=[frac(q[0],'Hanna'),frac(q[0],'Bell'),frac(q[1],'0555')]
    for k,rw in enumerate((('Hanna','Bell','0555 0174'),('Liam','Fox','0555 0139'),('Yuki','Mori','0555 0126'))):
        y=-90+k*150
        if k==0 and t>g[0]-.3: rr(c,-800,y-74,1600,116,22,'#ffe9a3',min(1,(t-g[0]+.3)/.3))
        for i,z in enumerate(rw): on=k==0 and t>g[i]-.1;T(c,z,X[i],y+8,72 if i<2 else 66,'#d9541e' if on else '#1d2b45','l')
        line(c,[(-790,y+56),(790,y+56)],'#d5dbe6',3)
    c.restore()
def compare(c,r,t):
    q=[S[i] for i in r['seg']];bg.plain(c,'#cfe8ec','#fdf6e3');sw=ease((t-q[1]['t0']-.3)/.5)
    for k,(n,who,num) in enumerate(((A,'My number','0147'),('HannaE','Her number','0174'))):
        y=220+k*320;a=frac(q[0],num)
        if t<a-1.2: continue
        head_(c,n,300,y,115,t,'happy','#ffe9c2' if k==0 else '#f6dbe2');T(c,who,640,y+18,62,'#1d2b45')
        for i,ch in enumerate(num):
            g=back((t-a-i*.42)/.25);hot=i>1 and t>q[1]['t0']
            if g>0: c.save();c.translate(960+i*200,y+(math.sin(t*6+i*PI)*10 if hot else 0));c.scale(g,g);rr(c,-80,-108,160,220,26,'#1c2340',.18);rr(c,-80,-116,160,220,26,('#ffd84d' if ch=='4' else '#9fdcc0') if hot else '#fffdf7');T(c,ch,0,48,150,'#1d2b45');c.restore()
    if sw>0: [line(c,[(a_,342),(a_+(b_-a_)*sw,418)],'#d6293a',13) for a_,b_ in((1360,1560),(1560,1360))]
def off(c,r,t):
    q=[S[i] for i in r['seg']]
    if t<q[1]['t0']-.3:
        nightgrad(c);la=t-r['a'];rain(c,0,0,1920,1080,t,60,.35);phone(c,960,430,.86,.03,'#0b0f1c')
        if la<1.0: rr(c,-90,-110,180,300,30,'#ffffff',.9);rr(c,-78,-98,156,276,22,'#0b0f1c');rr(c,-36,-134,72,26,8,'#ffffff',.9);rr(c,-64,146,128,20,6,'#ff5a4a',.5+.5*math.sin(t*16))
        else: line(c,[(-90,-90),(90,90)],'#d6293a',30);line(c,[(90,-90),(-90,90)],'#d6293a',30);T(c,'OFF',0,220,90,'#8d98b5')
        c.restore()
    else: la=t-q[1]['t0']+.3;scene(c,'parkstreet',-300-10*la,-200,1.3);box(c,1290,900,1.1);person(c,G,960,1010,1.25,mood='sad',t=t);rain(c,0,0,1920,1080,t,120,.5);label(c,'no name',430,300,78,back((t-frac(q[1],'no name'))/.35));label(c,'no number',1500,300,78,back((t-frac(q[1],'no number'))/.35))
def mother(c,r,t):
    q=[S[i] for i in r['seg']];bg.grad(c,0,0,1920,1080,'#bfe0ee','#f6ecd4');bg.cloud(c,560,150,1.3);bg.cloud(c,1400,120,1.1);c.new_path();c.arc(960,2050,1320,PI,2*PI);col(c,'#8cc97c');c.fill();rr(c,0,840,1920,240,0,'#8cc97c')
    for x,h_ in((270,'#d9c7ad'),(1650,'#c8453c')): rr(c,x-110,640,220,180,6,h_);poly(c,[(x-140,646),(x,550),(x+140,646)],shade(h_,.7));rr(c,x-22,730,44,90,4,'#5d4030')
    far=frac(q[0],'far away');u=ease((t-far+.6)/1.4);[rr(c,440+i*48,790-70*math.sin(i/21*PI),30,10,5,'#1d2b45') for i in range(int(22*u))]
    s=ease((t-frac(q[1],'Only')+.2)/1.0) if t>q[1]['t0']-.2 else 0;head_(c,'Mama',270,330,165,t,'happy' if t<far else 'sad','#f3e3d3');head_(c,'HannaE',1650,330,165,t,'sad' if s<.5 else 'happy','#f6dbe2',tkof(now_(q,t),'Hanna',t));c.save();c.translate(620+680*s,150);c.scale(.8,.8);gown(c,0,0,1);c.restore()
    if s<=0: label(c,'far away',1080,480,84,back((t-far)/.35))
def liam(c,r,t):
    q=[S[i] for i in r['seg']];cs=now_(q,t)
    half(c,966,954,lambda:(scene(c,'kitchen',560,-40,1.12),person(c,'HannaE',1230,1180,1.42,face=1,mood='laugh',t=t),person(c,'LiamE',1640,1180,1.42,face=-1,pose='wave' if t<q[0]['t1']+.3 else 'rest',mood='happy' if cs['spk']=='Liam' else 'laugh',talk=tkof(cs,'Liam',t),t=t)))
    half(c,0,954,lambda:(scene(c,'flat',-420,-60,1.12),person(c,A,480,1180,1.5,face=1,pose='phone',mood='wow' if cs['spk']!=A else 'happy',talk=tkof(cs,A,t),t=t)));rr(c,954,0,12,1080,0,'#fffdf7');g=back((t-q[1]['t0'])/.35)
    if g>0: z=1.6*g*(1+.06*math.sin(t*6));c.save();c.translate(1435,170);c.scale(z,z);c.new_path();c.move_to(0,46);c.curve_to(-90,-20,-46,-80,0,-34);c.curve_to(46,-80,90,-20,0,46);c.close_path();col(c,'#e0486a');c.fill();c.restore()
def street_scroll(c,t,v):
    bg.grad(c,0,0,1920,760,'#1a2342','#4b4f78');r_=random.Random(5);x=0;H_=[]
    while x<2880: w=min(r_.randint(200,330),2880-x);H_.append((x,w,r_.randint(300,560),r_.choice(['#5a4a66','#4a5674','#6a4a50','#4d4a70'])));x+=w
    o=(t*v)%2880
    for k in(0,1):
        for i,(x,w,h_,cl) in enumerate(H_):
            X=x-o+k*2880
            if X<1920 and X+w>0: rr(c,X,730-h_,w+2,h_,0,cl);[rr(c,X+30+a*70,760-h_+b*100,40,62,2,'#ffd98a' if (i*7+a*3+b*5)%4==0 else '#2a3357') for a in range((w-30)//70) for b in range((h_-60)//100)]
    rr(c,0,728,1920,90,0,'#5d6180');rr(c,0,810,1920,270,0,'#30364f');rr(c,0,806,1920,10,0,'#8d8fa8');o2=(t*v*1.5)%320;[rr(c,k*320-o2,960,150,14,5,'#8d8fa8',.7) for k in range(-1,8)];o3=(t*v)%960
    for k in range(0,4): X=k*960-o3;line(c,[(X,780),(X,330)],'#22273c',14);rr(c,X-34,280,68,60,12,'#ffe9a8');bg.lampglow(c,X,320,260,.45)
def bike(c,r,t):
    q=[S[i] for i in r['seg']];la=t-r['a'];street_scroll(c,la,620);cyclist(c,930+30*math.sin(la*1.7),945-abs(math.sin(la*9))*5,1.3,la,1,mood='nervous');[line(c,[((i*331-la*2600)%2300-200,330+i*88),((i*331-la*2600)%2300+10,330+i*88)],'#ffffff',5,.25) for i in range(7)];rain(c,0,0,1920,1080,t,140,.5);g=max(.01,back((la-.5)/.35));c.save();c.translate(1690,140);c.scale(g,g);rr(c,-170,-66,340,124,46,'#101a33');T(c,'11:00',0,22,86,'#ffd84d');c.restore();g=back((t-frac(q[0],'no bus'))/.3)
    if g>0 and t<q[0]['t1']+.2: c.save();c.translate(330,250);c.scale(g,g);rr(c,-150,-100,300,190,26,'#e0a23c');rr(c,-126,-76,252,70,8,'#bfe3f2');ell(c,-80,92,34,34,'#22252e');ell(c,80,92,34,34,'#22252e');line(c,[(-150,-110),(150,120)],'#d6293a',24);line(c,[(150,-110),(-150,120)],'#d6293a',24);c.restore()
def van(c,r,t):
    q=[S[i] for i in r['seg']]
    if t<q[1]['t0']-.3: scene(c,'parkstreet',-60,-60,1.08);carvan(c,1060,960,t,0,G,'sad',1.25);rain(c,0,0,1920,1080,t,120,.5);return
    bg.grad(c,0,0,1920,1080,'#2a2f45','#151927');c.save();rr(c,130,40,1660,560,90);c.clip();scene(c,'parkstreet',-200,-160,1.25);rr(c,0,0,1920,1080,0,'#141a33',.35);rain(c,130,40,1660,560,t,90,.6);a=math.sin(t*3)*.9;c.translate(1200,610);c.rotate(-.1+a*.7);line(c,[(0,0),(0,-460)],'#0d1020',14);c.restore();rr(c,130,40,1660,560,90);col(c,'#0d1020');c.set_line_width(30);c.stroke()
    person(c,G,720,1290,1.65,face=1,mood='sad',talk=tkof(q[1],G,t),t=t,look=1 if t>frac(q[1],"I'm sorry") else 0);box(c,1370,800,1.6);c.new_path();c.arc(470,1130,230,0,2*PI);col(c,'#0d1020');c.set_line_width(38);c.stroke()
def road(c,r,t):
    s=S[r['seg'][0]];la=t-r['a'];scene(c,'parkstreet',-60,-60,1.08);u=ease(la/1.0);carvan(c,1500-120*min(1,la/1.4),945,t,1 if la<1.4 else 0,G,'wow',1.05);cyclist(c,-150+620*u,960,1.12,la,1 if u<1 else 0,mood='wow',up=u>=.9,talk=tkof(s,A,t));rain(c,0,0,1920,1080,t,130,.5);label(c,'STOP!',960,150,130,back((t-s['t0'])/.25),'#d6293a')
def bride(c,r,t):
    la=t-r['a'];scene(c,'farm',-300,-160-10*la,1.3);person(c,'Bride',960,960,1.3,pose='shy',mood='laugh',t=t)
    for i in range(26): c.save();c.translate((i*173+la*40)%1920,(i*97+la*130)%1100);c.rotate(la*2+i);ell(c,0,0,13,7,['#f6b7c4','#ffffff','#ffd84d'][i%3],.9);c.restore()
def video(c,r,t):
    q=[S[i] for i in r['seg']];la=t-r['a'];scene(c,'farm',-500,-300,1.45);z=.97+.02*la/8;c.save();c.translate(1250,400);c.scale(z,z);rr(c,-560,-340,1120,690,60,'#05080f');c.save();rr(c,-530,-310,1060,630,36);c.clip();c.translate(-960,-400);bg.room(c,'#f3dcc4','#b9794f',640);bg.window(c,480,150,230,260);bg.shelf(c,1130,330,330,seed=4);c.translate(960,400)
    m='wow' if t<q[1]['t1']-.6 else 'laugh' if t>q[2]['t1'] else 'happy';person(c,'Mama',0,560,1.32,face=-1,mood=m,pose='wave' if q[1]['t1']-.6<t<q[2]['t0']+.6 else 'clap' if t>q[3]['t0'] else 'rest',t=t)
    if t>q[3]['t0']: [ell(c,sg*44-10,-40+((t*70+sg*17)%60),6,9,'#8fc3e8',.95) for sg in(-1,1)]
    c.restore();c.restore();sp=q[1]['t0']-.1<t<q[1]['t1'];person(c,'Bride',360,1230,1.5,face=1,mood='wow' if t<q[1]['t0'] else 'happy' if sp else 'laugh',pose='rest',talk=tkof(q[1],'Hanna',t),t=t)
def photo(c,r,t):
    q=[S[i] for i in r['seg']];la=t-r['a']
    if t<frac(q[0],'There is')-.2: bg.grad(c,0,0,1920,1080,'#fbf8f2','#e9e2d6');[line(c,[(x,0),(x-120,1080)],'#dcd3c4',9) for x in range(80,2100,190)];u=ease((la-.4)/1.2);c.save();c.translate(960,500-230*u);c.rotate(.05);rr(c,-190,-160,380,300,8,'#e9d3b0');rr(c,-166,-136,332,240,4,'#a98a62');c.restore();rr(c,640,322,640,460,40,'#f4eee3');line(c,[(640,340),(1280,340)],'#d8cfc0',12);rr(c,640,322,640,460,40);col(c,'#d8cfc0');c.set_line_width(5);c.stroke();return
    wood(c,'#8a6a50');z=.94+.012*la;c.save();c.translate(960,400);c.rotate(-.025);c.scale(z,z);rr(c,-430,-350,860,730,8,'#1c2340',.3);rr(c,-430,-362,860,730,8,'#f3e6cc');c.save();c.rectangle(-390,-322,780,600);c.clip();bg.grad(c,-390,-322,780,600,'#cbb089','#a98a62');c.new_path();c.arc(0,900,760,PI,2*PI);col(c,'#8f7350');c.fill();person(c,'Young',0,520,1.28,t=.6);col(c,'#a8763e',.42);c.rectangle(-390,-322,780,600);c.fill();c.restore();T(c,'For M., from A.',0,342,48,'#5d4030');c.restore();g=back((t-q[2]['t0'])/.35)
    if g>0: c.save();c.translate(1600,470);c.scale(g,g);T(c,'?',0,130,420,'#ffd84d');c.restore()
INS=dict(msg1=msg1,doorway=doorway,lcard=lcard,chat1=chat1,dress=dress,label1=labelx,label2=lambda c,r,t:labelx(c,r,t,True),battery=batt,bells=bells,window=window,dog=dog,mail=mail,think=think,letters=letters,list=listx,compare=compare,off=off,mother=mother,liam=liam,bike=bike,van=van,road=road,bride=bride,video=video,photo=photo)
# ---- the five question test ----
Q={'quiz1':('Armin Demir.  What is his family name?',['Armin','Demir','Adam'],1,'armin'),'quiz2':('How do we say this:  @',['at','dot','and'],0,'at'),'quiz3':('___ do you spell that?',['What','Who','How'],2,'letters'),'quiz4':("You don't understand the name.",['Good night!','Sorry, can you repeat that, please?','Nice to meet you!'],1,'call'),'quiz5':('Who is the white dress for?',['Anna','Grace','Hanna'],2,'gown')}
def qpic(c,p,t,mood,dn):
    rr(c,160,324,640,600,34,'#1c2340',.16);rr(c,160,310,640,600,34,'#ffffff');c.save();rr(c,170,320,620,580,26);c.clip();bg.grad(c,170,320,620,580,'#dcecf7','#bcd8e8')
    if p=='armin': person(c,A,480,1190,1.3,pose='wave',mood=mood,t=t);rr(c,270,770,420,100,26,'#fffdf7');T(c,'Armin Demir',480,838,56,'#1d2b45')
    elif p=='at': T(c,'@',480,700,330,'#d9541e');T(c,'anna@example.com',480,850,50,'#1d2b45')
    elif p=='letters': [(rr(c,215+i*108,520,98,130,18,'#fffdf7'),T(c,ch,264+i*108,610,80,'#1d2b45')) for i,ch in enumerate('HANNA')];T(c,'?',480,460,130,'#d9541e');T(c,'Hanna',480,790,90,'#5d6b78')
    elif p=='call': person(c,G,480,1230,1.36,pose='phone' if not dn else 'open',mood='nervous' if not dn else 'happy',t=t);T(c,'?',670,470,150,'#d6293a') if not dn else None
    elif p=='gown': gown(c,480,350,1.0)
    c.restore()
def quiz(c,b,r,t):
    q,op,an,pn=Q[b];z=S[r['seg'][-1]];bg.plain(c,'#ffe3a8','#fff6df');dn=t>=z['t0']-.05
    rr(c,120,56,1680,190,44,'#1d2b45');tag(c,'TEST  %s / 5'%b[-1],310,136,'#ffd84d','#1d2b45',300);T(c,q,1130,172,74 if len(q)<24 else 58,'#ffffff');qpic(c,pn,t,'laugh' if dn else 'happy',dn)
    for i,o in enumerate(op):
        g=back((t-r['a']-.5-i*.2)/.35)
        if g<=0: continue
        c.save();c.translate(1330,390+i*190);w=1.04 if dn and i==an else 1;c.scale(g*w,g*w);cl='#ffffff' if not dn else ('#2f9e63' if i==an else '#efe6d2')
        rr(c,-460,-68,920,156,40,'#1c2340',.13);rr(c,-460,-78,920,156,40,cl);tc='#1d2b45' if not dn else ('#ffffff' if i==an else '#b0a898');ell(c,-385,0,42,42,'#ffd84d' if not dn or i==an else '#e2d8c2');T(c,'ABC'[i],-385,17,48,'#1d2b45' if not dn or i==an else '#b0a898');z_=76 if len(o)<16 else 60 if len(o)<22 else 40;T(c,o,45,z_*.34,z_,tc);c.restore()
    if not dn:
        t1=S[r['seg'][-2]]['t1'];u=(t-t1)/(z['t0']-t1-.05)
        if u>0: bar(c,900,945,840,u);T(c,str(max(1,math.ceil((1-u)*4))),1800,985,72,'#e0483c')
    else: rich(c,z['text'],1330,985,52)
LES=('teach1','teach1a','teach1b','teach2','teach2a','sum1','sum2','say0','say1','say2','say3','say4','say5','talk0','talk1','talk2','talk3','talk4','score','bigtest')
SAY={'say1':"What's your first name?",'say2':'How do you spell that?','say3':"What's your phone number?",'say4':"What's your email address?",'say5':'Sorry, can you repeat that, please?'}
def card_(c,x,y,w,h,g,fn):
    if g<=0: return
    c.save();c.translate(x,y);c.scale(g,g);panel(c,-w/2,-h/2,w,h);fn();c.restore()
def icon(c,k,x,y,s=1,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if k=='phone': rr(c,-46,-84,92,168,18,'#1d2b45');rr(c,-37,-70,74,132,8,'#9fdcc0');ell(c,0,72,6,6,'#ffffff');[ell(c,-20+(i%3)*20,-40+(i//3)*28,7,7,'#1d2b45') for i in range(9)]
    elif k=='mail': rr(c,-100,-66,200,132,14,'#ffe9b8');line(c,[(-96,-60),(0,18),(96,-60)],'#d9a94a',9)
    elif k=='first': rr(c,-150,-60,150,120,20,'#d9541e');rr(c,8,-60,150,120,20,'#d5dbe6')
    elif k=='family': rr(c,-158,-60,150,120,20,'#d5dbe6');rr(c,0,-60,150,120,20,'#d9541e')
    c.restore()
def lesson(c,b,r,t,talk,spk):
    q=[S[i] for i in r['seg']];i=max([k for k,s in enumerate(q) if s['t0']-.15<=t] or [0]);s=q[i];la=t-r['a'];on=t<=s['t1']+.05
    nxt=next((z['t0'] for z in S if z['t0']>s['t0']+.01),TOT);u=min(1,max(0,(t-s['t1'])/max(.1,nxt-s['t1']-.3)))
    bg.plain(c,'#cfe8ec' if b[:3]!='tea' else '#e3daf2','#fdf6e3');tk=talk if spk==A and talk>.1 else 0
    ar=lambda x=430,pose='open',mood='happy',f=1,z=1.15:person(c,A,x,1010,z,face=f,pose=pose,mood=mood,talk=tk,t=t)
    if b=='teach1':
        stopbar(c,la);g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3)
        for k,(w,cl) in enumerate((('Armin','#d9541e'),('Demir','#0a8577'))): card_(c,1060+k*510,480,470,240,back((t-frac(s,'We have')-k*.35)/.35),lambda:T(c,w,0,42,116,cl))
    elif b=='teach1a':
        stopbar(c,la);ar(330)
        for k,(w,cl,nm,sub) in enumerate((('Armin','#d9541e','first name','My first'),('Demir','#0a8577','family name','My family'))): card_(c,980+k*560,480,530,460,back((t-frac(s,sub)+.1)/.35),lambda:(T(c,w,0,-10,132,cl),rr(c,-215,70,430,110,34,'#1d2b45'),T(c,nm,0,144,58,'#ffd84d')))
    elif b=='teach1b':
        stopbar(c,la)
        for k,(z,wd,qs,cl) in enumerate(zip(q,('ARMIN','DEMIR'),("What's your first name?","What's your family name?"),('#d9541e','#0a8577'))):
            y=355+k*370;g=back((t-z['t0']+.1)/.35)
            if g<=0: continue
            c.save();c.translate(960,y);c.scale(g,g);panel(c,-860,-165,1720,330);c.restore()
            if g>=1:
                T(c,qs,150,y-60,54,'#1d2b45','l');nm=wd.title();a=frac(z,nm);e=frac(z,'How');f=frac(z,'-'.join(wd))
                if t>a-.1: T(c,nm,150,y+88,110,cl,'l')
                if t>e-.1: T(c,'How do you spell that?',960,y-60,54,'#7a4fb0','l')
                tiles(c,wd,1300,y+66,112,f,z['t1'],t,fc='#e3ebf3')
    elif b=='teach2': stopbar(c,la);g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3);card_(c,1290,480,960,260,back((la-1.2)/.35),lambda:T(c,'armin@example.com',0,28,76,'#1d2b45'))
    elif b=='teach2a':
        stopbar(c,la)
        for k,(z,w,sub) in enumerate((('@','at','This is'),('.','dot','And this'))): card_(c,560+k*800,360,640,300,back((t-frac(q[0],sub)+.1)/.35),lambda:(T(c,z,-150,70 if k==0 else 60,230 if k==0 else 300,'#d9541e'),T(c,'=',10,40,90,'#7c869c'),T(c,w,180,42,112,'#0a8577')))
        g=back((t-q[1]['t0']+.1)/.35)
        def fn():
            f=q[1];a=frac(f,'armin');d=f['t1']-a;P_=[('armin','armin','#1d2b45',0),('@','at','#d9541e',.24),('example','example','#1d2b45',.4),('.','dot','#d9541e',.66),('com','com','#1d2b45',.8)];X=-650
            for w,sy,cl,fr in P_:
                c.select_font_face('Poppins',0,1);c.set_font_size(104);wd=c.text_extents(w)[4];now=a+fr*d-.05<t
                T(c,w,X+wd/2,10,104,cl);T(c,sy,X+wd/2,105,52,'#0a8577','c',1 if now else 0);X+=wd+26 if w in'@.' else wd+26
        card_(c,960,740,1500,330,g,fn)
    elif b=='sum1':
        head(c,'Today you learned')
        if t<q[1]['t0']-.15: card_(c,960,560,1300,430,back(la/.4),lambda:(T(c,'Names, emails',0,-20,120,'#d9541e'),T(c,'and phone numbers',0,120,100,'#d9541e')))
        for k,(z,(w,ex_,ic,cl)) in enumerate(zip(q[1:],(('first name','Armin','first','#d9541e'),('family name','Demir','family','#d9541e'),('phone number','0555 0147','phone','#d9541e'),('email address','armin@example.com','mail','#d9541e')))):
            now=z['t0']-.1<t<z['t1']+.3;card_(c,520+(k%2)*880,370+(k//2)*370,820,330,back((t-z['t0']+.1)/.3)*(1.05 if now else 1),lambda:(icon(c,ic,-275,-5,{'phone':1.2,'mail':.95}.get(ic,.66)),T(c,w,130,-20,66,cl),T(c,ex_,130,75,56 if len(ex_)<12 else 44,'#1d2b45')))
    elif b=='sum2':
        head(c,'You ask')
        for k,(z,L) in enumerate(zip(q,(("What's your name?","What's your phone number?"),('How do you spell that?',),('Sorry, can you repeat that, please?',)))):
            def fn():
                ell(c,-740,0,58,58,'#ffd84d');T(c,['?','ABC','...'][k],-740,[26,16,14][k],[76,44,70][k],'#1d2b45')
                if len(L)==2: rich(c,L[0],-640,-22,64,1,False);rich(c,L[1],-640,70,64,1,False)
                else: rich(c,L[0],-640,26,72,1,False)
            card_(c,960,[330,590,825][k],1660,[280,190,190][k],back((t-z['t0']+.1)/.35),fn)
    elif b in('say0','talk0'):
        ar(520,'open','laugh');g=back(la/.4);c.save();c.translate(1230,480);c.scale(max(.01,g),max(.01,g));panel(c,-480,-230,960,460);T(c,'Now you speak!' if b=='say0' else 'Now answer me!',0,-20,104,'#d9541e');T(c,'Listen and repeat.' if b=='say0' else 'Say it out loud.',0,120,64,'#1d2b45');c.restore()
    elif b in SAY:
        ar(290,'open' if on else 'rest',z=1.1);head(c,'Listen and repeat   %s / 5'%b[-1]);panel(c,540,230,1260,600);rich(c,SAY[b],1170,560,84 if len(SAY[b])<24 else 72 if len(SAY[b])<27 else 60)
        ic={'say1':'first','say2':None,'say3':'phone','say4':'mail','say5':None}[b]
        if on: tag(c,'LISTEN',1170,370,'#1d2b45')
        else: tag(c,'YOUR TURN!',1170,370,'#d9541e');bar(c,850,690,640,u)
        if ic: icon(c,ic,1650,340,.62)
    elif b[:4]=='talk':
        ar(290,('wave' if b in('talk1','talk4') and t<s['t0']+1.4 else 'open') if on else 'rest','laugh' if b=='talk4' else 'happy',z=1.1);head(c,'Talk to Armin');qx={'talk1':"What's your first name?",'talk2':'How do you spell that?','talk3':"And what's your family name?",'talk4':'Nice to meet you!'}[b];x,w=1180,1200
        panel(c,x-w/2,220,w,240);poly(c,[(x-w/2+15,330),(x-w/2-60,380),(x-w/2+15,400)],'#fffdf7');rich(c,qx,x,372,82 if len(qx)<26 else 70)
        if b!='talk4' and not on:
            g=back((t-s['t1'])/.35);c.save();c.translate(x,690);c.scale(max(.01,g),max(.01,g));rr(c,-w/2,-170,w,380,44,'#1d2b45');T(c,'YOU',0,-88,46,'#ffd84d')
            if b=='talk1': T(c,'My first name is ________.',0,40,76,'#ffffff')
            elif b=='talk2': T(c,'_ - _ - _ - _ - _',0,40,96,'#ffffff')
            else: T(c,'My family name is ________.',0,40,74,'#ffffff')
            c.restore();bar(c,x-330,835,660,u)
        if b=='talk4': card_(c,1180,680,700,240,back((la-.4)/.35),lambda:T(c,'Very good!',0,34,96,'#2f9e63'))
    elif b=='bigtest':
        ar(430,'open','laugh' if i==0 else 'happy');g=back(la/.4);c.save();c.translate(1240,500);c.scale(max(.01,g),max(.01,g));panel(c,-500,-330,1000,660);rr(c,-250,-290,500,84,42,'#d6293a');T(c,'BIG TEST',0,-228,58,'#ffffff');T(c,'20 questions',0,-60,118,'#1d2b45');T(c,'Free. No account.',0,40,54,'#0a8577');k=min(1,max(0,(t-q[-1]['t0']+.1)/.35))
        if k>0: rr(c,-430,110,860,170,40,'#ffd84d',k);T(c,'The link is under the video',0,190,52,'#1d2b45','c',k);y=228+math.sin(t*5)*8;line(c,[(0,y-14),(0,y+22)],'#1d2b45',9);line(c,[(-22,y+4),(0,y+26),(22,y+4)],'#1d2b45',9)
        c.restore()
    elif b=='score':
        ar(420,'open','laugh');g=back(la/.4);c.save();c.translate(1230,520);c.scale(max(.01,g),max(.01,g));panel(c,-500,-270,1000,540);T(c,'Your points',0,-130,66,'#1d2b45');T(c,'? / 5',0,70,190,'#d9541e');T(c,'Write it in the comments!',0,195,58,'#0a8577');c.restore()
def frame(t):
    r=next(q for q in R if q['a']<=t<q['b']);idx=[i for i in r['seg'] if S[i]['t0']-.2<=t];ci=idx[-1] if idx else None;cs=S[ci] if idx else None
    talk=B.env[min(len(B.env)-1,int(t*FPS))];spk=cs['spk'] if cs and t<=cs['t1']+.05 else None;b=r['shot'].split(':')[0];la=t-r['a'];tx=cs['text'] if cs else ''
    buf=np.zeros((H,W,4),np.uint8);mk=lambda:cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4)
    if b in LES or b in INS or b in Q or b in('call','callh'):
        sf=mk();c=cairo.Context(sf)
        if b in LES: lesson(c,b,r,t,talk,spk)
        elif b in INS: INS[b](c,r,t)
        elif b in Q: quiz(c,b,r,t)
        else: callx(c,r,t,'g' if b=='call' else 'h',spk,talk,cs)
    else:
        bgn,cast,_=SH[b];j=R.index(r);u=la/max(.1,r['b']-r['a'])
        def camof(sh):
            q=B.cam(sh)
            return (q[0],min(max(q[1],560),640),1.5) if ':' in sh else q
        cx,cy,z=camof(r['shot']);z*=1+.045*u
        if j and R[j-1]['shot'].split(':')[0]==b and R[j-1]['scene']==r['scene']:
            q=camof(R[j-1]['shot']);e=ease(la/.55);z=q[2]*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        cv2.warpAffine(B.getbg(bgn),np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]]),(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sf=mk();c=cairo.Context(sf);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z)
        if b=='home':
            rain(c,150,140,470,350,t,34,.6);line(c,[(385,140),(385,490)],'#f1e8d8',10)
            # the phone on a small table
            tq=tt('And now his phone rings');rg=tq-1.2<t<tq+3;sx=math.sin(t*46)*5 if rg else 0;ell(c,1480,1012,120,14,'#1c2340',.2);line(c,[(1480,860),(1480,1004)],'#5d4030',18);ell(c,1480,856,120,20,'#8a5a3c');ell(c,1480,850,120,18,'#a9744b');c.save();c.translate(1480+sx,846);c.rotate(-.06);rr(c,-46,-13,92,16,6,'#0d1322');c.restore()
            if rg: [(c.new_path(),c.arc(1480,820,50+k*34,PI*1.22,PI*1.78),col(c,'#ffd84d',.5+.5*math.sin(t*14-k)),c.set_line_width(9),c.stroke()) for k in range(3)]
        if b=='house': box(c,960,850,.9)
        if b=='face':
            carvan(c,1010-560,880,t,0,None,'sad',.0001);c.save();c.restore();0
        for p in cast:
            k=dict(p);nm=k.pop('n');wh=k.pop('who');X=k.pop('x');Y=k.pop('y');sc=k.pop('s');sp=spk==nm
            if b=='home':
                if 'white dress' in tx or 'wrong address' in tx: k['mood']='wow' if 'dress' in tx else 'nervous'
                if 'Who is it' in tx: k['pose']='shy';k['mood']='serious'
                if 'I know Hanna' in tx: k['mood']='laugh';k['pose']='up'
                if cs and 'phone rings' in tx: k['mood']='wow'
                if r['seg'][0]==0: k['mood']='happy'
            if b=='house': k['mood']='sad' if 'No one' in tx or 'third bell' in tx else 'happy' if 'Grace is at' in tx else 'nervous';k['pose']='show' if 'third bell' in tx else 'rest'
            if b=='face':
                if nm==G: k['mood']='serious' if t<tt("It's you! The wrong")-.3 else 'happy'
                if nm==A: k['mood']='nervous' if t<tt("It's you! The wrong") else 'happy'
                if nm==A and tx=='A-R-M-I-N!': k['pose']='up'
            if b=='farm':
                if nm=='Hanna': k['mood']='laugh' if t>tt('Her mother looks') else 'happy'
                if nm=='Liam' and t>tt('Her mother looks'): k['mood']='laugh'
                if nm==A and not sp and 'right number' in tx: k['mood']='laugh'
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose'] in('rest','shy'): k['pose']='self' if re.search(r"^(It's me|Yes! I'm)",tx) else 'open'
                if k['mood'] in('wow','laugh'): k['mood']='happy'
            person(c,wh,X,Y,sc,t=t,**k)
            if b=='farm' and nm==A and ('someone on my phone' in tx or 'right number' in tx) : 
                hx,hy_=(158,-338) if k['pose']=='open' else (86,-198);c.save();c.translate(X-hx*sc,Y+hy_*sc-34*sc);c.rotate(-.1);rr(c,-24,-44,48,88,9,'#0d1322');rr(c,-19,-36,38,70,4,'#f3dcc4');c.restore()
        if b in('house','face'): rain(c,0,0,1920,1080,t,120,.5)
        c.restore()
        if b=='house' and cs and 'Park Street' in tx: label(c,'14 Park Street',420,130,74,back((t-frac(cs,'14'))/.35),'#1d2b45')
        if b=='house' and cs and 'third bell' in tx: label(c,'BELL',960,170,100,back((t-frac(cs,'Bell'))/.35),'#1f8a5b')
        if b=='farm' and 'nine' in tx:
            g=back((la-.6)/.35)
            if g>0: c.save();c.translate(230,110);c.scale(g,g);rr(c,-160,-60,320,112,44,'#1d2b45');T(c,'9:00',0,22,80,'#ffd84d');c.restore()
        if b=='face' and tx=='A-R-M-I-N!': tiles(c,'ARMIN',960,170,130,cs['t0'],cs['t1'],t)
        if b=='end':
            g=back((t-tt('Next lesson')+.1)/.4)
            if g>0: c.save();c.translate(960,130);c.scale(g*.78,g*.78);rr(c,-760,-130,1520,260,40,'#1d2b45');T(c,'NEXT: LESSON 5 OF 40',0,-55,42,'#ffd84d');T(c,'Family words',0,55,92,'#ffffff');c.restore()
            elif t>tt('But please')-.1: rr(c,260,40,1400,190,60,'#d6293a');T(c,'No phone numbers! No emails!',960,162,76,'#ffffff')
            else: rr(c,260,40,1400,190,60,'#1d2b45');T(c,"I'm Armin. A-R-M-I-N. And YOU?",960,162,74,'#ffd84d')
    if ci is not None and b not in Q and (b not in LES or b=='teach1' or b=='teach2') and b not in('lcard',) and t<=cs['t1']+.8: B.caption(c,ci,t)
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
