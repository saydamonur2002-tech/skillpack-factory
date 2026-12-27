// Coordinator-level routing, outside the four code writer operations and outside Skillpack packages.
import {createMachine,createActor,fromPromise,assign,toPromise} from 'xstate';
import {taskInfo} from './factory-catalog.mjs';
import {evaluateControl} from './adaptive-control.mjs';
function fail(code,message){throw Object.assign(Error(message),{code})}
function select(q){
  if(!q||typeof q!=='object'||Array.isArray(q)||!Object.hasOwn(q,'task_id')||!Object.hasOwn(q,'inputs')||Object.keys(q).some(k=>!['task_id','inputs','control'].includes(k)))fail('INVALID_TASK_REQUEST','Explicit task_id and inputs required.');
  if(typeof q.task_id!=='string'||!/^\d{1,2}\.\d{1,2}$/.test(q.task_id))fail('INVALID_TASK_ID','Invalid stable task ID.');
  const route=taskInfo(q.task_id);if(!route)fail('TASK_NOT_ACCEPTED','No accepted plan for this task.');
  if(!q.inputs||typeof q.inputs!=='object'||Array.isArray(q.inputs)||JSON.stringify(Object.keys(q.inputs).sort())!==JSON.stringify(Object.keys(route.inputs).sort()))fail('INVALID_INPUT','Input fields do not match plan.');
  // Full schema validation remains in the actual Runner; never coerce input or invent parameters.
  if(Buffer.byteLength(JSON.stringify(q.inputs),'utf8')>250*1024)fail('INPUT_TOO_LARGE','HTTP input size limit.');
  const control=Object.hasOwn(q,'control')?evaluateControl(q.control):null;
  if(control&&!control.action)fail('CONTROL_BLOCKED','Selected thresholds were not met.');
  return {route,inputs:q.inputs,control};
}
export async function runFactoryTask(q,runner){
 const m=createMachine({id:'RAR-factory-task',initial:'Q',context:({input})=>({q:input,selected:null,result:null,error:null}),states:{
 Q:{invoke:{src:fromPromise(({input})=>Promise.resolve(select(input))),input:({context})=>context.q,onDone:{target:'K',actions:assign({selected:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>({code:event.error.code??'INVALID_TASK_REQUEST',message:event.error.message})})}}},
 K:{always:'V'},
 V:{invoke:{src:fromPromise(({input,signal})=>runner.run(input.route.job,input.inputs,signal)),input:({context})=>context.selected,onDone:{target:'reflecting',actions:assign({result:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>({code:event.error.code??'RUNNER_ERROR',message:event.error.message})})}}},
 reflecting:{always:'completed'},completed:{type:'final'},failed:{type:'final'}
 },output:({context:c})=>c.error?{ok:false,error:c.error}:{ok:true,task_id:c.selected.route.task_id,job:c.selected.route.job,plan_sha256:c.selected.route.plan_sha256,steps:c.selected.route.steps,result:c.result,control:c.selected.control}});
 const actor=createActor(m,{input:q}),states=[];actor.subscribe(s=>{if(states.at(-1)!==s.value)states.push(s.value)});actor.start();return {...await toPromise(actor),states};
}
