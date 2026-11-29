"""Build the curated V56 literary dataset from the user's local PDFs (not shipped)."""
from pathlib import Path
import csv,json,re,hashlib,collections,random,sys,unicodedata
import fitz
r=Path(__file__).resolve().parent
folder=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/mnt/data/books56')
metadata={
'pride':('Pride and Prejudice.pdf','Pride and Prejudice','Jane Austen',1813,1342),
'christmas':('A Christmas Carol.pdf','A Christmas Carol','Charles Dickens',1843,46),
 'treasure':('Treasure Island.pdf','Treasure Island','Robert Louis Stevenson',1883,120),
 'littlewomen':('Little Women.pdf','Little Women','Louisa May Alcott',1868,514),
 'jungle':('The jungle book.pdf','The Jungle Book','Rudyard Kipling',1894,236),
 'gulliver':("Gulliver's Travels.pdf","Gulliver's Travels",'Jonathan Swift',1726,829),
 'crusoe':('Robinson Crusoe.pdf','Robinson Crusoe','Daniel Defoe',1719,521),
 'gatsby':('The Great Gasby.pdf','The Great Gatsby','F. Scott Fitzgerald',1925,64317),
 'hound':('The Hound of Barkervilles.pdf','The Hound of the Baskervilles','Arthur Conan Doyle',1902,2852),
 'expectations':('Great Expectations.pdf','Great Expectations','Charles Dickens',1861,1400),
 'oliver':('Oliver Twist.pdf','Oliver Twist','Charles Dickens',1838,730),
 'wuthering':('Wuthering Heights.pdf','Wuthering Heights','Emily Brontë',1847,768)}
# Exact page/excerpt selections are stored separately so this script does not randomly sample on rebuild.
selections=json.loads((r/'literary56_selections.json').read_text())
books={}; docs={}; hashes={}
for k,(filename,title,author,year,pg) in metadata.items():
 p=folder/filename; hashes[k]=hashlib.sha256(p.read_bytes()).hexdigest();docs[k]=fitz.open(p)
 books[k]={'title':title,'author':author,'year':year,'url':f'https://www.gutenberg.org/ebooks/{pg}','rights':'Original literary text only; edition rights to be checked before commercial distribution.'}
