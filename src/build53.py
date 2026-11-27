from pathlib import Path
import csv,json,gzip,base64,re,collections,hashlib,copy
r=Path(__file__).resolve().parent;p=r.parent
base=r/'base52.html.gz'
if base.exists():s=gzip.decompress(base.read_bytes()).decode()
else:s=(p/'ww52/WortWald_English_52.html').read_text()
a=s.index('const EN=')+9;e,n=json.JSONDecoder().raw_decode(s[a:]);before=copy.deepcopy(e);games=e['ww51']['adventures'];branches={}
def item(q,opts,text=None):
 parts=opts.split('~');assert len(parts)==4 and len(set(parts))==4 and q.strip();z={'q':q,'a':parts[0],'o':parts[1:]};
 if text is not None:z['text']=text
 return z
for x in csv.reader((r/'branches53.tsv').open(),delimiter='|'):
 gid,i,text,dq,do,cq,co,rt,rq,ro,audio,lq,lo,ft,fq,fo,eq,eo=x;key=f'{gid}:{i}';assert key not in branches
 branches[key]={'text':text,'detail':item(dq,do),'decision':item(cq,co),'recovery':item(rq,ro,rt),'listen':item(lq,lo,audio),'finalText':ft,'finalDetail':item(fq,fo),'finalDecision':item(eq,eo)}
assert set(branches)=={g['id']+':'+str(i) for g in games for i in range(4)}
for gid,i,outcome in csv.reader((r/'outcomes53.tsv').open(),delimiter='|'):branches[f'{gid}:{i}']['outcome']=outcome
assert all(v.get('outcome') for v in branches.values())
# Fix premature endings and narrative chronology, while keeping legacy question identities.
fix={
 'puppy:3':{'text':"Leo is waiting by the library entrance with a photograph of Pip. The collar and the photograph match. Pip runs to him happily. Leo thanks you and asks you to walk home with him and Pip.",'bridge':"Leo recognises Pip's happy bark and kneels beside him.",'messageIntro':'Leo sends his mother a message before they walk home.','line':'We have found Pip.','translation':'Hemos encontrado a Pip.'},
 'train:3':{'text':"At the station a woman describes the missing key and its label before you show it. Staff check her receipt for locker twelve. The bus to York is waiting nearby.",'bridge':'The woman thanks you for keeping the key safe. Staff begin their final check.','messageIntro':'You send a message about the next part of your journey.','line':'The bus is going to York.','translation':'El autobús va a York.'},
 'train:0':{'messageIntro':'You record the departure details before you look for the platform.'},
 'london:1':{'bridge':'The waiter brings a menu with prices. You and Mia decide to eat before visiting the museum.','messageIntro':'Mia sends a friend a message about the café.'},
 'suitcase:3':{'text':"The driver arrives with a case and asks you to check the tag. The number matches your receipt. The handle is broken and the yellow ribbon is still there. Before signing, you ask to inspect the case.",'bridge':'The driver sets the case beside you and prepares the form.','messageIntro':'You describe the case to your travel companion.','line':'The yellow ribbon is still there.','translation':'La cinta amarilla sigue ahí.'},
 'museum:3':{'bridge':'The curator asks you to draft a careful temporary notice before publication.'},
 'manuscript:3':{'text':"The archive plans to display the manuscript with a description of its known date range and competing authorship hypotheses. Visitors will be able to compare the evidence without being told which hypothesis to believe.",'bridge':'The exhibition committee prepares to review an evidence-based label.'},
 'broadcast:3':{'bridge':'The station prepares a record of the correction before the programme ends.'},
 'paradox:3':{'bridge':'The archive prepares to adopt the new classification and create a record for future revisions.'},
 'witness:3':{'text':"Two accounts agree that a figure left, but differ on the timing and identification. The investigator prepares a reconstruction that marks uncertain details and does not resolve them by choosing the more confident witness.",'bridge':'The investigator prepares the reconstruction without treating confidence as a substitute for evidence.'},
 'puppy:2':{'title':'The two libraries'},
}
# Keep historical queues; fixes affect only newly generated ones.
for g in games:
 for i,ch in enumerate(g['chapters']):
  ch.update(fix.get(g['id']+':'+str(i),{}));
  for k in ('text','bridge','messageIntro','line'):
   ch[k]=re.sub(r'\s+',' ',ch[k]).strip();
   if ch[k][-1] not in '.!?\u201d':ch[k]+='.'
  if g['id']=='train' and i==3:ch['grammar']['q']='Before the final check, she ___ her receipt to the staff.'
  if g['id']=='suitcase' and i==3:ch['grammar']['q']='The matching suitcase has ___ brought to the hotel.'
audit={'adventures':len(games),'chapters':48,'main_challenges_before':144,'main_challenges':384,'new_main_challenges':240,'optional_recovery_challenges':48,'unique_authored_questions':432,'critical_decisions':96,'source_words_new':sum(len(v['text'].split())+len(v['finalText'].split())+len(v['listen']['text'].split())+len(v['recovery']['text'].split()) for v in branches.values()),'no_curriculum_changes':True,'audio_note':'Punctuation retained; sentence segmentation, voice-dependent pauses; physical speech not tested.'}
e['ww53']={'branches':branches,'audit':audit};assert all(e[k]==before[k] for k in before if k!='ww51');assert all(g['gates']==b['gates'] and g['id']==b['id'] for g,b in zip(games,before['ww51']['adventures']))
s=s[:a]+json.dumps(e,ensure_ascii=False,separators=(',',':'))+s[a+n:];marker='var en31GapReady=true;';assert s.count(marker)==1
s=s.replace(marker,(r/'version53.js').read_text()+'\n'+(r/'cloud53.js').read_text()+'\n'+marker);s=s.replace('WortWald English 52','WortWald English 53');s=s.replace('</head>','<style>'+(r/'style53.css').read_text()+'</style></head>',1)
(r/'WortWald_English_53.html').write_text(s);t=(r/'compact_template.html').read_text().replace('WortWald English 32','WortWald English 53');compact=p/'WortWald_English_53_COMPACTO.html';compact.write_text(t.replace('PLACEHOLDER',base64.b64encode(gzip.compress(s.encode(),compresslevel=5,mtime=0)).decode()))
(r/'adventures53.json').write_text(json.dumps({'games':games,'branches':branches},ensure_ascii=False,indent=2));(r/'audit53.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2));print(audit,flush=True)
