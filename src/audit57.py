"""Static structural audit of the full embedded V56/V57 content; not a CEFR certification."""
from pathlib import Path
import base64,gzip,re,json,collections,sys,unicodedata
p=Path(__file__).resolve().parent
path=Path(sys.argv[1]) if len(sys.argv)>1 else p/'WortWald_English_57.html'
s=path.read_text();m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);norm=lambda x:' '.join(unicodedata.normalize('NFC',str(x)).casefold().replace('’',"'").replace('“','"').replace('”','"').split())
levels=['A1','A2','B1','B2','C1','C2'];gids={x['id']:x for x in e['grammar']};cids={c['id']:c for c in e['chapters']};grammar_refs=[];word_counts=collections.Counter();words_by_gloss=collections.defaultdict(set);words_ambiguous=collections.Counter();word_ids=collections.Counter();qcounts=collections.Counter();flags=collections.Counter();examples=collections.defaultdict(list);above=collections.Counter();num=0
for c in e['chapters']:
 word_counts[c['level']]+=len(c['words']);
 for w in c['words']:
  word_ids[w['id']]+=1;words_by_gloss[norm(w['es'])].add(norm(w['de']))
 for gid in c['grammarIds']:
  if gid not in gids:grammar_refs.append([c['id'],gid,'missing'])
  elif gids[gid].get('level') in levels and levels.index(gids[gid]['level'])>levels.index(c['level']):above[c['level']]+=1;grammar_refs.append([c['id'],gid,gids[gid]['level']])
for c in e['chapters']:
 for w in c['words']:
  if len(words_by_gloss[norm(w['es'])])>1:words_ambiguous[c['level']]+=1
# Recursively inspect explicitly stored multiple-choice questions and typed question objects.
def flag(reason,path,q):
 flags[reason]+=1
 if len(examples[reason])<30:examples[reason].append({'path':path,'prompt':str(q.get('prompt',q.get('question','')))[:240],'answer':str(q.get('answer'))[:160]})
def walk(obj,path,lev=None):
 global num
 if isinstance(obj,dict):
  l=obj.get('level',lev)
  if l not in levels:l=lev
  if 'answer' in obj and ('prompt' in obj or 'question' in obj or 'q' in obj):
   num+=1;qcounts[l or 'sin nivel explícito']+=1
   choices=obj.get('choices',obj.get('options'))
   if isinstance(choices,list) and choices and all(isinstance(z,str) for z in choices) and isinstance(obj['answer'],str):
    z=[norm(x) for x in choices]
    if len(set(z))!=len(z):flag('duplicate_normalized_choices',path,obj)
    if norm(obj['answer']) not in z:flag('answer_not_in_choices',path,obj)
   if obj['answer'] is None or obj['answer']=='':flag('empty_answer',path,obj)
   t=' '.join(str(obj.get(k,'')) for k in ('answer','prompt','audio','text','scene','source'))
   if l=='A1' and re.search(r'\b(?:may|might|must|could|should|would) have (?:been|[a-z]+ed|eaten|gone|seen|done|taken|had|made|left|written|read|come|got)\b',t,re.I):flag('A1_modal_perfect_candidate',path,obj)
   if re.search(r'which (?:word|expression|term) appears in (?:their|the|his|her) notes|tiene una actividad\s*\(|it is reported that (?:i|you|we|they) has\b',t,re.I):flag('template_candidate',path,obj)
  for k,v in obj.items():
   if k in ('art','story07Original','reading09Archive','ww47PreviousExample','ww37OriginalWords'):continue
   if isinstance(v,(dict,list)):walk(v,path+'/'+str(k),l)
 elif isinstance(obj,list):
  for i,v in enumerate(obj):
   if isinstance(v,(dict,list)):walk(v,path+'/'+str(i),lev)
walk(e,'EN')
r={'scope':'Static audit of the stored EN payload, excluding art and archived original texts. Runtime-generated questions are filtered separately by assessment57.js. Flags are candidates for review, not confirmed linguistic errors.', 'chapters':len(cids),'grammar_cards':len(gids),'chapter_word_entries':sum(word_counts.values()),'word_entries_by_level':dict(word_counts),'word_entries_with_shared_spanish_gloss':dict(words_ambiguous),'distinct_spanish_glosses_with_multiple_english_forms':sum(len(v)>1 for v in words_by_gloss.values()),'explicit_question_objects':num,'explicit_questions_by_level':dict(qcounts),'flag_counts':dict(flags),'flag_examples':dict(examples),'grammar_ref_candidates':grammar_refs,'grammar_refs_above_chapter_level':dict(above),'literary':e['ww56'],'notes':['Shared Spanish gloss may be true synonymy, spelling variant, multiple meanings, or ambiguity; no automatic equivalence is inferred.','Archive questions remain unchanged; validation applies when questions are drawn for new exams.','CEFR labels and naturalness require manual review.']}
(p/'audit57.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in r.items() if k not in ('flag_examples','grammar_ref_candidates')},ensure_ascii=False,indent=2))
