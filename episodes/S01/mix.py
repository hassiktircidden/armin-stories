"""Special story S01: a cheeky polka with clarinet and plucked bass (the interview), tiptoe notes (Ben in trouble), a brass-band style waltz of joy (the job)."""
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
def reed(m,d,a=1): t=ts(d);p=2*np.pi*f(m)*t+.05*np.sin(2*np.pi*5.5*t);return a*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.07)*sum(np.sin(h*p)/h**1.25 for h in range(1,8))*.6
# 1) the interview: polka in F major, 116
q=60/116;L=int(q*2*32*SR);x=np.zeros(L+3*SR)
CH=[(41,57,60,65),(41,57,60,65),(36,58,60,64),(36,58,60,64),(43,58,62,67),(36,58,60,64),(41,57,60,65),(36,58,60,64),(38,57,62,65),(38,57,62,65),(43,58,62,65),(43,58,62,65),(36,58,60,64),(36,55,58,64),(41,57,60,65),(41,57,60,65)]
for b in range(32):
    c=CH[b%16];add(x,b*2*q,pizz(c[0] if b%2==0 else c[0]+(7 if c[0]<40 else -5),.9,.45))
    for k in(.5,1,1.5) if b%4==3 else (1,): [add(x,(b*2+k)*q+i*.005,nyl(m,.26,.25)) for i,m in enumerate(c[1:])]
    add(x,(b*2+1)*q,noise(.06,55,4000,10000)*.08)
for a_,m,l in((0,72,.4),(.5,74,.4),(1,72,.4),(1.5,69,.4),(2,65,.9),(3,69,.9),(4,70,.4),(4.5,72,.4),(5,70,.4),(5.5,67,.4),(6,64,1.4),(8,70,.4),(8.5,74,.4),(9,79,.9),(10,76,.4),(10.5,74,.4),(11,72,.9),(12,69,.4),(12.5,70,.4),(13,69,.4),(13.5,67,.4),(14,67,1.4),(16,65,.4),(16.5,69,.4),(17,74,.9),(18,72,.4),(18.5,70,.4),(19,69,.9),(20,70,.4),(20.5,74,.4),(21,77,.9),(22,74,1.4),(24,76,.4),(24.5,74,.4),(25,72,.4),(25.5,70,.4),(26,67,.9),(27,64,.9),(28,65,1.8)): add(x,a_*q,clar(m,l*q,.17));add(x,(a_+32)*q,vibe(m+12,.13,.7))
A_=wrap(x,L)
# 2) trouble: tiptoe in C minor, 96
q2=60/96;L=int(q2*4*8*SR);x=np.zeros(L+3*SR)
for b,r in enumerate((48,46,44,43,48,51,53,43)):
    for k in range(4): add(x,(b*4+k)*q2,pizz(r+(0,7,12,7)[k]-(12 if r>50 else 0),.75,.32))
    add(x,(b*4+2.5)*q2,vibe((75,74,72,71,75,79,80,71)[b],.16,.6));add(x,(b*4+3.5)*q2,vibe((72,70,68,67,72,75,77,67)[b],.13,.6))
for a_,m,l in((0,72,.3),(1,75,.3),(2,79,.3),(3,78,.6),(8,68,.3),(9,72,.3),(10,75,.3),(11,74,.6),(16,72,.3),(17,75,.3),(18,79,.3),(19,82,.6),(24,77,.3),(24.5,75,.3),(25,74,.3),(26,71,.8)): add(x,a_*q2,reed(m-12,l*q2,.12))
B_=wrap(x,L)
# 3) the job: happy waltz in B flat, 164
q3=60/164;L=int(q3*3*16*SR);x=np.zeros(L+3*SR)
for b,c in enumerate(((46,58,62,65),(41,58,62,65),(41,57,60,63),(36,57,60,63),(41,57,60,63),(36,57,60,63),(46,58,62,65),(41,58,62,65),(46,58,62,68),(38,58,62,68),(39,58,63,67),(46,58,63,67),(41,58,62,65),(41,57,60,63),(46,58,62,65),(46,58,62,65))):
    add(x,b*3*q3,bass(c[0],.8));[add(x,(b*3+k)*q3+i*.005,nyl(m,.24,.25)) for k in(1,2) for i,m in enumerate(c[1:])]
