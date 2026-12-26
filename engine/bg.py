import math,random
from rig import *
def grad(c,x,y,w,h,a,b):
    g=cairo.LinearGradient(0,y,0,y+h);g.add_color_stop_rgb(0,*rgb(a));g.add_color_stop_rgb(1,*rgb(b));c.rectangle(x,y,w,h);c.set_source(g);c.fill()
def txt(c,s,x,y,sz,h,font='Nunito ExtraBold',al='c',a=1):
    c.select_font_face(font,0,0 if font=='Patrick Hand' else 1);c.set_font_size(sz);e=c.text_extents(s);col(c,h,a);c.move_to(x-(e[4]/2 if al=='c' else 0),y);c.show_text(s);return e[4]
FN='Nunito ExtraLight'
def T(c,s,x,y,sz,h,al='c',a=1): return txt(c,s,x,y,sz,h,'Poppins',al,a)
def tree(c,x,y,s=1,g='#6fae72'):
    rr(c,x-11*s,y-150*s,22*s,150*s,8,'#8a6246')
    for dx,dy,r in((0,-230,85),(-55,-180,62),(55,-180,62),(0,-165,70)): ell(c,x+dx*s,y+dy*s,r*s,r*s,g)
    ell(c,x-22*s,y-250*s,40*s,34*s,shade(g,1.12))
def plant(c,x,y,s=1):
    for a in(-.7,-.35,0,.35,.7): c.save();c.translate(x,y-70*s);c.rotate(a);ell(c,0,-70*s,17*s,72*s,['#4f9a6b','#5fae7b'][a>0]);c.restore()
    poly(c,[(x-40*s,y-80*s),(x+40*s,y-80*s),(x+29*s,y),(x-29*s,y)],'#d9805a')
def chair(c,x,y,s=1,h='#e2735a'):
    for sg in(-1,1): line(c,[(x+sg*48*s,y-120*s),(x+sg*52*s,y)],'#6b5a55',9*s)
    rr(c,x-62*s,y-290*s,124*s,140*s,22*s,h);rr(c,x-68*s,y-150*s,136*s,38*s,16*s,shade(h,.86))
def cloud(c,x,y,s,a=.9):
    for dx,dy,r in((0,0,46),(48,8,36),(-48,10,34),(20,-22,38)): ell(c,x+dx*s,y+dy*s,r*s*1.2,r*s,'#ffffff',a)
def room(c,wall='#f6e3c5',floor='#d8a878',fy=700):
    grad(c,0,0,1920,fy,wall,shade(wall,.95));grad(c,0,fy,1920,1080-fy,floor,shade(floor,.88));rr(c,0,fy-16,1920,18,0,shade(wall,.8))
    for i in range(-6,22): line(c,[(960+(i-8)*110,fy+2),(960+(i-8)*300,1080)],shade(floor,.93),3)
def window(c,x,y,w,h,sky='#bfe3f2'):
    rr(c,x-12,y-12,w+24,h+24,14,'#ffffff');c.save();c.rectangle(x,y,w,h);c.clip();grad(c,x,y,w,h,sky,'#eaf6f4')
    r=random.Random(int(x));q=x
    while q<x+w: ww=r.randint(40,80);hh=r.randint(50,int(h*.5));c.rectangle(q,y+h-hh,ww,hh);col(c,['#9fc3cf','#8fb5c6','#b4d0d6'][r.randint(0,2)]);c.fill();q+=ww
    cloud(c,x+w*.4,y+h*.25,.8);c.restore();line(c,[(x+w/2,y),(x+w/2,y+h)],'#ffffff',9);line(c,[(x,y+h*.45),(x+w,y+h*.45)],'#ffffff',9);rr(c,x-24,y+h+8,w+48,18,6,'#e9dcc4')
def crowd(c,xs,y,s,seed=0,sit=False,faces=None):
    r=random.Random(seed)
    for i,x in enumerate(xs): person(c,f'x{(i*7+seed)%40}',x,y+r.randint(-14,14),s,face=r.choice([-1,1,0]),pose=r.choice(['rest','open','hold','rest']),t=r.random()*9+.5,mood=r.choice(['happy','happy','laugh']),sit=sit)
