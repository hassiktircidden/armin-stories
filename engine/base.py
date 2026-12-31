import json,sys,re,math,subprocess,numpy as np,cv2,os,soundfile as sf
import cairocffi as cairo
from rig import *; import rig,bg
from bg import T,txt
W,H,FPS=1920,1080,30
D=json.load(open('tl.json'));S=D['segs'];TOT=D['total']
x,sr=sf.read('voice.wav');n=int(TOT*FPS)+2;hop=sr//FPS
env=np.array([np.sqrt(np.mean(x[i*hop:(i+1)*hop]**2)) if (i+1)*hop<=len(x) else 0 for i in range(n)]);env=np.clip(env/.13,0,1);env=np.convolve(env,[.25,.5,.25],'same')
C=dict(Turkey='tr:Turkish',UK='gb:British',Ireland='ie:Irish',Italy='it:Italian',Germany='de:German',Poland='pl:Polish',Sweden='se:Swedish',Portugal='pt:Portuguese',Greece='gr:Greek',Spain='es:Spanish',Russia='ru:Russian',Japan='jp:Japanese',China='cn:Chinese',India='in:Indian',Vietnam='vn:Vietnamese',Egypt='eg:Egyptian',Nigeria='ng:Nigerian',Australia='au:Australian',US='us:American',Mexico='mx:Mexican',Brazil='br:Brazilian',Argentina='ar:Argentinian',Colombia='co:Colombian',Scotland='gb-sct:British',Canada='ca:Canadian',Thailand='th:Thai')
CN={k:v.split(':') for k,v in C.items()};N2C={v[1]:k for k,v in CN.items() if k!='Scotland'}
NAMES={'UK':'the UK','US':'the US'}
CW=set(CN)|{'Europe','Asia','Africa','America','North','South'};NW=set(N2C)
FL={}
def flag(k):
    if k not in FL: FL[k]=cairo.ImageSurface.create_from_png(f'flags/{k}.png')
    return FL[k]
def dflag(c,k,x,y,w):
    h=w*.75;c.save();rr(c,x,y,w,h,w*.06);c.clip();c.translate(x,y);c.scale(w/480,w/480);c.set_source_surface(flag(k));c.get_source().set_filter(cairo.FILTER_GOOD);c.paint();c.restore();rr(c,x,y,w,h,w*.06);col(c,'#33405a',.25);c.set_line_width(3);c.stroke()
def pick(t):
    t2=re.sub(r"\b(not|aren't|isn't)( an?| from)? \w+",'',t);r=None
    m=re.findall(r'\w+',t2)
    for w in m:
        if w in CN: r=w
        elif w in N2C and r not in('Scotland',): r=r if r and CN[r][1]==w else N2C[w]
    return r
last=None
for s in S:
    p=pick(s['text']) if not s.get('pair') else None
    k=(s['scene'],s['shot'])
    if p: last=(p,k,s['t0'])
    s['card']=(last[0],last[2]) if last and last[1]==k else None
def P(n,x,y=870,s=1,face=0,pose='rest',mood='happy',**k): return dict(n=n,x=x,y=y,s=s,face=face,pose=pose,mood=mood,**k)
A='Armin'
def tb(n,x,f): return P(n,x,985,.92,f,'desk',legs=False)
door_=[P('Jack',760,face=-1),P('Emma',1010,face=-1),P(A,430,face=1)]
tab=[tb('Marco',430,1),tb('Hanna',700,1),tb('Piotr',960,0),tb('Elsa',1220,-1),tb('Sofia',1490,-1)]
bn=lambda n,x,f,**k:P(n,x,880,.92,f,'rest',sit=True,**k)
be=[bn(A,480,1),bn('Eleni',790,-1),bn('Carmen',1100,-1),bn('Ivan',1420,-1)]
pt=[P(A,330,880,face=1),P('Ana',690,880,face=-1,dance=1,pose='open'),P('Emily',980,880,face=-1,dance=1,pose='up'),P('Diego',1270,880,face=-1,dance=1,pose='open'),P('Lucas',1560,880,face=-1,dance=1,pose='up')]
st=[P('Valentina',1040,800,.9,item='')]
fr=['Jack','Emma','Marco','Yuki','Ada','Ana']
ev=['Ivan','Hanna','Omar','Sofia','Wei','Priya','Liam','Emily','Diego','Eleni']
SH={}
TITLES={1:'The first morning',2:'The blue notebook',3:'Not from Europe',4:'Clue number two',5:'Clue number three',6:'Three more people',7:'The last clue',8:'The meeting',9:'The last page',10:'Your turn!'}
BGC={}
def getbg(n):
    if n not in BGC:
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,2880,1620);c=cairo.Context(s);c.scale(1.5,1.5);getattr(bg,n)(c);s.flush()
        BGC[n]=np.frombuffer(bytes(s.get_data()),np.uint8).reshape(1620,2880,4)
        if len(BGC)>5: BGC.pop(next(iter(BGC)))
    return BGC[n]
