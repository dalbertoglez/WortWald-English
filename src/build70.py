"""V70: Literary English extension, dictionary completion and scoped thematic audit.
No spaced repetition, game mechanics or promotion changes. New literary questions remain in voluntary Literary English.
"""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,csv,copy,unicodedata
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:s=Path(sys.argv[1]).read_text()
else:
 subprocess.run([sys.executable,str(r/'build69.py')],check=True);s=(r/'WortWald_English_69.html').read_text()
m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
assert 'WortWald English 69' in s
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);w=e['ww46'];cs={c['id']:c for c in e['chapters']};passages={x['id']:x for x in w['passages']};books=w['books'];canon=lambda t:''.join(c.casefold() for c in unicodedata.normalize('NFKC',t) if c.isalnum())
levels=['A1','A2','B1','B2','C1','C2'];oldCount=len(passages);oldQuestions=sum(len(x['questions']) for x in passages.values());newExcerpts=json.loads((r/'literary70_excerpts.json').read_text());excerpts={x['id']:x for x in newExcerpts};new=[];allTexts=[(x['id'],canon(x['text'])) for x in passages.values()];current=None;added=collections.Counter();questionTypes=collections.Counter()
# Keep historical availability keys intact. New questions are for explicit Literary English practice.
# For C2, the literature module is the unlock reference for prose; it does not put non-Austen prose into the Austen microlesson.
# A2 reading assignments match a situation in the extract.
a2={'christmas':'A2-12','littlewomen':'A2-26','treasure':'A2-04'}
def qrow(fields):
 assert len(fields)==7,fields
 ty,prompt,answer,d1,d2,d3,exp=fields
 choices=[answer,d1,d2,d3];assert all(x.strip() for x in fields) and len({x.casefold().strip() for x in choices})==4
 assert ty in {'comprehension','vocabulary','grammar','style','interpretation','evidence'}
 questionTypes[ty]+=1
 return {'type':ty,'prompt':prompt,'answer':answer,'choices':choices,'explain':exp,'ww70PracticeOnly':True}
for line in (r/'literary70_new.tsv').read_text().splitlines():
 if not line.strip():continue
 if line.startswith('# '):
  book,page,level,_,_=line[2:].split('|');pid=f'v70-{book}-{int(page):03d}';x=copy.deepcopy(excerpts[pid]);assert x['book']==book and x['level']==level and book in books and pid not in passages and len(x['text'].split())>=10
  text=canon(x['text']);assert not any(text==t or (min(len(text),len(t))>=100 and (text in t or t in text)) for _,t in allTexts),(pid,[(i,t[:80]) for i,t in allTexts if text==t or (min(len(text),len(t))>=100 and (text in t or t in text))]);allTexts.append((pid,text))
  x['cid']=a2[book] if level=='A2' else {'B1':'B1-36','B2':'B2-47','C1':'C1-47','C2':'C2-47'}[level];assert cs[x['cid']]['level']==level
  x['questions']=[];x['ww70PracticeOnly']=True;new.append(x);current=x
 else:
  q=qrow(line.split('\t'));assert q['prompt'] not in {z['prompt'] for z in current['questions']};current['questions'].append(q);added[current['level']]+=1
assert len(new)==len(excerpts)==48 and all(3<=len(x['questions'])<=4 for x in new)
for line in (r/'literary70_existing.tsv').read_text().splitlines():
 pid,*fields=line.split('\t');x=passages[pid];q=qrow(fields);assert q['prompt'] not in {z['prompt'] for z in x['questions']};x['questions'].append(q);added[x['level']]+=1
