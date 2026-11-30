"""Load a synthetic, populated V69-schema save in the actual V71 compact document.
Controlled browser storage only; no real user data, cloud or device migration.
"""
from pathlib import Path
import base64,gzip,json,re,time,traceback
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];out={'scope':'Actual V71 compact boot using a synthetic populated schema-14 snapshot compatible with V69; controlled browser storage, no network','checks':{},'errors':[]}
def check(k,v):out['checks'][k]=bool(v);print(k,bool(v),flush=True)
try:
 raw=(R/'docs/index.html').read_text();s=gzip.decompress(base64.b64decode(re.search(r'const payload="([^"]+)"',raw)[1])).decode();a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);keys=[f"{c['id']}:{i}" for c in e['chapters'] for i,w in enumerate(c['words'])];gid=e['ww51']['adventures'][0]['id'];expectedFavorites=sorted({e['ww45Aliases'].get(w['id'],w['id']) for w in e['lexicon']});p={'version':14,'completed':['A1-01:0','A1-01:1'],'xp':1200,'answered':30,'right':27,'days':['2026-11-29'],'scores':{'A1-01:0':{'percent':95,'at':'2026-11-29'}},'cards':{'A1-01:0':{'stage':2,'due':'2026-12-01','last':'2026-11-29','seen':3,'lapses':0,'strength':70}},'favorites':[w['id'] for w in e['lexicon']], 'ww25Mastery':{k:{'right':2,'seen':3} for k in keys},'ww24Introduced':{k:True for k in keys},'portfolio':{c['id']:'Sample paragraph' for c in e['chapters']},'placementBest':1,'placementHistory':[],'active':None,'paused':{'kind':'lesson','cid':'A1-01','sub':2,'queue':[{'kind':'choice','cid':'A1-01','prompt':'Choose a greeting.','answer':'Hello','choices':['Hello','Good night','Sorry']}],'at':0},'en51Games':{gid:{'done':[0],'pending':{},'updated':100}},'settings':{'effects':False,'autoVoice':False},'en12StudyMs':12345}
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--disable-software-rasterizer']);page=b.new_page(viewport={'width':1000,'height':750});page.on('pageerror',lambda e:out['errors'].append(str(e)));page.route('**/*',lambda route:route.abort())
  page.evaluate('''p=>{for(const name of ['localStorage','sessionStorage']){let m=new Map();if(name==='localStorage')m.set('wwenglish04:wortwald-edicion-v14',JSON.stringify(p));Object.defineProperty(window,name,{configurable:true,value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),key:i=>Array.from(m.keys())[i]??null,get length(){return m.size;}}});}}''',p)
  t=time.monotonic();page.set_content(raw,wait_until='domcontentloaded',timeout=120000);page.wait_for_function('window.WWEnglish?.v65?.version===65',timeout=120000);out['bootSecondsInMemory']=round(time.monotonic()-t,3)
  vals=page.evaluate('''({gid,expectedFavorites})=>{const p=WWEnglish.progress();const actual=new Set(p.favorites);return {xp:p.xp,answered:p.answered,right:p.right,completed:p.completed,favorites:p.favorites.length,favoritesMatch:actual.size===expectedFavorites.length&&expectedFavorites.every(id=>actual.has(id)),mastery:Object.keys(p.ww25Mastery).length,introduced:Object.keys(p.ww24Introduced).length,portfolio:Object.keys(p.portfolio).length,game:p.en51Games[gid]?.done,paused:p.paused?.queue?.[0]?.answer,score:p.scores['A1-01:0']?.percent,card:p.cards['A1-01:0']?.seen,study:p.en12StudyMs,settings:p.settings.effects}}''',{'gid':gid,'expectedFavorites':expectedFavorites})
  out['observed']=vals
  check('XP and counts',vals['xp']==1200 and vals['answered']==30 and vals['right']==27)
  check('completed and score',vals['completed']==p['completed'] and vals['score']==95)
  check('all curriculum mastery and introduced',vals['mastery']==len(keys)==vals['introduced'])
  check('all dictionary favorites preserved after canonical alias mapping',vals['favoritesMatch'] and vals['favorites']==len(expectedFavorites));out['expectedCanonicalFavorites']=len(expectedFavorites)
  check('all 326 portfolio entries',vals['portfolio']==326)
  check('game progress',vals['game']==[0])
  check('paused lesson retained',vals['paused']=='Hello')
  check('card, study time, settings',vals['card']==3 and vals['study']==12345 and vals['settings'] is False)
  check('no JS page errors',not out['errors']);b.close()
except Exception as ex:out['exception']=str(ex);traceback.print_exc()
finally:
 out['passed']=sum(out['checks'].values());out['total']=len(out['checks']);(R/'src/validation71_progress.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out,flush=True)
