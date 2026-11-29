/* V56: visible literature catalogue and source provenance. Does not change eligibility, scoring or progress. */
const en56PassageById=new Map(en46Passages.map(p=>[p.id,p]));
function en56LiteraryCatalogue(){
 if(state.view!=='ww16-review'||ww19ReviewTab!=='personal')return;
 const host=root.querySelector('.ww17-gamegrid');if(!host||root.querySelector('.ww56-library'))return;
 const rows=new Map();for(const p of en46Passages){if(!rows.has(p.book))rows.set(p.book,{p:0,q:0,levels:new Set()});const x=rows.get(p.book);x.p++;x.q+=p.questions.length;x.levels.add(p.level);}
 const available=new Map();for(const q of en46QuestionRows){const c=chapterById(q.cid);if(c&&ww36Eligible(c)&&ww36Studied(c)&&en11ReviewAllowed(c,q))available.set(q.ww46Book,(available.get(q.ww46Book)||0)+1);}
 const all=en46QuestionRows.length,allowed=[...available.values()].reduce((a,b)=>a+b,0);
 const panel=document.createElement('details');panel.className='ww56-library';
 panel.innerHTML=`<summary><span>📚 Literary English · Biblioteca</span><strong>${all} preguntas · ${rows.size} obras</strong></summary><p>${allowed} preguntas disponibles según tus fascículos estudiados y filtros actuales. Selecciona «Literary English» en Minijuegos para practicar. La colección incluye texto original, vocabulario, interpretación, gramática y estilo.</p><div class="ww56-library-scroll"><table><thead><tr><th>Obra / autor</th><th>Nivel</th><th>Preg.</th><th>Dispon.</th></tr></thead><tbody>${[...rows.entries()].sort((a,b)=>en46Books[a[0]].title.localeCompare(en46Books[b[0]].title)).map(([id,x])=>`<tr><td><strong lang="en">${esc(en46Books[id].title)}</strong><small>${esc(en46Books[id].author)} · ${x.p} fragmentos</small></td><td>${[...x.levels].sort().join(', ')}</td><td>${x.q}</td><td>${available.get(id)||0}</td></tr>`).join('')}</tbody></table></div>`;
 host.before(panel);
}
function en56ReaderSource(){const a=progress.active,q=state.view==='lesson'?a?.queue?.[a.at]:null,p=en56PassageById.get(q?.ww46Passage);if(!p?.sourceFile)return;const at=root.querySelector('.ww46-attribution'),tool=root.querySelector('.ww54-reader-tools');if(!at||at.querySelector('.ww56-source'))return;const label=document.createElement('small');label.className='ww56-source';label.textContent='Edición aportada · Planet eBook · '+p.sourceFile+' · página PDF '+p.sourcePage+(p.editorialCorrections?.length?' · errata tipográfica corregida':'');at.append(label);const link=tool?.querySelector('a');if(link)link.textContent='Consultar otra edición ↗';}
const en56RenderBase=render;render=function(...args){const result=en56RenderBase(...args);en56LiteraryCatalogue();en56ReaderSource();return result;};
WWEnglish.v56={...WWEnglish.v55,version:56,books:()=>en46Books,passages:()=>en46Passages,questions:()=>en46QuestionRows,pool:n=>ww36ReviewPool('en09-literary',n),stats:()=>EN.ww56};