w['passages'].extend(new)
# Exclude old off-theme literature from communication micro-lessons, not from explicit Literary English access.
# A chapter's historical availability key is preserved; saved question identifiers and unlock predicates are unchanged.
offtheme={'B2-09','C1-01','C2-01','C2-51'};excluded=[{'id':x['id'],'cid':x['cid'],'title':cs[x['cid']]['title'],'book':x['book'],'questions':sum(not q.get('ww70PracticeOnly') for q in x['questions'])} for x in passages.values() if x['cid'] in offtheme]
excludeIds=[x['id'] for x in excluded]
# Complete remaining dictionary reference entries without changing lexical identities or curriculum.
rows=list(csv.reader((r/'dictionary70.tsv').open(),delimiter='\t'));pairs={k:(en,es) for k,en,es in rows};lex=e['lexicon'];missing=[x for x in lex if not (x.get('example') and x.get('exampleEs'))];assert len(missing)==len(pairs)==231 and set(pairs)=={x['id'] for x in missing}
for x in missing:
 en,es=pairs[x['id']];assert x['de'].casefold().replace('’',"'") in en.casefold().replace('’',"'") and en.strip() and es.strip()
 if x.get('example'):x['ww70PreviousExampleEn']=x['example']
 if x.get('exampleEs'):x['ww70PreviousExampleEs']=x['exampleEs']
 x['example'],x['exampleEs']=en,es;x['ww70Example']='V70 · ejemplo bilingüe específico de la entrada de consulta'
 old=x.get('ww48Example')
 if isinstance(old,dict) and (old.get('en'),old.get('es'))!=(en,es):x['ww70PreviousArchive']=old;x['ww48Example']={'en':en,'es':es,'source':x['ww70Example']}
# Thematic audit of all linked sections. Discrepancies are candidates for targeted review, not automatic errors.
gs={g['id']:g for g in e['grammar']};ns=e['communicationNotes07'];cult=e['cultureNotes05'];sy={x['id']:x for x in e['syllabus']};notes=[];levelStats={};ambig=[];longExamples=[];originMismatches=[];missingReverse=[];badScenario=[];badGrammar=[];badCulture=[];badWordLevels=[];badSyllabus=[];crossLevel=[]
for c in e['chapters']:
 cid=c['id'];sc=e['ww39Content'].get(cid,{}).get('scenario',{});opts=sc.get('choices',[])
 if not sc.get('text') or not sc.get('prompt') or sc.get('answer') not in opts or len(set(opts))!=len(opts):badScenario.append(cid)
 if any(g not in gs for g in c['grammarIds']) or c['focusGrammar06'] not in c['grammarIds']:badGrammar.append(cid)
 if cid not in cult or cult[cid]['id']!=c['cultureId05'] or cult[cid]['level']!=c['level']:badCulture.append(cid)
 if cid not in sy or any(sy[cid][a]!=c[b] for a,b in [('title','title'),('level','level'),('area','area04'),('domain','domain04')]):badSyllabus.append(cid)
 for word in c['words']:
  if word['level']!=c['level']:badWordLevels.append([cid,word['id']])
  if word.get('topic')!=c['theme']:
   originMismatches.append({'cid':cid,'term':word['de'],'gloss':word['es'],'originTopic':word.get('topic'),'chapterTheme':c['theme'],'currentThemeListed':c['theme'] in word.get('topics',[])})
  if len(word['example'].split())>45:longExamples.append({'cid':cid,'term':word['de'],'words':len(word['example'].split()),'example':word['example']})
 for z in c.get('communication07',[]):
  if z not in ns or cid not in ns[z]['chapters']:missingReverse.append([cid,z])
for nid,note in ns.items():
 for cid in note['chapters']:
  if cid not in cs or nid not in cs[cid]['communication07']:missingReverse.append([cid,nid])
  elif note['level']!=cs[cid]['level']:crossLevel.append({'note':nid,'noteLevel':note['level'],'chapter':cid})
for g in gs.values():
 d=collections.defaultdict(set)
 for q in g['questions']:
  d[q[0]].add(q[1]);assert len(q)>=3 and len(set(q[1:]))==len(q[1:])
 for prompt,answers in d.items():
  if len(answers)>1:ambig.append({'id':g['id'],'level':g['level'],'prompt':prompt,'answers':sorted(answers)})
for l in levels:
 ch=[c for c in cs.values() if c['level']==l];words=[x for c in ch for x in c['words']];levelStats[l]={'chapters':len(ch),'lexicalOccurrences':len(words),'bilingualExamples':sum(bool(x.get('example') and x.get('exampleEs')) for x in words),'grammarCards':sum(g['level']==l for g in gs.values()),'grammarQuestions':sum(len(g['questions']) for g in gs.values() if g['level']==l),'ambiguousPromptGroups':sum(x['level']==l for x in ambig),'literaryQuestionsAdded':added[l],'literaryQuestionsAfter':sum(len(x['questions']) for x in w['passages'] if x['level']==l)}
