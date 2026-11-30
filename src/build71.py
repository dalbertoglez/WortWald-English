"""Alpha candidate: targeted thematic and reliability corrections over V70."""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,csv,copy
from technical71 import patch_html
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:s=Path(sys.argv[1]).read_text()
else:
 subprocess.run([sys.executable,str(r/'build70.py')],check=True);s=(r/'WortWald_English_70.html').read_text()
m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
assert 'WortWald English 70' in s
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);report={'grammarChanges':[],'shortExamples':[],'themeMembershipAdded':0,'dictionaryShortened':0,'dictionaryThemeMembershipAdded':0}
short={(c,w):(en,es) for c,w,en,es in csv.reader((r/'short71.tsv').open(),delimiter='\t')};assert len(short)==26
lexById={w['id']:w for w in e['lexicon']};seen=set();topics=collections.defaultdict(set)
for c in e['chapters']:
 for w in c['words']:
  # Retain original source topic and add actual chapter membership rather than rewriting the source.
  if c['theme'] not in w['topics']:
   w['topics'].append(c['theme']);report['themeMembershipAdded']+=1
  topics[w['id']].add(c['theme'])
  k=(c['id'],w['de'])
  if k not in short:continue
  en,es=short[k];assert len(w['example'].split())>45 and w['de'].casefold() in en.casefold();seen.add(k)
  prev=(w['example'],w['exampleEs']);w['example'],w['exampleEs']=en,es
  if isinstance(w.get('ww48Example'),dict) and (w['ww48Example'].get('en'),w['ww48Example'].get('es'))==prev:w['ww48Example']={**w['ww48Example'],'en':en,'es':es}
  d=lexById.get(w['id']);
  if d and (d['de'],d['es'],d['pos'])==(w['de'],w['es'],w['pos']) and (d.get('example'),d.get('exampleEs'))==prev:
   d['example'],d['exampleEs']=en,es
   if isinstance(d.get('ww48Example'),dict) and (d['ww48Example'].get('en'),d['ww48Example'].get('es'))==prev:d['ww48Example']={**d['ww48Example'],'en':en,'es':es}
   report['dictionaryShortened']+=1
  report['shortExamples'].append({'cid':c['id'],'id':w['id'],'term':w['de'],'before':prev,'after':[en,es]})
assert seen==set(short)
for d in e['lexicon']:
 for topic in sorted(topics.get(d['id'],set())):
  if topic not in d['topics']:d['topics'].append(topic);report['dictionaryThemeMembershipAdded']+=1
# Only confirmed prompt corruption, never change the answer or distractor positions.
for g in e['grammar']:
 for i,q in enumerate(g['questions']):
  old=q[0];new=old
  if g['id'] in ('hedging','hedge-evidence','amount-number'):
   if g['id']=='amount-number':new=re.sub(r'\bA old ___ of','A large ___ of',new)
   else:new=re.sub(r'\b([Aa]) old\b',lambda m:m[1]+'n old',new)
  if g['id']=='register' and 'Could you confirm receipt?' in q[1]:new=new.replace('Choose the most appropriate formal suggestion.','Choose the most appropriate formal request.')
  if g['id']=='register-distance':new=re.sub(r'\ba interview\b','an interview',new)
  # The past simple row evaluates a particular action; clarify the intended verb.
  if g['id']=='past' and old=='Yesterday, the students ___ a ticket. (past simple)' and q[1] in ('bought','reserved'):
   new=old.replace('(past simple)',f"(past simple of {'buy' if q[1]=='bought' else 'reserve'})")
  if new!=old:q[0]=new;report['grammarChanges'].append({'card':g['id'],'index':i,'before':old,'after':new})
# Review candidates with same prompt: no answer from another variant appears as a distractor.
ambig=[];conflicts=[]
for g in e['grammar']:
 by=collections.defaultdict(list)
 for i,q in enumerate(g['questions']):by[q[0]].append((i,q))
 for prompt,rows in by.items():
  answers={q[1] for i,q in rows}
  if len(answers)>1:
   ambig.append([g['id'],prompt]);conflicts.extend([g['id'],i] for i,q in rows if answers.intersection(q[2:]))
report.update({'remainingSamePromptGroups':len(ambig),'crossVariantAnswerDistractorConflicts':conflicts,'crossLevelContextLinksKept':466,'curricularBilingualCoverage':sum(bool(w.get('example') and w.get('exampleEs')) for c in e['chapters'] for w in c['words']),'dictionaryBilingualCoverage':sum(bool(w.get('example') and w.get('exampleEs')) for w in e['lexicon']),'examplesOver45WordsRemaining':sum(len(w['example'].split())>45 for c in e['chapters'] for w in c['words'])})
assert not conflicts and report['curricularBilingualCoverage']==23960 and report['dictionaryBilingualCoverage']==18271
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];s=patch_html(s).replace('WortWald English 70','WortWald English 71');(r/'WortWald_English_71.html').write_text(s)
t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 71');old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t
t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}")
(p/'WortWald_English_71_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
(r/'audit71.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print({k:v if not isinstance(v,list) else len(v) for k,v in report.items()},flush=True)
