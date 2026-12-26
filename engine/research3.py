"""Reads public data about short English quiz videos. Read only, no names of commenters."""
import datetime,json,re
import youtube_texts as y
Q=[('english quiz shorts beginner','relevance'),('english grammar quiz am is are shorts','relevance'),('english quiz a1 5 questions shorts','relevance'),('english quiz shorts can you answer','viewCount'),('learn english story shorts beginner','relevance')]
def main():
    y.login();now=datetime.datetime.now(datetime.timezone.utc);src={}
    for q,o in Q:
        try:
            for i in y.call('GET','search',part='id',type='video',q=q,order=o,videoDuration='short',maxResults=50,relevanceLanguage='en',publishedAfter=(now-datetime.timedelta(days=365)).strftime('%Y-%m-%dT%H:%M:%SZ')).get('items',[]): src.setdefault(i['id']['videoId'],q+'/'+o)
        except y.ApiError as e: print('SEARCH ERROR',e)
    L=list(src);V=[];C={}
    for k in range(0,len(L),50): V+=y.call('GET','videos',part='snippet,statistics,contentDetails,status',id=','.join(L[k:k+50])).get('items',[])
    c=list({v['snippet']['channelId'] for v in V})
    for k in range(0,len(c),50):
        for x in y.call('GET','channels',part='snippet,statistics',id=','.join(c[k:k+50])).get('items',[]): C[x['id']]=x
    V.sort(key=lambda v:-int(v['statistics'].get('viewCount',0)))
    for v in V:
        s,t=v['snippet'],v['statistics'];h=C.get(s['channelId'],{});d=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''));sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(3600,60,1))) if d else 0
        print('VID '+json.dumps(dict(id=v['id'],src=src[v['id']],title=s['title'],ch=s['channelTitle'],subs=int(h.get('statistics',{}).get('subscriberCount',0)),chv=int(h.get('statistics',{}).get('videoCount',0)),chviews=int(h.get('statistics',{}).get('viewCount',0)),since=h.get('snippet',{}).get('publishedAt','')[:10],date=s['publishedAt'][:10],sec=sec,views=int(t.get('viewCount',0)),likes=int(t.get('likeCount',0)),com=int(t.get('commentCount',0)),desc=s.get('description','')[:200]),ensure_ascii=False))
    n=0;seen={}
    for v in V:
        if int(v['statistics'].get('commentCount',0))<15 or not re.search(r'quiz|test|question|answer|choose|fill|correct|\?',v['snippet']['title'],re.I) or seen.get(v['snippet']['channelId'],0)>=2: continue
        seen[v['snippet']['channelId']]=seen.get(v['snippet']['channelId'],0)+1;n+=1
        if n>25: break
        try:
            for i in y.call('GET','commentThreads',part='snippet',videoId=v['id'],maxResults=50,order='relevance',textFormat='plainText').get('items',[]):
                x=i['snippet']['topLevelComment']['snippet'];print('COM '+json.dumps(dict(v=v['id'],l=x.get('likeCount',0),t=x.get('textOriginal',x.get('textDisplay',''))[:200]),ensure_ascii=False))
        except y.ApiError as e: print('COMMENTS OFF',v['id'])
    print('Finished.')
if __name__=='__main__': main()
