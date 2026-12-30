from kit import *
import kit
from things import *
import things
TO='Tom';WA='Walter';NO='Nora';BE='Bea'
ONES='one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();TENS='twenty thirty forty fifty sixty seventy eighty ninety'.split()
WORD={i+1:w for i,w in enumerate(ONES)};WORD.update({(i+2)*10:w for i,w in enumerate(TENS)});WORD[100]='one hundred'
B.CW=set(ONES)|set(TENS)|{t+o for t in TENS for o in ONES[:9]}|{'hundred'};B.CW|={w.capitalize() for w in B.CW};B.NW={'How','old','teen','ty'}
OPT.update(armin='ArminF',caption_les=('teach1','teach2'))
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
def speaker(c,x,y,t,g,s=1):
    if g<=0: return
    c.save();c.translate(x,y);c.scale(g*s,g*s);rr(c,-190,-110,380,220,40,'#1c2536');poly(c,[(-120,-34),(-70,-34),(0,-80),(0,80),(-70,34),(-120,34)],YE)
    for k in range(3): c.new_path();c.arc(10,0,46+k*34,-.7,.7);col(c,'#ffffff',.35+.65*max(0,math.sin(t*9-k)));c.set_line_width(11);c.stroke()
    c.restore()
def clampc(cx,cy,z): return min(max(cx,960/z),1920-960/z),min(max(cy,540/z),1080-540/z)
def ticket(c,x,y,s,n,rot=0,g=1,hide=False):
    """the small paper with a number"""
    if g<=0: return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*g,s*g);rr(c,-150,-182,300,380,12,'#10182c',.2);rr(c,-150,-190,300,380,12,'#fffdf4');rr(c,-150,-190,300,64,12,'#2f8f9f');rr(c,-150,-150,300,24,0,'#2f8f9f');T(c,'YOUR NUMBER',0,-144,32,'#ffffff')
    for i in range(10): ell(c,-135+i*30,190,9,9,'#10182c',.13)
    if not hide: T(c,str(n),0,60,190,OR)
    rr(c,-70,120,140,12,4,'#c3c9d2');rr(c,-45,144,90,10,4,'#c3c9d2');c.restore()
def numcard(c,x,y,n,g=1,s=1,sub=None,cl=OR,f='#fffdf7'):
    """a number on a card, with its word under it"""
    if g<=0: return
    n=str(n);w=250 if len(n)<3 else 340;c.save();c.translate(x,y);c.scale(g*s,g*s);panel(c,-w/2,-105,w,210 if not sub else 262,f);T(c,n,0,56,160,cl)
    if sub: c.select_font_face('Poppins',0,1);c.set_font_size(48);e=c.text_extents(sub)[4];T(c,sub,0,130,48*min(1,(w-30)/e),NV)
    c.restore()
def confetti(c,t,t0,n=70,seed=1):
    u=t-t0
    if u<0: return
    r=random.Random(seed)
    for i in range(n):
        x=r.uniform(40,1880);v=r.uniform(170,330);y=-60-r.uniform(0,500)+v*u;cl=r.choice([YE,RD,'#3f7fb8','#2f9a7a','#e58aa0','#ffffff'])
        if y<1100: c.save();c.translate(x+math.sin(u*3+i)*26,y);c.rotate(u*r.uniform(-4,4)+i);rr(c,-11,-6,22,12,2,cl);c.restore()
def zzz(c,x,y,t,s=1):
    for i in range(3): u=(t*.45+i/3)%1;T(c,'Z',x+90*u*s+math.sin(u*7)*12,y-150*u*s,(38+46*u)*s,'#ffffff',a=min(1,u*5)*min(1,(1-u)*3))
def stars(c,x,y,t,r=70):
    for i in range(3): a=t*4+i*2.1;[line(c,[(x+math.cos(a)*r-12*math.cos(d),y+math.sin(a)*r*.35-12*math.sin(d)),(x+math.cos(a)*r+12*math.cos(d),y+math.sin(a)*r*.35+12*math.sin(d))],'#ffb52e',7) for d in(0,PI/3,2*PI/3)]
# ---- the big screen on the wall ----
NUMS=[(0,9)]+[(at('There are numbers on the wall',w),n) for w,n in(('Ten',10),('Eleven',11),('Twelve',12))]+[(at('Number thirteen, please','Number'),13)]
NUMS+=[(at(l,w),n) for l,w,n in(('Fourteen. Fifteen. Six','Fourteen',14),('Fourteen. Fifteen. Six','Fifteen',15),('Fourteen. Fifteen. Six','Sixteen',16),('Fourteen. Fifteen. Six','Seventeen',17),('Eighteen. Nine','Eighteen',18),('Eighteen. Nine','Nineteen',19),('Eighteen. Nine','Twenty',20),('Twenty-one. Twenty-two','Twenty-one',21),('Twenty-one. Twenty-two','Twenty-two',22),('Twenty-one. Twenty-two','Twenty-three',23))]
_a=at('It is a long morning');NUMS+=[(_a+i*.62,24+i) for i in range(6)]+[(tt('Number thirty! Number thirty')-.5,30),(tt('there is a big cake')-2,41)]
def num(t): return [q for q in NUMS if q[0]-.12<=t][-1]
def screen(c,t):
    a,n=num(t);z=1+.28*max(0,1-(t-a)/.35) if t-a<.35 else 1;T(c,'NUMBER',960,128,50,'#8fd3dc');c.save();c.translate(960,300);c.scale(z,z);T(c,str(n),0,0,190,YE);c.restore()
SEAT=lambda i:215+i*215
def room_(c,t,x=0,y=0,z=1): scene(c,'waiting',x,y,z);c.save();c.translate(x,y);c.scale(z,z);screen(c,t);c.restore()
def sitter(c,w,i,t,**k): person(c,w,SEAT(i),808,.95,sit=True,t=t,**k)
# ---- inserts ----
def sockfoot(c,x,y,s,t,hurt=1):
    """the sore foot from the side, big"""
    p=.5+.5*math.sin(t*6);c.save();c.translate(x,y);c.scale(s,s);lc=K['ArminF'][5]
    if hurt:
        for k in(1,2): ell(c,140,70,(150+26*k*p),(96+22*k*p),'#e8635a',.16)
    rr(c,-150,-420,170,330,20,lc);rr(c,-156,-130,182,44,16,shade(lc,.8));rr(c,-134,-100,140,190,40,'#f7f3ea');c.new_path();c.move_to(-134,0);c.curve_to(-160,120,-150,150,-90,150);c.line_to(170,150);c.curve_to(262,150,262,40,180,22);c.curve_to(110,10,40,0,6,-60);c.close_path();col(c,'#f7f3ea');c.fill()
    [line(c,[(-132,-80+q*22),(4,-80+q*22)],'#dcd5c6',5) for q in range(3)];ell(c,190,84,48,44,'#e8635a',.45+.3*p);curve(c,[(-80,128),(0,140),(80,140),(160,130)],'#dcd5c6',6)
    c.restore();stars(c,x+190*s,y-60*s,t,110*s)
def footx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];ar_=t>q[1]['t0']-.3;room_(c,t,-150-6*la,-90,1.25);rr(c,0,0,W,H,0,'#10182c',.32)
    person(c,'ArminF',470,1240,1.55,face=1,mood='nervous' if not ar_ else 'sad',pose='rest' if not ar_ else 'open',talk=tkof(cs,A,t),t=t,legs=False);g=ease(la/.4);ell(c,1330,520,400*g+12,400*g+12,'#ffffff');c.save();c.new_path();c.arc(1330,520,max(.1,400*g),0,2*PI);c.clip();bg.grad(c,900,100,900,900,'#cfe6e4','#9cc7c0');rr(c,900,700,900,60,0,'#356d87');rr(c,900,740,900,300,0,'#3f7f9c');sockfoot(c,1270,560,1.0,t);c.restore()
    label(c,'foot',1620,190,96,pop(t,at("this is Armin's foot",'foot')));label(c,'It hurts!',1330,960 if 0 else 830,84,pop(t,at('My foot hurts','hurts')),RD)
def lcard(c,r,t):
    lessoncard(c,r,t,7,'Numbers','from 1 to 100','13 or 30?   14 or 40?','How old are you?',bgc='#1f6f7c',ring='#2f8a96',z1=150,z2=112,who='ArminF')
    for k,(n,x,y,w) in enumerate(((1,1130,230,'one to'),(24,1760,250,'one hundred'),(30,1130,840,'one hundred'),(100,1770,850,'one hundred'))):
        g=pop(t,at('Numbers from one to','one to')+k*.35)
        if g>0: z=1+.04*math.sin(t*2.4+k);ell(c,x,y,122*g*z,122*g*z,YE if k%2 else '#fffdf7');T(c,str(n),x,y+42*g,(120 if n<100 else 100)*g,'#1f6f7c')
