#!/usr/bin/env python3
"""Turn drafts into a PDF to send and a Word file to edit. Needs Python 3 and Chrome or Edge, nothing to install.
Name and contact line come from contact.json.
  build_docs.py resume  resume.json       "OUT/[Name] Resume - Firm"       "Resume: Firm, Role, City"
  build_docs.py letter  cover-letter.md   "OUT/[Name] Cover Letter - Firm"  "Cover letter"
  build_docs.py answers form-responses.md "OUT/Form responses - Firm"              "Form responses"
resume.json has the same shape as base-resume.json. Every B and T line in it needs a fact tag such as [F18].
Tags are checked against me/facts.md, then removed from the PDF and Word files. Also writes resume.md, with tags."""
import re,html,sys,json,os,subprocess,tempfile,zipfile,shutil,pathlib
import io
def open(p,m='r'): return io.open(p,m,encoding=None if 'b' in m else 'utf-8')   # same on Mac, Windows and Linux
A=os.path.dirname(os.path.abspath(__file__)); FACTS=os.path.join(A,'..','..','me','facts.md')
ME=json.load(open(os.path.join(A,'contact.json')))
US=ME.get('paper','A4').lower()=='letter'
def browser():
    pf=[os.environ.get(k,'') for k in('PROGRAMFILES','PROGRAMFILES(X86)','LOCALAPPDATA')]
    for c in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',*[os.path.join(p,x) for p in pf if p for x in(r'Google\Chrome\Application\chrome.exe',r'Microsoft\Edge\Application\msedge.exe')],*[shutil.which(x) or '' for x in('google-chrome','chromium','chromium-browser','microsoft-edge')]]:
        if c and os.path.exists(c): return c
    sys.exit('NO PDF MADE: install Google Chrome or Microsoft Edge, then run this again.')
def check(R,need):
    f={m[1]:m[0] for m in re.finditer(r'^(?:- )?(F\d+)\..*$',open(FACTS).read(),re.M)}; bad=[]
    for x in R:
        t=' '.join(x[1:]); tags=re.findall(r'\[(F\d+)\]',t)
        if need and x[0] in 'BT' and not tags: bad.append('no fact tag: '+t[:80])
        for g in tags:
            if g not in f: bad.append(g+' is not in facts.md')
            elif 'WITHDRAWN' in f[g]: bad.append(g+' is withdrawn')
        if '[?' in t: bad.append('open question left: '+t[:80])
        if '\u2014' in t or '\u2013' in t: bad.append('long dash: '+t[:80])
    return bad
