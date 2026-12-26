"""Reads public comments of similar videos (texts only, no names). Read only, changes nothing."""
import json,os,re
import youtube_texts as y
Q=['learn english story for adults beginner','english listening practice for beginners adults A1','learn english from zero beginner lesson 1','comprehensible input english beginner','graded reader level 1 english story','basic english conversation for beginners adults']
def main():
    y.login();ids=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'research_ids.txt')).read().split();src={i:'story' for i in ids}
    for q in Q:
        try:
            for i in y.call('GET','search',part='id',type='video',q=q,maxResults=20,relevanceLanguage='en').get('items',[]): src.setdefault(i['id']['videoId'],'adult')
        except y.ApiError as e: print('SEARCH ERROR',e)
    L=list(src);V=[]
    for k in range(0,len(L),50): V+=y.call('GET','videos',part='snippet,statistics,contentDetails,status',id=','.join(L[k:k+50])).get('items',[])
    n={}
    V.sort(key=lambda v:-int(v['statistics'].get('commentCount',0)))
    for v in V:
        s,t=v['snippet'],v['statistics'];c=int(t.get('commentCount',0))
        print('VID '+json.dumps(dict(id=v['id'],src=src[v['id']],title=s['title'],ch=s['channelTitle'],date=s['publishedAt'][:10],dur=v['contentDetails'].get('duration',''),views=int(t.get('viewCount',0)),likes=int(t.get('likeCount',0)),com=c,kids=v['status'].get('madeForKids'),desc=s.get('description','')[:700]),ensure_ascii=False))
        if c<10 or n.get(s['channelTitle'],0)>=3 or sum(n.values())>=95: continue
        n[s['channelTitle']]=n.get(s['channelTitle'],0)+1;tok='';got=0
        try:
            while got<(200 if c>400 else 100):
                r=y.call('GET','commentThreads',part='snippet',videoId=v['id'],maxResults=100,order='relevance',textFormat='plainText',**(dict(pageToken=tok) if tok else {}))
                for i in r.get('items',[]):
                    x=i['snippet']['topLevelComment']['snippet'];own=x.get('authorChannelId',{}).get('value')==s['channelId'];got+=1
                    print('COM '+json.dumps(dict(v=v['id'],l=x.get('likeCount',0),r=i['snippet'].get('totalReplyCount',0),own=own,t=x.get('textOriginal',x.get('textDisplay',''))[:600]),ensure_ascii=False))
                tok=r.get('nextPageToken')
                if not tok: break
        except y.ApiError as e: print('COMMENTS OFF',v['id'],str(e)[:70])
    print('Finished.')
if __name__=='__main__': main()
