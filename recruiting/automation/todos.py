#!/usr/bin/env python3
"""Keeps the "To dos" tab and the other tabs in step. Reads the tracker, works out the changes, sends nothing.
  Google Sheet:  todos.py --sheet SPREADSHEET_ID [--start todo-starter.json] [--out requests.json]
                 prints what changed, and writes the exact requests for the Google Sheets connector (batchUpdate)
  Private sheet: the same, plus --file "Tab=path" for each of the five tabs. Each file is a saved read of that tab through the connector:
                 'To dos'!A4:M600, and all columns of Pipeline, Contacts, New Leads and Target Companies
  CSV folder:    todos.py --csv recruiting/tracker [--start todo-starter.json]      changes the files itself
A tick in the sheet only records that I did something. It never sends a message or an application.
tabs.json holds each tab's number (its sheetId). Needs Python 3, nothing to install."""
import sys,os,csv,json,re,io,argparse,urllib.request,urllib.parse
from datetime import date,datetime,timedelta
A=os.path.dirname(os.path.abspath(__file__))
P=argparse.ArgumentParser(); [P.add_argument('--'+x) for x in('sheet','csv','start','out','today','tabs')]; P.add_argument('--file',action='append',default=[])
O=P.parse_args(); now=datetime.now()
today=date.fromisoformat(O.today) if O.today else now.date()
did=today-timedelta(days=1) if not O.today and now.hour<12 else today      # a morning run records yesterday's work
HEAD=['When','Done','To do','Who or where','Area','Due','Minutes','Progress','How','My notes','From','Synced','Key']
WHEN,DONE,WHAT,WHO,AREA,DUE,MIN,PROG,HOW,NOTE,FROM,SYNC,KEY=range(13)
PROGRESS=['Not started','In progress','Message sent','Waiting for reply','Call booked','Done','Skip']
TABS={'Pipeline':('Company','Next Action Date'),'Contacts':('Name','Next Follow-Up Date'),'New Leads':('Date Found','Status'),'Target Companies':('Company','Notes'),'To dos':('When','Key')}
DATES={'Pipeline':{4,7,9},'Contacts':{6,7,9},'To dos':{DUE}}
OPEN_FROM=5 if O.sheet else 2           # first row of to dos: the sheet has a small summary above
FILES=dict(x.split('=',1) for x in O.file)
def saved(p):
    d=json.load(io.open(p,encoding='utf-8'))
    while isinstance(d,dict) or (d and isinstance(d[0],dict)):       # a saved connector read, however the app wrapped it
        if isinstance(d,list): d=d[0]
        d=json.loads(d['text']) if 'text' in d else d['values'] if 'values' in d else d.get('content') or []
    return [[str(c) for c in r] for r in d]
def read(tab):
    if O.csv:
        p=os.path.join(O.csv,tab+'.csv')
        if not os.path.exists(p): 
            if tab=='To dos': return [HEAD]
            sys.exit(f'STOPPED: {p} is missing')
        t=io.open(p,encoding='utf-8-sig',newline='').read()
    elif FILES:
        if tab not in FILES: sys.exit(f'STOPPED: --file "{tab}=..." is missing. Nothing was changed.')
        t=None
    else:
        q={'tqx':'out:csv','headers':'1','sheet':tab}
        if tab=='To dos': q['range']='A4:M600'
        u=f'https://docs.google.com/spreadsheets/d/{O.sheet}/gviz/tq?'+urllib.parse.urlencode(q)
        try: t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=40).read().decode('utf-8')
        except Exception as e: sys.exit(f'STOPPED: could not read the tab {tab} ({e}). If the sheet is private, read the tabs with the connector and use --file.')
    R=saved(FILES[tab]) if t is None else [list(r) for r in csv.reader(io.StringIO(t))]
    if not R or not all(h in R[0] for h in TABS[tab]): sys.exit(f'STOPPED: no tab called "{tab}" with the usual columns. Nothing was changed.')
    n=len(HEAD) if tab=='To dos' else max(14,len(R[0])); return [(r+['']*n)[:max(n,len(r))] for r in R]