def veil(c,h='#fbeed6',a=.38): col(c,h,a);c.paint()
def hall(c):
    room(c)
    for x in(90,520,1080,1510): window(c,x,150,300,360)
    rr(c,470,36,980,82,20,'#1f7f8c');T(c,'INTERNATIONAL CONFERENCE',960,93,50,'#ffffff')
    plant(c,455,712,1.1);plant(c,1445,712,1.1)
    crowd(c,[110,230,400,560,700,830,1000,1130,1290,1400,1590,1720,1840],745,.56,3);veil(c)
def door(c):
    room(c,'#dcebe6','#c99b72');rr(c,1150,110,420,600,14,'#8a5a3c');rr(c,1172,132,376,578,8,'#a9714b')
    for x in(1192,1370): 
        rr(c,x,160,158,230,8,'#bfe3f2');rr(c,x,420,158,240,8,'#94603f')
    ell(c,1350,415,10,10,'#f4d06a');ell(c,1370,415,10,10,'#f4d06a');rr(c,1270,48,180,44,10,'#2f8f6b');T(c,'EXIT',1360,82,32,'#ffffff')
    window(c,170,150,360,360);rr(c,690,190,280,200,10,'#c9a27c');rr(c,704,204,252,172,4,'#fff8ea');T(c,'WELCOME!',830,270,42,'#d9604a');T(c,'Room A  >',830,330,30,'#1f7f8c');plant(c,1690,716,1.3);plant(c,70,716,1.1)
def table(c):
    room(c,'#f3d9c9','#b98562',760)
    for x in(130,800,1470): window(c,x,130,320,330)
    for x in range(100,1920,340): line(c,[(x+230,0),(x+230,70)],'#5a4a44',5);poly(c,[(x+190,110),(x+270,110),(x+252,66),(x+208,66)],'#e8a13a')
def tablefg(c,t):
    rr(c,170,742,1640,40,18,'#fdf6ea');rr(c,190,778,1600,190,8,'#eadbc4')
    for x in range(210,1790,80): rr(c,x,778,40,190,0,'#d9604a',.35)
    ell(c,960,738,250,34,'#d8d2c8');ell(c,960,728,232,30,'#c98540');ell(c,960,724,212,25,'#f4c04c')
    for i in range(12): a=i*2.4;ell(c,960+math.cos(a)*(60+i*11),724+math.sin(a)*(7+i*1),15,6,['#c8402f','#c8402f','#4f9a4b'][i%3])
    for x in(430,610,1310,1500): ell(c,x,748,58,11,'#ffffff');rr(c,x+64,694,32,50,7,'#9fd3de',.85)
def win(c):
    room(c,'#e4e6f3','#c7a184',730);window(c,420,80,1080,470);plant(c,180,740,1.5);plant(c,1740,740,1.5);rr(c,60,130,220,280,8,'#ffffff');ell(c,170,300,60,22,'#6fae72');ell(c,170,235,44,44,'#f7c948')
def garden(c):
    grad(c,0,0,1920,640,'#9fd8ee','#e6f6ec');cloud(c,300,140,1.5);cloud(c,1300,100,1.2);cloud(c,1700,220,1);ell(c,1040,110,56,56,'#ffe07a')
    rr(c,120,250,560,400,6,'#d9bfa4');rr(c,100,232,600,34,6,'#b9967a')
    for x in range(155,650,90):
        for y in(300,410,520): rr(c,x,y,50,72,22,'#8fc3d4')
    grad(c,0,610,1920,470,'#8cc97c','#69ad62');poly(c,[(760,1080),(1300,1080),(1080,612),(1020,612)],'#ecd9b0')
    tree(c,840,640,1.1);tree(c,1330,650,1.35,'#5fa56a');tree(c,1720,660,1.6);tree(c,60,670,1.5,'#5fa56a')
    r=random.Random(2)
    for i in range(90):
        x,y=r.randint(0,1920),r.randint(680,1070)
        if 700<x<1350: continue
        ell(c,x,y,7,7,r.choice(['#ffffff','#f7c948','#f08aa0']));ell(c,x,y,3,3,'#f2a33a')
