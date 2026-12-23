#!/usr/bin/env python3
"""Job scanner for the recruitment tracker. Reads public job feeds only; sends nothing personal.
  scan.py            print new matching roles as JSON, best first (at most --max)
  scan.py --extra f.json   also score roles found elsewhere (job alert emails, web search).
                     f.json is a list of {"company","title","location","link","source"}
  scan.py --boards   only the open job boards, not the company feeds
  scan.py --commit   remember the roles from the last scan, so they are not offered again
  scan.py --known f  also leave out the roles in this file. Repeat it for several files. Either a list of
                     ["Company","Role title","link"] in JSON, a saved read of a tracker tab, or a tracker CSV file
  scan.py --sheet ID the same, straight from the Google Sheet. Works only if anyone with the link can view it
--known and --sheet are for the cloud, where nothing is saved between runs and the tracker is the memory.
What to look for is in config.json; companies are in companies.psv. A company's feed can be greenhouse:, ashby:, lever:,
smartrecruiters:, workable: or recruitee: with its board name, workday: with its careers site address, or any careers page address.
Boards in extra_boards with an address are read too: an RSS feed, a page with job listings, or links that match the job titles.
Run --commit only after the rows are in the sheet."""
import csv,json,re,sys,os,html,time,datetime as dt,urllib.request,urllib.parse,concurrent.futures as cf
import io
def open(p,m='r'): return io.open(p,m,encoding=None if 'b' in m else 'utf-8')   # same on Mac, Windows and Linux
D=os.path.dirname(os.path.abspath(__file__)); P=lambda n:os.path.join(D,n)
def load(n,d):
    try: return json.load(open(P(n)))
    except FileNotFoundError: return d
def raw(u,t=25):
    for k in (0,1):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=t).read().decode('utf-8','replace')
        except Exception as e: err=e; time.sleep(1)
    raise err
get=lambda u:json.loads(raw(u))
C=json.load(open(P('config.json'))); T=C['titles']; ON=C['boards']
def rx(items):
    o=[]
    for i in items:
        i=i.strip()
        if not i: continue
        o.append(i if re.search(r'[\\(\[]',i) else r'\b'+re.escape(i.rstrip('*').lower())+('' if i.endswith('*') else r's?\b'))
    return '|'.join(o) or r'(?!)'
norm=lambda s:re.sub(r'[^a-z0-9]+',' ',s.lower()).strip()

