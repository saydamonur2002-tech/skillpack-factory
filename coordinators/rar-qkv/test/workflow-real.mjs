// Test-only: exact original package CLIs, not the production isolation environment.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {isDeepStrictEqual} from 'node:util';
import {byTask} from '../factory-catalog.mjs';
import {MemoryAutomation} from '../memory-task.mjs';
import {runAutomationRequest} from '../workflow-entry.mjs';
import {LocalFixtureRunner} from './memory-local.mjs';
const fixtures=JSON.parse(readFileSync(new URL('../../../chain/fabrika/otomasyon/kabul.json',import.meta.url)));
const workflows=JSON.parse(readFileSync(new URL('../examples/memory-workflows.json',import.meta.url)));
const ids=[...byTask.keys()],r=new LocalFixtureRunner(),m=new MemoryAutomation({runner:r,workflows});
const failures=[];
for(let i=0;i<ids.length;i+=6){
 await Promise.all(ids.slice(i,i+6).map(async id=>{
  const x=await m.runTask({task_id:id,inputs:fixtures[id].input});
  const expected=fixtures[id].expected;
  if(!x.ok||!Object.entries(byTask.get(id).outputs).every(([k,s])=>isDeepStrictEqual(s.encoding==='base64'?x.result[k]?.content_base64:x.result[k],expected[k])))failures.push({id,error:x.error??'mismatch'});
 }));
 if(i%60===0)console.error('checked',Math.min(i+6,ids.length),'/',ids.length);
}
assert.deepEqual(failures,[]);
const date=await m.runVector({workflow_id:'10.5',inputs:{date:'2026-12-29',language:'tr',style:'long'}});
assert.deepEqual(date,{ok:true,workflow_id:'10.5',vector:[{part:'job',output:{text:'29 Aralık 2026 Salı'}}]});
const p=new LocalFixtureRunner();
const q={workflow_id:workflows[0].id,inputs:{template:'{{x}}',values:{x:'hello'},missing:'keep',edits:[{start:0,end:5,replacement:'world'}],...fixtures['1.10'].input,...fixtures['5.15'].input}};
const a=await runAutomationRequest(q,p,{workflows});assert.equal(a.ok,true,JSON.stringify(a.error));
assert.equal(a.vector.find(x=>x.part==='b-edit').output.text,'world');
assert.deepEqual(a.vector.find(x=>x.part==='c-table').output,fixtures['1.10'].expected);
assert.deepEqual(a.vector.find(x=>x.part==='d-rules').output,fixtures['5.15'].expected);
assert.equal(p.maxActive,3);
const b=await m.runVector(q);assert.deepEqual(a,b);
console.log(JSON.stringify({accepted:ids.length,correct:ids.length-failures.length,date:date.vector[0].output.text,multi:{maxParallel:p.maxActive,order:a.vector.map(x=>x.part),sameOutput:true,coordinators:[...new Set(workflows[0].nodes.map(n=>byTask.get(n.task_id).coordinator))]},runner_calls:r.calls+p.calls,package_calls:r.packageCalls+p.packageCalls},null,2));
