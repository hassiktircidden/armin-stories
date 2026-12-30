"""Lesson 7: marimba, walking bass and brushes that count to five (the waiting room), a warm electric piano with a low flute (Bea), a comic tuba and wood blocks (the stairs)."""
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt,lfilter
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav',dtype='float32');v=resample_poly(v,2,1).astype(np.float32);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n];ax=np.arange(int(D['total']*100)+2)/100
up=lambda e:np.interp(np.arange(n,dtype=np.float32)/SR,ax,e).astype(np.float32)
f=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(7)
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
def mar(m,a=1,d=.7): t=ts(d);return a*(np.sin(2*np.pi*f(m)*t)*np.exp(-t*7)+.30*np.sin(2*np.pi*f(m)*3.93*t)*np.exp(-t*22)+.10*np.sin(2*np.pi*f(m)*9.2*t)*np.exp(-t*45))*(1-np.exp(-t*500))*np.minimum(1,(d-t)/.05)
def bass(m,a=1,d=.55): t=ts(d);return a*(np.sin(2*np.pi*f(m)*t)+.45*np.sin(4*np.pi*f(m)*t)*np.exp(-t*5)+.18*np.sin(6*np.pi*f(m)*t)*np.exp(-t*9))*np.exp(-t*3.2)*(1-np.exp(-t*180))*np.minimum(1,(d-t)/.08)
def ep_(m,a=1,d=3): t=ts(d);return a*np.sin(2*np.pi*f(m)*t+.9*np.exp(-t*3)*np.sin(2*np.pi*f(m)*t))*np.exp(-t*1.1)*(1-np.exp(-t*160))*np.minimum(1,(d-t)/.3)
def flute(m,d,a=1): t=ts(d);v_=.012*np.sin(2*np.pi*4.8*t)*np.minimum(1,t/.6);p=2*np.pi*f(m)*(t+np.cumsum(v_)/SR*.6);return a*np.minimum(1,t/.14)*np.minimum(1,(d-t)/.25)*(np.sin(p)+.22*np.sin(2*p)+.07*np.sin(3*p))
def tuba(m,d=.32,a=1): t=ts(d);p=2*np.pi*f(m)*t;return a*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08)*sum(np.sin(h*p)/h**1.25 for h in range(1,6))
# 1) the waiting room: B flat major, 100 beats a minute, the tune goes up five steps like counting
q=60/100;L=int(q*4*16*SR);x=np.zeros(L+3*SR);sw=lambda b:(int(b)+(.64 if b%1 else 0))*q
BS=[(46,50,53,55),(43,46,50,53),(48,51,55,51),(41,45,48,45),(46,50,53,56),(51,55,58,55),(41,45,48,51),(46,53,46,45)];CH1=[(58,62,65),(58,62,67),(58,63,67),(57,63,65),(58,62,68),(58,63,67),(57,63,65),(58,62,65)]
for b in range(16):
    for k,m in enumerate(BS[b%8]): add(x,sw(b*4+k),bass(m,.85));add(x,sw(b*4+k),noise(.10,30,3000,9000)*(.10 if k%2 else .04))
    for k in(1.5,3.5): [add(x,sw(b*4+k),mar(m,.17,.4)) for m in CH1[b%8]]
ML=[(0,70),(.5,72),(1,74),(1.5,75),(2,77),(4,74),(5.5,70),(6,67),(8,67),(8.5,70),(9,72),(9.5,74),(10,75),(12,77),(13.5,75),(14,72),(16,70),(16.5,72),(17,74),(17.5,77),(18,80),(20,79),(21.5,75),(22,74),(24,72),(25,75),(26,69),(27,72),(28,70),(32,82),(33.5,79),(34,77),(36,74),(37,77),(38,79),(40,79),(41.5,75),(42,72),(44,77),(45,75),(46,74),(47,72),(48,70),(48.5,72),(49,74),(49.5,75),(50,77),(52,82),(54,79),(56,77),(57.5,75),(58,72),(59,69),(60,70)]
for a,m in ML: add(x,sw(a),mar(m,.55,.9))
tip=wrap(x,L)
# 2) Bea: E flat major, three beats, slow; electric piano and low flute
q3=60/76;CH=[(39,55,58,63),(36,55,58,63),(44,56,60,63),(46,56,58,62),(39,55,58,63),(43,55,58,62),(44,56,60,63),(39,55,58,63)];L=int(q3*3*8*SR);x=np.zeros(L+4*SR)
for b,c in enumerate(CH):
    add(x,b*3*q3,ep_(c[0]+12,.55));[add(x,(b*3+k)*q3,ep_(m,.17,1.6)) for k in(1,2) for m in c[1:]]