def bench(c):
    room(c,'#e9dff0','#bf9474',720);window(c,140,110,330,360);window(c,1450,110,330,360)
    rr(c,650,120,620,310,12,'#ffffff');rr(c,650,120,620,60,12,'#7a5fae');T(c,'TODAY',960,165,42,'#ffffff')
    for i,s in enumerate(['9:00  Hello!','12:00  Lunch','5:00  Last meeting']): T(c,s,710,240+i*66,40,'#4a4560','l')
    plant(c,560,735,1.1);plant(c,1360,735,1.1)
    rr(c,330,560,1290,170,26,'#4b9aa8');rr(c,300,728,1350,56,20,'#3f8593')
    for x in(370,1580): rr(c,x,780,24,90,6,'#5a4a44')
def party(c):
    grad(c,0,0,1920,730,'#3a2466','#6a3a86');grad(c,0,730,1920,350,'#4b2d6e','#2c1a48')
    for i in range(10):
        for j in range(4): poly(c,[(i*220-160*(j+1)*.3+j*10,740+j*85),(i*220+105,740+j*85),(i*220+105,818+j*85),(i*220-100,818+j*85)],['#8a4fa8','#5b3a90'][(i+j)%2],.35)
    for x0 in(0,640,1280):
        c.new_path();c.move_to(x0,60);c.curve_to(x0+200,190,x0+440,190,x0+640,60);col(c,'#d8c7ee');c.set_line_width(4);c.stroke()
        for i in range(1,9): u=i/9;x=x0+640*u;y=60+3*130*u*(1-u);poly(c,[(x-24,y),(x+24,y),(x,y+56)],['#f7c948','#e8686a','#4fc1c9','#8fd36a'][i%4])
    for x in(60,1720): rr(c,x,430,150,310,14,'#241638');ell(c,x+75,520,44,44,'#4a3568');ell(c,x+75,520,18,18,'#8a70b0');ell(c,x+75,645,58,58,'#4a3568');ell(c,x+75,645,24,24,'#8a70b0')
def partyfg(c,t):
    for i in range(6):
        x=960+math.sin(t*.9+i*1.05)*850;ell(c,x,800+(i%3)*60,170,34,['#f7c948','#e8686a','#4fc1c9'][i%3],.16)
    for i in range(16):
        y=(i*97+t*60)%760;ell(c,(i*263+math.sin(t+i)*40)%1920,y,6,6,['#f7c948','#ff9db0','#8ff0f0'][i%3],.7)
def stage(c):
    grad(c,0,0,1920,700,'#2b4a6b','#35607f');rr(c,430,70,1060,500,16,'#fdf6ea');rr(c,452,92,1016,456,8,'#dff0ee')
    T(c,'THE LAST MEETING',900,180,58,'#1f7f8c');T(c,'5:00',1290,180,58,'#e0784f')
    for sg,x in((1,0),(-1,1920)):
        for i in range(5): poly(c,[(x+sg*i*74,0),(x+sg*(i+1)*74,0),(x+sg*((i+1)*66),720),(x+sg*i*66,720)],['#b23a48','#9c2f3e'][i%2])
    grad(c,0,700,1920,190,'#c99763','#b27f4e');rr(c,0,884,1920,200,0,'#5a3b28')
def aud(c):
    grad(c,0,0,1920,1080,'#46677f','#2f4a5f');
    for x in(200,700,1200,1700): rr(c,x-60,60,120,200,60,'#f7dc9a',.35)
    for r_,(y,s) in enumerate(((560,.56),(720,.68))):
        xs=[60+r_*60+i*(150+r_*30) for i in range(14)]
        for x in xs: chair(c,x,y+10,s*.95,'#c8604f')
        crowd(c,xs,y,s,11+r_*5,True)
    veil(c,'#35536a',.42)
