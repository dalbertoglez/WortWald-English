"""V67: explicitly targeted bilingual examples and exact same-sense transfer.
Usage: python src/build67.py [V66 compact or raw HTML]. Without argument rebuild V66.
"""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,unicodedata,csv,ast
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:s=Path(sys.argv[1]).read_text()
else:
 subprocess.run([sys.executable,str(r/'build66.py')],check=True);s=(r/'WortWald_English_66.html').read_text()
m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
assert 'WortWald English 66' in s
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);levels=['A1','A2','B1','B2','C1','C2'];li={v:i for i,v in enumerate(levels)}
words=[(c,w) for c in e['chapters'] for w in c['words']];lex=e['lexicon'];allwords=[w for c,w in words]+lex
# Share V66 lexical utilities without executing its build.
old=ast.parse((r/'build66.py').read_text());allowed={'toks','contains','plurals','irreg_en','verb_en','en_forms','es_irregular','noun_es','verb_es','es_forms','bad','valid_text','matched','fields','has_base','has_visible','key'}
for stmt in old.body:
 if (isinstance(stmt,ast.FunctionDef) and stmt.name in allowed) or (isinstance(stmt,ast.Assign) and any(isinstance(t,ast.Name) and t.id in allowed for t in stmt.targets)):
  exec(compile(ast.Module(body=[stmt],type_ignores=[]),'build66 lexical utilities','exec'))
lookup=collections.defaultdict(list)
for c,w in words:
 if not has_base(w):lookup[w['level'],toks(w['de'])].append(w)
exceptions={'wag the tail':r'wags its tail','sew on':r'sew buttons on','grow older':r'grown older','move away':r'moved away','add to basket':r'add it to your basket','follow signs':r'follow the signs','start work':r'starts work','shoot oneself in the foot':r'shoot yourself in the foot','brush something under the carpet':r'brush it under the carpet','let someone down':r'let them down','take for granted':r'take our friendship for granted','get on with':r'get on well with','worth one\'s salt':r'worth their salt','get wind of':r'got wind of',"how's":r"how['’]s"}
def appears(w,en):
 return any(contains(toks(en),f) for f in en_forms(w)) or bool(exceptions.get(w['de'].lower()) and re.search(exceptions[w['de'].lower()],en,re.I))
new=collections.defaultdict(list);unassigned=[];prepared=0
for filename,levs in [('examples67_a1.tsv',['A1']),('examples67_a2.tsv',['A2']),('examples67_b1.tsv',['B1']),('examples67_advanced.tsv',['B2','C1','C2'])]:
 for i,row in enumerate(csv.reader((r/filename).open(),delimiter='\t'),1):
  assert len(row)==3,(filename,i,row);terms,en,es=row;prepared+=1
  assert en.strip() and es.strip() and toks(en)!=toks(es),(filename,i)
  for term in terms.split('|'):
   term=term.strip();targets=[w for l in levs for w in lookup[l,toks(term)]]
   if not targets:unassigned.append([filename,i,term,'not pending in target levels']);continue
   candidates=collections.defaultdict(list)
   for w in targets:
    if appears(w,en):candidates[key(w)].append(w)
   if not candidates:unassigned.append([filename,i,term,'target not found in English']);continue
   if len(candidates)>1:
    ok={k:v for k,v in candidates.items() if matched(v[0],en,es)}
    if len(ok)!=1:unassigned.append([filename,i,term,'ambiguous sense']);continue
    candidates=ok
   for k,v in candidates.items():
    if filename.endswith('advanced.tsv') and len(v)<2 and not matched(v[0],en,es):
     unassigned.append([filename,i,term,'non-repeated advanced sense not independently matched']);continue
    new[k].append((en,es,f'V67 redactado · {filename}:{i}',min(li[w['level']] for w in v)))
exact=collections.defaultdict(list)
for w in allwords:
 if has_base(w) and matched(w,w['example'],w['exampleEs']) and valid_text(w['example'],w['exampleEs'],w['de'],w['level']):
  exact[(key(w),w['pos'])].append((w['example'],w['exampleEs'],'V67 misma entrada y acepción · '+w['id'],li[w['level']]))
stats={l:collections.Counter() for l in levels};dictstats=collections.Counter();details=[];used=set();pending=[]
for scope,recs in [('chapter',[(c['id'],w) for c,w in words]),('dictionary',[(w.get('cid',''),w) for w in lex])]:
 for cid,w in recs:
  st=stats[w['level']] if scope=='chapter' else dictstats;had=has_base(w);visible=bool(has_visible(w));st['total']+=1;st['baseBefore']+=int(had);st['visibleBefore']+=int(visible)
  if not had:
   direct=[x for x in new.get(key(w),[]) if x[3]<=li[w['level']] and appears(w,x[0])]
   chosen=direct[-1] if direct else None
   if not chosen:
    same=[x for x in exact.get((key(w),w['pos']),[]) if x[3]<=li[w['level']] and valid_text(x[0],x[1],w['de'],w['level'])]
    if same:chosen=min(same,key=lambda x:(len(toks(x[0])),x[2],x[0]))
   if chosen:
    en,es,source,_=chosen
    if w.get('example') and w['example']!=en:w['ww67PreviousExampleEn']=w['example']
    if w.get('exampleEs') and w['exampleEs']!=es:w['ww67PreviousExampleEs']=w['exampleEs']
    w['example'],w['exampleEs']=en,es;w['ww67Example']={'source':source,'newVisible':not visible}
    old=w.get('ww48Example')
    if isinstance(old,dict) and (old.get('en'),old.get('es'))!=(en,es):
     w['ww67PreviousArchive']=old;w['ww48Example']={'en':en,'es':es,'source':source}
    st['authored' if direct else 'sameSense']+=1;st['newVisible']+=int(not visible);used.add(source)
    details.append([scope,cid,w['id'],w['level'],w['de'],w['es'],source,int(not visible),en,es])
  st['baseAfter']+=int(has_base(w));st['visibleAfter']+=int(bool(has_visible(w)))
  if scope=='chapter' and not has_base(w):pending.append([cid,w['id'],w['level'],w['de'],w['es'],int(bool(has_visible(w)))])
for st in [*stats.values(),dictstats]:
 for kind in ['base','visible']:
  for t in ['Before','After']:st['missing'+('Visible' if kind=='visible' else '')+t]=st['total']-st[kind+t]
report={'scope':'Explicit authored target lemmas, exact complete gloss transfer and existing exact same-sense pairs. Coverage is field presence, not independent linguistic certification.','levels':{k:dict(v) for k,v in stats.items()},'dictionary':dict(dictstats),'authoredPairsPrepared':prepared,'authoredPairsUsed':sum(x.startswith('V67 redactado') for x in used),'distinctTargetSenses':len(new),'remainingDistinctTermGloss':len({(x[3],x[4]) for x in pending}),'unassignedTargets':unassigned}
for name,header,rows in [('examples67_changes.tsv',['scope','cid','id','level','term','gloss','source','newVisible','en','es'],details),('examples67_pending.tsv',['cid','id','level','term','gloss','archiveVisible'],pending)]:
 with (r/name).open('w',encoding='utf-8',newline='') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
(r/'audit67.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='unassignedTargets'},ensure_ascii=False),flush=True)
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];s=s.replace('WortWald English 66','WortWald English 67');(r/'WortWald_English_67.html').write_text(s)
t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 67');old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t
t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}")
(p/'WortWald_English_67_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
