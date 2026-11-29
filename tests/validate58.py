from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os,traceback
ROOT=Path(__file__).resolve().parents[1]
out={'browser':'pending','cases':[],'errors':[]}
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
  page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  page.set_content((ROOT/'docs/index.html').read_text(),wait_until='domcontentloaded',timeout=45000);page.wait_for_function('window.WWEnglish?.v58?.version===58',timeout=45000)
  cases=[('shop','tienda','store',True),('bill','cuenta','check',True),('luggage','equipaje','baggage',True),('fold','doblar','dub',False),('borrow','tomar prestado','lend',False),('recipe','receta','receipt',False),('bank','banco','bench',False),('queue','cola','line',True)]
  rows=[{'q':{'kind':'type','prompt':f'Traduce al inglés: «{g}».','answer':a},'given':v,'expected':e} for a,g,v,e in cases]
  rows += [{'q':{'kind':'dictation','prompt':'Escucha y escribe la palabra.','audio':'shop','answer':'shop'},'given':'store','expected':False},{'q':{'kind':'type','prompt':'Escribe exactamente la forma británica: «acera».','answer':'pavement'},'given':'sidewalk','expected':False}]
  out['cases']=page.evaluate('(rows)=>rows.map(x=>({...x,result:WWEnglish.v58.judge(x.q,x.given).ok,exam:WWEnglish.exam19Equal(x.q,x.given)}))',rows)
  out['difficulty']=page.evaluate('''()=>[['A1','He has eaten breakfast.',true],['A1','She is ready.',false],['A2','He may have eaten.',true],['A2','I went to school.',false],['A2','Rarely does he speak.',true]].map(([l,s,expected])=>({l,s,expected,result:!!WWEnglish.v58.difficulty({kind:'type',prompt:s,answer:s},{level:l})}))''')
  ids=[l.split('\t')[0] for l in (ROOT/'src/contexts58.tsv').read_text().splitlines()]
  out['chapters']=page.evaluate('''ids=>ids.map(id=>{const p=WWEnglish.v58.progression(id),q=WWEnglish.v58.contexts(id);return {id,progression:JSON.stringify(p.new)===JSON.stringify(p.routeNew)&&JSON.stringify(p.review)===JSON.stringify(p.routeReview),contexts:q.length===2&&q.every(x=>x.choices.length===4&&x.choices.includes(x.answer))}})''',ids)
  out['practice']=page.evaluate('''()=>['A1-01','A1-13','A2-06','A2-37'].map(id=>({id,parts:[3,5].map(i=>{let qs=WWEnglish.seededParts(id,i,123).flat();return {i,n:qs.length,authored:qs.some(q=>q.ww58Authored)}})}))''')
  out['browser']='passed' if all(x['result']==x['expected'] and x['exam']==x['expected'] for x in out['cases']) and all(x['result']==x['expected'] for x in out['difficulty']) and all(x['progression'] and x['contexts'] for x in out['chapters']) and all(y['authored'] for x in out['practice'] for y in x['parts']) and not out['errors'] else 'partial';b.close()
except Exception as e:out['browser']='partial';out['error']=str(e);traceback.print_exc()
(ROOT/'src/validation58_new.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(json.dumps({k:v for k,v in out.items() if k!='chapters'},ensure_ascii=False),flush=True)
