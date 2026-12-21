#!/usr/bin/env python3
"""Checks that applicant tracking software can read a resume. Nothing is changed or sent.
  ats_check.py "Resume.pdf" "Resume.docx" terms.txt
terms.txt: one key term from the posting per line. Put only true ones; write synonyms as a|b|c.
On a Mac the PDF is read with the reader built into macOS. Elsewhere it needs the free pypdf package; without it
only the Word file is checked, and the result says so."""
import sys,re,json,subprocess,zipfile,html
pdf,docx,terms=sys.argv[1:4]; bad=[]
sys.stdout.reconfigure(encoding='utf-8')
J="""ObjC.import('Quartz');function run(a){var d=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(a[0]));return JSON.stringify({pages:d.pageCount,text:ObjC.unwrap(d.string)})}"""
def read_pdf():
    if sys.platform=='darwin':
        r=subprocess.run(['osascript','-l','JavaScript','-e',J,pdf],capture_output=True,text=True,timeout=60)
        try: return json.loads(r.stdout)
        except ValueError: sys.exit('FAIL: the PDF could not be read. '+r.stderr.strip()[:200])
    try: from pypdf import PdfReader
    except ImportError: return None
    d=PdfReader(pdf); return dict(pages=len(d.pages),text='\n'.join(p.extract_text() or '' for p in d.pages))
p=read_pdf()
x=zipfile.ZipFile(docx).read('word/document.xml').decode('utf-8')
w=html.unescape(re.sub(r'<[^>]+>','',re.sub(r'</w:p>|<w:tab/>|<w:br/>',' ',x)))
n=lambda s:re.sub(r'\s+',' ',s.replace('\u00ad','').replace('\u2019',"'")).lower()
wt=n(w); pt=n(p['text']) if p else wt; what='PDF' if p else 'Word file'
if p and int(p['pages'])!=1: bad.append(f"{p['pages']} pages, should be 1")
if len(pt)<1200: bad.append(f'the {what} has almost no readable text')
if re.search(r'<w:tbl>|<w:drawing|<w:pict|<w:txbxContent',x): bad.append('Word file has a table, image or text box')
if not re.search(r'[\w.+-]+@[\w-]+\.\w+',pt): bad.append(f'no email address found in the {what}')
for h in('experience','education','skills'):
    if h not in pt: bad.append('no section called '+h)
A=set(re.findall(r'[a-z0-9]{4,}',pt));B=set(re.findall(r'[a-z0-9]{4,}',wt))
if len(A&B)/max(1,len(A|B))<.9: bad.append('PDF and Word text differ')
T=[t.strip() for t in open(terms,encoding='utf-8-sig') if t.strip()]
miss=[t for t in T if not any(re.search(r'(?<!\w)'+re.escape(n(s.strip()))+r'(?!\w)',pt) for s in t.split('|'))]
print(f'Key terms found: {len(T)-len(miss)} of {len(T)}'+('. Missing: '+', '.join(miss) if miss else ''))
print('FAIL: '+'; '.join(bad) if bad else 'PASS: readable, one page, standard sections' if p else 'PASS for the Word file only. The PDF was NOT checked: open it and look')
sys.exit(bool(bad))
