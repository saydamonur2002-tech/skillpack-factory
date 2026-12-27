import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runCoordinator, Q, K, catalogSummary } from '../coordinator.mjs';
import { TestRunner } from './runner.mjs';
const sym=(symbol,args,language='python')=>({operation:'symbol',language,expr:{symbol,args}});
const u32=u32=>({u32});
const template={operation:'template',scope:'c',trigger:'inc',values:{slot_1:'stdint'}};
const runner=new TestRunner();
test('catalog integrity and 91 source-rule bindings',()=>{
 assert.deepEqual(catalogSummary(),{symbols:499,sourceTemplates:6923,scopes:130,symbolRules:91,linkedSymbols:13,renderVerified:5948,blocked:975});
 const rules=JSON.parse(readFileSync(new URL('../data/memory/prior-inference-reference.json',import.meta.url))).rules;
 for(const r of rules){
  const q=Q(sym(r.symbol,r.inputs.map(()=>u32(5)),r.language));const k=K(q);
  assert.equal(k.trace[0].rule_id,r.id);assert.equal(k.outputType,r.output);assert.equal(k.mode,'symbol');
 }
});
test('1 symbol -> code, nested ordered expression',async()=>{
 const req=sym('0x6B',[{symbol:'0x6A',args:[u32(7),u32(3)]},u32(2)]);
 const r=await runCoordinator(req,runner);assert.equal(r.ok,true,JSON.stringify(r));
 assert.equal(r.result.text,'((((7 + 3) & 0xFFFFFFFF) - 2) & 0xFFFFFFFF)');
 assert.deepEqual(r.result.ruleTrace.map(x=>x.symbol),['0x6A','0x6B']);
 assert.deepEqual(r.states,['Q','K','V','writing','reflecting','completed']);
});
test('2 template -> code, same user slot and required explicit selection',async()=>{
 const r=await runCoordinator(template,runner);assert.equal(r.ok,true,JSON.stringify(r));assert.equal(r.result.text,'#include <stdint.h>');
});
test('3 compose -> exact explicit order via actual topological task and fill',async()=>{
 const a={operation:'compose',parts:[{id:'z',text:'first'},{id:'a',request:template},{id:'q',text:'last'}],separator:'\n',edges:[['z','q']]};
 const callStart=runner.calls.length;const x=await runCoordinator(a,runner);assert.deepEqual(runner.calls.slice(callStart),['sp03-8-17','sp03-8-18']);assert.equal(x.ok,true,JSON.stringify(x));assert.equal(x.result.text,'first\n#include <stdint.h>\nlast');assert.deepEqual(x.result.order,['z','a','q']);
 const b={...a,parts:[a.parts[2],a.parts[1],a.parts[0]],edges:[]};
 const y=await runCoordinator(b,runner);assert.equal(y.ok,true,JSON.stringify(y));assert.equal(y.result.text,'last\n#include <stdint.h>\nfirst');
});
test('4 edit -> existing patch and diff with Unicode codepoint positions',async()=>{
 const r=await runCoordinator({operation:'edit',text:'😀x\n',edits:[{start:1,end:2,replacement:'y'}]},runner);
 assert.equal(r.ok,true,JSON.stringify(r));assert.equal(r.result.text,'😀y\n');assert.ok(Array.isArray(r.result.ops));
});
test('existing code can use a template-generated replacement',async()=>{
 const r=await runCoordinator({operation:'edit',text:'OLD\n',edits:[{start:0,end:3,request:template}]},runner);
 assert.equal(r.ok,true,JSON.stringify(r));assert.equal(r.result.text,'#include <stdint.h>\n');
});
test('fail closed on unknown symbols, unimplemented rule, type mismatch, missing slot, dynamic snippet, ordering conflict and overlap',async()=>{
 const items=[
 [sym('0xFF',[u32(1)]),'UNKNOWN_SYMBOL'],
 [sym('0x10',[u32(1)]),'NO_RULE'],
 [sym('0x6A',[{symbol:'0x45',args:[u32(1)]},u32(2)]),'TYPE_MISMATCH'],
 [{...template,values:{}},'SLOT_MISMATCH'],
 [{operation:'template',scope:'c',trigger:'Inc',values:{}},'SLOT_MISMATCH'],
 [{operation:'compose',parts:[{id:'a',text:'x'},{id:'b',text:'y'}],separator:'',edges:[['b','a']]},'ORDER_CONFLICT'],
 [{operation:'edit',text:'abc',edits:[{start:0,end:2,replacement:'x'},{start:1,end:2,replacement:'y'}]},'INVALID_EDIT_RANGE']
 ];
 const initial=runner.calls.length;
 for(const [q,code] of items){const r=await runCoordinator(q,runner);assert.equal(r.ok,false,JSON.stringify(r));assert.equal(r.error.code,code,JSON.stringify(r));}
 assert.equal(runner.calls.length,initial);
});
test('determinism: same command, same code and state trace',async()=>{
 const a=await runCoordinator(template,runner),b=await runCoordinator(template,runner);assert.deepEqual(a,b);
});
