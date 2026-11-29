"""V58: reproducible data patch and local A1/A2 assessment review."""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy
from grammar58 import repair_grammar
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text(encoding='utf-8');m=re.search(r'const payload="([^"]+)"',s)
 if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
else:
 subprocess.run([sys.executable,str(r/'build57.py')],check=True)
 s=(r/'WortWald_English_57.html').read_text(encoding='utf-8')
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);C=[c for c in e['chapters'] if c['level'] in ('A1','A2')];by={c['id']:c for c in C};G={g['id']:g for g in e['grammar']};norm=lambda t:' '.join(str(t).casefold().split());
examples={i:(en,es,note) for i,en,es,note in (line.split('\t') for line in (r/'examples58.tsv').read_text().splitlines())};senses=[line.split('\t') for line in (r/'senses58.tsv').read_text().splitlines()];senselook={(norm(de),norm(es)):(note,alt.split('|') if alt else []) for de,es,note,alt in senses}
counts=collections.Counter();details=[];changes=[];matched=set();lexids=set()
for c in C:
 if c['ww32']['newGrammar']!=c['ww33']['newGrammar'] or c['ww32']['reviewGrammar']!=c['ww33']['grammarReview']:
  changes.append({'chapter':c['id'],'previousNew':c['ww32']['newGrammar'],'new':c['ww33']['newGrammar'],'previousReview':c['ww32']['reviewGrammar'],'review':c['ww33']['grammarReview']});c['ww32']['newGrammar']=list(c['ww33']['newGrammar']);c['ww32']['reviewGrammar']=list(c['ww33']['grammarReview'])
 for w in c['words']:
  if w['id'] in examples:
   en,es,note=examples[w['id']];matched.add(w['id']);old=(w.get('example',''),w.get('exampleEs',''));meta=w.setdefault('ww38',{});lexids.add(w['id']);
   if old!=(en,es):
    counts['new_examples' if not all(old) else 'revised_examples']+=1;details.append({'chapter':c['id'],'id':w['id'],'word':w['de'],'before':list(old),'after':[en,es]});w['example']=en;w['exampleEs']=es
    # Keep authored gap identity only if target actually occurs as a whole word; no invented cloze.
    m=re.search(r'(?<!\w)'+re.escape(w['de'])+r'(?!\w)',en,re.I)
    if m:meta['span']=m.group();meta['authored']=True
    else:meta.pop('span',None);meta['authored']=False
   if note:meta['note']=note
  sense=senselook.get((norm(w['de']),norm(w['es'])))
  if sense:w['ww58Sense']={'note':sense[0],'alternatives':sense[1]};counts['sense_entries']+=1
 # Refresh planning examples for focus/support only when the exact lexical id appears.
 for k in ('focus','support'):
  for x in c['ww32'].get(k,[]):
   if not isinstance(x,dict):continue
   w=next((v for v in c['words'] if v['id']==x.get('id')),None)
   if w and w['id'] in examples and w.get('example'):
    x['example']=w['example'];x['translation']=w['exampleEs']
assert matched==set(examples),sorted(set(examples)-matched)
for w in e['lexicon']:
 if w['id'] in lexids and w.get('level') in ('A1','A2'):
  en,es,note=examples[w['id']];w['example']=en;w['exampleEs']=es;meta=w.setdefault('ww38',{});
  m=re.search(r'(?<!\w)'+re.escape(w['de'])+r'(?!\w)',en,re.I)
  if m:meta['span']=m.group();meta['authored']=True
  else:meta.pop('span',None);meta['authored']=False
  if note:meta['note']=note
 sense=senselook.get((norm(w['de']),norm(w['es'])))
 if sense and w.get('level') in ('A1','A2'):w['ww58Sense']={'note':sense[0],'alternatives':sense[1]}
# Replace an A1 passive example and the prompts/distractors based on it consistently across A1 cards.
repl={'Three hundred tickets were sold.':'The shop sells three hundred tickets.','Se vendieron trescientas entradas.':'La tienda vende trescientas entradas.','It has been raining all morning.':'It is raining now.','The doors had closed by the time we reached the theatre.':'The doors are closed.','When we were children, we\'d play outside after school.':'The children play outside after school.'}
def walk(obj):
 if isinstance(obj,list):return [walk(x) for x in obj]
 if isinstance(obj,dict):return {walk(k):walk(v) for k,v in obj.items()}
 if isinstance(obj,str):
  for x,y in repl.items():
   if x in obj:counts['grammar_text_replacements']+=1;obj=obj.replace(x,y)
 return obj