def build(R,out,title,letter=False,md=None):
    C='  |  '.join(ME['contact_line']); NAME=ME['name_on_resume']; CH=browser()
    clean=lambda s:re.sub(r' ?\[F\d+\]','',s)
    h=lambda s:re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(clean(s),quote=False)).replace('  |  ',' &nbsp;|&nbsp; ')
    H=["<!doctype html><html lang=en><meta charset=utf-8><title>"+html.escape(NAME)+" Resume</title><style>@page{size:"+('letter' if US else 'A4')+";margin:9mm 12.5mm}body{font:8.1pt/1.24 Verdana;margin:0;color:#000}h1{font-size:14pt;text-align:center;margin:0}.c{text-align:center}h2{font-size:9.6pt;text-align:center;text-transform:uppercase;margin:5px 0 1px;border-bottom:.6px solid #000}.r{display:flex;justify-content:space-between;font-weight:bold}.o{margin-top:3px}.n{font-style:italic}p{margin:1px 0}ul{margin:0;padding-left:15px}li{margin:0}</style>",'<h1>'+html.escape(NAME)+'</h1>','<p class=c>'+h(C)+'</p>']
    M=['# '+title+'\n\nTagged version. The PDF beside it is the same text without tags.\n\n**'+NAME+'**\n\n'+C]
    inl=False
    for x in R:
        k=x[0]
        if k!='B' and inl: H.append('</ul>'); inl=False
        if k=='H': H.append(f'<h2>{h(x[1])}</h2>'); M.append('\n## '+x[1]+'\n')
        elif k=='T': H.append(f'<p>{h(x[1])}</p>'); M.append(x[1]+'\n')
        elif k=='O':
            H.append(f'<div class="r o"><span>{h(x[1])}</span><span>{h(x[2])}</span></div>'+(f'<div class=n>{h(x[3])}</div>' if x[3] else '')); M.append(f'\n**{x[1]}**, {x[2]}'+(f'. {x[3]}' if x[3] else '')+'\n')
        elif k=='R': H.append(f'<div class=r><span>{h(x[1])}</span><span>{h(x[2])}</span></div>'); M.append(f'\n**{x[1]}**, {x[2]}\n')
        else:
            if not inl: H.append('<ul>'); inl=True
            H.append(f'<li>{h(x[1])}</li>'.replace('self-service','<span style="white-space:nowrap">self-service</span>')); M.append('- '+x[1])
    if inl:H.append('</ul>')

    # ---- Word version, same content
    X=lambda t:html.escape(t,quote=False)
    def runs(t,b=False,i=False,z=16):
        o=[]
        for n,seg in enumerate(re.split(r'\*\*(.+?)\*\*',clean(t))):
            if seg: o.append('<w:r><w:rPr><w:rFonts w:ascii="Verdana" w:hAnsi="Verdana" w:cs="Verdana"/>'+('<w:b/>' if b or n%2 else '')+('<w:i/>' if i else '')+f'<w:sz w:val="{z}"/></w:rPr><w:t xml:space="preserve">{X(seg)}</w:t></w:r>')
        return ''.join(o)
    def par(inner,ppr=''): return f'<w:p><w:pPr>{ppr}</w:pPr>{inner}</w:p>'
    TAB='<w:tabs><w:tab w:val="right" w:pos="10488"/></w:tabs>'
    def row(l,rt,keep='',before=0): return par(runs(l,b=True)+'<w:r><w:rPr><w:rFonts w:ascii="Verdana" w:hAnsi="Verdana" w:cs="Verdana"/><w:b/><w:sz w:val="16"/></w:rPr><w:tab/>'+f'<w:t>{X(clean(rt))}</w:t></w:r>','<w:keepNext/>'+TAB+f'<w:spacing w:before="{before}" w:after="0"/>')
    W=[par('<w:r><w:rPr><w:rFonts w:ascii="Verdana" w:hAnsi="Verdana" w:cs="Verdana"/><w:b/><w:sz w:val="28"/></w:rPr><w:t>'+html.escape(NAME)+'</w:t></w:r>','<w:jc w:val="center"/>'),par(runs(C),'<w:jc w:val="center"/>')]
    for x in R:
        k=x[0]
        if k=='H': W.append(par(runs(x[1],b=True,z=19),'<w:pStyle w:val="Heading1"/>'))
        elif k=='T': W.append(par(runs(x[1])))
        elif k=='O':
            W.append(row(x[1],x[2],before=50))
            if x[3]: W.append(par(runs(x[3],i=True),'<w:keepNext/>'))
        elif k=='R': W.append(row(x[1],x[2]))
        else: W.append(par(runs(x[1]),'<w:pStyle w:val="ListBullet"/>'))
    NS='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    HD='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    F={'[Content_Types].xml':HD+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/></Types>',
    '_rels/.rels':HD+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
    'word/_rels/document.xml.rels':HD+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/></Relationships>',
    'word/styles.xml':HD+f'<w:styles {NS}><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Verdana" w:hAnsi="Verdana" w:cs="Verdana" w:eastAsia="Verdana"/><w:sz w:val="16"/><w:szCs w:val="16"/><w:lang w:val="en-GB"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/></w:pBdr><w:spacing w:before="80" w:after="20"/><w:jc w:val="center"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:caps/><w:sz w:val="19"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="ListBullet"><w:name w:val="List Bullet"/><w:basedOn w:val="Normal"/><w:qFormat/><w:pPr><w:numPr><w:numId w:val="1"/></w:numPr></w:pPr></w:style></w:styles>',
    'word/numbering.xml':HD+f'<w:numbering {NS}><w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/><w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:pStyle w:val="ListBullet"/><w:lvlText w:val="\u2022"/><w:lvlJc w:val="left"/><w:pPr><w:ind w:left="284" w:hanging="227"/></w:pPr></w:lvl></w:abstractNum><w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num></w:numbering>',
    'word/document.xml':HD+f'<w:document {NS}><w:body>'+''.join(W)+'<w:sectPr><w:pgSz w:w="'+('12240" w:h="15840' if US else '11906" w:h="16838')+'"/><w:pgMar w:top="510" w:right="709" w:bottom="454" w:left="709" w:header="0" w:footer="0" w:gutter="0"/></w:sectPr></w:body></w:document>'}
    with zipfile.ZipFile(out+'.docx','w',zipfile.ZIP_DEFLATED) as z:
        for n,t in F.items(): z.writestr(n,t.replace('<w:sz w:val="16"/>','<w:sz w:val="20"/>').replace('<w:spacing w:before="0" w:after="0" w:line="240"','<w:spacing w:before="0" w:after="140" w:line="288"') if letter else t)
    page='\n'.join(H)
    if letter: page=page.replace('font:8.1pt/1.24','font:10pt/1.45').replace('</style>','.c{font-size:8.4pt}p{margin:0 0 9px}li{margin-bottom:4px}h2{text-align:left;margin:12px 0 5px}</style>')
    open(out+'.html','w').write(page)
    if md: open(md,'w').write('\n'.join(M)+'\n')
    assert '—' not in '\n'.join(M) and '–' not in '\n'.join(M)
    with tempfile.TemporaryDirectory() as p:
        subprocess.run([CH,'--headless=new','--disable-gpu','--no-first-run','--user-data-dir='+p,'--no-pdf-header-footer','--print-to-pdf='+os.path.abspath(out)+'.pdf',pathlib.Path(out+'.html').resolve().as_uri()],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,timeout=60)
    os.remove(out+'.html')
    return len(re.findall(rb'/Type\s*/Page\b',open(out+'.pdf','rb').read()))
def from_md(p):
    R=[]
    for l in open(p).read().split('\n'):
        l=l.strip()
        if not l or l.startswith('# '): continue
        R.append(['H',l[3:]] if l.startswith('## ') else ['B',l[2:]] if l.startswith('- ') else ['T',l])
    return R
if __name__=='__main__':
    kind,src,out,title=sys.argv[1:5]
    R=json.load(open(src)) if kind=='resume' else from_md(src)
    bad=check(R,kind=='resume')
    if kind=='answers': bad=[b for b in bad if not b.startswith('open question')]
    if kind=='letter':
        L=[l.strip() for l in open(src).read().split('\n') if l.strip()]
        if not any(l.startswith('Dear ') for l in L[:3]): bad.append('the letter must start with the date, then "Dear [Company] Hiring Team,"')
        if not any(l.startswith('Sincerely') for l in L[-3:]): bad.append('the letter must end with "Sincerely," and my name')
    if bad: print('NOT BUILT. Fix these first:\n- '+'\n- '.join(bad)); sys.exit(1)
    n=build(R,out,title,kind!='resume',os.path.join(os.path.dirname(os.path.abspath(src)),'resume.md') if kind=='resume' else None)
    print(f'{n} page(s): {out}.pdf and .docx')
    if n>1 and kind!='answers': print('TOO LONG: cut it to one page and build again'); sys.exit(2)
