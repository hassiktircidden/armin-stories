"""tr.txt: alternating lines, language code then translations joined with | (one per tl.json segment)."""
import json,os,sys
S=json.load(open('tl.json'))['segs'];pre=sys.argv[1];os.makedirs('sub',exist_ok=True)
f=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,min(999,int(x%1*1000)))
def w(l,T):
    assert len(T)==len(S),(l,len(T),len(S))
    with open(f'sub/{pre}_{l}.srt','w',encoding='utf-8') as o:
        for i,s in enumerate(S):
            e=min(s['t1']+.5,S[i+1]['t0']-.05 if i+1<len(S) else 1e9);o.write(f"{i+1}\n{f(s['t0'])} --> {f(e)}\n{T[i].strip()}\n\n")
w('English',[s['text'] for s in S])
L=open('tr.txt',encoding='utf-8').read().strip().split('\n')
for a,b in zip(L[::2],L[1::2]): w(dict(tr='Turkish',es='Spanish',pt='Portuguese',ar='Arabic',id='Indonesian')[a],b.split('|'))
