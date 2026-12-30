"""Covers of lessons 1 to 5 in the same style as from lesson 6 on (owner's wish, 30 December 2026):
the place of the story, darker, behind two big faces, two speech bubbles, one important thing in the middle.
usage: python3 engine/cover_examples.py N  -> /home/claude/work/cov/Armin_A1_0N_Thumbnail.jpg"""
import sys,os,ast,types
N=int(sys.argv[1]);R='/home/claude/armin-stories';W='/home/claude/work/cov/%02d'%N
os.system(f'rm -rf {W}; mkdir -p {W}/st; cp -r {R}/engine/. {W}/; cp {R}/episodes/%02d/*.py {W}/'%N)
open(W+'/tl.json','w').write('{"segs":[],"total":1}')
os.chdir(W)
import soundfile,numpy;soundfile.write('voice.wav',numpy.zeros(48000),24000)   # empty voice, base.py wants one
sys.path.insert(0,W)
import cairocffi as cairo,cv2,numpy as np,math,random,re,cairosvg,io
import cover,bg,rig
from rig import *
from bg import T,txt
from parts import *
from things import *
def grab(f,names):
    """take single drawing functions out of a file without running the rest"""
    src=open(f).read()
    for n in ast.parse(src).body:
        nm=n.name if isinstance(n,ast.FunctionDef) else n.targets[0].id if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) else ''
        if nm in names: exec(compile(ast.Module([n],[]),f,'exec'),globals())
grab('base.py',{'flag','dflag','_F','FL'})
B=types.SimpleNamespace(dflag=globals().get('dflag'))
Y='#ffd84d'
def place(c,fn,x,y,z,dark='#141a30',a=.45):
    c.save();c.translate(x,y);c.scale(z,z);fn(c);c.restore();rr(c,0,0,1920,1080,0,dark,a);bg.lampglow(c,1000,420,900,.3)
def two(c,a,b,tx=540):
    cover.bubble(c,a,560,335,tx,580,128);cover.bubble(c,b,1440,215,1500,540,128)
def disc(c,x,y,r,fn,p='#cfe6e4',q='#8fc0b8'):
    ell(c,x,y,r+12,r+12,'#ffffff');c.save();c.new_path();c.arc(x,y,r,0,2*math.pi);c.clip();bg.grad(c,x-r-5,y-r-5,2*r+10,2*r+10,p,q);fn(c);c.restore()
def p1(c):
    grab('ep.py',{'shoe'});place(c,bg.baggage,-250,-170,1.3)
    person(c,'Armin',540,1830,2.3,face=1,pose='rest',mood='wow',t=1.05,look=1)
    person(c,'Adam',1510,1900,2.05,face=-1,pose='rest',mood='serious',t=1.2,look=-1)
    disc(c,1010,670,195,lambda c:(shoe(c,985,625,.72),shoe(c,1040,745,.72)),'#f3e6c4','#d9c48f')
    two(c,["This isn't",'my bag!'],["I'm not",'a clown!'])
def p2(c):
    place(c,bg.classB,-250,-150,1.3)
    person(c,'Armin',540,1830,2.3,face=1,pose='rest',mood='wow',t=1.05,look=1)
    person(c,'Omar',1500,1850,2.2,face=-1,pose='rest',mood='serious',t=1.2,look=-1)
    two(c,["I'm the",'teacher!'],["No! I'm the",'teacher!'])
def p3(c):
    place(c,bg.cafe,-250,-318,1.3)
    person(c,'Armin',540,1830,2.3,face=1,pose='rest',mood='wow',t=1.05,look=1)
    person(c,'Carla',1510,1820,2.25,face=-1,pose='rest',mood='sad',t=1.2,look=-1)
    B.dflag(c,'it',860,540,300);B.dflag(c,'br',900,700,300)
    two(c,['One team,','two flags?'],["It isn't",'so easy!'])
def p4(c):
    grab('ep.py',{'gown','box'});place(c,bg.parkstreet,-330,-300,1.3,'#10122c',.35)
    person(c,'Grace',540,1850,2.2,face=1,pose='rest',mood='nervous',t=1.05,look=1)
    person(c,'Armin',1510,1850,2.3,face=-1,pose='rest',mood='wow',t=1.2,look=-1)
    disc(c,1010,670,200,lambda c:gown(c,1010,600,.85),'#cdbfe8','#8f78bd')
    two(c,['Are you','Anna?'],['Wrong','number!'],470)
def p5(c):
    grab('ep.py',{'photo_'});place(c,bg.farm,-250,-170,1.3,'#0f2a30',.38)
    person(c,'Bride',540,1830,2.25,face=1,pose='rest',mood='wow',t=1.05,look=1)
    person(c,'Groom',1510,1870,2.2,face=-1,pose='rest',mood='serious',t=1.2,look=-1)
    photo_(c,1010,640,.56,.05)
    two(c,['Who is','this man?'],['Is he your','husband?'])
D={1:('Countries','I am / You are',p1),2:('Jobs','He is / She is',p2),3:('Nationalities','We are',p3),4:('Names & Phone Numbers','',p4),5:('Family','my / his / her',p5)}
if __name__=='__main__':
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080);c=cairo.Context(s)
    t,g_,p=D[N];cover.story(c,N,t,g_,(' ',' '),'#2a3a5c','#12182c',p)
    s.write_to_png('t.png');im=cv2.resize(cv2.imread('t.png'),(1280,720),interpolation=cv2.INTER_AREA);cv2.imwrite('/home/claude/work/cov/Armin_A1_%02d_Thumbnail.jpg'%N,im,[1,93])
