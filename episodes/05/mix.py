"""Lesson 5: fingerpicked guitar in G (the wedding), a slow accordion and guitar waltz (the lost years), light clapping (the hurry), and a trumpet that plays the song of Mary and Arthur."""
import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt,lfilter
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav',dtype='float32');v=resample_poly(v,2,1).astype(np.float32);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n];ax=np.arange(int(D['total']*100)+2)/100
up=lambda e:np.interp(np.arange(n,dtype=np.float32)/SR,ax,e).astype(np.float32)
f=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(5)
def add(x,t,s):
    i=int(t*SR)
    if 0<=i<len(x): x[i:i+len(s)]+=s[:len(x)-i]
PL={}
def pluck(m,d=1.6,a=1,br=.5):
    """guitar string (Karplus-Strong)"""
    if (m,d,br) not in PL:
        N=int(round(SR/f(m)));x=np.zeros(int(d*SR));b=rng.uniform(-1,1,N);b=lfilter([br],[1,-(1-br)],b);x[:N]=b-b.mean();y=lfilter([1],np.r_[1,np.zeros(N-1),-.4985,-.4985],x);y*=np.minimum(1,(d-np.arange(len(y))/SR)/.15);PL[m,d,br]=y/np.abs(y).max()
    return a*PL[m,d,br]
def bass(m,d=.9,a=1): t=np.arange(int(d*SR))/SR;return a*(np.sin(2*np.pi*f(m)*t)+.12*np.sin(4*np.pi*f(m)*t))*np.exp(-t*2.4)*(1-np.exp(-t*90))*np.minimum(1,(d-t)/.05)
def accord(ms,d,a=1):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.35)*np.minimum(1,(d-t)/.45);return a*e*sum(sum(np.sin(2*np.pi*f(m)*h*(1+q)*t+h)/h**1.5 for h in range(1,6)) for m in ms for q in(0,.0032))
def trp(m,d,a=1):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.09)*(1-.18*np.minimum(1,t/.25));p=2*np.pi*f(m)*t+.05*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.4)*4;b=.55+.45*np.minimum(1,t/.07)
    return a*e*sum(np.sin(h*p)*w*b**(h-1) for h,w in enumerate((1,.75,.5,.3,.17,.09,.05),1))/2.2