# Rules are grammatical or discourse functions, not word-identification tricks. Matched wording must be present in the excerpt.
rules=[
 (r'\b(?:as if|as though)\b','Introduces a comparison with an imagined situation','States the exact time of an event','Introduces the cause as a verified fact','Introduces an unrelated list','This expression presents a comparison as an appearance or imagined situation, not necessarily a fact.'),
 (r'\b(?:although|though)\b','Introduces a concession or contrast','Introduces a purpose','Introduces a chronological sequence','Introduces a direct command','The conjunction connects a statement with something that might be expected to contradict it.'),
 (r'\b(?:lest)\b','Introduces an outcome that is feared or to be avoided','Introduces a result that is certain','Introduces a completed action','Introduces a comparison of size','Lest marks a feared possibility; it is formal or literary.'),
 (r'\b(?:nor did|nor was|nor were)\b','Continues a negative idea with subject–auxiliary inversion','Introduces an affirmative question','Marks a future plan','Gives a direct instruction','After nor, the auxiliary precedes the subject while the negative coordination continues.'),
 (r'\b(?:had (?:been|looked|advanced|never seen|met|forgotten|mingled|made|done|had|changed|grasped|broken out|worked|scoured|satistified|satisfied|closed|wanted|bought|seen|learned|kept))\b','Places an event or state before another past reference point','Describes an action taking place now','Expresses a future intention','Gives an imperative','The past perfect links an earlier action or state to a later moment in the past.'),
 (r'\b(?:having been)\b','Introduces a prior action affecting the subject, in the passive','Introduces a future action performed by the subject','Introduces an independent question','Introduces a direct order','Having been plus a past participle forms a perfect passive participial clause.'),
 (r'\b(?:having disturbed|having had)\b','Refers to an action or experience preceding the main event','Marks an action that has not yet started','Introduces a direct command','Names the subject of the sentence','The perfect -ing form refers back to a prior action or experience.'),
 (r'\b(?:was|were) (?:soon )?(?:caught|placed|covered|blurred|filled|turned|cut off|obliged|found|born|attired|blocked|forced)\b','Uses be with a past participle to describe a passive action or resulting state','Uses the active present perfect','Uses a future conditional','Uses a direct imperative','The subject receives an action or is presented in its resulting state through be plus a past participle.'),
 (r'\b(?:could not help)\b','Expresses inability to avoid doing something','Expresses a refusal to provide assistance','Expresses an obligation imposed by law','Expresses an ability to solve a problem','Could not help + -ing means the action could not be avoided or resisted.'),
 (r'\b(?:would rather)\b','Expresses a preference','Describes an unavoidable duty','Marks a completed fact in the past','Asks for a precise measurement','Would rather introduces the preferred alternative.'),
 (r'\b(?:would stop|would go on|would come up)\b','Describes a repeated or characteristic past action','Introduces a present-day legal obligation','Describes a single event occurring now','Marks an instruction to the listener','In this past narrative, would expresses recurring or characteristic behaviour.'),
 (r'\b(?:neither money nor name)\b','Negates both alternatives together','Affirms both alternatives','Compares their relative size','Selects one alternative as certain','Neither ... nor coordinates two negative alternatives.'),
 (r'\b(?:not until)\b','Delays an event until the stated condition or time','Introduces a cause that precedes no event','Makes two events simultaneous by definition','Introduces a list of independent events','Not until emphasises that an event did not occur before a specified point.'),
 (r'\b(?:before)\b','Establishes an earlier point in time relative to another event','Introduces a contrast in social class','Introduces an example of a place','Expresses a comparison of quantity','Here before is temporal: it orders the events or marks earlier experience.'),
 (r'\b(?:because)\b','Introduces a reason','Introduces a concession','Introduces a condition','Introduces an example of size','Because connects an outcome or statement with its explanation.'),
 (r'\b(?:so that)\b','Introduces a purpose or intended result','Introduces a contrast between two people','Introduces a past time reference','Introduces a list of names','So that links an action with what it is intended to enable.'),
 (r'\b(?:who|whom)\b','Introduces a relative clause referring to a person','Introduces a relative clause referring only to a place','Introduces the main verb of an independent sentence','Introduces a comparison of quantities','Here the relative word introduces further information about a person mentioned earlier.'),
 (r',\s*which\b','Adds a relative clause giving further information','Introduces an imperative','Marks the end of an independent question','Introduces a numerical equation','The comma and which introduce additional information about a preceding noun or situation.'),
 (r'\b(?:while)\b','Connects actions or situations occurring at the same time','Expresses a future command','Identifies an object being owned','Introduces an exact measurement','While links simultaneous events or situations, often with a contrast.'),
 (r'\b(?:without (?:looking|starting|stopping))\b','Describes an action that does not take place alongside the main one','States an obligation to perform an extra action','Introduces a future event that must happen','Changes the main subject into a question','Without + -ing identifies an action absent from the main situation.'),
 (r'\b(?:no longer)\b','Indicates that a previous state has ended','Indicates a state that will never begin','Indicates a physical length only','Indicates an exact number','No longer means a situation that previously held does not hold now.'),
 (r'\b(?:if)\b','Introduces a condition or hypothetical possibility','Introduces a confirmed numerical total','Introduces an imperative order','Introduces a fixed definition','If introduces a condition or a hypothetical situation in this context.'),
 (r'\b(?:could|might|may)\b','Uses a modal auxiliary before a base verb','Uses a possessive determiner before a noun','Uses a past participle as a noun','Uses an adjective to compare two objects','The modal auxiliary combines with the base form of a verb to express possibility, ability or another modal meaning.'),
 (r'\b(?:but)\b','Introduces a contrast with the preceding idea','Introduces a reason','Introduces an example of a place','Introduces an exact quantity','But coordinates contrasting or unexpected information.'),
 (r'\b(?:hoping|leaving)\b','Introduces an -ing clause supplying a circumstance or accompanying action','Introduces a finite imperative','Introduces a possessive noun phrase','Introduces a future perfect tense','The -ing participle adds information to the main clause without introducing a separate finite verb.'),
 (r'\b(?:and)\b','Coordinates words, phrases or clauses','Introduces a negative question by itself','Marks a past perfect verb','Indicates possession','And is a coordinating conjunction linking elements of comparable grammatical status.')]
