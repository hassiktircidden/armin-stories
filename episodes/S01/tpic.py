import cairocffi as cairo
from ep import *
O='/home/claude/armin-stories/engine/test/pic/'
def P_(n,fn,top='#fbeef0',bot='#e8d3a8'):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,640,480);c=cairo.Context(s);bg.grad(c,0,0,640,480,top,bot);c.save();c.translate(320,240);fn(c);c.restore();s.write_to_png(O+n+'.png')
P_('ka',lambda c:shirt_(c,0,0,2.0),'#dcecf7','#a9c9dd');P_('kb',lambda c:tie_(c,0,0,1.9));P_('kc',lambda c:jacket_(c,0,0,2.0));P_('kd',lambda c:trousers(c,0,-195,.97));P_('ke',lambda c:trousers(c,0,-195,.97,'#ffcf3f',0,1),'#dcecf7','#a9c9dd');P_('kf',lambda c:skirt_(c,0,0,1.95))
P_('kg',lambda c:person(c,'Ben',0,232,.72,mood='happy',t=1));P_('kh',lambda c:person(c,'ArminSk',0,232,.74,mood='happy',t=1));P_('ki',lambda c:home.cat(c,-10,215,1.4,1,1,'sit'))