def cam(shot):
    b,_,f=shot.partition(':');bgn,cast,dc=SH[b]
    if f:
        p=next(q for q in cast if q['n']==f);ht=rig.K[f][6]*p['s'];top=p['y']-(105*p['s'] if 0 else 0)
        cy=p['y']-430*ht+(100*p['s'] if p.get('sit') else 0)-20
        return (p['x']+p['face']*70,cy,1.55 if b not in('stage','stage2','stage3') else 1.7)
    return dc or (960,540,1.0)
def ease(u): u=max(0,min(1,u));return u*u*(3-2*u)
def back(u): u=max(0,min(1,u))-1;return 1+2.2*u**3+1.2*u*u
# shot runs
R=[]
for i,s in enumerate(S):
    if R and R[-1]['shot']==s['shot'] and R[-1]['scene']==s['scene']: R[-1]['seg'].append(i)
    else: R.append(dict(shot=s['shot'],scene=s['scene'],seg=[i]))
for j,r in enumerate(R):
    a=S[r['seg'][0]];r['a']=0 if j==0 else (a['t0']-.25)
    if j and R[j-1]['scene']!=r['scene']: r['a']=a['t0']-.95
for j,r in enumerate(R): r['b']=R[j+1]['a'] if j+1<len(R) else TOT+1
G=[(S[i]['t1'],S[i+1]['t0'],S[i+1]['scene']) for i in range(len(S)-1) if S[i]['scene']!=S[i+1]['scene']]
CAP={}
def color(w):
    b=re.sub(r'[^A-Za-z]','',w)
    return '#d9541e' if b in CW else '#0a8577' if b in NW else '#27304a'
def caption(c,i,t):
    s=S[i]
    if i not in CAP:
        CAP.clear();z=50;sf_=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,260);k=cairo.Context(sf_);k.select_font_face('Poppins',0,1);k.set_font_size(z)
        ws=s['text'].replace('Am I, a','Am I a').replace('are you, a','are you a').replace('But, who','But who').split();sp=k.text_extents('a b')[4]-k.text_extents('ab')[4];wd=[k.text_extents(w)[4] for w in ws]
        tot=sum(wd)+sp*(len(ws)-1);lim=1500 if tot<1500 else max(tot/2+130,900);L=[[]];cw=0
        for w,d in zip(ws,wd):
            if L[-1] and cw+d>lim: L.append([]);cw=0
            L[-1].append((w,d));cw+=d+sp
        lw=[sum(d for _,d in l)+sp*(len(l)-1) for l in L];bw=max(lw)+90;bh=len(L)*66+34;y0=250-bh
        rr(k,960-bw/2,y0+6,bw,bh,30,'#1c2340',.22);rr(k,960-bw/2,y0,bw,bh,30,'#fffdf7',.97)
        for q,l in enumerate(L):
            xx=960-lw[q]/2
            for w,d in l: k.select_font_face('Poppins',0,1);k.set_font_size(z);col(k,color(w));k.move_to(xx,y0+66+q*66);k.show_text(w);xx+=d+sp
        if s['spk']!='N':
            nm=dict(Class='Everyone',Stone='Miss Stone').get(s['spk'],s['spk']);k.set_font_size(32);d=k.text_extents(nm)[4];h=shade(rig.K[s['spk']][3],.72);rr(k,960-bw/2+26,y0-32,d+44,50,25,h);T(k,nm,960-bw/2+48+d/2,y0+4,32,'#ffffff')
        CAP[i]=sf_
    c.set_source_surface(CAP[i],0,800+(1-ease((t-s['t0']+.2)/.18))*14);c.paint_with_alpha(ease((t-s['t0']+.2)/.18))
def card(c,k,t0,t):
    u=back((t-t0+.05)/.4)
    if u<=0:return
    f,nat=CN[k];nm=NAMES.get(k,k);c.save();c.translate(1660,150);c.scale(u,u);c.translate(-1660,-150)
    rr(c,1430,46,450,214,26,'#1c2340',.18);rr(c,1430,40,450,214,26,'#fffdf7',.98);dflag(c,f,1450,72,196)
    z=38 if len(nat)<10 else 33;T(c,nm,1762,128,z,'#d9541e');poly(c,[(1746,146),(1778,146),(1762,166)],'#8a93a8');T(c,nat,1762,212,z,'#0a8577');c.restore()
