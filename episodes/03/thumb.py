import cairocffi as cairo,cv2,numpy as np
import cover,base as B
from rig import *; from bg import T
import bg
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
bg.grad(c,0,0,1920,1080,'#4a86e0','#1d4fa8')
for a in range(18): an=a*PI/9;poly(c,[(1350,480),(1350+2200*math.cos(an),480+2200*math.sin(an)),(1350+2200*math.cos(an+.17),480+2200*math.sin(an+.17))],'#ffffff',.07)
def fl(k,x,y,w,r):
    c.save();c.translate(x,y);c.rotate(r);line(c,[(0,900),(0,-20)],'#e3cfa0',22);B.dflag(c,k,0 if r>0 else -w,-10,w);c.restore()
fl('it',1215,120,330,-.06);fl('br',1500,130,400,.10)
person(c,'Leo',1690,1720,2.15,face=-1,pose='rest',mood='serious',t=1.2)
person(c,'Armin',1210,1760,2.35,face=1,pose='self',mood='wow',t=1.05,look=1,gloves=1)
def big(t,x,y,z,h,w=36):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);c.move_to(x,y);c.text_path(t);c.set_line_join(1);col(c,'#13233c');c.set_line_width(w);c.stroke_preserve();col(c,h);c.fill()
big('ONE TEAM',55,400,152,'#ffffff',30);big('TWO FLAGS?',55,610,152,'#ffd84d',30)
cover.badge(c,'A1');cover.topicbox(c,3,'Nationalities','We are / They are')
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_03_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%1)),sm(cv2.imread(V%2)),sm(im)]),10,10,10,310,0)]))
