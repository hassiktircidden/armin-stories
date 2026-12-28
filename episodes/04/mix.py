import numpy as np,soundfile as sf,json,re
from scipy.signal import resample_poly,butter,sosfilt
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav',dtype='float32');v=resample_poly(v,2,1).astype(np.float32);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n];ax=np.arange(int(D['total']*100)+2)/100   # envelopes are made 100 times a second, to save memory
up=lambda e:np.interp(np.arange(n,dtype=np.float32)/SR,ax,e).astype(np.float32)
f=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(4)
def add(x,t,s):
    i=int(t*SR)
    if 0<=i<len(x): x[i:i+len(s)]+=s[:len(x)-i]
def keys(m,d=2.2,a=1):
    """soft electric piano"""
    t=np.arange(int(d*SR))/SR;return a*np.sin(2*np.pi*f(m)*t+1.1*np.exp(-t*5)*np.sin(2*np.pi*f(m)*t*2))*np.exp(-t*1.7)*(1-np.exp(-t*220))*np.minimum(1,(d-t)/.08)
def bass(m,d=.9,a=1): t=np.arange(int(d*SR))/SR;return a*(np.sin(2*np.pi*f(m)*t)+.15*np.sin(4*np.pi*f(m)*t))*np.exp(-t*2.6)*(1-np.exp(-t*90))*np.minimum(1,(d-t)/.05)
def clar(m,d,a=1): t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.09)*np.minimum(1,(d-t)/.14);p=2*np.pi*f(m)*t+.10*np.sin(2*np.pi*4.6*t);return a*e*(np.sin(p)+.28*np.sin(3*p)+.08*np.sin(5*p))
def mbox(m,d=1.8,a=1): t=np.arange(int(d*SR))/SR;return a*(np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*3.01*t)*np.exp(-t*6))*np.exp(-t*3)*(1-np.exp(-t*400))
def strg(ms,d,a=1):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.7);return a*e*sum(np.sin(2*np.pi*f(m)*(1+q)*t+k)/(1+.4*i) for i,m in enumerate(ms) for k,q in((0,.0011),(2,-.0013)))
def noise(d,k,lo,hi=None): x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,lo if not hi else [lo,hi],'hp' if not hi else 'bp',fs=SR,output='sos'),x);return x*np.exp(-np.arange(len(x))/SR*k)
norm=lambda x:x/np.abs(x).max()
def wrap(x,L): x=x.copy();x[:len(x)-L]+=x[L:];x=norm(x[:L]);return np.tile(x.astype(np.float32),n//L+1)[:n]
# 1) rainy night: A minor, 84 beats a minute, swung, clarinet every second round
q=60/84;CH=[(45,60,64,67,71),(50,60,65,69,72),(43,59,62,65,69),(48,59,64,67,71),(41,57,60,64,69),(47,57,62,65,69),(40,56,59,62,68),(45,60,64,67,69)];L=int(q*4*16*SR);x=np.zeros(L+4*SR)
for b in range(16):
    c=CH[b%8];o=b*4*q
    for k in(0,2.66): add(x,o+k*q,sum(keys(m,2.0,.24) for m in c[1:]))
    for k,m in((0,c[0]),(1.66,c[0]+7),(3,c[0]+12),(3.66,c[0]+7)): add(x,o+k*q,bass(m,.8,.5))
    for k in range(4): add(x,o+(k+.02)*q,noise(.10,34,3500,9000)*(.10 if k%2 else .05));add(x,o+(k+.66)*q,noise(.05,70,6000)*.045)
for a,m,l in [(0,76,1.6),(2,74,.6),(2.66,72,1.3),(4,69,2.5),(8,71,1.6),(10,74,.6),(10.66,71,1.3),(12,67,2.8),(16,69,1.6),(18,72,.6),(18.66,76,1.3),(20,74,2.5),(24,71,1.3),(25.66,68,1.3),(27,64,1),(28,69,3)]: add(x,(32+a)*q,clar(m-12,l*q,.30))
night=wrap(x,L)
# 2) hurry: the same rain, quicker, low notes, 126 beats a minute
q2=60/126;L=int(q2*32*SR);x=np.zeros(L+2*SR)
for k in range(64):
    b=k//16;r=(45,41,43,40)[b];add(x,k*q2/2,bass(r+(0,0,12,0,7,0,12,10)[k%8],.26,.5));add(x,k*q2/2,noise(.04,80,6000)*(.10 if k%2 else .05))
    if k%4==2: add(x,k*q2/2,sum(keys(m,.35,.18) for m in(r+15 if r!=40 else r+16,r+19,r+24)))
hurry=wrap(x,L)
# 3) mother, wedding: slow waltz for music box and strings in C
q3=60/92;W_=[(48,64,67,72),(45,64,69,72),(41,65,69,72),(43,62,67,71),(48,64,67,72),(52,64,67,71),(53,65,69,72),(43,62,65,71)];L=int(q3*3*8*SR);x=np.zeros(L+4*SR)
for b,c in enumerate(W_):
    o=b*3*q3;add(x,o,strg(c[1:],3.6*q3,.05));add(x,o,bass(c[0],1.4,.3));add(x,o+q3,mbox(c[2],1.2,.10));add(x,o+2*q3,mbox(c[3],1.2,.10))
for a,m in((0,79),(2,76),(3,72),(5,76),(6,77),(7,79),(8,81),(9,79),(12,84),(14,83),(15,79),(17,76),(18,77),(19,76),(20,74),(21,71),(23,74)): add(x,a*q3,mbox(m,1.8,.26))
waltz=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0':[s for s in S if w in s['text']][0][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G2=np.maximum(win(tt('It is eleven')-.6,tt('Grace is in her car')-.3),win(tt('Stop! Grace')-.4,tt("A-R-M-I-N!",'t1')+.3))
G3=np.maximum(win(tt("It's my mother's dress")-.5,tt('Only her dress','t1')+1.0),win(tt('It is nine o')-.7,tt('But what is this')-.2))
G3=np.maximum(G3,win(sh('end')[0]['t0']-.6,D['total']+1))
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a','teach1b'),('teach2','teach2a')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
hush=1-win(tt("Grace's phone is off")-1.0,tt('Quick! Armin calls')-.2,.25)*.85
al=duck*fade*quiet*hush;out=v.copy()
for m_,e_ in((night,.060*(1-G2)*(1-G3)),(hurry,.050*G2),(waltz,.060*G3)): out+=m_*up(e_*al)
del night,hurry,waltz,m_
# very quiet rain, only in scenes that are outside
x=rng.normal(size=8*SR);x=sosfilt(butter(2,[900,5200],'bp',fs=SR,output='sos'),x);k=SR;x[:k]=x[:k]*np.linspace(0,1,k)+x[-k:]*np.linspace(1,0,k);x=np.tile(x[:-k].astype(np.float32),n//(len(x)-k)+1)[:n]
rn=np.maximum.reduce([win(sh(k_)[0]['t0'],sh(k_)[-1]['t1'],.35) for k_ in('doorway','window','off','bike','van','road')]+[win(tt('Who are you?',) if 0 else sh('face:Grace')[0]['t0'],sh('face:Armin')[-1]['t1'],.35)])
out+=x*up(rn*.0035)
def pop(t0,a=.08): t=np.arange(int(.09*SR))/SR;add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def ding(ms,t0,a=.05,gap=.13): [add(out,t0+i*gap,mbox(m,1.1,a)) for i,m in enumerate(ms)]
def bell(t0,a=.045): add(out,t0,mbox(76,1.2,a));add(out,t0+.42,mbox(72,1.5,a))
def buzz(t0): [add(out,t0+i*.55,.03*np.sin(2*np.pi*150*np.arange(int(.32*SR))/SR)*np.hanning(int(.32*SR))) for i in(0,1)]
def ringing(t0,k=2): [ding((79,84,79,84),t0+i*1.0,.035,.09) for i in range(k)]
def bark(t0):
    t=np.arange(int(.20*SR))/SR;y=np.sin(2*np.pi*(190*t+22*(1-np.exp(-t*18))))+.5*np.sin(2*np.pi*(380*t+44*(1-np.exp(-t*18))));add(out,t0,(y*.05+rng.normal(size=len(t))*.012)*np.sin(np.pi*np.minimum(1,t/.20))**.6)
ding((79,84),sh('msg1')[0]['t0']-.35);buzz(sh('msg1')[0]['t0']-.35)
ding((72,76,79,84),sh('lcard')[0]['t0']-.45,.045)
pop(tt('Who are you?')+0);ding((79,84),tt("I'm Grace. I'm at")-.35,.04);ringing(tt('And now his phone')-1.25,1);ringing(tt('And now his phone','t1')+.0,0)
bell(tt('rings the first bell','t1')+.05);bell(tt('She rings the second')+1.6,.03);bell(tt('She rings the third')+1.7,.03)
z=tt('But there is a dog','t1');[bark(z+k) for k in(.08,.36,.80)]
for k in('teach1','teach2'): z=sh(k)[0]['t0'];ding((81,86),z-.34,.04,.16)
for w in('And my phone is at four','Armin? Are you there','The wrong number, and',"It's for Hanna Bell!"): add(out,tt(w)-.32,mbox(64,.5,.05));add(out,tt(w)-.18,mbox(60,.6,.05))
z=tt('the email comes back','t1')-1.2;add(out,z,noise(.25,14,700,2600)*.05);add(out,z+.6,mbox(55,.8,.06))
z=tt('H! Hanna!');ding((72,76,79,84,88),z-.25,.05,.07)
z=tt('Her phone number is 0555 01','t1')+.12;[add(out,z+i*.22,mbox(m,.5,.05)) for i,m in enumerate((67,62,55))]
ringing(tt('Quick! Armin calls','t1')-.9,1);pop(tt('Hello, teacher')-.25)
ding((79,84,88),tt('It is her mother')-.5,.045)
for s in sh('sum1')[1:]: pop(s['t0']-.1,.05)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): add(out,a+.1+i*(b-a)/4,noise(.05,80,900,2500)*.03)
    ding((81,86),b-.14,.035,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))
print('longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',rm(280,300,out/.7-v)/rm(280,300,v),rm(368,395,out/.7-v)/rm(368,395,v))