# Fallback third question is individually authored when there is no useful grammatical match.
extra={
'treasure:1':('grammar','What does the contrast between “At first” and “at last” organise?','A change in understanding over time','An exact measurement of distance','A sequence of commands','A list of people','The two time expressions contrast the initial assumption with a later realisation.'),
'jungle:6':('grammar','What does “for” introduce in the phrase “for no single wolf cared to fight”?','The reason for the silence','The person receiving an object','The duration of the silence','A future condition','Here for is a conjunction introducing an explanation of the hush.'),
'gatsby:5':('grammar','What is the function of “to rush out of the house”?','An infinitive phrase specifying the proposed action','A finite past-tense verb phrase','A direct imperative spoken by Daisy','A noun phrase naming a location','The to-infinitive specifies what the narrator thinks Daisy ought to do.'),
'crusoe:9':('grammar','What does “what if I had been shipwrecked there?” express?','A hypothetical alternative to what actually happened','A confirmed event on the African coast','A prediction about tomorrow','A request to identify the ship','The if-clause uses the past perfect to imagine an unreal past situation.'),
'oliver:7':('grammar','What does “would stop every now and then” describe?','A repeated action in the past','A single future action','A present obligation','An action that never happened','Would describes habitual action in this past narrative.'),
'pride:2':('style','What rhetorical structure shapes the sentence?','A qualified compliment followed by a criticism','A chronological account of an event','A list of questions addressed to the ladies','A formal definition of social rank','The praise is qualified by the adversative but before proud and conceited.'),
'christmas:1':('style','What is the effect of the repeated action verbs?','They accumulate physical symptoms of emotional coldness.','They create a sequence of instructions.','They shift the narration into the future.','They establish the time on a clock.','Froze, nipped, shrivelled and stiffened build a cumulative portrait.'),
 'christmas:4':('style','Which phrase is the clearest metaphor for the festive trades?','a glorious pageant','bargain and sale','dull principles','anything to do','The shops are described as if their displays formed a grand spectacle.'),
 'treasure:8':('style','Why are roughened, reddened and lined placed together?','To build a cumulative visual impression','To introduce three unrelated speakers','To indicate three different periods of the day','To provide a numerical calculation','The three participles successively add details to the same face.'),
 'littlewomen:2':('style','Which term is borrowed from the theatre?','dress circle','blue and yellow','a dozen girls','christmas night','A dress circle is a seating area in a theatre; the bed is imaginatively assigned that role.'),
 'littlewomen:3':('grammar','What does the opening construction “Simple as the toilets were” mean?','Although the preparations or outfits were simple','Because the outfits were expensive','After the outfits became complicated','If the outfits became simple in the future','Adjective + as + subject + verb is a literary concessive construction.'),
 'jungle:2':('style','How does the capitalised nickname “The Demon” function?','It evokes a fearsome reputation.','It gives a precise measurement.','It denotes a geographical location.','It describes a musical instrument.','The nickname condenses the character’s formidable reputation into a vivid label.'),
 'jungle:5':('style','What opposition is established by “the Panther” and “no man’s plaything”?','Self-determination versus being treated as an object','Daylight versus darkness','Hunger versus thirst','Youth versus old age','The two labels contrast an autonomous identity with captivity.'),
 'gulliver:1':('style','Why does the passage take the form of a question?','To challenge the apparent legitimacy of an inverted social order','To obtain the dimensions of the vehicle','To ask for a timetable','To identify an unknown animal species','The rhetorical question conveys indignation rather than seeking factual information.'),
 'gulliver:8':('style','Which detail gives the spectacle a sense of scale?','about five hundred persons','their business','their master','their entry','The approximate number of attendants makes the arrival seem imposing.'),
 'gulliver:10':('style','What does the adverb “solemnly” contribute?','An emphatic, serious tone of denial','A playful mood of amusement','A neutral description of the weather','A precise date for the accusation','The adverb reinforces the seriousness of the declaration.'),
 'crusoe:7':('style','How is the narrator’s reasoning organised?','As an enumerated list of favourable conditions','As a conversation between three speakers','As a set of contrasting historical periods','As a sequence of rhetorical questions','The explicit first, second and third markers structure the reasons.'),
 'crusoe:8':('style','Which phrase breaks the measured narrative with an exclamation?','Oh, my powder!','the lightning itself','the thought which darted','I was not so much surprised','The abrupt exclamation reproduces the immediate urgency of the thought.'),
 'gatsby:1':('style','What does the parenthetical dash-delimited comparison contribute?','It supplies a modern cinematic image of rapid growth.','It identifies the title of a film.','It replaces the narrator’s personal viewpoint with a scientific report.','It establishes the precise year of the scene.','The dash-delimited comparison interrupts the narrative briefly with a cinematic analogy.'),
 'gatsby:6':('style','What is the effect of “absolutely nothing” at the end?','It undercuts the image of a Main Street.','It promises a densely populated settlement.','It describes the brick colour.','It introduces a new character.','The final emphatic negation makes the comparison with a Main Street ironic.'),
 'gatsby:10':('style','What does the repeated word “all” create?','Parallelism in the collective portrait','A direct quotation from each man','A contrast between past and future tenses','A question about the exact number present','The repeated all + descriptive phrase creates a rhythmic parallel structure.'),
 'hound:1':('style','What does the accumulation of facial details achieve?','It gives the portrait a sharp, observant quality.','It makes the man impossible to visualise.','It shifts the narration to an unrelated landscape.','It provides a medical diagnosis.','Nose, eyes and glasses build an increasingly specific visual portrait.'),
 'hound:6':('style','Which expression indicates that time has already passed?','long ere this','gravel page','curious peasants','by the rain','Ere is a literary word for before; the phrase means long before now.'),
 'expectations:9':('style','Which words explicitly establish two narrative time perspectives?','then and now','deep and natural','Biddy and everything','why and why','The paired adverbs contrast the experiencing self and the later narrating self.'),
 'oliver:2':('style','What does “deeply cogitating in his mind” emphasise?','His preoccupation with finding a solution','His indifference to his debts','His rapid physical movement','His ability to speak multiple languages','The slightly elaborate phrasing emphasises mental activity.'),
 'oliver:8':('style','What does the repeated phrase “a bunch of” do?','It draws a comic parallel between whiskers and keys.','It describes two kinds of flowers.','It indicates two successive speakers.','It explains the origin of the yard.','The repeated wording links two quite different visual details.'),
 'wuthering:3':('style','What role does the parenthetical remark play?','It inserts the narrator’s speculation about the value of the page.','It identifies an official publication date.','It introduces Joseph’s direct speech.','It gives instructions for making the drawing.','The aside quite a treasure, probably is an evaluative interruption.'),
 'wuthering:8':('style','What does the sequence of brief clauses convey?','A rapid movement from attempted eating to visible distress','A long, uneventful period of sleep','An exact measurement of the meal','A discussion of a future plan','The clauses move quickly from lifting the food to tears.'),
 'wuthering:9':('style','Which expression qualifies the speaker’s admission of dislike?','she never took an aversion to me, though','after infancy was past','I own I did not like her','trying to bring down her arrogance','The final clause acknowledges that the dislike was not reciprocated.'),
}
# Additional grammar items with specifically chosen contextual wording for short readings.
short_extra={
'gatsby':('grammar','What tense is “talked”?','Past simple','Present simple','Past perfect','Future simple','Talked is the regular past simple form of talk.'),
'hound':('grammar','What does “from” indicate here?','The source or place the object comes out of','The object’s colour','A future time','A comparison of height','From identifies the starting point of the movement.'),
'expectations':('grammar','What does “without stopping” tell us?','He did not stop while running home.','He stopped many times.','He did not run at all.','He stopped before leaving.','Without + -ing excludes the action mentioned.'),
'christmas':('grammar','Which two past simple verbs describe the people’s actions?','had and bowed','books and papers','their and him','hands and to','Had and bowed are both finite past simple verbs in this sentence.'),
'jungle':('grammar','Why is “little” used instead of “few” here?','Talking is treated as an uncountable activity.','Talking is a plural countable object.','Little always means young.','Few can only describe places.','Little modifies uncountable quantities; few modifies plural countable nouns.'),
'littlewomen':('grammar','Which word connects the last action to the earlier ones?','and','in','her','to','And joins the final verb phrase to the preceding actions.'),
'oliver':('grammar','What voice is used in “was found”?','Passive','Active imperative','Active future','Present perfect active','Was + found forms a past simple passive; the agent is not stated.'),
'pride':('grammar','What form follows the modal “must”?','The base form of a verb','A past participle with have','A verb ending in -s','An infinitive with to','Must is followed by the bare infinitive speak.'),
'wuthering':('grammar','Which expression tells us that the snowfall started?','began to drive','The snow','thickly','at the window','Began to + infinitive marks the start of an action.'),
 'treasure':('grammar','Which word intensifies the adjective “silent”?','very','man','was','custom','Very is an adverb of degree modifying silent.')}

