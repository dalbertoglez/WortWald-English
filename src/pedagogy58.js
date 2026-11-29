/* V58: chapter-local contexts, sense-scoped equivalences, and early-level selection.
   No mutation of saved attempts, grading thresholds, progress keys or unlock predicates. */
const ww58Basic=c=>c&&['A1','A2'].includes(c.level);
const ww58RxEscape=x=>x.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
for(const [term,gloss,note,alt] of EN.ww58.senses){
 const g=ww57Surface(gloss),a=ww57Surface(term);
 ww57SenseNotes.set(a+'|'+g,note);
 if(alt){const forms=[a,...alt.split('|').map(ww57Surface)];ww57OpenPairs.push([forms,new RegExp('^'+ww58RxEscape(g)+'$','i')]);for(const x of forms)ww57SenseNotes.set(x+'|'+g,note);}
}
// Do not treat different lexical senses as general synonyms. Clarify only dictionary prompts,
// never a dictated form, a grammatical transformation, a regional contrast or a saved item.
function ww58Context(c,q){
 if(!ww58Basic(c)||!q||!Number.isInteger(q.wordIdx)||q.audio||q.scene||q.enGrammar||ww57Explicit(q)||en30FullFormPrompt(q)||!['choice','type','freeTranslate'].includes(q.kind))return q;
 const w=c.words[q.wordIdx],m=w?.ww58Sense;if(!m)return q;
 const reverse=ww57Surface(q.answer)===ww57Surface(w.de)&&!!ww57Gloss(q);
 if(reverse)return ww57CleanChoices(ww57Clarify(q));
 if(q.choices&&ww57Surface(q.answer)===ww57Surface(w.es)&&/^¿Qué significa «[^»]+»\?$/i.test(q.prompt)&&w.example&&w.exampleEs){
   // Only append an example that explicitly contains this lemma or an authored inflection.
   if(w.ww38?.span&&w.example.includes(w.ww38.span)||new RegExp('(?<![a-z])'+ww58RxEscape(w.de)+'(?![a-z])','i').test(w.example))return {...q,prompt:q.prompt+' Contexto: '+w.example,ww58SenseContext:true};
 }
 return q;
}
const ww58BankBase=en11Catalogue,ww58Cache=new Map();
en11Catalogue=function(c){const base=ww58BankBase(c);if(!ww58Basic(c))return base;const old=ww58Cache.get(c.id);if(old?.base===base)return old.result;const result=base.map(q=>ww58Context(c,q)).filter(q=>!q.choices||q.choices.length>=2);const used=new Set(result.map(q=>q.uid));for(const q of EN.ww58.contexts[c.id]||[]){if(!used.has(q.uid))result.push(enQ(c,{...q,choices:[...q.choices]}));}ww58Cache.set(c.id,{base,result});if(ww58Cache.size>5)ww58Cache.delete(ww58Cache.keys().next().value);return result;};
WWEnglish.fullBank=id=>en11Catalogue(chapterById(id));WWEnglish.bank=WWEnglish.fullBank;
// Test the target and distractors. These are conservative exclusion rules, not a CEFR classifier.
const ww58PerfectA1=/\b(?:has|have|had|hasn't|haven't|hadn't)\s+(?:already\s+|just\s+|never\s+|ever\s+|not\s+)?(?:been|gone|done|eaten|seen|taken|written|made|finished|worked|visited|arrived|left|spoken|bought|heard|lost|found|met|read|forgotten|decided|received|learned|learnt)\b/i;
const ww58AboveA2=/\b(?:may|might|must|could|should|would) have (?:been|[a-z]+ed|eaten|gone|seen|done|taken|had|made|left|written|read|come|got)\b|\b(?:had been being|has been being|have been being)\b/i;
const ww58Meta=/\b(?:word cards?|glossary|word of the day)\b|\b(?:reads?|writes?|copies|repeats|underlines)\s*[:,]?\s*["“][^"”]{1,35}["”]|which (?:word|expression|term) appears in (?:their|the|his|her) notes|which drawer should|card says [“"]|our english class today is about/i;
function ww58Difficulty(q,c){if(!ww58Basic(c)||!q)return '';const t=ww57ExamText(q)+' '+(q.choices||[]).join(' ');if(ww58Meta.test(t))return 'ww58-artificial-context';if(ww58AboveA2.test(t))return 'ww58-modal-perfect';if(c.level==='A1'&&/\b(?:proposal|hypothesis|notwithstanding|committee|causation|subsequently|accreditation)\b/i.test(t))return 'ww58-advanced-lexicon';if(c.level==='A2'&&/\b(?:rarely does|not until .{1,40} did|only after .{1,40} did)\b/i.test(t))return 'ww58-formal-inversion';if(c.level==='A1'&&(ww58PerfectA1.test(t)||/\b(?:was|were) (?:sold|built|written|made|invited|cancelled|delayed|repaired|delivered|stolen)\b/i.test(t)))return 'ww58-above-A1';return '';}
const ww58IssueBase=ww57LevelIssue;ww57LevelIssue=function(q,c){return ww58IssueBase(q,c)||ww58Difficulty(q,c);};
const ww58UnitBase=en20Adapt;en20Adapt=function(raw){const q=ww58UnitBase(raw),c=chapterById(raw.cid||raw.ww33Source);if(q&&ww58Basic(c)&&ww58Difficulty(q,c))return null;return q;};
// Prefer authored local comprehension in the regular practice, without changing session counts.
// The V42 practice builder already prefers ww42Original in contextual reading/listening.
const ww58FreshBase=en10Fresh;en10Fresh=function(c,i,seed){const parts=ww58FreshBase(c,i,seed);if(!ww58Basic(c)||![3,5].includes(i))return parts;const authored=(EN.ww58.contexts[c.id]||[]).find(q=>q.kind===(i===3?'scene':'listen'));if(!authored||parts.flat().some(q=>q.uid===authored.uid))return parts;let best=null;for(let a=0;a<parts.length;a++)for(let b=0;b<parts[a].length;b++){const q=parts[a][b];if(!q.choices||q.ww46Passage||!en34Own(c,q)||q.enGrammar||Number.isInteger(q.wordIdx))continue;const eligible=i===3?['scene','ww9Infer','ww9Critical'].includes(q.kind)&&q.scene: ['listen','ww15Radio','ww12Phone'].includes(q.kind)&&(q.audio||q.lines);if(!eligible)continue;const score=ww58Difficulty(q,c)?2:q.en11Scenario?1:0;if(!best||score>best.score)best={a,b,score};}if(!best)return parts;const out=parts.map(p=>p.slice());const old=out[best.a][best.b];out[best.a][best.b]=enQ(c,{...authored,choices:en10Random((seed^0x580ace)>>>0,()=>shuffle(authored.choices.slice())),en09Part:old.en09Part,ww58Replacement:true});return out;};
WWEnglish.seededParts=(id,i,seed)=>en10Fresh(chapterById(id),i,seed);WWEnglish.parts=(id,i)=>en10Fresh(chapterById(id),i,123);WWEnglish.queue=(id,i)=>WWEnglish.parts(id,i).flat();
const ww58LexHTML=en38LexHTML;en38LexHTML=function(w,flash=false){let html=ww58LexHTML(w,flash),m=w?.ww58Sense;if(!m)return html;const extra=`<p><b>Acepción:</b> ${esc(m.note)}</p>`+(m.alternatives.length?`<p><b>Equivalentes ingleses en esta acepción:</b> ${m.alternatives.map(esc).join(' · ')}</p>`:'');return html?html.replace(/<\/section>$/,extra+'</section>'):`<section class="ww38-lex-card">${extra}</section>`;};
WWEnglish.v58={version:58,contexts:id=>EN.ww58.contexts[id]||[],difficulty:ww58Difficulty,progression:id=>{const c=chapterById(id);return c?{new:c.ww32.newGrammar,review:c.ww32.reviewGrammar,routeNew:c.ww33.newGrammar,routeReview:c.ww33.grammarReview}:null;},judge:ww57Judge,stats:()=>({chapters:EN.ww58.chapters,progressionFixes:EN.ww58.progressionFixes,exampleCounts:EN.ww58.exampleCounts})};
