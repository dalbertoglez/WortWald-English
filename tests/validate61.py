from pathlib import Path
from playwright.sync_api import sync_playwright
import json,traceback
R=Path(__file__).resolve().parents[1];out={'browser':'pending','errors':[]}
def save(): (R/'src/validation61.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print({k:v for k,v in out.items() if k!='regressions'},flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  page.set_content((R/'docs/index.html').read_text(),wait_until='domcontentloaded',timeout=45000);page.wait_for_function('window.WWEnglish?.v61?.version===61',timeout=45000);out['browser']='booted';save()
  ids=[x['id'] for x in json.loads((R/'src/audit61.json').read_text())['items']]
  samples=page.evaluate('''ids=>ids.flatMap(id=>['en','es'].map(lang=>{const n=WWEnglish.v61.culture(id);let el=document.createElement('div');el.innerHTML=WWEnglish.v61.article(id,lang);let body=el.querySelector('.en05-article');return {id,lang,ok:!!body&&body.getAttribute('data-en05-lang')===lang&&body.querySelectorAll('.en05-section').length===n.sections.length+(n.ww61.reflection?1:0)&&!!body.querySelector('.ww61-source-status')&&!!body.querySelector('.ww61-background')===n.ww61.sharedBackground&&!!body.querySelector('.ww61-reflection')===!!n.ww61.reflection&&Array.from(body.querySelectorAll('.ww61-documented a')).every(a=>n.ww61.verifiedReferences.some(z=>z.url===a.href))&&(!n.ww61.sharedBackground||body.querySelector('.en05-section h3').textContent===n.sections[1][lang==='en'?'heading':'headingEs'])}}))''',ids)
  out['articlePass']=sum(x['ok'] for x in samples);out['articleTotal']=len(samples);out['failedArticles']=[x for x in samples if not x['ok']];save()
  rows=json.loads((R/'tests/assessment57_cases.json').read_text());out['regressions']=page.evaluate('(rows)=>rows.map(x=>WWEnglish.v57.judge(x.q,x.given).ok===x.expected&&WWEnglish.exam19Equal(x.q,x.given)===x.expected)',rows)
  page.evaluate("()=>{document.querySelector('[data-value=\"culture\"]')?.click()}");out['libraryVisible']=page.locator('#en05-results').count()>0
  if out['libraryVisible']:
   page.locator('#en05-search').fill('C2-04');page.locator('[data-en05-open="C2-04"]').first.click(timeout=5000);out['articleVisible']=page.locator('.ww61-reflection').count()==1;page.locator('[data-en05-language="es"]').first.click(timeout=5000);out['spanishVisible']=page.locator('.en05-article[data-en05-lang="es"]').count()==1;page.locator('.ww61-background summary').click(timeout=5000);out['expandable']=page.locator('.ww61-background[open]').count()==1;out['mobileNoOverflow']=page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');page.screenshot(path='/tmp/ww61culture.png',full_page=False)
  out['browser']='passed' if out['articlePass']==out['articleTotal'] and all(out['regressions']) and not out['errors'] and all(out.get(k,False) for k in ['libraryVisible','articleVisible','spanishVisible','expandable','mobileNoOverflow']) else 'partial';save();b.close()
except Exception as e:out['browser']='partial';out['error']=str(e);save();traceback.print_exc()
