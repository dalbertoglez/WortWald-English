from pathlib import Path
import json,traceback,time,os
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];out={'checks':{},'errors':[]}
def check(k,v):out['checks'][k]=bool(v);print(k,bool(v),flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.add_init_script('''(()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}})()''')
  t=time.monotonic();page.goto(os.getenv('WW65_TEST_URL',(R/'docs/index.html').as_uri()),wait_until='domcontentloaded',timeout=25000);page.wait_for_function('window.WWEnglish?.v65?.version===65',timeout=30000);out['bootSeconds']=round(time.monotonic()-t,3);check('boot',True)
  check('stats',page.evaluate('()=>WWEnglish.v65.stats().context.noQuestions===0&&WWEnglish.v65.stats().literary.afterQuestions===748'))
  check('literary runtime',page.evaluate('()=>WWEnglish.v56.questions().length===748&&WWEnglish.v56.passages().length===246'))
  rows=json.loads((R/'tests/assessment57_cases.json').read_text());result=page.evaluate('(rows)=>rows.map(x=>WWEnglish.exam19Equal(x.q,x.given)===x.expected)',rows);check('regression 32',len(result)==32 and all(result))
  check('all notes now have practice',page.evaluate('()=>Object.values(en07Notes).every(n=>n.questions.length&&n.questions.every(q=>q.options.includes(q.answer)))'))
  check('chapter lookup equivalence',page.evaluate('()=>chapters.every(c=>chapterById(c.id)===chapters.find(x=>x.id===c.id))'))
  check('adaptive priority',page.evaluate('''()=>{const p=WWEnglish.v65.profile([{result:{at:'2026-11-29',responses:[{level:'A1',skill:'grammar',correct:false,ww64:{grammar:'be',cid:'A1-01'}},{level:'A1',skill:'audio',correct:false,skipped:true},{level:'B1',skill:'reading',correct:false}]}}],['A1']);return p.rows.length===1&&p.rows[0].skill==='grammar'&&WWEnglish.v65.rank({skill:'grammar',enGrammar:'be'},{id:'A1-01',level:'A1'},p)>WWEnglish.v65.rank({skill:'grammar',enGrammar:'other'},{id:'A1-02',level:'A1'},p)&&WWEnglish.v65.rank({skill:'listening'},{id:'A1-01',level:'A1'},p)===0}'''))
  for l in ['A1','A2','B1','B2','C1','C2']:
   data=page.evaluate('l=>WWEnglish.v57.general(l,123).map(q=>q.skill)',l);check('exam '+l,len(data)==20 and len(set(data))==4 and all(data.count(x)==5 for x in set(data)))
  b.close()
except Exception as e:out['exception']=str(e);traceback.print_exc()
finally:
 out['passed']=sum(out['checks'].values());out['total']=len(out['checks']);(R/'src/validation65_browser.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out,flush=True)
