from playwright.sync_api import sync_playwright
from pathlib import Path
from collections import Counter
import json,sys,time,traceback,os
ROOT=Path(__file__).resolve().parents[1]
out={'browser':'pending','cases':[],'samples':[],'errors':[]}
pout=ROOT/'src'/'validation58_legacy.json'
def save():pout.write_text(json.dumps(out,ensure_ascii=False,indent=2)); print(json.dumps({k:v for k,v in out.items() if k!='cases'},ensure_ascii=False)[:2000],flush=True)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'],timeout=8000)
  page=b.new_page(viewport={'width':390,'height':844});page.on('pageerror',lambda e:out['errors'].append(str(e)))
  page.evaluate('''()=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();Object.defineProperty(window,name,{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''')
  page.set_content((ROOT/'docs'/'index.html').read_text(),wait_until='domcontentloaded',timeout=45000);page.wait_for_function('window.WWEnglish?.v57?.version===57',timeout=45000);out['browser']='booted';save()
  cases=json.loads((ROOT/'tests'/'assessment57_cases.json').read_text())
  out['cases']=page.evaluate('(cases)=>cases.map(x=>({...x,result:WWEnglish.v57.judge(x.q,x.given),examResult:WWEnglish.exam19Equal(x.q,x.given)}))',cases);save()
  assert all(x['result']['ok']==x['expected'] and x['examResult']==x['expected'] for x in out['cases'])
  for l in ['A1','A2','B1','B2','C1','C2']:
   for seed in [123,987]:
    start=time.monotonic();rows=page.evaluate('([l,s])=>WWEnglish.v57.general(l,s)',[l,seed]);assert len(rows)==20 and set(Counter(x['skill'] for x in rows).values())=={5} and all(x['level']==l for x in rows)
    assert all(x.get('scene') and x.get('choices') for x in rows if x['skill']=='reading');assert all(x.get('audio') for x in rows if x['skill']=='audio')
    assert not any(x['kind']=='match' for x in rows)
    out['samples'].append({'scope':'general','level':l,'seed':seed,'count':len(rows),'skills':dict(Counter(x['skill'] for x in rows)),'chapters':len(set(x['en15BankCid'] for x in rows)),'reading':sum(x['skill']=='reading' and bool(x.get('scene')) for x in rows),'audioContext':sum(x['skill']=='audio' and bool(x.get('choices')) and len(x.get('audio','').split())>=7 for x in rows),'seconds':round(time.monotonic()-start,1)});save()
    if l=='A1' and seed==123:(ROOT/'src'/'sample58_A1.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
  for l,scope in [('A1','route'),('A2','specific'),('C2','route')]:
   rows=page.evaluate('([l,scope])=>WWEnglish.v57.sample(l,123,scope)',[l,scope]);assert len(rows)==100 and set(Counter(x['skill'] for x in rows).values())=={25};assert sum(x['level']==l for x in rows)==(88 if l=='A2' and scope=='specific' else 100)
   out['samples'].append({'scope':scope,'level':l,'count':len(rows),'skills':dict(Counter(x['skill'] for x in rows)),'levels':dict(Counter(x['level'] for x in rows))});save()
  for cid,mode in [('A1-01','unit'),('A1-05','checkpoint')]:
   rows=page.evaluate('([id,m])=>m==="unit"?WWEnglish.v35.unit(id,123):WWEnglish.v35.checkpoint(id,123)',[cid,mode]);assert len(rows)==60 and set(Counter(x['skill'] for x in rows).values())=={12};out['samples'].append({'scope':mode,'id':cid,'count':len(rows),'skills':dict(Counter(x['skill'] for x in rows))});save()
  out['grade']=page.evaluate('()=>[WWEnglish.v57.grade(17,20,false),WWEnglish.v57.grade(18,20,true),WWEnglish.v57.grade(11,20,false)]')
  out['rules']=page.evaluate('''()=>{const f=WWEnglish.v57.rules;const t={answered:[20,0,0,0,0,0],right:[17,0,0,0,0,0],ww12Skills:{A1:{vocab:[5,5],grammar:[4,5],reading:[4,5],audio:[4,5]}}};const a=f.general(t,0);t.right[0]=18;t.ww12Skills.A1.vocab=[5,5];t.ww12Skills.A1.grammar=[5,5];const b=f.general(t,0);t.ww12Skills.A1.grammar=[3,5];const c=f.general(t,0);return {general17:a,general18:b,generalAreaBelow:c};}''');assert out['rules']=={'general17':False,'general18':True,'generalAreaBelow':False}
  out['browser']='passed';save();b.close()
except Exception as e:out['browser']='partial';out['error']=str(e)[:1500];save();traceback.print_exc()
