"""Everything that ep.py files share: finding lines, pictures of faces, phones, tiles, scenes, the speaking part, the test, the frame loop.
Use: from kit import *, then fill kit.SH, kit.INS, kit.Q, kit.QPIC, kit.SAY, kit.TALK, kit.LES, kit.pre, kit.mod, kit.over and call kit.main() at the end (see episodes/05/ep.py)."""
import sys,re,math,subprocess,os,random,numpy as np,cv2
import cairocffi as cairo
import rig,bg,base as B
from rig import *
from bg import T,txt
from parts import *
S=B.S;R=B.R;TOT=B.TOT;W,H,FPS=1920,1080,30;ease,back=B.ease,B.back
for s in S: s['card']=None
A='Armin'
SH=B.SH;SH.clear();INS={};Q={};SAY={};TALK={};LES={};QPIC=[None];OPT=dict(caption_les=(),lcard='lcard')
HOOK=dict(pre=lambda c,b,r,t,cs:None,mod=lambda k,nm,b,r,t,cs,sp:None,post=lambda c,k,nm,X,Y,sc,b,r,t,cs:None,infront=lambda c,b,r,t,cs:None,over=lambda c,b,r,t,cs:None)
def tt(sub,n=0,k='t0'): return [s for s in S if sub in s['text']][n][k]
def sh0(name,k='t0'): return [s for s in S if s['shot']==name][0][k]
P=lambda n,x,y=900,s=1,face=0,pose='rest',mood='happy',who=None,**k:dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,who=who or n,**k)
def field_(c,name):
    s_=cairo.ImageSurface.create_for_data(memoryview(B.getbg(name).copy().data).cast('B'),cairo.FORMAT_RGB24,2880,1620,2880*4);c.save();c.scale(1/1.5,1/1.5);c.set_source_surface(s_);c.paint();c.restore()
def scene(c,name,x=0,y=0,z=1): c.save();c.translate(x,y);c.scale(z,z);field_(c,name);c.restore()
def head_(c,n,x,y,r,t=0,mood='happy',bgc='#ffffff',talk=0):
    """round picture of one face"""
    ell(c,x,y+5,r+7,r+7,'#1c2340',.16);ell(c,x,y,r+7,r+7,'#ffffff');c.save();c.new_path();c.arc(x,y,r,0,2*PI);c.clip();col(c,bgc);c.paint();s=r/118/max(.8,K[n][6]) if K[n][6]<.8 else r/118;person(c,n,x,y+478*s*K[n][6],s,mood=mood,t=t,legs=False,talk=talk);c.restore()
def stopbar(c,la): rr(c,690,34,540,92,46,'#d6293a');rr(c,735,56,14,48,4,'#ffffff');rr(c,760,56,14,48,4,'#ffffff');T(c,'STOP AND LOOK',990,98,50,'#ffffff')
def tk_(t): return B.env[min(len(B.env)-1,int(t*FPS))]
def tkof(s,w,t): v=tk_(t);return v if s['spk']==w and s['t0']-.05<t<s['t1'] and v>.1 else 0
def now_(q,t): z=[s for s in q if s['t0']-.2<=t];return z[-1] if z else q[0]
def segs(r): return [S[i] for i in r['seg']]
def frac(s,sub):
    """time at which a part of a line is spoken (by position in the text)"""
    w=lambda x:sum(4 if ch.isdigit() else 3 if re.match('[A-Z]',ch) and i+1<len(x) and x[i+1]=='-' else 1 for i,ch in enumerate(x))
    k=s['text'].index(sub);return s['t0']+(s['t1']-s['t0'])*w(s['text'][:k])/w(s['text'])
def at(sub,word=None,n=0):
    """time of a word in the line that contains sub"""
    s=[s for s in S if sub in s['text']][n];return frac(s,word or sub)
def pop(t,a,d=.35): return back((t-a)/d)
def tiles(c,word,x,y,w,t0,t1,t,cl='#1d2b45',hi='#d9541e',fc='#fffdf7'):
    """letters or digits that appear one by one between t0 and t1"""
    n=len(word);k=[i for i in range(n) if word[i]!=' '];st=(t1-t0)/max(1,len(k));X=x-(n-1)*w*1.1/2
    for j,i in enumerate(k):
        a=t0+j*st;g=back((t-a+.08)/.22)
        if g<=0: continue
        now=a-.05<t<a+st;z=g*(1.12 if now else 1);c.save();c.translate(X+i*w*1.1,y);c.scale(z,z);rr(c,-w/2,-w*.6+7,w,w*1.2,w*.18,'#1c2340',.2);rr(c,-w/2,-w*.6,w,w*1.2,w*.18,fc);T(c,word[i],0,w*.27,w*.8,hi if now else cl);c.restore()
