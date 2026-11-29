from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy,hashlib
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build59.py')],check=True);s=(r/'WortWald_English_59.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);before=copy.deepcopy(e);levels=('B1','B2','C1','C2');C=[c for c in e['chapters'] if c['level'] in levels];by={c['id']:c for c in C};G=[g for g in e['grammar'] if g['level'] in levels];stats=collections.Counter();details=[];progress=[]
nums='two|three|four|five|six|seven|eight|nine|ten';months='january|february|march|april|june|july|august|september|october|november|december'
# Known generated substitutions: narrow replacements by card and context.
for g in G:
 gid=g['id'];old=g['questions'];new=[]
 for i,q in enumerate(old):
  out=q.copy();reasons=[]
  def fix(pattern,replacement,reason,where=None):
   nonlocal_dummy=None
   for j in (range(len(out)) if where is None else where):
    z=re.sub(pattern,replacement,out[j]);
    if z!=out[j]:out[j]=z;reasons.append(reason)
  if gid in ('scope','quantifier-scope','syntax-scope-neg'):
   fix(r'\bat least (?:'+nums+r')(?= (?:was not approved|proposal was not accepted|sample failed))','at least one','quantifier-logic')
   if gid=='scope':fix('Only Ruby contacted','Only Ruby called','incomplete-verb')
  if gid in ('punctuation-clause','punctuation-colon'):fix(r'\b(?:three|four|five|six|seven|eight|nine|ten|one) independent clauses','two independent clauses','clause-count',[0])
  if gid in ('syntax-possibility','implicature'):
   fix(r'\b(?:'+months+r')(?= be contaminated| indirectly request)','may','modal-corruption')
  if gid=='fronting':fix(r'\ba old comment\b','an old comment','article',[0]);fix(r'That question we can (?:reply|response)\.','That question we can answer.','verb-complement')
  if gid=='reporting-passive':fix(r'\b(I|we|they) has completed\b',r'\1 have completed','agreement',[0])
  # Explicit lexical cues for generated clozes; no broad synonym matching.
  prompt,ans,*opts=out
  if '___' in prompt and '(verb:' not in prompt and not prompt.startswith(('Choose the pair','Reconstruye','En ')) and not re.search(r'\([a-z]+\)$',prompt):
   base=None;extra=None
   if gid in ('inversion','negative-inversion') and re.search(r'\((?:past simple|present perfect) inversion\)',prompt):
    m=re.fullmatch(r'did (.+) ([a-z]+)',ans)
    if m:extra='subject: '+m[1]+'; verb: '+m[2]
    else:
     m=re.fullmatch(r'(?:has|have) (.+) ([a-z]+)',ans)
     if m:
      # past participle cue is intentionally identified as such, not presented as an infinitive
      extra='subject: '+m[1]+'; participle: '+m[2]
   elif gid in ('reporting-passive','verb-ing-perfect','verb-inf-perfect','subordinate-manner'):
    cand=[x[3:] for x in opts if re.fullmatch(r'to [a-z]+',x)]
    if len(cand)==1:base=cand[0]
   elif gid in ('subjunctive','mandative','causative-have','adjective-nominal') and re.fullmatch(r'[a-z]+',ans) and ans not in ('be','is','are','was','were','have','has','do','does','did') and any(x==ans+'s' or x=='to '+ans or x==ans+'ing' for x in opts):base=ans
   elif gid in ('syntax-anticipatory-object','for-to-clause','future-in-past','clause-whether-or','causative-have') and re.fullmatch(r'(?:whether to|would|to) [a-z]+',ans):base=ans.split()[-1]
   elif gid=='narrative' and re.fullmatch(r'was [a-z]+ing',ans):extra='activity: '+ans.split()[-1]
   if base:extra='verb: '+base
   if extra:out[0]+=' ('+extra+')';reasons.append('explicit-cue')
  if len(set(out[1:]))!=len(out[1:]):out=[out[0],*dict.fromkeys(out[1:])];reasons.append('duplicate-options')
  if out!=q:details.append({'card':gid,'index':i,'reasons':sorted(set(reasons)),'before':q,'after':out});stats.update(set(reasons))
  new.append(out)
 g['questions']=new
 for k in ('quiz','gap'):
  for x,y in zip(old,new):
   if g.get(k)==x and x!=y:g[k]=copy.deepcopy(y);break
 ex=g.get('explanations03',{})
 if isinstance(ex,dict):
  for x,y in zip(old,new):
   if x!=y and x[0] in ex:ex[y[0]]=g['intro'] if x[1]!=y[1] else ex[x[0]]
# Add independently authored C2 questions (append, never renumber earlier questions).
gmap={g['id']:g for g in G};added=[]
for line in (r/'grammar60.tsv').read_text().splitlines():
 gid,*q=line.split('\t');g=gmap[gid];assert g['level'] in ('C1','C2') and len(q)==5 and len(set(q[1:]))==4;g['questions'].append(q);added.append(gid)
for c in C:
 if c['ww32']['newGrammar']!=c['ww33']['newGrammar'] or c['ww32']['reviewGrammar']!=c['ww33']['grammarReview']:
  c['ww32']['newGrammar']=list(c['ww33']['newGrammar']);c['ww32']['reviewGrammar']=list(c['ww33']['grammarReview']);progress.append(c['id'])
