"""How do other NEW English story channels do? Videos of the last 12 days, channels opened in the last 60 days. Read only, about 550 quota units."""
import json,re
import youtube_texts as y
Q=['slow english story','learn english through story A1','english story for beginners','english listening practice story A1 A2','easy english story']
y.login();C=set()
for q in Q:
    r=y.call('GET','search',part='snippet',type='video',q=q,maxResults=50,publishedAfter='2026-12-19T00:00:00Z',order='date' if q==Q[0] else 'relevance',videoDuration='medium')
    C|={i['snippet']['channelId'] for i in r.get('items',[])}
ids=sorted(C);T=[]
for k in range(0,len(ids),50):
    for c in y.call('GET','channels',part='snippet,statistics,contentDetails',id=','.join(ids[k:k+50])).get('items',[]):
        print('ANY '+json.dumps(dict(since=c['snippet']['publishedAt'][:10],subs=int(c['statistics'].get('subscriberCount',0)))))
        if c['snippet']['publishedAt'][:10]>='2026-11-01': T.append(c)
for c in T:
    s=c['statistics'];r=y.call('GET','playlistItems',part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],maxResults=50)
    v=','.join(i['contentDetails']['videoId'] for i in r.get('items',[]));V=[]
    for x in (y.call('GET','videos',part='snippet,statistics,contentDetails',id=v).get('items',[]) if v else []):
        d=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',x['contentDetails'].get('duration',''));sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(86400,3600,60,1)))
        V.append([x['snippet']['publishedAt'][:10],round(sec/60,1),int(x['statistics'].get('viewCount',0)),x['snippet']['title'][:90]])
    print('CH '+json.dumps(dict(h=c['snippet'].get('customUrl'),title=c['snippet']['title'],since=c['snippet']['publishedAt'][:10],subs=int(s.get('subscriberCount',0)),views=int(s.get('viewCount',0)),n=int(s.get('videoCount',0)),v=V),ensure_ascii=False))
print('Finished.')