T={t:read(t) for t in TABS}; W=[]; log=[]                      # W: (tab, row number counted from 0 in T, column, value)
def put(tab,i,c,v):
    v='' if v is None else v.isoformat() if isinstance(v,date) else str(v)
    if T[tab][i][c]!=v: T[tab][i][c]=v; W.append((tab,i,c,v))
def day(s):
    try: return date.fromisoformat(str(s)[:10])
    except ValueError: return None
TD=T['To dos']
while len(TD)>1 and not TD[-1][WHAT].strip(): TD.pop()
old=len(TD)                                                     # blank rows in between stay, so row numbers stay right
C,L,K,G=T['Contacts'],T['New Leads'],T['Pipeline'],T['Target Companies']; h=lambda t,n:T[t][0].index(n)
short=lambda s,n=60:s if len(s)<=n else s[:n].rsplit(' ',1)[0]+'...'
co=lambda s:re.sub(r'\W+','',re.sub(r'\(.*?\)|\b(ai|inc|ltd)\b','',s.lower()))
focus={co(r[0]):r[0] for r in G[1:] if r[h('Target Companies','Notes')].upper().startswith('FOCUS')}
first=[r[0] for r in G[1:] if re.match(r'FOCUS(, first|\.|$)',r[h('Target Companies','Notes')],re.I)]
pkey=lambda r:'apply:'+r[0]+'|'+r[1]
sent=('Applied','Recruiter Screen','Technical Round','Case Study','Final Round','Offer','Rejected')
def person(key): 
    n=key.split(':')[1]; return next((i for i,r in enumerate(C) if i and r[0].strip()==n),None)
def role(key): return next((i for i,r in enumerate(K) if i and pkey(r)==key),None)

# 1. What I ticked or changed: carry it to the other tabs, once
for i,r in enumerate(TD):
    if not i: continue
    if not r[WHAT].strip():
        for c in range(DONE,KEY+1): r[c]='' if c!=DONE else r[c]; put('To dos',i,c,'')
        continue
    if not r[KEY]: put('To dos',i,KEY,'mine:'+re.sub(r'\W+','-',r[WHAT].lower())[:50]); put('To dos',i,FROM,r[FROM] or 'Me')
    if not r[PROG]: put('To dos',i,PROG,'Not started')
    tick=r[DONE].upper()=='TRUE'; prev=r[SYNC][11:]; kind=r[KEY].split(':')[0]
    if prev in('Done','Skip') and not tick and r[PROG]==prev:
        put('To dos',i,PROG,'In progress'); put('To dos',i,SYNC,f'{did} Reopened'); log.append(f'Reopened: {r[WHAT]}. Other tabs were not changed back'); continue
    st='Done' if tick and r[PROG]!='Skip' else r[PROG]
    if st in('Not started','In progress') or st==prev: continue
    if st=='Done' and prev=='Done': continue
    if kind=='contact' and st!='Skip':
        j=person(r[KEY]); messaged=prev in('Message sent','Waiting for reply','Call booked') or r[KEY].count(':')==2
        if j is None: log.append(f'CHECK: {r[WHAT]}: that person is not in Contacts')
        elif st in('Message sent','Waiting for reply') and prev in('Message sent','Waiting for reply'): pass
        elif st in('Message sent','Waiting for reply') or (st=='Done' and not messaged) or (st=='Done' and r[KEY].count(':')==2 and prev!='Call booked'):
            put('Contacts',j,6,did); put('Contacts',j,9,did+timedelta(7)); put('To dos',i,DUE,did+timedelta(7)) if st!='Done' else None
            if C[j][5]!='Connected' and not C[j][7]: put('Contacts',j,5,'Pending')
        else:      # a call is booked, or they answered, or the call took place
            put('Contacts',j,5,'Connected'); put('Contacts',j,7,did)
            if st=='Done': put('Contacts',j,9,did+timedelta(21))
            else:
                put('To dos',i,HOW,f'Put the date of the call in Due. Say "coffee chat with {C[j][0]}" to get ready. Afterwards say "I spoke to {C[j][0]}", then tick.')
                if day(r[DUE])==day(C[j][9]): put('To dos',i,DUE,'')
    if kind=='apply' and st=='Done':
        j=role(r[KEY])
        if j is None: log.append(f'CHECK: {r[WHAT]}: that role is not in Pipeline')
        elif K[j][6] not in sent:
            for c,v in((4,did),(6,'Applied'),(7,did),(8,'Wait for response, follow up in 2 weeks if no reply'),(9,did+timedelta(14))): put('Pipeline',j,c,v)
            log.append(f'Say "submitted {K[j][0]}" on the computer, so the exact copies are saved')
    if kind=='followups' and st=='Done':
        for j,p in enumerate(K):
            if j and p[6]=='Applied' and p[9]==r[KEY].split(':')[1]: put('Pipeline',j,8,f'Followed up {did}. Wait for response'); put('Pipeline',j,9,did+timedelta(14))
    if kind=='target' and st=='Done' and not any(co(x[2])==co(r[WHO]) for x in C[1:]): log.append(f'Who did you find at {r[WHO]}? Say "add [name] at {r[WHO]} to my contacts"')
    if st in('Done','Skip'): put('To dos',i,DONE,'TRUE'); put('To dos',i,PROG,st)
    put('To dos',i,SYNC,f'{did} {st}'); log.append(f'{st}: {r[WHAT]}')

