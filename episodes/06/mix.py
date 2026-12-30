"""Lesson 6: plucked strings and a vibraphone on tiptoe (the office and the search), harp and cello (the father's ring), a train rhythm with brushes (the hurry)."""
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt,lfilter
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav',dtype='float32');v=resample_poly(v,2,1).astype(np.float32);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n];ax=np.arange(int(D['total']*100)+2)/100
up=lambda e:np.interp(np.arange(n,dtype=np.float32)/SR,ax,e).astype(np.float32)
f=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(6)
def add(x,t,s):
    i=int(t*SR)
    if 0<=i<len(x): x[i:i+len(s)]+=s[:len(x)-i]
ts=lambda d:np.arange(int(d*SR))/SR
def pizz(m,a=1,d=.55): t=ts(d);return a*sum(np.sin(2*np.pi*f(m)*h*t)/h**1.3*np.exp(-t*(7+3*h)) for h in(1,2,3,4))*(1-np.exp(-t*400))*np.minimum(1,(d-t)/.05)
def vibe(m,a=1,d=2.2): t=ts(d);return a*(np.sin(2*np.pi*f(m)*t)*np.exp(-t*1.8)+.22*np.sin(8*np.pi*f(m)*t)*np.exp(-t*7))*(1+.18*np.sin(2*np.pi*4.6*t))*(1-np.exp(-t*250))*np.minimum(1,(d-t)/.2)
def harp(m,a=1,d=2.4): t=ts(d);return a*sum(np.sin(2*np.pi*f(m)*h*t)/h**1.8*np.exp(-t*(1.5+.9*h)) for h in range(1,6))*(1-np.exp(-t*300))*np.minimum(1,(d-t)/.2)
def cello(m,d,a=1): t=ts(d);p=2*np.pi*f(m)*t+.05*np.sin(2*np.pi*5*t);return a*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6)*sum(np.sin(h*p)/h**1.6 for h in range(1,7))
def noise(d,k,lo,hi): x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x);return x*np.exp(-np.arange(len(x))/SR*k)
norm=lambda x:x/np.abs(x).max()
def wrap(x,L): x=x.copy();x[:len(x)-L]+=x[L:];x=norm(x[:L]);return np.tile(x.astype(np.float32),n//L+1)[:n]
# 1) on tiptoe: D minor, 108 beats a minute, a little swing
q=60/108;L=int(q*4*16*SR);x=np.zeros(L+3*SR);sw=lambda b:(int(b)+(.62 if b%1 else 0))*q
BS=[(38,45,41,45),(38,45,41,40),(43,50,46,50),(45,52,49,45),(38,45,41,45),(46,53,50,46),(43,46,45,43),(38,45,38,37)]
for b in range(16):
    for k,m in enumerate(BS[b%8]): add(x,sw(b*4+k),pizz(m,.75))
    c=((62,65,69),(62,65,69),(62,67,70),(61,64,69),(62,65,69),(62,65,70),(62,67,70),(61,64,69))[b%8]
    for k in(1,3): [add(x,sw(b*4+k)+i*.008,pizz(m,.20,.3)) for i,m in enumerate(c)]
    if b%2: add(x,sw(b*4+3.5),noise(.08,40,2500,7000)*.12)
for a,m in((0,74),(1.5,77),(2,76),(3,74),(4,69),(8,79),(9.5,77),(10,76),(11,74),(12,73),(14,76),(16,77),(17,74),(18,81),(20,82),(21.5,81),(22,77),(24,79),(25,76),(26,74),(27,73),(28,74),(36,81),(37.5,82),(38,81),(40,79),(41,74),(44,76),(45.5,73),(48,77),(50,74),(52,70),(54,74),(56,76),(57,79),(58,77),(59,76),(60,74)): add(x,sw(a),vibe(m,.42))
tip=wrap(x,L)
# 2) the father's ring: harp and cello, F major, slow
q3=60/66;CH=[(41,53,57,60,65),(36,52,55,60,64),(38,53,57,62,65),(46,53,58,62,65),(41,53,57,60,69),(43,55,58,62,67),(48,55,58,60,64),(41,53,57,60,65)];L=int(q3*4*8*SR);x=np.zeros(L+4*SR)
for b,c in enumerate(CH):
    for k,i in enumerate((0,1,2,3,4,3,2,3)): add(x,(b*4+k/2)*q3,harp(c[i],.5 if k==0 else .34))
for a,m,l in((0,60,3),(3,62,1),(4,64,4),(8,65,3),(11,62,1),(12,58,4),(16,57,2),(18,60,2),(20,62,4),(24,60,2),(26,58,2),(28,57,4)): add(x,a*q3,cello(m,l*q3+.4,.20))
warm=wrap(x,L)
# 3) the train is ready: low strings and brushes like wheels, 132 beats a minute, A minor
q2=60/132;L=int(q2*32*SR);x=np.zeros(L+2*SR)
for b in range(8):
    r=(45,45,41,43,45,45,38,40)[b]
    for k in range(8): add(x,(b*4+k/2)*q2,pizz(r+(0,0,12,0,7,0,12,7)[k],.6,.3));add(x,(b*4+k/2)*q2,noise(.05,55,1800,5500)*(.16 if k%4 in(0,1) else .05))
    for k,m in enumerate(((69,72,76),(76,74,72),(69,72,77),(71,74,79),(76,72,69),(72,76,81),(74,77,81),(76,80,83))[b]): add(x,(b*4+k*1.5)*q2,vibe(m,.35,1.0))
hurry=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0',i=0:[s for s in S if w in s['text']][i][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G3=np.maximum.reduce([win(tt('Dora, please')-.3,sh('rule2')[-1]['t1']+.6),win(tt('Liam, look at me')-.5,tt('you are my husband','t1')+3.0),win(sh('ring')[0]['t0']-.8,tt('very happy','t1')+.2)])
G2=np.maximum.reduce([win(sh('go')[0]['t0']-.4,sh('go')[0]['t1']+.7,.4),win(sh('run')[0]['t0']-.7,sh('door')[-1]['t1']+.5,.4)])
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a'),('teach2','teach2a')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
al=duck*fade*quiet;out=v.copy()
for m_,e_ in((tip,.060*(1-G2)*(1-G3)),(hurry,.055*G2),(warm,.070*G3)): out+=m_*up(e_*al)
del tip,hurry,warm,m_
z=sh('end')[-1]['t1']+.3
def popn(t0,a=.05): t=ts(.09);add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def ding(ms,t0,a=.05,gap=.13): [add(out,t0+i*gap,vibe(m,a,1.2)) for i,m in enumerate(ms)]
def thud(t0,a=.12,fr=80): t=ts(.3);add(out,t0,np.sin(2*np.pi*fr*t)*np.exp(-t*16)*a+noise(.3,28,200,1200)*a*.2)
def click(t0,a=.03): add(out,t0,noise(.05,80,900,2500)*a)
ding((62,69,74,77),sh('lcard')[0]['t0']-.45,.06);ding((79,74),tt('But look at Liam')-.35,.045)
a=sh('msg')[0]['t0'];ding((84,88),a-.2,.035,.1)
for k in('teach1','teach2'): ding((79,86),sh(k)[0]['t0']-.34,.05,.16)
a=sh('teeth')[0]['t0']-.25;thud(a+.3,.05,120)
for i in range(9): click(a+1.4+i*.242,.022)
a=tt('And Dora is not fast','t0');[click(a+i*.45,.02) for i in range(9)]
a=tt('This is a good chair','t1');[click(a+.3+i*.11,.03) for i in range(4)];thud(a+.78);thud(a+1.0,.09,60)
a=tt('But the box is closed');[click(a+x,.03) for x in(.3,.42,.54,1.8,1.95)]
for w in('This key','That key','These keys'):
    s=[s for s in S if s['text'].startswith('This key? No')]
    if s: s=s[0];k=s['text'].index(w);z=s['t0']+(s['t1']-s['t0'])*k/len(s['text']);[click(z+.6+i*.07,.02) for i in range(3)]
for s in [s for s in S if s['spk']=='Station']: ding((76,72,79),s['t0']-1.0,.05,.22)
ding((74,77,81,86),tt('And look! The key')-.3,.055,.09);ding((74,78,81,86,90),tt("It's the wedding ring") if [s for s in S if "It's the wedding ring" in s['text']] else 0,.05,.07)
a=tt('The box is open');thud(a,.04,160)
a=sh('fall')[0]['t1'];thud(a+1.1,.12);thud(a+1.35,.08,60);ding((74,69,65,62),sh('bag')[-1]['t1']+.2,.05,.14)
def tr(t0,d,a): x=np.zeros(int((d+.5)*SR));[add(x,i*.31+(.09 if i%2 else 0),noise(.06,45,300,1500)) for i in range(int(d/.31))];x*=np.linspace(1,.2,len(x));add(out,t0,(x*a).astype(np.float32))
tr(sh('bye')[0]['t0']-.2,5.5,.03)
for s in sh('sum1')[1:]:
    import re
    for m in re.finditer(r'[Aa]n? (\w+)',s['text']): popn(s['t0']+(s['t1']-s['t0'])*m.start(1)/len(s['text'])-.1,.035)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): click(a+.1+i*(b-a)/4,.03)
    ding((79,86),b-.14,.045,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))
print('total',D['total'],'longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',[round(float(rm(a,b,out/.7-v)/rm(a,b,v)),3) for a,b in((24,34),(165,185),(280,290),(323,336))])
