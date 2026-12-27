import sys,re,math,subprocess,os,numpy as np,cv2
import cairocffi as cairo
import rig,bg,base as B
from rig import *
from bg import T,txt
S=B.S;R=B.R;TOT=B.TOT;W,H,FPS=1920,1080,30;ease,back=B.ease,B.back
JOBS={'doctor','nurse','teacher','pilot','farmer','taxi','driver','office','worker','player','pilots','Doctor','Nurse','Teacher','Pilot','Farmer','Taxi','Office','Football','football'}
B.CW=JOBS;B.NW={'He','he','She','she','Hes','hes','Shes','shes','Is','is','isnt','Im','am'}
for s in S: s['card']=None
def tt(sub,n=0,k='t0'): return [s for s in S if sub in s['text']][n][k]
P=lambda n,x,y=880,s=1,face=0,pose='rest',mood='happy',**k:dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,**k)
A='Armin';O='Omar'
dk=lambda n,x,f=0,**k:P(n,x,862,1,f,'desk',sit=True,legs=False,**k)
DX=[300,680,1060,1440,1790]
full=[dk('Liam',300,1),dk('Yuki',680,1),dk(A,1060,-1),dk('Hanna',1440,-1),dk('x9',1790,-1)]
SH=dict(
 open=('classA',[P(O,630,890,1.04,1),P(A,1390,900,1.04,-1)],(1010,560,1.12)),
 school=('schoolday',[],(900,480,1.06)),
 front=('classA',[P(O,630,890,1.04,1),P(A,1390,900,1.04,-1)],(900,540,1.1)),
 desks=('classB',full,(870,560,1.14)),
 fdesks=('classB',[p for p in full if p['n']!=A],(870,560,1.14)),
 **{'break':('classC',[P('Yuki',660,890,1.02,1),P(A,1380,900,1.04,-1)],(1000,570,1.16))},
 fall=('classC',[P('Yuki',660,890,1.02,1,'rest','wow'),P(A,1380,900,1.04,-1,'rest','wow')],(1010,640,1.35)),
 break2=('classC',[P('Yuki',660,890,1.02,1),P(A,1290,900,1.04,-1)],(960,640,1.17)),
 corridor=('corr',[P('Emma',560,890,1.04,1,'hold','serious'),P('Rosa',1130,890,1.02,-1)],(880,560,1.16)),
 corridor2=('corr',[P('Rosa',1130,890,1.02,1,'shy','nervous'),P(A,1440,895,1.02,-1,'rest','wow')],(1230,540,1.22)),
 street=('schoolday',[P(O,1090,935,1.04,1),P(A,1540,935,1.02,-1)],(1000,600,1.1)),
 final=('classC',[P(O,500,895,1.04,1,'shy','sad'),P('Emma',860,890,1.04,1,'hold','serious'),P(A,1190,895,1.04,-1,'rest','nervous'),P('Rosa',1480,890,1.02,-1,'shy','nervous')],(990,560,1.1)),
 after=('classC',[P('Emma',470,890,1.02,1),P('Rosa',760,890,1.0,1),P(A,1060,895,1.04,1),P(O,1430,900,1.04,1,'rest','sad')],(1000,560,1.1)),
 gift=('classC',[P('Emma',470,890,1.02,1),P('Rosa',700,890,1.0,1,mood='laugh'),P(A,990,895,1.04,1),P(O,1290,900,1.04,-1,'open','laugh')],(1040,530,1.2)),
 taxi=('schoolnight',[],(960,580,1.08)),
 end=('schoolend',[P('Emma',330,950,1,1,'open'),P('Yuki',620,950,1,1,'wave','laugh'),P(A,960,985,1.12,0,'wave','laugh'),P(O,1310,950,1,-1,'open','laugh'),P('Rosa',1600,950,1,-1,'wave')],None))
B.SH=SH
SIT=tt('Armin sits down')
# story clock (minutes after four)
KP=[(tt('It is Monday'),0),(tt('Everyone laughs. Armin'),24),(tt('It is four thirty'),30),(tt('Hello. I'),40),(tt('at five o'),45),(tt('Quick, Armin'),49),(tt('It is four fifty.') ,50),(tt("I'm a tired man"),58),(tt('fifty-nine'),59),(tt("Five o'clock"),60),(tt('The class is open'),66),(tt('It is evening'),82)]
def clock(t):
    m=0
    for a,v in KP:
        if t>=a: m=v
    for (a,v),(b,w) in zip(KP,KP[1:]):
        if a<=t<b: m=min(w-1 if w>v else v,v+int((w-v)*(t-a)/(b-a)))
    return m
def wallclock(c,t,x=458,y=205,r=50):
    m=clock(t);ell(c,x+3,y+6,r+4,r+4,'#1c2340',.15);ell(c,x,y,r+4,r+4,'#1d2b45');ell(c,x,y,r-3,r-3,'#fffdf7')
    for i in range(12): an=i*PI/6;line(c,[(x+math.cos(an)*(r-11),y+math.sin(an)*(r-11)),(x+math.cos(an)*(r-8),y+math.sin(an)*(r-8))],'#1d2b45',3)
    a=m/60*2*PI-PI/2;h=(4+m/60)/12*2*PI-PI/2;line(c,[(x,y),(x+math.cos(h)*22,y+math.sin(h)*22)],'#1d2b45',6);line(c,[(x,y),(x+math.cos(a)*34,y+math.sin(a)*34)],'#1d2b45',4);ell(c,x,y,4,4,'#d6293a')
HA,HB=tt('at five o','0'=='1','t1')-.8,tt("Five o'clock")+3
def hud(c,t):
    if not HA<t<HB: return
    m=clock(t);h='4:%02d'%m if m<60 else '5:00';hot=m>=55;p=1+(.05*math.sin(t*9) if hot else 0)
    c.save();c.translate(170,72);c.scale(p,p);rr(c,-142,-44,284,88,44,'#d6293a' if hot else '#1d2b45',.95);ell(c,-98,0,27,27,'#ffffff');line(c,[(-98,-15),(-98,0),(-87,7)],'#1d2b45',5);T(c,h,26,20,56,'#ffffff');c.restore()
    rr(c,52,122,236,46,23,'#fffdf7',.92);T(c,'Emma: 5:00',170,155,30,'#d6293a' if hot else '#1d2b45')
