// Run using an actual Firestore emulator, never against production.
import {readFileSync} from 'node:fs';
import {after,before,test} from 'node:test';
import {initializeTestEnvironment,assertFails,assertSucceeds} from '@firebase/rules-unit-testing';
import {doc,getDoc,setDoc,serverTimestamp,writeBatch} from 'firebase/firestore';
let env;
const token={firebase:{sign_in_provider:'google.com'}};
const head=(rev=1)=>({format:1,rev,count:1,digest:'a'.repeat(64),updatedAt:serverTimestamp()});
const db=(uid)=>env.authenticatedContext(uid,token).firestore();
const ref=(d,uid)=>doc(d,'users',uid,'wortwald','snapshot');
const chunk=(d,uid,i='0')=>doc(d,'users',uid,'wortwald','snapshot','chunks',i);
before(async()=>{env=await initializeTestEnvironment({projectId:'demo-wortwald',firestore:{rules:readFileSync(new URL('../firestore.rules',import.meta.url),'utf8')}});await env.clearFirestore();});
after(async()=>{await env?.cleanup();});
test('guests and other accounts cannot read or write private snapshots',async()=>{const alice=db('alice'),bob=db('bob'),anon=env.unauthenticatedContext().firestore();await assertSucceeds(setDoc(ref(alice,'alice'),head()));await assertSucceeds(getDoc(ref(alice,'alice')));await assertFails(getDoc(ref(bob,'alice')));await assertFails(setDoc(ref(bob,'alice'),head(2)));await assertFails(getDoc(ref(anon,'alice')));await assertFails(setDoc(ref(anon,'alice'),head(2)));});
test('revision, valid schema and chunk bounds',async()=>{const d=db('charlie');await assertSucceeds(setDoc(ref(d,'charlie'),head()));await assertFails(setDoc(ref(d,'charlie'),head(1)));await assertFails(setDoc(ref(d,'charlie'),head(5)));await assertFails(setDoc(ref(d,'charlie'),{...head(2),extra:true}));const batch=writeBatch(d);batch.set(ref(d,'charlie'),head(2));batch.set(chunk(d,'charlie'),{rev:2,data:'YQ=='});await assertSucceeds(batch.commit());await assertSucceeds(getDoc(chunk(d,'charlie')));await assertFails(getDoc(chunk(db('bob'),'charlie')));await assertFails(setDoc(chunk(db('bob'),'charlie'),{rev:3,data:'YQ=='}));await assertFails(setDoc(chunk(d,'charlie','24'),{rev:3,data:'YQ=='}));await assertFails(setDoc(chunk(d,'charlie'),{rev:3,data:'x'.repeat(240001)}));});
test('other provider and other collections denied',async()=>{const d=env.authenticatedContext('alice',{firebase:{sign_in_provider:'password'}}).firestore();await assertFails(getDoc(ref(d,'alice')));await assertFails(setDoc(doc(db('alice'),'public','doc'),{x:1}));});
