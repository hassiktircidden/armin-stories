"""Adds subtitles and translated titles to published episodes. Runs in GitHub Actions; standard library only.
Secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. It never changes tags; title and description only while a video is still private, from videos/titles.json and videos/*_Description.txt; on a public video it only adds the 'how it is made' line (NOTE) when nothing else in the description differs. A public video listed in videos/refresh.json (only after the owner said yes) also gets a new title and description. A private video listed in videos/schedule.json gets that publishing time, also when it had another one (change schedule.json to move a video). It deletes a video only if its id is in videos/remove.json (put there only after the owner said yes) and it is still private. A new public video gets one comment from the channel (videos/*_Comment.txt)."""
import datetime,json,os,re,sys,uuid,urllib.request,urllib.parse,urllib.error
CHANNEL='UCn3cuchUkci6yH4kQJkO53w'
API='https://www.googleapis.com/youtube/v3/'
LANG={'English':'en','Turkish':'tr','Spanish':'es','Portuguese':'pt','Arabic':'ar','Indonesian':'id'}
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','videos')
MAX_VIDEOS=3
TOKEN=None
class ApiError(Exception): pass
def http(method,url,body=None,headers=None):
    q=urllib.request.Request(url,data=body,method=method,headers=headers or {})
    try:
        with urllib.request.urlopen(q,timeout=60) as r: return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:
        try: d=json.loads(e.read()).get('error');m=d.get('message') if isinstance(d,dict) else d
        except Exception: m=e.reason
        raise ApiError(f'{e.code}: {m}') from None
def login():
    global TOKEN
    v=[os.environ.get(k,'').strip() for k in('YT_CLIENT_ID','YT_CLIENT_SECRET','YT_REFRESH_TOKEN')]
    if not all(v): print('SETUP NOT FINISHED: the keys are not added yet. Nothing was changed.');sys.exit(0)
    b=urllib.parse.urlencode(dict(client_id=v[0],client_secret=v[1],refresh_token=v[2],grant_type='refresh_token')).encode()
    try: TOKEN=http('POST','https://oauth2.googleapis.com/token',b)['access_token']
    except ApiError as e: sys.exit(f'LOGIN FAILED ({e}). The keys are wrong or have expired: make a new refresh token.')
def call(method,path,body=None,**p):
    h={'Authorization':'Bearer '+TOKEN}
    if body is not None: h['Content-Type']='application/json; charset=utf-8';body=json.dumps(body).encode()
    return http(method,API+path+'?'+urllib.parse.urlencode(p),body,h)
def upload(vid,lang,name,srt):
    b='b'+uuid.uuid4().hex;meta=json.dumps(dict(snippet=dict(videoId=vid,language=lang,name='')))
    body=(f'--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n').encode()+srt+f'\r\n--{b}--\r\n'.encode()
    return http('POST','https://www.googleapis.com/upload/youtube/v3/captions?uploadType=multipart&part=snippet',body,{'Authorization':'Bearer '+TOKEN,'Content-Type':f'multipart/related; boundary={b}'})
def translations(path):
    out={}
    for blk in re.split(r'(?m)^LANGUAGE: ',open(path,encoding='utf-8').read())[1:]:
        lang,rest=blk.split('\n',1);m=re.match(r'TITLE: (.*)\nDESCRIPTION:\n(.*)',rest,re.S)
        t,d=m.group(1).strip(),m.group(2).strip()
        if len(t)>100: raise ValueError(f'title too long: {lang}')
        out[LANG[lang.strip()]]=(t,d)
    return out
def tail(desc):
    L=desc.split('\n');ch=[l for l in L if re.match(r'\d+:\d\d ',l)];tg=[l for l in L if l.startswith('#')];ts=[l for l in L if l.startswith('📝')]
    return ''.join('\n\n'+'\n'.join(x) for x in(ts,ch,tg) if x)
