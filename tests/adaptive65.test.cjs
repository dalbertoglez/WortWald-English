const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const ctx={en16ReviewPoolAsync(){},render(){},WWEnglish:{},EN:{ww65:{}},Map,Set};vm.createContext(ctx);vm.runInContext(fs.readFileSync(require('node:path').join(__dirname,'../src/adaptive65.js'),'utf8'),ctx);const api=ctx.WWEnglish.v65;
let n=0;function test(name,fn){fn();n++;console.log('PASS',name);}
const rows=[{level:'A1',skill:'grammar',correct:false,ww64:{grammar:'be',cid:'A1-01'}},{level:'A1',skill:'grammar',correct:true},{level:'A1',skill:'audio',correct:false,skipped:true},{level:'B1',skill:'reading',correct:false},{level:'A1',skill:'listening',correct:false},{level:'A1',skill:'vocab',correct:true}];const r={at:'2026-11-29',responses:rows};
test('no data',()=>assert.equal(api.profile([],['A1']).rows.length,0));
const p=api.profile([{result:r}],['A1']);test('level filters, omit blanks, distinguish valid answers',()=>{assert.equal(p.rows.length,2);assert.equal(p.by.get('A1|grammar').wrong,1);assert.equal(p.by.get('A1|audio').wrong,1);assert.equal(p.by.get('A1|audio').n,1);});
test('specific topic and chapter boost',()=>assert.ok(api.rank({skill:'grammar',enGrammar:'be'},{id:'A1-01',level:'A1'},p)>api.rank({skill:'grammar',enGrammar:'other'},{id:'A1-02',level:'A1'},p)));
test('no false priority for other skill',()=>assert.equal(api.rank({skill:'vocab'},{id:'A1-01',level:'A1'},p),0));
test('other level not selected',()=>assert.equal(api.rank({skill:'grammar'},{id:'B1-01',level:'B1'},p),0));
test('duplicates by exam record ignored',()=>assert.equal(api.profile([{result:r},{result:r}],['A1']).exams,1));
test('no mutation of history',()=>{const before=JSON.stringify(r);api.profile([{result:r}],['A1']);assert.equal(JSON.stringify(r),before);});
test('correct and omitted alone produce no priority',()=>assert.equal(api.profile([{responses:[{level:'A1',skill:'audio',correct:false,skipped:true},{level:'A1',skill:'grammar',correct:true}]}],['A1']).rows.length,0));
test('recency weighting',()=>{const recent={at:'2',responses:[{level:'B1',skill:'grammar',correct:false}]},older={at:'1',responses:[{level:'B1',skill:'audio',correct:false}]};assert.equal(api.profile([older,recent],['B1']).rows[0].skill,'grammar');});
console.log(JSON.stringify({passed:n,total:n}));
