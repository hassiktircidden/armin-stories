"""python3 research5.py handle handle ... : public numbers of the last 150 videos of each channel. Read only."""
import json,re,sys
import youtube_texts as y
def main(H):
    y.login()
    for h in H:
        c=y.call('GET','channels',part='snippet,statistics,contentDetails,status,topicDetails',forHandle=h).get('items',[])
        if not c: print('NOT FOUND',h);continue
        c=c[0];s=c['statistics'];print('CH '+json.dumps(dict(h=h,title=c['snippet']['title'],since=c['snippet']['publishedAt'][:10],country=c['snippet'].get('country'),subs=s.get('subscriberCount'),views=s.get('viewCount'),videos=s.get('videoCount'),kids=c['status'].get('madeForKids'),desc=c['snippet'].get('description','')[:400]),ensure_ascii=False))
        ids=[];tok=None
        for _ in range(3):
            a=dict(part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],maxResults=50)
            if tok:a['pageToken']=tok
            r=y.call('GET','playlistItems',**a);ids+=[i['contentDetails']['videoId'] for i in r.get('items',[])];tok=r.get('nextPageToken')
            if not tok:break
        for k in range(0,len(ids),50):
            for v in y.call('GET','videos',part='snippet,statistics,contentDetails,status',id=','.join(ids[k:k+50])).get('items',[]):
                s,t=v['snippet'],v['statistics'];d=re.match(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''));sec=sum(int(a or 0)*b for a,b in zip(d.groups(),(86400,3600,60,1)))
                print('VID '+json.dumps(dict(h=h,id=v['id'],title=s['title'],date=s['publishedAt'][:16],min=round(sec/60,1),views=int(t.get('viewCount',0)),likes=int(t.get('likeCount',0)),com=int(t.get('commentCount',0)),kids=v['status'].get('madeForKids'),lang=s.get('defaultAudioLanguage'),desc=s['description'][:160],tags=s.get('tags',[])[:12]),ensure_ascii=False))
    print('Finished.')
main(sys.argv[1:])
