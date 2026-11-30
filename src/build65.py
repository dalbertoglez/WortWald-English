"""V65: targeted quality interventions and optional adaptive review, preserving saved indices."""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build64.py')],check=True);s=(r/'WortWald_English_64.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);levels=['A1','A2','B1','B2','C1','C2'];stats={l:collections.Counter() for l in levels};details=[];cs={c['id']:c for c in e['chapters']};lex={w['id']:w for w in e['lexicon']};glossary={tuple(x[:2]):tuple(x[2:]) for x in (line.split('\t') for line in (r/'examples65.tsv').read_text().splitlines())};assert all(len(x)==2 for x in glossary.values())
# Correct course-local senses only; dictionary's other senses remain legitimate.
for c in e['chapters']:
 for w in c['words']:
  old=w['es'];new=None
  if c['title']=='Microbiology' or w.get('topic')=='Microbiology':
   if w['de']=='virus' and old=='virus informático':new='virus';glossary[('virus','virus')]=('The researchers investigated how the virus spreads.','Los investigadores estudiaron cómo se propaga el virus.')
  if w['de']=='admission' and old=='entrada' and w.get('topic')=='Clinical medicine':new='ingreso hospitalario';glossary[('admission',new)]=('The reason for admission is recorded in the patient’s notes.','El motivo del ingreso hospitalario consta en el historial del paciente.')
  if new:
   w['es']=new;w.pop('ww42Alt',None);w['ww65SensePrevious']=old;stats[c['level']]['senseCorrections']+=1;details.append({'cid':c['id'],'word':w['de'],'before':old,'after':new})
  # Audit coverage by occurrence, not by unique word. Do not copy examples across senses.
  st=stats[c['level']];st['words']+=1
  if w.get('example') and w.get('exampleEs'):continue
  st['missingBefore']+=1;z=lex.get(w['id'],{});pair=glossary.get((w['de'],w['es']));source='V65 · ejemplo redactado'
  if pair is None and (z.get('de'),z.get('es'))==(w['de'],w['es']) and z.get('example') and z.get('exampleEs') and (z.get('ww38',{}).get('authored') or z.get('ww58Example') or z.get('ww59Example') or z.get('ww60Example')):
   pair=(z['example'],z['exampleEs']);source='V65 · ejemplo previo de la misma acepción'
  if pair:
   w['example'],w['exampleEs']=pair;w['ww65Example']=source;st['authoredExamples' if 'redactado' in source else 'reusedExamples']+=1
   # Update the dictionary only for an exact match, never override an existing example.
   if (z.get('de'),z.get('es'))==(w['de'],w['es']) and not (z.get('example') and z.get('exampleEs')):z['example'],z['exampleEs']=pair;z['ww65Example']=source
  else:st['missingAfter']+=1
# Clarify unresolved gaps only with explicit, unambiguous lexical cues. Generic multiple-choice
# questions with different option sets are not automatically errors. Preserve all original indices.
verbs='review present test install translate upload copy download check examine discuss inspect repair clean open close write read watch study walk wait prepare visit plan send receive accept reject finish start work record measure calculate analyse analyze collect compare deliver book arrange change complete confirm explain describe support publish design build move print sign answer call invite order cook wash use save edit revise update search organise organize report attend'.split()
forms={}
for v in verbs:
 for f in (v,v+'s',v+'ed',v+'ing',v+'es',v+'d',v[:-1]+'ing' if v.endswith('e') else v+'ing'):
  forms.setdefault(f,set()).add(v)