def ticketx(c,r,t):
    q=segs(r);la=t-r['a'];b=q[1]['t0']-.2
    if t<b:
        bg.grad(c,0,0,W,H,'#cfe6e2','#9cc7c0');bg.lampglow(c,960,480,900,.35);c.save();c.translate(0,20*(1-ease(la/.5)));ticket(c,980,430,1.35,30,-.05+.01*math.sin(t*2),1);openhand(c,800,760,1.5,K['ArminF'][0],K['ArminF'][3]);sk=K['ArminF'][0];line(c,[(700,770),(890,680),(1080,620)],shade(sk,.86),104);line(c,[(700,764),(890,674),(1080,612)],sk,96);rr(c,1070,566,54,60,24,shade(sk,1.12));c.restore();label(c,'a number',1520,250,92,pop(t,at('Armin has a small paper','number')));return
    z=1.55+.03*la;cx,cy=clampc(960,330,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'waiting');[sitter(c,w,i,t,mood='nervous' if i==2 else 'happy') for w,i in(('Wa1',1),('ArminF',2),(WA,3),('Wa2',4))];screen(c,t);c.restore();a,n=num(t)
    if n>9: label(c,WORD[n],1610,250,92,pop(t,a))
def papers(c,r,t):
    q=segs(r);cs=now_(q,t);two=t>q[-1]['t0']-.25;room_(c,t,-400,-160,1.4);rr(c,0,0,W,H,0,'#10182c',.42);g2=pop(t,q[-1]['t0']-.2);g1=pop(t,r['a']+.1);head_(c,WA,560,190,120,t,'happy','#ffe0d0',tkof(cs,WA,t));g2>.05 and head_(c,TO,1360,190,120*g2,t,'happy','#cfe6e2',tkof(cs,TO,t))
    L=[(560,g1,q[0],13,'One','three. Thir','Thirteen','thirteen'),(1360,g2,q[-1],30,'Three','zero','Thirty','thirty')]
    for x,g,s,n,w1,w2,w3,wd in L:
        if g<=0: continue
        ticket(c,x,530,1.12,n,-.04 if n==13 else .04,g);d=str(n);a1=frac(s,w1);a2=frac(s,w2);T0=frac(s,w3)
        for k,a in((0,a1),(1,a2)):
            if a-.05<t<T0-.05: g_=pop(t,a,.22);X=x-66+k*124;c.new_path();c.arc(X,542,84*g_,0,2*PI);col(c,'#2f9e63');c.set_line_width(13);c.stroke()
        label(c,wd,x,800 if 0 else 795,88,pop(t,T0))
def count(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];z=1.02+.012*la if b=='count' else 1.05+.95*ease((t-q[0]['t0'])/7.5);tx,ty=(960,540) if b=='count' else (720,560);cx,cy=clampc(tx,ty,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'waiting');n=num(t)[1]
    for w,i,out in(('Wa0',0,15),('Wa1',1,20),('Wa2',4,17),('Wa3',5,14)):
        a=[a for a,k in NUMS if k==out][0];u=(t-a-.2)/1.1
        if u<=0: sitter(c,w,i,t,mood='nervous' if i%2 else 'happy')
        elif u<1: person(c,w,SEAT(i)+(1650-SEAT(i))*ease(u),830,.95,face=1,walk=1,t=t*1.4)
    if b=='count':
        u=ease((la-.3)/1.0)
        if u<1: person(c,'ArminF',900-255*u,850-30*u,.98,face=-1,mood='sad',hop=1,t=t)
        else: sitter(c,'ArminF',2,t,mood='sad' if n<17 else 'nervous',tired=0 if n<18 else 1,face=1)
    else: s2=q[-1]['t0'];sitter(c,'ArminF',2,t,mood='sad' if t<s2 else 'happy',tired=2 if t<s2+1.2 else 3,face=0);zzz(c,690,330,t) if t>s2+1.2 else None
    screen(c,t);c.restore()
def callx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];up=q[1]['t0']-.1 if 'What' in q[1]['text'] else tt('What? Yes')-.1;room=tt('The doctor is in room fourteen');z=1.12;c.save();c.translate(-120,-40);c.scale(z,z);field_(c,'waiting');screen(c,t)
    if t<up: sitter(c,'ArminF',2,t,mood='happy',tired=3)
    else: person(c,'ArminF',690,900,1.0,face=1,mood='wow' if not tkof(cs,A,t) else 'happy',pose='up' if t<up+1.2 else 'open' if tkof(cs,A,t) else 'rest',hop=.5 if t<up+1.2 else 0,talk=tkof(cs,A,t),t=t)
    person(c,TO,1330,930,1.05,face=-1,mood='happy',pose='open' if tkof(cs,TO,t) else 'rest',talk=tkof(cs,TO,t),t=t);c.restore()
    if t<up: zzz(c,650,420,t)
    a=at('The doctor is in room fourteen','room');f=at('Room forty! Thank','Room');g=pop(t,a)
    if g>0: glowring(c,1664,382,150,t);label(c,'room 14',1664,175,72,g)
    g=pop(t,f)
    if g>0: [ell(c,x,y,w,w,'#ffffff') for x,y,w in((560,420,14),(520,370,22))];ell(c,330,220,260*g,170*g,'#ffffff');dp(c,330,240,40,1.15*g,'ROOM')
def dp(c,x,y,n,s=1,top=None):
    """door plate"""
    if s<=0: return
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-105,-92 if top else -62,210,166 if top else 130,20,'#1f6f7c');rr(c,-95,-50 if top else -52,190,114 if top else 110,12,'#ffffff')
    if top: T(c,top,0,-60,32,'#ffffff')
    T(c,str(n),0,42,104,'#1f6f7c');c.restore()
def mistake(c,r,t):
    q=segs(r);la=t-r['a'];z=1.55;c.save();c.translate(960-1300*z,540-520*z);c.scale(z,z);field_(c,'waiting');screen(c,t);rr(c,1920,0,400,740,0,'#d6e8e2');rr(c,1920,740,400,340,0,'#b9c5c3');X=1240+la*165;person(c,'ArminF',X,930,.92,face=1,hop=1,mood='happy',t=t);c.restore()
    a=at('Not room forty','room forty');b=tt('Oh no! Not room forty') and at('Room fourteen!' if [s for s in S if s['text']=='Room fourteen!'] else 'Not room forty, Armin. Room fourteen','Room fourteen');g=pop(t,a)
    if g>0: numcard(c,330,250,40,g,1.2,'forty');cross(c,330,260,100,pop(t,a+.5))
    g=pop(t,b)
    if g>0: numcard(c,330,680,14,g,1.2,'fourteen','#2f9e63');glowring(c,960-1300*z+1593*z,540-520*z+377*z,170,t)
STEP=lambda i:(1071-i*118,862-i*70)
def stairsx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];field_(c,'stairs')
    if b=='stairs':
        s=q[-1];A_=[frac(s,'One'),frac(s,'Two'),frac(s,'Three')];O=[frac(s,'One. Ow')+.42*1.0,frac(s,'Two. Ow')+.42,frac(s,'Three. Ow')+.5];k=sum(t>a-.1 for a in A_)
        if k==0: u=ease(la/3.6);X,Y=1830-620*u,960;person(c,'ArminF',X,Y,.86,face=-1,hop=1 if u<1 else 0,mood='happy' if u<1 else 'wow',t=t)
        else:
            u=ease((t-A_[k-1]+.1)/.3);x0,y0=(1210,960) if k==1 else STEP(k-2);x1,y1=STEP(k-1);person(c,'ArminF',x0+(x1-x0)*u,y0+(y1-y0)*u-60*math.sin(u*PI),.86,face=-1,mood='nervous',hop=.001,talk=tkof(cs,A,t),pose='up' if u<1 else 'rest',t=t);numcard(c,480 if k<3 else 420,800,k,pop(t,A_[k-1],.2),1.0,WORD[k])
            if t>O[k-1]: label(c,'Ow!',x1+260,y1-420,86,pop(t,O[k-1],.2),RD)
        dp(c,960,250,4,1.0*pop(t,at('Room forty is on floor four','floor')) if t<at("That's sixty",'sixty')-.2 else 0,'FLOOR');label(c,'60 stairs',800,200,110,pop(t,at("That's sixty",'sixty')) if k<1 else 0);return
    if b=='down':
        L=[at('Fifty. Forty. Thirty. Twenty',w) for w in('Fifty','Forty','Thirty','Twenty','Ten')];a0=r['a'];end=L[-1]+.5;u=min(1,max(0,(t-a0-.2)/(end-a0)));p=5.4*(1-u);x,y=STEP(p-.0) if p>.2 else STEP(0);hopy=abs(math.sin(u*8*PI*1.5))*24
        if u<1: person(c,'ArminF',x,STEP(math.ceil(p-.5))[1]-hopy,.86,face=1,mood='nervous',pose='stick',item='stick',hop=.001,t=t)
        else: person(c,'ArminF',1071+min(1,(t-end)/.8)*190,960,.86,face=1,mood='wow',pose='stick',item='stick',hop=.3,t=t)
        k=sum(t>a-.1 for a in L)
        if k: numcard(c,200,745,60-10*k,pop(t,L[k-1],.2),1.0,WORD[60-10*k])
        else: label(c,'60 stairs!',1230,420,100,pop(t,at('Sixty stairs again! Fifty','Sixty') if [s for s in S if s['text'].startswith('Sixty stairs again! Fifty')] else tt('Sixty stairs again!')))
