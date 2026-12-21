#!/usr/bin/env python3
"""Makes the files the cloud kits job needs, in cloud-kits/, without private notes. Uploads nothing.
Run again after changing facts, voice, focus list, base resume or letter template:  python3 -I recruiting/automation/make_cloud_kits.py
What goes in: resume, phone and email as printed on it, facts, writing voice, approved simple answers. What stays here: work permits, salary,
contacts and what they said, facts with an open question, the tracker's address."""
import re,os,json,glob,sys
A=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(A,'..','..'); OUT=os.path.join(A,'cloud-kits')
rd=lambda *p: open(os.path.join(ROOT,*p),encoding='utf-8-sig').read()
def wr(n,t): open(os.path.join(OUT,n),'w',encoding='utf-8').write(t.strip()+'\n')
def swap(t,L):
    for a,b in L:
        if t.count(a)!=1: sys.exit(f'STOPPED: a script changed, so make_cloud_kits.py needs an update. Looked for: {a[:70]}')
        t=t.replace(a,b)
    return t
for need in('me/facts.md','me/profile.md','me/voice.md','recruiting/automation/base-resume.json'):
    if not os.path.exists(os.path.join(ROOT,need)): sys.exit(f'Not set up yet: {need} is missing. Finish /setup first.')
os.makedirs(OUT,exist_ok=True)
base=rd('recruiting/automation/base-resume.json'); inbase=set(re.findall(r'\[(F\d+)\]',base))
PRIV=re.compile(r'\bvisas?\b|work permit|citizen|sponsorship|authori[sz]ed to work|right to work|salary|\bpaid\b|notice period|date of birth|religio|disab|pregnan',re.I)
people=[re.sub(r'^#\s*','',next((l for l in open(p,encoding='utf-8-sig') if l.startswith('# ')),'')).strip() for p in glob.glob(os.path.join(ROOT,'people','*.md'))]
people=[p for p in people if len(p.split())>1]

# facts: one line each. Anything with an open question, or about permits and pay, stays here
body,_,checks=rd('me/facts.md').partition('## To check'); openq=set(re.findall(r'F\d+',checks))
F=['# Facts about me','','Each claim has a number. Use only these. "Base wording only" means: only as `base-resume.json` already words it.','']; left=[]
for x in re.finditer(r'^- (F\d+)\. (.*?)(?=^- F\d+\.|^#|^\s*$|\Z)',body,re.M|re.S):
    n,t=x[1],re.sub(r'\s+',' ',x[2]).strip()
    if t.startswith('WITHDRAWN'): continue
    if PRIV.search(t) or (n in openq and n not in inbase): left.append(n); continue
    t=re.sub(r'\s*\[[^\]]*\]\s*$','',t)
    if n in openq: t='Base wording only: '+' / '.join(re.sub(r' ?\[F\d+\]|\*\*','',y) for y in re.findall(r'"((?:[^"\\]|\\.)*)"',base) if f'[{n}]' in y)
    F.append(f'- {n}. {t}')
if len(F)<8: sys.exit('STOPPED: fewer than four facts found in me/facts.md. Each line must look like: - F1. The claim. [source]')
wr('facts.md','\n'.join(F))
p=rd('me/profile.md'); P=['# What I want']
for h in('Jobs','Level','Industries and companies','Places','Languages'):
    s=re.search(rf'^## {h}[^\n]*\n(.*?)(?=^## |\Z)',p,re.M|re.S)
    if s: P+=['','## '+h,'','\n'.join(l for l in s[1].strip().split('\n') if not PRIV.search(l))]
if len(P)<5: sys.exit('STOPPED: me/profile.md needs the headings "## Jobs", "## Places" and "## Languages".')
wr('profile.md','\n'.join(P))
wr('voice.md',rd('me/voice.md')); wr('base-resume.json',base); wr('contact.json',rd('recruiting/automation/contact.json'))
wr('rubric.md',rd('recruiting/rubric.md')); wr('cover-letter-template.md',rd('recruiting/cover-letter-template.md'))
wr('reviewer.md',re.sub(r'^---.*?---\s*','# Reviewer\n\n',rd('.claude/agents/reviewer.md'),flags=re.S).replace('recruiting/rubric.md','rubric.md').replace('me/facts.md','facts.md').replace('me/voice.md','voice.md').replace('`recruiting/firms/`','`firms.md`'))
f=rd('recruiting/focus.md'); sec=lambda h:(re.search(rf'^## {h}.*?\n(.*?)(?=^## |\Z)',f,re.M|re.S) or ['',''])[1]
rows=lambda t:[[c.strip().strip('*') for c in l.strip().strip('|').split('|')] for l in t.split('\n') if l.startswith('|') and '---' not in l][1:]
wr('focus.md','# Companies I work on first\n\n## Focus\n\n'+'\n'.join(f'- {r[1]} ({r[2]} wave)' for r in rows(sec('Focus')) if len(r)>2 and r[1])+'\n\n## Reserve\n\n'+'\n'.join('- '+r[0] for r in rows(sec('Reserve')) if r[0]))
A2=[r for r in rows(rd('recruiting/automation/standard-answers.md')) if len(r)>2 and r[2].lower().startswith('approved') and not PRIV.search(r[0]+' '+r[1]) and not re.search(r'phone|gender|ethnic|veteran|worked for',r[0],re.I)]
wr('answers.md','# Form answers I approved\n\nPhone is on the resume. Permits, visas, pay and past employers are saved on my computer: leave them for me.\n\n| Question | Answer |\n|---|---|\n'+'\n'.join(f'| {r[0]} | {r[1]} |' for r in A2))
W=['# What I know about some companies','','Public sources only. Check that a link still says so before using it.']
for q in sorted(glob.glob(os.path.join(ROOT,'recruiting','firms','*.md'))):
    t=open(q,encoding='utf-8-sig').read()
    L=[x for x in re.findall(r'^- .*$',t,re.M) if 'http' in x and not PRIV.search(x) and not re.search(r'conversation with|people/|referral|chat,',x,re.I) and not any(w in x for n in people for w in n.split() if len(w)>3)]
    if L: W+=['','## '+t.split('\n')[0].lstrip('# ')]+L
