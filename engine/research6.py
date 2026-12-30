"""Channels from Turkey that teach English: search, keep country TR, public numbers of their last 150 videos. Read only. About 1,300 quota units."""
import json,re
import youtube_texts as y
Q=['ingilizce öğren','ingilizce hikaye','sıfırdan ingilizce','ingilizce dinleme','günlük ingilizce konuşma','ingilizce kelime ezberle','A1 ingilizce','ingilizce pratik','learn english through stories','slow english story']
y.login();C={}
for q in Q:
    r=y.call('GET','search',part='snippet',type='video',q=q,maxResults=50,regionCode='TR',relevanceLanguage='tr' if q[0] not in 'ls' or 'ı' in q else 'en',order='relevance')
    for i in r.get('items',[]): C.setdefault(i['snippet']['channelId'],set()).add(q)
ids=list(C);T=[]
for k in range(0,len(ids),50):
    for c in y.call('GET','channels',part='snippet,statistics,contentDetails',id=','.join(ids[k:k+50])).get('items',[]):
        if c['snippet'].get('country')=='TR': T.append(c)
T.sort(key=lambda c:-int(c['statistics'].get('subscriberCount',0)));print('ALL',len(ids),'TR',len(T))
for n,c in enumerate(T):
    s=c['statistics'];h=c['snippet'].get('customUrl')
    print('CH '+json.dumps(dict(h=h,title=c['snippet']['title'],since=c['snippet']['publishedAt'][:10],subs=int(s.get('subscriberCount',0)),views=int(s.get('viewCount',0)),videos=int(s.get('videoCount',0)),q=len(C[c['id']]),desc=c['snippet'].get('description','')[:200]),ensure_ascii=False))
    if n>=45: continue
    v_=[];tok=None
    for _ in range(3):
        a=dict(part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],maxResults=50)
        if tok:a['pageToken']=tok
        r=y.call('GET','playlistItems',**a);v_+=[i['contentDetails']['videoId'] for i in r.get('items',[])];tok=r.get('nextPageToken')
        if not tok:break
    for k in range(0,len(v_),50):
        for v in y.call('GET','videos',part='snippet,statistics,contentDetails',id=','.join(v_[k:k+50])).get('items',[]):
            d=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''));sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(86400,3600,60,1)))
            print('VID '+json.dumps(dict(h=h,title=v['snippet']['title'],date=v['snippet']['publishedAt'][:10],min=round(sec/60,1),views=int(v['statistics'].get('viewCount',0))),ensure_ascii=False))
print('Finished.')