def clean(t,k,i):
 # PDF line-wrap artefacts, with explicit corrections of word spacing. Retain historical spelling and original punctuation.
 for a,b in [('yel low','yellow'),('conservato ry','conservatory'),('Ifelt','I felt'),('Ihad','I had'),('Icould','I could'),('be hold','behold'),('men tion','mention'),('fre quently','frequently')]:t=t.replace(a,b)
 if k=='gatsby' and i==8:t='Mrs. '+t
 if k=='jungle' and i==7:t=t.removeprefix('Go!’ ')
 if k=='wuthering' and i==8:t=t.split('’ ',1)[1]
 return t

def norm(t):return re.sub(r'[\s\-\u00ad]+','',unicodedata.normalize('NFKC',t)).replace('’',"'").replace('‘',"'").casefold()
def qa(typ,prompt,ans,b,c,d,ex):
 choices=[ans,b,c,d];assert len(set(choices))==4 and all(choices);return {'type':typ,'prompt':prompt,'answer':ans,'choices':choices,'explain':ex}

def grammar(t):
 for pat,ans,b,c,d,ex in rules:
  m=re.search(pat,t,re.I)
  if not m:continue
  # Relative who must actually be relative, not a quoted question or wh-complement.
  if pat==r'\b(?:who|whom)\b' and re.search(r'\b(?:who|whom)\b',t,re.I):
   if not re.search(r'(?:,|\b(?:man|master|soldiers|boy|clerk|those|cooks|butlers|ladies|woman))\s+(?:who|whom)\b',t,re.I):continue
  # Before must be temporal; avoid spatial before me etc.
  if pat==r'\b(?:before)\b' and re.match(r'\s+(?:me|him|her|them|us|thee)\b',t[m.end():],re.I):continue
  # If in these selections is conditional, not an indirect question.
  start=max(0,m.start()-23); end=min(len(t),m.end()+32)
  while start>0 and not t[start-1].isspace():start-=1
  while end<len(t) and not t[end].isspace():end+=1
  quote=t[start:end].strip().strip(' ,;:.')
  if start:quote='… '+quote
  if end<len(t):quote+=' …'
  feature=m[0].strip(' ,')
  # include exact feature rather than relying on punctuation in the excerpt boundary
  return qa('grammar',f'What is the grammatical function of “{feature}” in “{quote}”?',ans,b,c,d,ex)
 return None