# 2. What changed in the other tabs: close, or refresh, the to dos about it
new=[r for r in L[1:] if r[h('New Leads','Status')]=='New']; good=sum(r[8]=='High' for r in new); infocus=sum(co(r[2]) in focus for r in new)
Y,w,_=today.isocalendar(); week=f'{Y}-W{w:02d}'
def due_groups():
    g={}
    for p in K[1:]:
        if p[6]=='Applied' and day(p[9]) and day(p[9])<=today+timedelta(14): g.setdefault(p[9],[]).append(p[0])
    return g
FU=due_groups(); leads_text=f'Review {len(new)} new lead{"s"[:len(new)!=1]} ({good} High, {infocus} at focus companies)'
follow=lambda d:(f'Follow up on {len(FU[d])} applications' if len(FU[d])>1 else f'Follow up with {FU[d][0]}')
def close(i,st,why): put('To dos',i,DONE,'TRUE'); put('To dos',i,PROG,st); put('To dos',i,SYNC,f'{today} {st}'); log.append(f'Closed by itself: {TD[i][WHAT]} ({why})')
for i,r in enumerate(TD):
    if not i or not r[WHAT] or r[DONE].upper()=='TRUE': continue
    kind,_,rest=r[KEY].partition(':')
    if kind=='apply':
        j=role(r[KEY]); s=K[j][6] if j else ''
        if s!='Ready to Submit' or K[j][8].startswith('Do not send'): close(i,'Done' if s in sent else 'Skip',f'now {s or "not in Pipeline"}')
        elif not K[j][8].startswith(r[HOW].split(' Tick')[0]): put('To dos',i,HOW,K[j][8].rstrip('.')+'. Tick once it is sent.')
    if kind=='interview' and not any(rest==f'{p[0]}|{p[1]}|{p[6]}' for p in K[1:]): close(i,'Done','the stage changed')
    if kind=='followups': close(i,'Done','no application is waiting for that date') if rest not in FU else put('To dos',i,WHAT,follow(rest))
    if kind=='leads': close(i,'Done','nothing left to review') if not new else close(i,'Skip','a new week started') if rest!=week else put('To dos',i,WHAT,leads_text)
    if kind=='target' and any(co(x[2])==co(r[WHO]) for x in C[1:]): close(i,'Done','you have a contact there')
    if kind=='weekly' and not rest.endswith(week): close(i,'Skip','that week is over')
    if kind=='contact':
        j=person(r[KEY])
        if j and C[j][8]=='Used' and r[KEY].count(':')==1: close(i,'Done','the referral went in')
        elif j and r[PROG] in('Message sent','Waiting for reply') and day(C[j][9]): put('To dos',i,DUE,C[j][9])

