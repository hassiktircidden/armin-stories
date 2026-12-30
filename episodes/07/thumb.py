import cairocffi as cairo,cv2,numpy as np,math,sys
import cover,ep
from ep import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
def people(c):
    c.save();c.translate(-560,-250);c.scale(1.4,1.4);field_(c,'waiting');c.restore();rr(c,0,0,W,H,0,'#0f2a30',.45)
    bg.lampglow(c,1000,420,900,.3)
    person(c,'ArminF',520,1830,2.3,face=1,pose='rest',mood='nervous',t=1.05,look=1)
    person(c,'Tom',1500,1850,2.2,face=-1,pose='rest',mood='happy',t=1.2,look=-1)
    ell(c,1010,655,212,212,'#ffffff');c.save();c.new_path();c.arc(1010,655,200,0,2*PI);c.clip();bg.grad(c,800,450,420,420,'#cfe6e4','#8fc0b8');sockfoot(c,985,680,.62,1.0);c.restore()
    cover.bubble(c,['My foot','hurts!'],560,330,520,590,128);cover.bubble(c,['Number 13,','please!'],1440,215,1500,540,128)
cover.story(c,7,'Numbers 1-100','How old are you?',(' ',' '),'#1f6f7c','#0f3a42',people)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_07_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%4)),sm(cv2.imread(V%5)),sm(cv2.imread(V%6)),sm(im)]),10,10,0,0,0)]))