for a_,m,l in((0,74,2),(2,77,1),(3,82,2),(5,81,1),(6,79,1),(7,77,1),(8,75,1),(9,72,2.6),(12,75,2),(14,79,1),(15,84,2),(17,81,1),(18,82,1),(19,79,1),(20,77,1),(21,74,2.6),(24,82,2),(26,80,1),(27,77,2),(29,74,1),(30,75,1),(31,79,1),(32,82,1),(33,87,2.6),(36,86,1),(37,82,1),(38,77,1),(39,75,1),(40,72,1),(41,69,1),(42,70,3)): add(x,a_*q3,clar(m,l*q3,.17));add(x,a_*q3,reed(m-12,l*q3,.05))
C_=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0',i=0:[s for s in S if w in s['text']][i][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G2=np.maximum(win(sh('wash')[0]['t0']-.4,sh('street')[0]['t0']-.6,.5),win(sh('computer')[0]['t0']+2.5,sh('quiet')[0]['t0']-.5,.4))
SIL=win(sh('quiet')[0]['t0']-.6,sh('turn')[0]['t0']-.3,.3)
G3=win(sh('job')[0]['t0']-.3,D['total']+5)
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a'),('teach2','teach2a')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
al=duck*fade*quiet*(1-SIL);out=v.copy()
for m_,e_ in((A_,.058*(1-G2)*(1-G3)),(B_,.060*G2),(C_,.056*G3)): out+=m_*up(e_*al)
del A_,B_,C_,m_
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
def quack(t0,a=.10,p=1):
    t=ts(.19);fr=(330-170*t/.19*.5)*p;ph=2*np.pi*np.cumsum(fr)/SR;s=sum(np.sin(h*ph)/h**.5 for h in range(1,16));s=sosfilt(butter(2,[700,2300],'bp',fs=SR,output='sos'),s);add(out,t0,a*norm(s)*np.minimum(1,t/.012)*np.minimum(1,(.19-t)/.07))
def slide(t0,a_,b_,d,a=.04): t=ts(d);p=2*np.pi*np.cumsum(a_+(b_-a_)*t/d)/SR;add(out,t0,a*np.sin(p)*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08))
import ep
e=ep.at('He is wearing yellow','With');[quack(sh('down')[-1]['t1']+.02+i*.24,.09,1+.08*i) for i in range(2)];quack(sh('plan')[0]['t1']+.08)
slide(sh('down')[0]['t1']+.05,900,260,.8,.03);a=sh('roll')[0]['t1']+.1;t=ts(2.2);r_=noise(2.2,.01,200,900);add(out,a,r_*.028*np.clip(np.abs(np.sin(np.pi*t/2.2*2)),0,1));a=sh('tea')[0]['t1']+.05;add(out,a,noise(1.5,.01,200,900)*.022)
slide(sh('wash')[1]['t0']-.45,300,1100,.35,.035);a=sh('bell')[0]['t0'];ding((79,75),a-1.15,.07,.42)
a=sh('alarm')[0]['t0']-1.25;b=sh('standup')[-1]['t1']+.3;[beep_(a+i*.42,2900,.020 if any(s['t0']-.1<a+i*.42<s['t1'] for s in S) else .045,.2) for i in range(int((b-a)/.42))]
slide(sh('standup')[-1]['t0']+.1,250,800,.5,.04);[quack(ep.at('A blue tie. And yellow','yellow')+1.0+i*.22,.08,1+.06*i) for i in range(2)]
a=sh('quiet')[0]['t1']+.02;[beep_(a+.05+i*.055,4300,.012,.035) for i in range(5)];[beep_(a-1.9+i*.055,4300,.012,.035) for i in range(5)] if 0 else None
slide(sh('turn')[0]['t0']-1.5,500,900,.5,.03);quack(sh('turn')[1]['t1']+.05,.09)
ding((70,74,77,82,86),sh('job')[0]['t1']+.02,.06,.09);a=sh('job')[-1]['t0'];r=np.random.default_rng(1);[add(out,a+.3+r.uniform(0,2.2),noise(.05,75,900,3200)*.05*r.uniform(.4,1)) for i in range(60)]
ding((74,79,82,86),sh('office')[0]['t1']-.1,.05,.12);ding((64,60,57),sh('office2')[-1]['t1']+.1,.05,.2)
for s in sh('sum1')+sh('sum2'):
    for w in('a shirt','a tie','a jacket','trousers','pyjamas'):
        if w in s['text']: popn(ep.frac(s,w)-.04,.022)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): click(a+.1+i*(b-a)/4,.03)
    ding((79,86),b-.14,.045,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2))
print('total',D['total'],'longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',[round(float(rm(a,b,out/.7-v)/rm(a,b,v)),3) for a,b in((40,60),(146,190),(290,330),(480,490))])