def stairs2(c,r,t):
    q=segs(r);s=q[0];bg.clinicwall(c,1080,'#efe6d6','#dccfb8');L=[frac(s,'Fifty-eight'),frac(s,'Fifty-nine'),frac(s,'Sixty')];k=sum(t>a-.1 for a in L);dp(c,170,170,4,1.1,'FLOOR');bg.window(c,820,90,420,300,'#a8d6ee')
    G=[(1620,1010),(1270,880),(900,750),(520,620)]
    for i,(x,y) in enumerate(G): w=x+190 if i else 1920;bg.grad(c,-10,y,(w if i else 1930)+10,1100-y,shade('#d9c7a6',1-.05*i),shade('#b59d78',1-.05*i));rr(c,-10,y-4,(w if i else 1930)+16,24,5,'#f0e2c4');rr(c,-10,y+20,(w if i else 1930)+6,8,0,'#8a7452',.45)
    x1,y1=G[max(0,k)];x0,y0=G[max(0,k-1)];u=ease((t-L[k-1]+.1)/.35) if k else 1
    if k==0: x0,y0,x1,y1=G[0]+G[0]
    person(c,'ArminF',x0+(x1-x0)*u,y0+(y1-y0)*u-70*math.sin(u*PI)+6,.92,face=-1,mood='sad' if k<3 else 'laugh',tired=1,hop=.001 if k<3 else 0,pose='rest' if k<3 else 'up' if t>L[2]+.4 else 'rest',t=t)
    if k: numcard(c,1560,330,57+k,pop(t,L[k-1],.2),1.45,('fifty-eight','fifty-nine','sixty')[k-1])
def door(c,r,t):
    q=segs(r);la=t-r['a'];z=1.18;op=ease((t-at('Armin opens the door','opens')-.1)/.7);c.save();c.translate(-190,-150);c.scale(z,z);field_(c,'corr40')
    if op>0:
        c.save();c.rectangle(760,164,400,640);c.clip();scene(c,'gym',560,140,.62);c.restore();h=400*(1-.82*op);bg.grad(c,760,164,h,640,'#c98a4e','#a8703a');poly(c,[(760+h,164),(760+h+14,150+0*op),(760+h+14,818),(760+h,804)],'#8a5a30')
        if op<.35: bg.dplate(c,760+h*.31,369,40,.9)
        c.restore();c.save();c.translate(-190,-150);c.scale(z,z);bg.lampglow(c,960,500,520,.5*op)
    u=ease((la-.1)/1.7);person(c,'ArminF',300+370*u,930,1.02,face=1,hop=1 if u<1 else 0,pose='point' if .1<op<1 or (u>=1 and op<=0) else 'rest',mood='nervous' if op<.6 else 'wow',tired=1 if op<=0 else 0,t=t);c.restore();dp(c,1500,240,40,1.3*pop(t,at('This is room forty','forty')) if op<=0 else 0,'ROOM')
SE=['Se%d'%i for i in range(7)]
def group(c,t,hop=0,mood='happy',pose='rest',talk=0,y=880,s=.84,x0=330,dx=190,skip=()):
    for i,w in enumerate(SE):
        if i in skip: continue
        person(c,w,x0+i*dx,y+(i%2)*22,s,face=0 if hop else 1 if x0+i*dx<1500 else -1,hop=hop,mood=mood,pose=pose,talk=talk*(.7+.3*math.sin(i*2+t*5)),t=t+i*.37*(0 if hop else 1))
def beachair(c,t,x=150,y=880,s=.95,empty=False,**k):
    thing(c,'chair',x,y-125*s*.95,s*.95)
    if not empty: person(c,k.pop('who',BE),x,y+4,s,sit=True,t=t,**k)
def owx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];al=t>tt('Armin is on one foot')+2.0;cl=[s for s in q if s['spk']=='Class'][0];last=q[-1]['t0'];z=1.0+(.35*(1-ease((t-q[1]['t0']+.3)/.8)) if t<q[1]['t0']+1 else 0);cx,cy=clampc(1000,620,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'gym');beachair(c,t,130,850,.85,mood='happy',face=1)
    tk=tk_(t) if cl['t0']-.05<t<cl['t1'] else 0;group(c,t,hop=1 if al else 0,mood='laugh' if al else 'wow',talk=tk,x0=340,dx=205,y=850);person(c,NO,520,985,1.0,face=1,hop=1 if al else 0,mood='laugh' if al else 'wow',talk=tk,t=t+.5);person(c,'WalterS',1500,985,1.0,face=-1,hop=1 if al and t<last else 0,mood='laugh' if al else 'wow',talk=tk or tkof(cs,WA,t),pose='open' if tkof(cs,WA,t) else 'rest',t=t+.9)
    person(c,'ArminF',1000,1000,1.12,face=0,hop=1,mood='nervous' if not al else 'wow',pose='open' if tkof(cs,A,t) else 'up' if not al else 'rest',talk=tkof(cs,A,t),t=t);c.restore()
    if q[0]['t0']<t<q[1]['t0']-.2: s=q[0];[label(c,'Ow!',x,y,90,pop(t,frac(s,w)+d,.2),RD) for x,y,w,d in((560,330,'Ow! Ow',0),(1450,300,'Ow! Ow',.75))]
    if cl['t0']<t<last-.1: [label(c,'Ow!',x,y,84,pop(t,cl['t0']+i*.98,.2),RD) for i,(x,y) in enumerate(((420,210),(1010,150),(1560,210)))]
def signx(c,r,t):
    q=segs(r);la=t-r['a'];s=q[0];bg.grad(c,0,0,W,H,'#c98a4e','#a8703a');[rr(c,0,y,W,4,0,'#8a5a30',.25) for y in range(60,1080,150)];c.save();c.translate(820,470);z=1+.015*la;c.scale(z,z);c.rotate(-.015);rr(c,-560,-380,1120,780,20,'#10182c',.25);rr(c,-560,-392,1120,780,20,'#fffdf4');rr(c,-560,-392,1120,190,20,'#1f6f7c');rr(c,-560,-240,1120,40,0,'#1f6f7c');T(c,'SPORT CLASS',0,-250,130,'#ffffff');g=pop(t,frac(s,'over'));T(c,'Room 40',0,-90,90,NV);bg.wallpic(c,-470,-20,280,340,'walk')
    if g>0: c.save();c.translate(160,190);c.scale(g,g);rr(c,-250,-160,500,290,50,YE);T(c,'70 +',0,55,190,RD);c.restore()
    c.restore();[ell(c,x,110,16,16,RD) for x in(300,1340)];head_(c,'ArminF',1640,740 if 0 else 640,215,t,'wow' if g>0 else 'happy','#ffe9c2')
def hundred(c,r,t):
    q=segs(r);cs=now_(q,t);bg.grad(c,0,0,W,H,'#7a3f8c','#3a1f52');la=t-r['a']
    for i in range(18): a=i*PI/9+t*.12;poly(c,[(960,470),(960+math.cos(a)*1500,470+math.sin(a)*1500),(960+math.cos(a+.17)*1500,470+math.sin(a+.17)*1500)],'#ffffff',.06)
    confetti(c,t,at('Happy birthday, Bea! ' if 0 else 'Today? Happy birthday','Happy'));g=pop(t,r['a']+.15,.5);c.save();c.translate(960,540);c.scale(max(.01,g),max(.01,g));T(c,'100',8,60,430,'#10182c',a=.35);T(c,'100',0,50,430,YE);c.restore();head_(c,BE,330,470,205,t,'happy' if t<at('Today? Happy birthday','Happy') else 'laugh','#f6dbe2');head_(c,'ArminF',1590,470,205,t,'wow','#ffe9c2',tkof(cs,A,t));label(c,'Happy birthday!',960,150,92,pop(t,at('Today? Happy birthday','Happy')))
def gray(c,x,y,L,g):
    if g>0: c.save();c.translate(x,y);c.scale(g,g);w=520;rr(c,-w/2,-70,w,140,40,'#8a93a8');poly(c,[(-w/2+30,20),(-w/2-60,80),(-w/2+90,60)],'#8a93a8');T(c,L,0,22,62,'#ffffff');c.restore()
