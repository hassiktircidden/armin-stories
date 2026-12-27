import cairocffi as cairo,cv2,numpy as np
import cover
from rig import *; from bg import T
import bg
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
bg.grad(c,0,0,1920,1080,'#2f7d6c','#1f5a4e');rr(c,0,0,1920,34,0,'#b98a5c');rr(c,0,1046,1920,34,0,'#b98a5c')
for a in range(18): an=a*PI/9;poly(c,[(1350,520),(1350+2200*math.cos(an),520+2200*math.sin(an)),(1350+2200*math.cos(an+.17),520+2200*math.sin(an+.17))],'#ffffff',.06)
person(c,'Omar',1130,1650,2.2,face=1,pose='self',mood='happy',t=1.2)
ell(c,1500,1090,420,60,'#0d2a24',.35)
person(c,'Armin',1610,1820,2.6,face=-1,pose='rest',mood='wow',t=1.2,look=-1)
def big(t,x,y,z,h,w=36):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);c.move_to(x,y);c.text_path(t);c.set_line_join(1);col(c,'#13233c');c.set_line_width(w);c.stroke_preserve();col(c,h);c.fill()
big('REAL',60,440,270,'#ffffff');big('TEACHER?',60,660,186,'#ffd84d',32)
cover.badge(c,'A1');cover.topicbox(c,2,'Jobs','He is / She is')
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_02_Thumbnail.jpg',im,[1,93]);cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA),10,10,10,950,0)]))