def phone(c,x,y,s=1,rot=0,bgc='#eaf4f6'):
    """opens a phone; the caller draws on it and calls restore. Screen: -264..264, -432..432"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);rr(c,-296,-452,592,924,66,'#1c2340',.25);rr(c,-290,-460,580,920,64,'#05080f');rr(c,-264,-432,528,864,44,bgc)
def bubble(c,x,y,L,mine,g,z=46):
    if g<=0: return
    c.select_font_face('Poppins',0,1);c.set_font_size(z);w=max(c.text_extents(l)[4] for l in L)+60;h=len(L)*z*1.32+34;c.save();c.translate(x,y);c.scale(g,g);x0=-w if mine else 0;rr(c,x0,0,w,h,30,'#bfe8d0' if mine else '#ffffff')
    for i,l in enumerate(L): T(c,l,x0+30,z*1.18+i*z*1.32+6,z,'#1d2b45','l')
    c.restore()
def clockcard(c,x,y,s,h,m,txt_,g=1,bgc='#1d2b45'):
    """round clock with a big number beside it"""
    if g<=0: return
    c.save();c.translate(x,y);c.scale(s*g,s*g);rr(c,-210,-78,430,156,70,bgc);ell(c,-130,0,64,64,'#fffdf7')
    for a in range(12): an=a*PI/6;line(c,[(-130+math.sin(an)*52,-math.cos(an)*52),(-130+math.sin(an)*58,-math.cos(an)*58)],'#8a93a8',4)
    a=(h%12+m/60)*PI/6;line(c,[(-130,0),(-130+math.sin(a)*32,-math.cos(a)*32)],'#1d2b45',10);a=m*PI/30;line(c,[(-130,0),(-130+math.sin(a)*48,-math.cos(a)*48)],'#d6293a',6);T(c,txt_,72,30,84,'#ffd84d');c.restore()
def carvan(c,x,y,t,mv=0,who=None,mood='sad',s=1,who2=None,beam=True):
    """Grace's delivery car, front to the left, wheels on y"""
    c.save();c.translate(x,y+(math.sin(t*20)*1.5 if mv else 0));c.scale(s,s);ell(c,0,6,350,20,'#0c1020',.4)
    if beam: g=cairo.LinearGradient(-300,0,-900,0);g.add_color_stop_rgba(0,1,.94,.69,.42);g.add_color_stop_rgba(1,1,.94,.69,0);c.new_path();c.move_to(-318,-120);c.line_to(-900,-210);c.line_to(-900,30);c.line_to(-318,-80);c.close_path();c.set_source(g);c.fill()
    c.new_path();c.move_to(-325,-50);c.line_to(-322,-160);c.curve_to(-300,-190,-260,-196,-240,-210);c.curve_to(-200,-300,-170,-330,-110,-330);c.line_to(300,-330);c.curve_to(322,-330,330,-318,330,-296);c.line_to(330,-50);c.close_path();col(c,'#f3efe6');c.fill();rr(c,-325,-110,655,22,0,'#1f7f8c')
    def win(): c.new_path();c.move_to(-222,-206);c.curve_to(-190,-286,-168,-304,-120,-304);c.line_to(30 if who2 else -30,-304);c.line_to(30 if who2 else -30,-190);c.line_to(-222,-190);c.close_path()
    win();col(c,'#7f94bd');c.fill();c.save();win();c.clip()
    if who2: person(c,who2,-22,0,.45,face=-1,mood='nervous',t=t,legs=False)
    if who: person(c,who,-122 if who2 else -108,0,.47,face=-1,mood=mood,t=t,legs=False)
    c.restore();T(c,'CITY POST',182 if who2 else 155,-190,46 if who2 else 54,'#1f7f8c');line(c,[(-22,-180),(-22,-60)],'#cfc8ba',4);ell(c,-314,-116,14,22,'#fff3c4');rr(c,318,-150,12,44,4,'#d6293a')
    for q in(-205,205):
        ell(c,q,-34,60,60,'#22252e');ell(c,q,-34,30,30,'#c9ced8')
        for a in range(4): an=a*PI/2-(t*8 if mv else 0);line(c,[(q,-34),(q+math.cos(an)*28,-34+math.sin(an)*28)],'#7d8594',5)
    c.restore()
