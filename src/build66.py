"""V66: recover existing bilingual material conservatively, add authored pairs, repair technical issues.
Usage: python src/build66.py [V65 compact HTML or raw HTML]. Without argument, rebuild V65 first.
"""
from pathlib import Path
import base64,gzip,json,re,subprocess,sys,collections,unicodedata,csv
r=Path(__file__).resolve().parent;p=r.parent
if len(sys.argv)>1:
 s=Path(sys.argv[1]).read_text()
else:
 subprocess.run([sys.executable,str(r/'build65.py')],check=True);s=(r/'WortWald_English_65.html').read_text()
m=re.search(r'const payload="([^\"]+)"',s)
if m:s=gzip.decompress(base64.b64decode(m[1])).decode()
assert 'WortWald English 65' in s
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);levels=['A1','A2','B1','B2','C1','C2'];li={v:i for i,v in enumerate(levels)}
words=[(c,w) for c in e['chapters'] for w in c['words']];lex=e['lexicon'];allwords=[w for c,w in words]+lex

def toks(text):
 return tuple(re.findall(r"[^\W_]+(?:'[^\W_]+)*",unicodedata.normalize('NFC',str(text)).lower().replace('’',"'").replace('‘',"'"),re.UNICODE))
def contains(hay,needle):
 return bool(needle) and any(hay[i:i+len(needle)]==needle for i in range(len(hay)-len(needle)+1))
def plurals(x):
 out={x,x+'s',x+'es'}
 if len(x)>2 and x.endswith('y') and x[-2] not in 'aeiou':out.add(x[:-1]+'ies')
 if x.endswith('f'):out.add(x[:-1]+'ves')
 return out
irreg_en={'be':{'am','is','are','was','were','been','being'},'go':{'goes','went','gone'},'leave':{'left'},'keep':{'kept'},'lose':{'lost'},'stand':{'stood'},'get':{'got','gotten'},'take':{'took','taken'},'make':{'made'},'catch':{'caught'},'hang':{'hung'},'sweep':{'swept'},'know':{'knew','known'},'begin':{'began','begun'},'understand':{'understood'},'forget':{'forgot','forgotten'},'cut':{'cut'},'run':{'ran'},'fall':{'fell','fallen'},'give':{'gave','given'},'find':{'found'},'write':{'wrote','written'},'read':{'read'},'feel':{'felt'},'meet':{'met'},'buy':{'bought'},'bring':{'brought'},'pay':{'paid'},'send':{'sent'},'lead':{'led'},'hold':{'held'},'seek':{'sought'},'speak':{'spoke','spoken'},'tell':{'told'},'think':{'thought'},'teach':{'taught'},'learn':{'learnt'},'grow':{'grew','grown'},'draw':{'drew','drawn'},'rise':{'rose','risen'},'wear':{'wore','worn'},'break':{'broke','broken'},'choose':{'chose','chosen'},'drive':{'drove','driven'},'eat':{'ate','eaten'},'drink':{'drank','drunk'},'see':{'saw','seen'},'sleep':{'slept'},'win':{'won'},'come':{'came'},'have':{'has','had'},'do':{'does','did','done'},'put':{'putting'},'sit':{'sat','sitting'},'swim':{'swam','swum','swimming'},'stop':{'stopped','stopping'},'plan':{'planned','planning'},'refer':{'referred','referring'},'prefer':{'preferred','preferring'},'admit':{'admitted','admitting'},'occur':{'occurred','occurring'},'child':{'children'},'person':{'people'},'man':{'men'},'woman':{'women'},'tooth':{'teeth'},'foot':{'feet'},'mouse':{'mice'},'bacterium':{'bacteria'},'fungus':{'fungi'},'criterion':{'criteria'},'phenomenon':{'phenomena'},'analysis':{'analyses'},'datum':{'data'}}
def verb_en(x):
 out=plurals(x)|{x+'ed',x+'ing'}|irreg_en.get(x,set())
 if x.endswith('e'):out|={x+'d',x[:-1]+'ing'}
 if len(x)>2 and x.endswith('y') and x[-2] not in 'aeiou':out.add(x[:-1]+'ied')
 return out

