from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build62.py')],check=True);s=(r/'WortWald_English_62.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);notes=e['communicationNotes07'];before=copy.deepcopy(notes);counts=collections.Counter();items=[]
# Preserve original expressions and question indices. Separate repetitive metalinguistic drills from the contextual reader.
meta=re.compile(r'^(?:What does [“"].+?[”"] mean\?|How do you say [“"].+?[”"] in English\?|Could you clarify what [“"].+?[”"] means in this context\?|Could you give me an example of [“"].+?[”"]\?)$',re.I)
for id,v in notes.items():
 assert v['id']==id and v['phraseCount']==sum(len(g['phrases']) for g in v['groups'])
 assert all(q['answer'] in q['options'] and len(q['options'])==len(set(q['options'])) for q in v['questions'])
 if not v['explanation'] or not v['explanation'][0].startswith('Esta ficha aplica'):continue
 generic=[x for x in v['explanation'] if x.startswith(('Esta ficha aplica','Diálogo de aclaración:'))];v['explanation']=[x for x in v['explanation'] if x not in generic];assert v['explanation'];counts['templateNotes']+=1;counts['removedTemplateParagraphs']+=len(generic)
 phrases=[x for g in v['groups'] for x in g['phrases'] if meta.fullmatch(x['en'])];answers={x[k] for x in phrases for k in ('en','es')};qidx=[i for i,q in enumerate(v['questions']) if q['answer'] in answers];v['ww63']={'clarificationPhrases':[x['en'] for x in phrases],'clarificationQuestions':qidx};counts['clarificationPhraseOccurrences']+=len(phrases);counts['clarificationQuestions']+=len(qidx)
for row in (r/'context63_titles.tsv').read_text().splitlines():
 cid,title=row.split('\t');v=notes['own13-'+cid];assert v['titleEs'].startswith('Aplicación comunicativa · ');v['titleEs']=title;counts['spanishTitles']+=1
for row in (r/'context63_dialogues.tsv').read_text().splitlines():
 cid,situation,aen,aes,ben,bes,wrong1,wrong2,explanation=row.split('\t');id='own13-'+cid;v=notes[id];assert not v.get('ww63',{}).get('dialogue') and len({ben,wrong1,wrong2})==3
 turns=[{'en':aen,'es':aes},{'en':ben,'es':bes}];m=v.setdefault('ww63',{});m['dialogue']={'situation':situation,'turns':turns,'explanation':explanation};v['groups'].append({'title':'Dialogue · En situación','phrases':turns,'ww63Dialogue':True});v['phraseCount']+=2
 # Existing indices remain stable. New questions are presented before legacy drills in the reader.
 v['questions'].append({'prompt':f'{situation}. ¿Qué respuesta encaja mejor? «{aen}»','answer':ben,'options':[ben,wrong1,wrong2],'explain':explanation,'ww63':True});counts['dialogues']+=1;counts['newQuestions']+=1;counts['newPhraseOccurrences']+=2;items.append({'id':id,'level':v['level'],'situation':situation})
for id,v in notes.items():
 b=before[id];assert v['id']==b['id'] and v['chapters']==b['chapters'] and v['groups'][:len(b['groups'])]==b['groups'] and v['questions'][:len(b['questions'])]==b['questions'];assert v['phraseCount']==sum(len(g['phrases']) for g in v['groups'])
