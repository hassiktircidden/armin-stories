import re,json,hashlib,numpy as np,soundfile as sf,os,sys
from kokoro_onnx import Kokoro
V=dict(N='af_heart',Armin='am_michael',Jack='bm_george',Emma='bf_alice',Marco='am_puck',Hanna='af_bella',Piotr='am_fenrir',Elsa='af_sarah',Sofia='bf_isabella',Yuki='af_kore',Wei='am_echo',Omar='bm_fable',Ada='af_aoede',Eleni='bf_isabella',Carmen='af_nova',Ivan='am_onyx',Liam='bm_lewis',Ana='af_bella',Emily='af_sarah',Diego='am_fenrir',Lucas='am_puck',Valentina='bf_emma',Adam='am_onyx',Rosa='bf_emma')
V.update(Enzo='bm_george',Carla='af_nova',Leo='am_fenrir');V['Emma']='bf_alice';V['Omar']='bm_fable'
V.update(Grace='af_aoede',Black='am_onyx',Hanna='af_bella',Liam='bm_lewis')
V.update(Mary='af_sarah')  # lesson 5: Hanna's mother
V.update(Dora='bf_isabella',Station='af_nova')  # lesson 6
V.update(Tom='am_puck',Walter='bm_george',Nora='bf_emma',Bea='af_sarah')  # lesson 7
V.update(Sam='bm_lewis',Ruth='af_nova')  # lesson 8
V.update(Ben='am_fenrir',Kate='af_sarah',Nina='af_jessica',Stone='bf_emma')  # special story S01
CROWD=('am_fenrir','bf_emma','bm_george','af_sarah')   # speaker Class: four voices at once
V['Class']=CROWD[0]
PT=dict(Walter=.93,Nora=.95,Bea=.9,Ruth=.91,Mary=.92,Black=.96,Dora=.93)
C=[('Turkey','Turkish'),('the UK','British'),('Ireland','Irish'),('Italy','Italian'),('Germany','German'),('Poland','Polish'),('Sweden','Swedish'),('Portugal','Portuguese'),('Greece','Greek'),('Spain','Spanish'),('Russia','Russian'),('Japan','Japanese'),('China','Chinese'),('India','Indian'),('Vietnam','Vietnamese'),('Egypt','Egyptian'),('Nigeria','Nigerian'),('Australia','Australian'),('the US','American'),('Mexico','Mexican'),('Brazil','Brazilian'),('Argentina','Argentinian'),('Colombia','Colombian')]
DW='zero one two three four five six seven eight nine'.split()
def speak(x):
    """phone numbers digit by digit, spelled names letter by letter, email addresses with at and dot"""
    x=re.sub(r'(\w+)@example.com',r'\1, at, example, dot, com',x)
    x=re.sub(r'\b\d{4}\b|\b01(?=\.\.\.)',lambda m:', '.join(DW[int(d)] for d in m[0]),x)
    return re.sub(r'\b(?:[A-Z]-)+[A-Z]\b',lambda m:', '.join(m[0].split('-')),x)
def chunks(t):
    t=t.replace('.com','\u2024com');out=[]
    for s in re.findall(r'[^.!?:]+[.!?:]+"?\s*',t+' '):
        s=s.strip()
        if out and len(out[-1])+len(s)<72: out[-1]+=' '+s
        else: out.append(s)
    return [o.replace('\u2024','.').replace(' ,',',') for o in out]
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
    say=s['text'].strip('"').replace('Leila','Layla').replace('Bea','Bee').replace(': ty.',': tee.').replace('short: ty','short: tee').replace('He\'s... he\'s','He\'s, he\'s').replace("I'm...","I'm").replace('Shh!','Shhh!').replace('Café','Cafay').replace('café','cafay').replace('Your...','Your,');say=speak(say)
    sp=0.76 if s['spk']=='N' else 0.7 if re.search(r'\b[A-Z]-[A-Z]-',s['text']) else 0.8
    pt=PT.get(s['spk'],1)   # deeper voice for old people: below 1
    cf='a/'+hashlib.md5((f'{v}|{sp}|{say}'+(f'|{pt}' if pt!=1 else '')).encode()).hexdigest()+'.npy'   # lines that did not change are not spoken again
    if os.path.exists(cf): a=np.load(cf)
    else:
        if s['spk']=='Class':   # a small crowd: every word is made by itself, so that all voices stay together
            W=[w for w in re.findall(r'[^!]+!',say)];out=[]
            for w in W:
                L=[]
                for j,cv in enumerate(CROWD):
                    b,_=k.create(w.strip(),voice=cv,speed=.85,lang='en-gb' if cv[0]=='b' else 'en-us');e=np.where(np.abs(b)>.01)[0];b=b[max(0,e[0]-200):e[-1]+1200];L.append(np.pad(b/np.abs(b).max(),(j*260,0)))
                m=np.zeros(max(map(len,L))+7200,np.float32)
                for b in L: m[:len(b)]+=b/4
                out.append(m)
            a=np.concatenate(out)
        else: a,_=k.create(say,voice=v,speed=sp/pt,lang='en-gb' if gb else 'en-us')
        if pt!=1 and s['spk']!='Class': from scipy.signal import resample_poly;a=resample_poly(a,100,int(pt*100)).astype(np.float32)
        np.save(cf,a)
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
