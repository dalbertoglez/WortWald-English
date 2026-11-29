"""Targeted grammar repairs. Keep question array order; avoid mass semantic substitutions."""
import collections,re,copy

def repair_grammar(e):
 stats=collections.Counter();details=[];collisions={};total=0
 # Specific corrupted imperative rows checked against the original data.
 imperative={31:('Walk to the station.','walk'),32:('Work at the office.','work'),34:('Write a letter.','write'),35:('Read the newspaper.','read'),40:('Drive to work.','drive'),45:('Try a new recipe.','try'),46:('Write your name here.','write'),47:('Study English.','study'),48:('Work in this room.','work')}
 forms={'walk':['Walk','Walks','Walked','Walking'],'work':['Work','Works','Worked','Working'],'write':['Write','Writes','Wrote','Writing'],'read':['Read','Reads','Reading','To read'],'drive':['Drive','Drives','Drove','Driving'],'try':['Try','Tries','Tried','Trying'],'study':['Study','Studies','Studied','Studying']}
 def repair(g,i,q):
  p,a,*opts=q;gid=g['id'];out=list(q);reason=None
  if gid=='indef-one' and re.search(r'Give me the other ___\.',p):
   plural=bool(re.search(r'\bthese\b',p));sing=bool(re.search(r'\bthis\b',p));
   if plural or sing:
    expected='ones' if plural else 'one';reason='wrong-one-ones-answer' if a!=expected else 'one-ones-explicit-number';out=['Sustituye el sustantivo en '+('plural' if plural else 'singular')+': '+p,expected,'one' if plural else 'ones','it']
  elif gid=='indef-one' and p in ['These shoes are too new. Have you got larger ___?','These shoes are too old. Have you got larger ___?']:
   reason='natural-context';out=[p.replace('too new','too small').replace('too old','too small').replace('larger','bigger' if 'new' in p else 'larger'),'ones','one','it']
  elif gid=='imperative' and i in imperative:
   text,verb=imperative[i];reason='mismatched-imperative';out=['Give an instruction using '+verb+': ___'+text[len(verb):],*forms[verb]]
  elif gid in ('quantifiers','some-any') and re.match(r'^We have no ___ (?:left|returned|arrived)\. Choose the correct (?:question|request)\.',p):
   m=re.fullmatch(r'Is there any (.+)\?',a)
   if m:reason='missing-context';out=['Choose the grammatical question about '+m[1]+'.',a,*opts]
  elif gid=='some-any' and p=="We haven't got ___ bread returned.":reason='natural-context';out=["We haven't got ___ bread left. (neutral negative)",a,*opts]
  elif gid=='some-any' and p=='Would you enjoy ___ tea? (a friendly offer)':reason='natural-context';out=['Would you like ___ tea? (a friendly offer)',a,*opts]
  elif gid=='adjective-ed-ing' and re.fullmatch(r'The .+ made me feel ___\.',p):
   base={'bored':'bore','interested':'interest','excited':'excite','confused':'confuse'}.get(a)
   if base:reason='adjective-lexical-hint';out=[p+' (adjective from '+base+')',a,*opts]
  elif gid=='adjective-ed-ing' and p=='The long wait made us feel ___.':reason='adjective-lexical-hint';out=[p+' (adjective from bore)','bored','boring','bore']
  # Explicit verb cue in generated conjugation questions; extract lemma from the already-present bare form.
  elif '___' in p and not re.search(r'\(verb:|\([a-z]+\)$',p):
   base=None
   if gid in ('continuous','past-progressive') and re.search(r'\((?:present|past) continuous\)',p):
    cand=[x.split(' ',1)[1] for x in opts if re.fullmatch(r'(?:am|is|are|was|were) [a-z]+',x) and not x.endswith('ing')]
    if len(cand)==1:base=cand[0]
   elif gid=='continuous-spell' and '(use the -ing form)' in p and opts and re.fullmatch('[a-z]+',opts[0]) and a.endswith('ing'):base=opts[0]
   elif gid=='perfect' and '(present perfect)' in p:
    cand=[x[8:] for x in opts if re.fullmatch(r'have to [a-z]+',x)]
    if len(cand)==1:base=cand[0]
   elif gid in ('future-decisions','modal-core','used-to','negation-aux'):
    m=re.fullmatch(r'(?:will|may|might|must|can|could|should|used to|don\'t|doesn\'t|do not|does not) ([a-z]+)',a)
    if m and (('use will' in p and gid=='future-decisions') or ('modal construction' in p and gid=='modal-core') or ('Former habit' in p and gid=='used-to') or ('present simple negative' in p and gid=='negation-aux')):base=m[1]
   elif gid=='frequency' and p.startswith('Use neutral position for often:'):
    # The supplied Spanish cue describes the meaning; do not expose the inflected target.
    if re.fullmatch(r'often [a-z]+',a) and re.search(r'\b(?:I|you|we|they|students|team members)\b',p,re.I):base=a.split()[1]
   if base and re.fullmatch('[a-z]+',base) and base not in ('be','is','are','was','were','am') and base.casefold()!=a.casefold():
    reason='explicit-verb-cue';out=[p+' (verb: '+base+')',a,*opts]
  if reason and out!=q:stats[reason]+=1;details.append({'grammar':gid,'index':i,'reason':reason,'before':q,'after':out})
  return out
 for g in e['grammar']:
  if g['level'] not in ('A1','A2'):continue
  total+=len(g['questions']);groups=collections.defaultdict(list)
  for i,q in enumerate(g['questions']):groups[q[0].strip().casefold()].append(q[1]);
  n=sum(len(v)>1 and len(set(v))>1 for v in groups.values());
  if n:collisions[g['id']]=n
  old=g['questions'];new=[repair(g,i,q) for i,q in enumerate(old)];g['questions']=new
  # Update identical standalone quiz/gap when a row was repaired, avoiding ambiguous mappings.
  for key in ('quiz','gap'):
   for i,q in enumerate(old):
    if g.get(key)==q and new[i]!=q:g[key]=copy.deepcopy(new[i]);break
  # Preserve original explanation entries for other consumers, add exact corrected prompts.
  exp=g.get('explanations03',{})
  if isinstance(exp,dict):
   for a,b in zip(old,new):
    if a!=b and a[0] in exp:
     exp[b[0]]=g['intro'] if a[1]!=b[1] else exp[a[0]]
 return {'totalQuestions':total,'samePromptDifferentAnswerGroups':sum(collisions.values()),'groupsByCard':collisions,'repairs':dict(stats),'details':details}