# ---- feeds: each returns (title, location, link, apply link, posted date, detail url)
def greenhouse(s):
    return [(j['title'],j['location']['name'],j['absolute_url'],j['absolute_url'],(j.get('first_published') or j['updated_at'])[:10],f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs/{j['id']}") for j in get(f"https://boards-api.greenhouse.io/v1/boards/{s}/jobs")['jobs']]
def ashby(s):
    o=[]
    for j in get(f"https://api.ashbyhq.com/posting-api/job-board/{s}")['jobs']:
        if j.get('isListed') is False: continue
        l=[j.get('location') or '']+[x.get('location','') for x in j.get('secondaryLocations',[])]
        a=((j.get('address') or {}).get('postalAddress') or {}).get('addressCountry')
        if a: l[0]+=', '+a
        o.append((j['title'],'; '.join(l)+(' (remote)' if j.get('isRemote') else ''),j['jobUrl'],j['applyUrl'],j['publishedAt'][:10],'text:'+(j.get('descriptionPlain') or '')))
    return o
def lever(s):
    return [(j['text'],'; '.join(j['categories'].get('allLocations') or [j['categories'].get('location') or ''])+', '+(j.get('country') or ''),j['hostedUrl'],j['applyUrl'],dt.date.fromtimestamp(j['createdAt']/1000).isoformat(),'text:'+(j.get('descriptionPlain') or '')+' '+' '.join(x.get('content','') for x in j.get('lists',[]))+(j.get('additionalPlain') or '')) for j in get(f"https://api.lever.co/v0/postings/{s}?mode=json")]
def smartrecruiters(s):
    o=[];n=0
    while True:
        d=get(f"https://api.smartrecruiters.com/v1/companies/{s}/postings?limit=100&offset={n}")
        for j in d['content']:
            u=f"https://jobs.smartrecruiters.com/{s}/{j['id']}"; l=j['location']
            o.append((j['name'],l.get('fullLocation') or f"{l.get('city')}, {l.get('country')}",u,u,j['releasedDate'][:10],f"https://api.smartrecruiters.com/v1/companies/{s}/postings/{j['id']}"))
        n+=100
        if n>=d['totalFound'] or n>=1500: return o
def clera(q):
    o=[]
    for c in C['clera_countries']:
        try: d=get("https://www.getclera.com/api/public/job-listings?"+urllib.parse.urlencode({'query':q,'country':c}))['data']
        except Exception: continue
        for j in d:
            u=j['url'].split('&utm')[0]
            o.append((j['title'],(j.get('location') or '')+(' (remote)' if j.get('workArrangement')=='remote' else ''),u,u,(j.get('postedAt') or '')[:10],'',j['company'],{True:'Yes',False:'No'}.get(j.get('visaSponsorship'),'Unknown')))
    return o
def te_job(u):
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>',raw(u),re.S):
        j=json.loads(m)
        if j.get('@type')=='JobPosting':
            l=j.get('jobLocation') or {}; l=l if isinstance(l,list) else [l]
            return (html.unescape(j['title']),'; '.join(x.get('address',{}).get('addressLocality','') for x in l),clean(j.get('url') or u),clean(j.get('url') or u),j['datePosted'][:10],'text:'+j.get('description',''),html.unescape(j['hiringOrganization']['name']),'Unknown')
def techeurope():
    us=re.findall(r'<loc>(https://jobs\.techeurope\.io/jobs/[^<]+)',raw("https://jobs.techeurope.io/sitemap.xml"))[:120]
    with cf.ThreadPoolExecutor(6) as ex: return [j for j in ex.map(te_job,us) if j]


def post(u,data):
    r=urllib.request.Request(u,data=json.dumps(data).encode(),headers={"User-Agent":"Mozilla/5.0","Content-Type":"application/json","Accept":"application/json"})
    return json.loads(urllib.request.urlopen(r,timeout=25).read().decode('utf-8','replace'))
def workday(u):
    """a Workday careers site, such as https://company.wd5.myworkdayjobs.com/External: the newest 20 roles for each search"""
    p=urllib.parse.urlparse(u); host=p.netloc; site=[x for x in p.path.split('/') if x and not re.fullmatch(r'[a-z]{2}-[A-Z]{2}',x)][0]
    api=f"https://{host}/wday/cxs/{host.split('.')[0]}/{site}"; o=[]; today=dt.date.today()
    for q in C['searches'] or ['']:
        for j in post(api+'/jobs',{"appliedFacets":{},"limit":20,"offset":0,"searchText":q}).get('jobPostings',[]):
            l=j.get('locationsText') or ''
            if re.fullmatch(r'\d+ Locations',l): l=j['externalPath'].split('/')[2].replace('-',' ')   # "2 Locations": the first one is in the link
            s=(j.get('postedOn') or '').lower(); n=0 if 'today' in s else 1 if 'yesterday' in s else int((re.search(r'(\d+)',s) or [0,31])[1])+(1 if '+' in s else 0)
            o.append((j['title'],l,f"https://{host}/{site}{j['externalPath']}",f"https://{host}/{site}{j['externalPath']}",(today-dt.timedelta(n)).isoformat(),'wdjson:'+api+j['externalPath']))
    return o
def workable(s):
    return [(j['title'],', '.join(x for x in (j.get('city'),j.get('country')) if x)+(' (remote)' if j.get('telecommuting') else ''),j['url'],j['url'],(j.get('published_on') or '')[:10],'') for j in get(f"https://apply.workable.com/api/v1/widget/accounts/{s}")['jobs']]
def recruitee(s):
    return [(j['title'],(j.get('location') or '')+(' (remote)' if j.get('remote') else ''),j['careers_url'],j['careers_url'],(j.get('published_at') or '')[:10],'text:'+(j.get('description') or '')) for j in get(f"https://{s}.recruitee.com/api/offers/")['offers']]
ROBOTS={}
def allowed(u):
    """follow the site's robots.txt, as a polite reader should"""
    import urllib.robotparser
    o='{0.scheme}://{0.netloc}'.format(urllib.parse.urlparse(u))
    if o not in ROBOTS:
        r=urllib.robotparser.RobotFileParser()
        try: r.parse(raw(o+'/robots.txt',10).splitlines())
        except Exception: r=None
        ROBOTS[o]=r
    return ROBOTS[o] is None or ROBOTS[o].can_fetch('*',u)
def page(u):
    """any careers page or job board page. Reads, in this order: an RSS or Atom feed; the job listings a page publishes for search
    engines (schema.org JobPosting); or, failing both, links whose text matches my job titles (no date or place: the company's market is used).
    Each returns (title, location, link, apply link, posted date, detail, company, visa)"""
    if not allowed(u): raise PermissionError('robots.txt asks not to read it')
    s=raw(u); o=[]; f=lambda x:html.unescape(re.sub(r'<[^>]+>|<!\[CDATA\[|\]\]>','',x or '')).strip()
    if re.match(r'\s*(<\?xml[^>]*>\s*)?<(rss|feed)\b',s):
        for x in re.findall(r'<(?:item|entry)\b.*?</(?:item|entry)>',s,re.S):
            g=lambda k:(re.search(rf'<{k}\b[^>]*>(.*?)</{k}>',x,re.S) or [0,''])[1]
            l=g('link') or (re.search(r'<link[^>]+href="([^"]+)"',x) or [0,''])[1]; d=g('pubDate') or g('published') or g('updated')
            try: d=dt.datetime.strptime(d.strip()[5:16],'%d %b %Y').date().isoformat() if ',' in d[:5] else d.strip()[:10]
            except Exception: d=''
            n,co=f(g('title')),''
            m=re.match(r'([^:]{2,60}):\s+(.+)',n)   # many boards write "Company: Title"
            if m: co,n=m[1],m[2]
            o.append((n,f(g('location') or g('region') or g('country')),f(l),f(l),d,'text:'+f(g('description') or g('content') or g('summary')),co,'Unknown'))
        return o
    def walk(x):
        if isinstance(x,list):
            for y in x: yield from walk(y)
        elif isinstance(x,dict):
            if x.get('@type')=='JobPosting' or 'JobPosting' in (x.get('@type') or []): yield x
            for k in ('@graph','itemListElement','item'):
                if k in x: yield from walk(x[k])
    for b in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>',s,re.S):
        try: d=json.loads(b.strip())
        except Exception: continue
        for j in walk(d):
            ls=j.get('jobLocation') or []; ls=ls if isinstance(ls,list) else [ls]
            l='; '.join(', '.join(v for v in ((x.get('address') or {}).get('addressLocality'),(x.get('address') or {}).get('addressCountry') if isinstance((x.get('address') or {}).get('addressCountry'),str) else '') if v) for x in ls if isinstance(x,dict))
            if j.get('jobLocationType')=='TELECOMMUTE': l=(l+' (remote)').strip()
            w=urllib.parse.urljoin(u,j.get('url') or u); co=j.get('hiringOrganization') or {}
            o.append((f(j.get('title')),l,w,w,(j.get('datePosted') or '')[:10],'text:'+f(j.get('description')),f(co.get('name') if isinstance(co,dict) else co),'Unknown'))
    if o: return o
    for h,x in re.findall(r'<a\b[^>]*href="([^"#][^"]*)"[^>]*>(.*?)</a>',s,re.S):
        x=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',x))).strip()
        if 3<len(x)<140 and score(x,9,''): w=urllib.parse.urljoin(u,html.unescape(h)); o.append((x,'',w,w,'','','','Unknown'))
    return list({j[2]:j for j in o}.values())
def board_url(b):
    """an entry in extra_boards: "Name, address, place" or {"name","url","place"}. Returns (name, address or None, place)"""
    if isinstance(b,dict): return b.get('name') or b.get('url'),b.get('url'),b.get('place','')
    n,_,a=str(b).partition(','); a,_,pl=a.strip().partition(','); m=re.search(r'(https?://\S+|[\w-]+(?:\.[\w-]+)+(?:/\S*)?)',a or n)
    return n.strip(),(m[1] if m[1].startswith('http') else 'https://'+m[1]) if m else None,pl.strip()
# ---- open job boards with a free public feed. Their terms ask for a link back, so links stay on the board.
# Each returns (title, location, link, apply link, posted date, detail, company, visa)
day=lambda n:dt.date.fromtimestamp(int(n)).isoformat()
def rem(l): return (l.strip() or 'Worldwide')+' (remote)'
def remoteok():
    return [(html.unescape(j['position']),rem(j.get('location') or ''),j['url'],j['url'],j['date'][:10],'text:'+j.get('description',''),html.unescape(j['company']),'Unknown') for j in get('https://remoteok.com/api') if j.get('position')]
def remotive():
    return [(j['title'],rem(j['candidate_required_location'].replace(',',';')),j['url'],j['url'],j['publication_date'][:10],'text:'+j['description'],j['company_name'],'Unknown') for j in get('https://remotive.com/api/remote-jobs')['jobs']]
ABROAD=r"z[uü]rich|zurich|geneva|genf|basel|\bbern\b|lausanne|switzerland|schweiz|vienna|wien|graz|linz|salzburg|austria|paris|lyon|france|madrid|barcelona|valencia|spain|lisbon|porto|portugal|milan|rome|italy|dublin|ireland|brussels|antwerp|belgium|luxembourg|stockholm|copenhagen|oslo|helsinki|warsaw|krak|prague|budapest|bucharest|athens|london|amsterdam|rotterdam|new york|worldwide|europe"
def arbeitnow():
    o=[]
    for p in (1,2,3):
        for j in get(f'https://www.arbeitnow.com/api/job-board-api?page={p}')['data']:
            l=j['location'] or ''; c='Netherlands' if 'arbeitnow.nl' in j['url'] else 'United Kingdom' if 'arbeitnow.co.uk' in j['url'] else 'Germany'
            if not re.search(r',|;',l) and not re.search(ABROAD,l,re.I) and c.lower() not in l.lower(): l=(l+', '+c).strip(', ')
            o.append((html.unescape(j['title']),l+(' (remote)' if j['remote'] else ''),j['url'],j['url'],day(j['created_at']),'text:'+j['description'],html.unescape(j['company_name']),'Unknown'))
    return o
def himalayas():
    o=[]
    for q in C['searches']:
        for j in get('https://himalayas.app/jobs/api/search?'+urllib.parse.urlencode({'q':q}))['jobs']:
            u=j['guid']; o.append((j['title'],rem('; '.join(j.get('locationRestrictions') or [])),u,u,day(j['pubDate']),'text:'+j.get('description',''),j['companyName'],'Unknown'))
    return o
def jobicy():
    return [(html.unescape(j['jobTitle']),rem(j['jobGeo'].replace(',',';')),j['url'],j['url'],j['pubDate'][:10],'text:'+j.get('jobDescription',''),html.unescape(j['companyName']),'Unknown') for j in get('https://jobicy.com/api/v2/remote-jobs?count=100')['jobs']]
def weworkremotely():
    o=[]
    for x in re.findall(r'<item>(.*?)</item>',raw('https://weworkremotely.com/remote-jobs.rss'),re.S):
        f=lambda t:html.unescape((re.search(rf'<{t}>(.*?)</{t}>',x,re.S) or ['',''])[1]).strip()
        co,_,t=f('title').partition(': ')
        o.append((t,rem(re.sub(r'[^\w\s;,.\-]','',f('country').replace(' and ',' ').replace(',',';')) or f('region')),f('link'),f('link'),dt.datetime.strptime(f('pubDate')[5:16],'%d %b %Y').date().isoformat(),'text:'+f('description'),co,'Unknown'))
    return o
def hackernews():
    """the monthly 'Who is hiring?' thread: each top comment starts Company | Role | Place"""
    h=next(x for x in get('https://hn.algolia.com/api/v1/search_by_date?tags=story,author_whoishiring&hitsPerPage=6')['hits'] if 'who is hiring' in x['title'].lower()); n=int(h['objectID']); o=[]
    for c in get(f'https://hn.algolia.com/api/v1/search?tags=comment,story_{n}&hitsPerPage=1000')['hits']:
        if c.get('parent_id')!=n or not c.get('comment_text'): continue
        t=c['comment_text']; s=[re.sub(r'<[^>]+>','',html.unescape(p)).strip() for p in t.split('<p>')[0].split('|')]
        if len(s)<3: continue
        i=next((k for k,p in enumerate(s[1:],1) if score(p,None,'')),None)
        if i: 
            u=f"https://news.ycombinator.com/item?id={c['objectID']}"
            o.append((s[i][:120],'; '.join(p for k,p in enumerate(s) if k not in(0,i) and len(p)<80),u,u,c['created_at'][:10],'text:'+t,s[0][:60],'Yes' if re.search(r'\bvisa\b',' '.join(s),re.I) and not re.search(r'\bno visa',' '.join(s),re.I) else 'Unknown'))
    return o
def fd_job(u):
    s=raw(u); m=lambda p:html.unescape((re.search(p,s) or ['',''])[1])
    t,_,co=m(r'property="og:title" content="([^"]+)"').rsplit(' \u00b7 ',1)[0].rpartition(' at ')
    l=next((x for x in m(r'property="og:description" content="([^"]+)"').split(' \u00b7 ')[1:] if not re.search(r'[$\u20ac\u00a3\d]K|[$\u20ac\u00a3]\d',x)),'')  # never the salary
    a=m(r'href="(https?://[^"]+)"[^>]*>[^<]*[Aa]pply') or u
    return (t.strip(),l,u,a,'','',co.strip(),'Unknown')
def forwarddeployed():
    """forwarddeployed.fun: forward deployed roles only, gathered hourly from public job boards.
    Its sitemap lists every role with a date; read the newest 80 from the last 10 days"""
    cut=(dt.date.today()-dt.timedelta(10)).isoformat()
    es=sorted(re.findall(r'<loc>(https://www\.forwarddeployed\.fun/jobs/[^<]+)</loc>\s*<lastmod>(\d{4}-\d\d-\d\d)',raw('https://www.forwarddeployed.fun/sitemap.xml')),key=lambda e:e[1],reverse=True)
    es=[e for e in es if e[1]>=cut][:80]
    def one(e):
        try: j=fd_job(e[0]); return j[:4]+(e[1],)+j[5:]
        except Exception: return None
    with cf.ThreadPoolExecutor(6) as ex: return [j for j in ex.map(one,es) if j and j[0]]
def unemploymentcenter():
    """unemployment.center: a public job map with a documented JSON API (no key; its terms allow agents, not bulk copies).
    One page of the newest 50 per search, and per role key in unemployment_center_roles. Links go to the employer's apply page"""
    o=[]
    for p in [{'q':q} for q in C['searches']]+[{'role':r} for r in C.get('unemployment_center_roles',[])]:
        for j in get('https://unemployment.center/api/jobs?'+urllib.parse.urlencode({**p,'sort':'newest','limit':50}))['jobs']:
            if not (j.get('postedAt') and j.get('applyUrl') and j.get('title') and j.get('company')): continue
            l=(j.get('location') or '')+(' (remote)' if j.get('remote') else '')
            o.append((j['title'],l,f"https://unemployment.center/job/{j['id']}",j['applyUrl'],j['postedAt'][:10],'',j['company'],'Unknown'))
        time.sleep(1)
    return o
BOARDS={'remoteok':'Remote OK','remotive':'Remotive','arbeitnow':'Arbeitnow','himalayas':'Himalayas','jobicy':'Jobicy','weworkremotely':'We Work Remotely','hackernews':'Hacker News','forwarddeployed':'Forward Deployed','unemploymentcenter':'Unemployment Center'}
# ---- where
US=r"united states|\busa?\b|\bus-|, ?(al|ak|az|ar|co|ct|fl|ga|hi|id|il|ia|ks|ky|la|me|md|ma|mi|mn|ms|mo|mt|ne|nv|nh|nj|nm|ny|nc|nd|oh|ok|or|pa|ri|sc|sd|tn|tx|ut|vt|va|wa|wv|wi|wy|dc)\b|, ca\b(?!.*canada)|san francisco|new york|massachusetts|california|texas|seattle|chicago|boston|austin|atlanta|denver|los angeles|menlo park|bellevue|san mateo|washington"
LOC=[(n,rx(g['match'])) for n,g in enumerate(C['places'],1)]; USR=C.get('united_states_rank'); FAR=C.get('low_score_max_rank',4)
USP=[(n,rx(g['match'])) for n,g in enumerate(C['places'],1) if g.get('in_united_states')]
def place(l):
    """rank 1 is the first group of places in config.json; None means outside my list"""
    best=None
    for p in re.split(r';|\||•| or |(?<!,) / ',l):
        p=p.strip().lower(); r=None
        if re.search(US,p): r=next((n for n,x in USP if re.search(x,p)),USR)
        else:
            for n,x in LOC:
                if re.search(x,p): r=n;break
            if r is None and re.fullmatch(r'(remote|anywhere|global|worldwide)( in the world)?[ ,\-]*(global|worldwide|\(remote\))?',p): r=C.get('remote_rank')
        if r and (best is None or r<best[0]): best=(r,p)
    return best
def tidy(l):
    ps=[]
    for p in re.split(r';|\|',l):
        x=[]
        for q in re.split(r',',p):
            q=q.strip()
            if q and q not in x and not(q=='United Kingdom' and 'UK' in x): x.append(q)
        if x and ', '.join(x) not in ps: ps.append(', '.join(x))
    return '; '.join(ps)[:110]
# ---- how fresh: roles posted in the last fresh_hours, or older good fits that few people have applied to
H=C.get('fresh_hours',72); FA=C.get('older_if_few_applicants',{})
def applicants(x):
    """a count from an alert or posting: 23, "23 applicants", "Over 100 applicants", "Be an early applicant". None if not given"""
    if x is None or x=='': return None
    if isinstance(x,(int,float)): return int(x)
    s=str(x).lower().replace(',','')
    m=re.search(r'first (\d+) applicants',s)
    if m: return int(m[1])
    if 'early applicant' in s: return 0
    m=re.search(r'(?:over|more than) (\d+)',s)
    if m: return int(m[1])+1
    m=re.search(r'(\d+)\+? ?(?:applicants|applications|candidates|people)',s) or re.fullmatch(r'\s*(\d+)\s*',s)
    return int(m[1]) if m else None
# ---- what
def score(t,tier,typ):
    """rules run in this order: exclude, high, special rules, medium, low (low only at my target companies)"""
    x=t.lower()
    if re.search(rx(T['exclude']),x): return None
    if re.search(rx(T['high']),x): return 'High'
    for r in C.get('rules',[]):
        if re.search(r['title'],x) and not(r.get('not') and re.search(r['not'],x)) and not(r.get('and') and not re.search(r['and'],x)) and not(r.get('tiers') and tier not in r['tiers']) and not(r.get('types') and typ not in r['types']): return r['score']
    if re.search(rx(T['medium']),x): return 'Medium'
    if re.search(rx(T['low']),x) and tier: return 'Low'
    return None
ME=[l.lower() for l in C['my_languages']]
LANG='|'.join(l for l in "english|french|german|dutch|spanish|italian|portuguese|swedish|danish|norwegian|finnish|polish|japanese|korean|mandarin|arabic|hebrew|czech|greek|turkish|romanian".split('|') if l not in ME)
def details(r):
    """read the posting itself: language, visa and years, quoted or flagged, never guessed"""
    d=r.pop('_d','')
    try:
        if d.startswith('text:'): t=d[5:]
        elif 'greenhouse' in d: t=html.unescape(get(d).get('content',''))
        elif d.startswith('wdjson:'): t=get(d[7:])['jobPostingInfo'].get('jobDescription','')
        elif 'smartrecruiters' in d: t=' '.join(s.get('text','') for s in get(d)['jobAd']['sections'].values() if isinstance(s,dict))
        else: r['flags'].append('posting not read');return r
    except Exception: r['flags'].append('posting could not be read');return r
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',html.unescape(t)))
    o=re.search(r"\b(wir|und|für)\b",t[:1500],re.I); fr=re.search(r"\b(nous|vous|avec|pour)\b",t[:1500],re.I)
    if ((o and 'german' not in ME) or (fr and not o and 'french' not in ME)) and len(re.findall(r"\b(the|and|you|with)\b",t,re.I))<len(t)/400: r['flags'].append('posting not in English')
    m=re.search(rf"[^.•]{{0,60}}\b((?:fluen\w+|native|proficien\w+|business[- ]level|professional)[^.•]{{0,40}}\b(?:{LANG})|(?:{LANG})[^.•]{{0,30}}\b(?:fluen\w+|native|proficien\w+|required|speak\w+))\b",t,re.I)
    if m: r['flags'].append('language: "'+m[1].strip()[:80]+'"')
    m=re.search(r"[^.]{0,80}\b(sponsor\w*)\b[^.]{0,80}",t,re.I)
    if m and re.search(r"visa|immigration|work authori|work permit",m[0],re.I):
        s=m[0].lower(); r['visa']='Yes' if re.search(r"\bwe (do|can|will) sponsor|sponsorship (is )?(available|offered|provided)",s) and 'not' not in s.split('sponsor')[0] else 'No' if re.search(r"\bnot?\b|unable|cannot|can't|without|n't",s) else 'Yes'; r['flags'].append('visa: "'+m[0].strip()[:130]+'"')
    m=re.search(r"\b(\d{1,2})\+? ?(?:-|to|–)? ?(\d{1,2})?\+? years",t)
    if m: r['flags'].append(m[0]+' asked')
    return r
def clean(u):
    # LinkedIn alert links carry personal login tokens: keep only the job number
    m=re.search(r'linkedin\.com/(?:comm/)?jobs/view/(?:[^/?]*-)?(\d+)',u)
    if m: return f'https://www.linkedin.com/jobs/view/{m[1]}/'
    return re.sub(r'[?&](utm_\w+|trk\w*|otpToken|midToken|midSig|refId|trackingId|eid|lipi)=[^&]*','',u)
def rows_known(rs,name):
    """link and company|title keys from a table with a header row, or from plain [company, title, link] rows"""
    rs=[[str(x) for x in r] for r in rs if r]; s=set()
    if not rs: return s,0
    h=[x.strip().lstrip('\ufeff') for x in rs[0]]
    if 'Company' in h and 'Role Title' in h: c,t,l=h.index('Company'),h.index('Role Title'),h.index('Job Link') if 'Job Link' in h else 99; rs=rs[1:]
    elif len(h) in (2,3): c,t,l=0,1,2
    else: raise ValueError(name+' has no Company and Role Title columns')
    for r in rs:
        if len(r)>t and r[c].strip(): s.add(norm(r[c])+'|'+norm(r[t])); s.add(r[l].strip() if len(r)>l else '')
    s.discard(''); return s,len(rs)
def known_file(p):
    if p.lower().endswith('.csv'): return rows_known(list(csv.reader(io.open(p,encoding='utf-8-sig',newline=''))),p)
    d=json.load(open(p))
    while isinstance(d,dict) or (d and isinstance(d[0],dict)):   # a saved read of a tab, however the app wrapped it
        if isinstance(d,list): d=d[0]
        d=json.loads(d['text']) if 'text' in d else d['values'] if 'values' in d else d.get('content') or []
    return rows_known(d,p)
def in_sheet(i,tab): return rows_known(list(csv.reader(io.StringIO(raw(f"https://docs.google.com/spreadsheets/d/{i}/gviz/tq?"+urllib.parse.urlencode({'tqx':'out:csv','headers':1,'sheet':tab}))))),tab)
def scan(mx,days,extra=(),only_boards=False,files=(),sheet=None):
    today=dt.date.today(); seen=set(load('seen.json',[])); cos=[];err=[];out={};late={};had={}
    for f,a in [(known_file,(p,)) for p in files]+([(in_sheet,(sheet,t)) for t in('New Leads','Pipeline','Dismissed')] if sheet else []):
        try: more,k=f(*a); seen|=more; had[os.path.basename(a[-1])]=k
        except Exception as e: err.append(f"TRACKER NOT READ ({os.path.basename(a[-1])}), check duplicates by hand: {type(e).__name__}")
    for l in open(P('companies.psv')):
        c=l.rstrip('\n').split('|')
        if len(c)==7 and c[6].strip() and not only_boards: cos.append(c)
    tiers={norm(l.split('|')[0]):(int(l.split('|')[2]),l.split('|')[1],l.split('|')[0]) for l in open(P('companies.psv')) if l.strip()}
    def known(n):
        n=norm(n)
        for k,v in tiers.items():
            if n==k or k.startswith(n+' ') or n.startswith(k+' '): return v
    def add(co,tier,typ,j,src,visa='Unknown',few=None):
        t,l,u,a,d,det=j[:6]; s=score(t,tier,typ); w=place(l)
        if not s or not w: return 0
        if s=='Low' and w[0]>FAR: return 0
        key=norm(co)+'|'+norm(t); old=(today-dt.date.fromisoformat(d)).days if d else None
        if u in seen or key in seen: return 1
        note=[]
        if old is not None and old*24>H:
            if not(s in FA.get('scores',[]) and few is not None and few<=FA.get('max_applicants',0) and old<=FA.get('max_days',0)):
                if s=='High': late[key]=f"{co}: {t.strip()}, posted {d}"
                return 1
            note=[f'older than {H} hours but only {few} applicants']
        r=dict(company=co,title=t.strip(),location=tidy(l),link=u,apply=a,source=src,visa=visa,score=s,rank=w[0],tier=tier,posted=d,flags=note,_d=det,_k=key)
        o=out.get(key)
        if not o: out[key]=r
        else:
            a,b=(r,o) if r['rank']<o['rank'] else (o,r)
            a['_also']=list(dict.fromkeys([*a.get('_also',[]),*b.get('_also',[]),b['location']])); out[key]=a
        return 1
    counts={};boards={};pages={};unread=[]
    with cf.ThreadPoolExecutor(16) as ex:
        fs={ex.submit(page if c[6].startswith('http') else globals()[c[6].split(':',1)[0]],c[6] if c[6].startswith('http') else c[6].split(':',1)[1]):c for c in cos}
        xb={ex.submit(page,a):(n,pl) for n,a,pl in map(board_url,C.get('extra_boards',[])) if a}
        qs={ex.submit(clera,q):q for q in (C['searches'] if ON.get('clera') and not only_boards else [])}
        bs={ex.submit(globals()[b]):n for b,n in BOARDS.items() if ON.get(b)}
        te=ex.submit(techeurope) if ON.get('techeurope') else None
        for f in cf.as_completed(fs):
            c=fs[f]
            try: js=f.result()
            except Exception as e:
                err.append(f"{c[0]}: {type(e).__name__}")
                if c[6].startswith('http'): unread.append(c[0])
                continue
            if c[6].startswith('http'): pages[c[0]]=len(js)
            counts[c[0]]=sum(add(c[0],int(c[2]),c[1],(j[0],j[1] or c[4])+tuple(j[2:6]),'Career page scan') for j in js)
        for f,(n,pl) in xb.items():
            try: js=f.result()
            except Exception as e: err.append(f"{n}: {type(e).__name__}"); unread.append(n); continue
            boards[n]=len(js)
            for j in js:
                co=j[6] or f'Not named ({n})'; k=known(co); add(k[2] if k else co,k[0] if k else None,k[1] if k else '',(j[0],j[1] or pl)+tuple(j[2:]),n,j[7])
        for e in extra:
            k=known(e['company']); u=clean(e['link'])
            add(k[2] if k else e['company'],k[0] if k else None,k[1] if k else '',(e['title'],e.get('location',''),u,u,e.get('posted') or today.isoformat(),''),e.get('source') or 'LinkedIn alert',few=applicants(e.get('applicants')))
        for f,q in qs.items():
            try: js=f.result()
            except Exception as e: err.append(f"Clera {q}: {type(e).__name__}");continue
            for j in js:
                k=known(j[6]); add(k[2] if k else j[6],k[0] if k else None,k[1] if k else '',j,'Clera',j[7])
        for f,n in bs.items():
            try: js=f.result()
            except Exception as e: err.append(f"{n}: {type(e).__name__}");continue
            boards[n]=len(js)
            for j in js:
                k=known(j[6]); add(k[2] if k else j[6],k[0] if k else None,k[1] if k else '',j,n,j[7])
        try: tl=te.result() if te else []
        except Exception as e: err.append(f"TechEurope: {type(e).__name__}");tl=[]
        for j in tl:
            k=known(j[6]); add(k[2] if k else j[6],k[0] if k else None,k[1] if k else '',j,'TechEurope')
    rows=sorted(out.values(),key=lambda r:(['High','Medium','Low'].index(r['score']),r['rank']>FAR,not re.search(rx(C.get('show_first',[])),r['title'],re.I),r['tier'] or 5,r['rank'],-int((r['posted'] or '2000-01-01').replace('-',''))))
    bd=[r for r in rows if r['source'] in BOARDS.values()]; xs=[r for r in rows if r['source'] not in('Career page scan','Clera',*BOARDS.values())]; rows=[r for r in rows if r not in xs and r not in bd]; found=len(rows)+len(xs)+len(bd)
    # no single company may fill the day
    pick=[];n={}
    for r in rows:
        if n.get(r['company'],0)<C['max_per_company'] and len(pick)<mx: pick.append(r); n[r['company']]=n.get(r['company'],0)+1
    pb=[]; bd=sorted(map(details,bd),key=lambda r:any(f.startswith(('language:','posting not in')) for f in r['flags']))  # roles needing another language go last
    for r in bd:
        if n.get(r['company'],0)<C['max_per_company'] and len(pb)<C['max_from_boards']: pb.append(r); n[r['company']]=n.get(r['company'],0)+1
    with cf.ThreadPoolExecutor(12) as ex: pick=list(ex.map(details,xs+pick))+pb
    for r in pick:
        al=[x for x in r.pop('_also',[]) if x!=r['location']]
        if al: r['flags'].append('also in: '+' / '.join(al)[:120])
        if r['tier'] is None: r['flags'].append('company not in Target Companies')
    last=[[r['link'],r.pop('_k')] for r in pick]
    if not files and not sheet: json.dump(last,open(P('last-scan.json'),'w'))
    # same column order as the New Leads tab, without the Sort formula
    for r in pick:
        r['row']=[today.isoformat(),'',r['company'],r['title'],r['location'],r['apply'],r['source'],r['visa'],r['score'],'New','. '.join((['Posted '+r['posted']] if r['posted'] and r['source']!='LinkedIn alert' else [])+r['flags'])]
    pick=[{'row':r['row'],'tier':r['tier'],'location_rank':r['rank']} for r in pick]
    return dict(date=today.isoformat(),tracker_rows_read=had,careers_pages_read=pages,not_read_search_by_hand=unread,feeds_read=len(counts),feed_errors=err,roles=pick,waiting_for_later_days=found-len(pick),older_high_roles_left_out=len(late),older_high_examples=sorted(late.values())[:8],job_board_roles_read=boards,companies_with_matches=sorted(k for k,v in counts.items() if v),feed_companies_checked=sorted(counts),techeurope_jobs_read=len(tl))
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if not T['high']: sys.exit('Not set up yet: config.json has no job titles in it.')
    if '--commit' in sys.argv:
        s=set(load('seen.json',[])); l=load('last-scan.json',[]); s.update(x for p in l for x in p); json.dump(sorted(s),open(P('seen.json'),'w'),indent=0); print(len(l),'roles remembered')
    else:
        mx=int(sys.argv[sys.argv.index('--max')+1]) if '--max' in sys.argv else C['max_per_day']
        ex=json.load(open(sys.argv[sys.argv.index('--extra')+1])) if '--extra' in sys.argv else []
        files=[sys.argv[i+1] for i,a in enumerate(sys.argv) if a=='--known']; sh=sys.argv[sys.argv.index('--sheet')+1] if '--sheet' in sys.argv else None
        print(json.dumps(scan(mx,H,ex,'--boards' in sys.argv,files,sh),ensure_ascii=False,indent=1))
