"""V69: explicitly targeted bilingual examples and exact same-sense transfer.
Usage: python src/build69.py [V68 compact or raw HTML]. Without argument rebuild V68.
"""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,unicodedata,csv,ast
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:s=Path(sys.argv[1]).read_text()
else:
 subprocess.run([sys.executable,str(r/'build68.py')],check=True);s=(r/'WortWald_English_68.html').read_text()
m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
assert 'WortWald English 68' in s
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);levels=['A1','A2','B1','B2','C1','C2'];li={v:i for i,v in enumerate(levels)}
words=[(c,w) for c in e['chapters'] for w in c['words']];lex=e['lexicon'];allwords=[w for c,w in words]+lex
# Share V66 lexical utilities without executing its build.
old=ast.parse((r/'build66.py').read_text());allowed={'toks','contains','plurals','irreg_en','verb_en','en_forms','es_irregular','noun_es','verb_es','es_forms','bad','valid_text','matched','fields','has_base','has_visible','key'}
for stmt in old.body:
 if (isinstance(stmt,ast.FunctionDef) and stmt.name in allowed) or (isinstance(stmt,ast.Assign) and any(isinstance(t,ast.Name) and t.id in allowed for t in stmt.targets)):
  exec(compile(ast.Module(body=[stmt],type_ignores=[]),'build66 lexical utilities','exec'))
lookup=collections.defaultdict(list)
for c,w in words:
 if not has_base(w):lookup[c['id'],toks(w['de'])].append(w)
exceptions={
 'show around':r'\bshow (?:\w+ ){1,5}around\b',
 "be out of one's depth":r"\b(?:am|is|are|was|were|be) out of (?:my|your|his|her|our|their) depth\b",
 'charge with':r'\bcharg(?:e|es|ed|ing) (?:\w+ ){1,5}with\b',
 'bring to an end':r'\bbring (?:\w+ ){1,5}to an end\b',
 'do homework':r'\bdo (?:my|your|his|her|our|their|the) homework\b',
 'do a favour':r'\bdo (?:me|you|him|her|us|them) a favour\b',
 'rip off':r'\brip (?:me|you|him|her|us|them) off\b',
 'buy out':r'\bbuy (?:me|you|him|her|us|them) out\b',
 'make an impression':r'\bmake (?:a|an) (?:\w+ )?impression\b',
 'low risk':r'\brisk (?:appears|is|seems|was) low\b',
 'be used to':r"\b(?:am|is|are|was|were) used to\b|\b(?:you|we|they)'re used to\b",
 'waste resources':r'\bwaste (?:\w+ ){1,3}resources\b',
 'cross that bridge when you come to it':r'\bcross that bridge when (?:you|we|they|i) come to it\b',
 'hear it through the grapevine':r'\bheard it through the grapevine\b',
 "take a leaf out of someone's book":r"\btake a leaf out of \w+'s book\b",
}
def appears(w,en):
 if any(contains(toks(en),f) for f in en_forms(w)):return True
 term=w['de'].lower().replace('’',"'")
 if term in exceptions and re.search(exceptions[term],en,re.I):return True
 t=toks(term)
 if t and t[0]=='to':t=t[1:]
 if not t:return False
 if w.get('pos') not in ('verb','phrase','idiom') and not ("one's" in term or 'oneself' in term or 'someone' in term or term.startswith('to ')):return False
 pats=[]
 for i,v in enumerate(t):
  if v in ("one's","someone's"):options={'my','your','his','her','our','their','its',v}
  elif v=='oneself':options={'myself','yourself','himself','herself','ourselves','themselves','oneself'}
  elif v=='someone':options={'me','you','him','her','us','them','someone'}
  elif i==0:options=verb_en(v)
  elif i==len(t)-1:options=plurals(v)
  else:options={v}
  pats.append('(?:'+'|'.join(re.escape(x) for x in sorted(options))+')')
 return bool(re.search(r'\b'+r'[ -]+'.join(pats)+r'\b',en.lower().replace('’',"'")))