for a,m,l in((0,67,2),(2,70,1),(3,75,3),(6,72,2),(8,70,1),(9,68,3),(12,67,1),(13,68,1),(14,70,1),(15,74,2),(17,72,1),(18,72,1.5),(19.5,70,1.5),(21,67,3)): add(x,a*q3,flute(m,l*q3+.1,.24))
warm=wrap(x,L)
# 3) the stairs: tuba and wood blocks, C minor, 116 beats a minute
q2=60/116;L=int(q2*32*SR);x=np.zeros(L+2*SR)
def wb(fr,a): t=ts(.09);return a*np.sin(2*np.pi*fr*t)*np.exp(-t*55)
for b in range(8):
    r=(36,36,41,43,36,44,43,36)[b]
    for k in range(4): add(x,(b*4+k)*q2,tuba(r+(0,7,0,7)[k] if r<43 else r-(0,5,0,5)[k],.3,.55));add(x,(b*4+k+.5)*q2,wb((880,1180)[k%2],.20))
    for k,m in enumerate(((60,63,67,72),(75,72,67,63),(65,68,72,77),(74,71,67,65),(63,67,72,75),(77,75,72,68),(67,71,74,77),(72,67,63,60))[b]): add(x,(b*4+k)*q2+.02,mar(m,.42,.4))
hurry=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0',i=0:[s for s in S if w in s['text']][i][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G3=win(sh('bea')[0]['t0']-.4,tt('chair now','t1')+.3)
G2=np.maximum.reduce([win(sh('mistake')[0]['t0']-.2,sh('stairs2')[-1]['t1']+.5,.4),win(sh('down')[0]['t0']-.5,sh('down')[-1]['t1']+.6,.4)])
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a'),('teach2','teach2a')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
al=duck*fade*quiet;out=v.copy()
for m_,e_ in((tip,.058*(1-G2)*(1-G3)),(hurry,.055*G2),(warm,.060*G3)): out+=m_*up(e_*al)
del tip,hurry,warm,m_
def popn(t0,a=.05): t=ts(.09);add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def ding(ms,t0,a=.05,gap=.13): [add(out,t0+i*gap,vibe(m,a,1.2)) for i,m in enumerate(ms)]
def thud(t0,a=.12,fr=80): t=ts(.3);add(out,t0,np.sin(2*np.pi*fr*t)*np.exp(-t*16)*a+noise(.3,28,200,1200)*a*.2)
def click(t0,a=.03): add(out,t0,noise(.05,80,900,2500)*a)
def claps(t0,d,a,seed=1):
    r=np.random.default_rng(seed)
    for i in range(int(d*26)): add(out,t0+r.uniform(0,d),noise(.05,75,900,3200)*a*r.uniform(.4,1))
ding((62,67,70,74),sh('lcard')[0]['t0']-.45,.06)
import ep
for a,n in ep.NUMS[1:]:
    if n<=23 or n==30: ding((81,86),a-.1,.022,.09)
for k in('teach1','teach2'): ding((79,86),sh(k)[0]['t0']-.34,.05,.16)
[thud(a+.1,.05,110) for a in(sh('stairs')[-1]['t0'],sh('stairs')[-1]['t0']+.8,sh('stairs')[-1]['t0']+1.6)]
z=sh('door')[0]['t1'];[thud(sh('door')[0]['t0']+1.75+i*.17,.05,190) for i in range(2)]
claps(tt('A teacher! Five weeks')+.1,2.2,.012,2)
a=sh('hundred')[0]['t0'];ding((70,74,77,82),a-.3,.05,.08)
for a,n in ep.WT: ding((60+[0,2,3,5,7,8,10,12,14,15][n//10-1]+12,),a-.08,.028)
a=ep.WT[9][0];ding((75,79,82,87,91),a+.9,.05,.08);claps(a+.5,3.2,.030,3)
a=sh('speaker')[0]['t0'];ding((76,72),a-.75,.05,.24)
a=tt("Hello, teacher! I'm the doctor");ding((84,),a-1.25,.06)
a=tt('One, two, three!','t1');add(out,a+.2,noise(.7,5,500,2600)*.05*np.minimum(1,np.arange(int(.7*SR))/SR/.1));claps(a+.6,1.6,.03,4)
ding((70,74,77,82),tt('One hundred and one' if 0 else 'Next year? One')+.9,.045,.07)
ding((69,65,62,58),sh('wallet')[-1]['t1']+.15,.045,.14)
for s in sh('sum1')[1:]+sh('sum2'):
    import re
    for m in re.finditer(r'\w+(?: hundred)?',s['text']): popn(s['t0']+(s['t1']-s['t0'])*m.start()/len(s['text'])-.04,.022)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): click(a+.1+i*(b-a)/4,.03)
    ding((79,86),b-.14,.045,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))
print('total',D['total'],'longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',[round(float(rm(a,b,out/.7-v)/rm(a,b,v)),3) for a,b in((28,45),(225,245),(100,114),(288,294))])