def en_forms(w):
 t=toks(w['de']);out={t}
 if not t:return out
 if len(t)==1:
  x=t[0]
  if len(x)>2:
   for f in (verb_en(x) if w['pos'] in ('verb','verb form','phrase') else plurals(x)|irreg_en.get(x,set()) if w['pos'] in ('noun','proper noun') else {x}):out.add((f,))
 elif w['pos'] in ('verb','phrase') and len(t[0])>2:
  out|={(f,)+t[1:] for f in verb_en(t[0])}
 if len(t)>1 and w['pos'] in ('noun','phrase','proper noun') and len(t[-1])>2:
  out|={t[:-1]+(f,) for f in plurals(t[-1])|irreg_en.get(t[-1],set())}
 return {x for x in out if x}

# Conservative Spanish inflections: exact tokens, noun/adjective agreement, and regular verbal forms.
# Short or highly polysemous forms are not widened in automatically mined contexts.
es_irregular={'ir':{'voy','vas','va','vamos','van','fui','fue','fuimos','fueron','ve','id','iba','iban'},'salir':{'salgo','sales','sale','salen','salimos','salió','salieron','saldré','saldrá','sal'},'hacer':{'hago','haces','hace','hacen','hacemos','hice','hizo','hicieron','haz'},'poner':{'pongo','pone','ponen','puso','pusieron','pon'},'tener':{'tengo','tiene','tienen','tuvimos','tuvo','tenía','tenemos','ten'},'decir':{'digo','dice','dicen','dijo','dijeron','di'},'dar':{'doy','da','dan','dio','dieron','damos','da'},'venir':{'vengo','viene','vienen','vinieron','vino','ven'},'ver':{'veo','ve','vemos','ven','vio','vimos','vieron'},'pedir':{'pido','pide','pidió','pidieron','piden','pide'},'entender':{'entiendo','entiende','entienden','entendí'},'perder':{'pierdo','pierde','pierden','perdió','perdimos','perdieron'},'dormir':{'duermo','duerme','durmió','durmieron','duermen','dormimos'},'preferir':{'prefiero','prefiere','prefieren','prefirió'},'seguir':{'sigo','sigue','siguen','siguió','siguieron'},'empezar':{'empiezo','empieza','empiezan','empezó','empezamos','empecemos'},'comenzar':{'comienzo','comienza','comienzan','comenzó','comenzamos'},'querer':{'quiero','quiere','quieren','quiso','queremos'},'poder':{'puedo','puede','pueden','pudo','podemos'},'saber':{'sé','sabe','saben','sabemos','supe'},'conocer':{'conozco','conoce','conocen','conoció'},'traducir':{'traduzco','traduce','traducen','tradujo'},'introducir':{'introduzco','introduce','introdujo'},'contribuir':{'contribuye','contribuyen','contribuyó'},'estar':{'estoy','está','están','estamos','estuve','estuvo','estaba'},'ser':{'soy','es','son','somos','era','eran','fue','fueron'},'detenerse':{'detente','detenerse','se detuvo','me detuve','se detienen'},'moverse':{'moverse','me muevo','te muevas','se mueve','se movió'},'torcerse':{'torcerse','torcerte','se torció','te tuerces'},'prepararse':{'prepararse','prepararme','prepararte','se prepara'},'ducharse':{'ducharse','ducharme','me ducho','me ducharé'},'irritar':{'irrita','irritó'},'llegar':{'llegue','llegué','llegará','llega','llegó'},'cruzar':{'cruza','crucé','cruzó'},'coger':{'coge','cogió','cogieron'},'helar':{'hiela','heló'},'hervir':{'hierve','hierven','hirvió','hirvieron'},'acordar':{'acuerda','acuerdan','acordó','acordaron'},'quitarse':{'quítate','quitarse','quitarte'},'ponerse':{'ponte','ponerse','ponerte'},'sentarse':{'siéntate','sentarse','sentarte'},'encontrar':{'encuentra','encontró','encontraron','encontramos'}}
def noun_es(t):
 out={t,t+'s',t+'es'}
 if t.endswith(('o','a')):out|={t[:-1]+'o',t[:-1]+'a',t[:-1]+'os',t[:-1]+'as'}
 if t.endswith('z'):out.add(t[:-1]+'ces')
 return out

