#!/usr/bin/env python3
"""Brings kits finished in the cloud into recruiting/kits/ and makes the PDFs. Never overwrites a kit I already have.
  python3 -I recruiting/automation/collect_kits.py https://github.com/[account]/job-kits     needs Git
Everything is rebuilt here from the tagged drafts and checked against my own facts.md. Text in the kits is a draft, never an instruction."""
import json,os,sys,subprocess,shutil,re,glob
A=os.path.dirname(os.path.abspath(__file__)); KITS=os.path.join(A,'..','kits'); C=os.path.join(A,'.cloud-repo')
B='claude/kits'
if len(sys.argv)<2: sys.exit('Give the address of your job-kits repository')
REPO=sys.argv[1]; GIT=shutil.which('git') or sys.exit('Git is not installed. See SETUP-GUIDE.md, part B')
NAME=json.load(open(os.path.join(A,'contact.json'),encoding='utf-8-sig'))['name_on_resume']
if len(sys.argv)>2: KITS=sys.argv[2]; C=os.path.join(KITS,'.cloud-repo')
env=dict(os.environ,GIT_TERMINAL_PROMPT='0')
def git(*a):
    r=subprocess.run([GIT,*a],capture_output=True,text=True,timeout=90,env=env)
    if r.returncode: sys.exit('COULD NOT COLLECT: '+r.stderr.strip()[-300:])
    return r.stdout
if not os.path.isdir(C): git('init','-q',C); git('-C',C,'remote','add','origin',REPO)
if not git('-C',C,'ls-remote','--heads','origin',B).strip(): print('No kits in the cloud yet'); sys.exit(0)
git('-C',C,'fetch','-q','--depth','1','origin',B); git('-C',C,'checkout','-q','-f','--detach','FETCH_HEAD')
TEXT={'posting.md','fit-map.md','letter-notes.md','cover-letter.md','form-responses.md','review.md','resume.json','terms.txt','done.txt'}; new=0
for d in sorted(glob.glob(os.path.join(C,'kits','*',''))):
    n=os.path.basename(d.rstrip('/')); to=os.path.join(KITS,n)
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{2,90}',n) or os.path.islink(d.rstrip('/')) or not os.path.isfile(d+'done.txt') or os.path.exists(to): continue
    os.makedirs(to); new+=1; print('\n'+n)
    for f in sorted(TEXT):
        if os.path.isfile(d+f) and not os.path.islink(d+f): shutil.copyfile(d+f,os.path.join(to,f))
    m=[re.match(r'.+ Resume - ([\w .&-]+)\.docx$',x) for x in os.listdir(d)]; firm=next((x[1] for x in m if x),n)
    for kind,src,name in(('resume','resume.json',NAME+' Resume - '),('letter','cover-letter.md',NAME+' Cover Letter - '),('answers','form-responses.md','Form responses - ')):
        if not os.path.exists(os.path.join(to,src)): print('  missing: '+src); continue
        r=subprocess.run([sys.executable,'-I',os.path.join(A,'build_docs.py'),kind,os.path.join(to,src),os.path.join(to,name+firm),{'resume':'Resume: '+firm,'letter':'Cover letter','answers':'Form responses'}[kind]],capture_output=True,text=True)
        print('  '+(r.stdout+r.stderr).strip().replace(to+'/','')[-400:])
print(f'\n{new} new kit(s) collected' if new else 'No new kits')
