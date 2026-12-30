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
    airwall(c,'#e6e3f1');awin(c,70,150,420,340,False);rr(c,684,176,240,320,20,'#2f5f9e');ell(c,804,290,70,70,'#ffffff');T(c,'i',804,328,108,'#2f5f9e');T(c,'INFO',804,450,70,'#ffffff');awin(c,1500,150,360,340,False);plant(c,560,730,1.2);plant(c,1440,730,1.2)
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

# ---------- lesson 2: the school ----------
def glow(c,pts,a=.16):
    """soft window light on wall or floor"""
    g=cairo.LinearGradient(pts[0][0],pts[0][1],pts[2][0],pts[2][1]);g.add_color_stop_rgba(0,1,.95,.75,a);g.add_color_stop_rgba(1,1,.95,.75,0)
    c.new_path();c.move_to(*pts[0]);[c.line_to(*p) for p in pts[1:]];c.close_path();c.set_source(g);c.fill()
def vignette(c,a=.16):
    g=cairo.RadialGradient(960,520,560,960,540,1250);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,.1,.08,.2,a);c.set_source(g);c.paint()
def shelf(c,x,y,w,n=9,seed=1):
    r=random.Random(seed);rr(c,x+4,y+6,w,14,3,'#1c2340',.16);q=x+8
    while q<x+w-26:
        bw=r.randint(16,30);h=r.randint(60,96);rr(c,q,y-h,bw,h,3,r.choice(['#c8553d','#3f7fb8','#e0a23c','#4b9a78','#6b5aa8','#d8c9a8','#2f5f6f']));rr(c,q+3,y-h+12,bw-6,7,1,'#ffffff',.55);q+=bw+2
        if r.random()<.12: q+=22
    rr(c,x,y,w,14,3,'#a9764c')
def classC(c): classA(c,False)
def classA(c,full=True):
    room(c,'#eef0e2','#c9a077',720)
    window(c,60,170,330,340);glow(c,[(110,735),(430,735),(760,1080),(320,1080)],.28)
    rr(c,520,128,860,432,16,'#1c2340',.16);rr(c,520,116,860,432,16,'#b98a5c');rr(c,538,134,824,396,8,'#2f6b5d')
    T(c,'Monday',660,200,42,'#e9f3ea');T(c,'JOBS',1050,232,92,'#ffe08a')
    if full: T(c,"He is  =  He's",1050,330,56,'#ffffff');T(c,"She is  =  She's",1050,410,56,'#ffffff')
    if full: line(c,[(800,440),(1300,440)],'#e9f3ea',4,.5);T(c,'Lesson 2',1050,500,40,'#bfe0cd')
    rr(c,560,546,180,12,4,'#a9764c');rr(c,590,538,46,9,3,'#ffffff');rr(c,650,538,34,9,3,'#ffe08a')
    rr(c,1520,170,270,540,10,'#8a5a3c');rr(c,1538,188,234,522,6,'#b97a4e');rr(c,1572,220,166,180,8,'#bfe3f2');ell(c,1560,470,11,11,'#f4d06a');rr(c,1575,108,160,52,12,'#1d2b45');T(c,'Room 4',1655,146,34,'#ffd84d')
    plant(c,1445,735,1.0);vignette(c)
def deskT(c):
    """teacher's desk, in front of the board"""
    rr(c,205,905,330,14,7,'#1c2340',.18);rr(c,190,690,360,30,10,'#d9a56c');rr(c,206,718,328,190,6,'#b9824f');rr(c,226,740,130,60,6,'#a87243');rr(c,226,812,130,60,6,'#a87243')
    for i,k in enumerate(('#c8553d','#3f7fb8','#e0a23c')): rr(c,220+i*6,676-i*16,110,15,3,k)
    ell(c,480,676,20,20,'#d92f36');line(c,[(480,658),(486,646)],'#4b7a3a',5)
def classB(c):
    """the students' side of the same room"""
    room(c,'#e8ebdc','#c9a077',720);window(c,1470,150,360,330);glow(c,[(1500,735),(1850,735),(1500,1080),(1050,1080)],.25)
    shelf(c,120,330,470,seed=3);shelf(c,120,470,470,seed=8);rr(c,700,150,300,220,10,'#1c2340',.14);rr(c,700,140,300,220,10,'#c9a27c');rr(c,716,156,268,188,4,'#fdf6e3')
    for i,(x,y,h) in enumerate(((742,176,'#ffd84d'),(832,180,'#9fd3de'),(906,174,'#f0a48c'),(760,258,'#b6dba0'),(858,262,'#e7c0e0'))): c.save();c.translate(x,y);c.rotate([-.05,.04,-.03,.05,-.04][i]);rr(c,0,0,70,62,3,h);line(c,[(10,20),(56,20)],'#5d6b78',4,.6);line(c,[(10,36),(46,36)],'#5d6b78',4,.6);c.restore()
    rr(c,1080,130,300,250,10,'#ffffff');ell(c,1230,240,82,82,'#8fcbe0')
    for x,y,a,b in((1195,215,34,26),(1255,250,30,40),(1215,285,24,16),(1270,195,20,14)): ell(c,x,y,a,b,'#8cbf7a')
    T(c,'HELLO, WORLD',1230,364,28,'#1d2b45');plant(c,650,735,1.05);vignette(c)
def desksfg(c,xs,y=985):
    for x in xs:
        rr(c,x-150,y-238,300,26,10,'#e3b27c');rr(c,x-138,y-212,276,120,6,'#c58d58');rr(c,x-138,y-212,276,14,0,'#1c2340',.16)
        for sg in(-1,1): line(c,[(x+sg*125,y-92),(x+sg*125,y+30)],'#6b7383',12)
        rr(c,x-60,y-250,84,14,3,'#ffffff');line(c,[(x+40,y-243),(x+88,y-247)],'#3f7fb8',6)
def corr(c):
    airwall(c,'#e6ded0','#b9c4c0',715);rr(c,0,470,1920,234,0,'#7fa8a4',.55)
    rr(c,80,120,290,585,10,'#6b4a34');rr(c,96,136,258,570,6,'#8fb9c4');line(c,[(225,136),(225,705)],'#6b4a34',12);T(c,'ENTRANCE',225,100,36,'#1d2b45')
    for i in range(6): x=470+i*92;rr(c,x,300,86,404,6,['#4b8a96','#e0a23c','#c8604a'][i%3]);[line(c,[(x+20,330+q*14),(x+66,330+q*14)],'#1c2340',4,.3) for q in range(4)];rr(c,x+66,500,10,30,3,'#f3efe4')
    rr(c,1090,140,300,220,10,'#c9a27c');rr(c,1104,154,272,192,4,'#fdf6e3');T(c,'CITY LANGUAGE',1240,214,30,'#1d2b45');T(c,'SCHOOL',1240,250,30,'#1d2b45');rr(c,1130,275,220,14,4,'#f0a48c');rr(c,1130,300,160,14,4,'#9fd3de')
    rr(c,1520,170,270,535,10,'#8a5a3c');rr(c,1538,188,234,518,6,'#b97a4e');rr(c,1572,220,166,180,8,'#bfe3f2');ell(c,1560,470,11,11,'#f4d06a');rr(c,1575,108,160,52,12,'#1d2b45');T(c,'Room 4',1655,146,34,'#ffd84d')
    glow(c,[(100,725),(350,725),(720,1080),(300,1080)],.35);plant(c,1450,735,1);plant(c,1850,735,1.1);vignette(c)
