// ANTİ-JEPA: train only existing approved automation recipes against an independent oracle.
// No source data retrieval, output retention, language matcher, reward or priority learning.
import { MemoryAutomation } from './memory-task.mjs';
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const own=(x,k)=>Object.hasOwn(x,k);
function fail(code,message){throw Object.assign(Error(message),{code});}
export class AntiJepaMemory{
 #automation;#verify;#learned=new Map();#invalidated=new Set();
 #counts={jobs:0,verified:0,correct:0,incorrect:0,unverified:0,failed:0};
 constructor({runner,workflows=[],verifyOutput,maxParallel=4}={}){
  if(typeof verifyOutput!=='function')fail('INVALID_VERIFIER','Independent verifier required');
  this.#automation=new MemoryAutomation({runner,workflows,maxParallel});this.#verify=verifyOutput;
 }
 get stats(){const s={...this.#counts};return {...s,accuracy_percent:s.verified?100*s.correct/s.verified:null,error_per_verified_job:s.verified?s.incorrect/s.verified:null,verification_coverage_percent:s.jobs?100*s.verified/s.jobs:null,verified_methods:this.#learned.size};}
 get automations(){return [...this.#learned.values()].sort((a,b)=>a.workflow_id<b.workflow_id?-1:a.workflow_id>b.workflow_id?1:0).map(x=>structuredClone(x));}
 // All approved examples must pass; a counterexample discards the method.
 async train({workflow_id,examples}={}){
  let contract;
  try{
   contract=this.#automation.describe(workflow_id);
   if(!contract)fail('TASK_NOT_ACCEPTED','Unknown workflow');
   if(!Array.isArray(examples)||examples.length<1||examples.length>100||!examples.every(obj))fail('INVALID_EXAMPLES','Provide bounded trusted acceptance examples');
   if(this.#invalidated.has(contract.method_id))fail('METHOD_INVALIDATED','Counterexample invalidated the recipe; review before reuse');
   let checked=0;
   for(const example of examples){
    this.#counts.jobs++;
    const inputs=structuredClone(example);
    const r=await this.#automation.runVector({workflow_id,inputs});
    if(!r.ok){
     this.#counts.failed++;this.#learned.delete(contract.method_id);this.#automation.discardPlan(workflow_id);
     fail(r.error.code,r.error.message);
    }
    let verdict=null;
    try{verdict=await this.#verify({workflow_id,inputs:structuredClone(inputs),vector:structuredClone(r.vector)});}catch{}
    if(verdict!==true&&verdict!==false){
     this.#counts.unverified++;this.#learned.delete(contract.method_id);this.#automation.discardPlan(workflow_id);
     fail('OUTPUT_UNVERIFIED','No independent correctness evidence for this example');
    }
    this.#counts.verified++;
    if(!verdict){
     this.#counts.incorrect++;this.#learned.delete(contract.method_id);this.#invalidated.add(contract.method_id);this.#automation.discardPlan(workflow_id);
     return {ok:false,error:{code:'OUTPUT_INCORRECT',message:'Counterexample rejected the method'},quality:{verified:true,score:0},stats:this.stats};
    }
    this.#counts.correct++;checked++;
   }
   if(this.#invalidated.has(contract.method_id))fail('METHOD_INVALIDATED','Concurrent counterexample invalidated the recipe');
   const automation={workflow_id,method_sha256:contract.method_id,recipe:contract.automation};
   this.#learned.set(contract.method_id,automation);
   // Only the automation recipe (not the training values, result vector or score) enters memory.
   return {ok:true,automation:structuredClone(automation),quality:{verified:true,score:100,examples:checked},stats:this.stats};
  }catch(e){return {ok:false,error:{code:e.code??'TRAINING_FAILED',message:e.code?String(e.message):'Training failed'},quality:{verified:false,score:null},stats:this.stats};}
 }
}