# ---- portraits of people with jobs ----
PBG={'Doctor':'#cfe6f2','DoctorM':'#cfe6f2','Doctor0':'#cfe6f2','Nurse':'#d3f0e6','NurseF':'#d3f0e6','Hanna':'#d3f0e6','Pilot':'#d5dcf5','PilotM':'#d5dcf5','Pilot0':'#d5dcf5','Farmer':'#f6e6b4','FarmerF':'#f6e6b4','Liam':'#f6e6b4','Foot':'#d6f0c9','Foot0':'#d6f0c9','Taxi':'#ffe9a3','Emma':'#e4dcf2','Leila':'#f7d9d2','LeilaQ':'#f7d9d2','Armin':'#ffe9c2'}
def portrait(c,n,x,y,w,h,t=0,mood='happy',talk=0,zoom=1,frame=True,pose='rest'):
    if frame: rr(c,x-10,y+4,w+20,h+20,34,'#1c2340',.16);rr(c,x-10,y-10,w+20,h+20,34,'#ffffff')
    c.save();rr(c,x,y,w,h,26);c.clip();b=PBG.get(n,'#e3e8ee');bg.grad(c,x,y,w,h,b,shade(b,.9));ell(c,x+w*.5,y+h*.46,w*.44,w*.44,'#ffffff',.35)
    cx=x+w/2
    if n.startswith(('Doctor','Nurse')): rr(c,x+w*.8,y+h*.1,w*.05,w*.15,3,'#d6293a',.75);rr(c,x+w*.75,y+h*.1+w*.05,w*.15,w*.05,3,'#d6293a',.75)
    if n.startswith('Pilot'): bg.cloud(c,x+w*.16,y+h*.2,w/520);c.save();c.translate(x+w*.84,y+h*.17);c.rotate(-.2);bg.plane(c,0,0,w/1100);c.restore()
    if n.startswith('Farmer'): ell(c,x+w*.14,y+h*.15,w*.08,w*.08,'#ffc93c');rr(c,x,y+h*.72,w,h*.3,0,'#9cc46c');[line(c,[(x+w*q/9,y+h*.74),(x+w*(q*1.3-1.3)/9,y+h)],'#7fae52',w/60) for q in range(10)]
    if n.startswith('Foot'): rr(c,x,y+h*.72,w,h*.3,0,'#5faf5c');line(c,[(x+w*.04,y+h*.72),(x+w*.04,y+h*.4),(x+w*.3,y+h*.4)],'#ffffff',w/50)
    if n in('Taxi',): rr(c,x,y+h*.62,w,h*.4,0,'#f7c62f');[rr(c,x+i*w/10,y+h*.66+(i%2)*w/20,w/10,w/20,0,'#23262f') for i in range(10)]
    if n=='Emma': bg.shelf(c,x+w*.02,y+h*.3,w*.3,seed=5);bg.shelf(c,x+w*.72,y+h*.3,w*.26,seed=6)
    if n in('Leila','Armin'): rr(c,x+w*.05,y+h*.07,w*.9,h*.46,10,'#b98a5c');rr(c,x+w*.08,y+h*.1,w*.84,h*.4,6,'#2f6b5d');T(c,'A B C',x+w*.2,y+h*.22,w*.075,'#e9f3ea');T(c,'1 2 3',x+w*.82,y+h*.22,w*.075,'#ffe08a')
    s=w/300*.98*zoom;person(c,n,cx,y+h*.40+498*s*K[n][6],s,face=0,pose=pose,mood=mood,talk=talk,t=t,legs=False)
    if n.startswith('Foot') and n!='Foot0': ball(c,x+w*.83,y+h*.86,w*.11)
    if n=='Emma': c.save();c.translate(cx,y+h*.9);rr(c,-w*.24,-w*.16,w*.48,w*.3,8,'#3a4152');rr(c,-w*.21,-w*.13,w*.42,w*.24,5,'#9fd3de');c.restore()
    c.restore()
def ball(c,x,y,r):
    ell(c,x,y,r,r,'#ffffff');c.new_path();c.arc(x,y,r,0,2*PI);col(c,'#1d2b45');c.set_line_width(r*.07);c.stroke()
    poly(c,[(x+math.sin(a*2*PI/5)*r*.38,y-math.cos(a*2*PI/5)*r*.38) for a in range(5)],'#1d2b45')
    for a in range(5): an=a*2*PI/5;line(c,[(x+math.sin(an)*r*.38,y-math.cos(an)*r*.38),(x+math.sin(an)*r*.8,y-math.cos(an)*r*.8)],'#1d2b45',r*.08)
# ---- props ----
def duffel(c,x,y,s=1,rot=0,open_=False):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.new_path();c.move_to(-70,-120);c.curve_to(-60,-205,60,-205,70,-120);col(c,'#5a3b28');c.set_line_width(13);c.stroke()
    rr(c,-150,-130,300,130,46,'#8a5a3c');rr(c,-150,-130,300,30,15,'#a8734c');line(c,[(-120,-114),(120,-114)],'#f2d28a',5)
    for q in(-80,80): rr(c,q-9,-130,18,130,3,'#5a3b28')
    rr(c,-34,-78,68,46,8,'#754a30')
    if open_: ell(c,0,-120,120,22,'#3a241a')
    c.restore()
