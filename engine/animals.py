"""Read only, stage 2: public numbers of the uploads that stage 1 could not read (about 200 quota units)."""
import json,re,gzip,base64,os
import youtube_texts as y
def main():
    y.login();L=open(os.path.join(os.path.dirname(__file__),'animals_ids.txt')).read().split();V={}
    try:
        for k in range(0,len(L),50):
            for v in y.call('GET','videos',part='snippet,statistics,contentDetails',id=','.join(L[k:k+50])).get('items',[]):
                s,t=v['snippet'],v['statistics'];d=re.match(r'P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',v['contentDetails'].get('duration',''))
                V[v['id']]=dict(t=s['title'],c=s['channelId'],d=s['publishedAt'][:10],s=sum(int(a or 0)*b for a,b in zip(d.groups(),(3600,60,1))) if d else 0,v=int(t.get('viewCount',0)),l=int(t.get('likeCount',0)),k=int(t.get('commentCount',0)))
    except y.ApiError as e: print('STOPPED',e)
    b=base64.b64encode(gzip.compress(json.dumps(V,ensure_ascii=False).encode(),9)).decode();print('V',len(V))
    for k in range(0,len(b),4000): print('B64 '+b[k:k+4000])
if __name__=='__main__': main()