def town(c):
    grad(c,0,0,1920,560,'#8fd3ee','#fdeecb');ell(c,1500,170,70,70,'#ffe07a');cloud(c,420,150,1.4);cloud(c,1050,110,1.1)
    grad(c,0,520,1920,560,'#3fa3c4','#2c7fa8')
    for i in range(26): x=(i*271)%1920;line(c,[(x,560+(i*53)%330),(x+70,560+(i*53)%330)],'#bfe8f0',4,.6)
    c.new_path();c.move_to(0,430);c.curve_to(400,330,800,520,1250,640);c.curve_to(1300,800,700,960,900,1080);c.line_to(0,1080);c.close_path();col(c,'#93c47d');c.fill()
    r=random.Random(4)
    for i,(x,y,s) in enumerate([(120,520,1),(300,500,1.05),(490,530,1),(680,570,1),(870,620,.95),(180,680,1.2),(420,690,1.25),(680,730,1.2),(300,880,1.45),(620,900,1.4)]):
        w,h=125*s,115*s;rr(c,x-w/2,y-h,w,h,3,['#fff6e6','#ffe3c9','#fdf0f0','#f6ead0'][i%4]);poly(c,[(x-w*.62,y-h),(x+w*.62,y-h),(x,y-h*1.62)],'#d9694a');rr(c,x-14*s,y-52*s,28*s,52*s,4,'#4b86a8')
        for sg in(-1,1): rr(c,x+sg*38*s-12*s,y-90*s,24*s,26*s,3,'#8fc3d4')
    tree(c,800,800,.8);tree(c,60,800,.9)
def boat(c,t):
    for x,y,s in((1450,700,1.3),(1180,820,.9)):
        c.save();c.translate(x+t*7,y+math.sin(t*1.6+x)*7);c.scale(s,s);poly(c,[(-90,0),(90,0),(60,42),(-60,42)],'#d9604a');line(c,[(0,0),(0,-150)],'#6b4a3a',7);poly(c,[(8,-145),(8,-14),(86,-14)],'#ffffff');poly(c,[(-8,-120),(-8,-14),(-62,-14)],'#f7ead2');c.restore()
def uni(c):
    grad(c,0,0,1920,700,'#b9c9d6','#e6ebe8');[cloud(c,x,y,s,.7) for x,y,s in((250,130,1.7),(800,80,1.4),(1500,150,1.9))]
    rr(c,1560,170,130,480,4,'#a8794f');poly(c,[(1548,172),(1702,172),(1625,60)],'#5d6b78');ell(c,1625,250,46,46,'#fffaf0');line(c,[(1625,250),(1590,250)],'#333333',6);line(c,[(1625,250),(1625,216)],'#333333',5)
    rr(c,300,280,1160,370,4,'#c08a5e');rr(c,280,256,1200,34,4,'#efe3cf')
    for x in list(range(340,700,95))+list(range(1080,1420,95)):
        for y in(320,480): rr(c,x,y,56,110,26,'#e9dcc4');rr(c,x+7,y+8,42,96,20,'#7fa3b8')
    poly(c,[(700,262),(1060,262),(880,130)],'#efe3cf');rr(c,716,262,328,390,0,'#e3d3b8')
    for x in range(728,1040,72): rr(c,x,290,30,362,6,'#fffaf0')
    rr(c,830,440,100,212,40,'#6b4630');T(c,'UNIVERSITY',880,250,38,'#7a5a40')
    grad(c,0,650,1920,430,'#a9bf97','#8aa67c');poly(c,[(640,1080),(1240,1080),(950,652),(810,652)],'#d8d2c4');tree(c,170,700,1.5,'#c98a45');tree(c,1790,720,1.6,'#d6a24a');tree(c,1130,680,.8,'#c98a45')
def chairs(c):
    room(c);window(c,120,130,340,380);window(c,1460,130,340,380)
    for x in(420,1500): chair(c,x,850,1.5,'#4b9aa8')
    chair(c,960,860,1.75);plant(c,680,712,1)
def plain(c,a='#bfe6df',b='#fdf0d2'):
    grad(c,0,0,1920,1080,a,b)
    [ell(c,x,y,r,r,'#ffffff',.2) for x,y,r in((150,200,90),(420,640,60),(760,120,50),(1150,560,110),(1500,180,80),(1780,520,100),(1330,880,60))]
    ell(c,960,1180,1500,330,'#f2c879',.6)