def half(c,x0,w,fn): c.save();c.rectangle(x0,0,w,1080);c.clip();fn();c.restore()
def card_(c,x,y,w,h,g,fn,f='#fffdf7'):
    if g<=0: return
    c.save();c.translate(x,y);c.scale(g,g);panel(c,-w/2,-h/2,w,h,f);fn();c.restore()
def notes(c,x,y,t,n=5,dx=300,dy=-220,cl='#1d2b45',s=1,a=1):
    """music that flies from x,y"""
    for i in range(n):
        u=((t*.42+i/n)%1);X=x+dx*u+math.sin(u*9+i)*16;Y=y+dy*u+math.sin(u*7+i*2)*18;al=a*min(1,u*6)*min(1,(1-u)*4);z=s*(.7+.5*u)
        c.save();c.translate(X,Y);c.scale(z,z);c.rotate(.15*math.sin(t*3+i));ell(c,-12,30,17,13,cl,al,-.35)
        if i%2: line(c,[(3,26),(3,-34)],cl,6,al);line(c,[(3,-34),(24,-14)],cl,7,al)
        else: ell(c,34,24,17,13,cl,al,-.35);line(c,[(3,26),(3,-34)],cl,6,al);line(c,[(49,20),(49,-40)],cl,6,al);line(c,[(3,-34),(49,-40)],cl,10,al)
        c.restore()
def lessoncard(c,r,t,n,L1,L2,ex1,ex2,bgc='#5b3f8c',ring='#6f51a6',z1=124,z2=88,who=A,pose='open'):
    la=t-r['a'];s=S[r['seg'][0]];q=segs(r);rr(c,0,0,W,H,0,bgc);ell(c,1500,560,470,470,ring);rr(c,120,150,640,88,44,'#ffd84d');T(c,'LESSON %d OF 40  |  A1'%n,440,210,46,'#1d2b45');T(c,L1,120,430,z1,'#ffffff','l');T(c,L2,120,570,z2,'#ffffff','l');T(c,ex1,120,730,72,'#ffc9a8','l');T(c,ex2,120,830,60,'#ffe08a','l');T(c,"Armin's A1 English Course",120,1000,44,'#ffffff','l')
    c.save();c.new_path();c.arc(1500,560,470,0,2*PI);c.clip();person(c,who,1500,1400,1.72,face=-1,pose=pose,talk=tkof(now_(q,t),A,t),t=t);c.restore();return la
def quiz(c,b,r,t):
    q,op,an,pn=Q[b];z=S[r['seg'][-1]];bg.plain(c,'#ffe3a8','#fff6df');dn=t>=z['t0']-.05
    rr(c,120,56,1680,190,44,'#1d2b45');tag(c,'TEST  %s / 5'%b[-1],310,136,'#ffd84d','#1d2b45',300);T(c,q,1130,172,74 if len(q)<24 else 58 if len(q)<38 else 50,'#ffffff')
    rr(c,160,324,640,600,34,'#1c2340',.16);rr(c,160,310,640,600,34,'#ffffff');c.save();rr(c,170,320,620,580,26);c.clip();bg.grad(c,170,320,620,580,'#dcecf7','#bcd8e8');QPIC[0](c,pn,t,'laugh' if dn else 'happy',dn);c.restore()
    for i,o in enumerate(op):
        g=back((t-r['a']-.5-i*.2)/.35)
        if g<=0: continue
        c.save();c.translate(1330,390+i*190);w=1.04 if dn and i==an else 1;c.scale(g*w,g*w);cl='#ffffff' if not dn else ('#2f9e63' if i==an else '#efe6d2')
        rr(c,-460,-68,920,156,40,'#1c2340',.13);rr(c,-460,-78,920,156,40,cl);tc='#1d2b45' if not dn else ('#ffffff' if i==an else '#b0a898');ell(c,-385,0,42,42,'#ffd84d' if not dn or i==an else '#e2d8c2');T(c,'ABC'[i],-385,17,48,'#1d2b45' if not dn or i==an else '#b0a898');z_=76 if len(o)<16 else 60 if len(o)<22 else 40;T(c,o,45,z_*.34,z_,tc);c.restore()
    if not dn:
        t1=S[r['seg'][-2]]['t1'];u=(t-t1)/(z['t0']-t1-.05)
        if u>0: bar(c,900,945,840,u);T(c,str(max(1,math.ceil((1-u)*4))),1800,985,72,'#e0483c')
    else: rich(c,z['text'],1330,985,52)
