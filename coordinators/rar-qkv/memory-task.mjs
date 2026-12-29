// Additive coordinator entry point. No language dictionary, matcher or new skill.
import { createHash } from 'node:crypto';
import { byTask } from './factory-catalog.mjs';
import { runFactoryTask } from './factory-task.mjs';
import { evaluateControl } from './adaptive-control.mjs';
import { executeAutomation } from './automation-script.mjs';
const own=(x,k)=>Object.hasOwn(x,k);
const obj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
const same=(a,b)=>JSON.stringify([...a].sort())===JSON.stringify([...b].sort());
function fail(code,message){throw Object.assign(Error(message),{code});}
function fields(x,required,optional=[]){if(!obj(x)||required.some(k=>!own(x,k))||Object.keys(x).some(k=>!required.includes(k)&&!optional.includes(k)))fail('INVALID_MEMORY','Unexpected fields');}
const id=x=>typeof x==='string'&&/^[a-zA-Z0-9_.-]{1,64}$/.test(x)&&!['__proto__','constructor','prototype'].includes(x);
const hash=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
// Explicit trusted workflow records; task versions and plan digests come from the verified existing catalog.
function validate(def){
 fields(def,['id','inputs','nodes','edges']);
 if(!id(def.id)||!Array.isArray(def.inputs)||!Array.isArray(def.nodes)||!Array.isArray(def.edges)||def.nodes.length<1||def.nodes.length>100||def.edges.length>1000||!def.inputs.every(id)||new Set(def.inputs).size!==def.inputs.length)fail('INVALID_MEMORY','Invalid workflow record');
 const nodes=new Map();
 for(const n of def.nodes){fields(n,['id','task_id','bind']);const r=byTask.get(n.task_id);if(!id(n.id)||nodes.has(n.id)||!r||!obj(n.bind)||!same(Object.keys(n.bind),Object.keys(r.inputs)))fail('INVALID_MEMORY','Unknown task or binding');nodes.set(n.id,{...n,route:r});}
 const edges=new Set();for(const e of def.edges){if(!Array.isArray(e)||e.length!==2||e[0]===e[1]||!nodes.has(e[0])||!nodes.has(e[1])||edges.has(JSON.stringify(e)))fail('INVALID_MEMORY','Invalid edge');edges.add(JSON.stringify(e));}
 for(const n of nodes.values())for(const b of Object.values(n.bind)){
  if(obj(b)&&Object.keys(b).length===1&&own(b,'input')&&def.inputs.includes(b.input))continue;
  if(obj(b)&&same(Object.keys(b),['node','output'])&&nodes.has(b.node)&&own(nodes.get(b.node).route.outputs,b.output)&&edges.has(JSON.stringify([b.node,n.id])))continue;
  fail('INVALID_MEMORY','Binding must reference a declared input or direct predecessor output');
 }
 return {id:def.id,inputs:[...def.inputs],nodes,edges:def.edges.map(e=>[...e])};
}
function single(r){return {id:r.task_id,inputs:Object.keys(r.inputs),nodes:[{id:'job',task_id:r.task_id,bind:Object.fromEntries(Object.keys(r.inputs).map(k=>[k,{input:k}]))}],edges:[]};}
function graphShape(m){return {nodes:[...m.nodes.keys()].sort(),edges:m.edges.map(e=>[...e]).sort((a,b)=>JSON.stringify(a)<JSON.stringify(b)?-1:JSON.stringify(a)>JSON.stringify(b)?1:0)};}
function layers(order,edges){
 const rank=new Map();for(const n of order){const pred=edges.filter(e=>e[1]===n).map(e=>rank.get(e[0]));if(pred.some(x=>x===undefined))fail('ORDER_INVALID','Dependency precedes its source');rank.set(n,pred.length?Math.max(...pred)+1:0);}
 const out=[];for(const n of order){const k=rank.get(n);(out[k]??=[]).push(n);}return out;
}
export class MemoryAutomation{
 #memory=new Map();#orders=new Map();#runner;#parallel;
 constructor({runner,workflows=[],maxParallel=4}={}){
  if(!runner||typeof runner.run!=='function'||!Number.isInteger(maxParallel)||maxParallel<1||maxParallel>32)fail('INVALID_MEMORY','Existing runner and bounded concurrency required');
  this.#runner=runner;this.#parallel=maxParallel;
  for(const r of byTask.values())this.#memory.set(r.task_id,validate(single(r)));
  for(const raw of workflows){const def=validate(structuredClone(raw));if(this.#memory.has(def.id))fail('INVALID_MEMORY','Duplicate workflow ID');this.#memory.set(def.id,def);}
 }
 get catalogSize(){return this.#memory.size;}
 // Read-only method identity and input contract for the optional ANTİ-JEPA adapter.
 describe(id){
  const m=this.#memory.get(id);if(!m)return null;
  const method={id:m.id,inputs:m.inputs,nodes:[...m.nodes.values()].map(n=>({id:n.id,task_id:n.task_id,bind:n.bind,plan_sha256:n.route.plan_sha256})),edges:m.edges};
  return {inputs:[...m.inputs],method_id:hash(method),automation:structuredClone(method)};
 }
 discardPlan(id){const m=this.#memory.get(id);if(m)this.#orders.delete(hash(graphShape(m)));}
 async #sort(m){
  const {nodes,edges}=graphShape(m),key=hash({nodes,edges});
  if(!this.#orders.has(key)){
   // V1: the immutable memory recipe defines the only allowed parts.
   // The existing rule engine expands that explicit goal; it does not infer tasks from prose.
   const pending=(async()=>{
    const facts=['workflow-goal'],rules=nodes.map(n=>({if:facts,then:'part:'+n}));
    const v1=await runFactoryTask({task_id:'5.15',inputs:{facts,rules}},this.#runner);
    if(!v1.ok)fail(v1.error.code,'Existing rule-forward-chain task rejected recipe');
    const derived=v1.result.derived,expected=rules.map((rule,i)=>({fact:rule.then,rule:i}));
    if(!Array.isArray(derived)||JSON.stringify(derived.map(d=>[d.fact,d.rule]))!==JSON.stringify(expected.map(d=>[d.fact,d.rule]))||
      !Array.isArray(v1.result.facts)||!same(v1.result.facts,[...facts,...rules.map(r=>r.then)]))
     fail('PARTS_INVALID','Rule output does not match approved memory recipe');
    const parts=derived.map(d=>d.fact.slice(5));
    // V2: order those parts using the existing topology skill; the script executes ready groups.
    const r=await runFactoryTask({task_id:'8.17',inputs:{nodes:parts,edges}},this.#runner);
    if(!r.ok)fail(r.error.code,'Existing topological-order task rejected graph');const order=r.result.order;
    if(!Array.isArray(order)||!same(order,parts)||new Set(order).size!==parts.length)fail('ORDER_INVALID','Order does not cover graph');return {order:[...order],levels:layers(order,edges)};})();
   this.#orders.set(key,pending);pending.catch(()=>{if(this.#orders.get(key)===pending)this.#orders.delete(key);});
  }
  return this.#orders.get(key);
 }
 // The model supplies only an explicit goal ID and data. The stored graph is the recipe.
 async #execute(request){
   if(!obj(request)||!own(request,'workflow_id')||!own(request,'inputs')||Object.keys(request).some(k=>!['workflow_id','inputs','control'].includes(k)))fail('INVALID_TASK_REQUEST','Explicit workflow ID and inputs required');
   const m=this.#memory.get(request.workflow_id);if(!m)fail('TASK_NOT_ACCEPTED','No accepted workflow');
   if(!obj(request.inputs)||!same(Object.keys(request.inputs),m.inputs))fail('INVALID_INPUT','Input fields do not match memory');
   const inputs=structuredClone(request.inputs),hasControl=own(request,'control'),control=hasControl?structuredClone(request.control):null;
   if(hasControl&&!evaluateControl(control).action)fail('CONTROL_BLOCKED','Selected thresholds not met');
   const {order,levels}=await this.#sort(m);
   const results=await executeAutomation({memory:m,inputs,levels,runner:this.#runner,maxParallel:this.#parallel,hasControl,control});
   return {m,order,levels,results};
 }
 // Existing memory interface remains compatible.
 async run(request){
  try{
   const {m,order,levels,results}=await this.#execute(request);
   return {ok:true,workflow_id:m.id,order:[...order],levels:levels.map(l=>[...l]),results:Object.fromEntries(order.map(n=>[n,results.get(n).result]))};
  }catch(e){return {ok:false,error:{code:e.code??'WORKFLOW_ERROR',message:String(e.message)}};}
 }
 // Vector means the ordered sequence of combined outputs, not a mathematical embedding.
 async runVector(request){
  try{
   const {m,order,results}=await this.#execute(request);
   return {ok:true,workflow_id:m.id,vector:order.map(part=>({part,output:results.get(part).result}))};
  }catch(e){return {ok:false,error:{code:e.code??'WORKFLOW_ERROR',message:String(e.message)}};}
 }
 // Preserve the original successful Factory Task response for the explicit single-task API.
 async runTask(request){
  try{
   if(!obj(request)||!own(request,'task_id')||!own(request,'inputs')||Object.keys(request).some(k=>!['task_id','inputs','control'].includes(k)))fail('INVALID_TASK_REQUEST','Explicit task_id and inputs required.');
   if(typeof request.task_id!=='string'||!/^\d{1,2}\.\d{1,2}$/.test(request.task_id))fail('INVALID_TASK_ID','Invalid stable task ID.');
   if(!byTask.has(request.task_id))fail('TASK_NOT_ACCEPTED','No accepted plan for this task.');
   if(!obj(request.inputs)||!same(Object.keys(request.inputs),Object.keys(byTask.get(request.task_id).inputs)))fail('INVALID_INPUT','Input fields do not match plan.');
   if(Buffer.byteLength(JSON.stringify(request.inputs),'utf8')>250*1024)fail('INPUT_TOO_LARGE','HTTP input size limit.');
   const {task_id,...rest}=request;
   const {results}=await this.#execute({workflow_id:task_id,...rest});
   return results.get('job');
  }catch(e){return e.factoryFailure??{ok:false,error:{code:e.code??'WORKFLOW_ERROR',message:String(e.message)}};}
 }
}
