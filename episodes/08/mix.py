"""Lesson 8: whistled bossa nova (the shop), a careful clarinet over a bass that goes down (the till), warm swing (the evening)."""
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
def nyl(m,a=1,d=1.1): t=ts(d);return a*sum(np.sin(2*np.pi*f(m)*h*t+.3*h)/h**1.55*np.exp(-t*(3.2+1.3*h)) for h in range(1,7))*(1-np.exp(-t*500))*np.minimum(1,(d-t)/.06)
def bass(m,a=1,d=.55): t=ts(d);return a*(np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t)*np.exp(-t*5))*np.exp(-t*3)*(1-np.exp(-t*160))*np.minimum(1,(d-t)/.08)
def whistle(m,d,a=1): t=ts(d);p=2*np.pi*np.cumsum(f(m)*(1+.006*np.sin(2*np.pi*5.4*t)*np.minimum(1,t/.35)-.03*np.exp(-t*30)))/SR;return a*np.minimum(1,t/.05)*np.minimum(1,(d-t)/.10)*(np.sin(p)+.05*np.sin(2*p))
def clar(m,d,a=1): t=ts(d);p=2*np.pi*f(m)*t+.03*np.sin(2*np.pi*4.9*t);return a*np.minimum(1,t/.04)*np.minimum(1,(d-t)/.09)*sum(np.sin(h*p)/h**1.5 for h in(1,3,5,7))
# 1) the shop: bossa nova in G major, 122 beats a minute, nylon guitar, soft shaker, a whistled tune
q=60/122;L=int(q*4*16*SR);x=np.zeros(L+3*SR)
CH1=[(43,59,62,66),(43,59,62,64),(45,60,64,67),(38,60,66,69),(47,59,62,66),(40,59,62,67),(45,60,64,67),(38,60,64,66)]
for b in range(16):
    c=CH1[b%8]
    for k,n_ in((0,c[0]),(1.5,c[0]),(2,c[0]+7 if c[0]<44 else c[0]-5),(3.5,c[0])): add(x,(b*4+k)*q,bass(n_,.8 if k in(0,2) else .45))
    for k in((0,1,2.5,3.5) if b%2==0 else (.5,1.5,2.5,3)): [add(x,(b*4+k)*q+i*.009,nyl(m,.24,.5)) for i,m in enumerate(c[1:])]
    for k in range(8): add(x,(b*4+k*.5)*q,noise(.07,48,5000,11000)*(.09 if k in(0,3,6) else .04))
for a_,m,l in((0,74,1.5),(1.5,78,.5),(2,79,1.5),(4,76,2.5),(7,74,.5),(7.5,76,.5),(8,72,1.5),(9.5,76,.5),(10,79,1.5),(12,78,2),(15,74,.8),(16,71,1.5),(17.5,74,.5),(18,78,1.5),(20,76,2.5),(23,74,.8),(24,72,1),(25,74,1),(26,76,1),(27,72,.9),(28,74,3),(32,83,1.5),(33.5,81,.5),(34,79,1.5),(36,76,2.5),(40,79,1.5),(41.5,78,.5),(42,76,1.5),(44,74,2.5),(48,78,1),(49,79,.5),(50,78,1.5),(52,74,2.5),(56,76,.8),(57,72,.8),(58,69,1.3),(60,71,2.6)): add(x,a_*q,whistle(m,l*q,.20))
shop_=wrap(x,L)
# 2) the till: pizzicato bass that goes down step by step and a careful clarinet, E minor, 104
q2=60/104;L=int(q2*4*8*SR);x=np.zeros(L+3*SR)
for b,r in enumerate((52,50,48,47,45,43,42,47)):
    for k in range(4): add(x,(b*4+k)*q2,pizz(r-(12 if k%2 else 0) if r>46 else r+(12 if k%2 else 0),.8,.4))
    [add(x,(b*4+k)*q2,pizz(m,.22,.3)) for k in(1.5,3.5) for m in((64,67,71),(62,66,69),(60,64,67),(59,63,66),(60,64,69),(59,62,67),(57,60,66),(59,63,69))[b]]
for a_,m,l in((0,64,.4),(.5,67,.4),(1,71,.8),(2,70,.4),(3,71,.8),(8,60,.4),(8.5,64,.4),(9,67,.8),(10,66,.4),(11,67,.8),(16,69,.4),(16.5,72,.4),(17,76,.8),(18,75,.4),(19,76,.8),(24,66,.4),(24.5,69,.4),(25,72,.8),(26,71,.4),(27,69,.4),(28,66,.4),(29,63,.4),(30,59,1.2)): add(x,a_*q2,clar(m+(12 if m<60 else 0),l*q2,.17))
till_=wrap(x,L)
# 3) the evening: warm swing in D major, 126, guitar on every beat and a singing clarinet
q3=60/126;L=int(q3*4*8*SR);x=np.zeros(L+3*SR);sw=lambda b:(int(b)+(.64 if b%1 else 0))*q3
for b,c in enumerate(((38,57,62,66),(47,57,62,66),(40,55,59,64),(45,55,61,64),(38,57,60,66),(43,55,59,62),(40,55,59,64),(45,57,61,64))):
    for k in range(4): add(x,sw(b*4+k),bass(c[0]+(0,7,0,7)[k] if c[0]<44 else c[0]-(0,5,0,5)[k],.6)) if k%2==0 else None;[add(x,sw(b*4+k)+i*.006,nyl(m,.22 if k%2 else .13,.22)) for i,m in enumerate(c[1:])]
