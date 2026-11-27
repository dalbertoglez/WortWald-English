/* V53 narrative decisions, consequences and punctuation-aware narration. */
const en53OldQueue=en51Queue;
const en53StoryData=EN.ww53.branches;
function en53SceneQuestion(g,i,n,item,scene,kind='scene',extra={}){
 const c=chapterById(en51Milestone(g,i));
 return enQ(c,{kind,cat:kind==='listen'?'Escucha · mensaje de la misión':extra.en53Critical?'Decisión de la aventura':'Comprensión · siguiente pista',prompt:item.q,answer:item.a,choices:shuffle([item.a,...item.o]),skill:kind==='listen'?'listening':'reading',explain:'Pista correcta: '+item.a, ...(kind==='listen'?{audio:scene,speaker:'Oliver'}:{scene}),en51Adventure:g.id,en51Chapter:i,level:g.level,en51Step:n,uid:`en53:${g.id}:${i}:${n}`,en53Expanded:true,...extra});
}
function en53Recovery(g,i){const d=en53StoryData[g.id+':'+i];return en53SceneQuestion(g,i,4,d.recovery,d.recovery.text,'scene',{uid:`en53:${g.id}:${i}:recovery`,en53Critical:'recovery',en53Side:true});}
en51Queue=function(g,i){const old=en53OldQueue(g,i),d=en53StoryData[g.id+':'+i];if(!d)return old;old.forEach(q=>q.en53Expanded=true);return [...old,
 en53SceneQuestion(g,i,3,d.detail,d.text),
 en53SceneQuestion(g,i,4,d.decision,d.text,'scene',{en53Critical:'route'}),
 en53SceneQuestion(g,i,5,d.listen,d.listen.text,'listen'),
 en53SceneQuestion(g,i,6,d.finalDetail,d.finalText),
 en53SceneQuestion(g,i,7,d.finalDecision,d.finalText,'scene',{en53Critical:'final'})];};
