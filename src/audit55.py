"""Structural literary-bank audit; not a substitute for editorial review."""
from pathlib import Path
import base64,collections,gzip,json,re,hashlib,sys
r=Path(__file__).resolve().parent
path=Path(sys.argv[1]) if len(sys.argv)>1 else r.parent/'docs/index.html'
s=path.read_text(encoding='utf-8'); m=re.search(r'const payload="([^"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
e,_=json.JSONDecoder().raw_decode(s[s.index('const EN=')+9:]); w=e['ww46']; ps=w['passages'];books=w['books'];chapters={c['id']:c for c in e['chapters']};qs=[(p,q) for p in ps for q in p['questions']]
normalize=lambda t:' '.join(t.casefold().split())
counts=lambda xs:dict(collections.Counter(xs))
dup=lambda xs:{k:v for k,v in counts(xs).items() if v>1}
issues=[]
for p in ps:
 if p['book'] not in books or p['cid'] not in chapters or chapters.get(p['cid'],{}).get('level')!=p['level']:issues.append([p['id'],'reference/level'])
 if not all(str(p.get(k,'')).strip() for k in ('text','section','spoilerReview')):issues.append([p['id'],'missing metadata'])
 for i,q in enumerate(p['questions']):
  if not all(str(q.get(k,'')).strip() for k in ('prompt','answer','explain','type')) or len(q['choices'])!=4 or len(set(map(normalize,q['choices'])))!=4 or q['answer'] not in q['choices']:issues.append([p['id'],i,'question structure'])
out={'works':len(books),'passages':len(ps),'questions':len(qs),'passages_by_book':counts(p['book'] for p in ps),'passages_by_level':counts(p['level'] for p in ps),'questions_by_level':counts(p['level'] for p,q in qs),'questions_by_type':counts(q['type'] for p,q in qs),'passages_by_question_count':counts(len(p['questions']) for p in ps),'missing_book_urls':[k for k,v in books.items() if not v.get('url')],'duplicate_passage_ids':dup(p['id'] for p in ps),'duplicate_normalized_texts':dup(normalize(p['text']) for p in ps),'duplicate_normalized_prompts':dup(normalize(q['prompt']) for p,q in qs),'structure_issues':issues,'answer_source_positions':counts(q['choices'].index(q['answer']) if q['answer'] in q['choices'] else -1 for p,q in qs),'bank_sha256':hashlib.sha256(json.dumps(w,ensure_ascii=False,sort_keys=True).encode()).hexdigest(),'scope':'Static structural checks; source order is not display order; no external source verification, pedagogical review or copyright clearance. No new books ZIP was received.'}
print(json.dumps(out,ensure_ascii=False,indent=2))
