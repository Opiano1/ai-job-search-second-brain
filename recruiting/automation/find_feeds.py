#!/usr/bin/env python3
"""Find which companies have a public job feed that scan.py can read.
  find_feeds.py "Company One" "Company Two=theirboardname" ...
Prints name | feed | number of jobs | two sample titles and places. A short name can belong to a different company,
so check the samples before adding a line to companies.psv. Sends only the company name to the job board."""
import json,re,sys,urllib.request,concurrent.futures as cf
def get(u): return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=12).read())
F={'greenhouse':('https://boards-api.greenhouse.io/v1/boards/{}/jobs',lambda d:[(j['title'],j['location']['name']) for j in d['jobs']]),
 'ashby':('https://api.ashbyhq.com/posting-api/job-board/{}',lambda d:[(j['title'],j.get('location') or '') for j in d['jobs']]),
 'lever':('https://api.lever.co/v0/postings/{}?mode=json',lambda d:[(j['text'],j['categories'].get('location') or '') for j in d]),
 'smartrecruiters':('https://api.smartrecruiters.com/v1/companies/{}/postings?limit=100',lambda d:[(j['name'],(j.get('location') or {}).get('city') or '') for j in d['content']])}
def names(c):
    if '=' in c: return [c.split('=')[1]]
    w=re.sub(r"[^A-Za-z0-9 ]",'',c).split(); return list(dict.fromkeys([''.join(w).lower(),'-'.join(w).lower(),''.join(w)]+([w[0].lower()] if len(w)>1 and len(w[0])>4 else [])))
def look(c):
    o=[]
    for k,(u,f) in F.items():
        for n in names(c):
            try: js=f(get(u.format(n)))
            except Exception: continue
            if js: o.append((len(js),f'{k}:{n}',js[:2])); break
    return c.split('=')[0],sorted(o,reverse=True)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    with cf.ThreadPoolExecutor(12) as ex:
        for c,o in ex.map(look,sys.argv[1:]):
            if not o: print(f'{c} | no feed found, use its careers page address')
            for n,s,j in o: print(f'{c} | {s} | {n} jobs | '+'; '.join(f'{t} ({l})' for t,l in j))
