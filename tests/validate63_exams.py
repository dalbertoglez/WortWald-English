from pathlib import Path
from playwright.sync_api import sync_playwright
from collections import Counter
import json,traceback
R=Path(__file__).resolve().parents[1];out={'browser':'pending','cases':[],'samples':[],'errors':[]}
def save(): (R/'src/validation63_exams.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['browser'],len(out['samples']),flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  page.set_content((R/'docs/index.html').read_text(),wait_until='domcontentloaded',timeout=45000);page.wait_for_function('window.WWEnglish?.v60?.version===60',timeout=45000);out['browser']='booted';save()
  rows=json.loads((R/'tests/assessment57_cases.json').read_text())
  for a,g,v,ex in [('rely on','contar con','depend on',True),('look into','investigar','investigate',True),('put off','posponer','postpone',True),('turn down','rechazar','reject',True),('actually','en realidad','in fact',True),('eventually','finalmente','in the end',True),('assist','ayudar','help',True),('raise','elevar; plantear','rise',False),('sensible','sensato','sensitive',False),('receipt','recibo','recipe',False),('economic','económico','economical',False)]:rows.append({'q':{'kind':'type','prompt':f'Traduce al inglés: «{g}».','answer':a},'given':v,'expected':ex})
  rows.append({'q':{'kind':'dictation','prompt':'Escucha y escribe la expresión.','answer':'put off','audio':'put off'},'given':'postpone','expected':False})
  for a,g,v,ex in [('working diagnosis','diagnóstico provisional','provisional diagnosis',True),('entail','implicar necesariamente','imply',False),('liability','responsabilidad jurídica','legal liability',True),('affect','afectar','effect',False),('bring about','provocar','cause',True),('come across','encontrarse con','encounter',True),('make up for','compensar','compensate for',True),('compliment','elogio','complement',False)]:rows.append({'q':{'kind':'type','prompt':f'Traduce al inglés: «{g}».','answer':a},'given':v,'expected':ex})
  rows.append({'q':{'kind':'dictation','prompt':'Escucha y escribe la expresión.','answer':'bring about','audio':'bring about'},'given':'cause','expected':False})
  out['cases']=page.evaluate('(rows)=>rows.map(x=>({...x,result:WWEnglish.v57.judge(x.q,x.given).ok,exam:WWEnglish.exam19Equal(x.q,x.given)}))',rows);out['correctionPass']=sum(x['result']==x['expected'] and x['exam']==x['expected'] for x in out['cases']);out['correctionTotal']=len(rows);save()
  for l in ['A1','A2','B1','B2','C1','C2']:
   qs=page.evaluate('l=>WWEnglish.v57.general(l,123)',l);out['samples'].append({'level':l,'count':len(qs),'skills':dict(Counter(x['skill'] for x in qs)),'authored60':sum(bool(x.get('ww60Authored')) for x in qs),'ok':len(qs)==20 and set(Counter(x['skill'] for x in qs).values())=={5} and all(x['level']==l for x in qs)});save()
  for l,scope in [('B1','route'),('B2','specific'),('C1','route'),('C2','specific')]:
   qs=page.evaluate('([l,s])=>WWEnglish.v57.sample(l,123,s)',[l,scope]);out['samples'].append({'level':l,'scope':scope,'count':len(qs),'skills':dict(Counter(x['skill'] for x in qs)),'ok':len(qs)==100 and set(Counter(x['skill'] for x in qs).values())=={25}});save()
  ids=[l.split('\t')[0] for l in (R/'src/contexts60.tsv').read_text().splitlines()];out['contexts']=page.evaluate('ids=>ids.map(id=>({id,ok:WWEnglish.v60.contexts(id).every(x=>x.choices.length===4&&x.choices.includes(x.answer))&&WWEnglish.v60.contexts(id).length===2,bank:WWEnglish.fullBank(id).filter(x=>x.ww60Authored).length}))',ids);save()
  page.evaluate("()=>WWEnglish.openGrammar(null)");page.locator('[data-en-lib="vocab"]').first.click(timeout=10000);out['supplementHidden']=page.evaluate("()=>!!document.querySelector('.library-page')&&WWEnglish.v59.supplementHidden()&&!document.body.innerText.includes('Vocabulario complementario · consulta y práctica opcional')")
  out['browser']='passed' if out['correctionPass']==out['correctionTotal'] and all(x['ok'] for x in out['samples']) and all(x['ok'] and x['bank']==2 for x in out['contexts']) and out['supplementHidden'] and not out['errors'] else 'partial';save();b.close()
except Exception as e:out['browser']='partial';out['error']=str(e);save();traceback.print_exc()
