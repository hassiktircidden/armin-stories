"""Lesson 8: things of a supermarket. good(c,name,x,y,s): middle of the picture at x,y, about 240 wide at s=1. shelves, trolley, price tags, money, wallet, the back of Armin's hood."""
import math,random
from rig import *
from bg import T,grad,soft,lampglow,vignette,window
import bg
def price(c,x,y,s,txt,g=1,cl='#ffd84d',rot=0):
    if g<=0: return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*g,s*g);w=len(txt)*44+70;rr(c,-w/2,-58,w,122,20,'#10182c',.22);rr(c,-w/2,-64,w,122,20,cl);T(c,txt,0,24,78,'#1d2b45');c.restore()
def tomato(c,x,y,r,cl='#d93a2b'):
    ell(c,x,y,r,r*.9,shade(cl,.82));ell(c,x-r*.05,y-r*.06,r*.92,r*.82,cl);ell(c,x-r*.38,y-r*.4,r*.24,r*.16,'#ffffff',.55,-.5)
    for a in range(5): an=a*2*PI/5-PI/2;poly(c,[(x-r*.1,y-r*.66),(x+r*.1,y-r*.66),(x+math.cos(an)*r*.52,y-r*.66+math.sin(an)*r*.26)],'#3f8a3f')
    line(c,[(x,y-r*.7),(x+r*.08,y-r*.98)],'#3f7a34',r*.12)