// Decision errors have consequences rather than automatic repair of the same question.
const en53AnswerBase=answerCurrent;
answerCurrent=function(value){const a=progress.active,q=a?.queue?.[a.at];if(!a?.en51Adventure||!q?.en53Critical||a.feedback)return en53AnswerBase(value);
 const result=en53AnswerBase(value);if(!a.feedback||progress.active!==a)return result;
 clearTimeout(pendingAuto);
 if(!a.feedback.correct){delete a.ww12Errors?.[ww12ErrorKey(q)];
  if(q.en53Critical==='route'&&!a.ww12OutOfLives){const g=en51ById.get(a.en51Adventure.id);a.en53Detour=true;a.queue.splice(a.at+1,0,en53Recovery(g,a.en51Adventure.chapter));}
  else {a.en53Failure=q.en53Critical==='recovery'?'La segunda decisión no ha permitido recuperar la misión.':q.en53Critical==='final'?'La última decisión contradice una condición necesaria de la misión.':'Se han agotado los intentos.';a.ww12OutOfLives=true;}
 }else if(q.en53Critical==='recovery')a.en53Recovered=true;
 save();render();return result;
};
const en53NextBase=nextLessonStep;
nextLessonStep=function(){const a=progress.active;if(a?.en51Adventure&&a.feedback&&a.en53Failure){ww17ClearSound();return en51End(a,false);}return en53NextBase();};
const en53EndBase=en51End;
en51End=function(a,success){const m=a.en51Adventure,g=en51ById.get(m.id),reason=a.en53Failure||'Has agotado tus intentos. Revisa las pistas antes de volver a jugar.';const result=en53EndBase(a,success);const toast=document.getElementById('toast');if(toast)toast.innerHTML='';if(!g)return result;if(success){const outcome=en53StoryData[g.id+':'+m.chapter]?.outcome;if(!outcome)return result;const d=document.createElement('dialog');d.className='en53-gameover en53-win';d.setAttribute('aria-labelledby','en53-win-title');d.innerHTML=`<small>WORTWALD GAMES · ${esc(g.level)}</small><h2 id="en53-win-title">MISSION COMPLETE</h2><p>${esc(g.title)} · ${esc(g.chapters[m.chapter].title)}</p><p lang="en">${esc(outcome)}</p><div class="en53-actions"><button type="button">Volver a aventuras</button></div>`;document.body.append(d);const close=()=>{d.close();d.remove();};d.querySelector('button').onclick=close;d.addEventListener('cancel',e=>{e.preventDefault();close();});d.addEventListener('click',e=>{const b=d.getBoundingClientRect();if(e.target===d&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))close();});d.showModal();return result;}
 const d=document.createElement('dialog');d.className='en53-gameover';d.setAttribute('aria-labelledby','en53-over-title');d.innerHTML=`<small>WORTWALD GAMES · ${esc(g.level)}</small><h2 id="en53-over-title">GAME OVER</h2><p>${esc(g.title)} · ${esc(g.chapters[m.chapter].title)}</p><p>${esc(reason)}</p><p>El capítulo no se ha aprobado. Los capítulos completados anteriormente se conservan.</p><div class="en53-actions"><button type="button" data-en53-retry>Reintentar capítulo</button><button type="button" data-en53-back>Volver a aventuras</button></div>`;
 document.body.append(d);const close=()=>{d.close();d.remove();};d.querySelector('[data-en53-retry]').onclick=()=>{close();en51Open(g.id,m.chapter);};d.querySelector('[data-en53-back]').onclick=close;d.addEventListener('cancel',e=>{e.preventDefault();close();});d.addEventListener('click',e=>{const b=d.getBoundingClientRect();if(e.target===d&&(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom))close();});d.showModal();return result;
};
const en53PolishBase=en51Polish;
en51Polish=function(){const ret=en53PolishBase();const a=progress.active,q=a?.queue[a.at];if(!a?.en51Adventure||!q?.en53Expanded)return ret;const toast=document.getElementById('toast');if(toast?.textContent.includes('Modo de pruebas activo'))toast.innerHTML='';const g=en51ById.get(a.en51Adventure.id),ch=g.chapters[a.en51Adventure.chapter];
 const h=root.querySelector('.en51-h-status small'),stage=root.querySelector('.en51-story-head'),meter=stage?.querySelector('.en51-meter i');
 const label=q.en53Side?'RUTA ALTERNATIVA · recuperación':q.repair||q.retry?'REPARACIÓN LINGÜÍSTICA':q.en53Critical==='route'?'DECISIÓN CRÍTICA':q.en53Critical==='final'?'DECISIÓN FINAL':q.kind==='listen'?'ESCUCHA · NUEVO MENSAJE':q.kind==='scene'?'INVESTIGA LA PISTA':q.kind==='dictation'||q.kind==='bank'?'TRANSMITE EL MENSAJE':'GRAMÁTICA EN CONTEXTO';
 const n=Math.min(8,(q.en51Step||0)+1);if(h)h.textContent=q.en53Side?'DESVÍO':`RETO ${n}/8`;
 if(meter)meter.style.width=`${100*n/8}%`;
 const s=stage?.querySelector('.en51-meter + small');if(s)s.textContent=label+' · '+(q.en53Side?'recupera la misión':`reto ${n}/8`);
 if(stage){const note=document.createElement('p');note.className='en53-route-note';note.textContent=a.en53Failure?'La misión terminará al continuar.':q.en53Side?'Has tomado un camino equivocado. Esta es tu oportunidad de recuperar la misión.':a.feedback&&!a.feedback.correct&&q.en53Critical==='route'&&a.en53Detour?'La decisión ha provocado un desvío. Continúa para intentar recuperar la misión.':a.en53Recovered?'Ruta recuperada. La historia continúa.':q.en53Critical==='final'?'Decisión definitiva: una respuesta equivocada termina la partida.':q.en53Critical==='route'?'Una decisión equivocada abrirá una ruta alternativa.':'Sigue las pistas antes de tomar una decisión.';stage.append(note);}
 const reinforcement=root.querySelector('.play-bottom .bottom-inner > span');if(reinforcement&&/intentos para reforzar|errores por reparar/i.test(reinforcement.textContent)){const n=Object.keys(a.ww12Errors||{}).length;reinforcement.textContent=n?`${n} ${n===1?'error lingüístico pendiente':'errores lingüísticos pendientes'}`:q.en53Side?'Ruta alternativa':'Misión en curso';}
 if(q.en53Critical){const t=root.querySelector('.play-title');if(t)t.textContent=q.en53Critical==='final'?'Toma la decisión final':q.en53Side?'Recupera la misión':'Elige tu camino';}
 return ret;
};
// Preserve punctuation and split only at sentence boundaries. Use a short explicit pause
// between sentences; commas, colons and semicolons remain intact for the selected TTS voice.
// The owner and token guards cancel queued speech as soon as the screen changes.
function en53SpeechParts(text){const clean=String(text||'').replace(/\s+/g,' ').trim();if(!clean)return [];if(typeof Intl.Segmenter==='function')return [...new Intl.Segmenter('en',{granularity:'sentence'}).segment(clean)].map(x=>x.segment.trim()).filter(Boolean);return clean.match(/[^.!?]+(?:[.!?]+[”"’']*|$)/g)?.map(x=>x.trim()).filter(Boolean)||[clean];}
const en53SpeechBase=ww17QueueSpeech;
ww17QueueSpeech=function(lines,slow=false,failed=null){const a=progress.active;if(!a?.en51Adventure)return en53SpeechBase(lines,slow,failed);const parts=(lines||[]).flatMap(x=>en53SpeechParts(x.text).map(text=>({...x,text})));if(!window.speechSynthesis||!parts.length){failed?.();return false;}const syn=window.speechSynthesis,owner=en35Owner(),token=++en34SpeechToken;const live=()=>token===en34SpeechToken&&en35Equal(owner,en35Owner())&&!document.hidden;
 const say=(i,retry=false)=>{if(!live()||i>=parts.length)return;const x=parts[i],u=new SpeechSynthesisUtterance(x.text);en34Speech=u;let voice;try{const role=x.role||'Oliver',preferred=ww17Settings.voices?.[role];voice=(preferred&&ww21LocalVoices().find(v=>v.name===preferred))||ww21PickVoice(role);}catch{}if(!retry&&voice&&/^en(?:[-_]|$)/i.test(voice.lang)){u.voice=voice;u.lang=voice.lang;}else u.lang='en-GB';u.rate=slow?.72:Number(progress.settings.rate||.9);u.onstart=()=>{if(!live())try{syn.cancel();}catch{}};u.onend=()=>{if(live())setTimeout(()=>{if(live())say(i+1);},/[?!][”"’']?$/.test(x.text)?250:180);};u.onerror=e=>{if(!live())return;if(!retry&&!['canceled','interrupted','not-allowed'].includes(e.error))return say(i,true);if(!['canceled','interrupted'].includes(e.error)){failed?.();ping('Audio no disponible. Pulsa Escuchar para volver a intentarlo.');}};try{syn.resume();syn.speak(u);}catch{if(!retry)say(i,true);else failed?.();}};say(0);return true;};
WWEnglish.v53={games:()=>WWEnglish.v51.adventures(),queue:(id,i)=>en51Queue(en51ById.get(id),i),recovery:(id,i)=>en53Recovery(en51ById.get(id),i),speechParts:en53SpeechParts,answer:v=>answerCurrent(v),next:()=>nextLessonStep(),stats:()=>EN.ww53.audit};
