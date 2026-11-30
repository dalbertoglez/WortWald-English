from pathlib import Path
from playwright.sync_api import sync_playwright
import json,traceback
R=Path(__file__).resolve().parents[1]; out={'checks':{},'errors':[]}
def check(k,v):out['checks'][k]=bool(v);print(k,bool(v),flush=True)
def save(): (R/'src/validation64.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu']);page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.add_init_script('''(()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}})()''')
  page.goto((R/'docs/index.html').as_uri(),wait_until='domcontentloaded',timeout=20000);page.wait_for_function('window.WWEnglish?.v64?.version===64',timeout=20000);check('boot',True);save()
  skills=['vocab','grammar','reading','audio'];rs=[]
  for k in skills:
   for i in range(5):rs.append({'level':'A1','skill':k,'prompt':f'{k} {i}','answer':'a','given':'a' if i<4 else 'b','correct':i<4,'skipped':False,'ww64':{'mode':{'audio':'dictation'}.get(k,k),'cid':'A1-01','topic':'Grammar · Present simple' if k=='grammar' else k,'grammar':'present' if k=='grammar' else '', 'scene':'A test passage <script>alert(1)</script>' if k=='reading' else '', 'audio':'A test audio' if k=='audio' else '', 'explain':'A test explanation'},'ww57Reason':'format' if i==0 else 'exact' if i<4 else 'difference'})
  rs[19]['skipped']=True;rs[19]['given']=None; r={'examMode':'general','questionsScheduled':20,'total':16,'responses':rs}
  d=page.evaluate('r=>WWEnglish.v64.diagnose(r)',r);check('counts', [d[x] for x in ('correct','wrong','omitted','accepted')]==[16,3,1,4]);check('general thresholds',len(d['min'])==5 and not d['min'][0]['met'] and all(x['met'] for x in d['min'][1:]));check('grammar grouping',d['grammar'][0]['wrong']==1);check('type breakdown',len(d['byType'])==4)
  r2=json.loads(json.dumps(r));r2['responses'][4]['correct']=True;r2['responses'][9]['correct']=True;r2['total']=18;d2=page.evaluate('r=>WWEnglish.v64.diagnose(r)',r2);check('18/20 thresholds',all(x['met'] for x in d2['min']))
  r3=json.loads(json.dumps(r2));r3['responses'][0]['correct']=False;r3['responses'][14]['correct']=True;r3['responses'][1]['correct']=False;r3['responses'][19]['correct']=True;r3['responses'][19]['skipped']=False;d3=page.evaluate('r=>WWEnglish.v64.diagnose(r)',r3);check('18/20 but area below minimum',d3['min'][0]['met'] and not d3['min'][1]['met'])
  old={'examMode':'general','total':1,'questionsScheduled':20,'responses':[{'level':'A1','skill':'vocab','prompt':'old','correct':True}]};dd=page.evaluate('r=>WWEnglish.v64.diagnose(r)',old);check('legacy partial no invented minima',not dd['complete'] and not dd['min'] and dd['metadata']==0)
  rr=[]
  for k in skills:
   for i in range(25):rr.append({'level':'B2' if i<22 else 'B1','skill':k,'correct':i<21 or i>=22,'skipped':False})
  fixed={'examMode':'specific','examLevel':'B2','en28Scope':'specific','questionsScheduled':100,'total':96,'responses':rr};dd=page.evaluate('r=>WWEnglish.v64.diagnose(r)',fixed);check('specific 88 target',dd['min'][1]['total']==88 and dd['min'][1]['required']==80 and len(dd['min'])==6)
  rr=[{'level':'C1','skill':k,'correct':i<11,'skipped':False} for k in skills+['writing'] for i in range(12)]; unit={'cid':'C1-01','mode':'unit','total':55,'responses':rr};dd=page.evaluate('r=>WWEnglish.v64.diagnose(r)',unit);check('unit 5 areas',len(dd['min'])==6 and dd['min'][0]['required']==55 and all(x['required']==10 for x in dd['min'][1:]))
  check('empty',page.evaluate('()=>WWEnglish.v64.diagnose({}).n===0'))
  page.evaluate('r=>WWEnglish.v64.testMount(r)',r);page.locator('[data-ww64-status]').select_option('wrong');check('wrong filter',page.locator('.en13-report-answer:visible').count()==3);page.locator('[data-ww64-skill]').select_option('grammar');check('combined filter',page.locator('.en13-report-answer:visible').count()==1);page.locator('[data-ww64-status]').select_option('accepted');page.locator('[data-ww64-skill]').select_option('all');check('accepted filter',page.locator('.en13-report-answer:visible').count()==4);page.locator('[data-ww64-status]').select_option('all');check('safe text',page.locator('.ww64-evidence script').count()==0);check('mobile width',page.evaluate('()=>document.documentElement.scrollWidth<=innerWidth+1'));page.screenshot(path='/mnt/data/ww64_diagnostico_preview.png',full_page=False);save()
  rows=json.loads((R/'tests/assessment57_cases.json').read_text());result=page.evaluate('(rows)=>rows.map(x=>WWEnglish.exam19Equal(x.q,x.given)===x.expected)',rows);check('regression 32',len(result)==32 and all(result));out['regressionCount']=len(result)
  # Real scoring wrapper with a generated A1 set, then simulate a resumed sealed block.
  scored=page.evaluate('''()=>{const qs=WWEnglish.v57.general('A1',123);const t={examMode:'general',qs,en22Block:0,en22Answers:Object.fromEntries(qs.map((q,i)=>[i,{given:q.skill==='audio'||q.skill==='reading'?null:q.answer,skipped:q.skill==='audio'||q.skill==='reading'}])),at:0};WWEnglish.v64.testScore(t);return {right:t.right[0],responses:t.responses,qs}}''');check('score integration',scored['right']==10 and all(q.get('ww64') for q in scored['responses']) and sum(q['skipped'] for q in scored['responses'])==10);check('retains audio',any(q['ww64']['audio'] for q in scored['responses']));check('retains context',any(q['ww64']['scene'] for q in scored['responses']));save()
  b.close()
except Exception as e:out['exception']=str(e);traceback.print_exc()
finally:out['passed']=sum(out['checks'].values());out['total']=len(out['checks']);save()
