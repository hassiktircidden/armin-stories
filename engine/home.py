"""Ben's flat and the company Sleep Well (special story S01): backgrounds, a cat, laptop, washing machine, toaster, office chair, trousers."""
import math
from rig import *
import bg
from bg import T,grad,shadowbox,plant,window,lampglow
NV='#1d2b45'
def cat(c,x,y,s=1,f=1,t=0,mode='sit',cl='#e8913c'):
    """orange cat; mode sit, paw (one paw up), sleep. y: floor"""
    d=shade(cl,.78);c.save();c.translate(x,y);c.scale(s*f,s)
    if mode=='sleep':
        ell(c,0,6,150,14,'#10182c',.18);ell(c,0,-48,140,56,cl);[line(c,[(-60+q*40,-98),(-54+q*40,-66)],d,9) for q in range(4)];ell(c,96,-46,50,44,cl);[poly(c,[(70+q*34,-78),(80+q*34,-116),(98+q*34,-76)],cl) for q in(0,1)]
        [curve(c,[(82+q*28,-44),(86+q*28,-38),(94+q*28,-38),(98+q*28,-44)],'#2a2230',5) for q in(0,1)];ell(c,104,-32,6,5,'#d6637a');b=6*math.sin(t*2);curve(c,[(-120,-30),(-150,6+b),(20,16),(70,-8)],d,24)
    else:
        w=math.sin(t*3)*14;ell(c,0,4,92,12,'#10182c',.2);curve(c,[(-50,-20),(-130,-20),(-140,-110+w),(-104,-150+w)],cl,22);c.new_path();c.move_to(-66,0);c.curve_to(-86,-120,-30,-170,10,-170);c.curve_to(60,-160,66,-60,58,0);c.close_path();col(c,cl);c.fill();[line(c,[(-62+q*7,-50-q*30),(-34+q*6,-56-q*30)],d,9) for q in range(3)]
        if mode=='paw': p=math.sin(t*9);line(c,[(30,-90),(96,-150+p*26),(128,-186+p*42)],cl,28);ell(c,130,-190+p*42,19,17,'#fff3e4')
        else: line(c,[(36,-60),(40,-6)],cl,28)
        line(c,[(8,-60),(6,-6)],cl,28);ell(c,8,-4,20,11,'#fff3e4');ell(c,42,-4,20,11,'#fff3e4') if mode!='paw' else None
        ell(c,22,-200,62,54,cl);[poly(c,[(-26+q*62,-226),(-18+q*62,-276),(14+q*50,-242)],cl) or poly(c,[(-14+q*58,-236),(-10+q*56,-262),(8+q*50,-243)],'#f6b7a4') for q in(0,1)];ell(c,30,-182,32,22,'#fff3e4')
        [ell(c,8+q*42,-206,9,12,'#2a2230') or ell(c,11+q*42,-210,3,4,'#ffffff') for q in(0,1)];poly(c,[(24,-192),(38,-192),(31,-183)],'#d6637a');curve(c,[(20,-176),(25,-170),(37,-170),(42,-176)],'#8a4a2c',4);[line(c,[(31+sg*20,-180+q*7),(31+sg*62,-186+q*12)],'#ffffff',3,.9) for sg in(-1,1) for q in range(2)];[line(c,[(12+q*12,-250),(14+q*10,-234)],d,7) for q in range(3)]
    c.restore()