def chapter(level,k):
 if level=='A2':return {'gatsby':'A2-04','hound':'A2-10','expectations':'A2-10','christmas':'A2-12','jungle':'A2-36','littlewomen':'A2-26','oliver':'A2-08','pride':'A2-09','wuthering':'A2-19','treasure':'A2-09'}[k]
 return {'B1':'B1-36','B2':'B2-47','C1':'C1-47','C2':'C2-47' if k=='pride' else 'C2-51'}[level]
passages=[]; review=[]
advanced={('pride',9),('christmas',1),('gulliver',10),('gatsby',6),('gatsby',10),('hound',5),('wuthering',6),('expectations',9)}
def add(k,i,level,page,t,rest,short=False):
 if (k,i) in advanced and not short:level='C2'
 q,a,b,c,d,ex,term,va,vb,vc,vd=rest
 source=docs[k][page-1].get_text();assert norm(t) in norm(source),(k,i,t)
 assert norm(term) in norm(t),(k,i,term,t)
 corrections=[]
 for old,new in [("satistified","satisfied"),("father’ good","father’s good")]:
  if old in t:corrections.append({'original':old,'display':new});t=t.replace(old,new)
 typ='comprehension' if level in ('A2','B1') else 'interpretation'
 questions=[qa(typ,q,a,b,c,d,ex),qa('vocabulary',f'What does “{term}” mean in this extract?',va,vb,vc,vd,f'In this context, “{term}” means {va[0].lower()+va[1:]}.')]
 ex3=short_extra[k] if short else extra.get(f'{k}:{i}')
 if ex3:questions.append(qa(*ex3))
 else:
  g=grammar(t)
  if g:questions.append(g)
  else:review.append([k,i,t])
 # Deterministically rotate authored answer positions; runtime also shuffles.
 for j,x in enumerate(questions):
  rng=random.Random(f'ww56:{k}:{i}:{j}');rng.shuffle(x['choices'])
 pid=f'v56-{k}-{i:02}' if not short else f'v56-{k}-a2'
 passages.append({'id':pid,'book':k,'level':level,'cid':chapter(level,k),'section':f'PDF aportado · p. {page}','text':t,'questions':questions,'spoilerReview':'Selected excerpt from early part of the novel; not a plot summary. May contain period language.','sourceFile':metadata[k][0],'sourcePage':page,'sourceSha256':hashes[k],'editorialCorrections':corrections})
for row in csv.reader((r/'literary56_questions.tsv').open(),delimiter='|'):
 k,i,level,*rest=row;i=int(i);p=selections[k][i-1];t=clean(p['text'],k,i);add(k,i,level,p['page'],t,rest)
for row in csv.reader((r/'literary56_short.tsv').open(),delimiter='|'):
 k,page,t,*rest=row;add(k,0,'A2',int(page),t,rest,True)
print('Missing third question:',review)
result={'books':books,'passages':passages,'excluded':['1984.pdf','Tarzan of the Apes.pdf','The Time Machine.pdf'],'sourceNote':'User-supplied Planet eBook PDFs, source page numbers refer to PDF pages; original prose only, no images or modern editorial material. Edition and territorial rights are not cleared.'}
(r/'literary56.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
print('Passages',len(passages),'questions',sum(len(p['questions']) for p in passages),'levels',collections.Counter(p['level'] for p in passages))
