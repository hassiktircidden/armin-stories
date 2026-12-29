"""Which kind of English video is watched more: story, topic lesson, conversation, vocabulary? Public numbers only, read only."""
import datetime,json,re,urllib.request,urllib.parse
import youtube_texts as y
Q={'story':['learn english with stories beginner','slow english story A1','english story for beginners listening','learn english through story level 1'],
'lesson':['english grammar lesson beginner A1','verb to be am is are english lesson','english lesson for beginners countries and nationalities','present simple english lesson beginner'],
'talk':['english conversation practice beginner','daily english conversation','english listening practice beginner','english podcast for beginners'],
'words':['english vocabulary for beginners','english words for daily life','jobs vocabulary in english','family members in english vocabulary']}
S=['learn english ','learn english with ','english lesson ','english story ','slow english ','english for beginners ','am is are ','english grammar ','learn english jobs','learn english countries','english conversation ','english listening ']
def main():
    y.login();now=datetime.datetime.now(datetime.timezone.utc);src={}
    for g,qs in Q.items():
        for q in qs:
            for dur in('medium','long'):
                try:
                    for i in y.call('GET','search',part='id',type='video',q=q,order='relevance',videoDuration=dur,publishedAfter=(now-datetime.timedelta(days=365)).strftime('%Y-%m-%dT%H:%M:%SZ'),maxResults=50,relevanceLanguage='en').get('items',[]): src.setdefault(i['id']['videoId'],g+'|'+q)
                except y.ApiError as e: print('SEARCH ERROR',e)
    V=[];L=list(src);C={}
    for k in range(0,len(L),50): V+=y.call('GET','videos',part='snippet,statistics,contentDetails,status',id=','.join(L[k:k+50])).get('items',[])
    c=list({v['snippet']['channelId'] for v in V})
    for k in range(0,len(c),50):
        for x in y.call('GET','channels',part='statistics',id=','.join(c[k:k+50])).get('items',[]): C[x['id']]=int(x['statistics'].get('subscriberCount',0))
    for v in V:
        s,t=v['snippet'],v['statistics'];d=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''));sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(3600,60,1))) if d else 0
        print('VID '+json.dumps(dict(q=src[v['id']],title=s['title'],ch=s['channelTitle'],subs=C.get(s['channelId'],0),date=s['publishedAt'][:10],min=round(sec/60,1),views=int(t.get('viewCount',0)),likes=int(t.get('likeCount',0)),kids=v['status'].get('madeForKids')),ensure_ascii=False))
    for q in S:
        try: print('SUG '+json.dumps([q,json.loads(urllib.request.urlopen('https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&q='+urllib.parse.quote(q),timeout=20).read().decode('utf-8','replace'))[1]],ensure_ascii=False))
        except Exception as e: print('SUG ERROR',q,str(e)[:80])
    print('Finished.')
if __name__=='__main__': main()
