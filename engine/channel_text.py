"""Puts videos/Channel_Description.txt on the channel page. Started by hand only. Keeps every other channel setting as it is."""
import json,os,sys,time
import youtube_texts as y
def main():
    y.login();me=y.call('GET','channels',part='id,brandingSettings',mine='true').get('items',[])
    if not me or me[0]['id']!=y.CHANNEL: sys.exit('WRONG CHANNEL. Nothing was changed.')
    b=me[0]['brandingSettings'];old=json.dumps(b['channel'],ensure_ascii=False);print('BEFORE '+old)
    new=open(os.path.join(y.ROOT,'Channel_Description.txt'),encoding='utf-8').read().strip()
    if len(new)>1000: sys.exit('text too long')
    kw=' '.join(b['channel'].get('keywords','').replace(' roadmap ',' ').split())
    if b['channel'].get('description','').strip()==new and kw==b['channel'].get('keywords',''): print('Already there.');return
    c=dict(b['channel'],description=new,keywords=kw);y.call('PUT','channels',dict(id=y.CHANNEL,brandingSettings=dict(channel=c)),part='brandingSettings')
    time.sleep(45)
    n=y.call('GET','channels',part='brandingSettings',mine='true')['items'][0]['brandingSettings'];print('AFTER '+json.dumps(n['channel'],ensure_ascii=False));print('BANNER KEPT',n.get('image')==b.get('image'))
    print('OTHER SETTINGS KEPT',{k:v for k,v in n['channel'].items() if k!='description'}=={k:v for k,v in b['channel'].items() if k!='description'})
def translate():
    f=os.path.join(y.ROOT,'Channel_Translations.json')
    if not os.path.exists(f): return
    D=json.load(open(f,encoding='utf-8'));c=y.call('GET','channels',part='localizations,snippet',mine='true')['items'][0];loc=dict(c.get('localizations') or {});title=c['snippet']['title']
    print('Translations on the channel now:',{k:(len(v.get('description','')),v.get('description','').strip()==D.get(k,'')) for k,v in loc.items()})
    if all(loc.get(k,{}).get('description','').strip()==v for k,v in D.items()): print('Translations: already there: '+', '.join(D));return
    loc.update({k:dict(title=title,description=v) for k,v in D.items()});y.call('PUT','channels',dict(id=y.CHANNEL,localizations=loc),part='localizations');print('Translations sent: '+', '.join(D))
main();translate()
def look():
    """Shows how the newest video looks to viewers with other YouTube languages."""
    up=y.call('GET','channels',part='contentDetails',mine='true')['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    vid=y.call('GET','playlistItems',part='contentDetails',playlistId=up,maxResults=1)['items'][0]['contentDetails']['videoId']
    for h in('tr','es','ar'):
        v=y.call('GET','videos',part='snippet,status',id=vid,hl=h)['items'][0];print('SEEN IN',h,'|',v['status']['privacyStatus'],'|',v['snippet']['localized']['title'],'|',v['snippet']['localized']['description'][:60].replace('\n',' '),'| default',v['snippet'].get('defaultLanguage'),v['snippet'].get('defaultAudioLanguage'))
look()