MAP=json.load(open('map.json'))
def mp(lo,la): return 960+(lo+168-170)*0,0
MC={}
def worldmap(out,cur):
    key=(tuple(out),tuple(cur))
    if key not in MC:
        s=cairo.ImageSurface(cairo.FORMAT_ARGB32,920,640);c=cairo.Context(s)
        base={'Europe':'#7b8fd9','Asia':'#f0b04a','Africa':'#7cbf6b','North America':'#e58a72','South America':'#d977a8','Oceania':'#58b8bd','TR':'#d23f4a'}
        for r,p in MAP:
            h=base[r]
            if r in out: h='#cfd3dc'
            if cur and r in cur: h='#d23f4a' if False else base[r]
            c.new_path();wr=min(a[0] for a in p)<-170 and max(a[0] for a in p)>150
            for q,(lo,la) in enumerate(p):
                if wr and lo<0: lo+=360
                X=(lo+170)/355*910+5;pass
                Y=(84-max(-58,la))/142*560+10
                c.line_to(X,Y)
            c.close_path();col(c,h);c.fill_preserve();c.set_line_width(1.2);c.stroke()
        MC[key]=s
    return MC[key]
PG={'page1':([],['Europe']),'page2':(['Europe'],['Asia']),'page3':(['Europe','Asia'],['Africa']),'page4':(['Europe','Asia','Africa'],['North America','South America']),'page5':(None,None)}
XY={'Europe':(520,150),'Asia':(700,170),'Africa':(485,315),'North America':(190,175),'South America':(290,390)}
def page(c,r,t):
    bgn='#2f6fc4';out,cur=PG[r['shot']]
    c.set_source_rgb(*rgb('#c99b6d'));c.paint()
    for i in range(12): rr(c,0,i*92,1920,3,0,'#b98a5c',.7)
    full=' '.join(S[i]['text'] for i in r['seg']);wide=out is None
    X,Wd=(360,1200) if wide else (70,820)
    rr(c,X-22,62,Wd+44,970,28,'#1c2340',.2);rr(c,X-22,50,Wd+44,970,28,bgn);rr(c,X,70,Wd,930,14,'#fffaf0')
    line(c,[(X+92,70),(X+92,1000)],'#f0a0a0',3)
    c.select_font_face('Patrick Hand',0,0);z=60 if not wide else 58;c.set_font_size(z)
    y=172;lh=78
    for q in range(11): line(c,[(X,y+14+q*lh),(X+Wd,y+14+q*lh)],'#bcd3ea',2)
    for i in r['seg']:
        s=S[i];u=(t-s['t0'])/(s['t1']-s['t0'])
        if u<=0: break
        for sent in re.findall(r'[^.!?]+[.!?]+\s*',s['text']+' ') if 0 else [s['text']]:
            ws=sent.split();xx=X+118;ch=int(max(0,min(1,u*1.05))*len(sent));cnt=0
            for w in ws:
                c.select_font_face('Patrick Hand',0,0);c.set_font_size(z);d=c.text_extents(w)[4]
                if xx+d>X+Wd-24: xx=X+118;y+=lh
                sh=w[:max(0,ch-cnt)];cnt+=len(w)+1
                b=re.sub('[^A-Za-z]','',w);col(c,'#d9541e' if b in CW else '#2a3d78');c.move_to(xx,y);c.show_text(sh);xx+=d+15
            y+=lh
    if wide: return
    rr(c,948,150,930,720,30,'#1c2340',.2);rr(c,948,140,930,720,30,'#dff1f5');T(c,'Where is the owner from?',1413,212,44,'#27304a')
    c.set_source_surface(worldmap(out,cur),953,240);c.paint()
    c.save();c.translate(953,240)
    def X_(k,u):
        x,y=XY[k];g=back(u);c.save();c.translate(x,y);c.scale(g,g);line(c,[(-34,-34),(34,34)],'#ffffff',26);line(c,[(34,-34),(-34,34)],'#ffffff',26);line(c,[(-34,-34),(34,34)],'#d6293a',15);line(c,[(34,-34),(-34,34)],'#d6293a',15);c.restore()
    for k in out: X_(k,1)
    last=S[r['seg'][0]]
    for i in r['seg']:
        if re.search("not from|America",S[i]['text']): last=S[i];break
    u=t-last['t0']-(last['t1']-last['t0'])*(.8 if len(cur)==1 else .3)
    if u>0:
        if len(cur)==1:
            X_(cur[0],u/.4)
        else:
            for q,k in enumerate(cur):
                x,y=XY[k];p=1+.1*math.sin(t*5+q*PI);c.save();c.translate(x,y);c.scale(p*back(u/.4),p*back(u/.4));ell(c,0,0,42,42,'#ffffff');T(c,'?',0,22,62,'#d9541e');c.restore()
        T(c,('Not from '+cur[0]) if len(cur)==1 else 'North or South America?',460,600,44,'#d6293a' if len(cur)==1 else '#d9541e',a=min(1,u/.3))
    c.restore()
