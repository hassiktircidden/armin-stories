import numpy as np,soundfile as sf,json
from scipy.signal import resample_poly,butter,sosfilt
D=json.load(open('tl.json'));S=D['segs'];SR=48000
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);n=int(D['total']*SR);v=np.pad(v,(0,max(0,n-len(v))))[:n]
def f(m): return 440*2**((m-69)/12)
def pluck(m,d=2.2,a=1):
    t=np.arange(int(d*SR))/SR;return a*np.exp(-t*2.6)*(1-np.exp(-t*300))*(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-t*3)+.1*np.sin(6*np.pi*f(m)*t)*np.exp(-t*5))
def pad(m,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/.9)*np.minimum(1,(d-t)/.9);return e*(np.sin(2*np.pi*f(m)*t)+np.sin(2*np.pi*f(m)*1.003*t))*.25
rng=np.random.default_rng(1);bar=3.2;ch=[(60,64,67,71),(57,60,64,67),(53,57,60,64),(55,59,62,67)]
loop=np.zeros(int(bar*16*SR)+4*SR)
def add(x,t,s): i=int(t*SR);x[i:i+len(s)]+=s[:max(0,len(x)-i)]
for b in range(16):
    c=ch[b%4]
    for m in c[:3]: add(loop,b*bar,pad(m-12,bar+.8))
    for q in range(8):
        if q in(0,3,4,6) or rng.random()<.35: add(loop,b*bar+q*bar/8,pluck(c[int(rng.integers(0,4))]+12,a=.5))
L=int(bar*16*SR);loop[:len(loop)-L]+=loop[L:];loop=loop[:L]
m=np.tile(loop,n//L+1)[:n];m/=np.abs(m).max()
p=np.zeros(n);g=np.zeros(n)
def tt(q,k='t0'): return [s for s in S if q in s['text']][0][k]
def noise(d,k,lo,hi=None):
    x=rng.normal(size=int(d*SR));x=sosfilt(butter(2,lo if not hi else [lo,hi],'hp' if not hi else 'bp',fs=SR,output='sos'),x);return x*np.exp(-np.arange(len(x))/SR*k)
def kick(d=.3,f0=62): t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(f0*t+9*(1-np.exp(-t*30))))*np.exp(-t*11)
def tense(a,b,st):
    t=a;i=0
    while t<b:
        add(p,t,pluck([45,45,57,45,48,45,57,52][i%8],.5,.5));add(p,t,noise(.04,90,5000)*(.2 if i%2 else .1))
        if i%4==0: add(p,t,kick()*.6)
        t+=st;i+=1
    ax=np.arange(n)/SR;np.maximum(g,np.interp(ax,[a-.1,a+.6,b-.5,b],[0,1,1,0]),out=g)
tense(tt('at five o','t1')-1.5,tt('Omar is in the street')+1,.42);tense(tt('It is four fifty-nine')-.3,tt('Who is the teacher here')-.6,.24)
p*=g
sad=np.zeros(n);t_=tt("Omar isn't happy now")-.6;e_=tt("I'm a tired man",'t1')+.6
for b_ in range(int((e_-t_)/4)+1):
    c_=[(57,60,64),(53,57,60),(48,55,64),(55,59,62)][b_%4]
    for q_,m_ in enumerate((c_[0],c_[1]+12,c_[2]+12,c_[1]+12)): add(sad,t_+b_*4+q_,pluck(m_,3.2,.5))
    for m_ in c_: add(sad,t_+b_*4,pad(m_-12,4.8))
sg=np.interp(np.arange(n)/SR,[t_-1,t_+.4,e_-.6,e_+.6],[0,1,1,0]);sad*=sg/np.abs(sad).max()
env=np.convolve(np.abs(v)[::480],np.ones(40)/40,'same');duck=1-.55*np.clip(np.interp(np.arange(n),np.arange(len(env))*480,env)/.04,0,1)
fade=np.interp(np.arange(n)/SR,[0,.8,D['total']-3,D['total']],[0,1,1,0])
ax=np.arange(n)/SR;q0=min(s['t0'] for s in S if s['shot']=='say0');q1=min(s['t0'] for s in S if s['shot']=='end');quiet=np.interp(ax,[q0-1.2,q0-.2,q1-.6,q1+.6],[1,0,0,1])
for sh_ in(('teach1','teach1a','teach1b'),('teach2','teach2b')):
    z_=[s for s in S if s['shot'] in sh_];quiet*=np.interp(ax,[z_[0]['t0']-.6,z_[0]['t0']-.1,z_[-1]['t1']+.1,z_[-1]['t1']+.7],[1,.25,.25,1])
out=v*1.0+(m*.05*(1-g)*(1-sg)+p*.05/.8+sad*.045)*duck*fade*quiet

def boing(t0,f0=190,f1=520,a=.09):
    t=np.arange(int(.55*SR))/SR;fr=f0+(f1-f0)*np.minimum(1,t/.18)+45*np.sin(2*np.pi*17*t)*np.exp(-t*4);add(out,t0,a*np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*5))
def bell(m_,t0,a=.06): add(out,t0,pluck(m_,1.3,a))
def pop(t0): t=np.arange(int(.09*SR))/SR;add(out,t0,.12*np.sin(2*np.pi*(420+3500*t)*t)*np.exp(-t*40))
def horn(t0):
    t=np.arange(int(.35*SR))/SR;add(out,t0,.05*np.sign(np.sin(2*np.pi*330*t))*np.exp(-t*2)*np.minimum(1,(.35-t)/.05))
x=tt('Who is the real teacher','t1')+.4
for i,m_ in enumerate((72,76,79,84)): bell(m_,x+i*.13,.05)
for q in('card1','card2','card3','card4','coat','hat','shirt'): pop([s for s in S if s['shot']==q][0]['t0']-.2)
for q in('teach1','teach2'):
    z=[s for s in S if s['shot']==q][0]['t0'];bell(79,z-.3,.04);bell(84,z-.15,.04)
z=[s for s in S if s['shot']=='fall'][0]['t0']-.25+.8;add(out,z,kick(.35,70)*.10);add(out,z,noise(.2,18,200,1500)*.05)
z=[s for s in S if s['shot']=='phone'][0]['t0']-.25
for k in range(2):
    for i in range(8): bell(88 if i%2 else 84,z+k*.9+i*.07,.022)
add(out,tt('The class is open')-.12,kick(.25,80)*.09)
for i,m_ in enumerate((72,76,79,84,88)): bell(m_,tt("She's OK! She's at home")-.6+i*.1,.035)
z=[s for s in S if s['shot']=='sum1']
for s in z[1:]: pop(s['t0']-.1)
for q in('quiz1','quiz2','quiz3','quiz4','quiz5'):
    z=[s for s in S if s['shot']==q];a=z[-2]['t1'];b=z[-1]['t0']
    for i in range(4): add(out,a+.1+i*(b-a)/4,pluck(88,.25,.03))
    bell(84,b-.12,.03);bell(91,b,.03)
sf.write('mix.wav',np.stack([out,out],1).astype(np.float32),SR)