for a_,m,l in((0,69,.6),(.5,74,.5),(1,78,1.8),(3,76,.5),(3.5,74,.5),(4,71,1),(5,74,2.6),(8,67,.6),(8.5,71,.5),(9,76,1.8),(11,74,.5),(11.5,71,.5),(12,69,1),(13,73,2.6),(16,72,.6),(16.5,74,.5),(17,78,1.5),(19,81,.9),(20,79,1),(21,74,2.6),(24,76,.8),(25,74,.8),(26,71,.8),(27,67,.8),(28,69,.6),(28.5,71,.5),(29,73,.8),(30,74,1.8)): add(x,sw(a_),clar(m,l*q3,.19))
eve_=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0',i=0:[s for s in S if w in s['text']][i][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G2=win(sh('wallet')[0]['t0']+1.2,tt('Why are you laughing','t1')+.1,.5)
G3=win(sh('dinner')[0]['t0']-.5,D['total']+5)
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a'),('teach2','teach2a')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
al=duck*fade*quiet;out=v.copy()
for m_,e_ in((shop_,.060*(1-G2)*(1-G3)),(till_,.058*G2),(eve_,.058*G3)): out+=m_*up(e_*al)
del shop_,till_,eve_,m_
def popn(t0,a=.05): t=ts(.09);add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def ding(ms,t0,a=.05,gap=.13): [add(out,t0+i*gap,vibe(m,a,1.2)) for i,m in enumerate(ms)]
def thud(t0,a=.12,fr=80): t=ts(.3);add(out,t0,np.sin(2*np.pi*fr*t)*np.exp(-t*16)*a+noise(.3,28,200,1200)*a*.2)
def click(t0,a=.03): add(out,t0,noise(.05,80,900,2500)*a)
def claps(t0,d,a,seed=1):
    r=np.random.default_rng(seed)
    for i in range(int(d*26)): add(out,t0+r.uniform(0,d),noise(.05,75,900,3200)*a*r.uniform(.4,1))
ding((67,71,74,79),sh('lcard')[0]['t0']-.45,.06)
for k in('teach1','teach2'): ding((79,86),sh(k)[0]['t0']-.34,.05,.16)
def beep_(t0,fr=1250,a=.028,d=.12): t=ts(d);add(out,t0,a*np.sin(2*np.pi*fr*t)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.02))
a=sh('fly')[0]['t0']-.25;t=ts(.5);add(out,a+.15,.035*np.sin(2*np.pi*(300+900*t)*t)*np.minimum(1,t/.05)*np.minimum(1,(.5-t)/.2));[thud(a+z_,.045,f_) for z_,f_ in((1.72,120),(1.9,170))];ding((76,81),a+2.1,.03,.1)
import ep
for w in('one euro. The choc','six euros','seven euros'): beep_(ep.at('The cake is one' if w[0]=='o' else 'The chocolate is six' if w[0]=='s' and w[1]=='i' else 'The coffee is seven',w.split(' ')[0])-.05)
for (a,n_),m in zip(ep.GO,(74,72,71,69,67,64)): popn(a,.03);ding((m,),a+.25,.035)
ding((64,60,57),sh('sad')[0]['t0']-.5,.045,.22)
ding((74,79,83,86),sh('hood')[0]['t0']-.7,.05,.12)
popn(ep.BACK,.04);[popn(ep.BACK+.1*i,.02) for i in range(1,7)]
z_=[s for s in S if s['text']=='By card, please!'][-1]['t1'];beep_(z_+.12,1250,.03);beep_(z_+.27,1650,.03)
a=sh('door')[0]['t0'];ding((79,75),a-1.0,.07,.42)
add(out,ep.CRK,noise(.10,45,1200,5200)*.10);add(out,ep.CRK+.07,noise(.08,55,1800,6500)*.07);add(out,ep.CRK+.12,noise(.18,22,500,2200)*.05)
ding((74,78,81,86),sh('egg')[-1]['t1']+.15,.045,.09)
for s in sh('sum2')+sh('sum3'):
    import re
    for m in re.finditer(r'[A-Z]',s['text']): popn(s['t0']+(s['t1']-s['t0'])*m.start()/len(s['text'])-.04,.022)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): click(a+.1+i*(b-a)/4,.03)
    ding((79,86),b-.14,.045,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))
print('total',D['total'],'longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',[round(float(rm(a,b,out/.7-v)/rm(a,b,v)),3) for a,b in((30,42),(135,157),(230,262),(350,372))])