for i,g in enumerate(e['grammar']):
 if g['level']=='A1':e['grammar'][i]=walk(g)
grammar_report=repair_grammar(e)
# 70 independent chapter-local reading and listening situations, each with a four-option question.
contexts={}
for line in (r/'contexts58.tsv').read_text().splitlines():
 cid,reading,rq,ra,audio,aq,aa=line.split('\t');assert cid in by and cid not in contexts;qs=[]
 for kind,text,prompt,answers in [('scene',reading,rq,ra),('listen',audio,aq,aa)]:
  choices=answers.split('|');assert len(choices)==len(set(choices))==4
  uid=f'ww58:{cid}:{kind}:1';q={'uid':uid,'cid':cid,'level':by[cid]['level'],'kind':kind,'cat':'Reading · Everyday English' if kind=='scene' else 'Listening · Everyday English','skill':'reading' if kind=='scene' else 'listening','prompt':prompt,'answer':choices[0],'choices':choices,'explain':'Respuesta: '+choices[0]+'. '+('Texto: ' if kind=='scene' else 'Transcripción: ')+text,'ww58Authored':True,'ww42Original':True,'ww33Source':cid}
  q['scene' if kind=='scene' else 'audio']=text
  if kind=='listen':q['speaker']=by[cid]['actor']
  qs.append(q)
 contexts[cid]=qs
assert set(contexts)==set(by)
# Preserve all original question IDs, chapter order and promotion data; report targeted changes separately.
e['ww58']={'version':58,'contexts':contexts,'senses':senses,'progressionFixes':len(changes),'exampleCounts':dict(counts),'chapters':len(C)}
report={'scope':'Static review of A1/A2 chapters and grammar; curated edits, not full manual review or official CEFR certification.','chapters':len(C),'levels':dict(collections.Counter(c['level'] for c in C)),'lexicalEntriesReviewedStructurally':sum(len(c['words']) for c in C),'grammarCardsReviewedStructurally':len({i for c in C for i in c['grammarIds']}),'lexicalIdsWithCuratedExamples':len(matched),'counts':dict(counts),'progressionFixes':changes,'newQuestions':sum(map(len,contexts.values())),'senseRules':len(senses),'grammarAudit':grammar_report,'exampleChanges':details,'remainingMissingBilingualExamples':dict(collections.Counter(c['level'] for c in C for w in c['words'] if not (w.get('example') and w.get('exampleEs'))))}
(r/'audit58.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
s=s.replace('WortWald English 57','WortWald English 58');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'pedagogy58.js').read_text()+'\n'+marker)
# V57 sampler: prioritize curated local passages within the existing quota and unique-evidence constraints.
old='for(const raw of shuffle(en11Catalogue(c))){const q=en15Adapt(raw);';new='for(const raw of shuffle(en11Catalogue(c)).sort((a,b)=>Number(!!b.ww58Authored)-Number(!!a.ww58Authored))){const q=en15Adapt(raw);';assert s.count(old)==1;s=s.replace(old,new)
old='return (chapterCounts[x.c.id]||0)*2+(word&&wordTargets.has(word)?50:0)+(evidence&&evidenceTargets.has(evidence)?60:0);';new='return (chapterCounts[x.c.id]||0)*2+(word&&wordTargets.has(word)?50:0)+(evidence&&evidenceTargets.has(evidence)?60:0)-(x.q.ww58Authored?5:0);';assert s.count(old)==1;s=s.replace(old,new)
(r/'WortWald_English_58.html').write_text(s,encoding='utf-8');t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 58');out=p/'WortWald_English_58_COMPACTO.html';out.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()),encoding='utf-8');print(json.dumps({k:v for k,v in report.items() if k not in ('exampleChanges','progressionFixes','grammarAudit')},ensure_ascii=False));print(out.stat().st_size)
