from pathlib import Path
import base64,gzip,json,re,subprocess,sys,tempfile,collections
R=Path(__file__).resolve().parents[1]
base=Path(sys.argv[1]) if len(sys.argv)>1 else R/'src/WortWald_English_69.html'
def read(p):
 s=p.read_text();m=re.search(r'const payload="([^"]+)"',s)
 return gzip.decompress(base64.b64decode(m[1])).decode() if m else s
def data(s):
 a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);return e,s[:a]+s[a+n:]
a,old=data(read(base));b,new=data(read(R/'docs/index.html'));results={}
def ck(k,v):results[k]=bool(v);print(k,bool(v),flush=True);assert v,k
ck('raw equals packaged payload',read(R/'docs/index.html')==(R/'src/WortWald_English_70.html').read_text())
ck('all other educational data identical',a.keys()==b.keys() and all(a[k]==b[k] for k in a if k not in ('ww46','lexicon')))
ck('all curriculum example pairs remain complete',sum(len(c['words']) for c in b['chapters'])==23960 and all(w.get('example') and w.get('exampleEs') for c in b['chapters'] for w in c['words']))
mutable={'example','exampleEs','ww70Example','ww70PreviousExampleEn','ww70PreviousExampleEs','ww70PreviousArchive','ww48Example'}
ck('dictionary identity and old bilingual pairs preserved',len(a['lexicon'])==len(b['lexicon'])==18271 and all(({k:v for k,v in x.items() if k not in mutable}=={k:v for k,v in y.items() if k not in mutable} and (not (x.get('example') and x.get('exampleEs')) or x==y)) for x,y in zip(a['lexicon'],b['lexicon'])))
ck('dictionary coverage complete',all(x.get('example') and x.get('exampleEs') for x in b['lexicon']))
oldp=a['ww46']['passages'];newp=b['ww46']['passages'];ck('old literary metadata, question order, indices and access keys preserved',all({k:v for k,v in x.items() if k!='questions'}=={k:v for k,v in y.items() if k!='questions'} and x['questions']==y['questions'][:len(x['questions'])] for x,y in zip(oldp,newp)))
ck('literary count and unique IDs',len(newp)==294 and len({x['id'] for x in newp})==294 and sum(len(x['questions']) for x in newp)==956)
ck('new literary questions and source references',sum(q.get('ww70PracticeOnly',False) for x in newp for q in x['questions'])==208 and all(x['sourceFile'] and x['sourceSha256'] and x['sourcePage'] and x['ww70PracticeOnly'] for x in newp[len(oldp):]))
ck('four distinct choices and explanation for each new question',all(len(q['choices'])==len(set(q['choices']))==4 and q['answer'] in q['choices'] and q['explain'] for x in newp for q in x['questions'] if q.get('ww70PracticeOnly')))
ck('all CSS blocks identical',re.findall(r'<style\b[^>]*>.*?</style>',old.split('const EN=',1)[0].replace('WortWald English 69','WortWald English 70'),re.S)==re.findall(r'<style\b[^>]*>.*?</style>',new.split('const EN=',1)[0],re.S))
# Reverse exactly the four declared runtime modifications, prove all other functions are byte-identical.
restored=new.replace('WortWald English 70','WortWald English 69');restored=re.sub(r'\nconst ww70LegacyLiteraryPracticeOnly=new Set\(\[[^\n]*\]\);','',restored,count=1)
restored=restored.replace('ww70PracticeOnly:!!(p.ww70PracticeOnly||x.ww70PracticeOnly||ww70LegacyLiteraryPracticeOnly.has(p.id)),','',1).replace('const q=shuffle(en46ByChapter.get(c.id).filter(x=>!x.ww70PracticeOnly));','const q=shuffle(en46ByChapter.get(c.id).slice());',1).replace("if(q?.ww70PracticeOnly)return 'optional-literary-practice';",'',1).replace((R/'src/literary70_scope.js').read_text()+'\n','',1)
ck('runtime unchanged outside explicitly scoped literary eligibility',restored==old)
for label,file in [('compact',R/'docs/index.html'),('raw',R/'src/WortWald_English_70.html')]:
 s=file.read_text();scripts=re.findall(r'<script\b[^>]*>(.*?)</script\s*>',s,re.S|re.I)
 for i,js in enumerate(scripts):
  if not js.strip():continue
  with tempfile.NamedTemporaryFile(suffix='.js',mode='w',encoding='utf-8') as f:
   f.write(js);f.flush();subprocess.run(['node','--check',f.name],check=True)
 ck('JS syntax '+label,True)
subprocess.run(['node','--check',str(R/'docs/sw.js')],check=True);ck('JS syntax worker',True)
(R/'src/validation70_structure.json').write_text(json.dumps({'passed':sum(results.values()),'total':len(results),'checks':results},indent=2))