def noise(d,k,lo,hi): x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,[lo,hi],'bp',fs=SR,output='sos'),x);return x*np.exp(-np.arange(len(x))/SR*k)
norm=lambda x:x/np.abs(x).max()
def wrap(x,L): x=x.copy();x[:len(x)-L]+=x[L:];x=norm(x[:L]);return np.tile(x.astype(np.float32),n//L+1)[:n]
# 1) the wedding: Travis picking in G, 96 beats a minute
q=60/96;CH=[(43,55,59,62,67),(43,55,59,62,71),(48,55,60,64,67),(43,55,59,62,67),(40,55,59,64,67),(45,57,60,64,69),(50,54,57,62,69),(43,55,59,62,67)];L=int(q*4*16*SR);x=np.zeros(L+4*SR)
for b in range(16):
    c=CH[b%8] if b!=15 else (50,54,57,60,66);o=b*4*q
    for k,(i,a) in enumerate(((0,.55),(3,.28),(2,.30),(4,.30),(0,.42),(3,.28),(2,.30),(3,.22))): add(x,o+k*q/2+(.012 if k%2 else 0),pluck(c[i]+(7 if k==4 and i==0 else 0),1.5,a))
    add(x,o,bass(c[0]-12 if c[0]>45 else c[0],1.2,.25))
for a,m,l in [(16,74,1),(17,71,1),(18,72,.5),(18.5,71,.5),(19,69,1),(20,67,2),(24,76,1),(25,74,1),(26,72,1),(27,71,1),(28,71,3),(48,79,1),(49,78,.5),(49.5,76,.5),(50,74,2),(53,71,1),(54,72,1),(55,76,1),(56,74,2),(58,69,1),(59,66,1),(60,67,3)]: add(x,a*q,pluck(m,1.8,.40,.35))
wed=wrap(x,L)
# 2) the lost years: slow waltz, accordion far away
q3=60/76;W_=[(40,(55,59,64)),(48,(55,60,64)),(43,(55,59,62)),(50,(54,57,62)),(40,(55,59,64)),(45,(57,60,64)),(47,(54,59,63)),(40,(55,59,64))];L=int(q3*3*8*SR);x=np.zeros(L+4*SR)
for b,(r,c) in enumerate(W_):
    o=b*3*q3;add(x,o,accord(c,3.5*q3,.045));add(x,o,bass(r,1.6,.35))
    for k,i in((1,0),(1.5,1),(2,2),(2.5,1)): add(x,o+k*q3,pluck(c[i]+12,1.4,.16,.3))
for a,m,l in((0,71,2),(2,67,1),(3,72,2),(5,71,1),(6,67,3),(9,69,2),(11,66,1),(12,71,2),(14,76,1),(15,72,2),(17,71,1),(18,69,1.5),(19.5,67,.5),(20,66,1),(21,64,3)): add(x,a*q3,accord((m,),l*q3+.25,.10))
lost=wrap(x,L)
# 3) the hurry: short low strings of the guitar, soft claps, 124 beats a minute
q2=60/124;L=int(q2*16*SR);x=np.zeros(L+2*SR)
for k in range(32):
    r=(43,43,48,50)[k//8];add(x,k*q2/2,pluck(r+(0,12,7,12,0,12,7,10)[k%8],.35,.5,.5))
    if k%4==2: add(x,k*q2/2,noise(.07,45,900,3200)*.10);[add(x,k*q2/2+i*.006,pluck(r+j,.4,.16)) for i,j in enumerate((12,16,19,24))]
hurry=wrap(x,L)
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0',i=0:[s for s in S if w in s['text']][i][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G2=win(sh('drive')[0]['t0']-.5,sh('hall')[0]['t0']-.3,.4)
G3=np.maximum.reduce([win(sh('pair:Hanna')[0]['t0']-.5,sh('pair:Hanna')[1]['t1']+.5),win(tt("That's Arthur")-.4,tt('his photo is in my','t1')+.6),win(tt('I have no sister')-.3,tt('From your sister','t0')-.1),win(sh('room')[0]['t0']-.4,tt('No Mary Black here','t1')+.4),win(sh('meet')[0]['t0']-.5,sh('meet2')[-1]['t1']+1.2)])
MEL=[(0,62,1),(1,67,1),(2,71,1),(3,74,2),(5,71,1),(6,72,1),(7,69,1),(8,66,1),(9,67,3)];MQ=.42
P1=sh('rosa')[-1]['t1']+.55;P2=sh('wall')[0]['t0']-.05;P3=sh('road')[0]['t1']+.5
solo=1-np.maximum.reduce([win(P1-.3,P1+12*MQ+.5,.3),win(P2-.2,sh('wall')[-1]['t1']+4.0,.3),win(sh('road')[0]['t0']-.5,P3+12*MQ+.4,.3)])
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');env=np.interp(ax,np.arange(len(env))/100,env);duck=1-.55*np.clip(env/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a','teach1b'),('teach2','tree')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
al=duck*fade*quiet*solo;out=v.copy()
for m_,e_ in((wed,.062*(1-G2)*(1-G3)),(hurry,.050*G2),(lost,.070*G3)): out+=m_*up(e_*al)
del wed,hurry,lost,m_
def room(x):
    """a little echo, so that the trumpet is not sharp"""
    y=x.copy()
    for d,g in((.043,.25),(.081,.18),(.137,.12),(.21,.07)): k=int(d*SR);y[k:]+=g*x[:-k]
    return y
def song(t0,a,mq=MQ,lo=2600,harm=False,times=1):
    x=np.zeros(int((12*mq*times+1.5)*SR))
    for r in range(times):
        for b,m,d in MEL: add(x,(r*12+b)*mq,trp(m,d*mq*.96,1));0
        if harm:
            for b,m,d in((0,59,3),(3,59,3),(6,60,2),(8,60,1),(9,59,3)): add(x,(r*12+b)*mq,trp(m,d*mq*.96,.35))
            for b,r_ in enumerate((43,43,45,43)): add(x,b*3*mq,bass(r_,1.2,.5));[add(x,(b*3+k)*mq,pluck(c,1.0,.35)) for k,c in((1,59 if b!=2 else 60),(2,62))]
    x=room(sosfilt(butter(3,lo,'lp',fs=SR,output='sos'),x));add(out,t0,(x/np.abs(x).max()*a).astype(np.float32))
song(P1,.15);song(P2,.055,.36,900,times=2);song(P3,.15,harm=True)
z=sh('end')[-1]['t1']+.3
def popn(t0,a=.07): t=np.arange(int(.09*SR))/SR;add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def ding(ms,t0,a=.05,gap=.13): [add(out,t0+i*gap,pluck(m,1.2,a,.6)) for i,m in enumerate(ms)]
def knock(t0): t=np.arange(int(.12*SR))/SR;add(out,t0,(np.sin(2*np.pi*170*t)*np.exp(-t*45)*.09+np.sin(2*np.pi*330*t)*np.exp(-t*70)*.04))
ding((67,71,74,79),sh('lcard')[0]['t0']-.45,.07);ding((79,83),sh('find')[1]['t0']-.35,.05)
for w in('This is my mother, and','This is my sister. And','And here are their children'): popn(tt(w)-.2,.04)
z=tt('But the son is not','t0') if [s for s in S if s['text'].startswith('But the son')] else tt('The daughter is ready','t1')-1.6
for k in('teach1','teach2'): ding((79,86),sh(k)[0]['t0']-.34,.06,.16)
a=sh('call')[0]['t0'];[ding((76,79),a+.2+i*.8,.035,.1) for i in range(2)]
e=[s for s in S if s['text']=='Her brother!'][0]['t0'];ding((67,71,74,79,83),e-.25,.06,.07)
z=tt("This is Mr Black's door",'t1')-.6;[knock(z+k) for k in(0,.28,.56)]
z=tt('Goodbye!','t1')+.24;t=np.arange(int(.3*SR))/SR;add(out,z,np.sin(2*np.pi*78*t)*np.exp(-t*16)*.13+noise(.3,28,200,1200)*.03)
z=tt('One minute. Two','t0');[add(out,z-1.6+i*.5,noise(.05,80,900,2500)*.022) for i in range(9)]
z=tt('One, two, three!','t1');add(out,z-.12,noise(.06,60,1500,5000)*.045);add(out,z+.02,noise(.05,70,1500,5000)*.03)
ding((79,75,70),sh('hand')[0]['t0']-.4,.06,.16)
for s in sh('sum1')[1:]: popn(s['t0']-.1,.05)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): add(out,a+.1+i*(b-a)/4,noise(.05,80,900,2500)*.03)
    ding((79,86),b-.14,.05,.14)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
run=mx=0
for k in np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004: run=run+1 if k else 0;mx=max(mx,run)
rm=lambda a,b,x:np.sqrt(np.mean(x[int(a*SR):int(b*SR)]**2));vr=rm(280,300,v)
print('longest silence',mx/100,'peak',np.abs(out).max(),'music/voice',rm(24,34,out/.7-v)/rm(24,34,v),rm(300,309,out/.7-v)/rm(300,309,v),'trumpet/voice',rm(P1,P1+5,out/.7)/rm(24,34,v))
