from kit import *
import kit
from things import *
import things
from shop import *
import shop
SA='Sam';RU='Ruth';GR='Grace'
B.CW={'euro','euros','card','cash','change'};B.NW={'How','much'}
OPT.update(armin='ArminD',caption_les=('teach1','teach2'))
GN,OR,NV,YE,RD='#0a8577','#d9541e','#1d2b45','#ffd84d','#d6293a'
def glowring(c,x,y,r,t,cl=YE):
    for i in range(10): a=i*PI/5+t*.5;line(c,[(x+math.cos(a)*r,y+math.sin(a)*r),(x+math.cos(a)*r*1.22,y+math.sin(a)*r*1.22)],cl,9,.9)
def cross(c,x,y,r,g,cl=RD):
    if g>0: r*=g;line(c,[(x-r,y-r),(x+r,y+r)],'#ffffff',44);line(c,[(x+r,y-r),(x-r,y+r)],'#ffffff',44);line(c,[(x-r,y-r),(x+r,y+r)],cl,28);line(c,[(x+r,y-r),(x-r,y+r)],cl,28)
def check(c,x,y,r,g,cl='#2f9e63'):
    if g>0: r*=g;P_=[(x-r,y),(x-r*.3,y+r*.7),(x+r,y-r*.7)];line(c,P_,'#ffffff',44);line(c,P_,cl,28)
def arrow(c,x0,y0,x1,y1,cl=YE,w=16,g=1):
    if g<=0: return
    x1,y1=x0+(x1-x0)*min(1,g),y0+(y1-y0)*min(1,g);a=math.atan2(y1-y0,x1-x0);line(c,[(x0,y0),(x1,y1)],'#10182c',w+10,.35);line(c,[(x0,y0),(x1,y1)],cl,w);[line(c,[(x1,y1),(x1-math.cos(a+d)*w*2.6,y1-math.sin(a+d)*w*2.6)],cl,w) for d in(-.6,.6)]
def heart(c,x,y,z,a=1):
    if z<=0: return
    c.save();c.translate(x,y);c.scale(z,z);c.new_path();c.move_to(0,46);c.curve_to(-90,-20,-46,-80,0,-34);c.curve_to(46,-80,90,-20,0,46);c.close_path();col(c,'#e0486a',a);c.fill();c.restore()
def clampc(cx,cy,z): return min(max(cx,960/z),1920-960/z),min(max(cy,540/z),1080-540/z)
def confetti(c,t,t0,n=70,seed=1):
    u=t-t0
    if u<0: return
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(40,1880);v=r.uniform(170,330);y=-60-r.uniform(0,500)+v*u;cl=r.choice([YE,RD,'#3f7fb8','#2f9a7a','#e58aa0','#ffffff'])
        if y<1100: c.save();c.translate(x+math.sin(u*3+i)*26,y);c.rotate(u*r.uniform(-4,4)+i);rr(c,-11,-6,22,12,2,cl);c.restore()
def stars(c,x,y,t,r=70):
    for i in range(3): a=t*4+i*2.1;[line(c,[(x+math.cos(a)*r-12*math.cos(d),y+math.sin(a)*r*.35-12*math.sin(d)),(x+math.cos(a)*r+12*math.cos(d),y+math.sin(a)*r*.35+12*math.sin(d))],'#ffb52e',7) for d in(0,PI/3,2*PI/3)]
AD='ArminW'
OFF=dict(tomatoes=5,cheese=8,fish=14,coffee=7,chocolate=6,eggs=3,cake=1,flower=3)   # 47 euros
eur=lambda n:'%d €'%n
def lol(c,w,x,y,s,t,face=1,on=1,**k):
    """somebody who laughs"""
    p=hash_(w)%7;person(c,w,x,y-(abs(math.sin(t*7+p))*9*s if on else 0),s,face=face,mood=k.pop('mood','laugh' if on else 'happy'),t=t+p,**k)
def haha(c,x,y,t,g=1,z=64):
    if g>0: r=.05*math.sin(t*8+x);c.save();c.translate(x,y+math.sin(t*6+x)*6);c.rotate(r);label(c,'Ha ha!',0,0,z,g,RD);c.restore()
def babycar(c,x,y,s,t,on=1,f=1):
    """a trolley with a baby in it"""
    def mid(): c.save();c.translate(30,-112);person(c,'Baby',0,40-(abs(math.sin(t*8))*8 if on else 0),1.02,mood='laugh' if on else 'wow',t=t,legs=False);c.restore()
    trolley(c,x,y,s,f,(),mid)
def think_(c,x,y,rx,ry,g,fn,dots=()):
    if g<=0: return
    [ell(c,a,b,w*g,w*g,'#ffffff') for a,b,w in dots];ell(c,x,y,rx*g,ry*g,'#ffffff')
    if g>.7: c.save();c.save();c.translate(x,y);c.scale(rx*.97*g,ry*.97*g);c.new_path();c.arc(0,0,1,0,2*PI);c.restore();c.clip();fn();c.restore()
def dim(c,a=.3): rr(c,0,0,W,H,0,'#10182c',a)
# ---- opening ----
def hands(c,r,t):
    q=segs(r);la=t-r['a'];z=1.0+.02*la;c.save();c.translate(960-960*z,540-540*z);c.scale(z,z);scene(c,'market',-600,-150,1.45);dim(c,.12);co=at('now, the coffee','coffee');up=t>co-.5
    good(c,'coffee',1420,175,1.35);glowring(c,1420,180,165,t) if t>co else None
    person(c,AD,880,1330,1.75,face=1 if up else 0,look=1 if up else 0,mood='happy',pose='open',legs=False,t=0);wallet(c,600,700,1.05,-.12);good(c,'eggs',1168,672,1.15);c.restore()
    label(c,'wallet',330,560,92,pop(t,at('his wallet, and','wallet')));label(c,'12 eggs',1540,690,92,pop(t,at('and twelve eggs','twelve')));label(c,'coffee',1690,330,84,pop(t,co))
def arc_(u,p0,p1,h): return p0[0]+(p1[0]-p0[0])*u,p0[1]+(p1[1]-p0[1])*u-h*4*u*(1-u)
def fly(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];ok=q[1]['t0']-.25;u=min(1,max(0,(la-.15)/1.75));sx=math.sin(la*50)*12*max(0,1-la/.5);c.save();c.translate(sx,0);scene(c,'market',-600,-150,1.45);dim(c,.12)
    # wallet and one egg come down behind him
    if u<1:
        x,y=arc_(u,(600,760),(905,640),620);wallet(c,x,y,1.0,la*7);x,y=arc_(min(1,u*1.05),(1150,740),(850,660),560);egg(c,x,y,42)
    person(c,AD,880,1330,1.75,face=0,look=0,mood='wow' if t<ok else 'laugh' if not tkof(cs,A,t) else 'happy',pose='up' if t<ok else 'open',legs=False,talk=tkof(cs,A,t),t=t if t<ok else 0)
    if u<1:
        x,y=arc_(u,(1420,175),(620,690),170);good(c,'coffee',x,y,1.25,-la*6);x,y=arc_(u,(1168,680),(1150,660),430);good(c,'eggs',x,y,1.15,math.sin(la*3)*.7);[egg(c,*arc_(min(1,u*1.1),(1168+k*20,680),(1120+k*30,660),470+(k%3)*70),36) for k in range(-3,4)] if u<.9 else None
    else: good(c,'coffee',612,672,1.2,-.1);good(c,'eggs',1164,672,1.15)
    c.restore()
    if t<ok: label(c,'Oh no!',1560,250,120,pop(t,q[0]['t0']),RD)
    else: check(c,1560,420,110,pop(t,q[1]['t0']+.5))
def laugh1(c,r,t):
    q=segs(r);la=t-r['a'];scene(c,'market',-60-6*la,-40,1.25);trolley(c,1560,1010,1.35,1,[('coffee',-60,-225,.62),('eggs',60,-215,.62)]);person(c,AD,1210,1050,1.42,face=1,mood='happy',t=t);lol(c,RU,560,1050,1.42,t,1);haha(c,300,300,t,pop(t,at('a woman is laughing','laughing')),76)
    g=pop(t,at('Why?'));T(c,'?',930,480,330*max(.01,g),'#10182c',a=.35) if g>0 else None;T(c,'?',922,470,330*max(.01,g),YE) if g>0 else None