def bea2(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];scene(c,'gym',-60,-60-3*la,1.5);rr(c,0,0,W,H,0,'#3a2a3a',.22);son=q[0];ev=[s for s in q if s['text'].startswith('Every')][0];bu=[s for s in q if 'only a number' in s['text']][0]
    c.save();c.translate(0,40);thing(c,'chair',560,760,2.1);person(c,BE,560,1170,1.9,face=1,sit=True,legs=False,mood='happy' if t<ev['t0']-.2 else 'sad' if t<bu['t0']-.3 else 'serious' if t<frac(bu,"I'm Bea") else 'happy',talk=tkof(cs,BE,t),pose='rest' if t<bu['t0']-.3 else 'self',still=None if 0 else None,t=t) if 0 else person(c,BE,560,1170,1.9,face=1,sit=True,legs=False,mood='happy' if t<ev['t0']-.2 else 'sad' if t<bu['t0']-.3 else 'serious' if t<frac(bu,"I'm Bea") else 'happy',talk=tkof(cs,BE,t),pose='rest' if t<bu['t0']-.3 else 'self',t=t);c.restore()
    a=frac(son,'My son');n=frac(son,'seventy-nine')
    if a-.1<t<ev['t0']-.15:
        def fn(): c.save();c.rectangle(-330,-280,660,470);c.clip();bg.grad(c,-330,-280,660,470,'#f3dcc0','#d9b68c');rr(c,-300,10,600,150,50,'#5a7a8a');rr(c,-330,60,90,130,34,'#4b6875');rr(c,240,60,90,130,34,'#4b6875');person(c,'Son',0,330,.95,sit=True,legs=False,tired=3,t=t);rr(c,-330,150,660,40,0,'#4b6875');zzz(c,110,-120,t,.8);c.restore();T(c,'my son',0,262,62,NV)
        card_(c,1360,430,720,620,pop(t,a),fn);numcard(c,1690,260,79,pop(t,n),.95,'seventy-nine')
    if ev['t0']<t<bu['t0']+.1: al=1;gray(c,1330,300,'Sit down, Bea.',pop(t,frac(ev,'Sit down')));gray(c,1430,520,"You're old, Bea.",pop(t,frac(ev,"You're old")))
    if t>bu['t0']-.05:
        g=pop(t,bu['t0']);k=frac(bu,"I'm Bea");numcard(c,1300,300,100,g if t<k else 1,1.0,None,'#8a93a8');cross(c,1300,300,90,pop(t,frac(bu,'number')))
        g=pop(t,k)
        if g>0: card_(c,1370,620,560,220,g,lambda:T(c,"I'm Bea.",0,44,118,RD),YE)
def idea(c,r,t):
    q=segs(r);cs=now_(q,t);b=q[-1]['t0']-.2;scene(c,'gym',-700,-120,1.45);rr(c,0,0,W,H,0,'#10182c',.18);person(c,'ArminF',960 if t<b else 520,1240,1.65,face=0 if t<b else 1,look=-1 if t<at('He looks at Bea','He') else 1,mood=('nervous' if t<at('He looks at Bea','He') else 'happy') if t<b else 'laugh' if not tkof(cs,A,t) else 'happy',pose='rest' if t<b else 'open',talk=tkof(cs,A,t),t=t,legs=False)
    if t<b:
        g=pop(t,at('Armin looks at his foot','foot'));g2=pop(t,at('He looks at Bea','Bea'))
        if g>0: ell(c,350,430,232*g,232*g,'#ffffff');c.save();c.new_path();c.arc(350,430,220*g,0,2*PI);c.clip();bg.grad(c,100,200,500,480,'#cfe6e4','#9cc7c0');sockfoot(c,320,470,.62,t);c.restore()
        if g2>0: head_(c,BE,1570,430,220*g2,t,'happy','#f6dbe2')
        return
    s=[s for s in q if 'One hundred years' in s['text']][0];g=pop(t,frac(s,'One hundred years'));s2=[s for s in q if 'one hundred steps' in s['text']][0];g2=pop(t,frac(s2,'one hundred steps'))
    card_(c,1330,270,780,250,g,lambda:(T(c,'100 years',0,40,130,OR)));arrow(c,1330,425,1330,500,YE,18,(t-frac(s2,'one hundred steps')+.2)/.3);card_(c,1330,660,780,250,g2,lambda:(T(c,'100 steps!',0,40,130,GN)))
WT=[(at('Ten. Twenty. Thirty',w),n) for w,n in(('Ten',10),('Twenty',20),('Thirty',30))]+[(at('Forty! Fifty',w),n) for w,n in(('Forty',40),('Fifty',50),('Sixty',60))]+[(at('Seventy! Eighty',w),n) for w,n in(('Seventy',70),('Eighty',80),('Ninety',90))]+[(tt('One hundred!',[s['text'] for s in S if 'One hundred!' in s['text']].index('One hundred!')),100)]
def track(c,t):
    rr(c,90,46,1740,128,60,'#10182c',.28);rr(c,90,40,1740,128,60,'#fffdf7')
    for i,(a,n) in enumerate(WT):
        on=t>a-.08;x=184+i*172;g=pop(t,a-.08,.25) if on else 1;now=on and (i==9 or t<WT[i+1][0]-.08);c.save();c.translate(x,104);c.scale(g*(1.14 if now else 1),g*(1.14 if now else 1));rr(c,-76,-48,152,96,30,(OR if now else '#2f9e63') if on else '#e4e1d6');T(c,str(n),0,26,70 if n<100 else 60,'#ffffff' if on else '#b5b0a2');c.restore()
def walk(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];tk=tk_(t) if cs['spk']=='Class' and cs['t0']<t<cs['t1'] else 0;z=1.12;stand=ease((t-tt('Bea stands up')-.2)/1.0) if b=='walk' else 1
    if b=='walk2':
        k=WT[9][0];sc=1.42+.03*la;scene(c,'gym',-560-22*min(la,k-r['a'],4.5),-240,1.35);[person(c,w,150+i*270+(80 if i>2 else 0),930,1.05,mood='laugh' if t>k else 'wow',pose='up' if t>k else 'rest',t=t+i*.4,legs=False) for i,w in enumerate(SE)];w_=.35 if t<k else 0;person(c,'ArminF',740,1150,sc,face=1 if t<k else 0,mood='wow' if t<k else 'laugh',pose='handR' if t<k else 'up',walk=w_,t=t);person(c,BE,1180,1140,sc,face=1 if t<k else 0,mood='serious' if t<k-.1 else 'laugh',pose='handL' if t<k else 'up',walk=w_,talk=tkof(cs,BE,t),t=t);confetti(c,t,k)
        s=[s for s in q if 'Ninety-eight' in s['text']][0];a1,a2=frac(s,'Ninety-eight'),frac(s,'Ninety-nine')
        if t<k-.05: numcard(c,1640,165,98 if t<a2-.05 else 99,pop(t,a1 if t<a2-.05 else a2,.2),1.1,'ninety-eight' if t<a2-.05 else 'ninety-nine')
        else: g=pop(t,k,.4);numcard(c,1040,122,100,g,.95,None)
        return
    go=max(0,t-WT[0][0]+.6);off=min(go*62,700);scene(c,'gym',-90-off*.55,-130,1.3);
    [person(c,w,(230+i*330)-off*.45+(0 if i<3 else 260),900,.95,mood='laugh',pose='clap' if go>0 else 'rest',talk=tk,t=t+i*.3) for i,w in enumerate(SE)]
    X=560 if stand<1 or go<=0 else 560+min(go,12)*26;wk=.45 if go>0 else 0;c.save()
    if stand<1: thing(c,'chair',X+350,835,1.35);person(c,BE,X+350,985,1.3,sit=True,face=-1,mood='happy',t=t)
    else: thing(c,'chair',910-off*1.2,835,1.35);person(c,BE,X+300,1000,1.3,face=1,mood='laugh' if go>0 else 'happy',pose='handL',walk=wk,t=t*.8)
    person(c,'ArminF',X-(0 if stand>=1 else 60*(1-stand)),1015,1.3,face=1,mood='happy',pose='handR',walk=wk,t=t*.8);c.restore();track(c,t) if go>0 else None
def happy(c,r,t):
    q=segs(r);la=t-r['a'];b=at("She isn't on her chair",'She');u=ease((t-b+.2)/.9);z=1.05+.45*u;cx,cy=clampc(960-560*u,620,z);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);field_(c,'gym');beachair(c,t,190,890,1.0,empty=True);group(c,t,mood='laugh',pose='up',x0=420,dx=205,y=860);person(c,NO,1240,990,1.02,face=-1,mood='laugh',pose='clap',t=t);person(c,'WalterS',1480,990,1.02,face=-1,mood='laugh',pose='up',t=t);person(c,'ArminF',620,1000,1.08,face=1,mood='laugh',pose='clap',t=t);person(c,BE,930,1000,1.2,face=0,mood='laugh',pose='up',blush=1,t=t);confetti(c,t,r['a']-1.5,60,3)
    g=pop(t,b+.4)
    if g>0: glowring(c,190,760,150,t);
    c.restore()
def speakerx(c,r,t):
    q=segs(r);cs=now_(q,t);b=q[-1] if q[-1]['spk']==A else None;ar_=t>[s for s in q if s['spk']==A][0]['t0']-.2;w=[s for s in q if s['spk']==TO];scene(c,'gym',-500,-60,1.3);rr(c,0,0,W,H,0,'#10182c',.25);person(c,'ArminF',560,1240,1.6,face=1 if not ar_ else 0,look=1 if not ar_ else 0,mood='wow' if not ar_ else 'wow' if not tkof(cs,A,t) else 'nervous',talk=tkof(cs,A,t),pose='open' if tkof(cs,A,t) else 'rest',legs=False,t=t)
    if not ar_: speaker(c,1380,240,t,pop(t,r['a']+.1),1.35);head_(c,TO,1720,250,100,t,'happy','#cfe6e2',tkof(cs,TO,t))
    s=[s for s in q if 'One, four. ' in s['text']+' ' and s['spk']==TO][0];f=[s for s in q if s['spk']==A and 'One, four' in s['text']][0]
    dg=[(frac(s,'One'),'1'),(frac(s,'four'),'4')]
    for k,(a,d) in enumerate(dg):
        g=pop(t,a,.25)
        if g>0: numcard(c,1270+k*270,620,d,g,1.0)
    w_=[s for s in q if 'wrong room' in s['text']][0];label(c,'fourteen = 14',1400,860 if 0 else 800,76,pop(t,frac(s,'Fourteen')) if t<w_['t0'] else 0);g=pop(t,frac(w_,'wrong'));label(c,'the wrong room!',1330,240,100,g,RD)
