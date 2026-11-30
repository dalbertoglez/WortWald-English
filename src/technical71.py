"""V71 technical changes; no markup, styles, assessment or randomization changes."""
def patch_html(s):
 def rep(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 # Do not rewrite an unchanged snapshot (the external-write guard still runs first).
 rep('let text=JSON.stringify(progress);localStorage.setItem(STORAGE,text);ww45Last=text;',"if(!ww45ValidRoot(progress))throw Error('Formato de progreso no válido');let text=JSON.stringify(progress);if(text!==disk)localStorage.setItem(STORAGE,text);ww45Last=text;")
 # Do not silently truncate valid curriculum progress at old smaller-course limits.
 rep(".slice(0,7000);p.importedAt", ".slice(0,30000);p.importedAt")
 # Reference entries introduced in later versions have stable wwXX-lex/sense IDs.
 rep("typeof x==='string'&&/^w[0-9]+$/.test(x)&&Number(x.slice(1))<200000", "typeof x==='string'&&((/^w[0-9]+$/.test(x)&&Number(x.slice(1))<200000)||/^ww[0-9]{1,3}-(?:lex|sense)-[0-9]{1,7}$/.test(x))")
 rep("Object.entries(o.portfolio||{}).slice(0,180)","Object.entries(o.portfolio||{})")
 rep("Object.entries(o.ww25Mastery||{}).slice(0,15000).filter(([k,v])=>/^[A-C][12]-\\d{2}:\\d+$/.test(k)&&v&&typeof v==='object')", "Object.entries(o.ww25Mastery||{}).filter(([k,v])=>/^[A-C][12]-\\d{2}:\\d+$/.test(k)&&v&&typeof v==='object').slice(0,30000)")
 rep("Object.entries(o.ww24Introduced||{}).slice(0,15000).filter(([k,v])=>v===true&&/^[A-C][12]-\\d{2}:\\d+$/.test(k))", "Object.entries(o.ww24Introduced||{}).filter(([k,v])=>v===true&&/^[A-C][12]-\\d{2}:\\d+$/.test(k)).slice(0,30000)")
 # Remote restoration must not discard memory-only work, and must preserve a local snapshot first.
 rep("function en53Adopt(ctx,raw,head,expectedLocal){if(!en53Live(ctx)||ww12DevMode||en53LocalRaw()!==expectedLocal)","function en53Adopt(ctx,raw,head,expectedLocal){if(!en53Live(ctx)||ww12DevMode||en53LocalRaw()!==expectedLocal||JSON.stringify(progress)!==localStorage.getItem(STORAGE))")
 rep("const keys=[STORAGE,...en53Prefs,en53MetaKey,'ww53:fresh'],before=new Map(keys.map(k=>[k,localStorage.getItem(k)]));try{localStorage.setItem(STORAGE,JSON.stringify(x.progress));", "const keys=[STORAGE,...en53Prefs,en53MetaKey,'ww53:fresh',WW45_BACKUP],before=new Map(keys.map(k=>[k,localStorage.getItem(k)]));try{if(!en53Fresh()){const backup={app:'WortWald English 04',schema:14,exportedAt:new Date().toISOString(),progress:JSON.parse(before.get(STORAGE)),preferences:Object.fromEntries(en53Prefs.map(k=>[k,before.get(k)]))};localStorage.setItem(WW45_BACKUP,JSON.stringify(backup));}localStorage.setItem(STORAGE,JSON.stringify(x.progress));")
 rep("&&!progress.xp&&!progress.completed?.length&&!Object.keys(progress.en51Games||{}).length;}","&&!progress.xp&&!progress.completed?.length&&!progress.paused&&!progress.answered&&!progress.placementBest&&!progress.en12StudyMs&&!progress.favorites?.length&&!progress.days?.length&&!progress.placementHistory?.length&&!progress.ww46Saved?.length&&!progress.ww12ErrorLog?.length&&['en51Games','cards','scores','portfolio','ww25Mastery','ww24Introduced','ww37Plans','ww47Parts'].every(k=>!Object.keys(progress[k]||{}).length);}")
 # Cached canonical cloud payload, invalidated on any stored data or preference change.
 old="function en53LocalRaw(){const stored=localStorage.getItem(STORAGE);if(ww45Blocked||!stored||stored!==ww45Last)throw Error('No se puede sincronizar: el almacenamiento local está bloqueado o ha cambiado en otra pestaña. Exporta una copia.');const p=JSON.parse(stored);if(!ww45ValidRoot(p))throw Error('Progreso local no válido.');return JSON.stringify({format:1,progress:p,prefs:Object.fromEntries(en53Prefs.map(k=>[k,localStorage.getItem(k)]))});}"
 new="let ww71RawCache=null;function en53LocalRaw(){const stored=localStorage.getItem(STORAGE);if(ww45Blocked||!stored||stored!==ww45Last)throw Error('No se puede sincronizar: el almacenamiento local está bloqueado o ha cambiado en otra pestaña. Exporta una copia.');const prefs=Object.fromEntries(en53Prefs.map(k=>[k,localStorage.getItem(k)])),signature=JSON.stringify(prefs);if(ww71RawCache?.stored===stored&&ww71RawCache.signature===signature)return ww71RawCache.raw;const p=JSON.parse(stored);if(!ww45ValidRoot(p))throw Error('Progreso local no válido.');const raw=JSON.stringify({format:1,progress:p,prefs});ww71RawCache={stored,signature,raw};return raw;}"
 rep(old,new)
 # Restore route state if an import cannot be persisted; data already rolled back by existing guard.
 rep("const blocked=ww45Blocked,recovery=ww45Recovery;ww45Blocked=false;ww45Recovery=false;progress=ww45Sanitize(next);state.view='route';if(!save()){progress=previous;", "const blocked=ww45Blocked,recovery=ww45Recovery,previousView=state.view;ww45Blocked=false;ww45Recovery=false;progress=ww45Sanitize(next);state.view='route';if(!save()){progress=previous;state.view=previousView;")
 return s
