import cairocffi as cairo,cv2,numpy as np,math,sys
import cover,ep
from ep import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
def people(c):
    c.save();c.translate(-420,-215);c.scale(1.45,1.45);field_(c,'market');c.restore();rr(c,0,0,W,H,0,'#2a0f1c',.42)
    bg.lampglow(c,1000,420,900,.3)
    person(c,'ArminW',520,1830,2.3,face=1,mood='nervous',t=1.05,look=1)
    person(c,'SamT',1500,1850,2.1,face=-1,mood='happy',t=1.2,look=-1)
    ell(c,1030,662,212,212,'#ffffff');c.save();c.new_path();c.arc(1030,662,200,0,2*PI);c.clip();bg.grad(c,800,450,420,420,'#fff3d8','#f0c98a');wallet(c,1022,672,1.35,-.1);c.restore();T(c,'?',1185,567,190,RD)
    cover.bubble(c,['I have','no wallet!'],545,330,520,590,128);cover.bubble(c,['47 euros,','please!'],1440,215,1500,540,128)
cover.story(c,8,'Shopping','How much is it?',(' ',' '),'#8a3557','#3f1628',people)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_08_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%5)),sm(cv2.imread(V%6)),sm(cv2.imread(V%7)),sm(im)]),10,10,0,0,0)]))
