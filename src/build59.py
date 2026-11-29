from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy,hashlib
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s)
 if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
else:
 subprocess.run([sys.executable,str(r/'build58.py')],check=True);s=(r/'WortWald_English_58.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);C=[c for c in e['chapters'] if c['level'] in ('B1','B2')];by={c['id']:c for c in C};G=[g for g in e['grammar'] if g['level'] in ('B1','B2')];norm=lambda t:' '.join(str(t).casefold().split());digest=lambda x:hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
noteskeys=['cultureNotes05','communicationNotes07','culture12','communicationCategories08'];notes_before={k:digest(e[k]) for k in noteskeys};chapter_notes=digest([{k:c.get(k) for k in ('culture','cultureTitle','cultureId05','communication07','context04')} for c in e['chapters']]);original_examples=collections.Counter(c['level'] for c in C for w in c['words'] if not(w.get('example') and w.get('exampleEs')))
rows=[line.split('\t') for line in (r/'examples59.tsv').read_text().splitlines()];lookup={(norm(x[0]),norm(x[1])):x for x in rows};matched=set();counts=collections.Counter();details=[];progress=[]
def editword(w,chapter=None):
 k=(norm(w['de']),norm(w['es']));row=lookup.get(k)
 if not row:return
 term,gloss,en,es,note,alts=row;matched.add(k);before=[w.get('example',''),w.get('exampleEs','')];w['example']=en;w['exampleEs']=es;meta=w.setdefault('ww38',{});m=re.search(r'(?<!\w)'+re.escape(w['de'])+r'(?!\w)',en,re.I)
 if m:meta['span']=m.group();meta['authored']=True
 else:meta.pop('span',None);meta['authored']=False
 w['ww58Sense']={'note':note,'alternatives':alts.split('|') if alts else []}
 if chapter:
  counts['sense_entries']+=1
  if before!=[en,es]:counts['new_examples' if not all(before) else 'revised_examples']+=1;details.append({'chapter':chapter,'id':w['id'],'term':term,'before':before,'after':[en,es]})
for c in C:
 if c['ww32']['newGrammar']!=c['ww33']['newGrammar'] or c['ww32']['reviewGrammar']!=c['ww33']['grammarReview']:
  progress.append({'chapter':c['id'],'before':[c['ww32']['newGrammar'],c['ww32']['reviewGrammar']],'after':[c['ww33']['newGrammar'],c['ww33']['grammarReview']]});c['ww32']['newGrammar']=list(c['ww33']['newGrammar']);c['ww32']['reviewGrammar']=list(c['ww33']['grammarReview'])
 for w in c['words']:editword(w,c['id'])
 for k in ('focus','support'):
  ws={w['id']:w for w in c['words'] if (norm(w['de']),norm(w['es'])) in lookup}
  for x in c['ww32'].get(k,[]):
   if isinstance(x,dict) and x.get('id') in ws:w=ws[x['id']];x['example']=w['example'];x['translation']=w['exampleEs']
for w in e['lexicon']:
 if w.get('level') in ('B1','B2'):editword(w)
# Only unambiguous mechanical corrections and explicit lemma cues; no change of question indices.
repairs=[];collision=[];gstats=collections.Counter();obj={'i':'me','we':'us','they':'them','he':'him','she':'her'}
for g in G:
 gid=g['id'];groups=collections.defaultdict(set)
 for q in g['questions']:groups[q[0]].add(q[1])
 collision.extend({'card':gid,'prompt':p,'answers':sorted(v)} for p,v in groups.items() if len(v)>1)
 old=g['questions'];new=[]
 for i,q in enumerate(old):
  p0,ans,*opts=q;prompt=p0;why=[]
  if gid=='modal-obligation':
   prompt=re.sub(r'\bcompulsory for (I|we|they|he|she) to\b',lambda m:'compulsory for '+obj[m[1].lower()]+' to',prompt)
   if prompt!=p0:why.append('object-pronoun')
  if gid=='wish':
   prompt=re.sub(r'^(I|You|We|They|The students|The team members) regrets\b',r'\1 regret',prompt,flags=re.I)
   if prompt!=p0:why.append('subject-agreement')
  if gid=='reported-backshift':
   v=re.sub(r'” said (he|she)\.',r'” \1 said.',prompt)
   if v!=prompt:why.append('natural-reporting-clause');prompt=v
  if gid=='modal-probability':
   m=re.fullmatch(r'Perhaps (.+?) [a-z]+ (.+?) tomorrow\. Rewrite with might: (.+?) ___\.',prompt)
   if m and ans.startswith('might '):
    v=f'{m[1][0].upper()+m[1][1:]} may {ans[6:]} tomorrow. Rewrite with might: {m[3]} ___.'
    if v!=prompt:why.append('natural-future-possibility');prompt=v
  if gid=='phrasal' and prompt.startswith('Choose the correct position of the pronoun with the separable verb ') and re.search(r'\b(it|them)\b',ans):
   pron=re.search(r'\b(it|them)\b',ans)[1];prompt+=' (use '+pron+')';why.append('explicit-pronoun')
  if gid=='would-habit' and ans=='would sell' and 'the bicycle every morning' in prompt:
   prompt=prompt.replace('the bicycle every morning','bicycles at the market');why.append('natural-past-habit')
  # derive a bare verb only from explicit distractor constructions which correspond to target
  if '___' in prompt and '(verb:' not in prompt and not re.search(r'\([a-z]+\)$',prompt) and not prompt.startswith('Choose the pair'):
   base=None
   if gid in ('gerunds','verb-patterns','verb-preposition-ing','verb-remember','reported-verb-patterns','verb-used-to-contrast','subordinate-time') and re.fullmatch(r'[a-z]+ing',ans):
    cand=[x[3:] for x in opts if re.fullmatch(r'to [a-z]+',x)]
    if len(cand)==1:base=cand[0]
   elif gid in ('conditional','would-habit') and re.fullmatch(r'would [a-z]+',ans):base=ans.split()[1]
   elif gid in ('purpose-result','syntax-question-inf','modal-advice','subordinate-purpose') and re.fullmatch(r'(?:in order )?to [a-z]+',ans):base=ans.split()[-1]
   elif gid in ('perfect-cont','past-perfect-cont','third-conditional','past-perfect','future-perfect','conditionals2','deduction-past','wish','present-perfect-result','conditional-its-time'):
    cand=[x[3:] for x in opts if re.fullmatch(r'to [a-z]+',x)]
    if len(cand)==1:base=cand[0]
   elif gid in ('first-unless','future-time-clause','conditional-alternatives'):
    cand=[x[5:] for x in opts if re.fullmatch(r'will [a-z]+',x)]
    if len(cand)==1:base=cand[0]
   if base and re.fullmatch('[a-z]+',base) and base not in ('be','have','do') and (base!=ans or gid in ('first-unless','future-time-clause','conditional-alternatives')):
    prompt+=' (verb: '+base+')';why.append('verb-cue')
  # Correct two demonstrably wrong answers only if expected answer is present among options.
  if gid=='adverbs-manner':
   expected={'He drives ___. (in a careful manner)':'carefully','The soup smells ___. (pleasant)':'good'}.get(p0)
   if expected and ans!=expected:opts=[x for x in opts if x!=expected];ans=expected;why.append('wrong-key')
  out=[prompt,ans,*opts];new.append(out)
  if out!=q:repairs.append({'card':gid,'index':i,'reason':why,'before':q,'after':out});gstats.update(why)
 g['questions']=new
 for key in ('quiz','gap'):
  for x,y in zip(old,new):
   if g.get(key)==x and x!=y:g[key]=copy.deepcopy(y);break
 exp=g.get('explanations03',{})
 if isinstance(exp,dict):
  for x,y in zip(old,new):
   if x!=y and x[0] in exp:exp[y[0]]=g['intro'] if x[1]!=y[1] else exp[x[0]]
contexts={}
for line in (r/'contexts59.tsv').read_text().splitlines():
 cid,reading,rq,ra,audio,aq,aa=line.split('\t');assert cid in by and cid not in contexts;qs=[]
 for kind,passage,prompt,answers in [('scene',reading,rq,ra),('listen',audio,aq,aa)]:
  choices=answers.split('|');assert len(set(choices))==4;assert len(passage.split())>=(24 if by[cid]['level']=='B2' and kind=='scene' else 18 if kind=='scene' else 7)
  q={'uid':f'ww59:{cid}:{kind}:1','cid':cid,'level':by[cid]['level'],'kind':kind,'cat':'Reading · Natural English' if kind=='scene' else 'Listening · Natural English','skill':'reading' if kind=='scene' else 'listening','prompt':prompt,'answer':choices[0],'choices':choices,'explain':'Respuesta: '+choices[0]+'. '+('Texto: ' if kind=='scene' else 'Transcripción: ')+passage,'ww59Authored':True,'ww58Authored':True,'ww42Original':True,'ww33Source':cid};q['scene' if kind=='scene' else 'audio']=passage
  if kind=='listen':q['speaker']=by[cid]['actor']
  qs.append(q)
 contexts[cid]=qs
assert notes_before=={k:digest(e[k]) for k in noteskeys};assert chapter_notes==digest([{k:c.get(k) for k in ('culture','cultureTitle','cultureId05','communication07','context04')} for c in e['chapters']]);
# Audit culture and communication notes without editing data.
cu=e['cultureNotes05'];co=e['communicationNotes07'];chapterids={c['id'] for c in e['chapters']};phrases=collections.defaultdict(set);templates=[];badnotes=[];cuissues=[];missing=[]
for cid,v in cu.items():
 if not v.get('sources'):missing.append(cid)
 for i,sec in enumerate(v['sections']):
  if not sec.get('en') or not sec.get('es'):cuissues.append([cid,i,'missing bilingual section'])
 for rel in v.get('related',[]):
  if rel not in chapterids:cuissues.append([cid,rel,'unknown related chapter'])
for nid,v in co.items():
 if any('Esta ficha aplica las funciones' in x for x in v['explanation']):templates.append(nid)
 for group in v['groups']:
  for ph in group['phrases']:phrases[norm(ph['en'])].add(nid)
 for i,q in enumerate(v['questions']):
  opts=q.get('options',[])
  if q.get('answer') not in opts or len(set(map(norm,opts)))!=len(opts):badnotes.append([nid,i,'answer absent or duplicate options'])
 for cid in v['chapters']:
  if cid not in chapterids:badnotes.append([nid,cid,'unknown chapter'])
repnotes=sorted([{'phrase':k,'notes':len(v),'exampleIds':sorted(v)[:5]} for k,v in phrases.items() if len(v)>1],key=lambda x:-x['notes'])
notes={'scope':'All six levels; structural audit and selective editorial review. No external fact checking and no changes.','culture':{'notes':len(cu),'levels':dict(collections.Counter(v['level'] for v in cu.values())),'sections':sum(len(v['sections']) for v in cu.values()),'withSources':len(cu)-len(missing),'withoutSources':len(missing),'withoutSourcesIds':missing,'structuralIssues':cuissues},'context':{'notes':len(co),'levels':dict(collections.Counter(v['level'] for v in co.values())),'phrases':sum(len(g['phrases']) for v in co.values() for g in v['groups']),'questions':sum(len(v['questions']) for v in co.values()),'genericTemplateCount':len(templates),'genericTemplateIds':templates,'repeatedPhraseCount':len(repnotes),'mostRepeatedPhrases':repnotes[:30],'structuralIssues':badnotes},'unchangedSHA256':notes_before,'chapterNotesSHA256':chapter_notes}
(r/'audit59_notes.json').write_text(json.dumps(notes,ensure_ascii=False,indent=2))
e['ww59']={'version':59,'contexts':contexts,'senses':[x[:2]+x[4:6] for x in rows if (norm(x[0]),norm(x[1])) in matched],'chapters':len(C)}
report={'scope':'B1/B2 structural audit and targeted linguistic edits, not full manual review or official CEFR alignment.','chapters':len(C),'levels':dict(collections.Counter(c['level'] for c in C)),'lexicalEntries':sum(len(c['words']) for c in C),'grammarCards':len(G),'grammarQuestions':sum(len(g['questions']) for g in G),'counts':dict(counts),'lexicalRules':len(matched),'unmatchedRules':[list(k) for k in lookup if k not in matched],'grammarRepairs':dict(gstats),'grammarQuestionsChanged':len(repairs),'samePromptDifferentAnswerGroups':len(collision),'collisionCandidates':collision,'progressionFixes':progress,'newContexts':len(contexts),'newQuestions':2*len(contexts),'missingExamplesBefore':dict(original_examples),'missingExamplesAfter':dict(collections.Counter(c['level'] for c in C for w in c['words'] if not(w.get('example') and w.get('exampleEs')))),'exampleChanges':details,'grammarChanges':repairs,'notesUnchanged':True}
(r/'audit59.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];s=s.replace('WortWald English 58','WortWald English 59');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'pedagogy59.js').read_text()+'\n'+marker);(r/'WortWald_English_59.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 59');out=p/'WortWald_English_59_COMPACTO.html';out.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));print(json.dumps({k:v for k,v in report.items() if k not in ('exampleChanges','grammarChanges','collisionCandidates','progressionFixes')},ensure_ascii=False));print('notes',len(missing),len(templates),len(repnotes),len(cuissues),len(badnotes))
