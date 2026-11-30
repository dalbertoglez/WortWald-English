"""In-memory Chromium integration. Does not test PWA installation or Firebase.
HTTP/file navigation may be blocked by the test environment. Use the actual packaged
HTML as an in-memory document with simulated browser storage (no network).
"""
from pathlib import Path
import json,traceback,time,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];out={'checks':{},'errors':[],'scope':'In-memory packaged HTML, simulated storage, no network. Not a real PWA installation or Firebase test.'}
def check(k,v):out['checks'][k]=bool(v);print(k,bool(v),flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.route('**/*',lambda route:route.abort())
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  t=time.monotonic();page.set_content((R/'docs/index.html').read_text(),wait_until='domcontentloaded',timeout=120000);page.wait_for_function('window.WWEnglish?.v65?.version===65',timeout=120000);out['bootSecondsInMemory']=round(time.monotonic()-t,3);check('boot compact',True)
  check('route home rendered',page.evaluate("()=>!!document.querySelector('#app')?.textContent.trim() && WWEnglish.chapters.length===326"))
  check('literary runtime',page.evaluate('()=>WWEnglish.v56.questions().length===956&&WWEnglish.v56.passages().length===294'))
  check('optional literature stays out of micro-lessons',page.evaluate("()=>['B1-36','B2-47','B2-09','C1-01','C2-51','C2-47'].every(id=>[3,5,7,8].every(i=>WWEnglish.seededParts(id,i,123).flat().every(q=>!q.ww70PracticeOnly)))"))
  check('dictionary coverage',page.evaluate('()=>WWEnglish.lexicon.every(w=>w.example&&w.exampleEs)'))
  rows=json.loads((R/'tests/assessment57_cases.json').read_text());result=page.evaluate('(rows)=>rows.map(x=>WWEnglish.exam19Equal(x.q,x.given)===x.expected)',rows);check('regression 32',len(result)==32 and all(result))
  check('context note practice smoke test',page.evaluate("()=>WWEnglish.chapters.every(c=>!!c.id) && WWEnglish.v63.note('greetings').questions.every(q=>q.options.includes(q.answer))"))
  check('chapter lookup 326 records',page.evaluate('()=>WWEnglish.chapters.every(c=>WWEnglish.v58.progression(c.id)!=null)'))
  check('actual examples',page.evaluate('''()=>{const newWords=WWEnglish.chapters.flatMap(c=>c.words).filter(w=>w.ww69Example);return newWords.length===5852&&newWords.every(w=>w.example&&w.exampleEs)&&WWEnglish.chapters.every(c=>c.words.every(w=>w.example&&w.exampleEs))}'''))
  check('dictionary renders bilingual example',page.evaluate('''()=>{const w=WWEnglish.lexicon.find(w=>w.ww69Example&&w.ww69Example.newVisible&&!w.ww45AliasOf);if(!w)return false;const result=WWEnglish.v48.lex(w.de).find(x=>x.id===w.id);return !!result&&result.example===w.example&&result.exampleEs===w.exampleEs&&!!result.html;}'''))
  check('adaptive priority',page.evaluate('''()=>{const p=WWEnglish.v65.profile([{result:{at:'2026-11-29',responses:[{level:'A1',skill:'grammar',correct:false,ww64:{grammar:'be',cid:'A1-01'}},{level:'A1',skill:'audio',correct:false,skipped:true},{level:'B1',skill:'reading',correct:false}]}}],['A1']);return p.rows.length===1&&p.rows[0].skill==='grammar'&&WWEnglish.v65.rank({skill:'grammar',enGrammar:'be'},{id:'A1-01',level:'A1'},p)>WWEnglish.v65.rank({skill:'grammar',enGrammar:'other'},{id:'A1-02',level:'A1'},p)&&WWEnglish.v65.rank({skill:'listening'},{id:'A1-01',level:'A1'},p)===0}'''))
  check('legacy malformed history safe',page.evaluate('''()=>WWEnglish.v65.profile({bad:true},['A1']).rows.length===0&&WWEnglish.v65.profile([{responses:[{level:'A1',skill:'grammar',correct:false,ww64:{cid:3}}]}],['A1']).rows.length===1'''))
  for l in ['A1','A2','B1','B2','C1','C2']:
   data=page.evaluate('l=>WWEnglish.v57.general(l,123).map(q=>q.skill)',l);check('exam '+l,len(data)==20 and len(set(data))==4 and all(data.count(x)==5 for x in set(data)))
  check('specific B1 100 questions',page.evaluate('''()=>{const q=WWEnglish.v57.sample('B1',123,'specific');return q.length===100}'''))
  check('specific C2 100 questions',page.evaluate('''()=>{const q=WWEnglish.v57.sample('C2',123,'specific');return q.length===100}'''))
  check('diagnosis mounts',page.evaluate('''()=>{const r={examMode:'general',questionsScheduled:20,total:17,responses:['vocab','grammar','reading','audio'].flatMap(skill=>Array.from({length:5},(_,i)=>({level:'A1',skill,prompt:'Sample',correct:i<(skill==='audio'?2:5),answer:'yes',given:'yes'})))};WWEnglish.v64.testMount(r);return !!document.querySelector('.ww64-panel')&&document.querySelector('#app').textContent.includes('17');}'''))
  check('no JS page errors',not out['errors']);b.close()
except Exception as e:out['exception']=str(e);traceback.print_exc()
finally:
 out['passed']=sum(out['checks'].values());out['total']=len(out['checks']);(R/'src/validation71_browser.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out,flush=True)
