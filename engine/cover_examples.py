import sys,os,importlib
N=int(sys.argv[1]);R='/home/claude/armin-stories'
W='/home/claude/work/cov/%02d'%N
os.system(f'rm -rf {W}; mkdir -p {W}/st; cp -r {R}/engine/. {W}/; cp {R}/episodes/%02d/*.py {W}/'%N)
open(W+'/tl.json','w').write('{"segs":[],"total":1}')
os.chdir(W);sys.path.insert(0,W);sys.argv=['x']
import cairocffi as cairo,cv2,numpy as np,math
import cover,re,types,cairosvg,io
from rig import *
import bg
from bg import T
src=open('base.py').read().split('\n');g=dict(globals())
exec('\n'.join(l for l in src if 0),g)
a=[i for i,l in enumerate(src) if l.startswith('def flag') or l.startswith('def dflag') or l.startswith('_F') or l.startswith('FL')]
code=[]
for i in a:
    j=i+1
    while j<len(src) and src[j].startswith(' '): j+=1
    code+=src[i:j]
exec('\n'.join(code),globals());B=types.SimpleNamespace(dflag=dflag)
Y='#ffd84d';Wh='#ffffff'
s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
def p1(c):
    for i,k in enumerate(('it','br','ca','jp')): B.dflag(c,k,1150+i*185,205,165)
    person(c,'Armin',1640,1760,2.15,face=-1,pose='self',mood='nervous',t=1.05,look=-1)
    cover.bubble(c,["This isn't","my bag!"],1235,520,1420,690)
def p2(c):
    person(c,'Omar',1290,1650,2.05,face=1,pose='rest',mood='happy',t=1.2)
    person(c,'Armin',1660,1790,2.25,face=-1,pose='self',mood='nervous',t=1.2,look=-1)
    cover.bubble(c,["Who is the real teacher?"],1490,280,1600,470,54)
def p3(c):
    B.dflag(c,'it',1130,210,220);B.dflag(c,'br',1370,210,220)
    person(c,'Leo',1690,1700,2.05,face=-1,pose='rest',mood='happy',t=1.2)
    person(c,'Armin',1290,1770,2.1,face=1,pose='rest',mood='happy',t=1.05,look=1)
def p4(c):
    person(c,'Grace',1690,1690,1.95,face=-1,pose='phone',mood='nervous',t=1.2)
    person(c,'Armin',1300,1770,2.2,face=1,pose='phone',mood='nervous',t=1.05,look=1)
    cover.bubble(c,["Sorry, wrong number!"],1480,280,1390,470,58)
def p5(c):
    q=open('ep.py').read();i=q.index('def photo_');exec(q[i:q.index('def staff')],globals())
    photo_(c,1640,480,.66,.05)
    person(c,'Bride',1310,1800,2.2,face=1,pose='rest',mood='nervous',t=1.05,look=1)
    cover.bubble(c,["Who is this man?"],1600,965,1450,850,58)
D={1:('Countries',[[('I ',Wh),('am',Y)],[('You ',Wh),('are',Y)]],'#2a6f97','#163a5c',p1),
2:('Jobs',[[('He ',Wh),('is',Y)],[('She ',Wh),('is',Y)]],'#2f7d6c','#173f3a',p2),
3:('Nationalities',[[('We ',Wh),('are',Y)],[('They ',Wh),('are',Y)]],'#3b66b0','#1b3263',p3),
4:('Names & Phone Numbers',[[("What's ",Wh)],[('your ',Y),('name?',Wh)]],'#6a4391','#33204f',p4),
5:('Family',[[('my ',Wh),('/ your',Y)],[('his ',Wh),('/ her',Y)]],'#1f7f88','#0d3f49',p5)}
t,l,a,b,p=D[N];cover.lesson(c,N,t,l,'',a,b,p)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('/home/claude/work/cov/Armin_A1_%02d_Thumbnail.jpg'%N,im,[1,93])
