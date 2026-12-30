"""Pictures of everyday things (lesson 6 and later): thing(c,name,x,y,s). Middle of the picture at x,y, about 300 wide at s=1."""
import math
from rig import *
from bg import T,carton
def _sh(c,w=130,y=128): ell(c,0,y,w,14,'#10182c',.10);ell(c,0,y,w*.8,10,'#10182c',.12)
def key_(c,x,y,s=1,rot=0,cl='#c9ced8',ring=None):
    """a key, handle at x,y, teeth to the right"""
    d=shade(cl,.72);c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if ring:
        for w,k in((17,shade(ring,.7)),(12,ring),(4,shade(ring,1.25))): c.new_path();c.arc(-62,0,44,0,2*PI);col(c,k);c.set_line_width(w);c.stroke()
    for dy,k in((4,d),(0,cl)):
        c.new_path();c.arc(0,dy,34,0,2*PI);col(c,k);c.set_line_width(20);c.stroke();rr(c,30,-10+dy,130,20,5,k)
        for X,h in((100,30),(124,22),(146,34)): rr(c,X-8,dy,16,h,3,k)
    line(c,[(40,-4),(150,-4)],'#ffffff',4,.5);c.restore()
def cup_(c,cl='#d9604a',stuff=()):
    """cup with things in it; stuff: list of (kind,x,rot)"""
    for k,x,r in stuff:
        c.save();c.translate(x,-60);c.rotate(r)
        if k=='key': key_(c,0,-52,.62,PI/2,'#cfd4dc','#f0b93a')
        else: rr(c,-9,-130,18,190,6,k);rr(c,-9,-130,18,34,6,shade(k,.7));rr(c,5,-128,5,60,2,shade(k,.6))
        c.restore()
    c.new_path();c.arc(74,20,44,-PI/2,PI/2);col(c,shade(cl,.8));c.set_line_width(20);c.stroke()
    c.new_path();c.move_to(-82,-60);c.line_to(82,-60);c.curve_to(82,40,72,110,54,118);c.line_to(-54,118);c.curve_to(-72,110,-82,40,-82,-60);c.close_path();col(c,cl);c.fill()
    if not stuff: ell(c,0,-60,82,20,shade(cl,.75));ell(c,0,-56,68,14,'#5a3524')
    rr(c,-60,-30,14,110,7,'#ffffff',.35)
def monitor(c,on=True):
    rr(c,-150,-130,300,196,14,'#2a303c');rr(c,-138,-118,276,168,6,'#9fd0e4' if on else '#46505f')
    if on: rr(c,-120,-98,150,14,4,'#ffffff');rr(c,-120,-70,220,10,4,'#ffffff',.7);rr(c,-120,-48,190,10,4,'#ffffff',.7);rr(c,-120,-26,120,10,4,'#ffffff',.7);rr(c,60,-20,60,50,6,'#ffd84d')
    poly(c,[(-26,66),(26,66),(36,104),(-36,104)],'#39414f');rr(c,-80,100,160,16,8,'#2a303c')
def books(c,n=3,s=1):
    for i,(cl,w) in enumerate((('#c8553d',210),('#3f7fb8',190),('#4b9a78',200),('#e0a23c',180))[:n]): y=100-i*46;rr(c,-w/2+(i%2)*12,y-40,w,42,7,cl);rr(c,-w/2+(i%2)*12+w-26,y-34,20,30,3,'#fffaf0');rr(c,-w/2+(i%2)*12+30,y-28,70,8,3,'#ffffff',.7)
def teeth_(c,o=0):
    """false teeth, o: how open"""
    if o>.02: ell(c,0,0,104,14+o*30,'#6a1c26')
    for sg in(-1,1):
        c.save();c.translate(0,sg*(8+o*26));c.scale(1,sg);c.new_path();c.move_to(-120,0);c.curve_to(-120,96,120,96,120,0);c.curve_to(80,24,-80,24,-120,0);c.close_path();col(c,'#e57f86');c.fill_preserve();col(c,'#c25d66');c.set_line_width(5);c.stroke()
        for i in range(8): x=-98+i*28;y=6+14*math.sin((i+.5)/8*PI);rr(c,x-13,y-14,26,34,8,'#fffdf5');rr(c,x-13,y-14,26,34,8);col(c,'#d8d2c2');c.set_line_width(2);c.stroke()
        c.restore()