def dn(c,arr): pass
def frame(t):
    r=next(q for q in R if q['a']<=t<q['b']);idx=[i for i in r['seg'] if S[i]['t0']-.2<=t];cs=S[idx[-1]] if idx else None;ci=idx[-1] if idx else None
    talk=env[min(len(env)-1,int(t*FPS))];spk=cs['spk'] if cs and t<=cs['t1']+.05 else None
    buf=np.zeros((H,W,4),np.uint8)
    if r['shot'] in PG:
        sfc=cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4);c=cairo.Context(sfc);page(c,r,t)
    else:
        b=r['shot'].split(':')[0];bgn,cast,_=SH[b];cm=cam(r['shot']);j=R.index(r);u=(t-r['a'])/max(.1,r['b']-r['a'])
        z=cm[2]*(1+.035*u);cx,cy=cm[0],cm[1]
        if j and R[j-1]['shot'].split(':')[0]==b and R[j-1]['scene']==r['scene']:
            q=cam(R[j-1]['shot']);e=ease((t-r['a'])/.7);z=q[2]*1.035*(1-e)+z*e;cx=q[0]*(1-e)+cx*e;cy=q[1]*(1-e)+cy*e
        cx=min(max(cx,960/z),1920-960/z);cy=min(max(cy,540/z),1080-540/z)
        M=np.float32([[z/1.5,0,960-cx*z],[0,z/1.5,540-cy*z]])
        cv2.warpAffine(getbg(bgn),M,(W,H),dst=buf,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        sfc=cairo.ImageSurface.create_for_data(memoryview(buf.data).cast('B'),cairo.FORMAT_RGB24,W,H,W*4);c=cairo.Context(sfc)
        c.save();c.translate(960-cx*z,540-cy*z);c.scale(z,z)
        if b=='town': bg.boat(c,t-r['a'])
        if b=='chair': 
            g=back((t-S[r['seg'][0]]['t1']-.2)/.5)
            if g>0: notebook(c,960,588,1.15*g,.12);
            for a in range(8):
                if g>0: an=a*PI/4+t*.4;line(c,[(960+math.cos(an)*88,585+math.sin(an)*88),(960+math.cos(an)*112,585+math.sin(an)*112)],'#f7b52c',7)
        for p in cast:
            k=dict(p);nm=k.pop('n');X=k.pop('x');Y=k.pop('y');sc=k.pop('s');k.pop('behind',0)
            sp=spk==nm
            if sp:
                k['talk']=talk if talk>.1 else 0
                if k['pose'] in('rest','desk','shy') and not k.get('item'):
                    tx=cs['text'];lg=k.get('legs',1)
                    k['pose']=('wave' if re.match('Hi|Hello|Hey',tx) else 'self' if re.search(r"I'm|My name|my ",tx) else 'open') 
                if k['mood']=='wow': k['mood']='happy'
                if re.search(r'sad|lost\.|Sorry|Oh no',cs['text']): k['mood']='sad' if 'sad' in cs['text'] or 'Oh' in cs['text'] else k['mood']
                if k.get('dance'): k['dance']=.35
            if b=='uni': Y=930-14*(t-r['a'])*1.0 if t-r['a']<17 else 700;sc=.72-.012*min(17,t-r['a']);Y=max(720,Y)
            if b=='stage3':
                gv=t>next(q['t0'] for q in S if q['text'].startswith('Yes. Now'))+1.6
                if nm==A: k['item']='closed' if gv else None;k['pose']='show' if gv else 'rest'
                elif not gv: k['pose']='hold'
            if b=='garden' and cs and 'laugh' in cs['text'] and nm!=A: k['mood']='laugh'
            if b=='stage' and cs and 'sad' in cs['text']: k['mood']='sad'
            if b=='stage2' and nm==A and r['shot']!='stage2': k['mood']='happy';k['blush']=0;
            if b=='friends' and nm in('Priya','Minh') and cs and cs['spk']=='Yuki': k['pose']='wave' if nm in ' '.join(S[i]['text'] for i in idx[-2:]) else 'rest'
            if b=='repeat' and cs and t>cs['t1']: k['mood']='happy';k['talk']=.5*abs(math.sin(t*9)) if t<cs['t1']+1.3 and cs.get('pair') else 0
            person(c,nm,X,Y,sc,t=t,**k)
        if b=='table': bg.tablefg(c,t)
        if b=='party' or b=='party_sad': bg.partyfg(c,t)
        c.restore()
        if b=='hello':
            g=back((t-.2)/.6);c.save();c.translate(640,430);c.scale(max(.01,g),max(.01,g));T(c,'The Blue',0,-60,150,'#1f4f9c');T(c,'Notebook',0,95,150,'#1f4f9c');rr(c,-250,150,500,72,36,'#e0784f');T(c,'A2 English Story',0,201,42,'#ffffff');c.restore()
            for i,k in enumerate(['tr','gb','it','jp','br','ng','mx','au']):
                g=back((t-.6-i*.12)/.5)
                if g>0: w=118*g;dflag(c,k,75+i*142-w/2+59-59+12,78+math.sin(t*2+i)*9,w)
        if b=='repeat':
            if cs and cs.get('pair'):
                nm,nat=cs['pair'];k=nm.replace('the ','');q=S.index(cs)-min(i for i in r['seg'] if S[i].get('pair'));g=back((t-cs['t0']+.2)/.35)
                rr(c,640,86,1200,850,44,'#1c2340',.16);rr(c,640,76,1200,850,44,'#fffdf7');c.save();c.translate(1240,300);c.scale(max(.02,g),max(.02,g));dflag(c,CN[k][0],-220,-165,440);c.restore()
                a2=ease((t-cs['t0']-(cs['t1']-cs['t0'])*.45)/.2);T(c,nm[0].upper()+nm[1:],1240,600,104,'#d9541e');T(c,nat,1240,740,104,'#0a8577',a=a2)
                T(c,f'{q+1} / 23',1760,140,32,'#8a93a8')
                v=(t-cs['t1'])/1.7
                if v>0: T(c,'Your turn! Repeat.',1240,838,40,'#27304a');rr(c,940,866,600,20,10,'#e6e8ee');rr(c,940,866,max(20,600*min(1,v)),20,10,'#f2b632')
            else: T(c,'Listen and repeat',1240,480,100,'#1f4f9c');
        if b=='end':
            for i,s in enumerate(["What's your name?   My name is ...","Where are you from?   I'm from ..."]): g=ease((t-r['a']-1-i*1.3)/.5);rr(c,960-560,60+i*118,1120,98,40,'#fffdf7',.97*g);T(c,s,960,126+i*118,46,['#1f4f9c','#d9541e'][i],a=g)
        if cs and cs.get('card') and b not in('repeat','end','hello'): card(c,*cs['card'],t)
        if ci is not None and not cs.get('pair') and t<r['b'] and not(t>cs['t1']+.9): caption(c,ci,t)
    if r['shot']!='hello' and r['shot'] not in PG: rr(c,28,28,236,54,27,'#1f4f9c',.9);T(c,'Armin  |  A2',146,66,29,'#ffffff')
    for a,b_,sc in G:
        if a+.25<t<b_-.05:
            A0,B0=a+.25,b_-.05;u=ease((t-A0)/.3);v=ease((t-(B0-.3))/.3);x0=W*v;x1=W*u
            rr(c,x0,0,max(0,x1-x0),H,0,['#1f4f9c','#1f7f8c','#c8553d','#6b5aa8'][sc%4])
            if u>.6 and v<.3:
                if sc<10: T(c,f'Scene {sc}',960,470,54,'#ffe08a')
                T(c,TITLES[sc],960,590,110,'#ffffff')
    if t<.4: rr(c,0,0,W,H,0,'#ffffff',1-t/.4)
    if t>TOT-.8: rr(c,0,0,W,H,0,'#ffffff',min(1,(t-TOT+.8)/.7))
    sfc.finish();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        for t in sys.argv[2:]: cv2.imwrite(f'st/{float(t):07.2f}.jpg',frame(float(t))[:,:,:3])
    else:
        k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset veryfast -crf 20 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 p{k}.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):
            p.stdin.write(frame(f/FPS).tobytes())
            if f%600==0: print(k,f,b,flush=True)
        p.stdin.close()
        if p.wait()==0: os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4');print(k,'OK',flush=True)