def verb_es(t):
 out={t}|es_irregular.get(t,set())
 if len(t)>=5 and t[-2:] in ('ar','er','ir'):
  stem=t[:-2];end=t[-2:];suf=('o','as','a','amos','áis','an','é','aste','ó','aron','aba','abas','ábamos','aban','ando','ado','ada','ados','adas','e','es','en','emos','ara','aras','aran','áramos','ase','ases','asen','ásemos') if end=='ar' else ('o','es','e','emos','imos','en','í','iste','ió','ieron','ía','ías','íamos','ían','iendo','ido','ida','idos','idas','a','as','an','amos')
  out|={stem+x for x in suf};out|={t+x for x in ['é','ás','á','emos','éis','án','ía','ías','íamos','ían']}
  # Infinitive with enclitic pronoun; avoid broad arbitrary suffix matches.
  out|={t+x for x in ['me','te','se','lo','la','los','las','nos','le','les']}
 return out

def es_forms(w):
 raw=re.sub(r'\([^)]*\)','',w['es']);out=set()
 # Avoid treating commas as alternatives (they often form part of explanatory glosses).
 for gloss in re.split(r'[;/]',raw):
  t=toks(gloss)
  if not t:continue
  out.add(t)
  if len(t)==1 and len(t[0])>=4:
   if w['pos'] in ('verb','phrase') or t[0].endswith(('ar','er','ir','arse','erse','irse')):out|={toks(x) for x in verb_es(t[0])}
   if w['pos'] not in ('verb','verb form') or not t[0].endswith(('ar','er','ir')):out|={(x,) for x in noun_es(t[0])}
  elif len(t)>1:
   if t[0].endswith(('ar','er','ir','arse','erse','irse')) and len(t[0])>=5:out|={toks(x)+t[1:] for x in verb_es(t[0])}
   # Change final noun/adjective only; prefer exact phrase for specialized terms.
   if len(t[-1])>=4 and len(t)<=4:out|={t[:-1]+(x,) for x in noun_es(t[-1])}
   if len(t)==2 and len(t[0])>=4 and len(t[1])>=4 and not t[0].endswith(('ar','er','ir')):
    out|={(a,b) for a in noun_es(t[0]) for b in noun_es(t[1])}
 return {x for x in out if x}

bad=re.compile(r"\b(?:reads?\s*[:\"“]|word\s+card|vocabulary\s+card|flashcard|glossary|appears? in (?:the|their|his|her) notes|what does .{0,70} mean|how do you (?:say|pronounce|spell) |give me an example of|clarify what .{0,80} means|the (?:word|term|expression) [\"“'‘])",re.I)

def valid_text(en,es,term='',level='C2'):
 if not isinstance(en,str) or not isinstance(es,str):return False
 ne,ns=toks(en),toks(es)
 cap=[16,22,30,38,48,48][li.get(level,5)]
 return bool(ne and ns and 3<=len(ne)<=cap and len(ns)<=cap+12 and len(en)<420 and len(es)<500 and ne!=toks(term) and ne!=ns and not bad.search(en) and not re.search(r'_{2,}|\.\.\.|…|\{\{|\[insert',en) and not re.search(r'_{2,}|\.\.\.|…',es))

def matched(w,en,es):
 ne,ns=toks(en),toks(es)
 return any(contains(ne,t) for t in en_forms(w)) and any(contains(ns,t) for t in es_forms(w))

