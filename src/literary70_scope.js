/* V70: voluntary literary practice never leaks into the curricular lesson generators.
   No new spaced review. The established catalogue, random selectors and gates stay in place. */
let ww70CurricularDepth=0;
const ww70OriginalCatalogue=en11Catalogue;
en11Catalogue=function(c){const rows=ww70OriginalCatalogue(c);return ww70CurricularDepth?rows.filter(q=>!q.ww70PracticeOnly):rows;};
const ww70OriginalFresh=en10Fresh;
en10Fresh=function(c,i,seed){ww70CurricularDepth++;try{return ww70OriginalFresh(c,i,seed);}finally{ww70CurricularDepth--;}};
