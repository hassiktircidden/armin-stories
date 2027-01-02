"""What do viewers of the strongest recent A1/A2 story videos see: channel age, speed, likes, comments, and the first subtitle lines are not available by API. Read only, about 420 units."""
import json,re
import youtube_texts as y
y.login();V=set()
for q in ('easy english story A1','english for beginners A1 story','learn english A1 vs','slow english story A2'):
    r=y.call('GET','search',part='snippet',type='video',q=q,maxResults=50,publishedAfter='2026-12-20T00:00:00Z',order='viewCount',videoDuration='medium')
    V|={i['id']['videoId'] for i in r.get('items',[])}
V|={'7iNHrSW5SIU','EzEctbZtris','8DRFlsjQMzg','fdZFvJ3BiSU'};V=sorted(V);O=[]
for k in range(0,len(V),50): O+=y.call('GET','videos',part='snippet,statistics,contentDetails',id=','.join(V[k:k+50])).get('items',[])
ch={};I=sorted({o['snippet']['channelId'] for o in O})
for k in range(0,len(I),50):
    for c in y.call('GET','channels',part='snippet,statistics',id=','.join(I[k:k+50])).get('items',[]): ch[c['id']]=c
for o in O:
    c=ch.get(o['snippet']['channelId'],{});s=o['statistics']
    print('V8 '+json.dumps(dict(id=o['id'],t=o['snippet']['title'],d=o['snippet']['publishedAt'][:10],v=int(s.get('viewCount',0)),l=int(s.get('likeCount',0)),c=int(s.get('commentCount',0)),len=o['contentDetails']['duration'],ch=o['snippet']['channelTitle'],since=c.get('snippet',{}).get('publishedAt','')[:10],subs=int(c.get('statistics',{}).get('subscriberCount',0)),n=int(c.get('statistics',{}).get('videoCount',0)),kids=o.get('status',{}).get('madeForKids')),ensure_ascii=False))
print('Finished.')
