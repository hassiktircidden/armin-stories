import json,re,statistics as st,datetime,collections
V=[json.loads(l.split('VID ',1)[1]) for l in open('raw.txt') if 'VID {' in l]
now=datetime.date(2026,12,30)
def kind(t):
    t=t.lower()
    if re.search(r'stor(y|ies)|tale|novel|audiobook',t): return 'story'
    if re.search(r'podcast',t): return 'podcast'
    if re.search(r'conversation|dialogue|speaking practice|shadowing|sentences|phrases|small talk',t): return 'conversation'
    if re.search(r'vocabular|words|verbs list|adjectives',t): return 'words'
    if re.search(r'grammar|tense|verb to be|to be|am.{0,4}is.{0,4}are|present simple|lesson|nationalit|pronoun|preposition|\bverb',t): return 'lesson'
    if re.search(r'listening',t): return 'listening'
    return 'other'
for v in V: v['k']=kind(v['title']);v['d']=max(1,(now-datetime.date.fromisoformat(v['date'])).days);v['vd']=v['views']/v['d']
print(len(V),'channels',len({v['ch'] for v in V}))
def one(L):  # max 3 per channel
    c=collections.Counter();o=[]
    for v in L:
        c[v['ch']]+=1
        if c[v['ch']]<=3:o.append(v)
    return o
def tab(L,n):
    print('##',n)
    for k in('story','lesson','conversation','words','listening','podcast'):
        a=[v for v in L if v['k']==k]
        if len(a)<8: print(k,len(a),'few');continue
        q=sorted(v['views'] for v in a);r=[v['views']/v['subs'] for v in a if v['subs']>=100]
        print(f"{k:13} n={len(a):4} ch={len({v['ch'] for v in a}):4} median={st.median(q):9.0f} p25={q[len(q)//4]:7} p75={q[3*len(q)//4]:8} >=10k:{sum(x>=10000 for x in q)/len(q):.0%} >=100k:{sum(x>=100000 for x in q)/len(q):.0%} views/subs med={st.median(r) if r else 0:.2f} medsubs={st.median(v['subs'] for v in a):.0f}")
L=one(V);tab(L,'all, max 3 per channel')
tab([v for v in L if v['subs']<10000],'channels under 10k');tab([v for v in L if v['subs']<1000],'under 1k')
tab([v for v in L if 10000<=v['subs']<200000],'10k-200k')
print('kids flag share',{k:round(sum(bool(v['kids']) for v in L if v['k']==k)/max(1,sum(v['k']==k for v in L)),2) for k in('story','lesson','conversation','words')})
print('## top small-channel (<10k)')
for v in sorted([v for v in V if v['subs']<10000],key=lambda v:-v['views'])[:25]: print(v['views'],v['subs'],v['min'],v['k'],v['title'][:95])
print('## story: level/cartoon words')
s=[v for v in L if v['k']=='story']
for n,p in(('level N','level ?\d'),('A1',r'\ba1\b'),('A2',r'\ba2\b'),('slow','slow'),('listening','listening'),('beginner','beginner')):
    a=[v['views'] for v in s if re.search(p,v['title'].lower())];b=[v['views'] for v in s if not re.search(p,v['title'].lower())]
    print(n,len(a),st.median(a) if a else 0,'without',st.median(b))
for lo,hi in((0,6),(6,12),(12,20),(20,40),(40,999)):
    a=[v['views'] for v in s if lo<=v['min']<hi];print('story min',lo,hi,len(a),st.median(a) if a else 0)