contexts={}
for line in (r/'contexts60.tsv').read_text().splitlines():
 cid,reading,rq,ra,audio,aq,aa=line.split('\t');assert cid in by;qs=[]
 for kind,passage,prompt,answers in [('scene',reading,rq,ra),('listen',audio,aq,aa)]:
  choices=answers.split('|');assert len(set(choices))==4; q={'uid':f'ww60:{cid}:{kind}:1','cid':cid,'level':by[cid]['level'],'kind':kind,'cat':'Reading · Natural English' if kind=='scene' else 'Listening · Natural English','skill':'reading' if kind=='scene' else 'listening','prompt':prompt,'answer':choices[0],'choices':choices,'explain':'Respuesta: '+choices[0]+'. '+('Texto: ' if kind=='scene' else 'Transcripción: ')+passage,'ww60Authored':True,'ww58Authored':True,'ww42Original':True,'ww33Source':cid};q['scene' if kind=='scene' else 'audio']=passage
  if kind=='listen':q['speaker']=by[cid]['actor']
  qs.append(q)
 contexts[cid]=qs
# Use deliberately authored lexical examples, matching exact lemma and Spanish sense.
rows=[l.split('\t') for l in (r/'examples60.tsv').read_text().splitlines()];norm=lambda t:' '.join(str(t).casefold().split());lookup={(norm(x[0]),norm(x[1])):x for x in rows};lexchanges=[];matched=set()
def lexedit(w,cid=None):
 k=(norm(w['de']),norm(w['es']));row=lookup.get(k)
 if not row:return
 term,gloss,en,es,note,alt=row;matched.add(k);prev=[w.get('example',''),w.get('exampleEs','')];w['example']=en;w['exampleEs']=es;meta=w.setdefault('ww38',{});m=re.search(r'(?<!\w)'+re.escape(w['de'])+r'(?!\w)',en,re.I)
 if m:meta['span']=m.group();meta['authored']=True
 else:meta.pop('span',None);meta['authored']=False
 w['ww58Sense']={'note':note,'alternatives':alt.split('|') if alt else []};
 if cid:lexchanges.append({'chapter':cid,'term':term,'before':prev,'after':[en,es]})
for c in C:
 for w in c['words']:lexedit(w,c['id'])
 ws={w['id']:w for w in c['words'] if (norm(w['de']),norm(w['es'])) in lookup}
 for k in ('focus','support'):
  for x in c['ww32'].get(k,[]):
   if isinstance(x,dict) and x.get('id') in ws:w=ws[x['id']];x['example']=w['example'];x['translation']=w['exampleEs']
for w in e['lexicon']:
 if w.get('level') in levels:lexedit(w)
# Structural audit: ambiguity is a candidate, not an automatic synonym. Retain history.
report={'scope':'B1–C2 structural audit and targeted linguistic repairs; not a full manual review or official CEFR validation.','levels':{},'grammarRepairs':dict(stats),'changedQuestions':len(details),'addedAdvancedQuestions':len(added),'addedAdvancedCards':added,'contexts':list(contexts),'progressionFixes':progress,'lexicalRulesMatched':len(matched),'lexicalChanges':lexchanges,'grammarChanges':details,'unmatchedLexicalRules':[list(k) for k in lookup if k not in matched]}
for lv in levels:
 cs=[c for c in C if c['level']==lv];gs=[g for g in G if g['level']==lv];oldgs=[g for g in before['grammar'] if g['level']==lv];coll=lambda gs:sum(sum(len(v)>1 for v in d.values()) for g in gs for d in [collections.defaultdict(set)] if not [d[q[0]].add(q[1]) for q in []]) # replaced below
 def collisions(gs):
  res=[]
  for g in gs:
   d=collections.defaultdict(set)
   for q in g['questions']:d[q[0]].add(q[1])
   res.extend({'card':g['id'],'prompt':k,'answers':sorted(v)} for k,v in d.items() if len(v)>1)
  return res
 pending=collisions(gs);report['levels'][lv]={'chapters':len(cs),'lexicalEntries':sum(len(c['words']) for c in cs),'grammarCards':len(gs),'grammarQuestionsBefore':sum(len(g['questions']) for g in oldgs),'grammarQuestionsAfter':sum(len(g['questions']) for g in gs),'collisionGroupsBefore':len(collisions(oldgs)),'collisionGroupsAfter':len(pending),'collisionCandidates':pending,'missingDirectExamples':sum(not(w.get('example') and w.get('exampleEs')) for c in cs for w in c['words']),'withDirectOrExistingBilingualExample':sum(bool((w.get('example') and w.get('exampleEs')) or (w.get('ww48Example',{}).get('en') and w.get('ww48Example',{}).get('es'))) for c in cs for w in c['words'])}
for k in ('cultureNotes05','communicationNotes07','culture12','communicationCategories08','games','ww56'):assert before[k]==e[k]
for x,y in zip(before['chapters'],e['chapters']):
 assert x['id']==y['id'] and [w['id'] for w in x['words']]==[w['id'] for w in y['words']]
 for k in ('culture','cultureTitle','cultureId05','communication07','context04','ww33','grammarIds'):assert x.get(k)==y.get(k)
report['notesUnchanged']=True;e['ww60']={'version':60,'contexts':contexts,'senses':[x[:2]+x[4:6] for x in rows if (norm(x[0]),norm(x[1])) in matched]}
(r/'audit60.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];s=s.replace('WortWald English 59','WortWald English 60');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'pedagogy60.js').read_text()+'\n'+marker);(r/'WortWald_English_60.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 60');out=p/'WortWald_English_60_COMPACTO.html';out.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));print({k:v for k,v in report.items() if k not in ('levels','grammarChanges','lexicalChanges')});print({l:{k:v for k,v in x.items() if k!='collisionCandidates'} for l,x in report['levels'].items()})
