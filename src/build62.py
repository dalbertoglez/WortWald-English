from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build61.py')],check=True);s=(r/'WortWald_English_61.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);notes=e['cultureNotes05'];before=copy.deepcopy(notes)
refs={}
for line in (r/'culture62_references.tsv').read_text().splitlines():
 k,label,url=line.split('\t');refs[k]={'label':label,'url':url}
regions={'United Kingdom':'Reino Unido','England':'Inglaterra','Scotland':'Escocia','Wales':'Gales','Northern Ireland':'Irlanda del Norte','United States':'Estados Unidos','Canada':'Canadá','Australia':'Australia','New Zealand':'Nueva Zelanda','Ireland':'Irlanda','South Africa':'Sudáfrica','Singapore':'Singapur','Jamaica':'Jamaica','Trinidad and Tobago':'Trinidad y Tobago','Barbados':'Barbados','India':'India','Nigeria':'Nigeria','Ghana':'Ghana','Kenya':'Kenia','Philippines':'Filipinas','Malta':'Malta','Fiji':'Fiyi','Belize':'Belice','Guyana':'Guyana','Europe':'Europa','Mediterranean':'Mediterráneo','Commonwealth':'Commonwealth','International':'Internacional'}
counts=collections.Counter(); added=[]
def addref(note,key,kind):
 ref=refs[key];m=note['ww62'];existing=next((x for x in note['sources'] if x['url']==ref['url']),None)
 if not existing:
  note['sources'].append(dict(ref));counts['newLinks']+=1
 if kind=='regional' or ref['url'] not in m['referenceKinds']:m['referenceKinds'][ref['url']]=kind
for cid,v in notes.items():
 # Only tag explicit geographic metadata, not arbitrary country mentions in the prose.
 hay=' | '.join([v['region'],*(v.get('regions13') or [])]);tags=[]
 for name in regions:
  h=hay.replace('Northern Ireland','') if name=='Ireland' else hay
  if re.search(r'(?<![A-Za-z])'+re.escape(name)+r'(?![A-Za-z])',h,re.I):tags.append(name)
 if 'London' in hay and 'England' not in tags:tags.append('England')
 if any(x in tags for x in ('England','Scotland','Wales','Northern Ireland')) and 'United Kingdom' not in tags:tags.insert(0,'United Kingdom')
 if 'World English' in hay and 'International' not in tags:tags.append('International')
 if not tags:tags=['International']
 v['ww62']={'regions':tags,'referenceKinds':{x['url']:'documented' if x['url'] in {z['url'] for z in v['ww61']['verifiedReferences']} else 'inherited' for x in v['sources']}}
for line in (r/'culture62_regions.tsv').read_text().splitlines():
 cid,region,ref,h,hs,en,es=line.split('\t');v=notes[cid];assert region in regions and en and es
 v['sections'].append(dict(heading=h,headingEs=hs,en=en,es=es,ww62Region=region,ww62Source=refs[ref]['url']))
 if region not in v['ww62']['regions']:v['ww62']['regions'].append(region)
 if region in ('England','Scotland','Wales','Northern Ireland') and 'United Kingdom' not in v['ww62']['regions']:v['ww62']['regions'].insert(0,'United Kingdom')
 addref(v,ref,'regional');added.append({'id':cid,'region':region,'heading':h,'reference':refs[ref]});counts['regionalSections']+=1
# All previously unreferenced articles get relevant further reading, explicitly not a claim-by-claim verification.
for row in (r/'culture62_map.tsv').read_text().splitlines():
 level,keys=row.split('\t');keys=keys.split();assert len(keys)==sum(x['level']==level for x in notes.values()),(level,len(keys))
 for i,key in enumerate(keys,1):
  for lv in ([level,'C1','C2'] if level=='B2' and i<=68 else [level]):
   cid=f'{lv}-{i:02}';v=notes[cid]
   if not before[cid]['sources']:addref(v,key,'further')
assert all(v['sources'] for v in notes.values());assert all(v['id']==before[k]['id'] and v['related']==before[k]['related'] and v['sections'][:len(before[k]['sections'])]==before[k]['sections'] for k,v in notes.items())
# Useful geography labels in both languages and a true metadata filter.
js=(r/'culture62_ui.js').read_text();js=js.replace('__REGIONS__',json.dumps(regions,ensure_ascii=False))
start=s.index('function en05Filtered()');end=s.index('function en05Dossier()',start);s=s[:start]+js+'\n'+s[end:]
# Remove flag from the culture dossier tab and replace it with a neutral text label.
s=s.replace('<img class="en-flag" src="${EN.art.flag}" alt="Union Jack"> Cultura</button>','Cultura</button>')
old="if(e.target.id==='en05-level'){en05Level=e.target.value;en05List();}";assert s.count(old)==1;s=s.replace(old,old+"if(e.target.id==='en05-region'){en62Region=e.target.value;en05List();}")
# No development notices in the UI; keep the V61 audit fields for internal provenance only.
s=s.replace('WortWald English 61','WortWald English 62')
marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,"WWEnglish.v62={version:62,culture:id=>JSON.parse(JSON.stringify(en05Notes[id])),article:(id,lang,mode)=>en05Article(id,lang,mode),regions:()=>({...en62Regions})};\n"+marker)
a=s.index('const EN=')+9;_,n=json.JSONDecoder().raw_decode(s[a:]);s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
s=s.replace('</head>','<style id="ww62-culture-style">'+(r/'culture62_style.css').read_text()+'</style>\n</head>',1)
report={'scope':'All 326 notes have links. New reading links are selected by topic; only the specific regional additions and V61 documented details have associated evidence. No claim of full factual verification of old prose.','notes':len(notes),'sectionsBefore':sum(len(v['sections']) for v in before.values()),'sectionsAfter':sum(len(v['sections']) for v in notes.values()),'withSourcesBefore':sum(bool(v['sources']) for v in before.values()),'withSourcesAfter':sum(bool(v['sources']) for v in notes.values()),'newSourceAssociations':counts['newLinks'],'distinctNewReferenceURLs':len({x['url'] for k,v in notes.items() for x in v['sources'] if x not in before[k]['sources']}),'regionalSections':len(added),'regionalAdded':dict(collections.Counter(x['region'] for x in added)),'tagsBefore':dict(collections.Counter(v['region'] for v in before.values())),'tagsAfter':dict(collections.Counter(t for v in notes.values() for t in v['ww62']['regions'])),'added':added,'items':[{'id':k,'title':v['title'],'regions':v['ww62']['regions'],'sources':[{**x,'kind':v['ww62']['referenceKinds'][x['url']]} for x in v['sources']]} for k,v in notes.items()]}
(r/'audit62.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(r/'WortWald_English_62.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 62');(p/'WortWald_English_62_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));print({k:v for k,v in report.items() if k not in ('added','items','tagsBefore','tagsAfter')})