forms.update({'read':{'read'},'reading':{'read'},'written':{'write'},'wrote':{'write'},'writing':{'write'},'sent':{'send'},'sending':{'send'},'built':{'build'},'building':{'build'},'planned':{'plan'},'planning':{'plan'},'stopped':{'stop'},'stopping':{'stop'}})
for g in e['grammar']:
 st=stats[g['level']];st['grammarCards']+=1;st['questions']+=len(g['questions']);groups=collections.defaultdict(list)
 for i,q in enumerate(g['questions']):groups[q[0]].append(i)
 def collisions():
  d=collections.defaultdict(set)
  for q in g['questions']:d[q[0]].add(q[1])
  return sum(len(x)>1 for x in d.values())
 st['differentAnswersBefore']+=collisions()
 for q in g['questions']:
  oldq=q[:];gid=g['id']
  if gid=='negation-little' and q[0].startswith('Little ___'):
   m=re.fullmatch(r'did (.+) know',q[1]);
   if m:q[0]+=' (subject: '+m[1]+')'
  if gid=='phrasal-separability' and q[0].startswith('Choose the correct position of the pronoun'):
   m=re.search(r'\b(it|them)\b',q[1]);
   if m:q[0]+=' (pronoun: '+m[1]+')'
  if gid=='presupposition' and 'When did you stop calling?' in q[0]:
   for j in range(1,len(q)):q[j]=re.sub(r'I never (?:emailed|contacted) in the first place', 'I never called in the first place',q[j])
  if gid=='wordformation-inflection':
   for j in range(1,len(q)):q[j]=re.sub(r'\b(document|essay|proposal|report|letter|message|form|file|contract|receipt|card|note|article) → books\b',lambda m:m[1]+' → '+m[1]+'s',q[j])
  if gid=='verb-object-complement' and 'elected' in q[0]:
   for j in range(1,len(q)):q[j]=re.sub(r'\b(?:desk|bench|shelf|table)\b','chair',q[j])
  if gid=='register' and 'confirm' in q[1]:
   for j in range(1,len(q)):q[j]=re.sub(r'Could you confirm (key|ticket|passport|card)\?',lambda m:'Could you confirm the '+m[1]+' number?',q[j])
  if gid=='nondef-meaning' and 'helped the' in q[1]:
   for j in range(1,len(q)):q[j]=re.sub(r'helped the (?:cautious|careful)\b','helped the patient',q[j])
  if q!=oldq:
   assert len(set(q[1:]))==len(q[1:]);st['targetedGrammarRepairs']+=1
   for field in ('quiz','gap'):
    if g.get(field)==oldq:g[field]=q[:]
   if oldq[0]!=q[0] and g.get('explanations03',{}).get(oldq[0]):g['explanations03'][q[0]]=g['explanations03'][oldq[0]]
 groups=collections.defaultdict(list)
 for i,q in enumerate(g['questions']):groups[q[0]].append(i)
 for prompt,ix in groups.items():
  if len({g['questions'][i][1] for i in ix})<2 or prompt.count('___')!=1 or 'Choose the pair' in prompt:continue
  for i in ix:
   q=g['questions'][i];ans=q[1].lower().split();matches=set().union(*(forms.get(x,set()) for x in ans));
   # Only lexical inflection cards, not modal/meaning/register/other exercises.
   if g['id'] not in {'frequency','past','perfect-cont','present','present-cont','present-simple','future','past-cont','present-perfect','past-perfect','past-questions','can-ability','purpose-result','verb-aux-chain','verb-bare','verb-catenative','verb-control','verb-raising','subordinate-time','subordinate-concessive','verb-used-to-contrast'} or len(matches)!=1:continue
   v=next(iter(matches));new=prompt+' (verb: '+v+')';q[0]=new;st['clarifiedGrammar']+=1
   if g.get('explanations03',{}).get(prompt):g['explanations03'][new]=g['explanations03'][prompt]
   for field in ('quiz','gap'):
    if g.get(field) and g[field][0]==prompt and g[field][1]==q[1]:g[field][0]=new
 # audit options and exact prompt ambiguity remaining, retain for manual follow-up.
 for q in g['questions']:
  if len(q)<3 or len(set(q[1:]))!=len(q[1:]):st['invalidOptions']+=1
 st['differentAnswersAfter']+=collisions()
# Add meaning and receptive-register practice to the previously questionless colloquial notes.
notes=e['communicationNotes07'];pools=collections.defaultdict(list)
for v in notes.values():
 if not v['questions']:
  for ph in [x for g in v['groups'] for x in g['phrases']]:
   gloss=ph['es'].split(' · ')[0];pools[v['level']].append((ph['en'],gloss))