def egg(c,x,y,r,cl='#f3dcc0'): ell(c,x,y+r*.08,r*.80,r,shade(cl,.88));ell(c,x-r*.04,y,r*.76,r*.95,cl);ell(c,x-r*.25,y-r*.4,r*.2,r*.28,'#ffffff',.6,.3)
def flower1(c,x,y,s,cl='#d6293a',h=230,rot=0):
    """one rose, the bloom at x,y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);curve(c,[(0,20),(8,80),(-8,150),(0,h)],'#3f8a4a',9)
    for sg,yy in((1,100),(-1,150)): c.save();c.translate(0,yy);c.rotate(sg*.8);ell(c,sg*30,0,32,13,'#4f9a56');c.restore()
    poly(c,[(-26,24),(26,24),(0,52)],'#3f8a4a');ell(c,0,0,46,42,shade(cl,.8));ell(c,-16,-8,30,32,cl);ell(c,18,-6,28,30,shade(cl,.92));ell(c,2,8,34,26,shade(cl,1.1));ell(c,1,-12,20,16,shade(cl,.72));ell(c,3,-10,11,8,shade(cl,1.15));c.restore()
def wallet(c,x,y,s=1,rot=0,open_=False):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);cl='#b3322c'
    if open_:
        rr(c,-130,-84,260,172,16,shade(cl,.6));rr(c,-120,-104,110,70,6,'#8fc29a');rr(c,20,-96,96,60,6,'#3f7fb8');rr(c,-134,-60,130,150,16,cl);rr(c,4,-60,130,150,16,cl);rr(c,18,-20,100,16,4,shade(cl,.7));rr(c,18,14,100,16,4,shade(cl,.7))
    else:
        rr(c,-100,-66,200,140,20,'#10182c',.2);rr(c,-100,-72,200,140,20,shade(cl,.72));rr(c,-100,-72,196,132,20,cl);rr(c,-90,-62,176,112,14);col(c,'#ffffff',.35);c.set_line_width(3);c.set_dash([9,7]);c.stroke();c.set_dash([]);rr(c,40,-26,66,44,14,shade(cl,.72));ell(c,62,-4,11,11,'#f2c230')
    c.restore()
def coin(c,x,y,r,n='1'):
    ell(c,x,y+r*.08,r,r,'#8a6a1c');ell(c,x,y,r,r,'#e8c04a');ell(c,x,y,r*.74,r*.74,'#e6e9ee');T(c,n,x,y+r*.36,r*1.0,'#5a6275')
def note(c,x,y,s,n='5',cl='#7fae9a',rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-190,-96,380,200,10,'#10182c',.2);rr(c,-190,-100,380,200,10,cl);rr(c,-174,-84,348,168,6,shade(cl,1.16));ell(c,60,0,62,62,shade(cl,.9));rr(c,20,-40,80,86,6,shade(cl,1.25));T(c,n,-90,46,130,shade(cl,.5));T(c,n,150,-44,40,shade(cl,.5));T(c,'EURO',60,20,26,shade(cl,.5));c.restore()
def bankcard(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-160,-94,320,204,22,'#10182c',.22);rr(c,-160,-100,320,204,22,'#2f5fa8');c.save();rr(c,-160,-100,320,204,22);c.clip();ell(c,130,120,200,170,'#4b82cf');ell(c,190,140,150,130,'#6fa3e6');c.restore();rr(c,-130,-40,58,44,8,'#f2c230');line(c,[(-130,-18),(-72,-18)],'#b98a18',3);line(c,[(-101,-40),(-101,4)],'#b98a18',3);T(c,'CARD',90,-54,40,'#ffffff');[rr(c,-130+k*66,34,52,14,4,'#ffffff',.85) for k in range(4)];rr(c,-130,66,120,12,4,'#ffffff',.7);c.restore()
def good(c,n,x,y,s=1,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if n!='flower': ell(c,0,88,118,13,'#10182c',.16)
    if n=='tomatoes': [tomato(c,a,b,r) for a,b,r in((-62,34,52),(62,36,50),(0,-22,54),(4,48,48))]
    elif n=='cheese':
        poly(c,[(-124,20),(110,-60),(124,20)],'#ffdf80');rr(c,-124,18,248,72,6,'#f2b632');rr(c,-124,74,248,16,6,'#d9982a');[ell(c,a,b,r,r*.85,'#d9982a') for a,b,r in((-70,48,17),(0,62,11),(52,44,20),(96,66,9))];[ell(c,a,b,14,7,'#e8bc54') for a,b in((20,-8),(76,-22))]
    elif n=='fish':
        poly(c,[(70,10),(146,-46),(132,12),(148,70)],'#5f8fa8');c.new_path();c.move_to(-140,14);c.curve_to(-90,-70,30,-66,92,8);c.curve_to(30,84,-90,86,-140,14);c.close_path();col(c,'#8fb8cc');c.fill_preserve();c.save();c.clip();ell(c,-20,80,150,60,'#dfeaf0');[c.new_path() or c.arc(a,b,17,-1.2,1.2) or col(c,'#6f9cb3') or c.set_line_width(4) or c.stroke() for a in(-40,-8,24,54) for b in(-26,2,30)];c.restore();poly(c,[(-30,-46),(30,-44),(12,-82)],'#5f8fa8');ell(c,-96,2,14,14,'#ffffff');ell(c,-95,3,7,7,'#1d2b45');curve(c,[(-134,24),(-124,30),(-116,30),(-108,27)],'#4a7288',5);c.new_path();c.arc(-76,14,40,-1.0,1.0);col(c,'#5f8fa8');c.set_line_width(5);c.stroke()
    elif n=='coffee':
        poly(c,[(-72,-78),(72,-78),(84,-104),(-84,-104)],'#5a3524');rr(c,-80,-80,160,170,10,'#7a4a30');rr(c,-80,-80,26,170,8,'#5a3524');rr(c,-58,-40,124,84,8,'#fff6e2');T(c,'COFFEE',5,-8,30,'#5a3524');[ell(c,a,22,14,9,'#5a3524',1,-.5) for a in(-26,4,34)];rr(c,-30,58,70,12,4,'#e0a23c')
    elif n=='chocolate':
        c.rotate(-.08);rr(c,-110,-54,220,130,8,'#6a3f8c');rr(c,-110,-54,60,130,8,'#d8dde4');[rr(c,-104+(k%2)*26,-46+(k//2)*40,22,34,3,'#5a3222') for k in range(6)];T(c,'CHOCO',30,6,36,'#ffd84d');rr(c,-30,30,124,10,4,'#ffffff',.7)
    elif n=='cake':
        poly(c,[(-70,10),(70,10),(50,90),(-50,90)],'#e58aa0');[line(c,[(a,14),(a*.74,86)],'#c8657e',5) for a in(-46,-22,0,22,46)];[ell(c,a,b,r,r*.66,k) for a,b,r,k in((0,4,82,'#fff3e4'),(0,-26,62,'#fffaf0'),(0,-54,38,'#fff3e4'))];tomato(c,0,-88,20,'#d6293a');[rr(c,a,b,14,5,2,k) for a,b,k in((-50,0,'#3f7fb8'),(-20,-20,'#2f9e63'),(28,-28,'#e0a23c'),(44,2,'#d6293a'),(4,6,'#6b5aa8'))]
    elif n=='eggs':
        poly(c,[(-120,8),(120,8),(108,90),(-108,90)],'#8fa39a');[egg(c,-93+k*37,0,25) for k in range(6)];[ (rr(c,-114+k*38,6,36,34,14,'#a5b8af')) for k in range(6)];rr(c,-60,50,120,30,6,'#fffaf0');T(c,'12 EGGS',0,74,26,'#1d2b45')
    elif n=='flower': flower1(c,0,-70,1.0,h=170)
    elif n=='flowers':
        for a,b,r,k in((-70,-40,-.35,'#e8708a'),(70,-40,.35,'#e0a23c'),(-36,-84,-.15,'#d6293a'),(36,-84,.15,'#e58aa0'),(0,-46,0,'#d6293a')): flower1(c,a,b,.74,k,150,-r)
        poly(c,[(-88,-4),(88,-4),(26,96),(-26,96)],'#fdf3da');poly(c,[(-88,-4),(0,18),(-26,96)],'#f1dfb4');rr(c,-36,58,72,16,6,'#d6293a')
    c.restore()
SH_COL=['#c8553d','#3f7fb8','#e0a23c','#4b9a78','#8a5fb0','#f0ead8','#d9604a','#2f8f9f','#b98a56']
def shelves(c,x,w,y0,y1,rows,seed=1,back='#dfe5ea',tags=True):
    """supermarket shelves full of packets, tins, bottles and jars, with price tags"""
    r=random.Random(seed);rr(c,x,y0,w,y1-y0,4,shade(back,.78));h=(y1-y0)/rows
    for k in range(rows):
        y=y0+(k+1)*h-16;q=x+14
        while q<x+w-40:
            t_=r.random();cl=r.choice(SH_COL);n=r.randint(2,4);bw=r.randint(34,54);bh=r.uniform(.5,.78)*h
            for i in range(n):
                if q+bw>x+w-12: break
                if t_<.4: rr(c,q,y-bh,bw-4,bh,4,cl);rr(c,q,y-bh,7,bh,3,shade(cl,.8));rr(c,q+9,y-bh*.72,bw-20,bh*.34,3,'#fffaf0');rr(c,q+13,y-bh*.6,bw-30,4,2,cl)
                elif t_<.62: rr(c,q,y-bh*.72,bw-5,bh*.72,6,'#c9d0d8');rr(c,q,y-bh*.6,bw-5,bh*.46,0,cl);ell(c,q+(bw-5)/2,y-bh*.72,(bw-5)/2,5,'#e8ecf0');ell(c,q+(bw-5)/2,y-bh*.37,8,8,'#ffffff',.85)
                elif t_<.82: rr(c,q+3,y-bh*.72,bw-12,bh*.72,9,cl);rr(c,q+bw*.5-10,y-bh,15,bh*.36,4,shade(cl,.85));rr(c,q+bw*.5-11,y-bh-3,17,9,3,'#fffaf0');rr(c,q+5,y-bh*.46,bw-16,bh*.24,2,'#fffaf0')
                else: rr(c,q+1,y-bh*.6,bw-7,bh*.6,10,shade(cl,1.1));rr(c,q,y-bh*.68,bw-5,13,4,'#5d4030');rr(c,q+7,y-bh*.4,bw-19,bh*.22,3,'#fffaf0')
                q+=bw
            q+=r.randint(4,14)
        rr(c,x,y,w,18,2,back);rr(c,x,y+18,w,9,0,'#10182c',.2)
        if tags: [rr(c,a,y+2,40,14,2,'#ffd84d') for a in range(int(x)+30,int(x+w)-50,130)]
def shopwall(c,fy=740,a='#eef1ea',b='#dbe2da',band='#2f8f5b'):
    grad(c,0,0,1920,fy,a,b);grad(c,0,fy,1920,1080-fy,'#d8dcd6','#b3bab4')
    for y_,k in((fy+36,0),(fy+92,1),(fy+176,2),(fy+300,3)): rr(c,0,y_,1920,3,0,'#a3aba4',.6)
    for i in range(-8,26): line(c,[(960+(i-8)*150,fy),(960+(i-8)*380,1080)],'#a3aba4',3,.6)
    for x in(260,960,1660): rr(c,x-170,0,340,16,4,'#ffffff');lampglow(c,x,14,430,.28)
def sign(c,x,y,w,txt,cl): line(c,[(x-w/2+50,0),(x-w/2+50,y)],'#8a949c',6);line(c,[(x+w/2-50,0),(x+w/2-50,y)],'#8a949c',6);rr(c,x-w/2+4,y+8,w,96,16,'#10182c',.18);rr(c,x-w/2,y,w,96,16,cl);T(c,txt,x,y+68,58,'#ffffff')
def market(c):
    """long shelves, everything is in order"""
    shopwall(c);shelves(c,30,620,150,744,4,3);shelves(c,690,560,190,744,4,8);shelves(c,1290,600,150,744,4,17);sign(c,960,66,520,'COFFEE  |  EGGS','#2f8f5b');vignette(c,.16)
def freshbg(c):
    shopwall(c);rr(c,0,200,1920,540,0,'#cfe3d2')
    for i in range(0,1920,80): rr(c,i,200,76,536,2,'#d9ebdb',.8)
    sign(c,1330,70,640,'FRUIT  |  CHEESE','#2f8f5b');shelves(c,30,560,190,744,4,21);shelves(c,1120,770,240,640,3,33);vignette(c,.16)
def fishbg(c):
    shopwall(c);rr(c,0,130,1920,610,0,'#bcdbe6')
    for y in range(130,740,62):
        for x in range(-40,1920,124): rr(c,x+(62 if (y//62)%2 else 0),y,120,58,4,'#cfe7ef',.85)
    sign(c,1330,70,420,'FISH','#2f6fa8');rr(c,260,210,420,260,10,'#2f6fa8');rr(c,274,224,392,232,6,'#7fc0da');c.save();c.rectangle(274,224,392,232);c.clip();[ell(c,280+k*47,452-(k%2)*8,40,20,'#5fa8c8') for k in range(9)];c.restore();c.save();c.translate(470,330);c.scale(1.2,1.2);good(c,'fish',0,0);c.restore()
    vignette(c,.16)
def flowerbg(c):
    shopwall(c,740,'#f6e6e8','#ead2d8');sign(c,1330,70,480,'FLOWERS','#c25a86');r=random.Random(4)
    for row,y in((0,400),(1,650)):
        for i in range(8): 
            x=80+i*250+row*60;rr(c,x-52,y+20,104,112,10,['#8fa3ad','#b98a56','#5f8f9f'][i%3]);[ell(c,x+a,y+b,30,28,shade(k,.96)) or ell(c,x+a-5,y+b-5,19,17,shade(k,1.12)) or ell(c,x+a,y+b,8,8,'#ffd84d') for a,b,k in [(r.uniform(-56,56),r.uniform(-66,10),['#e8708a','#ffffff','#e0a23c','#a06ac0','#d6293a'][(i+row*2)%5]) for _ in range(9)]]
        rr(c,0,y+132,1920,16,3,'#a9764c')
    vignette(c,.16)
def tillbg(c):
    shopwall(c);window(c,80,150,520,330,'#a8d6ee');shelves(c,690,430,330,744,3,41);sign(c,1420,70,380,'TILL 1','#c8453c');rr(c,1180,210,700,530,0,'#e4d9c4');shelves(c,1190,680,230,600,2,52);vignette(c,.16)
def counter(c,x,w,y,cl='#a9764c',top='#e3c08e',glass=False):
    """counter in front of the seller, top edge at y"""
    rr(c,x+8,y+20,w,1090-y,6,'#10182c',.18);grad(c,x,y+20,w,1090-y,cl,shade(cl,.8));[rr(c,x+16+i*170,y+70,150,1080-y-100,8,shade(cl,.92)) for i in range(int(w//170))];rr(c,x-20,y,w+40,34,8,top);rr(c,x-20,y+30,w+40,10,3,shade(top,.75))
def trolley(c,x,y,s=1,f=1,stuff=(),mid=None):
    """shopping trolley, wheels on y, handle on the left for f=1"""
    c.save();c.translate(x,y);c.scale(s*f,s);ell(c,20,2,190,14,'#10182c',.18);g='#8d98a4'
    line(c,[(-160,-300),(-118,-90),(150,-90)],g,11);[ell(c,a,-16,17,17,'#2a303c') or ell(c,a,-16,7,7,'#c9ced8') for a in(-104,140)];line(c,[(-118,-90),(-104,-34)],g,9);line(c,[(150,-90),(140,-34)],g,9)
    if mid: mid()
    for n,a,b,z in stuff:
        c.save();c.translate(a,b);c.scale(f,1);good(c,n,0,0,z);c.restore()
    poly(c,[(-146,-268),(190,-250),(160,-116),(-122,-116)],'#dfe6ec',.38)
    for k in range(9): a=k/8;line(c,[(-146+336*a,-268+18*a),(-122+282*a,-116)],g,5)
    for k in range(4): a=k/3;line(c,[(-146+24*a,-268+152*a),(190-30*a,-250+134*a)],g,5)
    line(c,[(-196,-312),(-146,-296)],'#c8453c',20);c.restore()
def hoodback(c,x,y,s,t=0,inside=None,strap=0,hair='#2b1d18',sk='#e8b48c',cl='#f2b632'):
    """Armin from behind: hair, neck, the hood hangs open on his back; the hood's opening is at x,y"""
    c.save();c.translate(x,y);c.scale(s,s);d=shade(cl,.82)
    c.new_path();c.move_to(-90,-70);c.curve_to(-300,-50,-380,40,-400,560);c.line_to(400,560);c.curve_to(380,40,300,-50,90,-70);c.close_path();col(c,cl);c.fill();line(c,[(-296,560),(-280,180)],d,12);line(c,[(296,560),(280,180)],d,12);line(c,[(0,250),(0,560)],shade(cl,.92),6)
    if strap: line(c,[(-190,-20),(340,560)],'#6b4a34',40);line(c,[(-190,-20),(340,560)],'#8a6246',18)
    rr(c,-70,-170,140,160,30,shade(sk,.88));bob=math.sin(t*2.2)*4;c.save();c.translate(0,bob);[ell(c,sg*196,-330,36,50,shade(sk,.9)) for sg in(-1,1)];c.new_path();c.move_to(-192,-300);c.curve_to(-216,-600,216,-600,192,-300);c.curve_to(180,-170,110,-130,0,-126);c.curve_to(-110,-130,-180,-170,-192,-300);c.close_path();col(c,hair);c.fill()
    for a,r in((-130,.5),(-50,.15),(40,-.2),(120,-.5)): c.save();c.translate(a,-520+abs(a)*.28);c.rotate(-r);poly(c,[(-52,44),(4,-54),(52,44)],hair);c.restore()
    for a in(-110,-40,40,110): curve(c,[(a*.4,-470),(a,-400),(a*1.2,-300),(a*1.05,-210)],shade(hair,1.55),6)
    c.restore()
    # hood: dark opening, then the front fold of cloth
    c.new_path();c.move_to(-190,-60);c.curve_to(-240,-150,240,-150,190,-60);c.curve_to(150,30,-150,30,-190,-60);c.close_path();col(c,shade(cl,.42));c.fill()
    if inside: inside()
    c.new_path();c.move_to(-204,-84);c.curve_to(-150,20,150,20,204,-84);c.curve_to(270,60,190,300,0,330);c.curve_to(-190,300,-270,60,-204,-84);c.close_path();g=cairo.LinearGradient(0,-80,0,330);g.add_color_stop_rgb(0,*rgb(shade(cl,1.06)));g.add_color_stop_rgb(1,*rgb(shade(cl,.86)));c.set_source(g);c.fill_preserve();col(c,d);c.set_line_width(7);c.stroke();curve(c,[(-196,-74),(-140,40),(140,40),(196,-74)],d,9);curve(c,[(-110,90),(-60,200),(-20,250),(0,262)],shade(cl,.92),7);curve(c,[(110,90),(60,200),(20,250),(0,262)],shade(cl,.92),7);c.restore()
