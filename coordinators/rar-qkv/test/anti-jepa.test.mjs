import test from 'node:test';
import assert from 'node:assert/strict';
import {AntiJepaMemory} from '../anti-jepa-memory.mjs';
import {readFileSync} from 'node:fs';
import {acceptanceVerifier} from '../anti-jepa-verifier.mjs';
import {isV1,v1Result} from './v1-fixture.mjs';
const fixtures=JSON.parse(readFileSync(new URL('../../../chain/fabrika/otomasyon/kabul.json',import.meta.url)));
const q={workflow_id:'9.1',examples:[fixtures['9.1'].input]};
function runner(){
 return {calls:[],wrong:false,async run(job,inputs){
  this.calls.push(job);if(isV1(job,inputs))return v1Result(inputs);
  if(job==='sp03-8-17')return {order:inputs.nodes};
  assert.equal(job,'sp03-9-1');
  return this.wrong?{table:{columns:['wrong'],rows:[]}}:structuredClone(fixtures['9.1'].expected);
 }};
}
test('training emits only a verified existing automation recipe and reuses the planning memory',async()=>{
 const r=runner(),m=new AntiJepaMemory({runner:r,verifyOutput:acceptanceVerifier(fixtures)});
 const a=await m.train(q),b=await m.train(q);
 assert.equal(a.ok,true);assert.equal(a.quality.score,100);assert.deepEqual(a.automation,b.automation);
 assert.ok(a.automation.recipe.nodes[0].plan_sha256);assert.equal(Object.hasOwn(a,'vector'),false);
 assert.equal(JSON.stringify(a.automation).includes(fixtures['9.1'].input.csv_text),false);
 assert.deepEqual(r.calls,['sp03-5-15','sp03-8-17','sp03-9-1','sp03-9-1']);
 assert.equal(m.stats.verified_methods,1);assert.deepEqual(m.automations,[a.automation]);
});
test('counterexample rejects entire method even after prior training',async()=>{
 const r=runner(),m=new AntiJepaMemory({runner:r,verifyOutput:acceptanceVerifier(fixtures)});
 assert.equal((await m.train(q)).ok,true);
 r.wrong=true;const b=await m.train(q);
 assert.equal(b.error.code,'OUTPUT_INCORRECT');assert.equal(b.quality.score,0);assert.equal(Object.hasOwn(b,'automation'),false);
 assert.equal(m.stats.verified_methods,0);assert.equal(m.stats.accuracy_percent,50);
 const count=r.calls.length;assert.equal((await m.train(q)).error.code,'METHOD_INVALIDATED');assert.equal(r.calls.length,count);
});
test('no independent oracle match, no training output and no invented score',async()=>{
 const r=runner(),m=new AntiJepaMemory({runner:r,verifyOutput:()=>null});
 const a=await m.train(q);assert.equal(a.error.code,'OUTPUT_UNVERIFIED');assert.equal(a.quality.score,null);assert.equal(m.stats.verified_methods,0);assert.equal(m.stats.accuracy_percent,null);
 assert.equal((await m.train({workflow_id:'unknown',examples:[{}]})).error.code,'TASK_NOT_ACCEPTED');
 assert.equal((await m.train({workflow_id:'9.1',examples:[]})).error.code,'INVALID_EXAMPLES');
});