NOTE='🎨'
def plain(d): return [l.strip() for l in d.split('\n') if l.strip() and not l.startswith(NOTE)]
PLAYLIST='{} English Course with Slow Stories | Step by Step'
ABOUT="A step-by-step {} English course. Every slow, animated story teaches one topic, and each lesson builds on the last one. Start with lesson 1. New lessons are added when they come out."
def playlists(eps):
    """eps: (level, number, video id) of public episodes. One public playlist per level; makes it if missing, never removes anything."""
    have={i['snippet']['title']:i['id'] for i in call('GET','playlists',part='snippet',mine='true',maxResults=50).get('items',[])}
    for lv in sorted({e[0] for e in eps}):
        name=PLAYLIST.format(lv);pid=have.get(name);inside=set()
        if not pid: pid=call('POST','playlists',dict(snippet=dict(title=name,description=ABOUT.format(lv),defaultLanguage='en'),status=dict(privacyStatus='public')),part='snippet,status')['id'];print('playlist made: '+name)
        else:
            tok=''
            while True:
                r=call('GET','playlistItems',part='contentDetails',playlistId=pid,maxResults=50,**(dict(pageToken=tok) if tok else {}));inside|={i['contentDetails']['videoId'] for i in r.get('items',[])};tok=r.get('nextPageToken')
                if not tok: break
        for _,n,vid in sorted(e for e in eps if e[0]==lv):
            if vid not in inside: call('POST','playlistItems',dict(snippet=dict(playlistId=pid,resourceId=dict(kind='youtube#video',videoId=vid))),part='snippet');print(f'playlist {lv}: episode {n} added')