def lcard(c,r,t):
    lessoncard(c,r,t,8,'Shopping','at the supermarket','How much is it?','By card, or in cash?',bgc='#8a3557',ring='#a34a6e',z1=150,z2=92,who='ArminAp')
    for k,(n,x,y,s) in enumerate((('cheese',1130,240,.95),('tomatoes',1790,250,.95),('fish',1120,860,.95),('cake',1800,850,.95))):
        g=pop(t,at('How much is it? Let','How')+k*.3)
        if g>0: ell(c,x,y,128*g,128*g,'#fffdf7');good(c,n,x,y-4,.82*g);price(c,x,y+118,.62,eur(OFF[n]),g)
LISTI=[('coffee','coffee','coffee'),('eggs','eggs','eggs'),('tomatoes','tomatoes','tomatoes'),('cheese','cheese','cheese'),('fish','a fish','fish'),('chocolate','chocolate','chocolate'),('cake','a small cake','small cake'),('flower','a flower','flower')]
def listx(c,r,t):
    q=segs(r);la=t-r['a'];scene(c,'market',-300,-190,1.3);dim(c,.35);c.save();c.translate(960,60*(1-ease(la/.5)));rr(c,-690,52,1390,740,16,'#10182c',.3);rr(c,-700,40,1390,740,16,'#fffdf4');rr(c,-700,40,1390,110,16,'#8a3557');T(c,'SHOPPING LIST',0,120,72,'#ffffff')
    for i,(n,w,k) in enumerate(LISTI):
        x=-530+(i//4)*690;y=232+(i%4)*144;a=at('The coffee and the eggs are here',k) if i<2 else at('Now he needs',k);g=pop(t,a)
        rr(c,x-128,y-34,52,52,10,'#ffffff');rr(c,x-128,y-34,52,52,10);col(c,NV);c.set_line_width(5);c.stroke()
        if g>0: good(c,n,x+10,y-6 if n!='flower' else y,(.52 if n not in('flower',) else .5)*g);T(c,w,x+100,y+18,62,NV,'l',min(1,g))
        if i<2 and g>0: check(c,x-100,y-10,30,pop(t,a+.3))
    c.restore()
# ---- the counters ----
def crowdL(c,t,n,bk=0,on=1,y=985,s=.98,x0=130,dx=190):
    """the people behind Armin"""
    for i,w in list(enumerate((RU,'Cu1','Cu2','Cu3','Cu4')[:n])): lol(c,w,x0+i*dx,y-(i%2)*24,s,t,1,on)
def front(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=q[1]['t0']-.2;h=q[2]['t0']-.2;field_(c,'freshbg');person(c,SA,1560,930,1.08,face=-1,mood='serious' if t<b else 'happy',t=t);vegcounter(c,1240)
    lol(c,RU,190,1000,1.08,t,1,t>b);lol(c,'Cu1',470,985,1.08,t,1,t>b);person(c,AD,900,1010,1.12,face=1 if t<h else 0,mood='happy' if t<b else 'nervous',pose='hair' if t>h else 'rest',talk=tkof(cs,A,t),t=t)
    if t<b: g=pop(t,at('in front of Armin','in front'));label(c,'in front of Armin',1225,415,62,g,GN);arrow(c,1000,300,1440,300,GN,18,(t-at('in front of Armin','in front'))/.4);cross(c,1560,250,0,0)
    elif t<h: g=pop(t,at('But behind Armin','behind'));label(c,'behind Armin',400,170,84,g,OR);arrow(c,840,290,300,290,OR,18,(t-at('But behind Armin','behind'))/.4)
    else: label(c,'hair',1090,330,88,pop(t,at('Is it my hair','hair')))
def vegcounter(c,x=1090,y=700):
    counter(c,x,1920-x+40,y);n=(1920-x)/2;X1,X2=x+n*.45,x+n*1.45
    rr(c,X1-150,y-26,300,34,6,'#b98a56');good(c,'tomatoes',X1,y-84,.95);rr(c,X2-150,y-14,300,22,8,'#ffffff');good(c,'cheese',X2,y-88,.95)
def fishcounter(c,x=1090,y=700):
    counter(c,x,1920-x+40,y,'#4b82a8','#dfeef4');[ell(c,x+30+k*46,y-8,34,20,'#ffffff' if k%2 else '#d5eaf2') for k in range(int((1920-x)//46)+1)]
    if x>1000: good(c,'fish',x+160,y-52,.9)
def flowercounter(c,x=1090,y=700): counter(c,x,1920-x+40,y,'#b9668a','#f3d3df')
def handover(c,t,a,n,p0,p1,s=.9):
    """a thing goes from p0 to p1 at time a"""
    u=ease((t-a)/.8)
    if 0<u: x,y=arc_(u,p0,p1,60);good(c,n,x,y,s*(1-.2*u)) if u<1 or t<a+1.6 else None
# ---- mirror ----
def mirror(c,r,t):
    q=segs(r);la=t-r['a'];f=at('He looks at his face','He')-.2;ft=at('And his foot','And')-.2;scene(c,'market',-700,-150,1.4);dim(c,.2)
    X,Y,w,h=560,40,800,760;rr(c,X-34,Y-24,w+68,h+68,40,'#10182c',.3);rr(c,X-34,Y-34,w+68,h+68,40,'#8a5a3c');rr(c,X-20,Y-20,w+40,h+40,30,'#c98f5b')
    c.save();rr(c,X,Y,w,h,20);c.clip();bg.grad(c,X,Y,w,h,'#dceaee','#b9cfd6')
    A_=(960,1360,1.95);F_=(960,1560,2.4);G_=(870,760,2.4)
    if t<f: u=0;P0=P1=A_
    elif t<ft: u=ease((t-f)/.6);P0,P1=A_,F_
    else: u=ease((t-ft)/.6);P0,P1=F_,G_
    x,y,s=[a+(b-a)*u for a,b in zip(P0,P1)];person(c,AD,x,y,s,face=0,mood='nervous' if t<f else 'happy' if t<ft else 'serious',pose='hair' if t<f else 'rest',t=t);line(c,[(X+60,Y+420),(X+300,Y+40)],'#ffffff',34,.28);line(c,[(X+130,Y+470),(X+360,Y+100)],'#ffffff',12,.28);c.restore()
    for a,ok,w_ in((at('looks at his hair','hair'),at('looks at his hair',"It's OK"),'hair'),(at('He looks at his face','face'),at('He looks at his face',"It's OK"),'face')):
        if a<t<(f if w_=='hair' else ft): label(c,w_,270,300,110,pop(t,a));check(c,1650,330,110,pop(t,ok))
    if t>ft: label(c,'foot',270,300,110,pop(t,at('And his foot','foot')));T(c,'Ha ha?',1650,320,90*max(.01,pop(t,at("But it isn't funny","funny"))),'#ffffff') if t>at("But it isn't funny","funny") else None;cross(c,1650,300,110,pop(t,at("But it isn't funny","funny")+.3))
    label(c,'mirror',1650,330,96,pop(t,at('Look, a mirror','mirror')) if t<at('looks at his hair','hair')-.1 else 0)
def babyx(c,r,t):
    q=segs(r);la=t-r['a'];scene(c,'fishbg',-40-8*la,-80,1.2);person(c,AD,1700,1040,1.3,face=1,mood='nervous',t=t);lol(c,'Cu1',820,1040,1.25,t);lol(c,RU,1210,1050,1.3,t);lol(c,'Cu2',330,1040,1.25,t);b=at('And a baby','baby');babycar(c,560,1070,1.35,t,t>b-.3)
    haha(c,1210,190,t,pop(t,at('three people','three')));haha(c,800,170,t+1,pop(t,at('three people','three')+.4));haha(c,250,240,t+2,pop(t,at('three people','three')+.8));label(c,'baby',590,470,84,pop(t,b))
def onex(c,r,t):
    q=segs(r);cs=now_(q,t);f=at("She's a very good friend","She's");scene(c,'flowerbg',-300,-120,1.4);dim(c,.15);person(c,'SamB',1500,1240,1.6,face=-1,mood='serious' if t<f+1 else 'laugh',legs=False,t=t);person(c,AD,560,1260,1.65,face=1,mood='happy',pose='give',talk=tkof(cs,A,t),blush=1,legs=False,t=t);good(c,'flower',560+247,660,1.3)
    think_(c,1040,240,215,195,pop(t,f),lambda:(bg.grad(c,800,0,480,480,'#ffe3d3','#f6b8a8'),person(c,'GraceD',1040,1000,1.5,mood='happy',legs=False,t=t)),((800,470,16),(860,410,26)));heart(c,1290,160,.7*(1+.08*math.sin(t*6))*max(0,pop(t,f+.5)))
# ---- till ----
ORDER=['fish','cheese','coffee','chocolate','tomatoes','eggs','cake','flower'];BX={n:860+i*0 for i,n in enumerate(ORDER)}
BELT={'cake':(770,.62),'flower':(890,.62),'eggs':(1010,.62),'tomatoes':(1135,.62),'chocolate':(1255,.6),'coffee':(1370,.62),'cheese':(1490,.62),'fish':(1630,.7)}
GO=[(at('No fish, thank','No fish'),'fish'),(at('No cheese, thank','No cheese'),'cheese')]+[(at('No coffee',w),n) for w,n in(('No coffee','coffee'),('No chocolate','chocolate'),('No tomatoes','tomatoes'),('no eggs','eggs'))]
PILE={'fish':(1560,640,.9),'cheese':(1560,560,.85),'coffee':(1500,476,.75),'chocolate':(1630,490,.75),'tomatoes':(1560,392,.8),'eggs':(1560,318,.8)}
BACK=at('Everything, please','Everything')
def left_(t):
    if t>BACK: return 43
    return 47-sum(OFF[n] for a,n in GO if t>a+.25)
def disp(c,t,x=960,y=165,s=1,v=None):
    v=left_(t) if v is None else v;ch=max([a+.25 for a,n in GO if a+.25<t]+[0,BACK if t>BACK else 0]);z=1+.22*max(0,1-(t-ch)/.35) if t-ch<.35 else 1
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-215,-120,430,240,26,'#10182c',.25);rr(c,-215,-128,430,240,26,'#1c2536');rr(c,-195,-108,390,200,16,'#0f2b22');T(c,'TOTAL',0,-58,40,'#8fe0b0');c.scale(z,z);T(c,eur(v),0,60,128,'#7dffb0');c.restore()
def tillfg(c,t,show=1,x0=700,y=760):
    """belt with the shopping, scanner; Sam stands behind it"""
    counter(c,x0,1920-x0+40,y,'#8d98a4','#5d6a74');rr(c,x0,y+3,1000,20,8,'#2a303c');[line(c,[(x0+30+k*60+(0),y+3),(x0+20+k*60,y+22)],'#48525f',4) for k in range(16)];rr(c,1740,y-6,120,24,6,'#d6293a',.8)
    if not show: return
    for n,(x,z) in BELT.items():
        a=[q for q,m in GO if m==n]
        if t>BACK or not a or t<a[0]: 
            if t>BACK and a: u=ease((t-BACK-.1*ORDER.index(n))/.6);X,Y=PILE[n][:2];xx,yy=arc_(u,(X,Y),(x,y-88*z),90);good(c,n,xx,yy,z)
            else: good(c,n,x,y-88*z if n!='flower' else y-100*z,z)
def pile(c,t):
    if t>BACK: return
    for a,n in GO:
        if t>a: u=ease((t-a)/.6);x,z=BELT[n];X,Y,s=PILE[n];xx,yy=arc_(u,(x,700),(X,Y+20),110);good(c,n,xx,yy,z+(s-z)*u)
def tillrow(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];z=1.03+.006*la;c.save();c.translate(960-960*z,540-560*z);c.scale(z,z);field_(c,'tillbg');lol(c,RU,110,1010,1.0,t,1,b!='all' or t>1e9);person(c,'SamT',1560,960,1.12,face=-1,mood=('happy' if b in('down',) else 'nervous') if b!='all' else 'wow',talk=tkof(cs,SA,t),pose='open' if tkof(cs,SA,t) else 'rest',t=t);tillfg(c,t);pile(c,t)
    person(c,AD,470,1020,1.15,face=1,mood='nervous' if b in('down','down2') else 'laugh' if b=='all' else 'sad',pose='open' if tkof(cs,A,t) else 'rest',talk=tkof(cs,A,t),t=t);c.restore();oh_=[s for s in q if s['spk']=='Class'];disp(c,t,960,170,1.0) if not(oh_ and t>oh_[0]['t0']-.35) else None
    if b=='four':
        k=tt('One small cake, and one flower. It');g=[s for s in q if s['text']=='Here you are.'];n5=g[0]['t0'] if g else 1e9;ch=at('here is your change','here');u=ease((t-n5)/.9)
        if t>n5 and t<ch: x,y=arc_(u,(640,560),(1290,520),60);note(c,x,y,.8,rot=-.05);label(c,'5 €',x,y-150,80,pop(t,n5+.3))
        if t>ch-.1: u=ease((t-ch)/1.0);x,y=arc_(u,(1290,520),(690,540),80);coin(c,x,y,64);label(c,'change: 1 €',x+130,y-140,80,pop(t,at('here is your change','change')))
    if b=='all':
        o=[s for s in q if s['spk']=='Class']
        if o and t>o[0]['t0']-.35:
            dim(c,.35)
            for i,w in enumerate((RU,'Cu1','Cu2','Cu3','Tom')): g=pop(t,o[0]['t0']-.3+i*.06);head_(c,w,300+i*330,520+(i%2)*60,150*g,t,'wow',('#ffe0c9','#dcebf6','#dff3e6','#fff0cf','#cfe6e2')[i],tk_(t) if t<o[0]['t1'] else 0) if g>0 else None
            label(c,'Oh no!',960,210,130,pop(t,o[0]['t0']),RD)
    for a,n in GO:
        if b in('down','down2') and a<t<a+.75 and False: pass
    if b=='down':
        a=at('How much is the fish?','fish') if t<tt('No cheese, thank') and t<tt('No fish, thank') else at('How much is the cheese? ' if 0 else 'No fish, thank you. How much is the cheese','cheese');n='fish' if t<tt('No fish, thank') else 'cheese'
        ans=tt('Fourteen euros.') if n=='fish' else tt('Eight euros.');price(c,BELT[n][0]*1.03-20,600 if 0 else 560,.9,eur(OFF[n]),pop(t,ans)) if t<[a for a,m in GO if m==n][0] else None
    if b=='down2':
        for a,n in GO[2:]:
            if a<t<a+.9: label(c,{'coffee':'coffee','chocolate':'chocolate','tomatoes':'tomatoes','eggs':'eggs'}[n],960,390,80,pop(t,a))
def beep(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];IT=[('cake',at('The cake is one','cake'),at('The cake is one','one')),('chocolate',at('The chocolate is six','chocolate'),at('The chocolate is six','six')),('coffee',at('The coffee is seven','coffee'),at('The coffee is seven','seven'))];eg=at('And twelve eggs','twelve');only=at('only eleven eggs','only')
    if t<eg-.35:
        scene(c,'tillbg',-900,-330,1.6);counter(c,-40,2000,700,'#8d98a4','#5d6a74');rr(c,-40,704,2000,34,8,'#2a303c');rr(c,900,520,16,200,6,'#48525f');rr(c,860,500,96,40,12,'#2a303c')
        head_(c,'SamT',250,250,170,t,'happy','#f6dcd8',tkof(cs,SA,t))
        for i,(n,a,b) in enumerate(IT):
            e_=IT[i+1][1]-.45 if i<2 else eg-.35;x=960+max(0,a-.12-t)*1900 if t<e_ else 960-(t-e_)*2600
            
            if a<t<e_+.1: line(c,[(907,540),(960,690)],RD,6,.55*(.5+.5*math.sin(t*30)))
            if -200<x<2150: good(c,n,x,555,1.5)
            if a<t<e_+.1: price(c,1420,330,1.7,eur(OFF[n]),pop(t,b));label(c,n,830,300,100,pop(t,a))
        return
    bg.grad(c,0,0,W,H,'#dfe9e4','#b4cbc2');bg.lampglow(c,960,480,900,.35);rr(c,330,214,1260,520,60,'#10182c',.22);rr(c,330,200,1260,520,60,'#8fa39a');n=0
    for k in range(12):
        x=440+(k%6)*208;y=335+(k//6)*250;ell(c,x,y,88,98,'#6f857b');a=eg+.25+k*.10;g=pop(t,a,.2)
        if k==11:
            if t>only-.4: g=pop(t,only-.4);T(c,'?',x,y+58,170*g,YE)
        elif g>0: egg(c,x,y-6,86*g)
    label(c,'12 eggs' if t<only-.3 else '11 eggs!',960,110,110,pop(t,eg if t<only-.3 else at('only eleven eggs','eleven')),OR if t<only-.3 else RD)
    head_(c,'SamT',190,420 if 0 else 640,130,t,'wow' if t>only-.4 else 'happy','#f6dcd8',tkof(cs,SA,t));g=pop(t,tt('Eleven? OK')-.2);head_(c,AD,1740,640,130*g,t,'happy','#ffe9c2',tkof(cs,A,t)) if g>0 else None
def receipt(c,x,y,s,g):
    if g<=0: return
    c.save();c.translate(x,y);c.scale(s*g,s*g);rr(c,-190,-300,392,640,6,'#10182c',.22);rr(c,-196,-310,392,640,6,'#fffef8');[poly(c,[(-196+i*28,330),(-182+i*28,346),(-168+i*28,330)],'#fffef8') for i in range(14)]
    for i,n in enumerate(('tomatoes','cheese','fish','coffee','chocolate','eggs','cake','flower')): T(c,n,-170,-250+i*56,38,NV,'l');T(c,eur(OFF[n]),120,-250+i*56,38,NV)
    line(c,[(-170,200),(170,200)],NV,4);T(c,'TOTAL',-170,268,52,NV,'l');T(c,'47 €',110,268,56,OR);c.restore()
def total(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'tillbg',-560,-130,1.35);dim(c,.12);person(c,'SamT',1440,1130,1.45,face=-1,mood='happy',pose='open',talk=tkof(cs,SA,t),t=t,legs=False);counter(c,1000,1000,850,'#8d98a4','#5d6a74');receipt(c,420,420,1.05,pop(t,r['a']+.1));disp(c,t,980,200,1.05,47)
    g=pop(t,at('By card, or in cash?','card'));bankcard(c,820,560,.72*max(.01,g),-.08) if g>0 else None;g=pop(t,at('By card, or in cash?','cash'))
    if g>0: note(c,1120 if 0 else 830,760,.62*g,rot=.06);coin(c,985,770,46*g)
def walletq(c,r,t):
    q=segs(r);cs=now_(q,t);b=q[0];on=frac(b,'One moment') if 'One moment' in b['text'] else tt('One moment. Where is my wallet');scene(c,'tillbg',-120,-130,1.35);dim(c,.2);person(c,AD,900,1290,1.7,face=0,look=math.sin(t*4) if t>on else 0,mood='happy' if t<on else 'wow' if t>on+2.2 else 'nervous',pose=('open' if t<on else ('self' if int((t-on)*2)%2 else 'shy') if t<on+2 else 'open'),talk=tkof(cs,A,t),legs=False,t=t)
    w=at('Where is my wallet','wallet');think_(c,1560,300,230,190,pop(t,w-.2),lambda:(bg.grad(c,1300,80,520,440,'#fff3d8','#f4d9a8'),wallet(c,1560,300,1.2,-.08)),((1210,480,16),(1290,420,28)));T(c,'?',1560,350,250*max(.01,pop(t,w+.2)),RD) if t>w+.2 else None;label(c,'wallet?',340,300,110,pop(t,w),RD)
def bagx(c,r,t):
    q=segs(r);la=t-r['a'];scene(c,'tillbg',-300,-140,1.4);dim(c,.35);k=at('There is a key','key');n=at('There is a red nose','red');w=at('there is no wallet','no wallet');head_(c,AD,300,330,210,t,'nervous' if t<w else 'sad','#ffe9c2')
    c.save();c.translate(1010,560);c.rotate(.02*math.sin(t*6));c.new_path();c.move_to(-260,-120);c.curve_to(-240,-470,240,-470,260,-120);col(c,'#6b4a34');c.set_line_width(40);c.stroke();ell(c,0,-110,340,74,'#3a261a')
    g=pop(t,k);key_(c,-190,-190-40*g,1.35*g,-.3,'#d8b04a') if g>0 else None;g=pop(t,n);(ell(c,120,-200,84*g,84*g,'#c42338'),ell(c,112,-210,72*g,72*g,'#e8394c'),ell(c,86,-240,20*g,15*g,'#ffffff',.8)) if g>0 else None
    rr(c,-340,-110,680,370,56,'#8a6246');rr(c,-340,-110,680,34,16,'#a9764c');rr(c,-46,30,92,80,14,'#f2c230');c.restore()
    label(c,'key',690,250,92,pop(t,k) if t<w else 0);label(c,'red nose',1420,300,92,pop(t,n) if t<w else 0);g=pop(t,w)
    if g>0: wallet(c,1580,330,1.35*g,-.06);cross(c,1580,330,150,pop(t,w+.3));label(c,'no wallet',1580,570,96,g,RD)
QX=[('Tom',150),('Cu4',360),('Cu3',560),('Cu2',760),('Cu1',990),(RU,1200)]
def queue(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];stop=tt('Why are you laughing','t1') if 0 else [s for s in S if 'Why are you laughing' in s['text']][0]['t1']+.2;on=t<stop if b!='queue' else t>r['a']+.0;F=b=='queue';R0=any(s['spk']==RU and s['t0']-.3<t<s['t1']+.3 for s in q)
    z=1.02+.01*la if b!='quiet' or t<q[-1]['t0']-.4 or 1 else 1;tx,ty=960,600
    if b=='angry': z=1.04+.03*la;tx=1180
    if b=='quiet': u=ease((t-tt('Your wallet' if 0 else "Young man. Your wallet")+.5)/.8);z=1.03+.42*u;tx=960+420*u;ty=600-60*u
    cx,cy=clampc(tx,ty,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'tillbg');counter(c,1690,300,760,'#8d98a4','#5d6a74')
    for i,(w,x) in enumerate(QX):
        tk=tkof(cs,RU,t) if w==RU else 0;lol(c,w,x,985+(i%2)*20,1.06,t,1,on and not tk,mood=('laugh' if on else 'nervous' if w!=RU else 'happy') if not tk else 'happy',talk=tk,pose=('point' if F else 'open') if w==RU and R0 else 'rest')
    babycar(c,640,1040,1.0,t,on);ang=b!='queue';person(c,AD,1500,1015,1.14,face=1 if not ang else -1,mood='nervous' if F else 'serious' if b=='angry' else 'wow' if t>tt("Young man. Your wallet") else 'sad',pose=('up' if 'moment' in cs['text'] else 'open') if tkof(cs,A,t) or (b=='angry' and cs['spk']==A) else 'rest',talk=tkof(cs,A,t),t=t if b!='queue' or cs['spk']!=A else 0);c.restore()
    if F: label(c,'queue',560,120,96,pop(t,at('there is a long queue','queue')) if t<q[1]['t1']+.6 or 1 and t<tt('Young man! Your')-.2 else 0);g=at('everyone is laughing','laughing') if [s for s in q if 'everyone is laughing' in s['text']] else 1e9;[haha(c,x,y,t+i,pop(t,g+i*.2) if t<tt('Young man! Your')-.2 else 0,58) for i,(x,y) in enumerate(((180,250),(900,220),(1240,250)))]
    if b=='angry':
        for w,n in (('bad foot','bad foot'),('no wallet','no wallet'),('no dinner','no dinner')):
            L=[s for s in q if w in s['text']]
            if L and frac(L[0],w)<t<L[0]['t1']+.5: i=('bad foot','no wallet','no dinner').index(w);label(c,n,300+i*480,140,80,pop(t,frac(L[0],w)),RD)
def five(c,r,t):
    q=segs(r);cs=now_(q,t);b=q[-1]['t0']-.2;scene(c,'tillbg',-300 if t<b else -660,-130,1.35);dim(c,.12)
    if t<b: person(c,AD,620,1260,1.65,face=1,mood='happy',pose='give',talk=tkof(cs,A,t),legs=False,t=t);note(c,1060,560,1.35,rot=-.06+.02*math.sin(t*3));label(c,'cash',1060,280,110,pop(t,at('five euros, in cash','cash')))
    else: person(c,'SamT',1330,1250,1.6,face=-1,mood='wow' if not tkof(cs,SA,t) else 'nervous',pose='open',talk=tkof(cs,SA,t),legs=False,t=t);note(c,380,330,.95,rot=-.05);disp(c,t,400,640,1.0,47);T(c,'?',760,500,260*max(.01,pop(t,b+.4)),RD)
def sad(c,r,t):
    la=t-r['a'];bg.grad(c,0,0,W,H,'#39405c','#23283d');bg.lampglow(c,960,420,820,.5);ell(c,960,800,820,190,'#e9e2d4');ell(c,960,786,820,190,'#fffaf0')
    for x in(480,1440): ell(c,x,760,190,56,'#c9d2d8');ell(c,x,752,186,54,'#ffffff');ell(c,x,752,130,34,'#eef2f4')
    good(c,'cake',760,650,1.0*max(.01,pop(t,at('one small cake','one') if 0 else at('Dinner for two: one','one small')))) if t>at('Dinner for two: one','one small') else None;g=pop(t,at('Dinner for two: one','one flower'))
    if g>0: good(c,'flower',1150,610,1.35*g)
    head_(c,AD,480,360,150,t,'sad','#ffe9c2');head_(c,'GraceD',1440,360,150,t,'wow','#ffe0c9');label(c,'dinner for two',960,150,92,pop(t,at('Dinner for two: one','Dinner')))
def hood(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=q[1]['t0']-.35
    if t<b:
        g0=q[0]['t0'];z=1.03+.34*ease((t-g0+.2)/1.5);scene(c,'tillbg',-200,-200,1.45);dim(c,.35);hoodback(c,960,520+60*(z-.95),z,t,strap=1,inside=lambda:wallet(c,20,-72,.98,-.2))
        if t>at("It's in your hood",'hood'): glowring(c,960+20*z,520+60*(z-.95)-90*z,175*z,t);label(c,'wallet',430,300,100,pop(t,at("It's in your hood",'hood')+.5));label(c,'hood',1500,650,110,pop(t,at("It's in your hood",'hood')));arrow(c,560,350,800,420,YE,16,(t-at("It's in your hood",'hood')-.6)/.3)
        return
    scene(c,'tillbg',-300,-130,1.4);dim(c,.12);person(c,RU,1500,1240,1.5,face=-1,mood='laugh',t=t,legs=False);person(c,AD,640,1270,1.7,face=0,mood='wow',pose='wave' if 0 else 'give',talk=tkof(cs,A,t),legs=False,t=t);wallet(c,905,620,1.15,-.1+.05*math.sin(t*5))
def think(c,r,t):
    la=t-r['a'];scene(c,'tillbg',-300,-130,1.4);dim(c,.2);l=at('Now Armin is laughing','Now');lol(c,AD,450,1260,1.6,t,1,t>l,legs=False,mood='wow' if t<l else 'laugh')
    def fn():
        bg.grad(c,700,0,1200,900,'#eef1ea','#cfd9cf');shelves(c,760,1100,20,560,3,8);u=min(1,max(0,(la-.7)/2.2));y0=600
        def ins():
            if u>=.98: wallet(c,50,-80,.8,-.2)
        x,y=arc_(u,(1100,420),(1262,540),250);x2,y2=arc_(u,(1460,420),(1215,540),180);hoodback(c,1240,y0,.72,t,ins,strap=1)
        if u<.98: wallet(c,x,y,.62,la*6);egg(c,x2,y2,32);x3,y3=arc_(min(1,u*1.2),(1560,140),(960,560),60);good(c,'coffee',x3,y3,.8,-la*4)
    think_(c,1240,400,560,370,pop(t,r['a']+.15),fn,((640,640,20),(720,590,34)))
def pay(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];tm=tt('Armin! And fourteen euros')-.45;bp=[s for s in q if s['text'].startswith('By card, please')][0]['t1']+.15
    if t<tm:
        scene(c,'tillbg',-330,-90,1.22);person(c,'SamT',1440,1040,1.3,face=-1,mood='happy' if t<bp else 'laugh',talk=tkof(cs,SA,t),pose='open' if tkof(cs,SA,t) else 'rest',t=t);counter(c,860,1200,800,'#8d98a4','#5d6a74');rr(c,1010,600,190,220,24,'#2a303c');rr(c,1030,620,150,80,8,'#7dffb0' if t>bp else '#9fd0e4');[rr(c,1034+(k%3)*50,714+(k//3)*28,40,20,5,'#dfe4ea') for k in range(9)];T(c,'OK' if t>bp else '43 €',1105,682,52,NV)
        person(c,AD,520,1060,1.3,face=1,mood='happy',pose='give',talk=tkof(cs,A,t),t=t);u=ease((t-tt('By card, please!',1 if len([s for s in S if 'By card, please!' in s['text']])>1 else 0)+.1)/.8);bankcard(c,720+290*u,590+0*u,.6,.1) if t<bp+.8 else None;disp(c,t,915,170,1.0,43);check(c,1330,190,70,pop(t,bp));return
    scene(c,'tillbg',-60,-90,1.22);u=ease((t-tm)/.8);person(c,'Tom',300*u+40,1050,1.32,face=1,mood='happy',pose='open' if tkof(cs,'Tom',t) else 'rest',talk=tkof(cs,'Tom',t),t=t);person(c,AD,1130,1060,1.32,face=-1,mood='wow' if cs['spk']!=A else 'laugh' if not tkof(cs,A,t) else 'happy',pose='rest' if cs['spk']!=A else 'open',talk=tkof(cs,A,t),t=t);g=pop(t,at('And fourteen euros for','fourteen'));price(c,720,300,1.6,'14 €',g)
    if g>0: c.save();c.translate(1560,420);c.scale(g,g);ell(c,0,0,200,200,'#ffffff');c.save();c.new_path();c.arc(0,0,190,0,2*PI);c.clip();bg.grad(c,-200,-200,400,400,'#cfe6e4','#9cc7c0');person(c,AD,-85,110,2.6,t=0);c.restore();c.restore()
    s=[s for s in q if 'In cash' in s['text']]
    if s and t>s[-1]['t0']: u=ease((t-s[-1]['t0'])/.8);x,y=arc_(u,(960,640),(560,620),60);note(c,x,y,.55,'10','#d99a8a',-.1);coin(c,x+70,y+60,34,'2');coin(c,x+130,y+50,34,'2')
# ---- the evening ----
def table_(c,t,y=800,plates=2,crumbs=0):
    rr(c,250,y+20,1420,300,20,'#10182c',.2);rr(c,230,y,1460,300,20,'#fffaf0');rr(c,230,y,1460,40,20,'#f1e6d2');[line(c,[(q,y+44),(q,1080)],'#eadfc9',5) for q in range(330,1690,170)]
    ell(c,960,y+4,250,36,'#c9d2d8');ell(c,960,y-2,246,34,'#ffffff');good(c,'fish',960,y-58,1.35) if plates==2 else good(c,'fish',960,y-34,.9);[ell(c,960+d,y-14,26,15,'#e8c84a') for d in(-170,170)]
    for x in((560,1360) if plates==2 else (430,1490)): ell(c,x,y+6,150,24,'#c9d2d8');ell(c,x,y+1,146,22,'#ffffff')
    for x in(740,1180): rr(c,x-10,y-150,20,150,4,'#fff3e4');ell(c,x,y-170,11,24+3*math.sin(t*9+x),'#ffb52e');ell(c,x,y-164,5,11,'#fff6d0');bg.lampglow(c,x,y-170,150,.3)
def steam(c,x,y,t): [curve(c,[(x+k*60,y),(x+k*60+20*math.sin(t*2+k),y-50),(x+k*60-20*math.sin(t*2+k),y-90),(x+k*60+10*math.sin(t*3+k),y-140)],'#ffffff',7) for k in(-1,0,1)]
def dinner(c,r,t):
    la=t-r['a'];z=1.03+.012*la;c.save();c.translate(960-960*z,540-540*z);c.scale(z,z);field_(c,'dining');person(c,'ArminD',1390,960,1.2,face=-1,mood='happy',pose='open',t=t);table_(c,t);good(c,'flower',420,700,.95);steam(c,960,640,t) if t>at('The fish is hot','hot') else None;c.restore();clockcard(c,300,170,1.0,7,0,'7:00',pop(t,at('It is seven','seven')))
def doorx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];op=ease((t-q[0]['t0']+.55)/.6);m=at('This is my mother','This');y_=at('You!') if 0 else [s for s in S if s['text']=='You!'][0]['t0'];field_(c,'homedoor');X,Y0,w,h=760,120,600,740
    rr(c,X-34,Y0-34,w+68,h+34,8,'#5d4030');c.save();c.rectangle(X,Y0,w,h);c.clip();bg.nightsky(c,900);rr(c,X,760,w,120,0,'#6b6f80');lampglow(c,X+300,200,420,.6)
    if op>0:
        person(c,'GraceD',X+240+ -20*ease((t-m)/.6),900,1.12,face=-1,mood='happy' if tkof(cs,GR,t) else 'laugh',talk=tkof(cs,GR,t),pose='open' if m<t<q[0]['t1'] else 'wave' if t<m else 'rest',t=t)
        u=ease((t-m-.25)/.7);person(c,RU,X+780-315*u,905,1.12,face=-1,mood='happy' if tkof(cs,RU,t) or t<q[1]['t0'] else 'laugh',talk=tkof(cs,RU,t),pose='wave' if cs['spk']==RU and tkof(cs,RU,t) else 'rest',t=t)
    c.restore()
    if op<1: hh=w*(1-.86*op);bg.grad(c,X,Y0,hh,h,'#8f6247','#6b4a34');rr(c,X+hh*.14,Y0+60,hh*.72,250,6,'#7d5439');rr(c,X+hh*.14,Y0+370,hh*.72,300,6,'#7d5439');ell(c,X+hh*.9,Y0+390,13,13,'#f4d06a')
    else: bg.grad(c,X,Y0,w*.14,h,'#8f6247','#6b4a34')
    person(c,'ArminD',400,1010,1.28,face=1,mood='happy' if t<q[1]['t0']+.2 else 'wow',pose='rest' if t<y_ else 'up',talk=tkof(cs,A,t),t=t);label(c,'Ding dong!',1060,250 if 0 else 70,84,pop(t,r['a']+.15) if op<=0 else 0);label(c,'mother',1610,430 if 0 else 160,96,pop(t,at('This is my mother','mother')) if t<q[1]['t1']+.3 else 0)
def two(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];gi=at('This is for you, Grace','This');mo=at('And this is for your mother','And');scene(c,'dining',-200,-90,1.22);u=ease((t-gi-.2)/.7);v=ease((t-mo-.4)/.8);f=-1 if t<mo and t>gi-.2 else 1 if t>mo else 0
    person(c,'GraceD',330,1060,1.4,face=1,mood='happy' if u<1 else 'laugh',pose='rest' if u<1 else 'give',t=t);person(c,RU,1560,1060,1.4,face=-1,mood='happy' if t<gi else 'serious' if t<mo else 'happy',t=t)
    person(c,'ArminD',960,1070,1.42,face=f,look=0 if t>gi else (1 if math.sin(t*3)>0 else -1),mood='nervous' if t<gi-.1 else 'happy',talk=tkof(cs,A,t),pose='give' if t<gi or t>mo else 'open',t=t)
    if t<gi+.2: good(c,'flower',1172,560,1.0)
    elif u<1: x,y=arc_(u,(1172,560),(540,570),50);good(c,'flower',x,y,1.0)
    else: good(c,'flower',540,555,1.0)
    if t>mo+.1: good(c,'cake',*arc_(v,(1172,560),(1330,540),40),.8*max(.01,pop(t,mo+.1)))
    if t<gi-.3:
        k=pop(t,at('only one flower','one'));label(c,'1 flower',1250,230,76,k);label(c,'2 women',640,130,84,pop(t,at('Two women','Two'))) 
def two2(c,r,t):
    q=segs(r);cs=now_(q,t);th=at('Thank you!',n=[i for i,s in enumerate([s for s in S if 'Thank you!' in s['text']]) if s['spk']==RU][0]);scene(c,'dining',-700,-130,1.45);dim(c,.08);person(c,RU,1100,1280,1.75,face=-1,mood='wow' if t<th and not tkof(cs,RU,t) else 'happy' if tkof(cs,RU,t) else 'laugh',talk=tkof(cs,RU,t),pose='give',legs=False,t=t);good(c,'cake',846,650,1.25);person(c,'ArminD',380,1230,1.45,face=1,mood='nervous' if t<th+.4 else 'laugh',legs=False,t=t)
CRK=[s for s in S if 'Armin sits down' in s['text']][0]['t1']+.45
def crack(c,r,t):
    q=segs(r);cs=now_(q,t);sd=at('Armin sits down','Armin sits');k=t>CRK;sx=math.sin(t*60)*7*max(0,1-(t-CRK)/.3) if k else 0;c.save();c.translate(sx,0);field_(c,'dining');[rr(c,x-95,430,190,380,26,'#6b4a34') or rr(c,x-78,450,156,350,20,'#8a6246') for x in(430,960,1490)]
    person(c,'GraceD',430,960,1.08,sit=True,face=1,mood='laugh' if t<CRK else 'wow',t=t);person(c,RU,1490,960,1.1,sit=True,face=-1,mood='laugh' if t<CRK else 'wow',t=t);u=ease((t-sd)/.8);person(c,'ArminD',960,900+0*u+20*(1-u)+(14*ease((t-CRK+.5)/.4)),1.1,sit=u>.4,face=0,mood='laugh' if t<CRK else 'wow',talk=tkof(cs,A,t),t=t);table_(c,t,830,3);c.restore()
    label(c,'dinner for three',960,130,90,pop(t,at('dinner for three','dinner')) if t<sd else 0);g=pop(t,CRK,.2)
    if k and t<CRK+1.6:
        for i in range(12): a=i*PI/6;line(c,[(1270+math.cos(a)*215*g,250+math.sin(a)*130*g),(1270+math.cos(a)*270*g,250+math.sin(a)*175*g)],YE,12)
        label(c,'CRACK!',1270,255,120,g,RD)
def eggx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'dining',-250,-130,1.4);dim(c,.2)
    def ins(): ell(c,10,-66,120,40,'#ffffff',.92);ell(c,20,-76,48,32,'#ffb52e');ell(c,8,-86,14,8,'#ffffff',.8);[poly(c,p,'#f3dcc0') for p in(((-110,-70),(-70,-140),(-40,-96),(-22,-120),(-16,-62)),((70,-60),(86,-110),(108,-84),(136,-126),(150,-66)))]
    hoodback(c,960,540,1.12,0 if 0 else t,ins);d=min(150,la*36);rr(c,1010,560,30,60+d,15,'#ffffff',.92);rr(c,935,556,24,40+d*.6,12,'#ffb52e');b=q[-1]['t0']
    person(c,'GraceD',300,1250,1.55,face=1,mood='wow' if t<at('There is an egg','egg') and not tkof(cs,GR,t) else 'happy' if tkof(cs,GR,t) else 'laugh',talk=tkof(cs,GR,t),pose='point' if t<b else 'rest',legs=False,t=t);lol(c,RU,1640,1250,1.55,t,-1,t>b-.5 and not tkof(cs,RU,t),legs=False,talk=tkof(cs,RU,t),mood='laugh' if not tkof(cs,RU,t) else 'happy')
    label(c,'egg',1290 if 0 else 1330,330 if 0 else 300,100,pop(t,at('There is an egg','egg')) if t<b else 0);g=pop(t,at("That's number twelve",'number'))
    if g>0: c.save();c.translate(1390,230);c.scale(g,g);egg(c,0,0,120);T(c,'12',0,38,104,OR);c.restore()
INS.update(hands=hands,fly=fly,laugh1=laugh1,lcard=lcard,list=listx,front=front,mirror=mirror,baby=babyx,one=onex,beep=beep,total=total,wallet=walletq,bag=bagx,queue=queue,angry=queue,quiet=queue,five=five,down=tillrow,down2=tillrow,four=tillrow,all=tillrow,sad=sad,hood=hood,think=think,pay=pay,dinner=dinner,door=doorx,two=two,two2=two2,crack=crack,egg=eggx)
# ---- lesson ----
def pat(c,x,y,z,a,v,b,cl=GN):
    """a sentence with is / are in colour"""
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=[c.text_extents(k)[4] for k in(a,v,b)];s=z*.28;X=x-(sum(w)+2*s)/2;T(c,a,X,y,z,NV,'l');T(c,v,X+w[0]+s,y,z,cl,'l');T(c,b,X+w[0]+w[1]+2*s,y,z,NV,'l')
def twop(c,t,a1,b1,a2,b2):
    for x,n,cl,a,b,L1,L2 in((500,'cheese',GN,a1,b1,('How much','is','the cheese?'),('It',"'s",'8 euros.')),(1420,'tomatoes',OR,a2,b2,('How much','are','the tomatoes?'),('They',"'re",'5 euros.'))):
        g=pop(t,a)
        if g<=0: continue
        c.save();c.translate(x,0);c.scale(g,1);c.translate(-x,0);panel(c,x-440,180,880,720,'#dcf1ea' if cl==GN else '#ffe9dc');good(c,n,x,370,1.55);T(c,'1' if cl==GN else '2, 3, 4 ...',x+300 if cl==GN else x+290,300,80 if cl==GN else 54,cl);pat(c,x,640,60 if cl==GN else 56,*L1,cl);c.restore()
        k=pop(t,b)
        if k>0: c.save();c.translate(x,790);c.scale(k,k);rr(c,-300,-80,600,140,40,'#ffffff');T(c,L2[0]+L2[1]+' '+L2[2],0,22,76,cl);c.restore()
def teachx(c,b,r,t,q,la,ar):
    if b=='teach1':
        stopbar(c,la);ar(-300+760*ease(la/.45),'up' if la<1.2 else 'open','happy',1,1.3);s=q[0]
        for y,w,v,cl in((340,'How much is?','is ...?',GN),(610,'how much are?','are ...?',OR)): card_(c,1330,y,900,220,pop(t,frac(s,w)),lambda:pat(c,0,34,94,'How much',v,'',cl))
        return
    if b=='teach1a':
        s,z=q[0],q[-1];twop(c,t,s['t0']-.1,frac(s,"It's"),q[1]['t0']-.1,at("How much are the tomatoes? They","They") if [k for k in S if 'How much are the tomatoes? They' in k['text']] else at("They're five euros","They"));return
    if b=='teach2':
        stopbar(c,la);ar(-300+760*ease(la/.45),'up' if la<1.2 else 'open','happy',1,1.3);s=q[-1];g=pop(t,at('two ways to pay','two'));card_(c,1330,470,960,480,g,lambda:(T(c,'2 ways to pay',0,-130,96,NV),bankcard(c,-220,60,1.0,-.06),note(c,220,60,.85,rot=.05)));return
    a,b_,d=at('This is my card','This'),at('This is my money','This'),at("It's four euros. I pay five","It's")
    if t<d-.3:
        for x,a_,k,w1,fn in((500,a,at('I pay by card','I pay'),'by card',lambda x:bankcard(c,x,400,1.7,-.05)),(1420,b_,at('I pay in cash','I pay'),'in cash',lambda x:(note(c,x-60,370,1.3,rot=-.06),coin(c,x+190,480,80),coin(c,x+60,520,66,'2')))):
            g=pop(t,a_)
            if g>0: panel(c,x-420,170,840,680);fn(x);label(c,w1,x,740,120,pop(t,k),OR)
        return
    p5=at("I pay five euros. One","I pay");o=at('One euro comes back','One');h=at('this is my change','change');panel(c,120,170,1680,720);price(c,440,420,2.0,'4 €',pop(t,d));T(c,'price' if 0 else '',0,0,10,NV)
    g=pop(t,p5);note(c,960,400,1.2*g,rot=-.04) if g>0 else None;arrow(c,1220,400,1330,400,GN,18,(t-o)/.3);g=pop(t,o);coin(c,1520,400,130*g) if g>0 else None
    [T(c,w,x,640,64,NV,a=1) for w,x,k in(("It's 4 euros.",440,d),('I pay 5 euros.',960,p5)) if t>k];label(c,'change',1520,640,110,pop(t,h),OR);T(c,'5 - 4 = 1',960,820,80,GN) if t>o else None
def sumx(c,b,r,t,q,la,ar):
    head(c,'Today you learned')
    if b=='sum1': s=q[1:];f=lambda w:at(w) if 0 else [frac(z,w) for z in s if w in z['text']][0];twop(c,t,f('How much is it'),f("It's eight"),f('How much are they'),f("They're five"));return
    if b=='sum2':
        s=q[0];L=[('By card','by card',lambda:bankcard(c,0,-50,1.15,-.05)),('In cash','in cash',lambda:(note(c,-30,-60,.95,rot=-.05),coin(c,150,10,52))),('The change','the change',lambda:(coin(c,-50,-50,84),coin(c,80,-20,64,'2'))),('Here you are','Here you are!',lambda:(openhand(c,-10,20,.9,K['Armin'][0],K['Armin'][3]),good(c,'cheese',10,-50,.8)))]
    else:
        s=q[1] if len(q)>1 and q[0]['text'].startswith('Today') else q[0];L=[('supermarket','the supermarket',lambda:(c.save(),c.rectangle(-330,-190,660,290),c.clip(),scene(c,'market',-330,-190,.345),c.restore())),('till','the till',lambda:(c.save(),c.rectangle(-330,-190,660,290),c.clip(),scene(c,'tillbg',-560,-190,.5),person(c,'SamT',60,240,.62,mood='happy',t=t),rr(c,-190,60,620,90,8,'#5d6a74'),good(c,'coffee',-90,16,.45),disp(c,t,-190,-90,.45,47),c.restore())),('queue','the queue',lambda:[person(c,w,-250+i*125,120,.5,face=1,mood='happy',t=t) for i,w in enumerate(('Cu4','Cu3','Cu2','Cu1',RU))]),('wallet','the wallet',lambda:wallet(c,0,-40,1.5,-.05))]
    for i,(k,w,fn) in enumerate(L): card_(c,540+(i%2)*840,385+(i//2)*420,790,390,pop(t,frac(s,k)),lambda:(fn(),T(c,w,0,165,72,OR)))
LES.update(teach1=teachx,teach1a=teachx,teach2=teachx,teach2a=teachx,sum1=sumx,sum2=sumx,sum3=sumx)
SAY.update(say1=('How much is this cheese?',lambda c,t:(good(c,'cheese',-60,10,1.1),price(c,190,-10,.9,'? €'))),say2=('How much are these tomatoes?',lambda c,t:(good(c,'tomatoes',-60,10,1.1),price(c,190,-10,.9,'? €'))),say3=("It's fourteen euros.",lambda c,t:(good(c,'fish',-90,10,1.1),price(c,190,-10,.9,'14 €'))),say4=('By card, please.',lambda c,t:bankcard(c,0,0,1.05,-.05)),say5=('Thank you. Here you are.',lambda c,t:(note(c,0,0,.95,rot=-.05))))
TALK.update(talk1=('Ask me: how much?',['How much is ________?'],None),talk2=('By card, or in cash?',['________, please.'],None),talk3=('Here you are!',['________!'],None),talk4=('Look in your hood!',None,lambda c,t:(rr(c,-300,-190,600,500,44,'#fffdf7'),c.save(),c.rectangle(-290,-180,580,480),c.clip(),hoodback(c,0,60,.6,t,lambda:wallet(c,20,-72,.98,-.2)),c.restore())))
_l0=kit.lesson
def lesson2(c,b,r,t,talk,spk):
    OPT['armin']='ArminAp' if b[:4]=='talk' else 'ArminD';_l0(c,b,r,t,talk,spk);s=segs(r)[-1];on=t<=s['t1']+.05
    if b=='talk1': g=pop(t,at('Look at this cheese','cheese'));(good(c,'cheese',1090,690,1.5*max(.01,g)),price(c,1420,690,1.3,'? €')) if on and g>0 else good(c,'cheese',470,800,.72) if not on else None
    if b=='talk2' and on: g=pop(t,s['t0']);price(c,1180,560 if 0 else 610,1.2,'8 €',g);g=pop(t,at("It's eight euros. By card",'By card') if [z for z in S if "It's eight euros. By card" in z['text']] else at('By card, or in cash?','By card'));g>0 and (bankcard(c,930,800,.8*g,-.05),note(c,1420,800,.72*g,rot=.05))
    if b=='talk3' and on: g=pop(t,at('Here is your cheese','cheese'));g>0 and good(c,'cheese',1180,690,1.7*g)
kit.lesson=lesson2
Q.update({'quiz1':('How much ___ these tomatoes?',['is','are','am'],1,'tom'),'quiz2':('How does Armin pay?',['by card','in cash','by phone'],0,'card'),'quiz3':("What's your change?",['3 euros','7 euros','10 euros'],0,'chg'),'quiz4':("What's the right question?",['How many is this fish?','How old is this fish?','How much is this fish?'],2,'fish'),'quiz5':('Where is the wallet?',['in his bag','in his hood','in the taxi'],1,'hood')})
def qpic(c,p,t,mood,dn):
    if p=='tom': good(c,'tomatoes',480,600,1.9);price(c,480,820 if 0 else 420,.95,'5 €' if dn else '? €')
    elif p=='card': person(c,AD,400,1200,1.35,face=1,mood=mood,pose='give',t=t);bankcard(c,620,640,.8,-.06)
    elif p=='chg': price(c,480,430,1.2,'7 €');note(c,480,610,1.0,'10','#d99a8a',-.04);(coin(c,430,790,56,'2'),coin(c,560,790,50)) if dn else T(c,'?',480,860,130,OR)
    elif p=='fish': good(c,'fish',480,620,1.8);price(c,480,420,1.0,'14 €' if dn else '? €')
    elif p=='hood':
        if dn: hoodback(c,480,600,.74,t,lambda:wallet(c,20,-72,.98,-.2))
        else: person(c,AD,480,1230,1.5,mood='nervous',pose='open',t=t);T(c,'?',690,470,150,OR)
QPIC[0]=qpic
# ---- scenes with people ----
HID=lambda b:{'fish':tt("Sam! You're here")-.25,'flowers':[s for s in S if s['text']=='Sam!'][0]['t0']-.3}.get(b,0)
def pre(c,b,r,t,cs):
    if b=='open': trolley(c,1330,960,1.25,1,[])
    if b in('veg','fish','flowers'): 
        crowdL(c,t,1 if b=='veg' else 2,on=1 if b!='veg' else 0,x0=120,dx=210,y=990,s=1.0)
    if b=='ruth': trolley(c,1660,1000,1.25,1,[('eggs',-60,-225,.55),('fish',40,-240,.6),('cheese',90,-200,.5)])
def post(c,k,nm,X,Y,sc,b,r,t,cs):
    if nm==SA:
        if b=='veg': vegcounter(c)
        if b=='fish':
            fishcounter(c);h=HID(b);u=ease((t-h)/.6)
            if t<h+.65: good(c,'fish',1440,400+310*u,2.5-1.1*u,.04*math.sin(t*3))
            else: good(c,'fish',1470,648,1.15)
        if b=='flowers':
            flowercounter(c);h=HID(b);u=ease((t-h)/.6);good(c,'flowers',1430-190*u,470+140*u,2.3-1.1*u)
            if u>=1: rr(c,1650,620,60,84,10,'#8fa3ad');good(c,'flower',1680,580,.85)
        if b=='till': tillfg(c,t)
    if nm==AD or nm==A:
        if b=='flowers' and 0: pass
def mod(k,nm,b,r,t,cs,sp):
    tx=cs['text'] if cs else ''
    if nm==SA: k['mood']='happy'
    if b=='fish' and nm==A: k['mood']='wow' if 'You' in tx else 'nervous' if 'forty' in tx else 'happy'
    if b=='flowers':
        if nm==A: k['mood']='wow' if 'thirty' in tx else 'nervous' if 'No, no' in tx else 'happy';k['blush']=1 if t>tt('Are they for your wife')-1 else 0
        if nm==SA and 'wife' in tx: k['mood']='laugh'
    if b=='ruth':
        if nm==RU: k['mood']='happy';k['pose']='point' if cs and cs['spk']==RU else 'open'
        if nm==A: k['face']=1;k['X']=1190+(t-r['a'])*22;k['walk']=.6;k['mood']='nervous';k['pose']='up' if sp else 'rest'
    if b=='till': k['mood']='happy' if nm==SA else 'wow' if 'who is at' in tx or 'Hello, Sam' in tx else 'happy'
    if b=='till' and nm==SA: k['Y']=960+(1-ease((t-tt('Hello, Sam.')+.35)/.5))*620
    if b=='bye': k['mood']='laugh' if nm==RU and 'I know' in tx and not sp else 'happy'
    if b=='bye' and nm==A and 'I know' in tx and t>cs['t0']+.7: k['mood']='wow'
def over(c,b,r,t,cs):
    tx=cs['text'] if cs else '';s=cs
    if b=='open':
        label(c,'supermarket',1480,190,84,pop(t,at('Armin is at the supermarket','supermarket')) if t<at('there is a dinner for two','dinner')-.1 else 0);d=at('there is a dinner for two','dinner');g=pop(t,d)
        if g>0: label(c,'dinner for two',1510,110,72,g);k=pop(t,at('for Armin and Grace','Armin'));head_(c,AD,1390,330,130*k,t,'happy','#ffe9c2') if k>0 else None;k=pop(t,at('for Armin and Grace','Grace'));(head_(c,'GraceD',1680,330,130*k,t,'happy','#ffe0c9'),label(c,'Grace',1680,520,56,k,NV)) if k>0 else None
    if b=='veg':
        L=tt("They're five euros");M=tt("It's eight euros");
        if r['shot']=='veg:Sam' or r['shot']=='veg:Armin':
            if s and s['spk']==SA: price(c,640,300,2.0,'5 €' if 'five' in tx else '8 €',pop(t,frac(s,'five' if 'five' in tx else 'eight')));good(c,'tomatoes' if 'five' in tx else 'cheese',640,560,1.4)
            elif s and s['spk']==A: n='tomatoes' if 'tomatoes' in tx else 'cheese';g=pop(t,frac(s,n));(ell(c,1570,340,230*g,230*g,'#fffdf7'),good(c,n,1570,320,1.35*g),price(c,1570,520,1.0,'? €',g)) if g>0 else None
        elif t<tt('How much are these tomatoes'): label(c,'Sam',1440,190 if 0 else 160,64,pop(t,at("Hello! I'm Sam",'Sam')),NV)
        else: [handover(c,t,at('Here you are.')+i*.25,n,(1250+i*430,610),(820,560)) for i,n in enumerate(('tomatoes','cheese'))] if t<tt('Thank you!','' and 0 or 0)+.8 else None
    if b=='fish':
        if r['shot']=='fish' and t<HID(b): label(c,'?',1700,260,150,pop(t,at('who is behind the fish','who')),RD)
        if s and s['spk']==SA and 'fourteen euros' in tx: price(c,1130,330,1.5,'14 €',pop(t,frac(s,'fourteen')))
        if s and s['spk']==A and 'forty' in tx: price(c,890,190,1.05,'14 €',pop(t,s['t0']));price(c,1190,190,1.05,'40 €',pop(t,frac(s,'forty')),'#ffffff')
        if tx=='Fourteen!': price(c,1130,330,1.8,'14 €',pop(t,s['t0']))
    if b=='flowers':
        if r['shot']=='flowers' and t<HID(b): label(c,'?',1740,260,150,pop(t,at('who is at the flowers','who')),RD)
        if s and s['spk']==SA and 'thirty' in tx: price(c,640,300,2.0,'30 €',pop(t,frac(s,'thirty')))
        if s and s['spk']==SA and 'three euros' in tx: price(c,640,300,2.0,'3 €',pop(t,frac(s,'three')))
        if s and s['spk']==A and 'one flower' in tx: good(c,'flower',1600,300,1.4*max(.01,pop(t,frac(s,'one flower'))))
    if b=='till': label(c,'till',1420,560,96,pop(t,at('who is at the till','till')) if t<tt('Hello, Sam.')-.3 else 0)
    if b=='bye' and 'I know' in tx: T(c,'?',1290,300,240*max(.01,pop(t,s['t1'])),YE) if t>s['t1'] else None
    if b=='end':
        n=tt('Next lesson');g=back((t-n+.1)/.4)
        if g>0:
            nextcard(c,t,9,'Places in Town',g);k=pop(t,at('has an old map','map'))
            if k>0:
                c.save();c.translate(1090,520);c.rotate(-.04);c.scale(k*1.05,k*1.05);rr(c,-330,-220,660,440,6,'#10182c',.25);rr(c,-336,-228,660,440,6,'#e9d3a0');[rr(c,-336+q*220,-228,3,440,0,'#b9975c',.7) for q in(1,2)]
                line(c,[(-336,80),(-120,60),(40,-40),(324,-70)],'#c9a868',34);line(c,[(-100,-228),(-60,40),(20,212)],'#c9a868',30);curve(c,[(-336,-120),(-200,-170),(-160,-60),(-336,0)],'#8fb8c8',26);[rr(c,a,b_,w_,h_,3,'#a9855a') for a,b_,w_,h_ in((-260,110,70,56),(-170,120,50,66),(80,30,80,60),(180,-10,60,70),(-30,-170,70,60),(90,-190,60,70),(200,-180,80,56))];[bg.tree(c,a,b_,.36) for a,b_ in((-250,40),(270,150),(120,170))]
                q_=pop(t,at('with a red X','red'));cross(c,130,120-240+30,46,q_);c.restore();T(c,'?',1560,640,220,RD) if t>at('What is there?','What') else None
        else: rr(c,200,40,1520,190,60,NV);T(c,'A coffee in my town is ... euros. And YOU?',960,155,58,YE)
def cam(b,r,t,cs,cx,cy,z):
    if b=='bye' and cs and 'I know' in cs['text']: u=ease((t-cs['t0']+.3)/.6);return cx-300*u,cy-60*u,z+.35*u
    return cx,cy,z
HOOK.update(cam=cam,pre=pre,mod=mod,over=over,post=post)
ST=lambda w,x=1440,y=960:P(SA,x,y,1.1,-1,who=w)
ARM=lambda x=720:P(A,x,1010,1.12,1,who=AD)
SH.update(open=('market',[P(A,900,960,1.15,1,who=AD)],(960,560,1.05)),veg=('freshbg',[ST('Sam'),ARM()],(960,560,1.04)),fish=('fishbg',[ST('SamF'),ARM()],(960,560,1.04)),flowers=('flowerbg',[ST('SamB'),ARM()],(960,560,1.04)),
 ruth=('market',[P(RU,560,1000,1.22,1),P(A,1190,1010,1.22,1,who=AD)],(960,560,1.05)),till=('tillbg',[ST('SamT',1560),P(A,470,1020,1.15,1,who=AD)],(960,560,1.03)),bye=('tillbg',[P(RU,640,1000,1.25,1),P(A,1230,1010,1.25,-1,who=AD)],(960,560,1.05)),end=('dining',[P(RU,420,1010,1.2,1)],(960,560,1.05)))
B.SH=SH
if __name__=='__main__': main(22)