def schoolend(c): school_(c,False,False)
def school_(c,night=False,sg=True):
    if night: grad(c,0,0,1920,700,'#25305e','#d98a6b');[ell(c,(i*337)%1920,(i*91)%260,2.5,2.5,'#ffffff',.8) for i in range(40)];ell(c,1650,130,46,46,'#fff3cf')
    else: grad(c,0,0,1920,700,'#9fd8ee','#f3f4e4');cloud(c,260,130,1.4);cloud(c,1650,110,1.3)
    r=random.Random(12);x=0
    while x<1920:
        w=r.randint(120,210);h=r.randint(140,300)
        if not 330<x+w/2<1390: rr(c,x,600-h,w,h,3,'#4a4f78' if night else r.choice(['#c9dbe2','#dbd0c4','#bfd0d8']));[rr(c,x+16+a*40,600-h+22+b*54,22,30,2,('#ffd98a' if r.random()<.5 else '#5d6390') if night else '#ffffff',.85) for a in range((w-20)//40) for b in range(int(h//62))]
        x+=w+6
    wl='#8f5a4c' if night else '#c9775a';rr(c,360,190,1040,430,6,wl);rr(c,340,168,1080,34,6,'#d9c7ad' if not night else '#8a7f86')
    if sg: rr(c,560,218,640,72,10,'#1d2b45');T(c,'CITY LANGUAGE SCHOOL',880,268,42,'#ffd84d')
    for xx in(400,520,640,1010,1130,1250):
        for y in(320,470):
            if y==470 and 0: continue
            rr(c,xx-6,y-6,100,112,6,'#efe3cf' if not night else '#b7a7a0');rr(c,xx,y,88,100,3,'#ffd98a' if night else '#a9d3e4');line(c,[(xx+44,y),(xx+44,y+100)],'#ffffff',5,.8)
    rr(c,790,400,180,222,8,'#efe3cf' if not night else '#b7a7a0');rr(c,804,414,152,208,4,'#5d4030');line(c,[(880,414),(880,620)],'#3f2a20',5);ell(c,868,520,6,6,'#f4d06a');ell(c,892,520,6,6,'#f4d06a')
    rr(c,770,616,220,14,3,'#e6dccb')
    rr(c,0,620,1920,130,0,'#d3cdbf' if not night else '#77728a')
    for i in range(20): line(c,[(i*104,622),(i*104-20,748)],'#1c2340',2,.12)
    rr(c,0,740,1920,340,0,'#6a707c' if not night else '#3c4058');rr(c,0,734,1920,16,0,'#eeeae0' if not night else '#8d8aa2')
    for x in range(-40,1920,260): rr(c,x,960,140,14,4,'#f4f1e6',.9)
    g='#6fae72' if not night else '#3f5f62';tree(c,250,690,1.25,g);tree(c,1530,690,1.35,g)
    vignette(c,.2)
def schoolday(c): school_(c)
def schoolnight(c): school_(c,True)
def taxi(c,x,y,t=0,mv=False,heads=(),s=1,lights=False,flip=False):
    c.save();c.translate(x,y+(math.sin(t*20)*2 if mv else 0));c.scale(-s if flip else s,s);ell(c,0,8,350,20,'#1c2340',.28)
    if lights: g=cairo.LinearGradient(330,0,900,0);g.add_color_stop_rgba(0,1,.94,.69,.45);g.add_color_stop_rgba(1,1,.94,.69,0);c.new_path();c.move_to(330,-110);c.line_to(900,-190);c.line_to(900,30);c.line_to(330,-70);c.close_path();c.set_source(g);c.fill()
    c.new_path();c.move_to(-215,-150);c.curve_to(-180,-262,-130,-275,-60,-275);c.line_to(70,-275);c.curve_to(130,-275,160,-230,205,-150);c.close_path();col(c,'#e9b21e');c.fill()
    for a in(((-185,-152),(-150,-240),(-120,-252),(-14,-252),(-14,-152)),((6,-152),(6,-252),(66,-252),(110,-248),(170,-152))): poly(c,a,'#bfe6f3' if not lights else '#7f8fb8')
    for hx,k in heads:
        sk,hc=K[k][0],K[k][1];ell(c,hx,-196,25,29,sk);c.new_path();c.arc(hx,-200,27,PI,2*PI);c.close_path();col(c,hc);c.fill();c.rectangle(hx-32,-170,64,20);col(c,K[k][3]);c.fill();ell(c,hx+9,-198,3,4,'#2a2230');ell(c,hx+20,-198,2.5,4,'#2a2230')
    rr(c,-335,-158,670,124,34,'#f7c62f');rr(c,-335,-96,670,18,0,'#ffffff',.25)
    for i in range(26): 
        for j in range(2): 
            if (i+j)%2: rr(c,-312+i*24,-104+j*12,24,12,0,'#23262f')
    line(c,[(-4,-150),(-4,-46)],'#d9a51c',4);rr(c,-60,-136,34,8,4,'#b88a14');rr(c,130,-136,34,8,4,'#b88a14')
    rr(c,-66,-316,126,42,10,'#23262f');T(c,'TAXI',-3,-283,34,'#ffd84d') if not flip else None
    if flip: c.save();c.scale(-1,1);T(c,'TAXI',3,-283,34,'#ffd84d');c.restore()
    ell(c,322,-112,12,18,'#fff3c4');rr(c,-336,-126,12,34,4,'#d6293a')
    for q in(-205,205):
        ell(c,q,-30,56,56,'#22252e');ell(c,q,-30,28,28,'#c9ced8')
        for a in range(4): an=a*PI/2+(t*8 if mv else 0);line(c,[(q,-30),(q+math.cos(an)*26,-30+math.sin(an)*26)],'#7d8594',5)
    c.restore()
def hospital(c):
    room(c,'#dcebee','#b7c9c6',740);window(c,120,150,420,360,'#a8cfe8')
    rr(c,1500,180,250,330,10,'#ffffff');rr(c,1600,215,50,130,8,'#d6293a');rr(c,1560,255,130,50,8,'#d6293a');T(c,'HOSPITAL',1625,440,40,'#1d2b45')
    vignette(c,.2)

# ---------- lesson 3: Café Mondo and the football field ----------
FLG12=['it','br','es','mx','jp','pl','th','gb','us','ca','ar','de']
def shadowbox(c,x,y,w,h,r=10): rr(c,x+5,y+10,w,h,r,'#1c2340',.16)
def cafe(c,night=False,crowd_=False):
    import base
    wl='#f3dfc0' if not night else '#e2bd8e';fl='#b9794f' if not night else '#94593c'
    room(c,wl,fl,735)
    for i in range(0,1920,96): rr(c,i+4,520,88,206,6,shade('#8fb0a0' if not night else '#6f8f86',1 if (i//96)%2 else .96))
    rr(c,0,508,1920,16,4,'#7a4a33')
    # window with the street
    rr(c,54,150,420,330,12,'#7a4a33');c.save();c.rectangle(70,166,388,298);c.clip();grad(c,70,166,388,298,'#bfe3f2' if not night else '#27305a','#eef7ee' if not night else '#7a5a86')
    r=random.Random(4);q=70
    while q<460:
        w=r.randint(50,90);h=r.randint(80,190);rr(c,q,464-h,w,h,0,'#a9c4cc' if not night else '#3a4170')
        for a in range(w//24):
            for b in range(h//34): rr(c,q+8+a*24,474-h+b*34,12,18,1,'#ffffff' if not night else '#ffd98a',.8 if not night or r.random()<.6 else .12)
        q+=w+5
    c.restore();line(c,[(264,166),(264,464)],'#7a4a33',10)
    for i in range(9): poly(c,[(44+i*49,120),(93+i*49,120),(93+i*49,176),(44+i*49,176)],['#c8453c','#fff6e6'][i%2]);ell(c,68.5+i*49,176,24.5,13,['#c8453c','#fff6e6'][i%2])
    # name and flags
    shadowbox(c,640,64,640,104,20);rr(c,640,60,640,104,20,'#7a2f2a');T(c,'CAFÉ MONDO',960,136,66,'#ffe6b0')
    c.new_path();c.move_to(500,196);c.curve_to(800,250,1120,250,1420,196);col(c,'#7a4a33');c.set_line_width(5);c.stroke()
    for i in range(10):
        u=(i+.5)/10;x=500+920*u;y=196+3*40*u*(1-u)+8;c.save();c.translate(x,y);c.rotate((.5-u)*-.12);base.dflag(c,FLG12[i],-38,0,76);c.restore()
    # shelf, coffee machine, counter at the back
    shadowbox(c,560,440,800,16,4);rr(c,560,436,800,16,4,'#7a4a33')
    for i in range(16):
        x=580+i*48
        if i%5==4: ell(c,x+14,420,17,17,'#6fae72');rr(c,x+2,416,24,20,4,'#d9805a')
        elif i%2: rr(c,x,384,24,52,8,['#4b9a78','#c8553d','#3f7fb8','#e0a23c'][i%4]);rr(c,x+7,366,10,22,3,'#7a4a33')
        else: rr(c,x,404,30,32,6,'#fffaf0');c.new_path();c.arc(x+32,419,8,-PI/2,PI/2);col(c,'#fffaf0');c.set_line_width(5);c.stroke()
    shadowbox(c,540,600,850,150,10);rr(c,540,600,850,146,8,'#9a5f3e');rr(c,520,578,890,34,10,'#e3b27c')
    for i in range(7): rr(c,562+i*118,626,100,104,6,shade('#9a5f3e',.88))
    rr(c,1180,474,170,106,12,'#c9ced8');rr(c,1196,488,138,34,6,'#3a4152');[ell(c,1214+k*26,505,7,7,['#d6293a','#ffd84d','#5fd394','#ffffff'][k]) for k in range(4)];rr(c,1218,540,30,28,4,'#fffaf0');rr(c,1282,540,30,28,4,'#fffaf0')
    ell(c,650,572,74,12,'#fffaf0');[ell(c,612+k*38,558,20,13,'#d9a05a') for k in range(3)]
    # door
    rr(c,1560,150,270,590,10,'#7a4a33');rr(c,1578,168,234,572,6,'#2f7d6c');rr(c,1606,200,178,300,8,'#cfeaf2' if not night else '#37406e');rr(c,1640,300,110,60,8,'#fffdf7');T(c,'OPEN',1695,342,34,'#2f9e63');ell(c,1600,560,11,11,'#f4d06a')
    for x in(300,560,1360):
        line(c,[(x,0),(x,34)],'#5a4a44',5);poly(c,[(x-40,72),(x+40,72),(x+18,30),(x-18,30)],'#c8453c');ell(c,x,74,24,10,'#fff0b8')
        if night: g=cairo.RadialGradient(x,90,10,x,120,300);g.add_color_stop_rgba(0,1,.9,.6,.32);g.add_color_stop_rgba(1,1,.9,.6,0);c.set_source(g);c.rectangle(x-300,60,600,420);c.fill()
    plant(c,505,752,1.0);plant(c,1475,752,1.0)
    if not night: glow(c,[(100,745),(460,745),(800,1080),(340,1080)],.28)
    vignette(c,.14 if not night else .26)
def cafenight(c):
    cafe(c,True)
    P_=[('Es1',130,1),('Bl1',300,-1),('Pl2',635,1),('Th1',965,-1),('Bl3',1280,-1),('Bl5',1650,1),('Mx1',1820,-1)]
    for i,(n,x,f) in enumerate(P_): person(c,n,x,865,.74,face=f,pose=['eat','rest','open','rest'][i%4],mood=['happy','laugh'][i%2],t=i*.7+.5,legs=False)
    for x in(215,800,1280,1735):
        ell(c,x,858,185,14,'#1c2340',.2);rr(c,x-180,706,360,22,11,'#fff3df');rr(c,x-168,722,336,30,4,'#c8453c')
        for k in range(8): rr(c,x-168+k*42,722,21,30,0,'#fff3df')
        line(c,[(x,752),(x,856)],'#5a4a44',16);line(c,[(x-60,862),(x+60,862)],'#5a4a44',12)
        ell(c,x,704,84,13,'#d8d2c8');ell(c,x,700,74,10,'#c98540');ell(c,x,698,66,8,'#f4c04c');[ell(c,x-40+k*20,698,6,3,'#c8402f') for k in range(5)]
        for q in(-130,130): rr(c,x+q-11,672,22,36,5,'#9fd3de',.95)
def nightsky(c,h=620):
    grad(c,0,0,1920,h,'#26356b','#c77f77');[ell(c,(i*337)%1920,(i*61)%200,2.3,2.3,'#ffffff',.75) for i in range(45)]
def stand(c,y0=250,y1=600,seed=3):
    """seats full of people, simple and small"""
    rr(c,0,y0-34,1920,40,0,'#d8dde6');r=random.Random(seed)
    for k in range(5):
        y=y0+k*(y1-y0)/5;grad(c,0,y,1920,(y1-y0)/5+2,['#4b5a8f','#43528a'][k%2],'#36437a')
        for i in range(34):
            x=i*58+(k%2)*29-10+r.randint(-5,5);yy=y+44
            if r.random()<.12: continue
            s=r.choice(['#f6cfb4','#e2ad84','#c48a5e','#7a4a30','#f5d2b2']);h=r.choice(['#2b1d18','#8a4b2c','#d9b25a','#1f1a22','#a9a9ad']);t_=r.choice(['#1f8a5b','#2f6fc4','#d9604a','#e0a23c','#f3efe6','#8a6fb8','#1f8a5b','#2f6fc4'])
            rr(c,x-20,yy,40,46,14,t_);ell(c,x,yy-12,15,17,s);c.new_path();c.arc(x,yy-15,16,PI,2*PI);c.close_path();col(c,h);c.fill()
    col(c,'#26356b',.28);c.rectangle(0,y0,1920,y1-y0);c.fill()
def lamp(c,x,y):
    line(c,[(x,y),(x,560)],'#8d98b5',12);rr(c,x-74,y-46,148,76,8,'#5d678a')
    for a in range(4):
        for b in range(2): ell(c,x-52+a*35,y-26+b*34,13,13,'#fffbe0')
    g=cairo.RadialGradient(x,y,20,x,y,330);g.add_color_stop_rgba(0,1,1,.86,.5);g.add_color_stop_rgba(1,1,1,.86,0);c.set_source(g);c.rectangle(x-330,max(0,y-330),660,660);c.fill()
def grass(c,y,h):
    grad(c,0,y,1920,h,'#5bb064','#3f9150')
    for i in range(-8,10):
        if i%2: poly(c,[(960+i*150,y),(960+(i+1)*150,y),(960+(i+1)*420,y+h),(960+i*420,y+h)],'#6cc074',.45)
def boards(c,y,words):
    x=0;i=0
    while x<1920:
        rr(c,x,y,384,62,0,['#1d2b45','#fffdf7','#d9541e','#fffdf7','#1f7f8c'][i%5]);T(c,words[i%len(words)],x+192,y+44,38,['#ffd84d','#1d2b45','#ffffff','#1f7f8c','#ffffff'][i%5]);x+=384;i+=1
def field(c):
    """the goal, seen from the field"""
    nightsky(c,420);lamp(c,130,120);lamp(c,1790,120);stand(c,236,520);boards(c,512,['CITY CUP','CAFÉ MONDO','CITY CUP','CITY BANK','GOAL!'])
    grass(c,574,506)
    line(c,[(0,640),(1920,640)],'#ffffff',8,.9);poly(c,[(300,640),(1620,640),(1860,960),(60,960)],'#ffffff',.06);line(c,[(300,640),(60,960),(1860,960),(1620,640)],'#ffffff',8,.85)
    c.save();c.rectangle(430,214,1060,428);c.clip();col(c,'#ffffff',.16);c.paint()
    for i in range(40): line(c,[(430+i*28,214),(430+i*28,642)],'#ffffff',2.2,.6)
    for i in range(17): line(c,[(430,214+i*28),(1490,214+i*28)],'#ffffff',2.2,.6)
    c.restore();line(c,[(430,642),(430,210),(1490,210),(1490,642)],'#c9d0dc',22);line(c,[(428,642),(428,208),(1488,208),(1488,642)],'#ffffff',16)
    vignette(c,.22)
def fieldrun(c): fieldside(c,False)
def fieldside(c,v=True):
    nightsky(c,420);lamp(c,330,130);lamp(c,1590,130);stand(c,250,560,9);boards(c,552,['CAFÉ MONDO','CITY CUP','CITY BANK','CITY CUP','GOAL!'])
    grass(c,614,466);line(c,[(0,690),(1920,690)],'#ffffff',8,.85);c.save();c.translate(960,1010);c.scale(1,.3);c.new_path();c.arc(0,0,620,0,2*PI);c.restore();col(c,'#ffffff',.6);c.set_line_width(8);c.stroke();vignette(c,.2) if v else None
def locker(c):
    room(c,'#dbe4ea','#9fabb5',735);rr(c,0,430,1920,290,0,'#c2cfd8')
    for i in range(9):
        x=60+i*205
        if i in(4,): continue
        shadowbox(c,x,150,180,560);rr(c,x,150,180,560,8,['#2f7d6c','#2a7262'][i%2]);[line(c,[(x+50,190+q*18),(x+130,190+q*18)],'#1c4b40',5) for q in range(4)];rr(c,x+146,420,12,40,4,'#dfe4ea');T(c,str(i+1 if i<4 else i),x+90,330,56,'#ffffff',a=.8)
    shadowbox(c,866,170,210,300);rr(c,866,170,210,300,8,'#fffdf7');rr(c,884,190,174,250,4,'#5bb064');line(c,[(884,315),(1058,315)],'#ffffff',4)
    for x,y,k in((920,240,'#ffd84d'),(1010,250,'#ffd84d'),(965,290,'#ffd84d'),(930,370,'#2f6fc4'),(1020,390,'#2f6fc4')): ell(c,x,y,10,10,k)
    rr(c,120,700,1680,34,8,'#d9a56c');[rr(c,x,734,26,120,4,'#6b7383') for x in(200,700,1220,1700)];vignette(c,.18)
def cab(c):
    """inside the taxi, seen from the front window"""
    grad(c,0,0,1920,1080,'#4a4f5d','#2f333e');rr(c,150,70,1620,560,90,'#22252e');c.save();rr(c,180,96,1560,500,74);c.clip();grad(c,180,96,1560,500,'#9fd8ee','#eef5e6')
    r=random.Random(21);x=180
    while x<1740: w=r.randint(110,190);h=r.randint(160,330);rr(c,x,520-h,w,h,3,r.choice(['#c9dbe2','#dbd0c4','#bfd0d8','#e2c9b8']));[rr(c,x+16+a*40,540-h+b*52,22,30,2,'#ffffff',.8) for a in range((w-20)//40) for b in range(int(h//60))];x+=w+6
    rr(c,180,510,1560,100,0,'#6a707c');c.restore()
    for x in(560,1360): rr(c,x-220,300,440,640,60,'#5b4638');rr(c,x-196,324,392,600,50,'#6e5545');rr(c,x-110,170,220,160,44,'#5b4638')
    vignette(c,.25)
def cabfg(c,t):
    c.save();c.translate(0,math.sin(t*16)*1.5);c.new_path();c.move_to(0,1080);c.line_to(0,900);c.curve_to(400,820,1500,820,1920,900);c.line_to(1920,1080);c.close_path();col(c,'#1d2029');c.fill()
    c.new_path();c.arc(560,960,190,0,2*PI);col(c,'#101218');c.set_line_width(34);c.stroke();ell(c,560,960,52,52,'#101218');line(c,[(390,960),(730,960)],'#101218',26);T(c,'TAXI',560,972,34,'#ffd84d')
    c.restore()

# ---------- lesson 4: Armin's flat, Park Street, the farm ----------
def nightwin(c,x,y,w,h,seed=3):
    rr(c,x-14,y-14,w+28,h+28,10,'#f1e8d8');c.save();c.rectangle(x,y,w,h);c.clip();grad(c,x,y,w,h,'#1d2747','#4a5580');r=random.Random(seed);q=x
    while q<x+w:
        ww=r.randint(50,95);hh=r.randint(int(h*.3),int(h*.7));rr(c,q,y+h-hh,ww,hh+4,0,'#2b3560')
        for a in range(ww//24):
            for b in range(hh//32): rr(c,q+8+a*24,y+h-hh+12+b*32,11,16,1,'#ffd98a',.85 if r.random()<.4 else .1)
        q+=ww+4
    c.restore();line(c,[(x+w/2,y),(x+w/2,y+h)],'#f1e8d8',10);rr(c,x-26,y+h+10,w+52,18,5,'#d9ccb4')
def lampglow(c,x,y,r_,a=.45):
    g=cairo.RadialGradient(x,y,10,x,y,r_);g.add_color_stop_rgba(0,1,.88,.6,a);g.add_color_stop_rgba(1,1,.88,.6,0);c.set_source(g);c.rectangle(x-r_,y-r_,2*r_,2*r_);c.fill()
def flat(c):
    room(c,'#c9b8a2','#9a6a4a',735);rr(c,0,560,1920,160,0,'#a8947e',.5)
    nightwin(c,150,140,470,350);poly(c,[(92,106),(176,106),(150,520),(92,520)],'#b5533f');poly(c,[(594,106),(678,106),(678,520),(620,520)],'#b5533f');rr(c,76,92,618,20,8,'#7a4a33')
    shelf(c,820,300,430,seed=5);shelf(c,820,430,430,seed=11)
    shadowbox(c,1330,190,190,240);rr(c,1330,190,190,240,6,'#7a4a33');rr(c,1346,206,158,208,2,'#cfe6ee');poly(c,[(1346,414),(1400,300),(1440,350),(1470,310),(1504,414)],'#6a9a78');ell(c,1466,250,20,20,'#ffe07a')
    rr(c,1620,150,230,590,8,'#6b4a34');rr(c,1636,166,198,572,4,'#8f6247');rr(c,1656,196,158,220,4,'#7d5439');rr(c,1656,440,158,260,4,'#7d5439');ell(c,1654,470,11,11,'#f4d06a')
    ell(c,430,905,520,34,'#1c2340',.16);rr(c,60,600,700,190,50,'#3f6f86');rr(c,90,720,640,120,30,'#4b8199');rr(c,40,680,90,190,36,'#38657a');rr(c,690,680,90,190,36,'#38657a');rr(c,180,640,120,96,24,'#e0a23c')
    line(c,[(860,880),(860,560)],'#4a3a34',10);ell(c,860,884,60,10,'#4a3a34');poly(c,[(790,570),(930,570),(896,470),(824,470)],'#ffe6ae');lampglow(c,860,540,520,.42)
    plant(c,1560,752,1.0);vignette(c,.3)
def housefront(c,x,y,w,h,wall,lit,seed):
    rr(c,x,y,w,h,2,wall);rr(c,x-10,y-14,w+20,26,4,shade(wall,.75));r=random.Random(seed)
    for a in range(int(w//150)):
        for b in range(int(h//175)):
            X=x+40+a*150;Y=y+50+b*170
            if Y>y+h-150: continue
            on=r.random()<lit;rr(c,X-7,Y-7,94,124,4,shade(wall,1.35));rr(c,X,Y,80,110,2,'#ffd98a' if on else '#2a3357');line(c,[(X+40,Y),(X+40,Y+110)],shade(wall,1.35),5)
def parkstreet(c):
    grad(c,0,0,1920,730,'#1a2342','#4b4f78')
    housefront(c,-60,130,470,560,'#5a4a66',.35,2);housefront(c,1500,170,480,520,'#4a5674',.3,6);housefront(c,420,40,1070,650,'#8a4f48',.22,9)
    # the door of number 14
    rr(c,810,330,300,366,8,'#d8c9b2');rr(c,832,352,256,344,4,'#23443f');rr(c,850,372,102,180,4,'#2f5a53');rr(c,968,372,102,180,4,'#2f5a53');rr(c,850,570,102,110,4,'#2f5a53');rr(c,968,570,102,110,4,'#2f5a53');ell(c,960,560,9,9,'#f4d06a')
    rr(c,904,288,112,60,10,'#1d2b45');T(c,'14',960,332,46,'#ffd84d');rr(c,1136,440,66,140,8,'#c9ced8');[ell(c,1169,468+q*42,13,13,'#f4d06a') for q in range(3)]
    ell(c,1170,372,20,26,'#fff0b8');lampglow(c,1170,376,280,.5);rr(c,760,690,400,26,4,'#b8ab98');rr(c,730,712,460,24,4,'#a89b88')
    rr(c,0,724,1920,70,0,'#5d6180');rr(c,0,790,1920,290,0,'#30364f');rr(c,0,786,1920,10,0,'#8d8fa8')
    for x,w in((960,330),(330,170),(1650,190)): c.save();c.translate(x,890);c.scale(1,.28);lampglow(c,0,0,w,.3);c.restore()
    for x in(300,1640): line(c,[(x,760),(x,300)],'#22273c',14);rr(c,x-34,250,68,64,12,'#ffe9a8');lampglow(c,x,290,300,.5)
    for x,y,w in((420,900,150),(1280,960,190),(860,1020,130)): ell(c,x,y,w,14,'#6f7aa3',.5)
    rr(c,1230,92,250,62,8,'#1f5f8c');T(c,'PARK STREET',1355,134,33,'#ffffff');vignette(c,.3)
def kitchen(c):
    room(c,'#e6cfa6','#a8744c',735)
    for i in range(0,1920,120): line(c,[(i,0),(i,720)],'#cdb287',4)
    nightwin(c,760,130,400,300,8);c.save();c.rectangle(760,130,400,300);c.clip();grad(c,760,130,400,300,'#1d2747','#4a5580');[ell(c,790+(k*97)%350,150+(k*41)%110,2.5,2.5,'#ffffff',.8) for k in range(16)];ell(c,860,440,240,90,'#26402f');ell(c,1100,450,220,120,'#2d4a36');c.restore();line(c,[(960,130),(960,430)],'#f1e8d8',10);rr(c,120,470,640,270,10,'#7d9a6a');rr(c,100,448,680,30,8,'#efe0c2');[rr(c,144+q*204,500,184,220,6,'#8fae7a') for q in range(3)];shelf(c,150,280,520,seed=7)
    rr(c,1300,220,420,510,10,'#c9ced8');rr(c,1330,250,360,200,8,'#dfe4ea');rr(c,1330,470,360,230,8,'#dfe4ea');lampglow(c,960,80,700,.35);vignette(c,.25)
def farm(c):
    grad(c,0,0,1920,640,'#8fd0f0','#fdf3d6');ell(c,1560,170,78,78,'#ffe07a');lampglow(c,1560,170,420,.6);cloud(c,300,130,1.3);cloud(c,960,90,1.0)
    c.new_path();c.move_to(0,560);c.curve_to(400,420,800,560,1100,500);c.curve_to(1400,440,1700,520,1920,470);c.line_to(1920,760);c.line_to(0,760);c.close_path();col(c,'#8cc97c');c.fill()
    for i in range(9): line(c,[(1180+i*90,500-(i%3)*6),(1060+i*110,640)],'#d9b84a',12,.8)
    # barn
    poly(c,[(170,330),(390,190),(610,330)],'#7a2f2a');rr(c,190,328,400,310,0,'#c8453c');rr(c,310,430,160,208,4,'#7a2f2a');line(c,[(314,434),(466,634)],'#f3e3d3',9);line(c,[(466,434),(314,634)],'#f3e3d3',9);rr(c,310,430,160,208,4);col(c,'#f3e3d3');c.set_line_width(9);c.stroke();rr(c,356,262,70,60,6,'#f3e3d3')
    grad(c,0,630,1920,450,'#86c678','#5fa65c')
    for x in range(660,1920,130): rr(c,x,560,18,110,4,'#efe3cf');
    rr(c,650,580,1290,16,4,'#efe3cf');rr(c,650,622,1290,16,4,'#efe3cf')
    # flags over the party
    for x0,x1,y in((640,1280,250),(1280,1920,260)):
        c.new_path();c.move_to(x0,y);c.curve_to(x0+200,y+80,x1-200,y+80,x1,y);col(c,'#8a6246');c.set_line_width(5);c.stroke()
        for q in range(11): u=(q+.5)/11;X=x0+(x1-x0)*u;Y=y+240*u*(1-u);poly(c,[(X-22,Y),(X+22,Y),(X,Y+46)],['#ffffff','#f6b7c4','#ffd84d','#9fd3de'][q%4])
    for x in(640,1280,1912): line(c,[(x,240),(x,660)],'#8a6246',14)
    r=random.Random(4)
    for i in range(70): x,y=r.randint(0,1920),r.randint(690,1070);ell(c,x,y,7,7,r.choice(['#ffffff','#ffd84d','#f6b7c4']));ell(c,x,y,3,3,'#f2a33a')
    vignette(c,.08)

# ---------- lesson 5: the place for the family photo, Mary's room, Park Street by day, Mr Black's flat ----------
def photoplain(c): photoplace(c,False)
def photoplace(c,full=True):
    grad(c,0,0,1920,640,'#7cc6ee','#fdf0cf');cloud(c,330,120,1.3);cloud(c,1450,90,1.1);cloud(c,1000,200,.8)
    c.new_path();c.move_to(0,520);c.curve_to(300,430,700,560,1050,470);c.curve_to(1350,400,1650,520,1920,450);c.line_to(1920,760);c.line_to(0,760);c.close_path();col(c,'#93cf83');c.fill()
    for x,s,g in((90,1.25,'#5fa365'),(250,.95,'#6fae72'),(1700,1.0,'#6fae72'),(1850,1.3,'#5fa365')): tree(c,x,640,s,g)
    grad(c,0,620,1920,460,'#8bcb7b','#5fa65c')
    for x in range(330,1640,118): rr(c,x,560,16,96,4,'#f4ead8')
    rr(c,320,578,1290,14,4,'#f4ead8');rr(c,320,616,1290,14,4,'#f4ead8')
    # flower arch in the middle
    if full: c.new_path();c.move_to(700,850);c.line_to(700,330);c.curve_to(700,70,1220,70,1220,330);c.line_to(1220,850);col(c,'#8a6246');c.set_line_width(20);c.stroke()
    r=random.Random(12)
    for i in range(120 if full else 0):
        u=i/119
        if u<.32: x,y=700,850-u/.32*520
        elif u>.68: x,y=1220,330+(u-.68)/.32*520
        else: a=PI-(u-.32)/.36*PI;x,y=960+math.cos(a)*260,330-math.sin(a)*196
        x+=r.uniform(-20,20);y+=r.uniform(-16,16);ell(c,x,y,21,13,r.choice(['#4f9a5a','#5fae66']),1,r.random()*3)
        if i%2: k=r.choice(['#ffffff','#f6b7c4','#ffd84d','#f09aae']);[ell(c,x+math.cos(q*1.257)*9,y+math.sin(q*1.257)*9,8,8,k) for q in range(5)];ell(c,x,y,6,6,'#f2a33a')
    for x,s in((350,"LIAM'S FAMILY"),(1570,"HANNA'S FAMILY")) if full else ():
        for q in(-170,170): line(c,[(x+q,300),(x+q,640)],'#a9764c',14)
        rr(c,x-230,246,460,104,14,'#1c2340',.18);rr(c,x-230,238,460,104,14,'#fffdf7');rr(c,x-220,248,440,84,8,'#f6e6cf');T(c,s,x,306,46,'#7a3f2a')
    # white chairs on Hanna's side
    for x in(1390,1570,1750) if full else ():
        ell(c,x,892,80,10,'#1c2340',.16)
        for q in(-46,46): line(c,[(x+q,780),(x+q*1.1,890)],'#efe9dd',11)
        rr(c,x-56,600,112,150,18);col(c,'#fbf8f2');c.set_line_width(13);c.stroke();[line(c,[(x+q,612),(x+q,745)],'#fbf8f2',9) for q in(-24,0,24)];rr(c,x-66,762,132,26,10,'#ffffff')
    for i in range(80): x,y=r.randint(0,1920),r.randint(700,1070);ell(c,x,y,7,7,r.choice(['#ffffff','#ffd84d','#f6b7c4']));ell(c,x,y,3,3,'#f2a33a')
    vignette(c,.08)
def maryroom(c):
    room(c,'#f0d3b4','#a9704a',760);rr(c,0,560,1920,190,0,'#e2bd97',.6);window(c,250,130,360,360,'#f6c58a');poly(c,[(196,96),(286,96),(262,540),(196,540)],'#8a4f6a');poly(c,[(574,96),(664,96),(664,540),(598,540)],'#8a4f6a');rr(c,180,82,500,20,8,'#6b3d50')
    shelf(c,1230,300,440,seed=14);shelf(c,1230,440,440,seed=22);plant(c,1780,764,1.4);plant(c,90,764,1.1);lampglow(c,960,120,800,.25);rr(c,760,150,300,220,8,'#7a4a33');rr(c,776,166,268,188,3,'#cfe6ee');rr(c,776,280,268,74,0,'#8cc97c');rr(c,860,230,100,80,2,'#c8553d');poly(c,[(848,234),(910,190),(972,234)],'#7a2f2a');vignette(c,.2)
def parkday(c):
    grad(c,0,0,1920,730,'#8fd0f0','#fdf3da');cloud(c,1380,90,1.0);ell(c,1500,70,46,46,'#ffe07a')
    housefront(c,-60,130,470,560,'#a98a9a',.0,2);housefront(c,1500,170,480,520,'#8f9fc0',.0,6);housefront(c,420,40,1070,650,'#c0705f',.0,9)
    rr(c,810,330,300,366,8,'#f1e6d2');rr(c,832,352,256,344,4,'#2f5f56');[rr(c,x,y,102,h,4,'#3d756a') for x in(850,968) for y,h in((372,180),(570,110))];ell(c,960,560,9,9,'#f4d06a')
    rr(c,904,288,112,60,10,'#1d2b45');T(c,'14',960,332,46,'#ffd84d');rr(c,1136,440,66,140,8,'#dfe4ea');[ell(c,1169,468+q*42,13,13,'#f4d06a') for q in range(3)];rr(c,760,690,400,26,4,'#e0d6c4');rr(c,730,712,460,24,4,'#cfc4b0')
    rr(c,0,724,1920,70,0,'#d3d0c6');rr(c,0,790,1920,290,0,'#767d8a');rr(c,0,786,1920,10,0,'#f1ede2')
    for x in(300,1640): line(c,[(x,760),(x,300)],'#4a5160',14);rr(c,x-34,250,68,64,12,'#f3efe2')
    tree(c,600,752,.95);tree(c,1330,752,1.0);rr(c,1230,92,250,62,8,'#1f5f8c');T(c,'PARK STREET',1355,134,33,'#ffffff');vignette(c,.1)
def hallway(c):
    """inside 14 Park Street, Mr Black's door"""
    room(c,'#d6dfd0','#9c7a5c',800);rr(c,0,560,1920,240,0,'#7f9a86');rr(c,0,548,1920,16,0,'#5f7a68')
    rr(c,1060,120,480,690,10,'#5d4030');rr(c,1086,146,428,664,4,'#7a4a33');[rr(c,x,y,166,h,6,'#8c5a40') for x in(1116,1318) for y,h in((190,250),(480,290))];ell(c,1470,470,17,17,'#f4d06a')
    rr(c,1200,214,200,70,8,'#f4d06a');T(c,'BLACK',1300,264,46,'#5d4030');ell(c,1610,430,30,30,'#dfe4ea');ell(c,1610,430,16,16,'#d6293a')
    for i in range(7): rr(c,-40+i*70,740-i*78,520-i*70,84,0,shade('#b98a5c',1-.03*i))
    line(c,[(20,640),(470,130)],'#6b4a34',18);[line(c,[(40+i*70,630-i*76),(40+i*70,745-i*78)],'#6b4a34',9) for i in range(6)]
    window(c,640,170,260,300);plant(c,960,806,1.1);line(c,[(960,0),(960,60)],'#5a4a44',5);poly(c,[(910,104),(1010,104),(990,56),(930,56)],'#ffe6ae');lampglow(c,960,110,460,.35);vignette(c,.2)
def blackroom(c):
    room(c,'#b9c8d0','#8a6248',760)
    for x in range(0,1920,96): rr(c,x,0,46,744,0,'#adbfc9',.55)
    window(c,160,150,320,340);shelf(c,1360,250,430,seed=31);shelf(c,1360,390,430,seed=36)
    shadowbox(c,700,120,440,300);rr(c,700,120,440,300,8,'#6b4a34');rr(c,722,142,396,256,3,'#a9d8ea');rr(c,722,300,396,98,0,'#3f7fa8');poly(c,[(800,300),(1040,300),(1010,340),(830,340)],'#c8553d');rr(c,880,250,90,50,3,'#ffffff');rr(c,905,214,22,40,3,'#1d2b45');cloud(c,1040,190,.6)
    ell(c,960,968,620,40,'#1c2340',.14);rr(c,40,560,420,250,44,'#7a5a6a');rr(c,20,650,90,170,34,'#6b4d5c');rr(c,390,650,90,170,34,'#6b4d5c');plant(c,1830,770,1.2);vignette(c,.24)
# ---- lesson 6: the train station and the Lost and Found office ----
def soft(c,x,y,rx,ry,a=.18): ell(c,x,y,rx,ry,'#10182c',a*.5);ell(c,x,y,rx*.82,ry*.8,'#10182c',a*.5)
def carton(c,x,y,w,h,cl='#c99a63',tape=True,open_=False,lab=True):
    """storage box, base at y, x is the middle"""
    d=h*.16;poly(c,[(x-w/2,y-h),(x+w/2,y-h),(x+w/2-w*.07,y-h-d),(x-w/2+w*.07,y-h-d)],shade(cl,1.12) if not open_ else shade(cl,.55))
    grad(c,x-w/2,y-h,w,h,cl,shade(cl,.86));rr(c,x-w/2,y-h,w,max(2,h*.05),0,shade(cl,.8))
    if open_:
        poly(c,[(x-w/2,y-h),(x-w/2+w*.07,y-h-d),(x-w/2-w*.12,y-h-d*2.1),(x-w/2-w*.18,y-h-d*1.1)],shade(cl,1.1));poly(c,[(x+w/2,y-h),(x+w/2-w*.07,y-h-d),(x+w/2+w*.12,y-h-d*2.1),(x+w/2+w*.18,y-h-d*1.1)],shade(cl,1.1))
    elif tape: rr(c,x-w*.07,y-h,w*.14,h*.34,0,shade(cl,1.18),.8)
    if lab: rr(c,x-w*.36,y-h*.42,w*.3,h*.24,2,'#fffaf0');rr(c,x-w*.33,y-h*.35,w*.22,h*.035,0,'#8a93a8');rr(c,x-w*.33,y-h*.28,w*.15,h*.035,0,'#8a93a8')
def traincar(c,x,y,w=1500,s=1,door=1,cl='#2f6f9f',n=5,win=None):
    """side of a train, wheels on y, left edge x. door: 1 closed, 0 open. win: list of functions for the windows"""
    c.save();c.translate(x,y);c.scale(s,s);grad(c,0,-560,w,500,'#f4f1ea','#d9d6cc');rr(c,0,-585,w,40,18,'#8b94a3');rr(c,0,-190,w,130,0,cl);rr(c,0,-204,w,14,0,'#ffd84d');rr(c,0,-70,w,40,0,'#2a2f3a')
    for q in range(int(w//330)): X=110+q*330;ell(c,X,-22,42,42,'#1b1f28');ell(c,X,-22,22,22,'#8b94a3')
    for i in range(n):
        X=60+i*(w-120)/n;W_=(w-120)/n-50
        if i==n-1:
            rr(c,X+10,-505,W_-10,450,12,shade(cl,.9));g=(1-door)*(W_-50)
            rr(c,X+22,-493,W_-34,430,8,'#20293a');c.save();c.rectangle(X+22,-493,W_-34,430);c.clip();rr(c,X+22-g,-493,(W_-34)/2-2,430,6,shade(cl,1.1));rr(c,X+22+(W_-34)/2+2+g,-493,(W_-34)/2,430,6,shade(cl,1.1));[rr(c,X+22+q*(W_-34)/2+18+(g if q else -g),-460,(W_-34)/2-36,210,10,'#a9d3e2') for q in(0,1)];c.restore()
        else:
            rr(c,X-10,-480,W_+20,250,22,'#8b94a3');rr(c,X,-470,W_,230,16,'#7fb4cb');c.save();rr(c,X,-470,W_,230,16);c.clip();grad(c,X,-470,W_,230,'#9fcbdc','#5f93ab')
            if win and win[i]: win[i](X,W_)
            else: poly(c,[(X+20,-240),(X+110,-470),(X+170,-470),(X+80,-240)],'#ffffff',.18)
            c.restore()
    for q in range(1,n): X=60+q*(w-120)/n-27;line(c,[(X,-540),(X,-70)],'#bdb9ad',3)
    c.restore()
def station(c,train=True):
    grad(c,0,0,1920,740,'#e9dfcd','#d8c9b0')
    # glass roof and arches with the platform behind
    for i in range(5):
        x=20+i*384;c.save();c.new_path();c.move_to(x,690);c.line_to(x,330);c.curve_to(x,90,x+330,90,x+330,330);c.line_to(x+330,690);c.close_path();c.clip();grad(c,x,80,330,610,'#a9d6ea','#eaf4f0');cloud(c,x+120+i*22,200,.7)
        r=random.Random(i+3);q=x
        while q<x+330: ww=r.randint(44,80);hh=r.randint(60,180);rr(c,q,470-hh,ww,hh+40,0,['#a9c6cf','#97b8c4','#bcd2d5'][r.randint(0,2)]);[rr(c,q+8+a*18,480-hh+b*26,9,14,1,'#e8f2f2',.8) for a in range(ww//20) for b in range(hh//30)];q+=ww
        rr(c,x,500,330,200,0,'#b7b2a8');c.restore()
    if train:
        c.save();c.new_path()
        for i in range(5): x=20+i*384;c.rectangle(x,330,330,345)
        c.clip();traincar(c,-40,712,2100,.62,n=9);c.restore()
    for i in range(5):
        x=20+i*384;c.new_path();c.move_to(x,690);c.line_to(x,330);c.curve_to(x,90,x+330,90,x+330,330);c.line_to(x+330,690);col(c,'#8a6a4a');c.set_line_width(16);c.stroke();line(c,[(x+165,152),(x+165,690)],'#8a6a4a',7);line(c,[(x,330),(x+330,330)],'#8a6a4a',7)
        for a in(.25,.5,.75): an=PI+a*PI;line(c,[(x+165,330),(x+165+math.cos(an)*158,330+math.sin(an)*172)],'#8a6a4a',5)
    for i in range(6): x=-34+i*384;rr(c,x,120,50,590,6,'#cbb795');rr(c,x-10,108,70,26,6,'#b59f7b');rr(c,x-10,676,70,30,4,'#b59f7b');rr(c,x+36,134,14,542,0,'#10182c',.08)
    rr(c,0,0,1920,96,0,'#c2ad89');rr(c,0,88,1920,12,0,'#a58d68')
    # clock and board
    rr(c,640,24,640,150,14,'#1c2536');rr(c,652,36,616,126,8,'#101827');T(c,'TRAINS',750,86,40,'#ffd84d');rr(c,672,104,150,34,4,'#26324a');T(c,'THE SEA',1040,86,40,'#ffffff');T(c,'THE CITY',1040,142,34,'#8fa0bd')
    # shop on the left side, bench, floor
    grad(c,0,706,1920,374,'#cfc3b0','#a99a83')
    for i in range(-6,24): line(c,[(960+(i-8)*130,708),(960+(i-8)*340,1080)],'#b8aa93',3,.8)
    for y in(752,824,930): line(c,[(0,y),(1920,y)],'#b8aa93',3,.8)
    rr(c,0,700,1920,10,0,'#9a8765');glow(c,[(200,710),(560,710),(980,1080),(420,1080)],.26);glow(c,[(1000,710),(1330,710),(1900,1080),(1400,1080)],.22)
    for x in(250,1650):
        soft(c,x,806,170,14);rr(c,x-160,716,320,20,8,'#8a5a3c');rr(c,x-160,640,320,16,6,'#8a5a3c');rr(c,x-160,668,320,16,6,'#8a5a3c');[line(c,[(x+q,640),(x+q,800)],'#4a5160',9) for q in(-130,130)]
    crowd(c,[36,1886],728,.5,21);vignette(c,.2)
def racks(c,x,w,y0,y1,rows,seed=1,back='#6f7f86',blue=None,obj=None):
    """shelves full of lost things"""
    r=random.Random(seed);rr(c,x,y0,w,y1-y0,4,shade(back,.62));h=(y1-y0)/rows
    for k in range(rows):
        y=y0+(k+1)*h;q=x+12
        while q<x+w-30:
            bw=min(r.randint(54,104),x+w-12-q);bh=r.uniform(.42,.72)*h;t_=r.random()
            if bw<40: break
            if t_<.62: carton(c,q+bw/2,y-6,bw,bh,r.choice(['#c99a63','#b98a56','#d3a870','#a98f72','#8fa39a','#b7746a']))
            elif t_<.72: rr(c,q+6,y-6-bh*.7,bw-12,bh*.7,10,r.choice(['#7a3f5a','#3f5f8a','#4b7a5a','#a8553d']));c.new_path();c.arc(q+bw/2,y-6-bh*.7,bw*.2,PI,2*PI);col(c,'#3a3040');c.set_line_width(5);c.stroke()
            elif t_<.80: ell(c,q+bw/2,y-6-bh*.4,bh*.38,bh*.38,'#5d4030');ell(c,q+bw/2,y-6-bh*.4,bh*.31,bh*.31,'#fff8e8');line(c,[(q+bw/2,y-6-bh*.4),(q+bw/2,y-6-bh*.64)],'#1d2b45',4);line(c,[(q+bw/2,y-6-bh*.4),(q+bw/2+bh*.16,y-6-bh*.4)],'#1d2b45',4)
            elif t_<.88: [rr(c,q+4+i*13,y-6-bh*(.6+.1*(i%3)),11,bh*(.6+.1*(i%3)),2,['#c8553d','#3f7fb8','#e0a23c','#4b9a78'][i%4]) for i in range(int((bw-6)//13))]
            elif t_<.94: rr(c,q+8,y-6-bh*.6,bw-16,bh*.6,3,'#8a5a3c');rr(c,q+15,y-6-bh*.54,bw-30,bh*.48,1,'#cfe0e4');ell(c,q+bw/2,y-6-bh*.3,bh*.12,bh*.13,'#e2ad84')
            else: line(c,[(q+bw/2,y-8),(q+bw/2,y-6-bh*1.0)],r.choice(['#d6293a','#2f6fc4','#2f9e63']),13);c.new_path();c.arc(q+bw/2+9,y-6-bh,9,PI,2*PI);col(c,'#5d4030');c.set_line_width(6);c.stroke()
            q+=bw+r.randint(4,16)
        rr(c,x,y-6,w,13,2,back);rr(c,x,y+7,w,10,0,'#10182c',.22)
    for q in(x,x+w-14): rr(c,q,y0-10,14,y1-y0+16,3,shade(back,1.12))
def lostfront(c):
    """the office from outside"""
    grad(c,0,0,1920,760,'#dfd2ba','#cbb998');grad(c,0,760,1920,320,'#bfb29d','#988a74');[line(c,[(960+(i-8)*130,762),(960+(i-8)*330,1080)],'#a99b85',3) for i in range(-6,24)]
    for y in range(90,760,84):
        for x in range(-60,1920,168): rr(c,x+(84 if (y//84)%2 else 0),y,162,78,3,'#d3c4a6',.45)
    rr(c,560,150,1180,620,14,'#3f5f57');rr(c,590,300,560,330,8,'#263c38');c.save();c.rectangle(604,314,532,302);c.clip();grad(c,604,314,532,302,'#f3dca6','#c9a368');racks(c,600,260,300,600,3,5);racks(c,880,262,300,600,3,9);c.restore();rr(c,570,626,600,34,6,'#c99a63');line(c,[(870,314),(870,616)],'#263c38',10)
    rr(c,1220,270,360,500,8,'#263c38');rr(c,1238,288,324,482,4,'#5f8579');rr(c,1268,322,264,230,6,'#f3dca6');c.save();c.rectangle(1268,322,264,230);c.clip();racks(c,1270,260,330,600,2,14);c.restore();rr(c,1318,420,164,64,6,'#fffaf0');T(c,'OPEN',1400,466,42,'#2f9e63');ell(c,1266,600,13,13,'#f4d06a')
    rr(c,620,60,1060,150,18,'#1c2536');rr(c,634,74,1032,122,12,'#22304f');T(c,'LOST AND FOUND',1150,162,96,'#ffd84d')
    for x in(700,1600): lampglow(c,x,230,260,.35)
    rr(c,90,200,330,430,8,'#8a6a4a');rr(c,106,216,298,398,3,'#7fc0da');rr(c,106,470,298,144,0,'#2f7fa8');ell(c,330,290,40,40,'#ffe07a');poly(c,[(106,520),(260,500),(404,530),(404,614),(106,614)],'#f0d9a0');T(c,'THE SEA',255,275,50,'#ffffff')
    soft(c,1650,800,90,12);plant(c,1660,800,1.2);vignette(c,.22)
def lostoffice(c):
    """behind the desk: shelves up to the ceiling and a way into the long room"""
    grad(c,0,0,1920,760,'#e4d3b0','#cdb78d');grad(c,0,760,1920,320,'#a87a54','#7d583b');[line(c,[(960+(i-8)*120,762),(960+(i-8)*320,1080)],'#946a48',3) for i in range(-6,24)]
    racks(c,60,560,70,744,5,3);racks(c,640,330,70,744,5,8);racks(c,1500,400,70,744,5,17)
    # opening to the long room
    rr(c,1000,60,470,700,8,'#5d4a38');c.save();c.rectangle(1022,84,426,676);c.clip();c.translate(1022,84);c.scale(426/1080*1.02,676/1080);c.translate(-420,0);longroom(c);c.restore();rr(c,1022,84,426,676,0,'#1a1430',.18)
    for x in(420,1235): line(c,[(x,0),(x,30)],'#4a3a34',5);poly(c,[(x-62,74),(x+62,74),(x+24,28),(x-24,28)],'#2f5f56');ell(c,x,76,34,10,'#fff0b8');lampglow(c,x,90,460,.38)
    vignette(c,.26)
def longroom(c):
    """one long room with shelves on both sides, drawn in perspective; vanishing point 960,430"""
    vx,vy=960,430;col(c,'#6b5a48');c.paint();p=lambda x,y,z:(vx+(x-vx)/z,vy+(y-vy)/z);Z=[1,1.28,1.65,2.15,2.9,4.0,5.6]
    poly(c,[p(-300,1130,1),p(2220,1130,1),p(2220,1130,5.6),p(-300,1130,5.6)],'#9a6f4c');poly(c,[p(-300,-320,1),p(2220,-320,1),p(2220,-320,5.6),p(-300,-320,5.6)],'#cdbb98')
    for q in range(-300,2221,180): line(c,[p(q,1130,1),p(q,1130,5.6)],'#83593b',3)
    a,b=p(-300,-320,5.6),p(2220,1130,5.6);grad(c,a[0],a[1],b[0]-a[0],b[1]-a[1],'#e6cf9c','#b89a68')
    for sg,X0 in((-1,-300),(1,2220)):
        for k in range(len(Z)-1):
            z0,z1=Z[k],Z[k+1];r=random.Random(k*7+(3 if sg>0 else 40));poly(c,[p(X0,-250,z0),p(X0,-250,z1),p(X0,1130,z1),p(X0,1130,z0)],shade('#4d5a60',1+.06*k))
            for row in range(5):
                yb=-250+(row+1)*276
                n=3
                for i in range(n):
                    u0,u1=i/n+.03,(i+1)/n-.03;za,zb=z0+(z1-z0)*u0,z0+(z1-z0)*u1;h=r.uniform(120,205);cl=r.choice(['#c99a63','#b98a56','#d3a870','#8fa39a','#b7746a','#7a8fb0','#c9a24a','#a98f72','#6f9a86']);X=X0-sg*r.uniform(40,70)
                    poly(c,[p(X0,yb-h,za),p(X,yb-h,za),p(X,yb,za),p(X0,yb,za)],shade(cl,.72));poly(c,[p(X,yb-h,za),p(X,yb-h,zb),p(X,yb,zb),p(X,yb,za)],shade(cl,.92+.03*k))
                    if row>1: poly(c,[p(X0,yb-h,za),p(X,yb-h,za),p(X,yb-h,zb),p(X0,yb-h,zb)],shade(cl,1.15))
                    if r.random()<.6: m0,m1=za+(zb-za)*.25,za+(zb-za)*.7;poly(c,[p(X,yb-h*.6,m0),p(X,yb-h*.6,m1),p(X,yb-h*.28,m1),p(X,yb-h*.28,m0)],'#fffaf0',.9)
                X=X0-sg*84;poly(c,[p(X,yb,z0),p(X,yb,z1),p(X,yb+18,z1),p(X,yb+18,z0)],'#93a3aa');poly(c,[p(X0,yb,z0),p(X,yb,z0),p(X,yb,z1),p(X0,yb,z1)],'#7f8f96')
            X=X0-sg*84;poly(c,[p(X,-250,z0),p(X-sg*26,-250,z0),p(X-sg*26,1130,z0),p(X,1130,z0)],'#a9b7bc')
    for z in(1.45,2.5,4.4): x,y=p(960,-290,z);w=150/z;poly(c,[(x-w,y+44/z),(x+w,y+44/z),(x+w*.4,y-20/z),(x-w*.4,y-20/z)],'#2f5f56');line(c,[(x,y-60/z),(x,y-20/z)],'#4a3a34',6/z);ell(c,x,y+46/z,w*.6,14/z,'#fff0b8');lampglow(c,x,y+70/z,620/z,.34)
    vignette(c,.3)
def platform(c):
    """the platform without the train"""
    grad(c,0,0,1920,560,'#a5d8ee','#f6efdc');cloud(c,350,150,1.2);cloud(c,1350,110,1.0);r=random.Random(8);q=0
    while q<1920: ww=r.randint(90,170);hh=r.randint(90,260);rr(c,q,560-hh,ww,hh+40,0,['#b3cbd2','#a0bcc6','#c6d6d8'][r.randint(0,2)]);[rr(c,q+14+a*30,580-hh+b*40,14,22,1,'#eef5f5',.8) for a in range(ww//34) for b in range(hh//44)];q+=ww+4
    rr(c,0,560,1920,250,0,'#8f8a80');[rr(c,x,700,60,20,2,'#6b5a4a') for x in range(0,1920,96)];rr(c,0,688,1920,12,0,'#c9ced8')
    rr(c,0,0,1920,64,0,'#5f6f7a');rr(c,0,60,1920,14,0,'#43505a')
    grad(c,0,800,1920,280,'#cdc4b6','#a49a8a');rr(c,0,790,1920,16,0,'#e8e0d2');rr(c,0,824,1920,22,0,'#ffd84d');[line(c,[(960+(i-8)*150,850),(960+(i-8)*330,1080)],'#b5ab9b',3) for i in range(-6,24)];line(c,[(0,940),(1920,940)],'#b5ab9b',3);vignette(c,.14)

# ---------- lesson 7: at the doctor's ----------
def tiles_(c,fy,a='#d3dcda',b='#aebbb9',ln='#bcc8c6'):
    grad(c,0,fy,1920,1080-fy,a,b)
    for i in range(-8,26): line(c,[(960+(i-8)*130,fy+2),(960+(i-8)*350,1080)],ln,3,.8)
    y=fy;k=26
    while y<1080: line(c,[(0,y),(1920,y)],ln,3,.8);y+=k;k*=1.45
def wallpic(c,x,y,w,h,kind):
    shadowbox(c,x,y,w,h,8);rr(c,x,y,w,h,8,'#ffffff');rr(c,x+10,y+10,w-20,h-20,4,{'heart':'#fbe3e0','apple':'#e5f2dc','eye':'#e3eef8','walk':'#fdf0cf'}[kind]);X,Y=x+w/2,y+h/2;s=w/200
    if kind=='heart': c.save();c.translate(X,Y);c.scale(s*1.1,s*1.1);c.new_path();c.move_to(0,56);c.curve_to(-100,-20,-50,-88,0,-36);c.curve_to(50,-88,100,-20,0,56);c.close_path();col(c,'#d6394a');c.fill();line(c,[(-60,0),(-22,0),(-8,-26),(10,26),(22,0),(60,0)],'#ffffff',7);c.restore()
    if kind=='apple': ell(c,X-20*s,Y+12*s,38*s,46*s,'#c8402f');ell(c,X+20*s,Y+12*s,38*s,46*s,'#d6493a');line(c,[(X,Y-24*s),(X+8*s,Y-54*s)],'#6b4a34',8*s);ell(c,X+28*s,Y-48*s,22*s,10*s,'#4f9a5b',1,-.4)
    if kind=='eye': c.new_path();c.move_to(X-70*s,Y);c.curve_to(X-30*s,Y-52*s,X+30*s,Y-52*s,X+70*s,Y);c.curve_to(X+30*s,Y+52*s,X-30*s,Y+52*s,X-70*s,Y);c.close_path();col(c,'#ffffff');c.fill();ell(c,X,Y,30*s,30*s,'#3f7fb8');ell(c,X,Y,14*s,14*s,'#1d2b45');ell(c,X+8*s,Y-9*s,6*s,6*s,'#ffffff')
    if kind=='walk': ell(c,X+8*s,Y-58*s,17*s,17*s,'#2f8f9f');line(c,[(X+4*s,Y-34*s),(X-2*s,Y+14*s)],'#2f8f9f',22*s);line(c,[(X-2*s,Y+14*s),(X+30*s,Y+66*s)],'#2f8f9f',13*s);line(c,[(X-2*s,Y+14*s),(X-34*s,Y+62*s)],'#2f8f9f',13*s);line(c,[(X+4*s,Y-28*s),(X+36*s,Y-2*s)],'#2f8f9f',10*s);line(c,[(X+4*s,Y-28*s),(X-28*s,Y+2*s)],'#2f8f9f',10*s)
def dplate(c,x,y,n,s=1): shadowbox(c,x-90*s,y-56*s,180*s,112*s,16*s);rr(c,x-90*s,y-56*s,180*s,112*s,16*s,'#1f6f7c');rr(c,x-82*s,y-48*s,164*s,96*s,12*s,'#ffffff');T(c,str(n),x,y+30*s,88*s,'#1f6f7c')
def cdoor(c,x,y,w,h,n=None,cl='#7fb0a8'):
    """door with its foot at y"""
    rr(c,x-18,y-h-18,w+36,h+18,6,'#f4f7f6');grad(c,x,y-h,w,h,cl,shade(cl,.88));rr(c,x+w*.62,y-h+46,w*.2,h*.36,6,'#d9eef0');line(c,[(x+w*.65,y-h+h*.3),(x+w*.79,y-h+70)],'#ffffff',6,.8);rr(c,x+w*.84,y-h*.47,16,64,8,'#8a97a0');rr(c,x+w*.1,y-60,w*.8,38,4,'#b9c6c8')
    if n: dplate(c,x+w*.31,y-h*.68,n,min(1,w/300))
def clinicwall(c,fy=740,a='#e4f0ec',b='#cfe2dc'):
    grad(c,0,0,1920,fy,a,b);rr(c,0,fy-190,1920,190,0,'#9cc7c0',.55);rr(c,0,fy-200,1920,12,0,'#6fa8a0');rr(c,0,fy-24,1920,24,0,'#f4f7f6');rr(c,0,fy-2,1920,5,0,'#8fa3a0')
    for x in(320,960,1600): poly(c,[(x-150,0),(x+150,0),(x+120,22),(x-120,22)],'#ffffff');lampglow(c,x,20,420,.22)
def waiting(c):
    """waiting room of the health centre; the screen for the numbers is drawn by ep.py at 690..1230, 70..330"""
    clinicwall(c);tiles_(c,740);window(c,70,130,380,340,'#a8d6ee');glow(c,[(120,760),(480,760),(820,1080),(300,1080)],.25)
    rr(c,676,56,568,300,22,'#1c2536');line(c,[(800,0),(800,56)],'#7d8894',10);line(c,[(1120,0),(1120,56)],'#7d8894',10)
    wallpic(c,505,190,130,170,'heart');wallpic(c,1285,170,140,180,'apple')
    cdoor(c,1500,744,300,540,14)
    # seats in a row, plant, water, small table with magazines
    for i in range(6):
        x=130+i*215;soft(c,x+85,790,110,12);rr(c,x,470,170,190,26,'#3f7f9c');rr(c,x+12,482,146,60,18,'#ffffff',.14);rr(c,x-6,650,182,44,16,'#356d87');line(c,[(x+18,694),(x+10,786)],'#5d6a74',10);line(c,[(x+152,694),(x+160,786)],'#5d6a74',10)
    rr(c,120,676,1270,12,4,'#5d6a74');plant(c,1452,800,1.0)
    rr(c,1838,470,70,150,16,'#bfe3f2');rr(c,1830,610,90,180,8,'#eef3f3');rr(c,1850,640,30,16,4,'#3f7fb8')
    vignette(c,.2)
def lift_(c,x,y,w,h,op=0,inside=None,num='4'):
    """lift with its foot at y; op 0..1 opens the doors"""
    rr(c,x-30,y-h-70,w+60,h+70,8,'#8b98a2');rr(c,x-14,y-h-10,w+28,h+10,2,'#5d6a74');rr(c,x+w/2-62,y-h-62,124,46,8,'#1c2536');T(c,num,x+w/2,y-h-25,38,'#ffb52e')
    c.save();c.rectangle(x,y-h,w,h);c.clip();grad(c,x,y-h,w,h,'#f0e6cf','#c9b48f');rr(c,x,y-46,w,46,0,'#8f7a5e');line(c,[(x+w*.12,y-h),(x+w*.12,y-46)],'#b7a27e',4);line(c,[(x+w*.88,y-h),(x+w*.88,y-46)],'#b7a27e',4);rr(c,x+20,y-h*.48,w-40,12,6,'#a08a66')
    if inside: inside()
    hw=w/2
    for sg in(-1,1):
        X=x-hw*op if sg<0 else x+hw+hw*op;g=cairo.LinearGradient(X,0,X+hw,0);g.add_color_stop_rgb(0,.72,.77,.80);g.add_color_stop_rgb(.5,.86,.89,.91);g.add_color_stop_rgb(1,.68,.73,.77);c.rectangle(X,y-h,hw,h);c.set_source(g);c.fill();line(c,[(X+(hw if sg<0 else 0),y-h),(X+(hw if sg<0 else 0),y)],'#7d8a94',5)
    c.restore();rr(c,x+w+50,y-h*.55,44,90,10,'#d6dde0');ell(c,x+w+72,y-h*.55+28,13,13,'#ffd84d');ell(c,x+w+72,y-h*.55+62,13,13,'#ffffff')
def stairs_(c,fl='1',lift=True):
    clinicwall(c,790,'#e9e6dc','#d6d0c0');tiles_(c,790,'#cfcabd','#a9a294','#bbb4a5')
    dplate(c,1240,150,fl,1.0);T(c,'FLOOR',1240,78,40,'#1f6f7c')
    if lift: lift_(c,1470,790,280,480);rr(c,1520,130,180,74,12,'#d6293a');T(c,'LIFT',1610,184,54,'#ffffff')
def stairs(c):
    """stairs go up to the left; a lift stands beside them and Armin does not see it"""
    stairs_(c);n=11
    for i in range(n):
        x=1130-i*118;y=930-i*70;grad(c,-10,y-70,x+10,1160-y,shade('#d9c7a6',1-.022*i),shade('#b59d78',1-.022*i));rr(c,-10,y-74,x+16,18,4,'#f0e2c4');rr(c,-10,y-56,x+6,6,0,'#8a7452',.5)
    for i in range(0,n,2): x=1090-i*118;y=930-i*70;line(c,[(x,y-70),(x,y-250)],'#6f7f86',9)
    line(c,[(1130,650),(1130-11*118,650-11*70)],'#7a4a2c',26);line(c,[(1130,645),(1130-11*118,645-11*70)],'#a8703f',10);vignette(c,.2)
def corr40(c):
    """fourth floor: the door of room 40"""
    clinicwall(c,800,'#efe6d6','#dccfb8');rr(c,0,600,1920,176,0,'#d9a06a',.45);tiles_(c,800,'#cfcabd','#a9a294','#bbb4a5');cdoor(c,760,804,400,640,40,'#c98a4e');window(c,110,170,420,330,'#a8d6ee')
    rr(c,1290,180,360,250,10,'#8a5a3c');rr(c,1306,196,328,218,4,'#d8b98a')
    for x,y,w,h,k in((1326,214,120,90,'#ffffff'),(1466,220,140,70,'#ffd84d'),(1330,322,150,72,'#bfe3f2'),(1500,306,110,92,'#f6c4b8')): rr(c,x,y,w,h,3,k);[rr(c,x+12,y+16+q*18,w-24-(q%2)*20,6,2,'#5a6275',.6) for q in range((h-20)//18)]
    plant(c,1740,850,1.25);rr(c,1300,640,330,26,8,'#a9714b');[line(c,[(q,666),(q,840)],'#6f4730',14) for q in(1320,1610)];vignette(c,.22)
def gym(c):
    """room 40: sport for people over seventy, high windows, a mirror, balls, mats, wall bars"""
    grad(c,0,0,1920,720,'#f3e8d2','#e2d0ae');grad(c,0,720,1920,360,'#d9a567','#b67f46')
    for i in range(-8,26): line(c,[(960+(i-8)*120,722),(960+(i-8)*330,1080)],'#c08c52',3,.7)
    c.new_path();c.save();c.translate(960,930);c.scale(1,.28);c.arc(0,0,560,0,2*PI);c.restore();col(c,'#ffffff',.55);c.set_line_width(12);c.stroke()
    for x in(110,470,830):
        rr(c,x-14,76,308,474,10,'#ffffff');c.save();c.rectangle(x,90,280,446);c.clip();grad(c,x,90,280,446,'#9fd4ef','#e8f4ee');cloud(c,x+120+(x%90),190,.9);tree(c,x+70,600,1.25,'#6fae72');tree(c,x+230,640,1.2,'#5f9e68');c.restore();line(c,[(x+140,90),(x+140,536)],'#ffffff',9);line(c,[(x,300),(x+280,300)],'#ffffff',9);rr(c,x-24,548,328,18,6,'#d9c7a6');glow(c,[(x,730),(x+280,730),(x+430,1080),(x+90,1080)],.22)
    # wall bars and mirror
    for x in(1220,1450): rr(c,x,90,20,600,4,'#a9714b')
    for y in range(120,690,62): rr(c,1230,y,226,14,7,'#c98f5b')
    rr(c,1530,120,330,560,8,'#a9714b');grad(c,1546,136,298,528,'#dceaee','#b9cfd6');line(c,[(1580,420),(1720,200)],'#ffffff',22,.5);line(c,[(1640,440),(1760,250)],'#ffffff',10,.5)
    rr(c,0,694,1920,28,0,'#f8f2e4');rr(c,0,718,1920,5,0,'#8a6a44')
    for x,cl,r_ in((70,'#d6394a',56),(176,'#3f7fb8',44),(1860,'#2f9a7a',62)): soft(c,x,790,r_,10);ell(c,x,790-r_,r_,r_,cl);ell(c,x-r_*.3,790-r_*1.4,r_*.25,r_*.18,'#ffffff',.5)
    for i,k in enumerate(('#6b5aa8','#2f8f9f','#d9604a')): rr(c,1560,740-i*24,220,24,12,k);ell(c,1572,752-i*24,10,12,shade(k,.7))
    for x in(400,1100): poly(c,[(x-120,0),(x+120,0),(x+96,20),(x-96,20)],'#ffffff');lampglow(c,x,20,420,.25)
    vignette(c,.2)
def consult(c):
    """room 14: desk with a computer, a white coat on the chair, bed, eye test"""
    clinicwall(c,740,'#eaf1f4','#d3e1e8');tiles_(c,740);window(c,90,120,400,330,'#a8d6ee')
    rr(c,590,90,250,400,6,'#ffffff');rr(c,590,90,250,400,6);col(c,'#9fb0b8');c.set_line_width(6);c.stroke()
    for y,s,z in((180,'E',96),(262,'F P',66),(330,'T O Z',50),(388,'L P E D',38),(436,'P E C F D',28)): T(c,s,715,y,z,'#1d2b45')
    wallpic(c,900,120,150,190,'eye')
    # bed
    soft(c,1560,850,330,20);rr(c,1240,600,640,56,20,'#6fa8a0');rr(c,1240,560,170,56,24,'#ffffff');rr(c,1400,598,480,30,8,'#ffffff');rr(c,1250,650,620,20,4,'#8b98a2');[line(c,[(q,670),(q,850)],'#8b98a2',16) for q in(1280,1840)]
    rr(c,1200,120,260,260,8,'#ffffff');[rr(c,1214,134+k*80,232,68,4,'#dfe9ec') for k in range(3)];[rr(c,1230+a*36,150+b*80,24,46,5,['#c8553d','#3f7fb8','#e0a23c','#ffffff','#4b9a78'][(a+b)%5]) for a in range(6) for b in range(3)]
    line(c,[(1600,60),(1600,300)],'#8b98a2',8)
    # desk and chair with the coat
    soft(c,560,900,420,22);rr(c,300,520,190,210,30,'#39465e');rr(c,280,540,230,150,26,'#fbfcfd');poly(c,[(290,560),(330,560),(318,860),(262,850)],'#f1f4f6');poly(c,[(500,560),(460,560),(472,860),(528,850)],'#f1f4f6');line(c,[(395,545),(395,700)],'#c7d0da',4)
    rr(c,200,700,740,36,8,'#d9a06a');rr(c,220,736,700,160,4,'#b87a48');rr(c,240,756,190,56,5,'#c98f5b');rr(c,240,822,190,56,5,'#c98f5b');[ell(c,335,y,6,6,'#f2c230') for y in(784,850)]
    rr(c,640,560,220,130,10,'#2a303c');rr(c,652,572,196,106,4,'#9fd0e4');rr(c,740,690,24,14,0,'#39414f');rr(c,540,684,70,18,4,'#d6293a');line(c,[(575,684),(590,640)],'#39465e',6)
    vignette(c,.2)
def lifthall(c): clinicwall(c,820);tiles_(c,820)