def airwall(c,w='#e3ecf2',f='#cfd6dd',fy=700):
    grad(c,0,0,1920,fy,w,shade(w,.96));grad(c,0,fy,1920,1080-fy,f,shade(f,.88));rr(c,0,fy-12,1920,14,0,shade(w,.82))
    for i in range(-6,24): line(c,[(960+(i-8)*130,fy+2),(960+(i-8)*340,1080)],'#ffffff',3,.35)
    for y in(760,850,970): line(c,[(0,y),(1920,y)],'#ffffff',3,.3)
def plane(c,x,y,s=1):
    c.save();c.translate(x,y);c.scale(s,s);rr(c,-150,-26,290,52,26,'#ffffff');poly(c,[(-150,-8),(-190,-80),(-150,-80),(-105,-20)],'#e0784f');poly(c,[(-20,8),(-80,80),(-40,80),(50,10)],'#c9d4de')
    for q in range(6): ell(c,-70+q*30,-6,7,8,'#6fb1d1')
    c.restore()
def awin(c,x,y,w,h,pl=True):
    rr(c,x-10,y-10,w+20,h+20,10,'#ffffff');c.save();c.rectangle(x,y,w,h);c.clip();grad(c,x,y,w,h,'#9fd4ec','#e9f6f4');cloud(c,x+w*.25,y+h*.28,.9);cloud(c,x+w*.75,y+h*.42,.7);rr(c,x,y+h*.78,w,h*.3,0,'#a9b8b0')
    if pl: plane(c,x+w*.55,y+h*.68,1.15)
    c.restore()
    for q in(1,2): line(c,[(x+w*q/3,y),(x+w*q/3,y+h)],'#ffffff',8)
def sign(c,x,y,w,s,col_='#1d2b45',tc='#ffd84d',z=40): line(c,[(x+40,0),(x+40,y)],'#8a93a3',6);line(c,[(x+w-40,0),(x+w-40,y)],'#8a93a3',6);rr(c,x,y,w,80,12,col_);T(c,s,x+w/2,y+55,z,tc)
def baggage(c):
    airwall(c);awin(c,120,170,560,300);awin(c,1240,170,560,300,False);sign(c,700,60,520,'BAGGAGE')
    crowd(c,[180,330,1500,1650,1790],700,.5,5);veil(c,'#e3ecf2',.45)
    rr(c,-40,600,2000,120,40,'#4a5160');rr(c,-40,590,2000,70,35,'#6b7383')
    for x in range(20,1920,70): line(c,[(x,594),(x-16,656)],'#565e6d',4)
    for x,h,cl in((150,120,'#c8553d'),(420,95,'#3f7fb8'),(1390,105,'#e0a23c'),(1660,125,'#4b9a78')): rr(c,x,612-h,170,h,14,cl);rr(c,x+62,598-h,46,18,7,shade(cl,.7));line(c,[(x+30,616-h),(x+30,608)],shade(cl,.8),6);line(c,[(x+140,616-h),(x+140,608)],shade(cl,.8),6)
def hallA(c):
    airwall(c,'#efe9dc');awin(c,560,150,800,360);sign(c,770,40,400,'ARRIVALS');sign(c,1440,70,380,'BUS  >')
    crowd(c,[90,240,380,1540,1690,1830],712,.55,14);veil(c,'#efe9dc',.42);plant(c,500,730,1.1);plant(c,1420,730,1.1)
def hallB(c):
    airwall(c,'#dfe9e4');awin(c,80,160,520,330,False);sign(c,1330,70,460,'CAFE',z=44);rr(c,1300,220,520,470,14,'#b5754c');rr(c,1330,300,460,220,8,'#fbe9c8')
    for i in range(4): rr(c,1360+i*110,420,60,100,10,['#c8553d','#e0a23c','#4b9a78','#3f7fb8'][i])
    for i in range(7): rr(c,1300+i*74.3,190,74.3,60,0,['#d9604a','#ffffff'][i%2])
    crowd(c,[720,850,1180],712,.55,9);veil(c,'#dfe9e4',.4);plant(c,660,730,1.1)