for _n in('market','freshbg','fishbg','flowerbg','tillbg'): setattr(bg,_n,globals()[_n])
def dining(c):
    """Armin's living room in the evening, ready for guests"""
    bg.room(c,'#d9b896','#94603f',735);rr(c,0,540,1920,180,0,'#b98f6c',.45);bg.nightwin(c,140,130,420,350);poly(c,[(84,96),(168,96),(142,520),(84,520)],'#7a4a6a');poly(c,[(532,96),(616,96),(616,520),(558,520)],'#7a4a6a');rr(c,66,82,568,20,8,'#5d4030')
    bg.shelf(c,1240,280,420,seed=6);bg.shelf(c,1240,420,420,seed=15);bg.shadowbox(c,760,150,320,220);rr(c,760,150,320,220,6,'#5d4030');rr(c,776,166,288,188,2,'#f0d9a0');c.save();c.rectangle(776,166,288,188);c.clip();ell(c,920,350,190,70,'#8cb06a');ell(c,860,230,28,28,'#fff3c4');[bg.tree(c,a,330,.42) for a in(830,1010)];c.restore()
    bg.plant(c,1770,760,1.3);line(c,[(960,0),(960,60)],'#4a3a34',5);poly(c,[(880,120),(1040,120),(1000,56),(920,56)],'#c8553d');ell(c,960,122,52,12,'#fff0b8');lampglow(c,960,150,760,.45);vignette(c,.28)
def homedoor(c):
    bg.room(c,'#d9b896','#94603f',800);rr(c,0,560,1920,224,0,'#b98f6c',.45);bg.shelf(c,120,330,360,seed=9);bg.plant(c,1700,810,1.4);rr(c,1560,220,220,160,6,'#5d4030');rr(c,1574,234,192,132,2,'#a9d6ea');poly(c,[(1574,366),(1650,280),(1700,320),(1766,366)],'#6a9a78');lampglow(c,960,120,800,.35);vignette(c,.26)
bg.dining=dining;bg.homedoor=homedoor
