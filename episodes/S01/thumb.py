import cairocffi as cairo,cv2,numpy as np
import cover
from ep import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
c.save();c.translate(-420,-330);c.scale(1.35,1.35);field_(c,'benroom1');c.restore();rr(c,0,0,W,H,0,'#3a2410',.25);bg.lampglow(c,600,500,900,.35)
def lap(): stone_(c,800,560,1.2,None,z=1.12,mood='serious')
person(c,'Ben',690,1050,1.68,mood='nervous',t=1.05,look=1,pose='open')
c.save();c.translate(20,30);x,y,w,h=1190,410,640,440;rr(c,x-30,y-30,w+60,h+60,34,'#10182c');rr(c,x-34,y-36,w+68,h+60,34,'#2a303c');c.save();c.rectangle(x,y,w,h);c.clip();c.translate(x,y-20);stone_(c,w,h,1.2,None,z=1.28,mood='serious');c.restore();poly(c,[(x-90,y+h+100),(x+w+70,y+h+100),(x+w+30,y+h+24),(x-34,y+h+24)],'#aab3c0');rr(c,x-90,y+h+92,w+160,22,10,'#8d98a8');c.restore()
c.save();c.scale(.62,.62);cover.badge(c);c.restore();cover.bubble(c,['What are you','wearing?'],1460,200,1500,500,112)
g=cairo
arrow(c,330,800,520,860,YE,34,1)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_S_01_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%6)),sm(cv2.imread(V%7)),sm(cv2.imread(V%8)),sm(im)]),10,10,0,0,0)]))
