"""Which of the strong videos are marked as made for kids, and the real competitors (not for kids, small channel): all their videos. Read only, about 60 units."""
import json,re
import youtube_texts as y
ID=json.load(open('engine/research9_ids.json'));y.login()
for k in range(0,len(ID['v']),50):
    for o in y.call('GET','videos',part='status,snippet',id=','.join(ID['v'][k:k+50])).get('items',[]): print('K9 '+json.dumps([o['id'],o['status'].get('madeForKids'),o['snippet']['channelId'],o['snippet'].get('defaultAudioLanguage')]))
for v in ID['seed']:
    c=y.call('GET','videos',part='snippet',id=v)['items'][0]['snippet']['channelId'];C=y.call('GET','channels',part='snippet,statistics,contentDetails',id=c)['items'][0]
    r=y.call('GET','playlistItems',part='contentDetails',playlistId=C['contentDetails']['relatedPlaylists']['uploads'],maxResults=50);V=[]
    for x in y.call('GET','videos',part='snippet,statistics,contentDetails,status',id=','.join(i['contentDetails']['videoId'] for i in r['items'])).get('items',[]): V.append([x['snippet']['publishedAt'][:16],x['contentDetails']['duration'],int(x['statistics'].get('viewCount',0)),int(x['statistics'].get('likeCount',0)),int(x['statistics'].get('commentCount',0)),x['status'].get('madeForKids'),x['id'],x['snippet']['title'],x['snippet']['description'][:300] if x['id']==v else ''])
    print('C9 '+json.dumps(dict(h=C['snippet'].get('customUrl'),t=C['snippet']['title'],since=C['snippet']['publishedAt'][:10],country=C['snippet'].get('country'),subs=C['statistics'].get('subscriberCount'),v=V),ensure_ascii=False))
print('Finished.')
