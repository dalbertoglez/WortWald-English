"""Append V56 literature, preserving V55 question IDs and unrelated data."""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text(encoding='utf-8');m=re.search(r'const payload="([^"]+)"',s)
 if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
else:
 subprocess.run([sys.executable,str(r/'build55.py')],check=True)
 s=(r/'WortWald_English_55.html').read_text(encoding='utf-8')
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);w=e['ww46'];data=json.loads((r/'literary56.json').read_text());before=len(w['passages']);oldq=sum(len(x['questions']) for x in w['passages']);oldbooks=len(w['books']);oldids={x['id'] for x in w['passages']};normalize=lambda t:' '.join(t.casefold().split());oldtexts={normalize(x['text']) for x in w['passages']};chapters={c['id']:c for c in e['chapters']}
for k,v in data['books'].items():
 if k not in w['books']:w['books'][k]=v
for x in data['passages']:
 assert x['id'] not in oldids and normalize(x['text']) not in oldtexts
 assert x['book'] in w['books'] and chapters[x['cid']]['level']==x['level']
 assert len(x['questions'])==3
 for q in x['questions']:assert len(q['choices'])==len(set(q['choices']))==4 and q['answer'] in q['choices'] and q['explain']
 oldids.add(x['id']);oldtexts.add(normalize(x['text']));w['passages'].append(x)
e['ww56']={'newPassages':len(data['passages']),'newQuestions':sum(len(x['questions']) for x in data['passages']),'totalPassages':len(w['passages']),'totalQuestions':sum(len(x['questions']) for x in w['passages']),'newBooks':len(w['books'])-oldbooks,'totalBooks':len(w['books']),'sourceBooks':len(data['books']),'excluded':data['excluded'],'sourceNote':data['sourceNote'],'levels':dict(collections.Counter(x['level'] for x in data['passages']))}
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
s=s.replace('WortWald English 55','WortWald English 56');marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,(r/'ui56.js').read_text()+'\n'+marker);assert s.count('</head>')==1;s=s.replace('</head>','<style id="ww56-library-style">'+(r/'style56.css').read_text()+'</style></head>',1)
(r/'WortWald_English_56.html').write_text(s,encoding='utf-8');t=(r/'compact_template.html').read_text(encoding='utf-8').replace('WortWald English 32','WortWald English 56');compact=p/'WortWald_English_56_COMPACTO.html';compact.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()),encoding='utf-8');print(e['ww56'],flush=True)
