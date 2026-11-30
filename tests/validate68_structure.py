from pathlib import Path
import base64,gzip,json,re,subprocess,sys,tempfile
R=Path(__file__).resolve().parents[1]
base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'src/WortWald_English_67.html'
def read(p):
 s=p.read_text();m=re.search(r'const payload="([^\"]+)"',s)
 return gzip.decompress(base64.b64decode(m[1])).decode() if m else s
def data(s):
 a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);return e,s[:a]+s[a+n:]
a,old=data(read(base));b,new=data(read(R/'docs/index.html'));results={}
def ck(k,v):results[k]=bool(v);print(k,bool(v),flush=True);assert v,k
ck('raw equals packaged payload',read(R/'docs/index.html')==(R/'src/WortWald_English_68.html').read_text())
ck('engine unchanged except version title',new==old.replace('WortWald English 67','WortWald English 68'))
ck('all other educational data identical',a.keys()==b.keys() and all(a[k]==b[k] for k in a if k not in ('chapters','lexicon')))
ck('chapter identifiers order and metadata identical',len(a['chapters'])==len(b['chapters'])==326 and all({k:v for k,v in x.items() if k!='words'}=={k:v for k,v in y.items() if k!='words'} for x,y in zip(a['chapters'],b['chapters'])))
mutable={'example','exampleEs','ww68Example','ww68PreviousExampleEn','ww68PreviousExampleEs','ww68PreviousArchive','ww48Example'}
def verify(x,y):
 assert len(x)==len(y)
 for w,z in zip(x,y):
  assert {k:v for k,v in w.items() if k not in mutable}=={k:v for k,v in z.items() if k not in mutable}
  if w.get('example') and w.get('exampleEs'):assert w==z
  if w!=z:assert z.get('example') and z.get('exampleEs') and z.get('ww68Example')
 return True
ck('word order identity and existing bilingual pairs preserved',all(verify(x['words'],y['words']) for x,y in zip(a['chapters'],b['chapters'])))
ck('dictionary identity and old bilingual pairs preserved',verify(a['lexicon'],b['lexicon']))
ck('A1 and A2 complete',all(w.get('example') and w.get('exampleEs') for c in b['chapters'] if c['id'].startswith(('A1-','A2-')) for w in c['words']))
ck('all CSS blocks identical',re.findall(r'<style\b[^>]*>.*?</style>',old.split('const EN=',1)[0].replace('WortWald English 67','WortWald English 68'),re.S)==re.findall(r'<style\b[^>]*>.*?</style>',new.split('const EN=',1)[0],re.S))
for label,file in [('compact',R/'docs/index.html'),('raw',R/'src/WortWald_English_68.html')]:
 s=file.read_text();scripts=re.findall(r'<script\b[^>]*>(.*?)</script\s*>',s,re.S|re.I)
 for i,js in enumerate(scripts):
  if not js.strip():continue
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w',encoding='utf-8') as f:
   f.write(js);f.flush();subprocess.run(['node','--check',f.name],check=True)
 ck('JS syntax '+label,True)
subprocess.run(['node','--check',str(R/'docs/sw.js')],check=True);ck('JS syntax worker',True)
(R/'src/validation68_structure.json').write_text(json.dumps({'passed':sum(results.values()),'total':len(results),'checks':results},indent=2))
