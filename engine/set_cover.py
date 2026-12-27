"""python3 set_cover.py A1_01 : puts videos/Armin_A1_01_Thumbnail.jpg on that lesson on YouTube, without a new upload of the video."""
import os,re,sys
import youtube_texts as y
def main(k):
    m=re.fullmatch(r'(A1|A2|B1|B2)_(\d\d)',k) or sys.exit('wrong lesson code');f=os.path.join(y.ROOT,f'Armin_{k}_Thumbnail.jpg');img=open(f,'rb').read()
    y.login();me=y.call('GET','channels',part='id,contentDetails',mine='true')['items']
    if me[0]['id']!=y.CHANNEL: sys.exit('WRONG CHANNEL. Nothing was changed.')
    ids=[i['contentDetails']['videoId'] for i in y.call('GET','playlistItems',part='contentDetails',playlistId=me[0]['contentDetails']['relatedPlaylists']['uploads'],maxResults=50)['items']]
    hit=[v for v in y.call('GET','videos',part='snippet',id=','.join(ids))['items'] if re.search(rf'\b{m.group(1)} English (?:Course )?#{int(m.group(2))}$',v['snippet']['title'])]
    if len(hit)!=1: sys.exit(f'found {len(hit)} videos for {k}, nothing changed')
    r=y.http('POST','https://www.googleapis.com/upload/youtube/v3/thumbnails/set?uploadType=media&videoId='+hit[0]['id'],img,{'Authorization':'Bearer '+y.TOKEN,'Content-Type':'image/jpeg'})
    print('COVER SET',k,hit[0]['id'],list((r.get('items') or [{}])[0]))
main(sys.argv[1])
