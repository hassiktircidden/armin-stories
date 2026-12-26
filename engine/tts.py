import re,json,numpy as np,soundfile as sf,os,sys
from kokoro_onnx import Kokoro
V=dict(N='af_heart',Armin='am_michael',Jack='bm_george',Emma='bf_alice',Marco='am_puck',Hanna='af_bella',Piotr='am_fenrir',Elsa='af_sarah',Sofia='bf_isabella',Yuki='af_kore',Wei='am_echo',Omar='bm_fable',Ada='af_aoede',Eleni='bf_isabella',Carmen='af_nova',Ivan='am_onyx',Liam='bm_lewis',Ana='af_bella',Emily='af_sarah',Diego='am_fenrir',Lucas='am_puck',Valentina='bf_emma',Adam='am_onyx',Rosa='bf_emma')
C=[('Turkey','Turkish'),('the UK','British'),('Ireland','Irish'),('Italy','Italian'),('Germany','German'),('Poland','Polish'),('Sweden','Swedish'),('Portugal','Portuguese'),('Greece','Greek'),('Spain','Spanish'),('Russia','Russian'),('Japan','Japanese'),('China','Chinese'),('India','Indian'),('Vietnam','Vietnamese'),('Egypt','Egyptian'),('Nigeria','Nigerian'),('Australia','Australian'),('the US','American'),('Mexico','Mexican'),('Brazil','Brazilian'),('Argentina','Argentinian'),('Colombia','Colombian')]
def chunks(t):
    out=[]
    for s in re.findall(r'[^.!?:]+[.!?:]+"?\s*',t+' '):
        s=s.strip()
        if out and len(out[-1])+len(s)<72: out[-1]+=' '+s
        else: out.append(s)
    return out
segs=[];pg=0;scene=shot=None
for l in open('script.txt'):
    l=l.strip()
    if not l: continue
    if l[0]=='!': pg=float(l[1:]);continue
    if l[0]=='#': scene=int(l[1:])
    elif l[0]=='@':
        shot=l[1:]
    else:
        spk,t=l.split(': ',1)
        for c in chunks(t): segs.append(dict(scene=scene,shot=shot,spk=spk,text=c,gap=pg));pg=0
k=Kokoro('model.onnx','voices.bin')
os.makedirs('a',exist_ok=True);t=0.6;SR=24000;prev=None;parts=[]
for i,s in enumerate(segs):
    v=V[s['spk']];gb=v[0]=='b'
    say=s['text'].replace('Am I, a clown?','Am I... a clown?').replace('Yes, I...','Yes, I').replace('Where... you','Where, hmm, you').replace('You... from','You, hmm, from').replace("No, I'm...","No, I'm").replace('the US','the U.S').replace('The US','The U.S').replace('UK','U.K').replace('Minh','Min').replace('"','').replace('U.K.','U.K.')
    a,_=k.create(say,voice=v,speed=0.76 if s['spk']=='N' else 0.8,lang='en-gb' if gb else 'en-us')
    e=np.where(np.abs(a)>0.008)[0];a=a[max(0,e[0]-600):e[-1]+1800]
    a=a/np.sqrt(np.mean(a[np.abs(a)>0.02]**2))*0.105
    a=np.clip(a,-.95,.95);f=min(400,len(a));a[-f:]*=np.linspace(1,0,f)
    if prev:
        g=0.45 if prev['spk']==s['spk'] and prev['shot']==s['shot'] else 0.7
        if prev['scene']!=s['scene']: g=.9
        g+=s.get('gap',0)
        if prev.get('pair'): g=1.9
        t+=g
    s['t0']=round(t,3);t+=len(a)/SR;s['t1']=round(t,3);parts.append((s['t0'],a));prev=s
    if i%20==0: print(i,len(segs),round(t),flush=True)
tot=t+4.5
x=np.zeros(int(tot*SR),np.float32)
for t0,a in parts:
    j=int(t0*SR);x[j:j+len(a)]+=a
sf.write('voice.wav',x,SR);json.dump(dict(total=tot,segs=segs),open('tl.json','w'))
print('DONE',tot)
