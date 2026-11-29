from pathlib import Path
from playwright.sync_api import sync_playwright
import json,traceback
R=Path(__file__).resolve().parents[1];out={'browser':'pending','errors':[]}
def save():
 (R/'src/validation63.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print({k:v for k,v in out.items() if k not in ('regressions','failedArticles')},flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  page.set_content((R/'docs/index.html').read_text(),wait_until='domcontentloaded',timeout=45000);page.wait_for_function('window.WWEnglish?.v63?.version===63',timeout=45000);out['browser']='booted';save()
  samples=page.evaluate('''()=>Object.keys(WWEnglish.communication).flatMap(id=>['library','lesson'].map(mode=>{const n=WWEnglish.v63.note(id);let el=document.createElement('div');el.innerHTML=WWEnglish.v63.article(id,mode);let a=el.querySelector('.ww63-context');return {id,mode,ok:!!a&&a.querySelectorAll('.en07-phrase').length===n.phraseCount&&a.querySelectorAll('fieldset').length===(mode==='library'?n.questions.length:0)&&a.querySelectorAll('.ww63-dialogue').length===Number(!!n.ww63?.dialogue)&&!a.textContent.includes('Esta ficha aplica las funciones')&&!a.textContent.includes('Diálogo de aclaración:')&&a.querySelectorAll('[data-act="speak"]').length===n.phraseCount};}))''')
  out['articlePass']=sum(x['ok'] for x in samples);out['articleTotal']=len(samples);out['failedArticles']=[x for x in samples if not x['ok']];save()
  rows=json.loads((R/'tests/assessment57_cases.json').read_text());out['regressions']=page.evaluate('(rows)=>rows.map(x=>WWEnglish.v57.judge(x.q,x.given).ok===x.expected&&WWEnglish.exam19Equal(x.q,x.given)===x.expected)',rows)
  page.evaluate('()=>WWEnglish.openCommunication()');out['libraryVisible']=page.locator('#en07-results').count()==1;out['noEditionFilter']=page.locator('#en08-edition').count()==0
  page.locator('#en07-level').select_option('A1');out['levelFilter']=page.locator('[data-en07-open]').count()==page.evaluate("Object.values(WWEnglish.communication).filter(n=>n.level==='A1').length")
  page.locator('#en07-search').fill('Calendar');out['search']=page.locator('[data-en07-open="own13-A1-10"]').count()==1;page.locator('[data-en07-open="own13-A1-10"]').click(timeout=5000);out['dialogueVisible']=page.locator('.ww63-dialogue').count()==1
  page.locator('[data-en07-hide-es]').check(timeout=5000);out['hideTranslations']=page.locator('.ww63-dialogue .en07-translation').first.is_hidden();page.locator('[data-en07-hide-es]').uncheck();out['showTranslations']=page.locator('.ww63-dialogue .en07-translation').first.is_visible();out['mobileNoOverflow']=page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');page.screenshot(path='/tmp/ww63context.png',full_page=False)
  page.locator('.en07-selftest summary').first.click();q=page.locator('.en07-selftest fieldset').first;q.locator('button').filter(has_text='On the fifth of May.').click(timeout=5000);out['feedback']=('Correct!' in q.locator('.en07-result').inner_text() and 'fecha concreta' in q.locator('.en07-result').inner_text());out['noOverflowTest']=page.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
  page.set_viewport_size({'width':1280,'height':900});out['desktopNoOverflow']=page.evaluate('document.documentElement.scrollWidth <= innerWidth+1');page.screenshot(path='/tmp/ww63desktop.png',full_page=False)
  page.evaluate('()=>WWEnglish.openCulture()');out['singleTerritoryFilter']=page.locator('#en05-region').count()==1 and page.locator('#en13-country').count()==0;out['atlasPreserved']=page.locator('.en12-atlas').count()==1
  page.locator('#en05-region').select_option('Wales');actual=page.locator('[data-en05-open]').evaluate_all('(els)=>els.map(e=>e.dataset.en05Open)');expected=page.evaluate("Object.values(WWEnglish.cultureNotes).filter(n=>n.ww62.regions.includes('Wales')).map(n=>n.cid)");out['cultureFilter']=sorted(actual)==sorted(expected) and bool(actual)
  out['browser']='passed' if out['articlePass']==out['articleTotal'] and all(out['regressions']) and not out['errors'] and all(v for k,v in out.items() if isinstance(v,bool)) else 'partial';save();b.close()
except Exception as e:out['browser']='partial';out['error']=str(e);save();traceback.print_exc()