def stickx(c,r,t):
    q=segs(r);cs=now_(q,t);scene(c,'gym',-280,-160,1.35);giv=at("It's for you","It's");u=ease((t-giv+.1)/.7);group(c,t,mood='happy',x0=150,dx=270,y=880,s=.9);person(c,BE,720,1050,1.5,face=1,mood='happy' if t<giv else 'laugh',pose='stick' if u<=0 else 'open' if tkof(cs,BE,t) else 'rest',item='stick' if u<=0 else None,talk=tkof(cs,BE,t),t=t);person(c,'ArminF',1270,1060,1.35,face=-1,mood='nervous' if u<1 else 'laugh',pose='rest' if u<1 else 'stick',item='stick' if u>=1 else None,t=t)
    if 0<u<1: x=860+260*u;line(c,[(x,760),(x+4,1045)],'#7a4a2c',15);line(c,[(x-30,760),(x+20,760)],'#7a4a2c',18)
    label(c,'stick',985,300,96,pop(t,at('This is my stick','stick')) if t<giv+1.6 else 0)
def think(c,r,t):
    q=segs(r);cs=now_(q,t);scene(c,'consult',-560,-140,1.35);rr(c,0,0,W,H,0,'#10182c',.3);f=q[-1]['t0'];person(c,'ArminF',470,1240,1.6,face=1,mood='wow' if t<f-.3 else 'laugh' if not tkof(cs,A,t) else 'happy',pose='rest' if t<f-.3 else 'point',talk=tkof(cs,A,t),legs=False,t=t);[ell(c,x,y,w,w,'#ffffff') for x,y,w in((760,560,20),(840,500,32))];ell(c,1340,430,480,360,'#ffffff');c.save();c.save();c.translate(1340,430);c.scale(480,360);c.new_path();c.arc(0,0,.97,0,2*PI);c.restore();c.clip();scene(c,'gym',860,90,.62);a=q[0]['t0'];rd=frac(q[0],'Red shoes') if 'Red' in q[0]['text'] else tt('Red shoes?')
    u=ease((t-f+.6)/.8);z=2.6-1.45*u;fy=790-60*u;person(c,NO,1340,fy if u>0 else 720,z,face=0,mood='happy',t=t,pose='rest' if u<.9 else 'wave');c.restore()
    label(c,'red shoes',1270,180,92,pop(t,rd) if t<f-.4 else 0,RD);numcard(c,1750,250,71,pop(t,a) if 1 else 0,1.0,'seventy-one');dp(c,1700,700,40,1.5*pop(t,at('The doctor is in room forty','room')),'ROOM')
def liftx(c,r,t):
    q=segs(r);cs=now_(q,t);la=t-r['a'];b=r['shot'];field_(c,'lifthall');rr(c,880,54,260,96,14,RD);T(c,'LIFT',1010,124,72,'#ffffff');op=ease((t-tt("Hello, teacher! I'm the doctor")+.75)/.8);who=at('And who is in the lift','And');n='4' if t<who-1.5 else '3' if t<who-.4 else '2' if t<who+.8 else '1'
    def ins(): person(c,'WalterS',820,860,1.0,face=0,mood='laugh',pose='wave' if op>.8 else 'rest',t=t);person(c,BE,1215,872,1.05,face=-1,mood='laugh',t=t);person(c,NO,1010,882,1.13,face=-1,mood='laugh' if not tkof(cs,NO,t) else 'happy',pose='self' if t>at("I'm the doctor","I'm") and tkof(cs,NO,t) else 'rest',talk=tkof(cs,NO,t),t=t)
    bg.lift_(c,690,860,640,640,op,ins,n);no=at('Sixty stairs again? No','No!');u=ease((la-.0)/1.0)
    person(c,'ArminF',330,1000,1.15,face=1,mood='nervous' if t<no else 'happy' if op<=0 and not (t>who) else 'wow' if not tkof(cs,A,t) else 'happy',pose='stick',item='stick',talk=tkof(cs,A,t),t=t)
    if t<no+1.0 and b=='lift':
        g=pop(t,r['a']+.4)
        if g>0: card_(c,1600,330,480,400,g,lambda:([rr(c,-190+i*62,110-i*56,330-i*62+50,56,3,shade('#c9b48f',1-.05*i)) for i in range(5)],T(c,'60',-120,-70,110,OR)));cross(c,1600,330,140,pop(t,no))
    label(c,'lift',1560,560,110,pop(t,at('There is a lift','lift')) if b=='lift' and op<=0 else 0)
    d=at("I'm the doctor!","I'm") if b=='lift2' else 1e9
    if t>d+.3: g=pop(t,d+.4);head_(c,'NoraD',1640,330,200*g,t,'laugh','#cfe6e2');label(c,'the doctor!',1640,620,80,g)
    if b=='lift2' and t>at("And I'm number thirty","And"): ticket(c,120,300 if 0 else 330,.62,30,-.06,pop(t,at("And I'm number thirty",'thirty')))
def toes(c,r,t):
    q=segs(r);cs=now_(q,t);bg.grad(c,0,0,W,H,'#dcebf0','#b4cdd6');bg.lampglow(c,960,480,900,.35);rr(c,0,840,W,240,0,'#6fa8a0');rr(c,0,840,W,20,0,'#8fc4bb');head_(c,'NoraD',290,300,190,t,'happy','#cfe6e2',tkof(cs,NO,t));head_(c,'ArminF',290,720,150,t,'nervous' if t<at('Five toes','Five') else 'happy','#ffe9c2')
    sk=K['ArminF'][0];d=shade(sk,.88);c.save();c.translate(1130,760);rr(c,-150,20,300,300,60,K['ArminF'][5]);rr(c,-165,10,330,60,24,shade(K['ArminF'][5],.8));c.new_path();c.move_to(-110,40);c.curve_to(-120,-120,-190,-230,-190,-330);c.curve_to(-180,-430,190,-430,190,-300);c.curve_to(180,-180,110,-120,110,40);c.close_path();col(c,sk);c.fill();ell(c,-90,-300,80,60,'#e8635a',.22)
    TO_=[(-140,-420,52,76),(-52,-448,34,58),(24,-440,32,54),(92,-416,30,48),(154,-376,27,42)];s=q[0];W5=['One','two','three','four','five']
    for i,(x,y,a_,b_) in enumerate(TO_):
        a=frac(s,W5[i]);on=t>a-.05;z=1.14 if a-.05<t<a+.35 else 1;ell(c,x,y,a_*z,b_*z,d);ell(c,x,y-3,a_*.95*z,b_*.95*z,sk);ell(c,x,y-b_*.52,a_*.55,b_*.27,'#fbe3d6')
        if on: g=pop(t,a-.05,.25);X=[-230,-86,34,154,282][i];Y=[-560,-610,-610,-590,-530][i];ell(c,X,Y,56*g,56*g,'#fffdf7');T(c,str(i+1),X,Y+27*g,76*g,OR)
    c.restore();label(c,'5 toes',1600,560,96,pop(t,at('Five toes','Five')))