# 3. New to dos
have={r[KEY] for r in TD[1:]}; opened={r[KEY] for r in TD[1:] if r[WHAT] and r[DONE].upper()!='TRUE'}
def add(key,what,who,area,due,mins,how,src):
    if key in have: return
    have.add(key); r=['','FALSE',what,who,area,due.isoformat() if isinstance(due,date) else due or '',str(mins),'Not started',how,'',src,'',key]; TD.append(r); log.append('New: '+what)
if O.start:
    for s in json.load(io.open(O.start,encoding='utf-8')): add(s['key'],s['what'],s.get('who',''),s['area'],s.get('due') or (today+timedelta(s['days']) if 'days' in s else ''),s.get('minutes',''),s['how'],s.get('from','Plan'))
d=lambda n:today+timedelta(n)
for r in C[1:]:
    n,c=r[0].strip(),r[2]
    if not n: continue
    if r[8]=='Offered' and not r[6]: add(f'contact:{n}',f'Message {n} about the {c} referral',c,'Networking',d(2),10,f'Say "show my message to {n}". Edit and send it, then set Progress to "Message sent", later "Call booked".','Contacts')
    elif not r[6] and not r[7] and r[5]!='Connected' and co(c) in focus: add(f'contact:{n}',f'Message {n} at {c}',c,'Networking',d(7),10,f'Say "draft outreach for {n} at {c}". Send it, then set Progress to "Message sent".','Contacts')
    f=day(r[9])
    if f and f<=d(3) and not any(k.startswith(f'contact:{n}') for k in opened): add(f'contact:{n}:{f}',f'Follow up with {n} at {c}',c,'Networking',f,10,f'Say "draft a follow-up to {n}". Send it, then tick.','Contacts')
for c in first:
    if not any(co(x[2])==co(c) for x in C[1:]): add('target:'+c,f'Find one person at {c}',c,'Networking',d(7),15,f'Say "find alumni at {c}", then "add [name] at {c} to my contacts".','Target Companies')
for p in K[1:]:
    near=co(p[0]) in focus
    if p[6]=='Ready to Submit' and not p[8].startswith('Do not send'): add(pkey(p),f'Send: {p[0]}, {short(p[1])}',p[0],'Applications',d(2 if near else 7),20,p[8].rstrip('.')+'. Tick once it is sent.','Pipeline')
    if p[6] in sent[1:6]:
        x=day(p[9]); what='Answer the offer from' if p[6]=='Offer' else f'Get ready for the {p[6].lower()} at'
        add(f'interview:{p[0]}|{p[1]}|{p[6]}',f'{what} {p[0]}',p[0],'Interviews',max(today,x-timedelta(1)) if x else d(1),60,f'Say "prep me for {p[0]}".','Pipeline')
for x in sorted(FU): add('followups:'+x,follow(x),short(', '.join(FU[x]),120),'Applications',x,30,'One message to one person at each, focus companies first. Tick when all are done. For only some, tell Claude which.','Pipeline')
if new: add('leads:'+week,leads_text,'New Leads tab','Applications',d(2),15,'Set each to Submit, Apply or Skip, focus companies first. Skip freely.','New Leads')
sunday=today+timedelta(7-today.isoweekday())
add('weekly:network:'+week,'Networking hour: 3 messages, all follow-ups','Focus companies','Every week',max(today,sunday-timedelta(2)),60,'Say "who should I write to this week?"','Every week')
add('weekly:review:'+week,'Weekly review','All tabs','Every week',sunday,30,'Say "weekly review" to Claude.','Every week')

