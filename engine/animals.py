"""Read only: public data about short animal videos (titles, numbers, top comments without names)."""
import datetime,json,re,gzip,base64,sys
import youtube_texts as y
now=datetime.datetime.now(datetime.timezone.utc);ago=lambda d:(now-datetime.timedelta(days=d)).strftime('%Y-%m-%dT%H:%M:%SZ')
Q=[(q,'tr',365) for q in('hayvanlar hakkında ilginç bilgiler','gelincik hayvan','kedi köpek ilginç bilgi','vahşi hayvanlar ilginç','hayvan sırları')]+[(q,'tr',0) for q in('hayvanlar ilginç bilgiler','hayvan 3d animasyon')]
Q+=[(q,'en',365) for q in('animal facts','3d animation animal','animal anatomy 3d','how animals work animation','ferret','cat facts','dog facts','wild animals facts','sea creatures facts','puppy care 3d','raising a animal 3d','animal rescue','funny animals','inside animal 3d','animal survival 3d animation','why do animals','horse','snake 3d animation')]
Q+=[(q,'en',0) for q in('3d animation animal facts','weasel ferret')]
Q+=[(q,'en',90) for q in('animal facts','3d animation animal','animals')]+[('hayvanlar ilginç bilgiler','tr',90),('hayvanlar','tr',90)]
Q+=[('animal facts','en',-455),('animals','en',-455),('hayvanlar','tr',-455)]
Q+=[('datos curiosos animales','es',365),('curiosidades animais','pt',365),('janwar facts','hi',365),('fakta hewan unik','id',365),('факты о животных','ru',365)]
used=0
def call(path,cost=1,**p):
    global used
    if used+cost>5200: raise SystemExit2
    used+=cost;return y.call('GET',path,**p)
class SystemExit2(Exception): pass
D=dict(V={},C={},K={},U={},err=[])
def vids(L):
    for k in range(0,len(L),50):
        for v in call('videos',part='snippet,statistics,contentDetails',id=','.join(L[k:k+50])).get('items',[]):
            s,t=v['snippet'],v['statistics'];d=re.match(r'P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''))
            D['V'][v['id']]=dict(t=s['title'],c=s['channelId'],d=s['publishedAt'][:10],s=sum(int(a or 0)*b for a,b in zip(d.groups(),(3600,60,1))) if d else 0,v=int(t.get('viewCount',0)),l=int(t.get('likeCount',0)),k=int(t.get('commentCount',0)),x=s.get('description','')[:160],g=s.get('categoryId'),q=src.get(v['id']))
src={}
def main():
    y.login()
    try:
        for q,l,dd in Q:
            p=dict(part='id',type='video',q=q,order='viewCount',videoDuration='short',maxResults=50,relevanceLanguage=l)
            if l=='tr':p['regionCode']='TR'
            if dd>0:p['publishedAfter']=ago(dd)
            if dd<0:p['publishedAfter']=ago(-dd);p['publishedBefore']=ago(-dd-90)
            try:
                for i in call('search',100,**p).get('items',[]): src.setdefault(i['id']['videoId'],f'{q}/{l}/{dd}')
            except y.ApiError as e:
                D['err'].append(f'{q}: {e}');print('ERR',e)
                if 'quota' in str(e).lower(): break
        vids(list(src));cs=list({v['c'] for v in D['V'].values()})
        for k in range(0,len(cs),50):
            for x in call('channels',part='snippet,statistics,contentDetails',id=','.join(cs[k:k+50])).get('items',[]):
                D['C'][x['id']]=dict(n=x['snippet']['title'],subs=int(x['statistics'].get('subscriberCount',0)),n_v=int(x['statistics'].get('videoCount',0)),tv=int(x['statistics'].get('viewCount',0)),co=x['snippet'].get('country',''),since=x['snippet'].get('publishedAt','')[:10],up=x['contentDetails']['relatedPlaylists'].get('uploads',''),d=x['snippet'].get('description','')[:160])
        best={}
        for v in D['V'].values(): best[v['c']]=best.get(v['c'],0)+v['v']
        A=re.compile(r'animal|hayvan|wild|pet|cat|dog|kedi|köpek|nature|doğa|zoo|fact|bilgi|bilim|scien|3d|anima|hewan|fakta|живот|curios|biolog|creature|ferret|gelincik',re.I)
        top=[c for c in sorted(best,key=lambda c:-best[c]) if c in D['C'] and A.search(D['C'][c]['n']+' '+D['C'][c]['d'])][:300]
        # comments first: they matter most
        n={};todo=[]
        for i,v in sorted(D['V'].items(),key=lambda a:-a[1]['v']):
            if v['k']>=40 and n.get(v['c'],0)<3: n[v['c']]=n.get(v['c'],0)+1;todo.append(i)
        for i in todo[:420]:
            try: D['K'][i]=[(x['snippet']['topLevelComment']['snippet'].get('likeCount',0),x['snippet']['topLevelComment']['snippet'].get('textOriginal',x['snippet']['topLevelComment']['snippet'].get('textDisplay',''))[:180]) for x in call('commentThreads',part='snippet',videoId=i,maxResults=100,order='relevance',textFormat='plainText').get('items',[])]
            except y.ApiError as e: D['K'][i]=[]
        new=[]
        for c in top:
            if not D['C'][c]['up']: continue
            try: L=[x['contentDetails']['videoId'] for x in call('playlistItems',part='contentDetails',playlistId=D['C'][c]['up'],maxResults=50).get('items',[])]
            except y.ApiError: continue
            D['U'][c]=L;new+=[i for i in L if i not in D['V']]
        vids(new)
    except SystemExit2: print('own limit reached')
    except y.ApiError as e: D['err'].append('stopped: '+str(e));print('STOPPED',e)
    b=base64.b64encode(gzip.compress(json.dumps(D,ensure_ascii=False).encode(),9)).decode()
    print('USED',used,'V',len(D['V']),'C',len(D['C']),'K',sum(map(len,D['K'].values())),'U',len(D['U']))
    for k in range(0,len(b),4000): print('B64 '+b[k:k+4000])
    print('Finished.')
if __name__=='__main__': main()