wr('firms.md','\n'.join(W)); wr('CLAUDE.md',rd('recruiting/automation/cloud-kits-instructions.md'))

# tools: same code, but no Chrome needed and facts.md sits beside them
b=swap(rd('recruiting/automation/build_docs.py'),[
("os.path.join(A,'..','..','me','facts.md')","os.path.join(A,'facts.md')"),
("import io\n","import io,glob\n"),
("for x in('google-chrome','chromium','chromium-browser','microsoft-edge')]]:","for x in('google-chrome','chromium','chromium-browser','microsoft-edge')],*glob.glob(os.path.expanduser('~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome')),*glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')]:"),
("    sys.exit('NO PDF MADE: install Google Chrome or Microsoft Edge, then run this again.')","    return None   # Word file only: my computer makes the PDF"),
("    with tempfile.TemporaryDirectory() as p:\n","    size=len(re.sub(r'<style.*?</style>|<[^>]+>','',page,flags=re.S))\n    if not CH: os.remove(out+'.html'); return 0,size\n    with tempfile.TemporaryDirectory() as p:\n"),
("subprocess.run([CH,","subprocess.run([CH,'--no-sandbox',"),
("    return len(re.findall(rb'/Type\\s*/Page\\b',open(out+'.pdf','rb').read()))","    return len(re.findall(rb'/Type\\s*/Page\\b',open(out+'.pdf','rb').read())),size"),
("    n=build(R,","    n,size=build(R,"),
("    print(f'{n} page(s): {out}.pdf and .docx')\n","    if not n:\n        print(f'Word file made: {out}.docx. No browser here, so no PDF: my computer makes it.')\n        lim=MAXR if kind=='resume' else 3000\n        if kind!='answers' and size>lim: print(f'TOO LONG: about {size} characters, keep it under {lim}'); sys.exit(2)\n        sys.exit(0)\n    print(f'{n} page(s): {out}.pdf and .docx')\n"),
("ME=json.load(","MAXR=MAXR_VALUE\nME=json.load("),
])
import importlib.util,tempfile
wr('build_docs.py',b.replace('MAXR_VALUE','0')); s=importlib.util.spec_from_file_location('bd',os.path.join(OUT,'build_docs.py')); bd=importlib.util.module_from_spec(s); sys.dont_write_bytecode=True; s.loader.exec_module(bd)
bd.browser=lambda:None
with tempfile.TemporaryDirectory() as d: sz=bd.build(json.loads(base),os.path.join(d,'x'),'x')[1]
wr('build_docs.py',b.replace('MAXR_VALUE',str(sz)))   # my base resume fills one page, so nothing longer
a=rd('recruiting/automation/ats_check.py')
wr('ats_check.py',swap(a,[("    try: from pypdf import PdfReader","    import os\n    if not os.path.exists(pdf): return None\n    try: from pypdf import PdfReader"),("    if sys.platform=='darwin':","    if sys.platform=='darwin' and __import__('os').path.exists(pdf):"),("The PDF was NOT checked: open it and look","The PDF was not checked")]))

for n in('todos.py','tabs.json'): wr(n,rd('recruiting/automation/'+n))

# privacy check: every file, before anything is uploaded
bad=[]; phone=[x for x in json.loads(rd('recruiting/automation/contact.json')).get('contact_line',[]) if re.search(r'\d{6}',re.sub(r'\D','',x))]
sid=re.findall(r'/d/([\w-]{25,})|\b([\w-]{40,})\b',rd('recruiting/automation/my-setup.md')); sid=[a or b for a,b in sid]
for q in sorted(glob.glob(os.path.join(OUT,'*'))):
    n=os.path.basename(q); t=open(q,encoding='utf-8').read()
    bad+=[f'{n}: the tracker address' for x in sid if x in t]+[f'{n}: a contact, {x}' for x in people if x in t]
    if n!='contact.json': bad+=[f'{n}: phone number' for x in phone if x in t]
    if n in('facts.md','profile.md','answers.md','firms.md','focus.md') : bad+=[f'{n}: permit or pay: '+y[0] for y in [PRIV.search(re.sub(r'Permits, visas, pay.*','',t))] if y]
names=sorted(x for x in os.listdir(OUT) if not x.startswith('.'))
print(len(names),'files. Facts kept here:',', '.join(left) or 'none')
print('PRIVACY PROBLEM, do not upload:\n- '+'\n- '.join(bad) if bad else 'Privacy check passed. Read facts.md and contact.json yourself before you upload:\n- '+'\n- '.join(names)); sys.exit(bool(bad))