context=collections.Counter();
for id,v in notes.items():
 if v['questions']:continue
 phs=[x for g in v['groups'] for x in g['phrases']];assert phs
 for j,ph in enumerate(phs):
  meaning=ph['es'].split(' · ')[0];alternatives=[]
  # Reverse translation options are avoided; test the meaning actually documented in the note.
  for en,es in pools[v['level']][j+1:]+pools[v['level']][:j+1]:
   if en==ph['en'] or es==meaning or es in alternatives:continue
   # Keep distractors disjoint from the note's own meanings and avoid overlapping fragments.
   if es in [x['es'].split(' · ')[0] for x in phs] or es.casefold() in meaning.casefold() or meaning.casefold() in es.casefold():continue
   alternatives.append(es)
   if len(alternatives)==3:break
  if len(alternatives)<2:continue
  v['questions'].append({'prompt':f'¿Qué significa «{ph["en"]}» en el uso coloquial de esta nota?','answer':meaning,'options':[meaning,*alternatives],'explain':f'«{ph["en"]}» se recoge aquí con el sentido de «{meaning}». Comprueba siempre el registro y la situación.','ww65':True});context['meaningQuestions']+=1
 if v['questions']:context['notesWithNewPractice']+=1
# Literary: append only new verified passages; original indices unchanged.
w=e['ww46'];oldp=len(w['passages']);oldq=sum(len(x['questions']) for x in w['passages']);new=json.loads((r/'literary65.json').read_text());ids={x['id'] for x in w['passages']};texts={x['text'] for x in w['passages']};
for x in new:
 assert x['id'] not in ids and x['text'] not in texts and cs[x['cid']]['level']==x['level'] and x['book'] in w['books'];assert all(q['answer'] in q['choices'] and len(q['choices'])==len(set(q['choices']))==4 for q in x['questions']);w['passages'].append(x);ids.add(x['id']);texts.add(x['text'])
report={'scope':'Structural audit all A1–C2 entries and grammar questions; targeted examples and grammar cues, not exhaustive linguistic or CEFR validation.','levels':{k:dict(v) for k,v in stats.items()},'senseDetails':details,'context':{**context,'notes':len(notes),'questions':sum(len(v['questions']) for v in notes.values()),'noQuestions':sum(not v['questions'] for v in notes.values())},'literary':{'beforePassages':oldp,'afterPassages':len(w['passages']),'beforeQuestions':oldq,'afterQuestions':sum(len(x['questions']) for x in w['passages']),'books':len(w['books']),'newBooksUsed':len(set(x['book'] for x in new))}}
e['ww65']=report;s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
# Cached lookup only after the final authoritative chapter replacement; pre-boot behavior unchanged.
old='const chapterById=id=>chapters.find(c=>c.id===id);';assert s.count(old)==1;s=s.replace(old,'let ww65ChapterIndex=null;const chapterById=id=>ww65ChapterIndex?ww65ChapterIndex.get(id):chapters.find(c=>c.id===id);')
old='chapters.splice(0,chapters.length,...EN.chapters);';assert s.count(old)==1;s=s.replace(old,old+'ww65ChapterIndex=new Map(chapters.map(c=>[c.id,c]));')
# Context search normalizes a note once, not once for every search token / keystroke.
old='q.every(w=>en07Norm([n.title,n.titleEs,n.level,n.id,n.category08,';assert s.count(old)==1
start=s.index(old);end=s.index('.includes(w)))',start);expr=s[start+len('q.every(w=>'):end];assert expr.endswith(".join(' '))")
s=s[:start]+'q.every(w=>ww65ContextIndex(n).includes(w)))'+s[end+len('.includes(w)))'):];marker='function en07Results()';assert s.count(marker)==1;s=s.replace(marker,'const ww65ContextCache=new WeakMap();function ww65ContextIndex(n){if(!ww65ContextCache.has(n))ww65ContextCache.set(n,'+expr+');return ww65ContextCache.get(n);}\n'+marker)
# The historical WW41 randomization and all promotion predicates are untouched.
s=s.replace('WortWald English 64','WortWald English 65');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'adaptive65.js').read_text()+'\n'+marker)
(r/'WortWald_English_65.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 65');old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t;t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}");(p/'WortWald_English_65_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));(r/'audit65.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False),flush=True)
