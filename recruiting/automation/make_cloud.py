#!/usr/bin/env python3
"""Makes the folder to upload for the cloud morning scan: cloud-scan/, with seven files and nothing personal in them.
Run it again after changing config.json or companies.psv, then upload the changed file."""
import json,os,re,shutil,sys
A=os.path.dirname(os.path.abspath(__file__)); P=lambda *n:os.path.join(A,*n); OUT=P('cloud-scan')
read=lambda p:open(p,encoding='utf-8-sig').read()
if not json.loads(read(P('config.json')))['titles']['high']: sys.exit('Not set up yet: config.json has no job titles in it.')
os.makedirs(OUT,exist_ok=True)
for n in ('scan.py','config.json','companies.psv','seen.json','todos.py','tabs.json'): shutil.copyfile(P(n),os.path.join(OUT,n))
shutil.copyfile(P('cloud-instructions.md'),os.path.join(OUT,'CLAUDE.md'))
NAMES=['CLAUDE.md','companies.psv','config.json','scan.py','seen.json','tabs.json','todos.py']; bad=[]
me=json.loads(read(P('contact.json'))); setup=read(P('my-setup.md'))
private=[x for x in [me['name_on_resume'],*me['contact_line']] if len(x)>5 and x not in ('City, Country','linkedin.com/in/you')]
private=[x for x in private if '@' in x or 'linkedin' in x or re.search(r'\d{6}',re.sub(r'\D','',x)) or x==me['name_on_resume']]   # a city alone is a job preference
private+=re.findall(r'[\w.+-]+@[\w-]+\.[\w.]+',setup)+re.findall(r'/d/([\w-]{25,})',setup)
for n in NAMES:
    t=read(os.path.join(OUT,n)); low=t.lower()
    bad+=[f'{n} contains "{x}"' for x in dict.fromkeys(private) if x.lower() in low]
    if n not in('scan.py','todos.py'): bad+=[f'{n} contains an email address: {x}' for x in set(re.findall(r'[\w.+-]+@[\w-]+\.\w+',t))]
extra=[x for x in os.listdir(OUT) if x not in NAMES and not x.startswith(('.','__'))]
if extra: bad.append('other files are in cloud-scan/: '+', '.join(extra))
if bad: print('DO NOT UPLOAD YET:\n- '+'\n- '.join(bad)); sys.exit(1)
print('Ready to upload, nothing personal found. Seven files in '+OUT+':\n'+'\n'.join('- '+n for n in NAMES))
