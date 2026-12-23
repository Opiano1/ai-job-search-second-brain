#!/usr/bin/env python3
"""Find how scan.py can read each company's jobs.
  find_feeds.py "Company One" "Company Two=theirboardname" "Company Three=https://their.careers/page" https://jobs.example.com
Give a company name, a name with its job board name, a name with its careers page address, or just the address.
Prints name | feed for companies.psv | number of jobs | two sample titles and places. A short name can belong to a different
company, so check the samples before adding a line to companies.psv. Sends only the company name or the address you gave."""
import json,re,sys,html,urllib.request,urllib.parse,concurrent.futures as cf
UA={'User-Agent':'Mozilla/5.0','Accept':'application/json, text/html;q=0.9, */*;q=0.8'}
def fetch(u,data=None):
    h=dict(UA,**({'Content-Type':'application/json'} if data is not None else {}))
    return urllib.request.urlopen(urllib.request.Request(u,data=None if data is None else json.dumps(data).encode(),headers=h),timeout=15).read().decode('utf-8','replace')
get=lambda u:json.loads(fetch(u))
F={'greenhouse':('https://boards-api.greenhouse.io/v1/boards/{}/jobs',lambda d:[(j['title'],j['location']['name']) for j in d['jobs']]),
 'ashby':('https://api.ashbyhq.com/posting-api/job-board/{}',lambda d:[(j['title'],j.get('location') or '') for j in d['jobs']]),
 'lever':('https://api.lever.co/v0/postings/{}?mode=json',lambda d:[(j['text'],j['categories'].get('location') or '') for j in d]),
 'smartrecruiters':('https://api.smartrecruiters.com/v1/companies/{}/postings?limit=100',lambda d:[(j['name'],(j.get('location') or {}).get('city') or '') for j in d['content']]),
 'workable':('https://apply.workable.com/api/v1/widget/accounts/{}',lambda d:[(j['title'],j.get('city') or '') for j in d['jobs']]),
 'recruitee':('https://{}.recruitee.com/api/offers/',lambda d:[(j['title'],j.get('location') or '') for j in d['offers']])}
# where each job system shows up in a link or a careers page
HOSTS=[('greenhouse',r'(?:boards|job-boards)(?:\.eu)?\.greenhouse\.io/(?:embed/job_board\?for=)?([\w-]+)'),('ashby',r'jobs\.ashbyhq\.com/([\w.-]+)'),
 ('lever',r'jobs\.(?:eu\.)?lever\.co/([\w-]+)'),('smartrecruiters',r'(?:jobs|careers)\.smartrecruiters\.com/([\w-]+)'),
 ('workable',r'apply\.workable\.com/([\w-]+)'),('recruitee',r'([\w-]+)\.recruitee\.com')]
WD=r'https?://[\w-]+\.wd\d+\.myworkdayjobs\.com/(?:[a-z]{2}-[A-Z]{2}/)?[\w-]+'
def names(c):
    w=re.sub(r"[^A-Za-z0-9 ]",'',c).split(); return list(dict.fromkeys([''.join(w).lower(),'-'.join(w).lower(),''.join(w)]+([w[0].lower()] if len(w)>1 and len(w[0])>4 else [])))
def try_feed(k,n):
    u,f=F[k]
    try: js=f(get(u.format(n)))
    except Exception: return None
    return (len(js),f'{k}:{n}',js[:2]) if js else None
def workday(u):
    p=urllib.parse.urlparse(u); host=p.netloc; site=[x for x in p.path.split('/') if x and not re.fullmatch(r'[a-z]{2}-[A-Z]{2}',x)][0]
    d=json.loads(fetch(f"https://{host}/wday/cxs/{host.split('.')[0]}/{site}/jobs",{"appliedFacets":{},"limit":20,"offset":0,"searchText":""}))
    return (d.get('total',0),f'workday:https://{host}/{site}',[(j['title'],j.get('locationsText','')) for j in d.get('jobPostings',[])[:2]])
def from_address(u):
    """a link to a careers page or job system: find the system behind it, or read the page as it is"""
    if not u.startswith('http'): u='https://'+u
    for s in (u,):
        if re.search(WD,s): return workday(re.search(WD,s)[0])
        for k,r in HOSTS:
            m=re.search(r,s)
            if m and m[1] not in ('www','jobs','api'): return try_feed(k,m[1])
    try: page=fetch(u)
    except Exception as e: return (0,'not readable: '+type(e).__name__,[])
    rss=bool(re.match(r'\s*(<\?xml[^>]*>\s*)?<(rss|feed)\b',page)); ld=page.count('JobPosting')
    if not rss:   # a company's own page that hands over to one job system. A page linking to many (a job board) is read as it is
        found={(k,m) for k,r in HOSTS for m in re.findall(r,page) if m not in ('www','jobs','api')}|{('workday',m) for m in set(re.findall(WD,page))}
        if len(found)==1:
            k,m=found.pop(); got=workday(m) if k=='workday' else try_feed(k,m)
            if got: return got
    titles=[html.unescape(re.sub(r'<[^>]+>','',t)).strip() for t in re.findall(r'<title>(.*?)</title>',page,re.S)[1:3]] if rss else []
    how='an RSS feed' if rss else 'job listings for search engines' if ld else 'links only: the scan keeps those whose text matches your job titles'
    return (len(re.findall(r'<item\b|<entry\b',page)) if rss else ld,u,[(t,'') for t in titles]+[(how,'')])
def look(c):
    n,_,a=c.partition('=')
    if re.match(r'https?://|[\w-]+\.[\w.-]+/',n): return n,[x for x in [from_address(n)] if x]
    if a.startswith('http') or re.match(r'[\w-]+\.[\w.-]+/',a): return n,[x for x in [from_address(a)] if x]
    o=[]
    for k in F:
        for b in ([a] if a else names(n)):
            got=try_feed(k,b)
            if got: o.append(got); break
    return n,sorted(o,reverse=True)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    with cf.ThreadPoolExecutor(12) as ex:
        for c,o in ex.map(look,sys.argv[1:]):
            if not o: print(f'{c} | no feed found: give its careers page address, as "{c}=https://..."')
            for n,s,j in o: print(f'{c} | {s} | {n} jobs | '+'; '.join(f'{t} ({l})' if l else t for t,l in j))
