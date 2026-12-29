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
    person(c,'Armin',1500,1690,2.55,face=-1,pose='self',mood='wow',t=1.05,look=-1)
    q=open('ep.py').read();i=q.index('def shoe');exec(q[i:q.index('def chicken')],globals())
    rr(c,1150,820,740,330,40,'#23262f');rr(c,1190,858,660,300,24,'#d9ccb4');shoe(c,1385,1010,.95);shoe(c,1690,1010,.95)
def p2(c):
    person(c,'Omar',1250,1650,2.2,face=1,pose='self',mood='happy',t=1.2)
    person(c,'Armin',1650,1850,2.65,face=-1,pose='rest',mood='wow',t=1.2,look=-1)
def p3(c):
    B.dflag(c,'it',1130,60,300);B.dflag(c,'br',1560,60,300)
    person(c,'Leo',1690,1760,2.3,face=-1,pose='rest',mood='serious',t=1.2)
    person(c,'Armin',1250,1800,2.4,face=1,pose='rest',mood='wow',t=1.05,look=1)
def p4(c):
    person(c,'Grace',1700,1700,2.05,face=-1,pose='phone',mood='nervous',t=1.2)
    person(c,'Armin',1260,1800,2.5,face=1,pose='phone',mood='wow',t=1.05,look=1)
def p5(c):
    q=open('ep.py').read();i=q.index('def photo_');exec(q[i:q.index('def staff')],globals())
    photo_(c,1600,390,.78,.05)
    person(c,'Bride',1290,1880,2.5,face=1,pose='rest',mood='wow',t=1.05,look=1)
D={1:('Countries','I am / You are',('NOT MY','BAG!'),'#2a6f97','#12304f',p1),
2:('Jobs','He is / She is',('THE REAL','TEACHER?'),'#2f7d6c','#143a35',p2),
3:('Nationalities','We are',('ONE TEAM','TWO FLAGS?'),'#3b66b0','#17295a',p3),
4:('Names & Phone Numbers','',('WRONG','NUMBER!'),'#6a4391','#2b1a45',p4),
5:('Family','my / his / her',('WHO IS','THIS MAN?'),'#1f7f88','#0b3a45',p5)}
t,g_,l,a,b,p=D[N];cover.story(c,N,t,g_,l,a,b,p)
s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('/home/claude/work/cov/Armin_A1_%02d_Thumbnail.jpg'%N,im,[1,93])
