import cairocffi as cairo,cv2,numpy as np,math
import cover,ep
from ep import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
bg.grad(c,0,0,1920,1080,'#1f8a94','#0d4650')
for a in range(18): an=a*PI/9;poly(c,[(1300,480),(1300+2200*math.cos(an),480+2200*math.sin(an)),(1300+2200*math.cos(an+.17),480+2200*math.sin(an+.17))],'#ffffff',.07)
photo_(c,1565,370,.8,.05)
person(c,'Bride',1110,1830,2.35,face=1,pose='rest',mood='wow',t=1.05,look=1)
def big(t,x,y,z,h,w=36):
    c.select_font_face('Poppins',0,1);c.set_font_size(z);c.move_to(x,y);c.text_path(t);c.set_line_join(1);col(c,'#08313a');c.set_line_width(w);c.stroke_preserve();col(c,h);c.fill()
big('WHO IS',55,370,176,'#ffffff',32);big('THIS MAN?',55,580,150,'#ffd84d',32)
cover.badge(c,'A1');cover.topicbox(c,5,'Family','my / his / her')
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_05_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%2)),sm(cv2.imread(V%3)),sm(cv2.imread(V%4)),sm(im)]),10,10,0,0,0)]))