def fullkey(w):return (key(w),w.get('pos',''))
new=collections.defaultdict(list);unassigned=[];prepared=0
for filename in sorted(x.name for x in r.glob('examples69_*.tsv') if x.name not in ('examples69_changes.tsv','examples69_pending.tsv','examples69_dictionary_pending.tsv')):
 if not (r/filename).exists():continue
 cid=None
 for i,line in enumerate((r/filename).read_text().splitlines(),1):
  if line.startswith('# '):cid=line[2:].strip();continue
  if not line.strip():continue
  terms,en,es=line.split('\t');prepared+=1
  assert cid and en.strip() and es.strip() and toks(en)!=toks(es),(filename,i)
  for term in terms.split('|'):
   targets=lookup.get((cid,toks(term)),[])
   literal=[w for w in targets if w['de'].strip().casefold()==term.strip().casefold()]
   if literal:targets=literal
   if not targets:unassigned.append([filename,i,cid,term,'not pending in target chapter']);continue
   candidates=collections.defaultdict(list)
   for w in targets:
    if appears(w,en):candidates[fullkey(w)].append(w)
   if not candidates:unassigned.append([filename,i,cid,term,'target not found in English']);continue
   if len(candidates)>1:
    ok={k:v for k,v in candidates.items() if matched(v[0],en,es)}
    if len(ok)!=1:unassigned.append([filename,i,cid,term,'ambiguous sense or POS']);continue
    candidates=ok
   for k,v in candidates.items():
    aen=re.split(r'(?<=[.!?])\s+(?=[A-Z])',en);aes=re.split(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚ])',es)
    esplit=[(x,y) for x,y in zip(aen,aes) if appears(v[0],x) and matched(v[0],x,y)] if len(aen)==len(aes) and len(aen)>1 and not any(q in en for q in ['"','“']) else []
    pe,ps=min(esplit,key=lambda x:len(toks(x[0]))) if esplit else (en,es)
    new[k].append((pe,ps,f'V69 redactado · {filename}:{i}',li[v[0]['level']]))
exact=collections.defaultdict(list)
for w in allwords:
 if has_base(w) and matched(w,w['example'],w['exampleEs']) and valid_text(w['example'],w['exampleEs'],w['de'],w['level']):
  exact[(key(w),w['pos'])].append((w['example'],w['exampleEs'],'V69 misma entrada y acepción · '+w['id'],li[w['level']]))
stats={l:collections.Counter() for l in levels};dictstats=collections.Counter();details=[];used=set();pending=[]
for scope,recs in [('chapter',[(c['id'],w) for c,w in words]),('dictionary',[(w.get('cid',''),w) for w in lex])]:
 for cid,w in recs:
  st=stats[w['level']] if scope=='chapter' else dictstats;had=has_base(w);visible=bool(has_visible(w));st['total']+=1;st['baseBefore']+=int(had);st['visibleBefore']+=int(visible)
  if not had:
   direct=[x for x in new.get(fullkey(w),[]) if x[3]<=li[w['level']] and appears(w,x[0])]
   chosen=min(direct,key=lambda x:(len(toks(x[0])),x[2])) if direct else None
   if not chosen:
    same=[x for x in exact.get((key(w),w['pos']),[]) if x[3]<=li[w['level']] and valid_text(x[0],x[1],w['de'],w['level'])]
    if same:chosen=min(same,key=lambda x:(len(toks(x[0])),x[2],x[0]))
   if chosen:
    en,es,source,_=chosen
    if w.get('example') and w['example']!=en:w['ww69PreviousExampleEn']=w['example']
    if w.get('exampleEs') and w['exampleEs']!=es:w['ww69PreviousExampleEs']=w['exampleEs']
    w['example'],w['exampleEs']=en,es;w['ww69Example']={'source':source,'newVisible':not visible}
    old=w.get('ww48Example')
    if isinstance(old,dict) and (old.get('en'),old.get('es'))!=(en,es):
     w['ww69PreviousArchive']=old;w['ww48Example']={'en':en,'es':es,'source':source}
    st['authored' if direct else 'sameSense']+=1;st['newVisible']+=int(not visible);used.add(source)
    details.append([scope,cid,w['id'],w['level'],w['de'],w['es'],source,int(not visible),en,es])
  st['baseAfter']+=int(has_base(w));st['visibleAfter']+=int(bool(has_visible(w)))
  if scope=='chapter' and not has_base(w):pending.append([cid,w['id'],w['level'],w['de'],w['es'],int(bool(has_visible(w)))])
for st in [*stats.values(),dictstats]:
 for kind in ['base','visible']:
  for t in ['Before','After']:st['missing'+('Visible' if kind=='visible' else '')+t]=st['total']-st[kind+t]
report={'scope':'Chapter-targeted bilingual examples, transfer by exact headword, full gloss and POS, no higher source level. Coverage is field presence, not independent linguistic certification.','levels':{k:dict(v) for k,v in stats.items()},'dictionary':dict(dictstats),'authoredPairsPrepared':prepared,'authoredPairsUsed':sum(x.startswith('V69 redactado') for x in used),'distinctTargetSenses':len(new),'remainingDistinctTermGloss':len({(x[3],x[4]) for x in pending}),'unassignedTargets':unassigned}
for name,header,rows in [('examples69_changes.tsv',['scope','cid','id','level','term','gloss','source','newVisible','en','es'],details),('examples69_pending.tsv',['cid','id','level','term','gloss','archiveVisible'],pending)]:
 with (r/name).open('w',encoding='utf-8',newline='') as f:
  wr=csv.writer(f,delimiter='\t',lineterminator='\n');wr.writerow(header);wr.writerows(rows)
(r/'audit69.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='unassignedTargets'},ensure_ascii=False),flush=True)
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];s=s.replace('WortWald English 68','WortWald English 69');(r/'WortWald_English_69.html').write_text(s)
t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 69');old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t
t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}")
(p/'WortWald_English_69_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