def fields(w):
 # renderer V48 prioritizes this pair; prefer it when materializing previous material.
 if isinstance(w.get('ww48Example'),dict):
  x=w['ww48Example'];yield (x.get('en'),x.get('es'),'archivo ww48Example',True)
 if w.get('example') and w.get('exampleEs'):yield (w['example'],w['exampleEs'],'ejemplo del banco',True)
 for k in ('ww44Example','ww47PreviousExample'):
  if isinstance(w.get(k),dict):
   x=w[k];yield(x.get('en'),x.get('es'),'archivo '+k,True)
 x=w.get('ww38',{}).get('sourceExample')
 if isinstance(x,dict):yield(x.get('en'),x.get('es'),'contexto ww38',False)

def has_base(w):return bool(w.get('example') and w.get('exampleEs'))

def has_visible(w):
 return has_base(w) or any(isinstance(x,dict) and x.get('en') and x.get('es') for x in (w.get('ww48Example'),w.get('ww44Example'),w.get('ww38',{}).get('sourceExample')))

def key(w):return (toks(w['de']),toks(w['es']))
# Build a candidate index of bilingual sentence pairs. No machine translation, no invented generic sentences.
# Copy exact previously linked examples only for same term and complete gloss; other candidates must
# contain both the English word (or documented inflection) and the Spanish sense in the same pair.
exact=collections.defaultdict(list);pool=[];by_token=collections.defaultdict(list);seen=set()
def add_pair(en,es,source,level='C2',cid='',authored=False):
 if not valid_text(en,es,level='C2'):return
 en,es=en.strip(),es.strip();k=(en,es,level,cid,source)
 if k in seen:return
 seen.add(k);i=len(pool);et=toks(en);st=toks(es);pool.append((en,es,source,level,cid,authored,et,st))
 for t in set(et):by_token[t].append(i)

for w in allwords:
 for en,es,source,trusted in fields(w):
  if not valid_text(en,es,w['de'],w.get('level','C2')):continue
  if matched(w,en,es):
   exact[key(w)].append((en,es,source,w.get('level','C2'),w.get('cid','')))
   add_pair(en,es,'ejemplo previo del curso',w.get('level','C2'),w.get('cid',''))
# Read the actual paired sentences from the supplied course, not unaligned English and Spanish text.
for g in e['grammar']:
 for v in g.get('examples',[]):
  if isinstance(v,list) and len(v)==2:add_pair(v[0],v[1],'ficha gramatical '+g['id'],g['level'])
for note in e['communicationNotes07'].values():
 for group in note.get('groups',[]):
  for ph in group.get('phrases',[]):
   if isinstance(ph,dict):add_pair(ph.get('en'),ph.get('es'),'nota de contexto '+note['id'],note['level'],(note.get('chapters') or [''])[0])
 for ph in note.get('ww63',{}).get('dialogue',{}).get('turns',[]):add_pair(ph.get('en'),ph.get('es'),'diálogo '+note['id'],note['level'],(note.get('chapters') or [''])[0])
for cid,content in e['ww39Content'].items():
 for pair in content.get('bilingual',[]):
  if isinstance(pair,list) and len(pair)==2:add_pair(pair[0],pair[1],'escenario bilingüe '+cid,cid.split('-')[0],cid)
# Cultural prose is used only when both sides consist of a single sentence, not inferred sentence alignment.
for note in e['cultureNotes05'].values():
 for sec in note.get('sections',[]):
  en,es=sec.get('en'),sec.get('es')
  if isinstance(en,str) and isinstance(es,str) and len(re.findall(r'[.!?]\s+',en))==0 and len(re.findall(r'[.!?]\s+',es))==0:add_pair(en,es,'nota cultural '+note['id'],note['level'],note['cid'])
lines=(r/'examples66.txt').read_text().splitlines();assert len(lines)%2==0 and all(lines)
authored_count=len(lines)//2
# New authored examples can be shared across levels when the sentence meets the level length cap.
for i in range(0,len(lines),2):add_pair(lines[i],lines[i+1],f'V66 redactado #{i//2+1}', 'A1','',True)

