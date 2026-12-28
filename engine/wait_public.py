"""If a lesson goes public within the next 65 minutes (videos/schedule.json), wait until 3 minutes after that time.
GitHub starts timed runs 30 to 60 minutes late, so the run is started early and waits here."""
import datetime as d,json,os,time
def seconds(now,times):
    w=[(d.datetime.fromisoformat(t)-now).total_seconds() for t in times]
    w=[x for x in w if 0<x<=3900]
    return min(w)+180 if w else 0
if __name__=='__main__':
    f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','videos','schedule.json')
    s=seconds(d.datetime.now(d.timezone.utc),json.load(open(f)).values())
    print(f'waiting {s:.0f} seconds',flush=True);time.sleep(s)