# 4. Hand over the changes
live=[r for r in TD[1:] if r[WHAT] and r[DONE].upper()!='TRUE']; live.sort(key=lambda r:r[DUE] or '9999')
print('\n'.join(['CHANGED:']+['- '+x for x in log] if log else ['Nothing changed']))
late=sum(bool(day(r[DUE]) and day(r[DUE])<today) for r in live)
print(f'\nOPEN: {len(live)}, overdue {late}. Next five:'); [print(f'- {r[DUE] or "any time"}: {r[WHAT]}') for r in live[:5]]
bad=re.compile(r'[\w.+-]+@[\w-]+\.\w+|\+\d[\d ]{7,}'); leak=[r[WHAT] for r in TD[old:] if bad.search(' '.join(r))]
if leak: sys.exit('STOPPED: an email address or phone number would go into the sheet: '+'; '.join(leak))
if O.csv:
    TD[1:]=[r for r in TD[1:] if r[WHAT].strip()]
    for r in TD[1:]:
        x=day(r[DUE]); r[WHEN]='Done' if r[DONE].upper()=='TRUE' else 'Any time' if not x else 'Overdue' if x<today else 'Today' if x==today else 'This week' if x<=d(7) else 'Later'
    TD[1:]=sorted(TD[1:],key=lambda r:(r[DONE].upper()=='TRUE',r[DUE] or '9999'))
    for t in('Pipeline','Contacts','To dos'):
        n=len(HEAD) if t=='To dos' else len([x for x in T[t][0] if x])
        with io.open(os.path.join(O.csv,t+'.csv'),'w',encoding='utf-8',newline='') as f: csv.writer(f).writerows(r[:n] for r in T[t])
    sys.exit(0)
ID=json.load(open(O.tabs or os.path.join(A,'tabs.json'))); req=[]
def cell(tab,c,v):
    if v=='': return {'userEnteredValue':None}
    if c in DATES[tab] and day(v): return {'userEnteredValue':{'numberValue':(day(v)-date(1899,12,30)).days},'userEnteredFormat':{'numberFormat':{'type':'DATE','pattern':'yyyy-mm-dd'}}}
    if tab=='To dos' and c==DONE: return {'userEnteredValue':{'boolValue':v=='TRUE'}}
    if tab=='To dos' and c==MIN and v.isdigit(): return {'userEnteredValue':{'numberValue':int(v)}}
    return {'userEnteredValue':{'stringValue':v}}
def cells(tab,row,col,vals): 
    x=[cell(tab,col+k,v) for k,v in enumerate(vals)]; dt=any('userEnteredFormat' in y for y in x)
    return {'updateCells':{'start':{'sheetId':ID[tab],'rowIndex':row,'columnIndex':col},'rows':[{'values':x}],'fields':'userEnteredValue'+(',userEnteredFormat.numberFormat' if dt and len(x)==1 else '')}}
up=lambda tab,i:i+OPEN_FROM-2 if tab=='To dos' else i
for tab,i,c in dict.fromkeys((t,i,c) for t,i,c,_ in W): req.append(cells(tab,up(tab,i),c,[T[tab][i][c]]))
n0,n1=up('To dos',old),up('To dos',len(TD))
if len(TD)>old:
    # pasted as plain values, tab separated. A leading = + - @ is dropped, so text from a posting can never run as a formula
    safe=lambda v:re.sub(r'^["=+\-@\s]+','',re.sub(r'\s+',' ',v))
    req.append({'pasteData':{'coordinate':{'sheetId':ID['To dos'],'rowIndex':n0,'columnIndex':1},'type':'PASTE_VALUES','delimiter':'\t',
        'data':'\n'.join('\t'.join(safe(v) for v in r[1:]) for r in TD[old:])}})
if req and len(TD)>1: req.append({'sortRange':{'range':{'sheetId':ID['To dos'],'startRowIndex':OPEN_FROM-1,'endRowIndex':n1,'startColumnIndex':1,'endColumnIndex':13},'sortSpecs':[{'dimensionIndex':DONE,'sortOrder':'ASCENDING'},{'dimensionIndex':DUE,'sortOrder':'ASCENDING'}]}})
out=O.out or os.path.join(A,'todo-requests.json')
io.open(out,'w',encoding='utf-8').write(json.dumps(req,ensure_ascii=False)); print(f'\n{len(req)} requests in {out}' if req else '\nNothing to write')
