import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n];ax=np.arange(n)/SR
f=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(3)
def add(x,t,s):
    i=int(t*SR)
    if 0<=i<len(x): x[i:i+len(s)]+=s[:len(x)-i]
def guitar(m,d=1.1,a=1):
    """plucked nylon string (Karplus-Strong, softened)"""
    N=int(SR/f(m));L=int(d*SR);b=rng.uniform(-1,1,N);b=np.convolve(b,np.ones(9)/9,'same');o=np.zeros(L);k=int(np.ceil(L/N))
    for i in range(k): j=i*N;o[j:j+N]=b[:L-j];b=.5*(b+np.roll(b,1))*.994
    return a*o*np.minimum(1,(L-np.arange(L))/(.1*SR))
def bass(m,d=.5,a=1): t=np.arange(int(d*SR))/SR;return a*np.sin(2*np.pi*f(m)*t)*np.exp(-t*4)*(1-np.exp(-t*120))
def flute(m,d,a=1): t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.12)*np.minimum(1,(d-t)/.18);return a*e*(np.sin(2*np.pi*f(m)*t+.12*np.sin(2*np.pi*5*t))+.18*np.sin(4*np.pi*f(m)*t))
def noise(d,k,lo,hi=None): x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,lo if not hi else [lo,hi],'hp' if not hi else 'bp',fs=SR,output='sos'),x);return x*np.exp(-np.arange(len(x))/SR*k)
def drum(d=.35,f0=70): t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f0*t+5*(1-np.exp(-t*30))))*np.exp(-t*9)
norm=lambda x:x/np.abs(x).max()
# 1) cafe theme: bossa guitar in D, 112 beats a minute, flute melody every second round
q=60/112/2;bar=8*q;CH=[(50,62,66,69,73),(47,59,62,66,69),(52,59,62,67,71),(45,57,61,64,67),(50,62,66,69,73),(55,59,62,66,71),(52,59,62,67,71),(45,57,61,64,67)]
loop=np.zeros(int(bar*16*SR)+4*SR)
MEL=[(0,78,3),(3,76,1),(4,74,4),(8,73,3),(11,71,1),(12,69,4),(16,71,2),(18,74,2),(20,76,4),(24,74,3),(27,73,1),(28,69,4),(32,78,2),(34,81,2),(36,78,4),(40,79,3),(43,78,1),(44,74,4),(48,76,3),(51,74,1),(52,71,4),(56,73,2),(58,76,2),(60,74,4)]
for b in range(16):
    c=CH[b%8]
    for k in(0,3,5): add(loop,(b*8+k)*q,sum(guitar(m,.9,.33) for m in c[1:]))
    for k,m in((0,c[0]),(4,c[0]+7),(7,c[0])): add(loop,(b*8+k)*q,bass(m,.6,.55))
    for k in range(8): add(loop,(b*8+k)*q,noise(.05,70,6000)*(.05 if k%2 else .085))
