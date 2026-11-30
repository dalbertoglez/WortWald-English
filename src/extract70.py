"""Recreate original PDF excerpts from the supplied source files. Requires PyMuPDF.
Only extract selected prose, never include the PDFs, covers or modern editorial text in the release.
"""
from pathlib import Path
import fitz, re, hashlib, json, sys, unicodedata
r=Path(__file__).resolve().parent
files={'christmas':'A Christmas Carol.pdf','expectations':'Great Expectations.pdf','gulliver':"Gulliver's Travels.pdf",'littlewomen':'Little Women.pdf','oliver':'Oliver Twist.pdf','pride':'Pride and Prejudice.pdf','crusoe':'Robinson Crusoe.pdf','gatsby':'The Great Gasby.pdf','hound':'The Hound of Barkervilles.pdf','jungle':'The jungle book.pdf','treasure':'Treasure Island.pdf','wuthering':'Wuthering Heights.pdf'}
folder=Path(sys.argv[1])
normalize=lambda t:' '.join(t.replace('\u00ad','').split())
canon=lambda t:''.join(c.casefold() for c in unicodedata.normalize('NFKC',t) if c.isalnum())
# PDF text layout in several books uses spaces at original line-wrap points.
fixes={'littlewomen':{'amaze ment':'amazement'},'treasure':{'cabin- boy':'cabin-boy'},'wuthering':{'un der':'under','ceil ing':'ceiling','Cath erine':'Catherine','incomprehen sible':'incomprehensible','morn ing':'morning','persuad ed':'persuaded','de ceived':'deceived'}}
result=[]
for line in (r/'literary70_new.tsv').read_text().splitlines():
 if not line.startswith('# '):continue
 book,page,level,a,b=line[2:].split('|');page=int(page);f=folder/files[book]
 with fitz.open(f) as doc:raw=doc[page-1].get_text()
 t=normalize(re.sub(r'-\s*\n\s*(?=[a-z])','',raw.replace('\u00ad','')))
 ind=[i for i,c in enumerate(t) if c.isalnum()];ct=''.join(t[i].casefold() for i in ind);ia=ct.find(canon(a));ib=ct.find(canon(b),ia) if ia>=0 else -1
 assert ia>=0 and ib>=0,(book,page,a,b)
 start=ind[ia];end=ind[ib+len(canon(b))-1]+1
 if a[0] in '‘“"' and start>0 and t[start-1] in '‘“"':start-=1
 while end<len(t) and t[end] in '.,;:?!’”"':end+=1
 excerpt=t[start:end];corrections=[]
 for old,new in fixes.get(book,{}).items():
  if old in excerpt:excerpt=excerpt.replace(old,new);corrections.append([old,new])
 assert canon(excerpt) in canon(raw),(book,page)
 result.append({'id':f'v70-{book}-{page:03d}','book':book,'level':level,'section':f'PDF aportado · p. {page}','text':excerpt,'sourceFile':files[book],'sourcePage':page,'sourceSha256':hashlib.sha256(f.read_bytes()).hexdigest(),'editorialCorrections':corrections,'spoilerReview':'Selected excerpt; original historical language retained; PDF edition rights not cleared.'})
(r/'literary70_excerpts.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print('verified passages',len(result))
