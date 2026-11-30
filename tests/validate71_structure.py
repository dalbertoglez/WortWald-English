from pathlib import Path
import base64,gzip,json,re,subprocess,sys,tempfile,collections
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'src'));from technical71 import patch_html
base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'src/WortWald_English_70.html'
def read(p):
 s=p.read_text();m=re.search(r'const payload="([^"]+)"',s)
 return gzip.decompress(base64.b64decode(m[1])).decode() if m else s
def data(s):
 a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);return e,s[:a]+s[a+n:]
a,old=data(read(base));b,new=data(read(R/'docs/index.html'));results={}
def ck(k,v):results[k]=bool(v);print(k,bool(v),flush=True);assert v,k
ck('raw equals packaged payload',read(R/'docs/index.html')==(R/'src/WortWald_English_71.html').read_text())
ck('all other educational data identical',a.keys()==b.keys() and all(a[k]==b[k] for k in a if k not in ('chapters','grammar','lexicon')))
ck('chapter identifiers order and metadata unchanged',len(a['chapters'])==len(b['chapters'])==326 and all({k:v for k,v in x.items() if k!='words'}=={k:v for k,v in y.items() if k!='words'} for x,y in zip(a['chapters'],b['chapters'])))
mutable={'topics','example','exampleEs','ww48Example'}
wa=[w for c in a['chapters'] for w in c['words']];wb=[w for c in b['chapters'] for w in c['words']]
def identity(x,y):return {k:v for k,v in x.items() if k not in mutable}=={k:v for k,v in y.items() if k not in mutable}
ck('all word IDs positions and sense metadata unchanged',len(wa)==len(wb)==23960 and all(identity(x,y) for x,y in zip(wa,wb)))
ck('all 23960 bilingual pairs and 18271 dictionary pairs complete',all(x.get('example') and x.get('exampleEs') for x in wb+b['lexicon']))
ck('all chapter theme memberships present; old tags retained',all(c['theme'] in w['topics'] for c in b['chapters'] for w in c['words']) and all(set(x['topics'])<=set(y['topics']) for x,y in zip(wa,wb)))
ck('only 26 curriculum examples replaced; no example over 45 words',sum((x['example'],x['exampleEs'])!=(y['example'],y['exampleEs']) for x,y in zip(wa,wb))==26 and all(len(w['example'].split())<=45 for w in wb))
ck('dictionary identities and old tags preserved',len(a['lexicon'])==len(b['lexicon'])==18271 and all(identity(x,y) and set(x['topics'])<=set(y['topics']) for x,y in zip(a['lexicon'],b['lexicon'])))
ck('grammar card IDs, explanations and row indices unchanged',len(a['grammar'])==len(b['grammar'])==480 and all({k:v for k,v in x.items() if k!='questions'}=={k:v for k,v in y.items() if k!='questions'} and len(x['questions'])==len(y['questions']) for x,y in zip(a['grammar'],b['grammar'])))
qa=[q for g in a['grammar'] for q in g['questions']];qb=[q for g in b['grammar'] for q in g['questions']]
ck('grammar answer and distractor order unchanged; 32 prompts corrected',len(qa)==len(qb)==71631 and all(x[1:]==y[1:] for x,y in zip(qa,qb)) and sum(x[0]!=y[0] for x,y in zip(qa,qb))==32)
ck('all markup CSS unchanged and code equals declared patch',new==patch_html(old).replace('WortWald English 70','WortWald English 71'))
for label,file in [('compact',R/'docs/index.html'),('raw',R/'src/WortWald_English_71.html')]:
 s=file.read_text();scripts=re.findall(r'<script\b[^>]*>(.*?)</script\s*>',s,re.S|re.I)
 for i,js in enumerate(scripts):
  if not js.strip():continue
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w',encoding='utf-8') as f:
   f.write(js);f.flush();subprocess.run(['node','--check',f.name],check=True)
 ck('JS syntax '+label,True)
subprocess.run(['node','--check',str(R/'docs/sw.js')],check=True);ck('JS syntax worker',True)
(R/'src/validation71_structure.json').write_text(json.dumps({'passed':sum(results.values()),'total':len(results),'checks':results},indent=2))