def lesson(c,b,r,t,talk,spk):
    """speaking part, score and big test; everything else (teach, sum) comes from LES[b](c,b,r,t,q,la,ar)"""
    q=segs(r);i=max([k for k,s in enumerate(q) if s['t0']-.15<=t] or [0]);s=q[i];la=t-r['a'];on=t<=s['t1']+.05
    nxt=next((z['t0'] for z in S if z['t0']>s['t0']+.01),TOT);u=min(1,max(0,(t-s['t1'])/max(.1,nxt-s['t1']-.3)))
    bg.plain(c,'#cfe8ec' if b[:3]!='tea' else '#e3daf2','#fdf6e3');tk=talk if spk==A and talk>.1 else 0;AR=OPT.get('armin',A)
    ar=lambda x=430,pose='open',mood='happy',f=1,z=1.15:person(c,AR,x,1010,z,face=f,pose=pose,mood=mood,talk=tk,t=t)
    if b in LES: LES[b](c,b,r,t,q,la,ar)
    elif b in('say0','talk0'):
        ar(520,'open','laugh');g=back(la/.4);c.save();c.translate(1230,480);c.scale(max(.01,g),max(.01,g));panel(c,-480,-230,960,460);T(c,'Now you speak!' if b=='say0' else 'Now answer me!',0,-20,104,'#d9541e');T(c,'Listen and repeat.' if b=='say0' else 'Say it out loud.',0,120,64,'#1d2b45');c.restore()
    elif b in SAY:
        tx,ic=SAY[b];ar(290,'open' if on else 'rest',z=1.1);head(c,'Listen and repeat   %s / 5'%b[-1]);panel(c,540,230,1260,600)
        if ic: c.save();c.translate(1170,430);ic(c,t);c.restore()
        rich(c,tx,1170,640,84 if len(tx)<24 else 72 if len(tx)<27 else 60)
        if on: tag(c,'LISTEN',1590,300,'#1d2b45',w=300)
        else: tag(c,'YOUR TURN!',1560,300,'#d9541e',w=380);bar(c,850,730,640,u)
    elif b in TALK:
        qx,ans,pic=TALK[b];last=ans is None;ar(290,('wave' if last and t<s['t0']+1.4 else 'open') if on else 'rest','laugh' if last else 'happy',z=1.1);head(c,'Talk to Armin');x,w=1180,1200
        panel(c,x-w/2,220,w,240);poly(c,[(x-w/2+15,330),(x-w/2-60,380),(x-w/2+15,400)],'#fffdf7');rich(c,qx,x,372,82 if len(qx)<26 else 66 if len(qx)<33 else 54)
        if pic and (on or last): c.save();c.translate(x,700);pic(c,t);c.restore()
        if not last and not on:
            g=back((t-s['t1'])/.35);c.save();c.translate(x,690);c.scale(max(.01,g),max(.01,g));rr(c,-w/2,-170,w,380,44,'#1d2b45');T(c,'YOU',0,-88,46,'#ffd84d');[T(c,l,0,(40 if len(ans)==1 else 0)+k*88,76 if len(l)<27 else 60,'#ffffff') for k,l in enumerate(ans)];c.restore();bar(c,x-330,835,660,u)
    elif b=='bigtest':
        ar(430,'open','laugh' if i==0 else 'happy');g=back(la/.4);c.save();c.translate(1240,500);c.scale(max(.01,g),max(.01,g));panel(c,-500,-330,1000,660);rr(c,-250,-290,500,84,42,'#d6293a');T(c,'BIG TEST',0,-228,58,'#ffffff');T(c,'20 questions',0,-60,118,'#1d2b45');T(c,'Free. No account.',0,40,54,'#0a8577');k=min(1,max(0,(t-q[-1]['t0']+.1)/.35))
        if k>0: rr(c,-430,110,860,170,40,'#ffd84d',k);T(c,'The link is under the video',0,190,52,'#1d2b45','c',k);y=228+math.sin(t*5)*8;line(c,[(0,y-14),(0,y+22)],'#1d2b45',9);line(c,[(-22,y+4),(0,y+26),(22,y+4)],'#1d2b45',9)
        c.restore()
    elif b=='score':
        ar(420,'open','laugh');g=back(la/.4);c.save();c.translate(1230,520);c.scale(max(.01,g),max(.01,g));panel(c,-500,-270,1000,540);T(c,'Your points',0,-130,66,'#1d2b45');T(c,'? / 5',0,70,190,'#d9541e');T(c,'Write it in the comments!',0,195,58,'#0a8577');c.restore()
