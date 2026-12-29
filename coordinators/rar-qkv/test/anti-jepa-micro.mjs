// Real original package CLI exposure and unseen examples; no live production cage.
import {createHash} from 'node:crypto';
import {writeFileSync} from 'node:fs';
import {performance} from 'node:perf_hooks';
import {isDeepStrictEqual as equal} from 'node:util';
import assert from 'node:assert/strict';
import {AntiJepaMemory} from '../anti-jepa-memory.mjs';
import {MemoryAutomation} from '../memory-task.mjs';
import {LocalFixtureRunner} from './memory-local.mjs';
import {byTask} from '../factory-catalog.mjs';
import {corpus} from './anti-jepa-micro-corpus.mjs';
const all=corpus(),ids=Object.keys(all),digest=createHash('sha256').update(JSON.stringify(all)).digest('hex');
const runner=new LocalFixtureRunner(),parallel=6,stages=[],failures=[],methods=new Map(),verifiedByTask={};
const verify=(rangeStart,rangeEnd)=>({workflow_id,inputs,vector})=>{
 const record=all[workflow_id]?.slice(rangeStart,rangeEnd).find(c=>equal(c.input,inputs));
 if(!record)return null;
 const ok=equal(vector,[{part:'job',output:record.expected}]);
 if(!ok)failures.push({task_id:workflow_id,input_index:all[workflow_id].indexOf(record),type:'output_mismatch'});
 return ok;
};
// Oracle excludes all eight held-out cases during training.
const memory=new AntiJepaMemory({runner,verifyOutput:verify(0,24)});
function point(){return {wall:performance.now(),cpu:process.cpuUsage(),worker:runner.cpuSeconds,calls:runner.calls,packages:runner.packageCalls};}
function delta(p){const cpu=process.cpuUsage(p.cpu);return {wall_ms:performance.now()-p.wall,parent_cpu_ms:(cpu.user+cpu.system)/1000,worker_cpu_ms:(runner.cpuSeconds-p.worker)*1000,total_cpu_ms:(cpu.user+cpu.system)/1000+(runner.cpuSeconds-p.worker)*1000,runner_calls:runner.calls-p.calls,package_calls:runner.packageCalls-p.packages};}
async function batched(list,fn){for(let i=0;i<list.length;i+=parallel)await Promise.all(list.slice(i,i+parallel).map(fn));}
for(let stage=0;stage<3;stage++){
 const p=point(),before=memory.stats;
 await batched(ids,async id=>{
  const result=await memory.train({workflow_id:id,examples:all[id].slice(stage*8,stage*8+8).map(c=>c.input)});
  if(!result.ok){failures.push({task_id:id,stage,error:result.error});methods.delete(id);return;}
  if(methods.has(id)&&methods.get(id).method_sha256!==result.automation.method_sha256)failures.push({task_id:id,stage,type:'method_identity_changed'});
  methods.set(id,result.automation);
  verifiedByTask[id]=(verifiedByTask[id]??0)+result.quality.examples;
 });
 const now=memory.stats;
 stages.push({stage:stage+1,inputs:now.jobs-before.jobs,correct:now.correct-before.correct,cumulative_inputs:now.jobs,cumulative_correct:now.correct,verified_methods:now.verified_methods,...delta(p)});
 console.error('exposure',stage+1,now.correct,'/',now.jobs,'methods',now.verified_methods);
}
// Held-out data never enters the training oracle or method memory.
const p=point(),hold=new MemoryAutomation({runner}),holdVerify=verify(24,32);let heldout=0,heldoutCorrect=0;
await batched(ids,async id=>{
 const learned=methods.get(id);
 if(!learned){failures.push({task_id:id,type:'holdout_no_verified_method'});return;}
 assert.equal(hold.describe(id).method_id,learned.method_sha256);
 for(const c of all[id].slice(24)){
  heldout++;const r=await hold.runVector({workflow_id:id,inputs:c.input});
  if(r.ok&&holdVerify({workflow_id:id,inputs:c.input,vector:r.vector})===true)heldoutCorrect++;
  else if(!r.ok)failures.push({task_id:id,type:'holdout_failed',error:r.error});
 }
});
const report={corpus_sha256:digest,task_count:ids.length,task_ids:ids,coordinators:[...new Set(ids.map(id=>byTask.get(id).coordinator))].sort(),exposure_per_task:24,holdout_per_task:8,planned_total:ids.length*32,stages,exposure_score:memory.stats,holdout:{inputs:heldout,correct:heldoutCorrect,accuracy_percent:heldout?100*heldoutCorrect/heldout:null,...delta(p)},total:{inputs:memory.stats.jobs+heldout,correct:memory.stats.correct+heldoutCorrect,accuracy_percent:100*(memory.stats.correct+heldoutCorrect)/(memory.stats.jobs+heldout)},method_identity_stable:!failures.some(f=>f.type==='method_identity_changed'),per_task_training:verifiedByTask,max_parallel_workers:runner.maxActive,parent_peak_rss_kib:process.resourceUsage().maxRSS,peak_single_worker_rss_kib:runner.peakChildRssKiB,failures,limitations:['Synthetic micro examples only, no external data','Original package CLI trusted test bridge, not live production isolation','Approved recipe selection, no reward/penalty, no quantitative ranking or code generation','Holdout is unseen for training but from same defined contract family, not proof for arbitrary input']};
const output=JSON.stringify(report,null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],output);
console.log(output);if(failures.length||report.total.inputs!==report.planned_total||report.total.correct!==report.planned_total)process.exitCode=1;
