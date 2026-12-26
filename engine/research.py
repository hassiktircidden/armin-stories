"""Reads public data about similar videos: numbers and comment texts (no names). Read only, changes nothing."""
import datetime,json,re,sys
import youtube_texts as y
Q=['learn english through stories A1','english story for beginners animated','learn english with stories level 1','slow english story for beginners','english listening practice A1 story','learn english with animated story']
def main():
    y.login();now=datetime.datetime.now(datetime.timezone.utc);ids={}
    for days,qs in((365,Q),(75,Q[:4])):
        after=(now-datetime.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
        for q in qs:
            try:
                for i in y.call('GET','search',part='id',type='video',q=q,order='viewCount' if days==365 else 'relevance',publishedAfter=after,maxResults=25,relevanceLanguage='en').get('items',[]): ids.setdefault(i['id']['videoId'],days)
            except y.ApiError as e: print('SEARCH ERROR',e)
    V=[];L=list(ids)
    for k in range(0,len(L),50): V+=y.call('GET','videos',part='snippet,statistics,contentDetails',id=','.join(L[k:k+50])).get('items',[])
    C={};c=list({v['snippet']['channelId'] for v in V})
    for k in range(0,len(c),50):
        for x in y.call('GET','channels',part='snippet,statistics',id=','.join(c[k:k+50])).get('items',[]): C[x['id']]=x
    R=[]
    for v in V:
        s,t=v['snippet'],v['statistics'];h=C.get(s['channelId'],{});d=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''))
        sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(3600,60,1))) if d else 0
        R.append(dict(id=v['id'],title=s['title'],ch=s['channelTitle'],subs=int(h.get('statistics',{}).get('subscriberCount',0)),chvids=int(h.get('statistics',{}).get('videoCount',0)),chsince=h.get('snippet',{}).get('publishedAt','')[:10],date=s['publishedAt'][:10],min=round(sec/60,1),views=int(t.get('viewCount',0)),likes=int(t.get('likeCount',0)),com=int(t.get('commentCount',0)),new=ids[v['id']]==75))
    R.sort(key=lambda r:-r['views'])
    for r in R: print('VID '+json.dumps(r,ensure_ascii=False))
    pick=[r for r in R if r['min']>=2 and r['com']>=15];seen={};P=[]
    for r in pick:
        if seen.get(r['ch'],0)<2: seen[r['ch']]=seen.get(r['ch'],0)+1;P.append(r)
    for r in P[:35]:
        try:
            for i in y.call('GET','commentThreads',part='snippet',videoId=r['id'],maxResults=60,order='relevance',textFormat='plainText').get('items',[]):
                x=i['snippet']['topLevelComment']['snippet'];print('COM '+json.dumps(dict(v=r['id'],l=x.get('likeCount',0),t=x.get('textOriginal',x.get('textDisplay',''))[:350]),ensure_ascii=False))
        except y.ApiError as e: print('COMMENTS OFF',r['id'],str(e)[:60])
    print('Finished.')
if __name__=='__main__': main()