# Memoize candidate selection for repeated term/gloss/level/pos, then prefer chapter-local when tied.
# Inferred lexical matches are deliberately restrictive; short headwords and glosses only reuse direct pairs.
cache={}
def options(w):
 k=(key(w),w.get('level'),w.get('pos'))
 if k in cache:return cache[k]
 level=w.get('level','C2');idx=li.get(level,5);ens,ess=en_forms(w),es_forms(w);term=toks(w['de']);out=[]
 if not term or not ess:return []
 if len(term)==1 and len(term[0])<4:short=True
 else:short=False
 for en,es,src,l,cid in exact.get(key(w),[]):
  if li.get(l,5)<=idx and valid_text(en,es,w['de'],level):out.append((en,es,'misma entrada · '+src,l,cid,False,1))
 ix=set()
 for f in ens:
  if f:ix.update(by_token.get(f[0],[]))
 for i in sorted(ix):
  en,es,src,l,cid,auth,et,st=pool[i]
  if (short and not auth) or (not auth and li.get(l,5)>idx) or not valid_text(en,es,w['de'],level):continue
  if not any(contains(et,x) for x in ens):continue
  if not any(contains(st,x) for x in ess):continue
  # For ambiguous very short glosses do not infer from a text in which they merely co-occur.
  if not auth and not any(sum(len(t) for t in x)>=5 and contains(st,x) for x in ess):continue
  out.append((en,es,src,l,cid,auth,2 if auth else 3))
 cache[k]=out
 return out

def choose(w):
 level=w.get('level','C2');old=w.get('ww48Example')
 for en,es,src,trusted in fields(w):
  if not valid_text(en,es,w['de'],level):continue
  if matched(w,en,es):return (en,es,'recuperado · '+src)
  # A previously authored, explicitly linked example can be idiomatically translated. Only
  # materialize if the English term is present, never if its old sense is flagged as replaced.
  if src=='archivo ww48Example' and not w.get('ww65SensePrevious') and isinstance(old,dict) and re.search(r'original bilingüe|bilingüe original|previamente redactado|redactado o corregido',old.get('source','')) and any(contains(toks(en),f) for f in en_forms(w)):
   return (en,es,'recuperado · archivo ww48Example (traducción previa)')
 opts=options(w)
 if not opts:return None
 # First prefer already paired same sense, then newly written material, then bilingual corpus.
 # Within a category prefer local chapter and shorter examples, with deterministic tie breaking.
 en,es,src,l,cid,auth,rank=min(opts,key=lambda x:(x[6],x[4]!=w.get('cid'),abs(li.get(level,5)-li.get(x[3],5)),len(toks(x[0])),x[2],x[0]))
 return en,es,src

stats={l:collections.Counter() for l in levels};detail=[];source_counts=collections.Counter();used_new=set();lex_stats=collections.Counter()
# Do not alter an existing bilingual example. If a valid archival pair was already visible, distinguish
# materializing fields from actual new visible coverage. Keep the existing renderer and question IDs.
for scope,records in [('chapter',[(c['id'],w) for c,w in words]),('dictionary',[('',w) for w in lex])]:
 for cid,w in records:
  st=stats[w['level']] if scope=='chapter' else lex_stats
  st['total']+=1;had=has_base(w);was_visible=bool(has_visible(w));st['baseBefore']+=int(had);st['visibleBefore']+=int(was_visible)
  if not had:
   hit=choose(w)
   if hit:
    en,es,src=hit
    # Do not silently overwrite an existing unilateral example unless it matches the pair.
    if w.get('example') and toks(w['example'])!=toks(en):
     # Store the previous English-only text for traceability. The new pair is aligned.
     w['ww66PreviousExampleEn']=w['example']
    if w.get('exampleEs') and toks(w['exampleEs'])!=toks(es):w['ww66PreviousExampleEs']=w['exampleEs']
    w['example'],w['exampleEs']=en,es
    w['ww66Example']={'source':src,'newVisible':not was_visible}
    # The V48 renderer would otherwise keep showing an unrelated old archive rather than the
    # validated replacement. Only replace when the new pair is independently matched and old
    # archive fails the same checks; retain the old record for rollback.
    old=w.get('ww48Example')
    if isinstance(old,dict) and (old.get('en'),old.get('es'))!=(en,es) and not matched(w,old.get('en') or '',old.get('es') or '') and matched(w,en,es):
     w['ww66PreviousArchive']=old;w['ww48Example']={'en':en,'es':es,'source':src}
    typ='authored' if src.startswith('V66 redactado') else 'archived' if src.startswith('recuperado') else 'sameSense' if src.startswith('misma entrada') else 'coursePair'
    st[typ]+=1;st['newVisible']+=int(not was_visible);source_counts[scope+' · '+typ]+=1
    if typ=='authored':used_new.add(src)
    detail.append([scope,cid or w.get('cid',''),w['id'],w['level'],w['de'],w['es'],src,str(not was_visible),en,es])
  st['baseAfter']+=int(has_base(w));st['visibleAfter']+=int(bool(has_visible(w)))