NC=[34,33,33]
def bigcake(c,x,y,s,t,out=None):
    """birthday cake with 100 candles, base at y; out: time when they are blown out"""
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,6,420,34,'#10182c',.2);ell(c,0,-4,420,38,'#e8eef0');i_=0
    for k,(w,h,yb,cl) in enumerate(((680,120,-10,'#fff3e4'),(500,110,-130,'#f6c4cf'),(330,100,-240,'#fff3e4'))):
        rr(c,-w/2,yb-h,w,h,16,cl);c.save();rr(c,-w/2,yb-h,w,h,16);c.clip();[ell(c,-w/2+q*42+18,yb-h+14,24,30 if q%2 else 22,'#d9604a' if k!=1 else '#ffffff') for q in range(w//42+1)];c.restore();ell(c,0,yb-h,w/2,22,shade('#d9604a',1.06) if k!=1 else '#ffffff')
    for k,(w,yb) in ((0,(680,-130)),(1,(500,-240)),(2,(330,-340))):
        n=NC[k];inner=[0,250,165][0] if k==2 else (250 if k==0 else 165);r=random.Random(k)
        for i in range(n):
            a=2*PI*i/n+.05;X=math.cos(a)*(w/2-16-(i%2)*(16 if k<2 else 60));Y=yb+math.sin(a)*(14 if k<2 else 14);
            if k<2 and math.sin(a)<-.0: Y=yb-4
            cl=['#3f7fb8','#ffd84d','#2f9a7a','#ffffff','#e58aa0'][i%5];rr(c,X-3,Y-34,6,34,2,cl)
            if out is None or t<out+ (X+340)/680*.5: ell(c,X,Y-43,5,10+2*math.sin(t*14+i),'#ffb52e');ell(c,X,Y-41,2.6,5,'#fff6d0')
            elif t<out+2.2: u=t-out;ell(c,X+math.sin(u*4+i)*8,Y-50-u*60,4+u*4,6+u*5,'#ffffff',.45*max(0,1-u/2.2))
    c.restore()
def cakex(c,r,t):
    q=segs(r);cs=now_(q,t);b=r['shot'];c.save();c.translate(-150,-120);c.scale(1.18,1.18);field_(c,'waiting');rr(c,700,80,520,250,10,'#101827');c.restore();rr(c,500,8,940,100,30,RD);T(c,'HAPPY BIRTHDAY!',970,86,82,'#ffffff')
    for i,cl in enumerate((RD,'#3f7fb8','#2f9a7a',YE,'#e58aa0','#8a5fb0')): x=(70,1850,170,1750,300,1620)[i];y=(300,300,190,180,110,100)[i]+10*math.sin(t*1.4+i);line(c,[(x,y+60),(x+8*math.sin(t+i),y+300)],'#ffffff',3,.7);ell(c,x,y,52,64,cl);ell(c,x-16,y-20,12,17,'#ffffff',.45)
    s3=[s for s in S if s['text']=='One, two, three!'][0];out=s3['t1']+.25;bl=t>s3['t0']-.2
    if b=='cake':
        for w,x,f in(('Se1',150,1),('Se0',370,1),('Se3',1790,-1),('Se4',1580,-1)): person(c,w,x,990,1.05,face=f,mood='laugh',pose='clap' if t>out else 'rest',t=t+x)
        person(c,'WalterS',620,1010,1.15,face=1,mood='laugh',pose='clap' if t>out else 'rest',t=t);person(c,'NoraD',1330,1010,1.15,face=-1,mood='laugh',pose='clap' if t>out else 'rest',t=t);person(c,'BeaP',960,960,1.5,face=0,mood='wow' if bl and t<out+.5 else 'laugh',t=t);rr(c,470,900,980,200,20,'#ffffff');rr(c,470,900,980,26,12,'#dfe9ec');bigcake(c,960,930,.92,t,out);label(c,'for Bea',1530,520 if 0 else 330,84,pop(t,at("It's for Bea","for")) if not bl else 0)
        if bl:
            for k,w in enumerate(('One','two','three')):
                a=frac(s3,w)
                if a-.08<t<(frac(s3,('One','two','three')[k+1])-.08 if k<2 else s3['t1']+.3): numcard(c,1230,235,k+1,pop(t,a-.08,.2),.9,WORD[k+1])
        return
    person(c,'ArminW',1640,1060,1.28,face=-1,mood='laugh',pose='clap',t=t);person(c,'WalterS',400,1060,1.32,face=1,mood='laugh' if not tkof(cs,WA,t) else 'happy',pose='open' if tkof(cs,WA,t) else 'rest',talk=tkof(cs,WA,t),t=t);person(c,'BeaP',1000,985,1.5,face=-1,mood='laugh' if not tkof(cs,BE,t) else 'happy',talk=tkof(cs,BE,t),pose='up' if t>at('One hundred and one','One') else 'rest',t=t);rr(c,560,930,860,200,20,'#ffffff');rr(c,560,930,860,26,12,'#dfe9ec');bigcake(c,1000,950,.62,t,-9);g=pop(t,at('One hundred and one','One'));numcard(c,1370,240,101,g,1.0);confetti(c,t,at('One hundred and one','One')-.4,50,6)
def cream(c,x,y,s,g=1):
    if g<=0: return
    c.save();c.translate(x,y);c.scale(s*g,s*g);rr(c,-190,-86,380,180,14,'#10182c',.18);rr(c,-190,-92,380,180,14,'#ffffff');rr(c,-190,-92,120,180,14,'#2f8f9f');rr(c,-90,-92,20,180,0,'#2f8f9f');rr(c,-142,-46,24,88,4,'#ffffff');rr(c,-174,-14,88,24,4,'#ffffff');T(c,'FOOT',60,-10,70,NV);T(c,'CREAM',60,54,56,OR);c.restore()
def pay(c,r,t):
    q=segs(r);cs=now_(q,t);b=r['shot']
    if b=='pay':
        c.save();c.translate(-190,-90);c.scale(1.22,1.22);field_(c,'waiting');screen(c,t);c.restore();person(c,TO,1430,1060,1.3,face=-1,mood='happy',pose='open' if tkof(cs,TO,t) else 'rest',talk=tkof(cs,TO,t),t=t);person(c,'ArminW',480,1070,1.35,face=1,mood='happy',pose='stick',item='stick',talk=tkof(cs,A,t),t=t);cream(c,950,560,1.0,pop(t,at('this is for your foot','this')));g=pop(t,at("It's fourteen euros",'fourteen'))
        if g>0: c.save();c.translate(950,755);c.scale(g*.85,g*.85);rr(c,-190,-90,380,180,40,YE);T(c,'14 €',0,46,130,NV);c.restore()
        a=at('Fourteen, not forty! ','not forty') if [s for s in S if 'Fourteen, not forty! ' in s['text']] else 1e9
        if t>a and t<q[-1]['t1']+1: g=pop(t,a);c.save();c.translate(330,190);c.scale(g*.7,g*.7);rr(c,-190,-90,380,180,40,'#c9ced8');T(c,'40 €',0,46,130,NV);cross(c,0,0,80,1);c.restore()
        return
    la=t-r['a'];room_(c,t,-600,-90,1.5);rr(c,0,0,W,H,0,'#10182c',.25);person(c,'ArminW',520,1240,1.65,face=1,mood='wow' if not tkof(cs,A,t) else 'nervous',pose='open',talk=tkof(cs,A,t),legs=False,t=t)
    c.save();c.translate(1330,600);c.rotate(.04*math.sin(t*5));c.new_path();c.move_to(-230,-150);c.curve_to(-200,-420,200,-420,230,-150);col(c,'#6b4a34');c.set_line_width(34);c.stroke();ell(c,0,-140,300,60,'#3a261a');ticket(c,-60,-190,.55,30,-.2);rr(c,-300,-140,600,400,50,'#8a6246');rr(c,-300,-140,600,30,14,'#a9764c');rr(c,-40,-10,80,70,12,'#f2c230');c.restore()
    label(c,'money?',1330,170,120,pop(t,at('Where is my money','money')),RD)
INS.update(foot=footx,lcard=lcard,ticket=ticketx,papers=papers,count=count,sleep=count,call=callx,mistake=mistake,stairs=stairsx,stairs2=stairs2,down=stairsx,door=door,ow=owx,sign=signx,hundred=hundred,bea2=bea2,idea=idea,walk=walk,walk2=walk,happy=happy,speaker=speakerx,stick=stickx,think=think,lift=liftx,lift2=liftx,toes=toes,cake=cakex,cake2=cakex,pay=pay,wallet=pay)
# ---- lesson ----
def ending(c,n,x,y,z,teen,hi=False):
    """fourTEEN / forTY with the end in colour"""
    w=WORD[n];k=4 if teen else 2;c.select_font_face('Poppins',0,1);c.set_font_size(z);a=c.text_extents(w[:-k])[4];b=c.text_extents(w[-k:])[4];X=x-(a+b)/2;T(c,w[:-k],X,y,z,NV,'l');T(c,w[-k:],X+a,y,z,OR if teen else GN,'l');return X+a,b
def teachx(c,b,r,t,q,la,ar):
    if b=='teach1':
        stopbar(c,la);g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3);s=q[0];[numcard(c,x,450,n,pop(t,frac(s,w)),1.35,WORD[n]) for x,n,w in((1100,13,'Thirteen'),(1560,30,'thirty'))];T(c,'or',1330,480,80,NV) if t>frac(s,'thirty') else None;return
    if b=='teach1a':
        th=[s for s in q if s['text'].startswith('Thirty')][0];tn=q[0]
        for x,L,s,teen,cl,wd in((500,(13,14,15),tn,True,'#ffe9dc','long: teen'),(1420,(30,40,50),th,False,'#dcf1ea','short: ty')):
            g=pop(t,s['t0']-.15)
            if g<=0: continue
            panel(c,x-430,40,860,790,cl)
            for j,n in enumerate(L):
                a=frac(s,WORD[n].capitalize());k=pop(t,a-.08);now=a-.08<t<a+.9
                if k>0: y=158+j*166;card_(c,x,y,780,150,k*(1.04 if now else 1),lambda:(T(c,str(n),-265,36,104,NV),ending(c,n,90,28,84,teen)))
            e=[z for z in q if ('long' if teen else 'short') in z['text']][0];a=frac(e,'long' if teen else 'short');k=ease((t-a)/(.9 if teen else .3))
            if k>0: L_=640 if teen else 200;rr(c,x-320,640,L_*k,54,27,OR if teen else GN);T(c,'-teen' if teen else '-ty',x,780,96,OR if teen else GN)
        stopb=0;head_(c,'ArminF',960,940,120,t,'happy','#ffe9c2',tk_(t) if any(s['t0']<t<s['t1'] for s in q) else 0);return
    if b=='teach2':
        stopbar(c,la);g=ease(la/.45);ar(-300+760*g,'up' if la<1.2 else 'open','happy',1,1.3);s=[s for s in q if 'How old' in s['text']][0];card_(c,1330,430,960,300,pop(t,frac(s,'How old')),lambda:rich(c,'How old are you?',0,40,100));return
    ar(290,'open',z=1.1);i=[k for k,s in enumerate(q) if s['t0']-.2<=t];s=q[i[-1]] if i else q[0];x=1190
    def seg(sub): return [z for z in q if sub in z['text']][0]
    h,am,sh,p1,p2=seg('I have twenty'),seg('I am twenty'),seg('How old is she'),seg('Seventy and one'),seg('Eighty and four')
    if t<sh['t0']-.2:
        card_(c,x,300,1180,250,pop(t,frac(h,'I have')),lambda:(rich(c,'I have 24 years.',-60,40,106),cross(c,480,0,54,pop(t,frac(h,'years')))));card_(c,x,650,1180,250,pop(t,frac(am,'I am')),lambda:(T(c,'I',-420,40,110,NV),T(c,'am',-260,40,110,GN),T(c,'24.',-40,40,110,OR),T(c,'(twenty-four)',240,34,56,NV),check(c,490,0,50,pop(t,frac(am,'four')))))
    elif t<p1['t0']-.2:
        head_(c,NO,x,240,180,t,'happy','#e3daf2');z=[s for s in q if 'She is seventy' in s['text']][0];card_(c,x,560,1080,170,pop(t,frac(sh,'How old')),lambda:rich(c,'How old is she?',0,34,96));card_(c,x,790,1080,170,pop(t,frac(z,'She is')),lambda:(T(c,'She',-330,34,96,NV),T(c,'is',-180,34,96,GN),T(c,'71.',-30,34,96,OR),T(c,'(seventy-one)',280,28,56,NV)))
    else:
        for y,s,a_,b_,sm,w in((290,p1,70,1,71,'seventy-one'),(650,p2,80,4,84,'eighty-four')):
            a=s['t0'];w1,w2=WORD[a_],WORD[b_];a1=frac(s,w1.capitalize());a2=frac(s,'and '+w2)+.25;a3=frac(s,w)
            numcard(c,740,y,a_,pop(t,a1),1.05,w1);T(c,'+',935,y+45,120,NV) if t>a2 else None;numcard(c,1120,y,b_,pop(t,a2),1.05,w2);T(c,'=',1310,y+45,120,NV) if t>a3 else None;numcard(c,1580,y,sm,pop(t,a3),1.3,w,GN)
def sumA(c,b,r,t,q,la,ar):
    head(c,'Today you learned')
    if b=='sum1':
        for s in q[1:]:
            base=0 if s['text'].startswith('One') else 10
            for i in range(10):
                n=base+i+1;w=WORD[n];a=frac(s,(w.capitalize() if i==0 else ' '+w));g=pop(t,a-.05,.25);now=a-.05<t<a+.5;x=960+(i%5-2)*368;y=(270 if base==0 else 660)+(i//5)*190
                card_(c,x,y,346,172,g*(1.07 if now else 1),lambda:(T(c,str(n),-112 if n>9 else -108,32,86 if n>9 else 100,OR if now else NV),T(c,w,54,16 if n<11 else 14,54 if n<11 else 48 if len(w)<8 else 42 if len(w)<9 else 37,GN)),YE if now else '#fffdf7')
        T(c,'-teen: 13, 14, 15, 16, 17, 18, 19',960,1010,46,NV) if t>q[-1]['t1']-2 else None
        return
    if b=='sum2':
        s=q[0]
        for i,n in enumerate((30,40,50,60,70,80,90,100)):
            w=WORD[n];a=frac(s,w.capitalize() if i==0 else ' '+w);now=a-.05<t<a+.6;numcard(c,285+(i%4)*450,330+(i//4)*380,n,pop(t,a-.05,.25)*(1.06 if now else 1),1.25,w,OR if now else NV,YE if now else '#fffdf7')
        T(c,'21 = twenty-one     35 = thirty-five     84 = eighty-four',960,1030,48,NV);return
    Y=[s for s in q if 'are you' in s['text']][0];Z=[s for s in q if 'is he' in s['text']][0]
    for x,w,s1,l1,l2,k1,k2,bgc in((500,'ArminF',Y,'How old are you?',("I'm",'24.'),'How',"I'm",'#ffe9c2'),(1420,WA,Z,'How old is he?',("He's",'84.'),'How',"He's",'#ffe0d0')):
        g=pop(t,s1['t0']-.1);s2=[s for s in q if k2 in s['text']][0]
        if g>0: panel(c,x-430,200,860,760);head_(c,w,x,400,160,t,'happy',bgc);rich(c,l1,x,680,82);k=pop(t,frac(s2,k2));c.save();c.translate(x,860);c.scale(max(.01,k),max(.01,k));T(c,l2[0],-120,0,104,GN);T(c,l2[1],125,0,104,OR);c.restore()
LES.update(teach1=teachx,teach1a=teachx,teach2=teachx,teach2a=teachx,sum1=sumA,sum2=sumA,sum3=sumA)
hd=lambda w,m='happy',b_='#ffe9c2',x=0:lambda c,t:head_(c,w,x,0,115,t,m,b_)
SAY.update(say1=("I'm number thirty.",lambda c,t:ticket(c,0,-10,.62,30,-.04)),say2=('How old are you?',lambda c,t:(head_(c,'ArminF',-110,0,105,t,'happy','#ffe9c2'),T(c,'?',110,62,190,OR))),say3=("I'm twenty-four.",lambda c,t:(head_(c,'ArminF',-150,0,105,t,'happy','#ffe9c2'),numcard(c,130,0,24,1,.95))),say4=('How old is your mother?',lambda c,t:(head_(c,'Wa0',-150,0,95,t,'happy','#dcebf6'),head_(c,NO,60,0,115,t,'happy','#e3daf2'),T(c,'?',240,60,170,OR))),say5=("She's seventy-one.",lambda c,t:(head_(c,NO,-150,0,105,t,'happy','#e3daf2'),numcard(c,130,0,71,1,.95))))
TALK.update(talk1=("What's your number, please?",["I'm number ________."],None),talk2=('How old are you?',["I'm ________."],None),talk3=('What room is this?',['Room ________.'],None),talk4=('Now you are my teacher!',None,lambda c,t:card_(c,0,0,900,260,1,lambda:T(c,'Very good!',0,34,110,'#2f9e63'))))
_l0=kit.lesson
def lesson2(c,b,r,t,talk,spk):
    _l0(c,b,r,t,talk,spk);s=segs(r)[-1]
    if b=='talk1':
        g=pop(t,at("What's your number, please",'number'));on=t<=s['t1']+.05
        if on: ticket(c,1180,720,.85,17,.03,g)
        else: ticket(c,482,740,.5,17,.05,1)
    if b=='talk2' and t<=s['t1']+.05: T(c,'?',1180,800,300,OR)
    if b=='talk3': g=pop(t,at('What room is this','this'));dp(c,1180 if t<=s['t1']+.05 else 482,720 if t<=s['t1']+.05 else 740,14,(2.0 if t<=s['t1']+.05 else .75)*g,None)
kit.lesson=lesson2
Q.update({'quiz1':('Listen. What number is it?',['5','15','50'],2,'ear'),'quiz2':('How do we say it?',['forty-eight','eighty-four','eighteen'],1,'84'),'quiz3':("What's the right question?",['How old are you?','What years are you?','How many are you?'],0,'old'),'quiz4':('I ___ twenty-four.',['have','is','am'],2,'arm'),'quiz5':('Where is the doctor?',['in room 14','in room 40','in the lift'],1,'doc')})
def qpic(c,p,t,mood,dn):
    if p=='ear': (speaker(c,480,600,t,1,1.35) if not dn else numcard(c,480,590,50,1,1.9,'fifty'))
    elif p=='84': numcard(c,480,580,84,1,1.9,'eighty-four' if dn else None)
    elif p=='old': person(c,WA,600,1120,1.05,face=-1,mood='happy',t=t);person(c,'ArminF',340,1120,1.05,face=1,mood=mood,pose='open',t=t);T(c,'?' if not dn else '84',600 if dn else 470,430,130,OR)
    elif p=='arm': person(c,'ArminF',480,1180,1.35,face=1,mood=mood,pose='self',t=t);numcard(c,690,420,24,1,.72)
    elif p=='doc':
        scene(c,'consult',-130,310,.62) if not dn else scene(c,'gym',60,310,.62)
        if not dn: person(c,'ArminF',560,900,.95,face=-1,mood='wow',pose='stick',item='stick',t=t);T(c,'?',330,480,170,OR)
        else: person(c,NO,480,900,1.0,face=0,mood='laugh',pose='wave',t=t);dp(c,690,420,40,.8,'ROOM')
QPIC[0]=qpic
# ---- scenes with people ----
def seats(c,t,L):
    for w,i in L: sitter(c,w,i,t+i*1.3,mood='nervous' if i%2 else 'happy')
def pre(c,b,r,t,cs):
    if b in('open','wait','wait2'): screen(c,t)
    if b=='open': seats(c,t,(('Wa0',0),('Wa1',1),('Wa2',4),('Wa3',5)))
    if b in('wait','wait2'): seats(c,t,(('Wa0',0),('Wa1',1),('Wa2',4),('Wa3',5)))
    if b in('class',): beachair(c,t,130,850,.85,mood='happy',face=1);group(c,t,x0=330,dx=182,y=850,mood='happy' if t<tt('A teacher! Five weeks') else 'laugh',pose='rest' if t<tt('A teacher! Five weeks') else 'clap')
    if b=='ages': group(c,t,x0=230,dx=250,y=850,s=.86,mood='happy',skip=(6,))
    if b=='bea': thing(c,'chair',620,790,1.45);group(c,t,x0=1130,dx=150,y=820,s=.7,skip=(5,6),hop=1,mood='laugh') if r['shot']=='bea' else None
def mod(k,nm,b,r,t,cs,sp):
    tx=cs['text'] if cs else ''
    if b=='open': k['mood']='nervous' if nm==A else 'happy'
    if b in('wait','wait2'):
        if nm==A: k['mood']='nervous' if b=='wait2' else 'laugh' if 'Thirteen' in tx or "That's me" in tx and cs['spk']==A else 'wow' if cs and cs['spk']==WA else 'happy'
    if b=='class' and nm==A: k['mood']='wow' if not sp else 'nervous'
    if b=='class' and nm!=A: k['mood']='laugh' if 'Five weeks' in tx else 'happy'
    if b=='class' and nm==NO and sp and 'A teacher' in tx: k['pose']='up'
    if b=='ages':
        if nm==NO and 'baby' in tx: k['mood']='laugh'
        if nm==A: k['mood']='wow' if 'seventy-one' in tx else 'nervous' if 'foot' in tx else 'happy'
    if b=='bea': k['mood']='happy'
    if b=='bea' and nm==BE and sp and 'hundred' not in tx: k['still']=1
    if b=='room':
        if nm==TO: k['hide']=t<tt('Ah, number thirty')-.35;k['mood']='nervous'
        if nm==A: k['mood']='wow' if 'white coat' not in tx else 'happy'
        if nm==A: k['still']=1
    if b=='exam':
        cl=cs and cs['spk']=='Class' and cs['t0']<t<cs['t1']
        if cl and nm!=A: k['talk']=tk_(t);k['mood']='happy';k['pose']='open'
        elif nm==A: k['mood']='wow' if 'eighty-four!' in tx else 'nervous' if 'forty?' in tx else 'happy';k['still']=1
        elif nm==WA and sp: k['mood']='happy'
        else: k['mood']='laugh' if 'eighty-four' in tx or cl else 'happy'
def over(c,b,r,t,cs):
    tx=cs['text'] if cs else '';s=cs
    if b=='open': label(c,'waiting room',1630,95,72,pop(t,at('This is the waiting room','waiting')));label(c,'Armin',633,248,56,pop(t,at("Armin is at the doctor's",'Armin')) if t<at('This is the waiting room','waiting')-.2 else 0,NV)
    if b=='wait' and s and s['spk']==WA and 'number thirteen' in tx: numcard(c,250,250,13,pop(t,frac(s,'number thirteen')),1.0,'thirteen')
    if 0: 0
    if b=='wait2': numcard(c,1720,160,30,pop(t,tt('Thirty? Oh no')),1.05,'thirty')
    if b=='class' and 'ten people' in tx and r['shot']=='class': numcard(c,1385,158,10,pop(t,frac(s,'ten')),.95,'ten people')
    if b=='class' and 'Five weeks' in tx: numcard(c,1290,125,5,pop(t,frac(s,'Five')),.85,'weeks')
    if b=='ages':
        X=lambda x:960+(x-960)*1.12
        for x,n,q_,w in((520,84,"I'm eighty-four. And",'eighty-four'),(930,71,"She's only seventy-one",'seventy-one'),(1400,24,"I'm twenty-four.",'twenty-four')):
            L=[s_ for s_ in S if q_ in s_['text'] and s_['shot']=='ages']
            if L: numcard(c,X(x),118,n,pop(t,frac(L[0],w)),.80,w)
        g=pop(t,at('how old is your foot','foot'))
        if g>0: arrow(c,1770,690,1610,960,RD,20,(t-at('how old is your foot','foot'))/.3);T(c,'?',1800,650,190*g,RD)
    if b=='bea' and 'one hundred' in tx and s['spk']==BE: numcard(c,330,290,100,pop(t,frac(s,'one hundred')),1.4,'one hundred')
    if b=='room':
        if 'desk' in tx and 'There is a' in tx: label(c,'desk',620,800,84,pop(t,frac(s,'desk')) if t<frac(s,'white coat')-.1 else 0);label(c,'white coat',400,440,84,pop(t,frac(s,'white coat')))
        if 'no doctor' in tx: label(c,'no doctor!',560,330,110,pop(t,frac(s,'no doctor')),RD)
        if s and s['spk']==TO and 'seventy-one' in tx: numcard(c,1690,230,71,pop(t,frac(s,'seventy-one')),1.1,'seventy-one')
        if s and s['spk']==TO and 'red' in tx: g=pop(t,frac(s,'shoes'));card_(c,1660,620,440,250,g,lambda:[(rr(c,x,-30,170,70,34,RD),rr(c,x,24,180,22,10,'#ffffff'),rr(c,x+6,-80,80,80,24,RD),line(c,[(x+80,-30),(x+120,-14)],'#ffffff',7)) for x in(-200,20)])
    if b=='exam':
        if 'Your foot is OK' in tx or 'no stairs' in tx: numcard(c,440,190,14,pop(t,frac(s,'fourteen')) if 'fourteen' in tx else 0,1.1,'days')
        if 'eighty-four!' in tx and s['spk']==NO: numcard(c,400,280,84,pop(t,frac(s,'eighty-four')),1.3,'eighty-four')
        if s and s['spk']==A: [numcard(c,x,165,n,pop(t,frac(s,w)),.85,w.lower()) for x,n,w in((420,14,'Fourteen'),(770,40,'forty'))]
        if s and s['spk']=='Class': label(c,'Fourteen!',960,170,130,pop(t,s['t0'],.25),GN)
    if b=='end':
        n=tt('Next lesson');g=back((t-n+.1)/.4)
        if g>0:
            nextcard(c,t,8,'Shopping',g);k=pop(t,at('How much is it','How'))
            if k>0: c.save();c.translate(1430,560);c.scale(k,k);rr(c,-170,-120,340,330,20,'#c99a63');c.new_path();c.arc(0,-120,80,PI,2*PI);col(c,'#8a6246');c.set_line_width(18);c.stroke();ell(c,-90,-150,52,54,'#d6493a');rr(c,-20,-250,84,140,12,'#ffffff');rr(c,-20,-250,84,36,12,'#3f7fb8');ell(c,110,-140,46,40,'#e0a23c');rr(c,-170,-120,340,330,20,'#d9ae78');c.rotate(.06);rr(c,-130,-30,260,140,26,YE);T(c,'€ ?',0,72,110,NV);c.restore()
        else: rr(c,260,40,1400,190,60,NV);T(c,'My favourite number is ... And YOU?',960,158,62,YE)
def cam(b,r,t,cs,cx,cy,z):
    if b in('wait','wait2') and ':' in r['shot']: z=min(z,1.32);cy=490
    return cx,cy,z
HOOK.update(cam=cam,pre=pre,mod=mod,over=over)
sit=lambda n,i,**k:P(n,SEAT(i),808,.95,sit=True,**k)
WAITC=[P(A,560,960,1.08,1,who='ArminF'),P(WA,930,965,1.08,-1),P(TO,1330,965,1.08,-1)]
SH.update(open=('waiting',[sit(A,2,who='ArminF'),sit(WA,3)],(960,560,1.04)),wait=('waiting',WAITC,(960,560,1.1)),wait2=('waiting',WAITC[:1],(960,560,1.1)),
 **{'class':('gym',[P(WA,760,985,1.06,1,who='WalterS'),P(NO,1110,985,1.06,1),P(A,1620,990,1.1,-1,who='ArminF')],(960,560,1.04))},ages=('gym',[P(WA,520,1000,1.12,1,who='WalterS'),P(NO,930,1000,1.12,1),P(A,1400,1000,1.12,-1,who='ArminF')],(960,560,1.12)),bea=('gym',[P(BE,620,960,1.4,1,sit=True),P(A,1230,980,1.2,-1,who='ArminF')],(860,560,1.12)),
 room=('consult',[P(A,1010,1000,1.15,1,who='ArminF',pose='stick',item='stick'),P(TO,1480,1000,1.12,-1)],(960,560,1.04)),exam=('consult',[P(BE,300,1010,1.1,1),P(WA,640,1000,1.1,1),P(NO,1130,1000,1.12,1,who='NoraD'),P(A,1520,790,1.1,-1,who='ArminW',sit=True)],(960,560,1.06)),end=('waiting',[P(A,620,1000,1.05,1,who='ArminW',pose='stick',item='stick')],(960,560,1.06)))
B.SH=SH
if __name__=='__main__': main(22)
