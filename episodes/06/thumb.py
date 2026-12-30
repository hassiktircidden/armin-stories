import cairocffi as cairo,cv2,numpy as np,math,sys
import cover,ep
from ep import *
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
def people(c):
    c.save();c.translate(-120,-190);c.scale(1.3,1.3);field_(c,'lostoffice');c.restore();rr(c,0,0,W,H,0,'#1a1024',.45)
    bg.lampglow(c,1250,420,800,.35)
    person(c,'HannaT',560,1800,2.2,face=1,pose='rest',mood='wow',t=1.05,look=1)
    person(c,DO,1520,1820,2.35,face=-1,pose='rest',mood='serious',t=1.2,look=-1)
    rr(c,0,870,W,220,0,'#7a4f33');rr(c,0,850,W,34,8,'#c78f5b');bluebox(c,1060,872,1.3)
    cover.bubble(c,['My ring','is lost!'],560,345,560,580,128);cover.bubble(c,["Don't touch",'that box!'],1440,215,1500,540,128)
cover.story(c,6,'This / That / These / Those','',(' ',' '),'#7d3344','#3a1420',people)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('Armin_A1_06_Thumbnail.jpg',im,[1,93])
V='/home/claude/armin-stories/videos/Armin_A1_0%d_Thumbnail.jpg';sm=lambda i:cv2.resize(i,(320,180),interpolation=cv2.INTER_AREA)
cv2.imwrite('st/tsmall.png',np.vstack([im,cv2.copyMakeBorder(np.hstack([sm(cv2.imread(V%3)),sm(cv2.imread(V%4)),sm(cv2.imread(V%5)),sm(im)]),10,10,0,0,0)]))