# Audit remaining gaps as appearances and distinct headword/gloss pairs; no generic fallback examples.
for l,st in stats.items():
 st['missingBefore']=st['total']-st['baseBefore'];st['missingAfter']=st['total']-st['baseAfter'];st['missingVisibleBefore']=st['total']-st['visibleBefore'];st['missingVisibleAfter']=st['total']-st['visibleAfter']
lex_stats['missingBefore']=lex_stats['total']-lex_stats['baseBefore'];lex_stats['missingAfter']=lex_stats['total']-lex_stats['baseAfter'];lex_stats['missingVisibleBefore']=lex_stats['total']-lex_stats['visibleBefore'];lex_stats['missingVisibleAfter']=lex_stats['total']-lex_stats['visibleAfter']
report={'scope':'Bilingual example coverage audit. Previously linked archives and same-sense pairs recovered; bilingual course pairs automatically matched by word and Spanish sense; new pairs authored. Automatic matching is not a full linguistic validation. Existing bilingual pairs are preserved. No new quiz generator or UI changes.','levels':{k:dict(v) for k,v in stats.items()},'dictionary':dict(lex_stats),'authoredPairsPrepared':authored_count,'authoredPairsUsed':len(used_new),'candidatePairs':len(pool),'sources':dict(source_counts),'remainingDistinctTermGloss':len({key(w) for c,w in words if not has_base(w)})}
with (r/'examples66_changes.tsv').open('w',encoding='utf-8',newline='') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n');writer.writerow(['scope','cid','id','level','term','gloss','source','newVisible','en','es']);writer.writerows(detail)
with (r/'examples66_pending.tsv').open('w',encoding='utf-8',newline='') as f:
 writer=csv.writer(f,delimiter='\t',lineterminator='\n');writer.writerow(['cid','id','level','term','gloss','archiveVisible']);writer.writerows([c['id'],w['id'],w['level'],w['de'],w['es'],int(bool(has_visible(w)))] for c,w in words if not has_base(w))
(r/'audit66.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False),flush=True)
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:]
# Technical patch application: exact substitutions with assertions. No rendering, style, randomization,
# or progression changes. The cloud module and PWA worker have separate regression tests.
from technical66 import patch_html
s=patch_html(s)
s=s.replace('WortWald English 65','WortWald English 66')
(r/'WortWald_English_66.html').write_text(s)
t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 66')
old='const bytes=Uint8Array.from(atob(payload),c=>c.charCodeAt(0));';assert old in t
t=t.replace(old,"let bytes;if(typeof Uint8Array.fromBase64==='function'){bytes=Uint8Array.fromBase64(payload);}else{const raw=atob(payload);bytes=new Uint8Array(raw.length);for(let i=0;i<raw.length;i++)bytes[i]=raw.charCodeAt(i);}")
(p/'WortWald_English_66_COMPACTO.html').write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