assert not any([badScenario,badGrammar,badCulture,badWordLevels,badSyllabus,missingReverse])
report={'scope':'Automated coverage/relationship checks across all 326 fascicles and targeted manual thematic review of Literary English. Not an exhaustive linguistic, MCER or factual certification.','levels':levelStats,'literary':{'books':len(books),'passagesBefore':oldCount,'passagesAfter':len(w['passages']),'questionsBefore':oldQuestions,'questionsAfter':sum(len(x['questions']) for x in w['passages']),'newPassages':len(new),'newQuestionsOnNewPassages':sum(len(x['questions']) for x in new),'newQuestionsOnExistingPassages':sum(added.values())-sum(len(x['questions']) for x in new),'newQuestionTypes':dict(questionTypes),'sourceBooks':len({x['book'] for x in new}),'newQuestionsPracticeOnly':sum(added.values()),'legacyPassagesExcludedFromCommunicationMicroLessons':len(excluded),'legacyQuestionsExcludedFromCommunicationMicroLessons':sum(x['questions'] for x in excluded),'oldAccessKeysUnchanged':True},'dictionary':{'before':len(lex)-len(missing),'after':sum(bool(x.get('example') and x.get('exampleEs')) for x in lex),'total':len(lex),'new':len(missing),'byPOS':dict(collections.Counter(x['pos'] for x in missing))},'checks':{'scenarioErrors':badScenario,'grammarLinkErrors':badGrammar,'cultureLinkErrors':badCulture,'wordLevelErrors':badWordLevels,'syllabusErrors':badSyllabus,'contextLinkErrors':missingReverse,'contextNotes':len(ns),'cultureNotes':len(cult),'specialisedTracks':len(e['tracks04']),'adventures':e['ww53']['audit']['adventures'],'gameChapters':e['ww53']['audit']['chapters'],'gameMainChallenges':e['ww53']['audit']['main_challenges'],'gameRecoveryChallenges':e['ww53']['audit']['optional_recovery_challenges']},'candidates':{'differentOriginTopic':len(originMismatches),'differentOriginTopicWithCurrentThemeListed':sum(x['currentThemeListed'] for x in originMismatches),'crossLevelContextLinks':len(crossLevel),'ambiguousPromptGroups':len(ambig),'examplesOver45Words':len(longExamples)},'legacyLiteraryExcluded':excluded,'ambiguousPrompts':ambig,'longExamples':longExamples,'crossLevelContextLinks':crossLevel,'originTopicExamples':originMismatches[:100]}
# Report is external, only concise practice scope markers are added to runtime.
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
old='const en46QuestionRows=[];';assert s.count(old)==1;s=s.replace(old,old+'\nconst ww70LegacyLiteraryPracticeOnly=new Set('+json.dumps(excludeIds,separators=(',',':'))+');')
old='ww46Passage:p.id,ww46Book:p.book,ww46Source:';assert s.count(old)==1;s=s.replace(old,'ww46Passage:p.id,ww46Book:p.book,ww70PracticeOnly:!!(p.ww70PracticeOnly||x.ww70PracticeOnly||ww70LegacyLiteraryPracticeOnly.has(p.id)),ww46Source:')
old='const q=shuffle(en46ByChapter.get(c.id).slice());';assert s.count(old)==1;s=s.replace(old,'const q=shuffle(en46ByChapter.get(c.id).filter(x=>!x.ww70PracticeOnly));')
# Multiple historic lesson wrappers use the catalogue dynamically; limit the filter to lesson generation.
# Explicit review continues to see all rows. Use a scoped try/finally so an exception cannot leak the filter.
marker='var en31GapReady=true;';assert s.count(marker)==1
scope=(r/'literary70_scope.js').read_text();s=s.replace(marker,scope+'\n'+marker)
# The exam eligibility layer must likewise not pull optional literary practice into a curriculum test.
old='function ww57AdditionalIssue(q,c){const skill=ww57AssessSkill(q,c);';assert s.count(old)==1;s=s.replace(old,'function ww57AdditionalIssue(q,c){if(q?.ww70PracticeOnly)return \'optional-literary-practice\';const skill=ww57AssessSkill(q,c);')
s=s.replace('WortWald English 69','WortWald English 70');(r/'WortWald_English_70.html').write_text(s)
t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 70');old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t
t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}")
(p/'WortWald_English_70_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
(r/'audit70.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in report.items() if k not in ('legacyLiteraryExcluded','ambiguousPrompts','longExamples','crossLevelContextLinks','originTopicExamples')},ensure_ascii=False,indent=2))