for a,m,l in MEL: add(loop,(64+a)*q,flute(m-12,l*q*1.05,.32))
L=int(bar*16*SR);loop[:len(loop)-L]+=loop[L:];loop=norm(loop[:L]);m=np.tile(loop,n//L+1)[:n]
# 2) match: hand drums and a low guitar riff, 138 beats a minute
q2=60/138/2;L2=int(q2*64*SR);mt=np.zeros(L2+2*SR)
for k in range(64):
    z=k%16
    if z in(0,6,10): add(mt,k*q2,drum(.4,62)*.9)
    if z in(4,12): add(mt,k*q2,drum(.25,110)*.5)
    add(mt,k*q2,noise(.05,75,5000)*(.16 if z%4==0 else .07))
    add(mt,k*q2,guitar([50,50,57,50,53,50,57,55][k%8]-(0 if k<32 else 2),.4,.5)) if z%2==0 or z in(3,11) else None
mt[:len(mt)-L2]+=mt[L2:];mt=norm(mt[:L2]);mt=np.tile(mt,n//L2+1)[:n]
# 3) father and son: slow single notes
sd=np.zeros(int(24*SR)+4*SR)
for b,c in enumerate(((50,57,65,69),(48,55,64,67),(46,58,62,65),(45,57,61,64))):
    for k,m_ in enumerate((c[0],c[1],c[2],c[3],c[2],c[1])): add(sd,b*6+k,guitar(m_,2.6,.7))
sd[:4*SR]+=sd[24*SR:];sd=norm(sd[:24*SR]);sd=np.tile(sd,n//len(sd)+1)[:n]
sh=lambda k:[s for s in S if s['shot']==k];tt=lambda w,k='t0':[s for s in S if w in s['text']][0][k]
win=lambda a,b,r=.6:np.interp(ax,[a-r,a+r,b-r,b+r],[0,1,1,0])
G2=np.maximum.reduce([win(0.2,sh('twoflags')[0]['t0']-.2,.2),win(sh('run')[0]['t0']-.4,sh('ref')[0]['t0']),win(sh('side')[0]['t0'],tt('Two and two','t1')+.6),win(sh('duel')[0]['t0'],tt('One question')-.2)])
G3=np.maximum(win(tt('Leo is our son')-.6,tt('Where are our flags','t1')+.5),win(tt('Leo walks to Enzo')-.3,tt("I'm sorry, too, Papa")+1.5))
hush=1-win(tt('One question'),tt("It isn't in the goal")-.3,.35)
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');duck=1-.55*np.clip(np.interp(np.arange(n),np.arange(len(env))*480,env)/.04,0,1);fade=np.interp(ax,[0,.6,D['total']-3,D['total']],[0,1,1,0])
q0=sh('say0')[0]['t0'];q1=sh('end')[0]['t0'];quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for g_ in(('teach1','teach1a','teach1b'),('teach2','teach2b')):
    z=[s for s in S if s['shot'] in g_];quiet*=np.interp(ax,[z[0]['t0']-.6,z[0]['t0']-.1,z[-1]['t1']+.1,z[-1]['t1']+.7],[1,.2,.2,1])
out=v+(m*.058*(1-G2)*(1-G3)+mt*.05*G2+sd*.055*G3)*duck*fade*quiet*hush
# soft effects
def pop(t0,a=.09): t=np.arange(int(.09*SR))/SR;add(out,t0,a*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def tone(m_,t0,a=.04): add(out,t0,guitar(m_,1.2,a*3))
def kickball(t0): add(out,t0,drum(.18,95)*.11);add(out,t0,noise(.06,60,300,1800)*.04)
def cheer(t0,d=2.4,a=.030): x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,[350,1900],'bp',fs=SR,output='sos'),x);e=np.interp(np.arange(len(x))/SR,[0,.35,.9,d],[0,1,.8,0]);add(out,t0,x*e*a*3)
def whistle(t0,d=.45): t=np.arange(int(d*SR))/SR;add(out,t0,.018*np.sin(2*np.pi*2100*t+3*np.sin(2*np.pi*28*t))*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.08))
x=tt('And why is Armin here','t1')+.5
for i,k in enumerate((74,78,81,86)): tone(k,x+i*.14)
for k in('pair1','pair2','pair3','pair4','pair5','leo','shirt'): pop(sh(k)[0]['t0']-.2)
for k in('teach1','teach2'): z=sh(k)[0]['t0'];tone(81,z-.32);tone(86,z-.15)
z=sh('slip')[0]['t1']-.1;add(out,z+.38,drum(.35,72)*.13)
for w in('Goal! One for the blue','Goal again! Two'): z=tt(w)-.2;kickball(z-.75);cheer(z)
for w in('Goal! One for the green','And goal again'): z=tt(w)-.2;kickball(z-.7);cheer(z,2.8,.04)
whistle(tt('The referee is Arg','t1')-1.1)
z=tt('The ball is very, very fast','t1')-.1;kickball(z);kickball(z+1.0);cheer(z+1.3,2.2,.03)
cheer(tt('Café Mondo is full','t1')-.3,2.2,.018)
z=sh('message')[0]['t0']+1.8
for i in range(2): add(out,z+i*.35,.03*np.sin(2*np.pi*[1175,1568][i]*np.arange(int(.3*SR))/SR)*np.exp(-np.arange(int(.3*SR))/SR*9))
for s in sh('sum1')[1:]: pop(s['t0']-.1,.05)
for k in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=sh(k);a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): add(out,a+.1+i*(b-a)/4,noise(.05,80,900,2500)*.03)
    tone(81,b-.14,.035);tone(86,b,.035)
out*=.7
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
e=np.convolve(np.abs(out)[::4800],np.ones(5)/5,'same')
run=mx=0
for i,k in enumerate(np.abs(out)[:len(out)//480*480].reshape(-1,480).max(1)<.004): run=run+1 if k else 0;mx=max(mx,run)
print('longest silence',mx/100,'peak',np.abs(out).max())