def infodesk(c):
    airwall(c,'#e6e3f1');awin(c,70,150,420,340,False);rr(c,620,90,760,400,20,'#2f5f9e');ell(c,1000,215,72,72,'#ffffff');T(c,'i',1000,252,110,'#2f5f9e');T(c,'INFORMATION',1000,400,74,'#ffffff');awin(c,1500,150,360,340,False);plant(c,560,730,1.2);plant(c,1440,730,1.2)
def deskfg(c,t):
    rr(c,860,600,760,320,18,'#c98a55');rr(c,830,580,820,46,16,'#e8b27c')
    for x in range(900,1600,110): rr(c,x,650,70,240,10,'#b87a48')
    rr(c,1420,470,150,112,10,'#3a4152');rr(c,1480,575,30,14,4,'#3a4152')
def street(c):
    grad(c,0,0,1920,640,'#9fd8ee','#eaf6ef');cloud(c,300,130,1.5);cloud(c,1100,90,1.2);ell(c,1650,120,60,60,'#ffe07a')
    r=random.Random(8);x=0
    while x<1920: w=r.randint(130,230);h=r.randint(170,380);rr(c,x,560-h,w,h+60,4,r.choice(['#c9dbe2','#dbd0c4','#bfd0d8','#e2d6d6']));[rr(c,x+18+a*42,560-h+24+b*56,24,32,3,'#ffffff',.7) for a in range((w-20)//42) for b in range(h//60)];x+=w+8
    rr(c,0,600,1920,120,0,'#d3d0c6');rr(c,0,712,1920,370,0,'#6a707c');rr(c,0,700,1920,16,0,'#eeeae0')
    for x in range(-40,1920,260): rr(c,x,930,140,14,4,'#f4f1e6')
def businside(c):
    grad(c,0,0,1920,1080,'#f3efe4','#e6dfd0');rr(c,0,0,1920,90,0,'#c8553d');line(c,[(0,130),(1920,130)],'#f2b632',14)
    for x in(40,500,960,1420): 
        rr(c,x,190,410,290,34,'#4a5160');c.save();rr(c,x+14,204,382,262,24);c.clip();grad(c,x,190,410,290,'#a9dbf0','#e9f5ee');cloud(c,x+160,290,.9);c.restore()
    for x in range(120,1920,230): line(c,[(x,130),(x,180)],'#8a93a3',7);c.new_path();c.arc(x,206,24,0,2*PI);col(c,'#e0a23c');c.set_line_width(8);c.stroke()
    rr(c,0,780,1920,300,0,'#8d949f')
    for x in(700,930,1240,1520,1760): rr(c,x-85,440,170,330,30,'#2f6f8f');rr(c,x-95,690,190,80,20,'#285f7b')
def nothing(c): col(c,'#ffffff');c.paint()
def bus(c,x,y,t,mv,door=0):
    c.save();c.translate(x,y+(math.sin(t*22)*2.5 if mv else 0));ell(c,0,6,520,22,'#1c2340',.25);rr(c,-500,-400,1000,370,44,'#e0483c');rr(c,-500,-170,1000,34,0,'#ffd84d')
    for i in range(5): rr(c,-460+i*150,-350,128,130,14,'#bfe6f3')
    for i in(0,1,3): ell(c,-396+i*150,-262,26,28,['#e2ad84','#c48a5e','#7a4a30','#f5d2b2'][i%4]);c.rectangle(-430+i*150,-240,68,20);col(c,['#4668b0','#3b8f5a','#f0b429','#6b5aa8'][i%4]);c.fill()
    rr(c,300,-352,90,300,10,'#8fc3d4' if door<.5 else '#4a2f2a')
    if door<.5: line(c,[(345,-352),(345,-54)],'#e0483c',6)
    rr(c,404,-350,86,160,16,'#bfe6f3');T(c,'SCHOOL BUS',-90,-84,52,'#ffffff')
    for q in(-300,220):
        ell(c,q,-22,66,66,'#22252e');ell(c,q,-22,32,32,'#c9ced8')
        for a in range(4): an=a*PI/2+(t*9 if mv else 0);line(c,[(q,-22),(q+math.cos(an)*30,-22+math.sin(an)*30)],'#7d8594',6)
    ell(c,486,-120,13,18,'#ffe9a0');c.restore()