def thing(c,n,x,y,s=1,rot=0,**k):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    if n=='book':
        _sh(c,110,112);c.rotate(-.06);rr(c,-92,-116,188,228,10,'#1f4f86');rr(c,-84,-108,178,214,4,'#fffaf0');rr(c,-98,-120,184,224,10,'#2f6fc4');rr(c,-98,-120,26,224,8,'#24569a');rr(c,-52,-78,110,60,8,'#ffd84d');rr(c,-36,-60,78,8,4,'#24569a');rr(c,-36,-42,54,8,4,'#24569a')
    elif n=='pen': c.rotate(-.7);rr(c,-130,-16,200,32,12,'#2f6fc4');rr(c,-130,-16,70,32,12,'#1d3f78');rr(c,-126,-26,84,9,4,'#c9ced8');poly(c,[(68,-15),(68,15),(118,0)],'#e8d9b0');poly(c,[(100,-6),(100,6),(122,0)],'#1d2b45');rr(c,-50,-10,110,6,3,'#ffffff',.5)
    elif n=='phone': _sh(c,70,132);c.rotate(.05);rr(c,-66,-126,132,250,22,'#10151f');rr(c,-56,-108,112,214,8,'#5fb5c9');rr(c,-56,-108,112,60,8,'#ffffff',.25);[rr(c,-42+(i%3)*32,-28+(i//3)*36,22,22,6,['#ffd84d','#e8708a','#2f9e63','#ffffff','#f09a3e','#6b5aa8'][i%6]) for i in range(9)]
    elif n=='key': key_(c,-70,0,1.25,.25,'#d8b04a')
    elif n=='keys': key_(c,-60,-40,1.0,.1,'#c9ced8');key_(c,-60,-10,1.0,.55,'#d8b04a');c.new_path();c.arc(-80,-30,40,0,2*PI);col(c,'#6b7383');c.set_line_width(9);c.stroke()
    elif n=='table':
        _sh(c,150);[line(c,[(q,-30),(q*1.08,124)],'#8a5a3c',18) for q in(-110,110)];[line(c,[(q,-30),(q,84)],'#6f4730',13) for q in(-70,70)];poly(c,[(-130,-62),(130,-62),(158,-30),(-158,-30)],'#d9a06a');rr(c,-158,-32,316,18,4,'#a9714b')
    elif n=='desk':
        _sh(c,150);rr(c,-140,-30,280,150,6,'#8a5a3c');rr(c,-58,-14,120,140,0,'#4a3226');[rr(c,X,y,72,38,5,'#a9714b') for X in(-134,68) for y in(-20,26,72)];[ell(c,X,y,5,5,'#f2c230') for X in(-98,104) for y in(-1,45,91)];poly(c,[(-140,-60),(140,-60),(158,-30),(-158,-30)],'#d9a06a');rr(c,-158,-32,316,14,4,'#b87a48');c.save();c.translate(-60,-100);c.scale(.36,.36);monitor(c);c.restore();rr(c,40,-70,60,16,3,'#c8553d');rr(c,46,-82,50,14,3,'#4b9a78')
    elif n=='chair':
        _sh(c,100);[line(c,[(q,10),(q*1.15,126)],'#8a5a3c',15) for q in(-62,62)];[line(c,[(q,-130),(q,10)],'#8a5a3c',15) for q in(-60,60)];rr(c,-66,-124,132,26,8,'#a9714b');rr(c,-60,-84,120,18,6,'#a9714b');rr(c,-60,-50,120,18,6,'#a9714b');rr(c,-80,-4,160,28,10,'#d9604a')
    elif n=='clock':
        ell(c,0,6,124,124,'#10182c',.14);ell(c,0,0,122,122,'#5d4030');ell(c,0,0,106,106,'#fffaf0')
        for a in range(12): an=a*PI/6;line(c,[(math.sin(an)*86,-math.cos(an)*86),(math.sin(an)*96,-math.cos(an)*96)],'#5a6275',7 if a%3==0 else 4)
        line(c,[(0,0),(44,26)],'#1d2b45',12);line(c,[(0,0),(0,-74)],'#1d2b45',8);ell(c,0,0,9,9,'#d6293a')
    elif n=='photo':
        _sh(c,120,112);rr(c,-128,-112,256,220,10,'#8a5a3c');rr(c,-112,-96,224,188,4,'#a9d6ea');c.save();c.rectangle(-112,-96,224,188);c.clip();ell(c,0,150,190,90,'#8bcb7b');person(c,k.get('a','ParF'),-46,206,.5,t=1,legs=False);person(c,k.get('b','ParM'),50,206,.5,t=1,legs=False);c.restore()
    elif n=='computer': _sh(c,110,122);monitor(c)
    elif n=='box': _sh(c,130,112);carton(c,0,110,230,170,k.get('cl','#c99a63'),open_=k.get('open_',False))
    elif n=='cup': _sh(c,90,122);cup_(c,k.get('cl','#d9604a'),k.get('stuff',()))
    elif n=='pens': [c.save() or c.rotate(r) or rr(c,-9,-120,18,210,7,cl) or rr(c,-9,-120,18,50,7,shade(cl,.7)) or poly(c,[(-8,88),(8,88),(0,116)],'#e8d9b0') or c.restore() for r,cl in((-.35,'#2f6fc4'),(0,'#d6293a'),(.35,'#2f9e63'))]
    elif n=='books': _sh(c,130,112);books(c)
    elif n=='teeth': _sh(c,110,90);teeth_(c,k.get('o',0))
    elif n=='cups': [c.save() or c.translate(dx,30) or c.scale(.62,.62) or cup_(c,cl) or c.restore() for dx,cl in((-80,'#d9604a'),(70,'#3f7fb8'))]
    elif n=='bluebox': bluebox(c,0,110,1,k.get('op',0))
    c.restore()
def bluebox(c,x,y,s=1,op=0,mid=None):
    """Liam's small blue box, base at y, about 260 wide; op: lid 0..1"""
    c.save();c.translate(x,y);c.scale(s,s);cl='#2f6fc4';ell(c,0,4,150,14,'#10182c',.2)
    if op>0: c.save();c.translate(0,-118);poly(c,[(-130,0),(130,0),(112,-90*op),(-112,-90*op)],shade(cl,.75));poly(c,[(-116,-4),(116,-4),(101,-80*op),(-101,-80*op)],shade(cl,.95));c.restore();rr(c,-122,-122,244,20,0,'#17325e')
    if mid: mid()
    bg_=cairo.LinearGradient(0,-118,0,0);bg_.add_color_stop_rgb(0,*rgb(shade(cl,1.08)));bg_.add_color_stop_rgb(1,*rgb(shade(cl,.82)));rr(c,-130,-118,260,118,12);c.set_source(bg_);c.fill()
    if op<=0: rr(c,-136,-150,272,46,14,shade(cl,1.2));rr(c,-136,-116,272,8,3,shade(cl,.7))
    for X in(-112,92): rr(c,X,-150 if op<=0 else -114,20,146 if op<=0 else 110,0,'#f2c230',.9)
    rr(c,-26,-108,52,58,9,'#f2c230');rr(c,-26,-108,52,58,9);col(c,'#b98a18');c.set_line_width(4);c.stroke();ell(c,0,-86,9,9,'#3a2a10');poly(c,[(-5,-84),(5,-84),(8,-62),(-8,-62)],'#3a2a10');c.restore()
def openhand(c,x,y,s,sk,sleeve,flip=1,rot=0):
    """an open hand with the palm up that comes from the left (flip 1) or right (-1); the thing lies at x,y"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*flip,s);d=shade(sk,.86)
    line(c,[(-560,150),(-230,60)],sleeve,190);line(c,[(-300,84),(-200,52)],sk,120);rr(c,-230,-20,300,130,60,sk)
    for i,(dy,l) in enumerate(((-6,200),(28,230),(60,215),(90,170))): line(c,[(30,dy+18),(30+l,dy-6)],d if i%2 else sk,42);line(c,[(30,dy+14),(30+l,dy-10)],sk,36)
    line(c,[(-120,0),(-20,-86)],sk,48);c.restore()
