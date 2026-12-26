import cairocffi as cairo,cv2,numpy as np
import ep
from rig import *; from bg import T
import bg
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
bg.grad(c,0,0,1920,1080,'#ffcf3f','#ff9f43')
for a in range(18):
    an=a*PI/9;poly(c,[(1330,560),(1330+2200*math.cos(an),560+2200*math.sin(an)),(1330+2200*math.cos(an+.17),560+2200*math.sin(an+.17))],'#ffffff',.17)
person(c,'Armin',1330,1290,1.9,face=0,pose='up',mood='wow',t=1.2)
c.save();c.translate(1330,890);c.scale(.98,.98);c.translate(-960,-700);rr(c,380,455,1160,520,44,'#2c2f3a');rr(c,416,490,1088,450,28,'#d9ccb4');ep.shoe(c,620,760,1.05);ell(c,960,700,100,100,'#e02b2b');ell(c,928,664,26,22,'#ffffff',.8);ep.chicken(c,1290,650,1.35,.25);c.restore()
for w,(t,z,h) in zip((375,600),(('NOT MY',215,'#ffffff'),('BAG!',330,'#d6293a'))):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);c.move_to(70,w+(50 if z>300 else 0));c.text_path(t);c.set_line_join(1);col(c,'#1d2b45');c.set_line_width(34);c.stroke_preserve();col(c,h);c.fill()
rr(c,60,40,230,120,40,'#1d2b45');T(c,'A1',175,130,88,'#ffd84d')
rr(c,60,800,600,220,40,'#1d2b45');T(c,'Countries',360,890,80,'#ffffff');T(c,'I am / You are',360,980,62,'#ffd84d')
s.write_to_png('t.png');cv2.imwrite('Armin_A1_01_Thumbnail.jpg',cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA),[1,93])
