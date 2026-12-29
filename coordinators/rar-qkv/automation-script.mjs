// Execute an explicit, already ordered workflow using the existing Factory Task.
// No dynamic code execution, language lookup or new coordinator.
import { runFactoryTask } from './factory-task.mjs';
const equalKeys=(a,b)=>JSON.stringify(Object.keys(a).sort())===JSON.stringify(Object.keys(b).sort());
export async function executeAutomation({memory,inputs,levels,runner,maxParallel,hasControl,control}){
 const results=new Map();
 for(const level of levels){
  for(let i=0;i<level.length;i+=maxParallel){
   const batch=level.slice(i,i+maxParallel);
   const settled=await Promise.allSettled(batch.map(async part=>{
    const node=memory.nodes.get(part),route=node.route;
    const args=Object.fromEntries(Object.entries(node.bind).map(([k,b])=>[
     k,Object.hasOwn(b,'input')?inputs[b.input]:results.get(b.node).result[b.output]
    ]));
    const r=await runFactoryTask({task_id:route.task_id,inputs:args,...(hasControl?{control}:{})},runner);
    if(!r.ok)throw Object.assign(Error(r.error.message),{code:r.error.code,factoryFailure:r});
    if(r.plan_sha256!==route.plan_sha256||!r.result||!equalKeys(r.result,route.outputs))
     throw Object.assign(Error('Unexpected plan or output fields'),{code:'RESULT_INVALID'});
    return [part,r];
   }));
   const bad=settled.find(r=>r.status==='rejected');if(bad)throw bad.reason;
   for(const s of settled)results.set(...s.value);
  }
 }
 return results;
}
