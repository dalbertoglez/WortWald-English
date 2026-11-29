from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,copy,hashlib
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text();m=re.search(r'const payload="([^"]+)"',s);s=gzip.decompress(base64.b64decode(m[1])).decode() if m else s
else:
 subprocess.run([sys.executable,str(r/'build60.py')],check=True);s=(r/'WortWald_English_60.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);before=copy.deepcopy(e['cultureNotes05']);notes=e['cultureNotes05'];stats=collections.Counter();date='2026-11-29'
def section(h,hs,en,es,**extra):return dict(heading=h,headingEs=hs,en=en,es=es,**extra)
for cid,x in notes.items():
 assert x['cid']==cid and x['id']==f'culture-{cid}' and x['level']==cid.split('-')[0] and x['sections'] and all(y.get('en') and y.get('es') and y.get('heading') and y.get('headingEs') for y in x['sections']) and all(k in notes for k in x['related'])
 x['ww61']={'sourceReview':'legacy' if x['sources'] else 'pending','sharedBackground':False,'reviewedOn':date,'verifiedReferences':[]}
 for y in x['sections']:
  old=y['es'];y['es']=old.replace('La devolución de competencias ha creado','La descentralización de competencias ha creado').replace('la devolución de competencias','la descentralización de competencias').replace('la evidencia del lenguaje','las pruebas que aporta el lenguaje')
  if y['es']!=old:stats['translationRepairs']+=1
for line in (r/'culture61_lenses.tsv').read_text().splitlines():
 track,c1,es1,c2,es2=line.split('\t');assert len(track)==2
 b,c,d=[notes[f'{lv}-{track}'] for lv in ['B2','C1','C2']];assert b['sections'][0]['en']==c['sections'][0]['en']==d['sections'][0]['en'];assert c['sections'][1]['en']!=d['sections'][1]['en']
 for x,en,es in [(c,c1,es1),(d,c2,es2)]:
  x['ww61']['sharedBackground']=True;x['ww61']['reflection']={'en':en,'es':es};stats['advancedReflections']+=1
for line in (r/'culture61_practice.tsv').read_text().splitlines():
 cid,h,hs,en,es=line.split('\t');notes[cid]['sections'].append(section(h,hs,en,es,ww61Type='language'));stats['languageSections']+=1
for line in (r/'culture61_sources.tsv').read_text().splitlines():
 target,label,url,en,es=line.split('\t');assert url.startswith('https://') and bool(en)==bool(es)
 targets=[f'{l}-{target[-2:]}' for l in ['B2','C1','C2']] if target.startswith('track-') else [target]
 for cid in targets:
  x=notes[cid];m=x['ww61'];m['sourceReview']='targeted';m['verifiedReferences'].append({'label':label,'url':url,'checkedOn':date});existing=next((v for v in x['sources'] if v['url']==url),None)
  if not existing:x['sources'].append({'label':label,'url':url});stats['addedSourceLinks']+=1
  if en:x['sections'].append(section('Documented cultural detail','Apunte cultural documentado',en,es,ww61Type='documented',ww61Source=url));stats['documentedSections']+=1
# The existing cultural text is retained. The source labels specify targeted evidence rather than claiming full verification.
# Present the original common historical paragraph as optional, and prioritise each advanced note's own section.
old="const prose=n.sections.map((s,i)=>`<section class=\"en05-section\"><h3>${esc(es?s.headingEs:s.heading)}</h3><p lang=\"${lang}\">${esc(s[lang])}</p>${!es?`<button class=\"btn btn-outline en05-listen\" data-act=\"speak\" data-text=\"${esc(s.en)}\">🔊 Listen to this section</button>`:''}</section>`).join('');"
new="""const m=n.ww61||{};
 const renderSection=(s)=>`<section class="en05-section${s.ww61Type==='documented'?' ww61-documented':''}"><h3>${esc(es?s.headingEs:s.heading)}</h3><p lang="${lang}">${esc(s[lang])}</p>${s.ww61Source?`<p class="en05-caption"><a href="${esc(s.ww61Source)}" target="_blank" rel="noopener noreferrer">${esc(m.verifiedReferences?.find(x=>x.url===s.ww61Source)?.label||s.ww61Source)} ↗</a></p>`:''}${!es?`<button class="btn btn-outline en05-listen" data-act="speak" data-text="${esc(s.en)}">🔊 Listen to this section</button>`:''}</section>`;
 const main=(m.sharedBackground?n.sections.slice(1):n.sections).map(renderSection).join('');
 const common=m.sharedBackground?`<details class="ww61-background en05-related"><summary>${es?'Contexto histórico común (consulta opcional)':'Shared historical background (optional)'}</summary>${renderSection(n.sections[0])}</details>`:'';
 const reflection=m.reflection?`<section class="en05-section ww61-reflection"><h3>${es?'Reflexión cultural · sin calificación':'Cultural reflection · ungraded'}</h3><p lang="${lang}">${esc(m.reflection[lang])}</p><small>${es?'Respuesta abierta: utiliza lo leído y explica tu interpretación. No afecta al progreso.':'Open response: use the reading and explain your interpretation. This does not affect progress.'}</small>${!es?`<p><button class="btn btn-outline en05-listen" data-act="speak" data-text="${esc(m.reflection.en)}">🔊 Listen to the question</button></p>`:''}</section>`:'';
 const status=`<p class="ww61-source-status en05-caption">${m.sourceReview==='targeted'?(es?'Referencias contrastadas para los apuntes documentados · '+esc(m.reviewedOn)+'. El artículo completo no está verificado.':'References checked for documented details · '+esc(m.reviewedOn)+'. The entire article has not been fact-checked.'):(m.sourceReview==='legacy'?(es?'Referencias heredadas: verificación pendiente.':'Existing references: verification pending.'):(es?'Fuentes externas pendientes de incorporación.':'External references pending.'))}</p>`;
 const prose=main+common+reflection+status;"""
assert s.count(old)==1;s=s.replace(old,new)
old="n.sections[0].en.split(/(?<=\\.)\\s+/).slice(0,2).join(' ')";new="n.sections[n.ww61?.sharedBackground?1:0].en.split(/(?<=\\.)\\s+/).slice(0,2).join(' ')";assert s.count(old)==1;s=s.replace(old,new)
# label old references separately from checked new links
old='${esc(s.label)} ↗</a></p>`).join(\'\')}'
new='${esc(s.label)} ↗</a> <small class="en05-caption">${m.verifiedReferences?.some(x=>x.url===s.url)?(es?\'Consultada \'+esc(m.reviewedOn):\'Checked \'+esc(m.reviewedOn)):(es?\'Referencia anterior; pendiente de revisión\':\'Existing reference; review pending\')}</small></p>`).join(\'\')}'
assert s.count(old)==1;s=s.replace(old,new)
# Original shared-track explanation is still accurate, but now explicit about optional context.
old="${n.sharedTrack?`<p class=\"en05-caption\">${es?'Contexto histórico compartido con los otros niveles del itinerario; perspectiva propia de este fascículo.':'Historical background shared across the specialist track; this chapter has its own perspective.'}</p>`:''}"
new="${m.sharedBackground?`<p class=\"en05-caption\">${es?'Perspectiva propia del nivel. El contexto histórico común está disponible al final.':'Level-specific perspective. Shared historical background is available below.'}</p>`:n.sharedTrack?`<p class=\"en05-caption\">${es?'Contexto histórico del itinerario especializado.':'Historical background of the specialist track.'}</p>`:''}"
assert s.count(old)==1;s=s.replace(old,new)
# Source data replacement uses offsets recomputed after presentation edits.
a=s.index('const EN=')+9;_,n=json.JSONDecoder().raw_decode(s[a:]);s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
css='''<style id="ww61-culture-style">.ww61-documented{border-left:3px solid #a15570;padding-left:1rem}.ww61-reflection{background:#a1557010;border:1px solid #a1557040;padding:1rem;border-radius:12px}.ww61-background{margin:1rem 0}.ww61-background>summary{cursor:pointer;font-weight:650}.ww61-source-status{margin:1rem 0;padding:.65rem .8rem;border:1px solid #a1557040;border-radius:8px}.en05-sources a,.ww61-documented a{overflow-wrap:anywhere}.en05-sources small{display:block}</style>'''
assert '</head>' in s;s=s.replace('</head>',css+'\n</head>',1);s=s.replace('WortWald English 60','WortWald English 61');
# Expose read-only test access, without touching assessment, promotion, context notes or progress.
marker='var en31GapReady=true;';assert s.count(marker)==1;s=s.replace(marker,"WWEnglish.v61={version:61,culture:id=>JSON.parse(JSON.stringify(en05Notes[id])),article:(id,lang)=>en05Article(id,lang,'library')};\n"+marker)
report={'scope':'All 326 cultural records checked structurally; selective source verification and editorial additions, not a complete fact-check.','stats':dict(stats),'notes':len(notes),'sectionsBefore':sum(len(v['sections']) for v in before.values()),'sectionsAfter':sum(len(v['sections']) for v in notes.values()),'withSourcesBefore':sum(bool(v['sources']) for v in before.values()),'withSourcesAfter':sum(bool(v['sources']) for v in notes.values()),'sourceReviewCounts':dict(collections.Counter(v['ww61']['sourceReview'] for v in notes.values())),'distinctCheckedURLs':len({z['url'] for v in notes.values() for z in v['ww61']['verifiedReferences']}),'advancedSharedBackground':sum(v['ww61']['sharedBackground'] for v in notes.values()),'perLevel':{},'items':[]}
for lv in ['A1','A2','B1','B2','C1','C2']:
 arr=[v for v in notes.values() if v['level']==lv];report['perLevel'][lv]={'notes':len(arr),'targetedReferences':sum(v['ww61']['sourceReview']=='targeted' for v in arr),'sourcePending':sum(v['ww61']['sourceReview']=='pending' for v in arr),'reflections':sum('reflection' in v['ww61'] for v in arr),'languageSections':sum(z.get('ww61Type')=='language' for v in arr for z in v['sections'])}
for cid,x in notes.items():report['items'].append({'id':cid,'title':x['title'],'sourceReview':x['ww61']['sourceReview'],'sources':x['ww61']['verifiedReferences'],'sectionsAdded':len(x['sections'])-len(before[cid]['sections']),'reflection':x['ww61'].get('reflection')})
(r/'audit61.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));(r/'WortWald_English_61.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 61');(p/'WortWald_English_61_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()));print({k:v for k,v in report.items() if k!='items'})