def main():
    login();me=call('GET','channels',part='id,contentDetails',mine='true').get('items',[])
    if not me or me[0]['id']!=CHANNEL: sys.exit("WRONG CHANNEL: the key does not belong to Armin's English Stories. Nothing was changed.")
    up=me[0]['contentDetails']['relatedPlaylists']['uploads']
    try: ids=[i['contentDetails']['videoId'] for i in call('GET','playlistItems',part='contentDetails',playlistId=up,maxResults=20).get('items',[])]
    except ApiError as e:
        if str(e).startswith('404'): ids=[]
        else: raise
    if not ids: print('No videos on the channel yet.');return 0
    eps=[];bad=0;done=0;f=os.path.join(ROOT,'schedule.json');plan=json.load(open(f)) if os.path.exists(f) else {};f=os.path.join(ROOT,'titles.json');names=json.load(open(f,encoding='utf-8')) if os.path.exists(f) else {}
    f=os.path.join(ROOT,'hold.json');hold=set(json.load(open(f))) if os.path.exists(f) else set()
    f=os.path.join(ROOT,'refresh.json');again=set(json.load(open(f))) if os.path.exists(f) else set()
    f=os.path.join(ROOT,'remove.json');gone=set(json.load(open(f))) if os.path.exists(f) else set()
    for v in call('GET','videos',part='snippet,localizations,status',id=','.join(ids)).get('items',[]):
        if v['id'] in gone:
            if v['status'].get('privacyStatus')!='private': print(v['id']+': NOT deleted, it is not private');continue
            try: call('DELETE','videos',id=v['id']);print(v['id']+': private copy deleted')
            except ApiError as e: bad+=1;print(v['id']+f': DELETE ERROR {e}')
            continue
        if v['id'] in hold:
            # replaced version: stays private, loses its publishing time and its lesson title; nothing is deleted
            t=v['snippet'];z=v['status'];old='OLD VERSION, do not publish: '+t['title'].replace('#','no. ')
            if z.get('privacyStatus')!='private': print(v['id']+': on hold list but not private, nothing changed');continue
            try:
                if z.get('publishAt'): call('PUT','videos',dict(id=v['id'],status=dict({k:z[k] for k in('license','embeddable','publicStatsViewable','selfDeclaredMadeForKids') if k in z},privacyStatus='private')),part='status');print(v['id']+': old version, publishing time removed')
                if not t['title'].startswith('OLD VERSION'): call('PUT','videos',dict(id=v['id'],snippet=dict({k:t[k] for k in('description','tags','categoryId','defaultLanguage','defaultAudioLanguage') if k in t},title=old[:100])),part='snippet');print(v['id']+': old version, renamed')
            except ApiError as e: bad+=1;print(v['id']+f': HOLD ERROR {e}')
            continue
        s=v['snippet'];m=re.search(r'\b(A1|A2|B1|B2) English (?:Course )?#(\d+)',s['title']);sp=[k for k,t in names.items() if k.startswith('Armin_S_') and t==s['title']]
        if not m and not sp: continue
        # Armin_S_NN: a story outside the course, no lesson number; it is recognised by its exact title in titles.json and never goes into the course playlist
        pre=f'Armin_{m.group(1)}_{int(m.group(2)):02d}' if m else sp[0];named=lambda w:bool(re.search(rf'\b{m.group(1)} English (?:Course )?#{int(m.group(2))}$',w)) if m else w==s['title'];vid=v['id'];changed=False;st=v.get('status',{})
        if m and st.get('privacyStatus')=='public': eps.append((m.group(1),int(m.group(2)),vid))
        try:
            if st.get('privacyStatus')=='private' and pre in plan:
                when=datetime.datetime.fromisoformat(plan[pre]).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
                if st.get('publishAt')==when: print(f'{pre}: already scheduled for {st["publishAt"]}')
                else:
                    if st.get('publishAt'): print(f'{pre}: new publishing time in schedule.json, was {st["publishAt"]}')
                    n={k:st[k] for k in('license','embeddable','publicStatsViewable','selfDeclaredMadeForKids') if k in st};n.update(privacyStatus='private',publishAt=when)
                    r=call('PUT','videos',dict(id=vid,status=n),part='status');print(f'{pre}: scheduled for {r.get("status",{}).get("publishAt")}')
            else: print(f'{pre}: {st.get("privacyStatus")}')
        except (ApiError,ValueError) as e: bad+=1;print(f'{pre}: SCHEDULE ERROR {e}')
        f=os.path.join(ROOT,pre+'_Comment.txt')
        try:
            if st.get('privacyStatus')=='public' and os.path.exists(f):
                age=datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(s['publishedAt'].replace('Z','+00:00'))
                if age<datetime.timedelta(days=2):
                    own=[c for c in call('GET','commentThreads',part='snippet',videoId=vid,maxResults=100,order='time').get('items',[]) if c['snippet']['topLevelComment']['snippet'].get('authorChannelId',{}).get('value')==CHANNEL]
                    if own: print(f'{pre}: comment is there')
                    else: call('POST','commentThreads',dict(snippet=dict(videoId=vid,topLevelComment=dict(snippet=dict(textOriginal=open(f,encoding='utf-8').read().strip())))),part='snippet');print(f'{pre}: comment added')
        except (ApiError,ValueError) as e: bad+=1;print(f'{pre}: COMMENT ERROR {e}')
        if done>=MAX_VIDEOS: continue
        try:
            have={c['snippet']['language'].split('-')[0] for c in call('GET','captions',part='snippet',videoId=vid).get('items',[]) if c['snippet'].get('trackKind','').lower()!='asr'}
            for name,l in LANG.items():
                f=os.path.join(ROOT,f'{pre}_{name}.srt')
                if l in have or not os.path.exists(f): continue
                upload(vid,l,name,open(f,'rb').read());changed=True;print(f'{pre}: subtitle added: {name}')
        except ApiError as e: bad+=1;print(f'{pre}: SUBTITLE ERROR {e}')
        try:
            f=os.path.join(ROOT,pre+'_Translations.txt');loc=dict(v.get('localizations') or {});want=names.get(pre) or s['title'];f=os.path.join(ROOT,pre+'_Description.txt');text=open(f,encoding='utf-8').read().strip() if os.path.exists(f) else s.get('description','')
            ren=st.get('privacyStatus')=='private' and (want!=s['title'] or text!=s.get('description','').strip()) and len(want)<=100 and len(text)<=4900 and named(want)
            if st.get('privacyStatus')=='public' and pre in again and (want!=s['title'] or text!=s.get('description','').strip()) and len(want)<=100 and len(text)<=4900 and named(want): ren=True
            elif st.get('privacyStatus')=='public' and NOTE in text and NOTE not in s.get('description','') and plain(text)==plain(s.get('description','')) and len(text)<=4900: ren=True;want=s['title']
            if ren: loc={};s['title']=want;s['description']=text
            f=os.path.join(ROOT,pre+'_Translations.txt')
            if ren: new={l:dict(title=t,description=d+tail(text)) for l,(t,d) in translations(f).items()} if os.path.exists(f) else {}
            else: new=None
            if new is None: new={l:dict(title=t,description=d+tail(s.get('description',''))) for l,(t,d) in translations(f).items() if l not in loc} if os.path.exists(f) else {}
            if new or ren:
                loc.update(new);sn={k:s[k] for k in('title','description','tags','categoryId') if k in s};sn['defaultLanguage']=s.get('defaultLanguage') or 'en';sn['defaultAudioLanguage']=s.get('defaultAudioLanguage') or 'en'
                call('PUT','videos',dict(id=vid,snippet=sn,localizations=loc),part='snippet,localizations');changed=True;print(f'{pre}: '+('main title and description set; ' if ren else '')+'titles added: '+', '.join(new))
        except (ApiError,ValueError) as e: bad+=1;print(f'{pre}: TITLE ERROR {e}')
        if changed: done+=1
    try:
        if eps: playlists(eps)
    except (ApiError,KeyError) as e: bad+=1;print(f'PLAYLIST ERROR {e}')
    print('Finished.' if not bad else f'Finished with {bad} error(s).');return 1 if bad else 0
if __name__=='__main__': sys.exit(main())