def trousers(c,x,y,s=1,cl='#22262f',rot=0,pat=None):
    """waist at y, hangs down 400*s"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);c.new_path();c.move_to(-86,0);c.line_to(86,0);c.curve_to(100,120,108,260,104,400);c.line_to(26,400);c.line_to(0,130);c.line_to(-26,400);c.line_to(-104,400);c.curve_to(-108,260,-100,120,-86,0);c.close_path();col(c,cl);c.fill();rr(c,-90,-6,180,34,6,shade(cl,.75));rr(c,-10,-2,20,26,4,'#d8b04a')
    [line(c,[(sg*62,60),(sg*66,390)],shade(cl,1.35),4,.7) for sg in(-1,1)];line(c,[(0,30),(0,130)],shade(cl,.7),4)
    if pat: [duck(c,sg*(56+(q%2)*14),70+q*68,1.25,sg) for sg in(-1,1) for q in range(5)]
    c.restore()
def chairback(c,x,y,s=1,t=0,mv=0):
    """office chair behind somebody who sits; y floor; mv: wheels turn"""
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-13,-150,26,120,6,'#3a4152');line(c,[(-92,-26),(0,-50),(92,-26)],'#3a4152',15);line(c,[(0,-50),(0,-22)],'#3a4152',15)
    for q in(-92,0,92): ell(c,q,-14,17,17,'#1c2130');a=t*9*mv+q;line(c,[(q-math.cos(a)*12,-14-math.sin(a)*12),(q+math.cos(a)*12,-14+math.sin(a)*12)],'#8d98a4',4)
    rr(c,-104,-430,208,250,46,'#46506a');rr(c,-90,-418,180,220,38,'#5a6682');rr(c,-100,-172,200,36,16,'#3a4152');c.restore()
def laptop(c,x,y,s=1,f=1):
    """from the side, screen looks to the left for f=1; y: table top"""
    c.save();c.translate(x,y);c.scale(s*f,s);poly(c,[(-130,-12),(60,-12),(66,0),(-134,0)],'#aab3c0');c.new_path();c.move_to(60,-8);c.line_to(118,-168);c.line_to(132,-164);c.line_to(74,-4);c.close_path();col(c,'#8d98a8');c.fill();line(c,[(58,-14),(114,-166)],'#bfe6f2',7);c.restore()
def laptopfront(c,x,y,w,fn):
    """an open computer from the front; fn draws on the screen in a box of w x w*.6 with its corner at 0,0"""
    h=w*.6;rr(c,x-22,y-22,w+44,h+44,26,'#10182c');rr(c,x-26,y-26,w+52,h+48,26,'#2a303c');c.save();c.rectangle(x,y,w,h);c.clip();c.translate(x,y);fn();c.restore();poly(c,[(x-60,y+h+66),(x+w+60,y+h+66),(x+w+20,y+h+22),(x-20,y+h+22)],'#aab3c0');rr(c,x-60,y+h+60,w+120,16,8,'#8d98a8')
def washer(c,x,y,s=1,t=0,op=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-155,-352,320,362,18,'#10182c',.15);rr(c,-160,-360,320,360,18,'#f4f6f8');rr(c,-160,-360,320,62,18,'#dfe5ea');rr(c,-140,-346,90,34,8,'#b9c4ce');[ell(c,60+q*36,-329,12,12,'#8d98a4') for q in range(3)];ell(c,0,-150,112,112,'#aeb9c4');ell(c,0,-150,92,92,'#3a4658');ell(c,-20,-172,50,40,'#5a6a80',.7)
    if op: ell(c,-176,-150,40,112,'#c3cdd6');ell(c,-176,-150,28,92,'#8fa8bc',.8)
    c.restore()
def toaster(c,x,y,s=1,t=0,smoke=0,burnt=0):
    c.save();c.translate(x,y);c.scale(s,s);ell(c,0,4,190,14,'#10182c',.2)
    for q in(-52,52): rr(c,q-46,-240,92,120,22,'#3a2a22' if burnt else '#e2a45c');rr(c,q-34,-228,68,100,14,'#1f1613' if burnt else '#f6d49a')
    rr(c,-170,-180,340,180,44,'#c94f45');rr(c,-170,-180,340,60,40,'#dd6a5e');rr(c,-120,-176,240,16,6,'#5a211c');rr(c,164,-130,34,18,6,'#2a303c');ell(c,-110,-60,20,20,'#fff3e4');line(c,[(-110,-60),(-100,-74)],NV,5);rr(c,-160,-8,320,14,5,'#7c2e28')
    c.restore()
    for i in range(int(10*smoke)): u=((t*.35+i*.137)%1);ell(c,x+math.sin(i*2.1+t*1.4)*70*s*(.4+u)+math.sin(i)*30*s,y-240*s-u*460*s,(34+80*u)*s,(28+66*u)*s,'#4a4f5c',.5*(1-u)*min(1,smoke*2))
def frame_(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-122,-92,256,206,8,'#10182c',.2);rr(c,-128,-100,256,206,8,'#8a5a3c');rr(c,-112,-84,224,174,4,'#bfe3f2');c.save();c.rectangle(-112,-84,224,174);c.clip();ell(c,0,130,190,80,'#8bcb7b');person(c,'Ben',-62,214,.5,t=1,legs=False);person(c,'Kate',8,216,.5,t=1,legs=False,mood='laugh');person(c,'Nina',72,214,.5,t=2,legs=False);c.restore();c.restore()
def benroom(c,photo=True,win=True):
    fy=850;grad(c,0,0,1920,fy,'#f4e3c8','#ecd2ac');[line(c,[(x,0),(x,fy)],'#e6c89d',3,.6) for x in range(60,1920,120)];grad(c,0,fy,1920,230,'#b98a5c','#a87748');[line(c,[(x*1.3-300,1080),(x,fy)],'#9a6a3e',3,.6) for x in range(0,1950,150)];rr(c,0,fy-22,1920,24,0,'#fff6e6')
    if win: window(c,1460,120,300,330);rr(c,1440,100,34,400,8,'#c8553d');rr(c,1746,100,34,400,8,'#c8553d');rr(c,1420,92,380,18,8,'#8a5a3c')
    shadowbox(c,70,250,250,600,8);rr(c,70,250,250,600,8,'#a9714b')
    for q in range(4): rr(c,88,268+q*146,214,128,4,'#7d4f33');[rr(c,96+k*25,296+q*146+(k*13+q*7)%22,21,100-(k*13+q*7)%22,3,('#c8553d','#3f7fb8','#e0a23c','#4b9a78','#8a6fb8','#d9486e')[(k*5+q)%6]) for k in range(8 if q!=2 else 4)]
    plant(c,250,694,.55);ell(c,960,1000,620,62,'#c8553d',.35);ell(c,960,1000,540,50,'#f0c08a',.5)
    if photo: line(c,[(530,150),(590,120),(650,150)],'#6b4a34',5);frame_(c,590,260,1.05)
    lampglow(c,1180,150,360,.22);line(c,[(1180,0),(1180,96)],'#5a4a3c',6);poly(c,[(1120,170),(1240,170),(1214,96),(1146,96)],'#e0a23c')
def benroom0(c): benroom(c,False)
def benroom1(c): benroom(c,False,False)
def laundry(c):
    fy=840;grad(c,0,0,1920,fy,'#dcefee','#bfdedd');[line(c,[(x,430),(x,fy)],'#a9cfcd',3) for x in range(0,1920,96)];[line(c,[(0,y),(1920,y)],'#a9cfcd',3) for y in range(430,fy,82)];grad(c,0,fy,1920,240,'#8fa6ae','#7b929b')
    shadowbox(c,1300,130,470,150,10);rr(c,1300,130,470,150,10,'#ffffff');[rr(c,1320+k*74,160+(k%2)*16,58,104-(k%2)*16,10,('#3f7fb8','#f0b93a','#d9486e','#4fa57d','#8a6fd0','#e8752a')[k]) for k in range(6)];rr(c,1290,280,490,16,6,'#b98a56');window(c,250,110,280,250);washer(c,1520,fy+60,1.25)
def kitchen1(c):
    fy=840;grad(c,0,0,1920,fy,'#fbeecb','#f3d9a2');grad(c,0,fy,1920,240,'#c9a27a','#b58c62')
    for x in(60,420,1320,1640): shadowbox(c,x,60,250,250,8);rr(c,x,60,250,250,8,'#4b9a94');rr(c,x+16,76,218,218,6,'#5fb0a9');ell(c,x+222,186,8,8,'#f2e3b8')
    [rr(c,x,400+(y%2)*0+y*60,92,54,4,'#fffaf0' if (x//96+y)%2 else '#f6e6c4') for x in range(0,1920,96) for y in range(3)];rr(c,0,590,1920,40,0,'#8a5a3c');rr(c,0,630,1920,230,0,'#4b9a94');[rr(c,x+14,650,212,190,6,'#5fb0a9') or ell(c,x+206,700,8,8,'#f2e3b8') for x in range(0,1920,240)];window(c,800,70,400,280)
def dayhome(c,x,y,w,h,wall,seed):
    shadowbox(c,x,y,w,h,4);rr(c,x,y,w,h,4,wall);poly(c,[(x-24,y+6),(x+w+24,y+6),(x+w-30,y-90),(x+30,y-90)],shade(wall,.6))
    for i in range(2):
        for j in range(2): X=x+36+i*(w-72-90);Y=y+44+j*170;rr(c,X-8,Y-8,106,126,6,'#ffffff');rr(c,X,Y,90,110,3,'#9fd0e4');line(c,[(X+45,Y),(X+45,Y+110)],'#ffffff',6);rr(c,X-10,Y+116,110,14,3,shade(wall,.7));[ell(c,X+10+k*18,Y+112,10,9,('#d9486e','#ffd84d','#ffffff')[(k+seed)%3]) for k in range(5)]
    rr(c,x+w/2-46,y+h-190,92,190,6,shade(wall,.55));ell(c,x+w/2+28,y+h-92,6,6,'#f2c230')
def daystreet(c):
    grad(c,0,0,1920,770,'#9fd6ee','#e6f5f2');bg.cloud(c,360,110,1.0);bg.cloud(c,1260,80,1.3)
    for i,(x,w,h,cl) in enumerate(((-60,360,520,'#e8b48a'),(320,340,470,'#c9d8a8'),(690,380,540,'#e7a08c'),(1100,350,480,'#b9cfe6'),(1480,400,530,'#efd08a'))): dayhome(c,x,760-h,w,h,cl,i)
    grad(c,0,760,1920,320,'#d3cdc2','#bdb6aa');rr(c,0,756,1920,14,0,'#a49c8e');[line(c,[(x,770),(x*1.24-230,1080)],'#aea697',3) for x in range(0,1950,130)];bg.tree(c,300,790,.95);bg.tree(c,1650,790,1.0)
def swlogo(c,x,y,s=1,cl='#fff6d0',bgc='#23386b'):
    """the sign of the company: a moon and Sleep Well"""
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-330,-92,660,184,40,'#10182c',.2);rr(c,-330,-100,660,184,40,bgc);ell(c,-236,-8,58,58,cl);ell(c,-210,-22,48,48,bgc);T(c,'z',-160,-34,40,cl);T(c,'z',-136,-58,30,cl);T(c,'Sleep Well',86,20,84,cl);c.restore()
def swwall(c):
    """what is behind Miss Stone: the sign, beds and pyjamas"""
    grad(c,0,0,1920,1080,'#cfd8f0','#aebbe0');swlogo(c,960,150,1.05)
    for x,cl in((60,'#d9604a'),(1500,'#4fa57d')):
        rr(c,x-14,560,24,400,6,'#8a5a3c');rr(c,x+360,660,20,300,6,'#8a5a3c');rr(c,x,760,370,110,16,'#ffffff');rr(c,x+110,744,262,140,18,cl);ell(c,x+66,748,58,30,'#f4f7fb');[ell(c,x+150+k*50,800+(k%2)*30,12,12,'#ffffff',.8) for k in range(5)]
    line(c,[(80,330),(520,330)],'#8d98a4',10);line(c,[(1400,330),(1840,330)],'#8d98a4',10)
    for i,(x,cl,p) in enumerate(((180,YD_,1),(400,'#8a6fd0',0),(1510,'#f29bb2',0),(1730,YD_,1))): line(c,[(x,330),(x,352)],'#8d98a4',6);trousers(c,x,350,.42,cl,0,p)
YD_='#ffcf3f'
def office(c):
    fy=800;grad(c,0,0,1920,fy,'#dfe6f8','#c3cfec');grad(c,0,fy,1920,280,'#8f9cc4','#7a88b3');swlogo(c,960,150,.95);window(c,120,160,300,330);window(c,1500,160,300,330)
    for x,cl in((520,'#d9604a'),(1060,'#4fa57d')): rr(c,x,540,18,230,5,'#8a5a3c');rr(c,x+330,600,16,170,5,'#8a5a3c');rr(c,x+8,660,330,70,12,'#ffffff');rr(c,x+110,648,230,92,14,cl);ell(c,x+62,652,46,24,'#ffffff')
def officedoor(c):
    grad(c,0,0,1920,820,'#d3dcf3','#b4c1e4');grad(c,0,820,1920,260,'#7a88b3','#6776a5')
for f_ in('benroom','benroom0','benroom1','laundry','kitchen1','daystreet','swwall','office','officedoor'): setattr(bg,f_,globals()[f_])