def nextcard(c,t,n,title,g):
    if g>0: c.save();c.translate(960,130);c.scale(g*.78,g*.78);rr(c,-760,-130,1520,260,40,'#1d2b45');T(c,'NEXT: LESSON %d OF 40'%n,0,-55,42,'#ffd84d');T(c,title,0,55,92,'#ffffff');c.restore()
def islesson(b): return b in LES or b in SAY or b in TALK or b in('say0','talk0','score','bigtest')
def frame(t):
    r=next(q for q in R if q['a']<=t<q['b']);idx=[i for i in r['seg'] if S[i]['t0']-.2<=t];ci=idx[-1] if idx else None;cs=S[ci] if idx else None
    talk=tk_(t);spk=cs['spk'] if cs and t<=cs['t1']+.05 else None;b=r['shot'].split(':')[0];la=t-r['a']
    buf=np.zeros((H,W,4),np.uint8);mk=lambda:cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4)
    if islesson(b) or b in INS or b in Q:
        sf=mk();c=cairo.Context(sf)
        if islesson(b): lesson(c,b,r,t,talk,spk)
        elif b in INS: INS[b](c,r,t)
        else: quiz(c,b,r,t)
    else:
        bgn,cast,_=SH[b];j=R.index(r);u=la/max(.1,r['b']-r['a'])
        def camof(sh):
            q=B.cam(sh)
            return (q[0],min(max(q[1],540),660),1.5) if ':' in sh else q
        cx,cy,z=camof(r['shot']);z*=1+.045*u
        if j and R[j-1]['shot'].split(':')[0]==b and R[j-1]['scene']==r['scene']:
            q=camof(R[j-1]['shot']);e=ease(la/.55);z=q[2]*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        if 'cam' in HOOK: cx,cy,z=HOOK['cam'](b,r,t,cs,cx,cy,z)
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        cv2.warpAffine(B.getbg(bgn),np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]]),(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sf=mk();c=cairo.Context(sf);c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z);HOOK['pre'](c,b,r,t,cs)
        for p in cast:
            k=dict(p);nm=k.pop('n');wh=k.pop('who');k['X']=k.pop('x');k['Y']=k.pop('y');k['sc']=k.pop('s');sp=spk==nm
            HOOK['mod'](k,nm,b,r,t,cs,sp)
            if k.pop('hide',0): continue
            wh=k.pop('as_',wh)
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose'] in('rest','shy') and not k.pop('still',0): k['pose']='open'
                if k['mood'] in('wow','laugh'): k['mood']='happy'
            k.pop('still',0);X,Y,sc=k.pop('X'),k.pop('Y'),k.pop('sc');person(c,wh,X,Y,sc,t=t,**k);HOOK['post'](c,k,nm,X,Y,sc,b,r,t,cs)
        HOOK['infront'](c,b,r,t,cs);c.restore()
        HOOK['over'](c,b,r,t,cs)
    if ci is not None and b not in Q and (not islesson(b) or b in OPT['caption_les']) and b!=OPT['lcard'] and t<=cs['t1']+.8: B.caption(c,ci,t)
    if t>TOT-.8: rr(c,0,0,W,H,0,'#ffffff',min(1,(t-TOT+.8)/.7))
    sf.finish();return buf
def main(crf=22):
    if sys.argv[1]=='s':
        os.makedirs('st',exist_ok=True)
        for t in sys.argv[2:]: cv2.imwrite(f'st/{float(t):07.2f}.jpg',frame(float(t))[:,:,:3])
    elif sys.argv[1]=='sheet':   # contact sheet: python3 ep.py sheet OUT.jpg SECONDS...
        L=[cv2.resize(frame(float(t))[:,:,:3],(960,540),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]
        for im,t in zip(L,sys.argv[3:]): cv2.putText(im,t,(8,26),0,.8,(0,0,255),2)
        while len(L)%2: L.append(np.zeros_like(L[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L),2)]),[1,88])
    else:
        k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf {crf} -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):
            p.stdin.write(frame(f/FPS).tobytes())
            if f%900==0: print(k,f,b,flush=True)
        p.stdin.close()
        if p.wait()==0: os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4');print(k,'OK',flush=True)
