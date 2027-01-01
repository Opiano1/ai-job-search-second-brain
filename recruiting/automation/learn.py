#!/usr/bin/env python3
"""What gets replies. Reads Pipeline and shows the reply rate by where the role came from, how fast I applied, how it was sent,
whether I had a referral, and which resume went. Changes nothing and sends nothing.
  Google Sheet anyone with the link can view:  learn.py --sheet SPREADSHEET_ID
  Private Google Sheet:                        learn.py --file "Pipeline=path"   (a saved read of all Pipeline columns through the connector)
  CSV folder:                                  learn.py --csv recruiting/tracker
  Add --today YYYY-MM-DD in chat. Add --out file.md to save the table as well.
A reply is any stage after Applied: a screen, an interview round, an offer or a rejection. Only applications sent 14 or more days ago count,
so every one has had the same time to get an answer. Groups under 5 applications say "too few to tell"."""
import sys,os,csv,json,io,argparse,urllib.request,urllib.parse
from datetime import date
P=argparse.ArgumentParser(); [P.add_argument('--'+x) for x in('sheet','csv','file','today','out')]
O=P.parse_args(); today=date.fromisoformat(O.today) if O.today else date.today()
REPLY={'Recruiter Screen','Technical Round','Case Study','Final Round','Offer','Rejected'}
INTERVIEW=REPLY-{'Rejected'}

def saved(p):
    d=json.load(io.open(p,encoding='utf-8'))
    while isinstance(d,dict) or (d and isinstance(d[0],dict)):       # a saved connector read, however the app wrapped it
        if isinstance(d,list): d=d[0]
        d=json.loads(d['text']) if 'text' in d else d['values'] if 'values' in d else d.get('content') or []
    return [[str(c) for c in r] for r in d]
def rows():
    if O.file: R=saved(O.file.split('=',1)[-1])
    elif O.csv: R=list(csv.reader(io.open(os.path.join(O.csv,'Pipeline.csv'),encoding='utf-8-sig',newline='')))
    elif O.sheet:
        u=f'https://docs.google.com/spreadsheets/d/{O.sheet}/gviz/tq?'+urllib.parse.urlencode({'tqx':'out:csv','headers':'1','sheet':'Pipeline'})
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf-8')
        except Exception as e: sys.exit(f'STOPPED: could not read Pipeline ({e}). If the sheet is private, read it with the connector and use --file.')
        R=list(csv.reader(io.StringIO(t)))
    else: sys.exit('Give --sheet, --file or --csv')
    if not R or 'Stage' not in R[0] or 'Date Applied' not in R[0]: sys.exit('STOPPED: no Pipeline tab with the usual columns')
    h=R[0]; return [dict(zip(h,r+['']*(len(h)-len(r)))) for r in R[1:] if any(c.strip() for c in r)]
def day(s):
    try: return date.fromisoformat(str(s).strip()[:10])
    except ValueError: return None
def speed(r):
    a,f=day(r.get('Date Applied')),day(r.get('Date Found'))
    if not (a and f): return 'Not recorded'
    n=(a-f).days
    return '0 to 3 days after it was found' if n<=3 else '4 to 7 days' if n<=7 else '8 to 14 days' if n<=14 else 'More than 14 days'
def source(r):
    s=(r.get('Source') or '').strip()
    if not s: return 'Not recorded'
    return s.split()[0]+' alert' if 'alert' in s.lower() else s
GROUPS=[('Where the role came from',source),
        ('How fast I applied',speed),
        ('How it was sent',lambda r:(r.get('Sent By') or '').strip() or 'Not recorded'),
        ('Referral',lambda r:'With a referral' if (r.get('Referral') or '').strip() not in('','No','None') else 'No referral'),
        ('Resume version',lambda r:(r.get('Resume Version') or '').strip() or 'Not recorded')]

sent=[r for r in rows() if day(r.get('Date Applied'))]
fair=[r for r in sent if (today-day(r['Date Applied'])).days>=14]
def rate(x,n): return f'{round(100*x/n)}%' if n else '-'
out=[f'# What gets replies ({today})','',f'{len(sent)} applications sent. {len(fair)} count here: those sent 14 or more days ago.','']
if not fair:
    so_far=sum(r.get('Stage','').strip() in REPLY for r in sent); old=max(((today-day(r['Date Applied'])).days for r in sent),default=0)
    out.append(f'Too early to compare: the oldest application is {old} days old. So far {so_far} replies from {len(sent)} sent. Come back when applications are two weeks old.'); print('\n'.join(out))
    if O.out: io.open(O.out,'w',encoding='utf-8').write('\n'.join(out)+'\n')
    sys.exit(0)
all_r=sum(r['Stage'].strip() in REPLY for r in fair); base=all_r/len(fair) if fair else 0
out+= [f'Overall: {all_r} replies from {len(fair)}, {rate(all_r,len(fair))}.','']
notes=[]
for name,f in GROUPS:
    g={}
    for r in fair: g.setdefault(f(r),[]).append(r)
    if set(g)=={'Not recorded'}: continue
    out+=[f'## {name}','','| Group | Sent | Replies | Reply rate | Interviews | Interview rate |','|---|---|---|---|---|---|']
    for k,v in sorted(g.items(),key=lambda kv:-len(kv[1])):
        rep=sum(r['Stage'].strip() in REPLY for r in v); iv=sum(r['Stage'].strip() in INTERVIEW for r in v)
        few=len(v)<5
        out.append(f'| {k} | {len(v)} | {rep} | {"too few to tell" if few else rate(rep,len(v))} | {iv} | {"" if few else rate(iv,len(v))} |')
        if not few and k!='Not recorded' and base and len(fair)>=10:
            x=rep/len(v)
            if x>=1.5*base: notes.append(f'{name}, "{k}": {rate(rep,len(v))} against {rate(all_r,len(fair))} overall. Do more of this.')
            elif x<=0.5*base: notes.append(f'{name}, "{k}": {rate(rep,len(v))} against {rate(all_r,len(fair))} overall. Do less of this, or change how.')
    out.append('')
out+=['## What it suggests','']+([f'- {n}' for n in notes] or ['- No clear difference yet. Keep recording, and look again in two weeks.'])
out+=['','Differences in small groups can be luck. Treat these as hints to test, not proof.']
t='\n'.join(out); print(t)
if O.out: io.open(O.out,'w',encoding='utf-8').write(t+'\n')
