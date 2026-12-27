import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';
import {DIMENSIONS,matchThresholds,evaluateControl,runControlled,selectChecks} from '../adaptive-control.mjs';
import {Q,K,runCoordinator,extensionSummary} from '../coordinator.mjs';import {TestRunner} from './runner.mjs';
const r=new TestRunner();
const native=JSON.parse(readFileSync(new URL('../data/native-wat-catalog.json',import.meta.url))).instructions;
const recovered=JSON.parse(readFileSync(new URL('../data/recovered-templates.json',import.meta.url))).templates;
const fact=(value)=>({value,evidence:'explicit test evidence'});
test('499 exact source instruction mappings; 368 literal mnemonic fragments',()=>{
 assert.equal(native.length,499);assert.equal(new Set(native.map(x=>x.symbol)).size,499);assert.equal(native.filter(x=>x.wat_parser.immediate===null).length,368);
 for(const x of native.filter(x=>x.wat_parser.immediate===null)){const k=K(Q({operation:'symbol',language:'wat',instruction:{symbol:x.symbol,immediate:''}}));assert.equal(k.fill.values.mnemonic,x.mnemonic);}
 assert.deepEqual(extensionSummary(),{nativeWat:499,recovered:975,explicitContext:686,sourceReview:289});
});
test('native WAT render uses actual template-fill; fragment explicitly not validated',async()=>{
 for(const [symbol,immediate,expected] of [['0x6A','','i32.add'],['0x20','$local','local.get $local'],['0xFB:0x15','(ref null $t)','ref.test (ref null $t)']]){
  let out=await runCoordinator({operation:'symbol',language:'wat',instruction:{symbol,immediate}},r);
  assert.equal(out.ok,true,JSON.stringify(out));assert.equal(out.result.text,expected);assert.equal(out.result.type,'wat-instruction-fragment');
 }
});
test('native variants reject known mismatches',async()=>{
 const out=await runCoordinator({operation:'symbol',language:'wat',instruction:{symbol:'0x1C',immediate:''}},r);assert.equal(out.error.code,'VARIANT_MISMATCH');
});
test('all 975 recovery bindings are explicit, every blocked source override requires confirmation',()=>{
 for(const row of recovered){
  const q={operation:'template',scope:row.scope,trigger:row.trigger,candidate_id:row.id,values:Object.fromEntries(row.call.required_user_values.map(k=>[k,'VALUE'])),...(row.requires_source_override_confirmation?{source_override_confirmed:true}:{})};
  let m=K(Q(q));assert.equal(m.templateId,row.id);
 }
});
test('actual recovered Vim context as explicit value; no evaluation; source override gated',async()=>{
 const row=recovered.find(x=>x.scope==='c'&&x.trigger==='if'&&!x.requires_source_override_confirmation);
 const out=await runCoordinator({operation:'template',scope:row.scope,trigger:row.trigger,candidate_id:row.id,values:Object.fromEntries(row.call.required_user_values.map(k=>[k,k==='slot_1'?'ready':'return;']))},r);assert.equal(out.ok,true,JSON.stringify(out));assert.ok(out.result.text.includes('return;'));
 const review=recovered.find(x=>x.requires_source_override_confirmation);
 let q={operation:'template',scope:review.scope,trigger:review.trigger,candidate_id:review.id,values:Object.fromEntries(review.call.required_user_values.map(k=>[k,'EXPLICIT']))};
 assert.equal((await runCoordinator(q,r)).error.code,'SOURCE_REVIEW_REQUIRED');
 q.source_override_confirmed=true;assert.equal((await runCoordinator(q,r)).ok,true);
});
test('nine bits: exhaustive 512 states × 512 active masks; selective equality',()=>{
 assert.equal(DIMENSIONS.length,9);let checks=0;
 for(let m=0;m<512;m++)for(let v=0;v<512;v++){
  const x=matchThresholds(m,511,v,m);
  assert.equal(x.matched,(v&m)===m);checks++;
 }
 assert.equal(checks,262144);
});
test('unknown separate from zero; irrelevant facts ignored; combined target equality',()=>{
 const sel={checks:['H1','B2']};
 let x=evaluateControl({selection:sel,facts:{H1:fact(1),P2:{invalid:'ignored'}}});assert.deepEqual(x.missing,['B2']);assert.equal(x.decision,'YAPMA');assert.equal(x.reason,'EVIDENCE_REQUIRED');
 x=evaluateControl({selection:sel,facts:{H1:fact(1),B2:fact(0)}});assert.deepEqual(x.failed,['B2']);assert.equal(x.reason,'UNSUITABLE');
 x=evaluateControl({selection:sel,facts:{H1:fact(1),B2:fact(1)}});assert.equal(x.decision,'YAP');
 assert.equal(matchThresholds(7,7,2,2).matched,true);
 assert.throws(()=>evaluateControl({selection:sel,facts:{},target:[]}));
});
test('adaptive state machine blocks before any runner call, reselects for present task only',async()=>{
 const req={operation:'template',scope:'c',trigger:'inc',values:{slot_1:'stdint'}};
 const n=r.calls.length;
 const bad=await runControlled({request:req,control:{selection:{groups:['physical']},facts:{P1:fact(0)}}},r);assert.equal(bad.ok,false);assert.equal(r.calls.length,n);
 const good=await runControlled({request:req,control:{selection:{checks:['H1']},facts:{H1:fact(1)}}},r);assert.equal(good.ok,true,JSON.stringify(good));assert.equal(good.result.text,'#include <stdint.h>');assert.deepEqual(good.control.selected,['H1']);
});

test('declared goal selects minimal relevant conditions; feedback is non-cumulative',()=>{assert.equal(selectChecks({goals:['apply-feedback']}),32);assert.equal(selectChecks({goals:['virtual-execution','verify-result']}),263);assert.equal(evaluateControl({selection:{goals:['validate-source']},facts:{B1:fact(1),H2:fact(0)}}).decision,'YAP');});
