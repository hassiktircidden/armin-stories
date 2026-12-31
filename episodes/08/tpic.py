import cairocffi as cairo
from ep import *
import bg
O='/home/claude/armin-stories/engine/test/pic/'
def P_(n,fn,top='#fbeef0',bot='#e8c9d2'):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,640,480);c=cairo.Context(s);bg.grad(c,0,0,640,480,top,bot);fn(c);s.write_to_png(O+n+'.png')
P_('sc',lambda c:bankcard(c,320,240,1.35,-.05));P_('sm',lambda c:(note(c,290,220,1.15,rot=-.05),coin(c,500,330,62),coin(c,410,370,54,'2')))
P_('sw',lambda c:wallet(c,320,245,1.8,-.06))
for k,n,p in(('se','cheese','8 €'),('st','tomatoes','5 €'),('sf','fish','14 €')): P_(k,lambda c:(good(c,n,250,270,1.6),price(c,500,120,1.05,p)))
P_('sq',lambda c:[person(c,w,90+i*115,448,.64,face=1,mood='happy',t=i) for i,w in enumerate(('Cu4','Cu3','Cu2','Cu1',RU))])
P_('sl',lambda c:(c.save(),c.scale(.46,.46),c.translate(-420,-30),field_(c,'tillbg'),person(c,'SamT',1420,960,1.4,mood='happy',t=1),counter(c,700,1400,800,'#8d98a4','#5d6a74'),good(c,'coffee',930,715,.95),good(c,'cheese',1160,720,.95),disp(c,1,930,300,1.2,47),c.restore()))
