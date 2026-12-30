import cairocffi as cairo
from things import *;import bg,things
from rig import *
import json
O='/home/claude/armin-stories/engine/test/pic/'
def P(n,fn,top='#e6f3f1',bot='#bfdfe0'):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,640,480);c=cairo.Context(s);bg.grad(c,0,0,640,480,top,bot);fn(c);s.write_to_png(O+n+'.png')
CUP=(('#2f6fc4',-36,-.28),('key',2,.10),('#d6293a',34,.26))
one=lambda n,s=1.35:lambda c:thing(c,n,320,245,s)
for k,n in dict(bo='book',pe='pen',po='phone',ky='key',tb='table',cl='clock',ft='photo',ct='computer',bx='box',ch='chair',cu='cup',dk='desk').items(): P(k,one(n))
def near(n,two=False):
    def f(c):
        person(c,'ArminT',150,500,.80,face=1,pose='show',mood='happy',t=1)
        for x,y in(((400,250),(545,250)) if two else ((460,260),)): thing(c,n,x,y,.72 if two else 1.05)
    return f
def far(n,two=False):
    def f(c):
        person(c,'ArminT',150,500,.80,face=1,pose='point',mood='happy',t=1)
        for x in((490,585) if two else (545,)): thing(c,n,x,110,.32 if two else .42)
        line(c,[(375,250),(470,165)],'#2f6f9f',8);line(c,[(470,165),(440,168)],'#2f6f9f',8);line(c,[(470,165),(463,194)],'#2f6f9f',8)
    return f
P('n1',near('box'));P('n2',near('phone',True));P('f1',far('clock'));P('f2',far('chair',True));P('n3',near('cup',True))
P('dc',lambda c:thing(c,'cup',320,290,1.25,stuff=CUP));P('bb',lambda c:bluebox(c,320,360,1.7))
