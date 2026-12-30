import cairocffi as cairo
from ep import *
import bg
O='/home/claude/armin-stories/engine/test/pic/'
def P_(n,fn,top='#e6f3f1',bot='#bfdfe0'):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,640,480);c=cairo.Context(s);bg.grad(c,0,0,640,480,top,bot);fn(c);s.write_to_png(O+n+'.png')
for k,n in dict(q1=13,q2=30,q3=14,q4=40,q5=15,q6=50,q7=8,q8=18,q9=80).items(): P_(k,lambda c:numcard(c,320,235,n,1,1.75))
P_('r1',lambda c:dp(c,320,250,14,2.1,'ROOM'));P_('r4',lambda c:dp(c,320,250,40,2.1,'ROOM'))
P_('wt',lambda c:(head_(c,WA,200,240,130,1,'happy','#ffe0d0'),numcard(c,460,235,84,1,1.05)))
P_('nr',lambda c:(head_(c,NO,200,240,130,1,'happy','#e3daf2'),numcard(c,460,235,71,1,1.05)))
P_('be',lambda c:(head_(c,BE,190,240,130,1,'happy','#f6dbe2'),numcard(c,455,235,100,1,.95)))
P_('ar',lambda c:(head_(c,'ArminF',200,240,130,1,'happy','#ffe9c2'),numcard(c,460,235,24,1,1.05)))
P_('tk',lambda c:ticket(c,320,240,1.08,17,-.04))