def coat(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    for sg in(-1,1): line(c,[(sg*95,-150),(sg*185,60)],'#dfe6ec',66);line(c,[(sg*95,-150),(sg*183,56)],'#fbfcfd',56)
    poly(c,[(-110,-185),(110,-185),(135,210),(-135,210)],'#fbfcfd');poly(c,[(-46,-190),(46,-190),(0,-40)],'#cfdbe4')
    for sg in(-1,1): poly(c,[(sg*46,-192),(sg*84,-150),(sg*4,-30)],'#eaf0f4');line(c,[(sg*46,-190),(sg*4,-34)],'#b9c6d1',4)
    line(c,[(0,-36),(0,208)],'#b9c6d1',4)
    for q in range(3): ell(c,16,10+q*62,7,7,'#9fb0bd')
    for sg in(-1,1): rr(c,sg*72-36,96,72,64,6,'#eaf0f4');line(c,[(sg*72-36,96),(sg*72+36,96)],'#b9c6d1',4)
    rr(c,38,-70,60,14,3,'#d6293a');c.restore()
def pilothat(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.new_path();c.move_to(-120,0);c.curve_to(-170,-95,-60,-112,0,-122);c.curve_to(60,-112,170,-95,120,0);c.close_path();col(c,'#22304f');c.fill();rr(c,-116,-22,232,42,10,'#151d31');line(c,[(-112,-4),(112,-4)],'#f2c230',7)
    c.new_path();c.move_to(-104,18);c.curve_to(-60,56,60,56,104,18);c.close_path();col(c,'#0f1422');c.fill();ell(c,0,-58,19,19,'#f2c230');line(c,[(-48,-58),(48,-58)],'#f2c230',8);c.restore()
def fshirt(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);poly(c,[(-60,-150),(60,-150),(170,-80),(130,0),(98,-28),(98,160),(-98,160),(-98,-28),(-130,0),(-170,-80)],'#1f8a5b')
    line(c,[(-160,-72),(-126,-8)],'#ffffff',9);line(c,[(160,-72),(126,-8)],'#ffffff',9);line(c,[(-54,-150),(0,-108),(54,-150)],'#ffffff',12);T(c,'9',0,110,190,'#ffffff');c.restore()
def gbook(c,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-36,-46,72,92,7,'#2f8f5b');rr(c,-36,-46,14,92,5,'#226b43');rr(c,-12,-26,36,20,3,'#ffffff',.9);c.restore()
def wood(c,h='#c99b6d'):
    c.set_source_rgb(*rgb(h));c.paint()
    for i in range(12): rr(c,0,i*92,1920,3,0,shade(h,.9),.8)
def label(c,s,x,y,z=64,g=1,fc='#d9541e'):
    if g<=0: return
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=c.text_extents(s)[4]+70;c.save();c.translate(x,y);c.scale(g,g);rr(c,-w/2,-z*.85+6,w,z*1.5,z*.4,'#1c2340',.18);rr(c,-w/2,-z*.85,w,z*1.5,z*.4,'#fffdf7');T(c,s,0,z*.25,z,fc);c.restore()
def panel(c,x,y,w,h,f='#fffdf7'): rr(c,x,y+10,w,h,44,'#1c2340',.16);rr(c,x,y,w,h,44,f)
def rich(c,s,x,y,z,al=1,center=True):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);sp=z*.28;ws=s.split();wd=[c.text_extents(w)[4] for w in ws];xx=x-((sum(wd)+sp*(len(ws)-1))/2 if center else 0)
    for w,d in zip(ws,wd): T(c,w,xx,y,z,B.color(w),'l',al);xx+=d+sp
def head(c,s,cl='#1d2b45'): rr(c,410,44,1100,104,52,cl);T(c,s,960,116,56,'#ffd84d')
def tag(c,s,x,y,bgc,fc='#ffffff',w=420): rr(c,x-w/2,y-52,w,76,38,bgc);T(c,s,x,y+3,42,fc)
def bar(c,x,y,w,u): rr(c,x,y,w,30,15,'#d8e6e4');rr(c,x,y,max(30,w*(1-u)),30,15,'#2f9e63')
CARD={'card1':('Doctor','She','doctor'),'card2':('Nurse','He','nurse'),'card3':('Pilot','She','pilot'),'card4':('Farmer','He','farmer')}
def jobcard(c,b,t,la,g0=True):
    n,p,j=CARD[b];bg.grad(c,0,0,1920,1080,'#2f6b5d','#24564b');rr(c,0,1040,1920,40,0,'#b98a5c');rr(c,0,0,1920,30,0,'#b98a5c')
    g=back(la/.35);c.save();c.translate(620,480);c.rotate(-.02);c.scale(max(.01,g),max(.01,g));portrait(c,n,-290,-400,580,740,t);rr(c,-60,-436,120,44,6,'#ffd84d',.85);c.restore()
    T(c,p,1330,330,190,'#7fe0cf');T(c,'is a',1330,480,110,'#ffffff');T(c,j,1330,670,170 if len(j)<7 else 160,'#ffb488')
def pausebar(c,la):
    rr(c,690,34,540,92,46,'#d6293a');rr(c,735,56,14,48,4,'#ffffff');rr(c,760,56,14,48,4,'#ffffff');T(c,'ONE MINUTE!',985,98,50,'#ffffff')
def book(c,r,t):
    wood(c);q=[S[i] for i in r['seg']];t1=tt("Today's lesson is in the book")-.3;u=ease((t-t1)/.5);tl=tt('And there is a name',0,'t1')-2.4
    if u<.5:
        g=1-u*.6;c.save();c.translate(960,480);c.scale(max(.05,g),1);gbook(c,0,0,8.2);T(c,'LESSONS',40,-130,52,'#1d2b45');c.restore()
    else:
        rr(c,330,70,1260,840,26,'#1c2340',.22);rr(c,330,56,1260,840,26,'#2f8f5b')
        for x in(352,966): rr(c,x,76,602,800,10,'#fffaf0');[line(c,[(x+30,210+k*84),(x+572,210+k*84)],'#cfdfe8',3) for k in range(8)]
        rr(c,948,76,24,800,0,'#1c2340',.10)
        T(c,'Lesson 2: Jobs',653,180,58,'#d9541e')
        for k,s in enumerate(['She is a doctor.','He is a nurse.','She is a pilot.','He is a farmer.']): g=ease((t-t1-.5-k*.35)/.3);rich(c,s,400,276+k*96,52,g,False)
        T(c,'Room 4',1267,180,58,'#1d2b45')
        g=ease((t-tl)/.4)
        T(c,'Teacher:',1267,330,58,'#1d2b45',a=g);nm=tt('And there is a name',0,'t1')-.8
        k=back((t-nm+.1)/.4)
        if k>0: c.save();c.translate(1267,480);c.scale(k,k);ell(c,0,-14,230,86,'#ffe08a',.8);T(c,'Leila',0,26,120,'#d6293a');c.restore()
def paper(c,r,t):
    wood(c,'#8fb8c9');rr(c,430,50,1060,860,14,'#1c2340',.2);rr(c,430,40,1060,860,14,'#fffdf7');rr(c,430,40,1060,130,14,'#34405c');T(c,'CITY OFFICE',960,128,64,'#ffffff')
    T(c,'City Language School',960,270,56,'#1d2b45');T(c,'Room 4',960,370,56,'#1d2b45');T(c,'Teacher:',560,540,64,'#1d2b45','l');line(c,[(880,556),(1390,556)],'#8a93a8',5)
    s=S[r['seg'][0]];u=max(0,min(1,(t-s['t1']+1.1)/1.1));c.save();c.rectangle(880,440,520*u,150);c.clip();T(c,'Armin',910,540,104,'#2a4fb0','l');c.restore()
    px,py=900+400*u,520+18*math.sin(u*30);c.save();c.translate(px,py);c.rotate(-.65);rr(c,-10,-300,26,270,8,'#d6293a');poly(c,[(-10,-32),(16,-32),(3,4)],'#2a2230');c.restore() if u<1 else c.restore()
    g=(t-tt('The class is open')+.1)/.25
    if g>0: z=1+1.2*(1-ease(g));c.save();c.translate(1130,745);c.rotate(-.12);c.scale(z,z);rr(c,-230,-80,460,150,24,'#2f9e63');rr(c,-216,-66,432,122,18,'#fffdf7');T(c,'OPEN',0,32,104,'#2f9e63');c.restore()
def phone(c,r,t):
    s=S[r['seg'][0]];bg.grad(c,0,0,1920,1080,'#28395e','#182440');on=t>s['t0']+1.7;sh=0 if on else math.sin(t*60)*9*(math.sin(t*5)>-.2)
    for q in range(3):
        rad=330+((t*220+q*130)%390)
        if not on: c.new_path();c.arc(700,470,rad,0,2*PI);col(c,'#ffffff',.25*(1-(rad-330)/390));c.set_line_width(8);c.stroke()
    c.save();c.translate(700+sh,470);c.rotate(.04 if on else .04+sh*.004);rr(c,-215,-400,430,810,56,'#0d1322');rr(c,-192,-376,384,762,38,'#dff1f5');rr(c,-50,-366,100,20,10,'#0d1322')
    ell(c,0,-170,96,96,'#ffffff');rr(c,-20,-230,40,120,6,'#d6293a');rr(c,-60,-190,120,40,6,'#d6293a');T(c,'Hospital',0,0,72,'#1d2b45');ell(c,-90,240,58,58,'#2f9e63');ell(c,90,240,58,58,'#d6293a')
    for x,a in((-90,-.6),(90,2.2)): c.save();c.translate(x,240);c.rotate(a);c.new_path();c.arc(0,16,30,PI*1.15,PI*1.85);col(c,'#ffffff');c.set_line_width(15);c.set_line_cap(1);c.stroke();c.restore()
    c.restore()
    g=back((t-s['t0']-1.7)/.4)
    if g>0: c.save();c.translate(1330,440);c.scale(g,g);portrait(c,'NurseF',-230,-300,460,560,t,'happy');c.restore();label(c,'nurse',1330,770,60,g)
def photo(c,r,t):
    la=t-r['a'];wood(c,'#7d6a5c');z=.94+.03*la/8;c.save();c.translate(960,440);c.rotate(-.025);c.scale(z,z);rr(c,-560,-385,1120,800,10,'#1c2340',.3);rr(c,-560,-400,1120,800,10,'#ffffff')
    c.save();c.rectangle(-520,-360,1040,660);c.clip();bg.grad(c,-520,-360,1040,660,'#eef0e2','#e3dcc6');rr(c,-420,-330,840,330,10,'#b98a5c');rr(c,-404,-314,808,298,6,'#2f6b5d');T(c,'Room 4',0,-220,64,'#ffe08a')
    person(c,'Leila',-170,560,1.35,face=1,pose='rest',mood='laugh',t=t,legs=False);person(c,O,190,590,1.3,face=-1,pose='rest',mood='happy',t=t+2,legs=False);c.restore()
    T(c,'Leila + Omar',0,368,52,'#5d4a3c');c.restore()
    g=back((t-tt("She's my wife")-.5)/.35);label(c,'my wife',430,610,58,g)
    g=back((t-tt("real teacher.",0)-.3)/.35);label(c,'the teacher',470,250,58,g)
def hosp(c,r,t):
    c.save();src=B.getbg('hospital');la=t-r['a'];z=1.06+.012*la;s_=cairo.ImageSurface.create_for_data(memoryview(src.copy().data).cast('B'),cairo.FORMAT_RGB24,2880,1620,2880*4);c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
    c.save();c.scale(1/1.5,1/1.5);c.set_source_surface(s_);c.paint();c.restore()
    person(c,'Nurse',1420,900,1.06,face=-1,pose='rest',mood='happy',t=t)
    rr(c,420,330,40,520,12,'#8d98aa');rr(c,430,350,150,260,30,'#c7d2da');rr(c,1190,560,30,300,12,'#8d98aa');rr(c,440,690,770,90,20,'#eef3f6');rr(c,460,780,18,110,4,'#8d98aa');rr(c,1170,780,18,110,4,'#8d98aa')
    c.save();c.translate(600,590);c.rotate(-.16);rr(c,-120,-170,230,260,60,'#ffffff');c.restore()
    person(c,'LeilaH',650,850,1.0,face=1,pose='desk',mood='sad' if t<tt('Every day she')+.2 else 'nervous',talk=0,t=t,legs=False,tired=2)
    c.new_path();c.move_to(540,640);c.curve_to(760,600,1000,650,1215,640);c.line_to(1215,790);c.line_to(520,790);c.close_path();col(c,'#7fb4cf');c.fill();line(c,[(540,646),(760,622),(1000,652),(1212,648)],'#ffffff',22)
    g=back((t-tt('Every day she')-.3)/.4)
    if g>0:
        for x,y,q in((775,330,13),(815,290,20)): ell(c,x,y,q*g,q*g,'#ffffff')
        c.save();c.translate(1050,210);c.scale(g,g);rr(c,-235,-125,470,250,90,'#ffffff');c.rectangle(-215,-110,430,200);c.clip()
        for i,k in enumerate(('Liam','Yuki','Hanna')): person(c,k,-130+i*130,330,.62,t=t,legs=False)
        c.restore()
    c.restore()
def lost(c,r,t):
    wood(c,'#f0c95a')
    for i in range(33): 
        for j in range(2):
            if (i+j)%2: rr(c,i*60,14+j*30,60,30,0,'#23262f')
    for k,(sb,n,w) in enumerate((("She's a doctor. This",'Doctor0','her coat'),("He's a pilot. This",'Pilot0','his hat'),("He's a football",'Foot0','his shirt'))):
        a=tt(sb);z=tt(sb,0,'t1');g=back((t-a+.15)/.35);x=60+k*610
        if g<=0: continue
        c.save();c.translate(x+290,545);c.scale(g,g);panel(c,-290,-360,580,700);portrait(c,n,-262,-332,524,400,t,'happy',frame=False,zoom=.62);rich(c,["She's a doctor.","He's a pilot.","He's a player."][k] if k<2 else 'football player',0,124,48)
        q=back((t-a-(z-a)*.55)/.35)
        if q>0:
            c.save();c.translate(-130,236);c.scale(q,q);[lambda:coat(c,0,0,.42),lambda:pilothat(c,0,16,.8),lambda:fshirt(c,0,0,.5)][k]();c.restore();T(c,w,110,250,50,'#1d2b45',a=min(1,q))
        c.restore()
def things(c,b,r,t):
    wood(c,'#c9a077');lv=('coat','hat','shirt').index(b);duffel(c,960,1000,1.5,open_=True)
    X=((360,440),(960,430),(1560,440))
    for i in range(lv+1):
        a=r['a'] if i==lv else -9;g=back((t-a-.1)/.35);x,y=X[i];hot=i==lv
        if g>0: c.save();c.translate(x,y);z=g*(1.0 if hot else .82);c.scale(z,z);ell(c,0,0,290,290,'#fff3cf',.75 if hot else .3);[lambda:coat(c,0,0,1.15,-.06),lambda:pilothat(c,0,30,1.6,.05),lambda:fshirt(c,0,0,1.25,.05)][i]();c.restore()
        label(c,['white coat',"pilot's hat",'football shirt'][i],x,745 if 0 else 135,54 if hot else 42,g)
def flags(c,r,t):
    la=t-r['a'];wood(c,'#3d4560');rr(c,120,60,1680,860,80,'#262c40');rr(c,160,100,1600,780,60,'#4c556f')
    a=tt('And in the bag are');l=ease((t-a+.5)/.6);x,y=960,820
    if l>0:
        for k,sg in(('it',-1),('br',1)):
            c.save();c.translate(x+sg*110,y-190);c.rotate(sg*(.32)+math.sin(t*2+sg)*.02);c.translate(0,-330*l);line(c,[(0,-120),(0,330)],'#d9c9a0',14);B.dflag(c,k,0 if sg>0 else -300,-120,300);c.restore()
    c.save();c.translate(x,y);rr(c,-360,-250,720,270,70,'#1f8a5b');rr(c,-360,-250,720,50,25,'#176b46' if l<=0 else '#0f3d29');rr(c,-360,-140,720,34,0,'#ffffff',.9);ball(c,0,-122,70)
    c.new_path();c.arc(0,-240,150,PI*1.12,PI*1.88);col(c,'#176b46');c.set_line_width(24);c.stroke();c.restore()
    if l<=0: T(c,'?',960,420,300,'#ffd84d')
INS=dict(coat=lambda c,r,t:things(c,'coat',r,t),hat=lambda c,r,t:things(c,'hat',r,t),shirt=lambda c,r,t:things(c,'shirt',r,t),book=book,paper=paper,phone=phone,photo=photo,hospital=hosp,lost=lost,flags=flags)
for k_ in CARD: INS[k_]=(lambda k:lambda c,r,t:jobcard(c,k,t,t-r['a']))(k_)
# ---- the five question test ----
Q={'quiz1':("What's her job?  She's a ___.",['nurse','doctor','pilot'],1,'Doctor'),'quiz2':('___ is a nurse.',['She','You','He'],2,'Nurse'),'quiz3':('___ she a farmer?',['Is','Are','Am'],0,'FarmerF'),'quiz4':('Is Omar a pilot?  No, he ___.',['is',"aren't","isn't"],2,'Taxi'),'quiz5':('Who is Leila?',['a nurse','the real teacher','an office worker'],1,'LeilaQ')}
def quiz(c,b,r,t):
    q,op,an,pn=Q[b];a,z=S[r['seg'][0]],S[r['seg'][-1]];bg.plain(c,'#ffe3a8','#fff6df');dn=t>=z['t0']-.05
    rr(c,140,56,1640,190,44,'#1d2b45');tag(c,'TEST  %s / 5'%b[-1],330,136,'#ffd84d','#1d2b45',300);T(c,q,1130,172,74 if len(q)<22 else 62,'#ffffff')
    portrait(c,pn,190,330,480,560,t,'laugh' if dn else 'happy')
    for i,o in enumerate(op):
        g=back((t-r['a']-.5-i*.2)/.35)
        if g<=0: continue
        c.save();c.translate(1250,390+i*190);w=1.05 if dn and i==an else 1;c.scale(g*w,g*w);cl='#ffffff' if not dn else ('#2f9e63' if i==an else '#efe6d2')
        rr(c,-430,-68,860,156,40,'#1c2340',.13);rr(c,-430,-78,860,156,40,cl);tc='#1d2b45' if not dn else ('#ffffff' if i==an else '#b0a898');ell(c,-350,0,42,42,'#ffd84d' if not dn or i==an else '#e2d8c2');T(c,'ABC'[i],-350,17,48,'#1d2b45' if not dn or i==an else '#b0a898');T(c,o,40,26,76,tc);c.restore()
    if not dn:
        t1=S[r['seg'][-2]]['t1'];u=(t-t1)/(z['t0']-t1-.05)
        if u>0: bar(c,820,945,860,u);T(c,str(max(1,math.ceil((1-u)*4))),1740,985,72,'#e0483c')
    else: rich(c,z['text'],1250,985,70)
SPL=(tt('Who is the real teacher?','0'=='1','t1')+.8,tt('It is Monday')-.4)
def splash(c,t):
    a,b=SPL
    if not a<t<b: return
    u=ease((t-a)/.3);v=ease((t-(b-.3))/.3);x0=W*v;x1=W*u;c.save();c.rectangle(x0,0,max(1,x1-x0),H);c.clip();rr(c,0,0,W,H,0,'#6b4aa0');ell(c,1500,620,470,470,'#7d5bb5')
    for i,(n,x,y) in enumerate((('Doctor',1190,170),('PilotM',1530,170),('Taxi',1190,570),('Farmer',1530,570))): portrait(c,n,x,y,290,340,t)
    rr(c,120,150,640,88,44,'#ffd84d');T(c,'LESSON 2 OF 40  |  A1',440,210,46,'#1d2b45');T(c,"Armin's A1 English Course",120,1000,44,'#ffffff','l');T(c,'The Real',120,430,150,'#ffffff','l');T(c,'Teacher',120,600,150,'#ffffff','l');T(c,'Jobs',120,760,76,'#ffb488','l');T(c,'He is / She is / Is he?',120,860,62,'#7fe0cf','l');c.restore()
LES=('teach1','teach1a','teach1b','teach2','teach2b','sum1','sum2','say0','say1','say2','say3','say4','say5','talk0','talk1','talk2','talk3','talk4','score','bigtest')
SAY={'say1':"What's your job?",'say2':"She's a doctor.",'say3':"He's a taxi driver.",'say4':'Is he a teacher?','say5':"No, he isn't."}
SAYP={'say2':'Doctor','say3':'Taxi','say4':'Taxi','say5':'Taxi'}
SUM=(('Doctor.','Doctor','doctor'),('Nurse.','Nurse','nurse'),('Teacher.','Leila','teacher'),('Pilot.','Pilot','pilot'),('Farmer.','Farmer','farmer'),('Taxi driver.','Taxi','taxi driver'),('Office worker.','Emma','office worker'),('Football player.','Foot','football player'))
def tile(c,s,x,y,w,cl,z=96): rr(c,x-w/2,y-95,w,150,30,cl);T(c,s,x,y+8,z,'#ffffff')
def lesson(c,b,r,t,talk,spk):
    q=[S[i] for i in r['seg']];i=max([k for k,s in enumerate(q) if s['t0']-.15<=t] or [0]);s=q[i];la=t-r['a'];on=t<=s['t1']+.05
    nxt=next((z['t0'] for z in S if z['t0']>s['t0']+.01),TOT);u=min(1,max(0,(t-s['t1'])/max(.1,nxt-s['t1']-.3)))
    if b!='teach1': bg.plain(c,'#cfe8ec' if b[:3]!='tea' else '#e6dcf4','#fdf6e3')
    ar=lambda x=430,pose='open',mood='happy',f=1,z=1.15:person(c,A,x,1010,z,face=f,pose=pose,mood=mood,talk=talk if spk==A and talk>.1 else 0,t=t)
    if b=='teach1':
        jobcard(c,'card4',r['a'],9);rr(c,0,0,1920,1080,0,'#e6dcf4',.88*ease(la/.4));pausebar(c,la);g=ease(la/.45);ar(-300+1260*g,'up' if t<tt('One minute, please')+1 else 'open','happy',0,1.3)
    elif b=='teach1a':
        pausebar(c,la);sh=t>=tt('One woman')-.25
        for k,(n,p,w,x) in enumerate((('Nurse','He','nurse',150),('Pilot','She','pilot',1030))):
            if k and not sh: continue
            g=back((t-(r['a'] if not k else tt('One woman')-.25))/.35);c.save();c.translate(x+370,520);c.scale(g,g);panel(c,-370,-350,740,740);portrait(c,n,-340,-320,330,440,t);T(c,'1 man' if not k else '1 woman',-175,215,56,'#5d6b78');T(c,p,170,-130,150,'#0a8577');rich(c,'is a',170,0,72);T(c,w,170,110,92,'#d9541e')
            T(c,p+"'s",170,280,110,'#0a8577');T(c,p+' is =',170,185,44,'#5d6b78');c.restore()
    elif b=='teach1b':
        pausebar(c,la)
        for k,(n,p,x) in enumerate((('DoctorM','He',330),('Doctor','She',1130))):
            portrait(c,n,x,180,460,460,t,zoom=.86);g=back((t-tt(p+' is a doctor. ' if 0 else ('He is a doctor. She' if not k else 'He is a doctor. She'))-(0 if not k else 1.9))/.35)
            if g>0: c.save();c.translate(x+230,760);c.scale(g,g);rich(c,p+' is a doctor.',0,20,72);c.restore()
        T(c,'=',960,460,170,'#1d2b45');T(c,'doctor  =  doctor',960,915,66,'#d9541e')
    elif b in('teach2','teach2b'):
        pausebar(c,la);portrait(c,'PilotM',120,210,440,560,t);panel(c,640,210,1180,560);y=500
        ta,tb=S[[k for k,z in enumerate(S) if z['shot']=='teach2'][-2]],S[[k for k,z in enumerate(S) if z['shot']=='teach2'][-1]]
        if b=='teach2':
            mv=ease((t-ta['t1']-.25)/.8);T(c,'A sentence' if mv<.5 else 'A question',1230,300,50,'#7c869c')
            if t>ta['t0']-.3:
                hop=120*math.sin(PI*mv);X0,X1=820,1090
                for wd,xa,xb,sg,w,cl in(('He',X0,X1,-1,240,'#1d2b45'),('is',X1,X0,1,240,'#0a8577')):
                    tile(c,(wd if mv<.5 else {'He':'he','is':'Is'}[wd]),xa*(1-mv)+xb*mv,y+sg*hop,w,cl)
                rr(c,1230,y-95,540,150,30,'#f3e3d3');T(c,'a pilot'+('?' if mv>.5 else '.'),1500,y+6,96,'#d9541e')
                if mv>=1: T(c,'Is comes first!',1230,700,60,'#0a8577')
        else:
            T(c,'Is he a pilot?',1230,330,76,'#1d2b45')
            for k,(s_,cl,x) in enumerate((('Yes, he is.','#2f9e63',1230),("No, he isn't.",'#d6293a',1230))):
                g=back((t-q[0]['t0']-k*1.75+.1)/.35)
                if g>0: c.save();c.translate(x,470+k*180);c.scale(g,g);rr(c,-400,-85,800,150,40,cl);T(c,s_,0,18,90,'#ffffff');c.restore()
    elif b=='sum1':
        head(c,'Today you learned')
        if i==0: g=back(la/.4);c.save();c.translate(960,560);c.scale(max(.01,g),max(.01,g));T(c,'8 jobs',0,60,230,'#d9541e');c.restore()
        for k,(sb,n,w) in enumerate(SUM):
            a=tt(sb) if k!=1 else [z for z in S if z['text']=='Nurse.'][0]['t0']
            a=[z for z in S if z['text']==sb][0]['t0'];g=back((t-a+.1)/.3);x=275+(k%4)*457;y=370+(k//4)*425
            if g>0:
                now=a-.1<t<a+1.5;zz=g*(1.06 if now else 1);c.save();c.translate(x,y);c.scale(zz,zz);panel(c,-210,-195,420,400);portrait(c,n,-180,-170,360,270,t,frame=False,zoom=.72);T(c,w,0,168,56 if len(w)<9 else 44,'#d9541e');c.restore()
    elif b=='sum2':
        head(c,'Today you learned')
        for k,(n,a,z) in enumerate((('DoctorM','He is',"He's"),('Pilot','She is',"She's"))):
            if k>i: continue
            sg=q[k];half=sg['t0']+(sg['t1']-sg['t0'])*.55;x=520+k*880;g=back((t-sg['t0']+.1)/.3);c.save();c.translate(x,560);c.scale(max(.01,g),max(.01,g));panel(c,-390,-360,780,720);portrait(c,n,-350,-320,310,400,t);rich(c,a,165,-150,92);T(c,['a doctor','a pilot'][k],165,-40,64,'#d9541e')
            g2=back((t-half)/.3)
            if g2>0: T(c,'=',-190,260,110,'#1d2b45',a=min(1,g2));c.save();c.translate(130,230);c.scale(g2,g2);rich(c,z+[' a doctor',' a pilot'][k],0,20,66);c.restore()
            c.restore()
    elif b in('say0','talk0'):
        ar(520,'open','laugh');g=back(la/.4);c.save();c.translate(1230,480);c.scale(max(.01,g),max(.01,g));panel(c,-480,-230,960,460);T(c,'Now you speak!' if b=='say0' else 'Now answer me!',0,-20,104,'#d9541e');T(c,'Listen and repeat.' if b=='say0' else 'Say it out loud.',0,120,64,'#1d2b45');c.restore()
    elif b in SAY:
        ar(330,'open' if on else 'rest');head(c,'Listen and repeat   %s / 5'%b[-1]);pp=SAYP.get(b);x=1260 if not pp else 1090;panel(c,620,290,1200,480)
        if pp: portrait(c,pp,1470,330,310,400,t)
        rich(c,SAY[b],x+(-20 if pp else 0),540,86 if not pp else 72)
        if on: tag(c,'LISTEN',x-20,390,'#1d2b45')
        else: tag(c,'YOUR TURN!',x-20,390,'#d9541e');bar(c,x-370,670,700,u)
    elif b[:4]=='talk':
        ar(330,('wave' if b=='talk1' and t<s['t0']+1.2 else 'open') if on else 'rest','laugh' if b=='talk4' else 'happy');head(c,'Talk to Armin')
        qx={'talk1':"What's your job?",'talk2':'Is she a nurse?','talk3':"What's his job?",'talk4':"He's a farmer!"}[b];pn={'talk2':'Pilot','talk3':'Farmer','talk4':'Farmer'}.get(b);last=i==len(q)-1
        if b=='talk3' and t<tt("And what's his job",0,'t0') and "And what" not in s['text']: pn='Pilot';qx="She's a pilot."
        x=1220 if not pn else 1050
        panel(c,620,220,1200 if not pn else 860,240);poly(c,[(635,330),(560,380),(635,400)],'#fffdf7');rich(c,qx,x,372,88 if not pn else 80)
        if pn: portrait(c,pn,1520,240,320,420,t)
        if b!='talk4' and last and not on:
            g=back((t-s['t1'])/.35);c.save();c.translate(x,690);c.scale(max(.01,g),max(.01,g));w=1200 if not pn else 860;rr(c,-w/2,-170,w,380,44,'#1d2b45');T(c,'YOU',0,-88,46,'#ffd84d')
            if b=='talk1': T(c,"I'm a / an ______.",0,40,92,'#ffffff')
            elif b=='talk2': T(c,'Yes, she is.',-212,40,62,'#ffffff');T(c,'/',0,40,62,'#ffd84d');T(c,"No, she isn't.",214,40,56,'#ffffff')
            else: T(c,"He's a ______.",0,40,92,'#ffffff')
            c.restore();bar(c,x-350,825,700,u)
    elif b=='bigtest':
        ar(430,'open','laugh' if i==0 else 'happy');g=back(la/.4);c.save();c.translate(1240,500);c.scale(max(.01,g),max(.01,g));panel(c,-500,-330,1000,660);rr(c,-250,-290,500,84,42,'#d6293a');T(c,'BIG TEST',0,-228,58,'#ffffff');T(c,'20 questions',0,-60,118,'#1d2b45');T(c,'Free. No account.',0,40,54,'#0a8577')
        k=min(1,max(0,(t-q[1]['t0']+.1)/.35)) if len(q)>1 else 0
        if k>0: rr(c,-430,110,860,170,40,'#ffd84d',k);T(c,'The link is under the video',0,190,52,'#1d2b45','c',k);y=228+math.sin(t*5)*8;line(c,[(0,y-14),(0,y+22)],'#1d2b45',9);line(c,[(-22,y+4),(0,y+26),(22,y+4)],'#1d2b45',9)
        c.restore()
    elif b=='score':
        ar(420,'open','laugh');g=back(la/.4);c.save();c.translate(1230,520);c.scale(max(.01,g),max(.01,g));panel(c,-500,-270,1000,540);T(c,'Your points',0,-130,66,'#1d2b45');T(c,'? / 5',0,70,190,'#d9541e');T(c,'Write it in the comments!',0,195,58,'#0a8577');c.restore()
# small picture card for a job word in the dialogue
WORDS=(('taxi driver','Taxi'),('office worker','Emma'),('football player','Foot'),('nurse','NurseF'),('farmer','Farmer'),('pilot','PilotM'),('doctor','DoctorM'))
def smallcard(c,cs,b,t):
    if not cs or b not in('break2','street','corridor','final','fdesks','taxi'): return
    x=cs['text'];m=[(x.find(w),w,n) for w,n in WORDS if w in x]
    if not m: return
    L=len(x);m.sort();pos,w,n=[k for k in m][-1] if len(m)==1 or b!='break2' else m[max(k for k in range(len(m)) if k==0 or t>cs['t0']+(cs['t1']-cs['t0'])*(m[k][0]/L)-.1)]
    a=cs['t0']+(cs['t1']-cs['t0'])*(pos/L)*.9;g=back((t-a+.1)/.3)
    if g<=0 or t>cs['t1']+.5: return
    neg=re.search(r"(isn't|not) an? "+w,x);c.save();c.translate(1690,170);c.scale(g,g);rr(c,-190,-132,380,330,30,'#1c2340',.18);rr(c,-190,-140,380,330,30,'#fffdf7');portrait(c,n,-165,-116,330,226,t,frame=False,zoom=.62);T(c,w,0,165,44 if len(w)<9 else 38,'#d9541e');c.restore()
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
            q=B.cam(sh)
            if ':' in sh: return (q[0],min(q[1],545)+(0 if SH[b][0]!='classB' else 0),1.5)
            return q
        cx,cy,z=camof(r['shot']);z*=1+.045*u
        if b=='school': z=1.05+.12*u;cy=470
        if b=='fdesks' and not cu and cs and 'laugh' not in cs['text']:
            f1=ease((t-tt('And this woman')+.1)/.6);f0=ease(la/.5);cx=(870*(1-f0)+400*f0)*(1-f1)+1400*f1;z=1.14+.3*f0;cy=560-40*f0
        if b=='front' and not cu and t>tt('Omar is a very good teacher.')-.3:
            e=ease((t-tt('But look at his')+.2)/1.2);cx=900*(1-e)+680*e;cy=540*(1-e)+400*e;z=1.1+1.05*e
        if j and R[j-1]['shot'].split(':')[0]==b and R[j-1]['scene']==r['scene']:
            q=camof(R[j-1]['shot']);e=ease(la/.55);z=q[2]*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        cv2.warpAffine(B.getbg(bgn),np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]]),(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sf=mk();c=cairo.Context(sf);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);tx=cs['text'] if cs else ''
        if bgn in('classA','classC'): wallclock(c,t);bag(c,1845,880,.95)
        if b=='school':
            for i,(n,f,sp_,x0) in enumerate((('x3',1,60,200),('x12',-1,50,1500))): person(c,n,x0+f*sp_*la,745,.42,face=f,walk=1,t=t)
            g=back((t-tt("But where is Rosa")+.1)/.35)
            if 0<g and t<tt('She isn')+3: c.save();c.translate(1400,300);c.scale(g,g);portrait(c,'Rosa',-130,-160,260,300,t);T(c,'?',210,40,190,'#d6293a');c.restore()
        if b=='break': chair(c,1010,890) if 0 else bg.chair(c,1010,900,1.0);duffel(c,1010,752+0,.72)
        if b=='fall':
            f=min(1,max(0,(la-.35)/.45));bg.chair(c,1010,900,1.0);f=f*f;duffel(c,1010+70*f*0+f*30,752+f*170,.72,f*.12,open_=f>=1)
            if f>=1 and la<1.6: [line(c,[(1040+math.cos(a)*150,860+math.sin(a)*70),(1040+math.cos(a)*190,860+math.sin(a)*95)],'#ffffff',8,1-(la-.8)/.8) for a in(PI,PI*1.2,PI*1.8,0)]
        if b=='break2':
            bg.chair(c,960,790,.85);duffel(c,960,895,.66,.05,open_=True);coat(c,800,850,.33,-.5);pilothat(c,1105,880,.38,.1);fshirt(c,1165,810,.26,.25)
        if b=='street': bg.taxi(c,610,935,t,heads=(),s=1.08)
        if b=='taxi':
            x=420+la*62;bg.taxi(c,x,862,t,True,((60,'Taxi'),(-80,'Emma')),1.05,True)
        for p in cast:
            k=dict(p);nm=k.pop('n');X=k.pop('x');Y=k.pop('y');sc=k.pop('s');sp=spk==nm
            if nm==O: k['tired']=1 if t<tt('Omar is a very good teacher.')-1 else 2
            if b=='front':
                if nm==A and t>SIT-1: continue
                if nm==O and 'pictures' in tx: k['pose']='point'
                if nm==O and 'Excellent' in tx: k['pose']='up';k['mood']='laugh'
                if nm==O and t>SIT: k['face']=0
                if nm==A: k['mood']='nervous'
            if b=='open' and nm==A and t>tt('The teacher? No'): k['mood']='wow'
            if b=='open' and nm==O and t>tt('The teacher? No'): k['mood']='happy'
            if b=='desks':
                if nm=='Yuki' and 'Shh' in tx: k['pose']='shh';k['mood']='serious'
                if nm==A: k['mood']='wow' if t<SIT+4 else 'nervous'
                if 'Everyone laughs' in tx:
                    if nm==A: k['blush']=1;k['mood']='nervous';k['face']=0
                    else: k['mood']='laugh'
                if nm=='Yuki' and t>tt('Very good! A very'): k['mood']='laugh'
            if b=='fdesks' and 'laughs' in tx: k['mood']='laugh'
            if b=='break2' and nm=='Yuki' and not sp: k['mood']='wow'
            if b=='break2' and nm==A: k['mood']='serious' if not sp else 'happy'
            if b=='corridor' and nm=='Rosa' and t>tt('Is he a real')-1: k['mood']='nervous';k['pose']='shy'
            if b=='corridor2' and nm==A:
                if t<tt('Rosa! Is Omar')-.5: X=1600;Y=835;sc=.96
                else: e=ease((t-tt('Rosa! Is Omar')+.5)/.5);X=1600*(1-e)+1440*e;Y=835*(1-e)+895*e
            if b=='street':
                if nm==A and t<tt("Omar! You're a taxi")-.3: X=max(1540,1900-(t-r['a'])*0) if 0 else 1540+max(0,(tt("Omar! You're a taxi")-1.2-t))*70;k['walk']=1 if X>1541 else 0;k['mood']='nervous'
                if nm==A and 0: pass
                if nm==O:
                    if 'Omar is in the street' in tx or 'four fifty.' in tx: k['mood']='happy'
                    if 'Ha!' in tx or 'things' in tx: k['mood']='laugh'
                    if t>tt("Omar isn't happy now")-.2: k['mood']='sad'
                    if t>tt('fifty-nine'): k['mood']='wow'
                if nm==A and t>tt("Omar isn't happy now")-.2 and t<tt('Where is she now'): k['mood']='nervous'
                if nm==A and t>tt('Where is she now')-.3: k['mood']='sad' if t<tt('fifty-nine')-.3 else 'wow'
                if nm==A and t>tt('Run, Omar')-.1: k['pose']='up'
            if b=='final':
                if nm=='Emma' and t>tt('Everyone laughs. Emma')-.5: k['mood']='happy'
                if nm=='Emma' and sp and 'this man' in tx: k['pose']='open'
                if nm==A and t>tt("Here! I'm Armin")-.2: k['mood']='happy';k['pose']='up' if 'Here' in tx and sp else 'rest'
                if nm=='Rosa' and t>tt("He's from Turkey")-.4 if any("He's from Turkey" in q['text'] for q in S) else 0: k['mood']='happy'
                if nm=='Emma' and 'She looks at Omar' in tx: k['face']=-1 if t>tt('Emma looks at Armin')+2.2 else 1
            if b=='after':
                if nm==O:
                    if t>tt('Omar! Wait')+.3: k['face']=-1;k['mood']='nervous'
                    if t>tt("She's OK! She's at home")-1.5: k['mood']='wow'
                    if t>tt("She's OK! She's at home")-.3: k['mood']='laugh';k['pose']='up' if t>tt("She's OK! She's at home")+.3 else 'phone'
                    if t>tt('Thank you, Omar')-.3: k['mood']='happy';k['pose']='rest';X=1330
                if nm==O and tt('Is it Leila')-1.5<t<tt("She's OK! She's at home")+.3: k['pose']='phone'
                if nm==A and t>tt('Thank you')-.5: k['pose']='show'
                if nm==A and tt('Is it Leila')-.7<t<tt('She\'s OK!'): k['mood']='nervous'
                if nm in('Rosa','Emma') and tt('Omar! Wait')<t<tt("She's OK! She's"): k['mood']='nervous'
                if nm in('Rosa','Emma',A) and t>tt("She's OK! She's"): k['mood']='laugh' if nm!=A else 'happy'
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose'] in('rest','shy') and not(b=='final' and nm==O): k['pose']='wave' if re.match('Hello|Oh! Hello',tx) else 'self' if re.search(r"I'm |[Mm]y ",tx) else 'open'
                if k['pose']=='desk' and nm!=A: k['pose']='open' if 'very good' in tx else 'desk'
                if k['mood']=='wow' and b!='street': k['mood']='happy'
            if b=='gift' and nm in(A,O): sw=t>tt('gives the green book')+1.5;k['pose']=('show' if sw else 'rest') if nm==A else ('rest' if sw else 'show')
            person(c,nm,X,Y,sc,t=t,**k)
        if bgn=='classB': bg.desksfg(c,DX);
        if b=='front' or b=='open': pass
        if b=='corridor2' and t<tt('Rosa! Is Omar')+.05:
            rr(c,1610,188,190,522,6,'#a9683f');rr(c,1640,220,130,180,8,'#bfe3f2');ell(c,1630,470,10,10,'#f4d06a')
        if b=='corridor2':
            x=560-(t-r['a'])*190
            if x>-250: person(c,'Emma',x,890,1.04,face=-1,walk=1,pose='rest',mood='serious',t=t)
        if b=='street' and tt("Omar isn't happy now")-.2<t<tt('Where is she now'):
            c.save();c.translate(1215,640);c.rotate(.06);rr(c,-42,-34,84,64,4,'#ffffff');rr(c,-36,-28,72,44,2,'#9fd3de');ell(c,-14,-6,9,10,'#dba57c');ell(c,14,-6,9,10,'#c48a5e');rr(c,-24,4,20,12,4,'#a8506a');rr(c,4,4,20,12,4,'#5d7f6a');c.restore()
        if b=='after':
            if t<tt("She's OK! She's")-.3 or t>tt('Thank you')-.5: duffel(c,1555 if t<tt('Thank you')-1 else 1450,895,.62)
            else: duffel(c,1555,895,.62)
            if t>tt('Thank you')-.5: gbook(c,1160,448,1.0,.08)
        if b=='gift':
            e=ease((t-tt('gives the green book')-1.0)/.8);gbook(c,1192*(1-e)+1090*e,452,1.0,.08);duffel(c,1450,895,.62)
        if b=='front' and t>SIT: bg.deskT(c) if 0 else None
        c.restore()
        if b=='end':
            g=back((t-tt('Next lesson')+.1)/.4)
            if g>0:
                c.save();c.translate(960,130);c.scale(g*.78,g*.78);rr(c,-700,-130,1400,260,40,'#1d2b45');T(c,'NEXT: LESSON 3 OF 40',0,-55,42,'#ffd84d');T(c,'Two flags, one team',0,55,92,'#ffffff');B.dflag(c,'it',-660,-60,140);B.dflag(c,'br',520,-60,140);c.restore()
            else: rr(c,420,70,1080,170,60,'#1d2b45',.93);T(c,"What's YOUR job?",960,190,110,'#ffd84d')
        smallcard(c,cs,b,t)
        if b=='final' and 'Who is this man' in tx:
            g=back((t-cs['t0']-1.0)/.35)
            if g>0: c.save();c.translate(1660,230);c.scale(g,g);portrait(c,'Liam',-170,-170,340,340,t,zoom=.85);c.restore()
        if b=='fdesks' and 'Emma laughs' in tx:
            g=back((t-cs['t0']-1.35)/.35)
            if g>0: c.save();c.translate(1175,440);c.scale(g,g);portrait(c,'Emma',-190,-190,380,380,t,'laugh',zoom=.85);c.restore()
    if ci is not None and b not in Q and (b not in LES or b in('teach1','teach1b')) and b not in CARD and t<=cs['t1']+.8 and not(SPL[0]<t<SPL[1]) and not(b=='teach1b'): B.caption(c,ci,t)
    if b not in LES and b not in Q: hud(c,t)
    splash(c,t)
    if t>TOT-.8: rr(c,0,0,W,H,0,'#ffffff',min(1,(t-TOT+.8)/.7))
    sf.finish();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        for t in sys.argv[2:]: cv2.imwrite(f'st/{float(t):07.2f}.jpg',frame(float(t))[:,:,:3])
    else:
        k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 20 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):
            p.stdin.write(frame(f/FPS).tobytes())
            if f%900==0: print(k,f,b,flush=True)
        p.stdin.close()
        if p.wait()==0: os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4');print(k,'OK',flush=True)