# Replace original context reader and library (all event identifiers are kept).
start=s.index('function en07Article(');end=s.index('function en07Nav()',start);js=(r/'context63_ui.js').read_text().replace('const primary=n.groups.map','const primary=n.groups.filter(g=>!g.ww63Dialogue).map');s=s[:start]+js+'\n'+s[end:]
# In preparation and new question generation, prioritise contextual expressions; keep all old material in the library and saved queues.
helper='''function ww63PrimaryGroups(n){const m=new Set(n.ww63?.clarificationPhrases||[]);const groups=n.groups.map(g=>({...g,phrases:g.phrases.filter(p=>!m.has(p.en))})).filter(g=>g.phrases.length);return groups.flatMap(g=>g.phrases).length>=3?groups.sort((a,b)=>Number(!!b.ww63Dialogue)-Number(!!a.ww63Dialogue)):n.groups;}
function ww63PrimaryQuestions(n){const skip=new Set(n.ww63?.clarificationQuestions||[]);const qs=n.questions.filter((q,i)=>!skip.has(i));return qs.length>=3?qs:n.questions;}
'''
s=s.replace('function ww63Tags(n)',helper+'function ww63Tags(n)',1)
old="for(const q of n.questions)add({kind:'choice',cat:'Practical English · '+n.title,prompt:q.prompt,answer:q.answer,choices:shuffle(q.options),skill:'reading',enCommunication07:id,explain:'Consulta el frasario: '+n.titleEs});";new="for(const q of ww63PrimaryQuestions(n))add({kind:'choice',cat:'Practical English · '+n.title,prompt:q.prompt,answer:q.answer,choices:shuffle(q.options),skill:'reading',enCommunication07:id,explain:q.explain||'Consulta el frasario: '+n.titleEs});";assert s.count(old)==1;s=s.replace(old,new)
old='const ps=n.groups.flatMap(g=>g.phrases);for(const p of ps)';assert s.count(old)==1;s=s.replace(old,'const ps=ww63PrimaryGroups(n).flatMap(g=>g.phrases);for(const p of ps)')
old='for(const p of n.groups.flatMap(g=>g.phrases)){if(!p.en||!p.es';assert s.count(old)==1;s=s.replace(old,'for(const p of ww63PrimaryGroups(n).flatMap(g=>g.phrases)){if(!p.en||!p.es')
old='const groups=(n.groups||[]).slice(0,2);';assert s.count(old)==1;s=s.replace(old,'const groups=ww63PrimaryGroups(n).slice(0,2);')
# Include the authored explanation in the already existing self-test handler, and preserve the original response logic.
old="(ok?'Correct! ':'Not quite. ')+q.answer;return;";assert s.count(old)==1;s=s.replace(old,"(ok?'Correct! ':'Not quite. ')+q.answer+(q.explain?' — '+q.explain:'');return;")
# Remove only the obsolete cultural filter layer; retain the V62 filter and the atlas wrapper.
start=s.index("let en13Country='Todos';");end=s.index('\n',start);assert 'País o región' in s[start:end];s=s[:start]+'// V63: the V62 territory filter is the sole geographical filter. Atlas retained.'+s[end:]
s=s.replace('WortWald English 62','WortWald English 63')
marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,"WWEnglish.v63={version:63,note:id=>JSON.parse(JSON.stringify(en07Notes[id])),article:(id,mode)=>en07Article(id,mode),primary:id=>ww63PrimaryQuestions(en07Notes[id])};\n"+marker)
a=s.index('const EN=')+9;_,n=json.JSONDecoder().raw_decode(s[a:]);s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
s=s.replace('</head>','<style id="ww63-context-style">'+(r/'context63_style.css').read_text()+'</style>\n</head>',1)
report={'scope':'Structural audit of every note; targeted original bilingual dialogues and questions, not a manual review of each legacy phrase or question. Clarification drills retained as optional reference, excluded from new generation where at least three alternatives exist.','notes':len(notes),'questionsBefore':sum(len(v['questions']) for v in before.values()),'questionsAfter':sum(len(v['questions']) for v in notes.values()),'phrasesBefore':sum(v['phraseCount'] for v in before.values()),'phrasesAfter':sum(v['phraseCount'] for v in notes.values()),'stats':dict(counts),'newDialoguesByLevel':dict(collections.Counter(x['level'] for x in items)),'noQuestionsBefore':sum(not v['questions'] for v in before.values()),'noQuestionsAfter':sum(not v['questions'] for v in notes.values()),'items':items,'clarificationNotes':[{'id':k,'phrases':len(v['ww63']['clarificationPhrases']),'questions':len(v['ww63']['clarificationQuestions'])} for k,v in notes.items() if 'clarificationPhrases' in v.get('ww63',{})]}
(r/'audit63.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(r/'WortWald_English_63.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 63');(p/'WortWald_English_63_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));print({k:v for k,v in report.items() if k not in ('items','clarificationNotes')})
