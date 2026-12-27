import { createMachine,createActor,fromPromise,assign,toPromise } from 'xstate';
import { Q,runCoordinator } from './coordinator.mjs';
export const DIMENSIONS=Object.freeze([
 {id:'P1',group:'physical',name:'Erişim',question:'Gerekli fiziksel/sanal erişim mevcut mu?'},
 {id:'P2',group:'physical',name:'Kaynak yeterliliği',question:'Gerekli işlemci, RAM, bellek veya araç yeterli mi?'},
 {id:'P3',group:'physical',name:'Ortam uygunluğu',question:'İş için gerekli platform, sürüm ve ortam uygun mu?'},
 {id:'H1',group:'human',name:'Açık niyet',question:'Kullanıcı isteği açıkça tanımladı mı?'},
 {id:'H2',group:'human',name:'Yetki / onay',question:'İş için gereken kullanıcı yetki veya onayı var mı?'},
 {id:'H3',group:'human',name:'Geri bildirim uyumu',question:'Kullanıcının açık düzeltmesi ve dönütüyle uyumlu mu?'},
 {id:'B1',group:'knowledge',name:'Kaynak doğruluğu',question:'Gerekli kaynağın doğruluğu yeterli kanıtla doğrulandı mı?'},
 {id:'B2',group:'knowledge',name:'Bağlam eşleşmesi',question:'Bilgi bu görevin belirtilen bağlamına uyuyor mu?'},
 {id:'B3',group:'knowledge',name:'Sonuç doğrulanabilirliği',question:'Sonucu doğrulamak için gerekli yöntem/kanıt mevcut mu?'}
].map(Object.freeze));
// Goal-first routing: each declared goal selects only its necessary checks.
export const GOAL_RULES=Object.freeze({
 'access-check':['P1'],
 'resource-check':['P2'],
 'environment-check':['P3'],
 'virtual-execution':['P1','P2','P3'],
 'clarify-intent':['H1'],
 'request-consent':['H2'],
 'apply-feedback':['H3'],
 'human-interaction':['H1','H2','H3'],
 'validate-source':['B1'],
 'match-context':['B2'],
 'verify-result':['B3'],
 'knowledge-verification':['B1','B2','B3']
});
const ids=new Map(DIMENSIONS.map((d,i)=>[d.id,i]));const groups=new Set(DIMENSIONS.map(d=>d.group));const bit=id=>{if(!ids.has(id))throw Error('Unknown dimension '+id);return 1<<ids.get(id)};
function exact(obj,required,optional=[]){if(!obj||typeof obj!=='object'||Array.isArray(obj)||required.some(k=>!Object.hasOwn(obj,k))||Object.keys(obj).some(k=>!required.includes(k)&&!optional.includes(k)))throw Error('Invalid policy contract')}
function mask(list){if(!Array.isArray(list)||new Set(list).size!==list.length)throw Error('Invalid dimension selection');return list.reduce((m,id)=>m|bit(id),0)}
const bits=n=>DIMENSIONS.filter((d,i)=>n&(1<<i)).map(d=>d.id);
const bool=x=>x===0||x===1;
// Select only the declared required conditions for this task. No additive history.
export function selectChecks(selection){
 exact(selection,[],['groups','checks','goals']);
 const gs=selection.groups??[],cs=selection.checks??[],goals=selection.goals??[];
 if(!Array.isArray(goals)||new Set(goals).size!==goals.length||goals.some(g=>!Object.hasOwn(GOAL_RULES,g)))throw Error('Unknown declared goal');
 if(!Array.isArray(gs)||new Set(gs).size!==gs.length||gs.some(g=>!groups.has(g)))throw Error('Invalid group');
 const groupMask=DIMENSIONS.reduce((m,d,i)=>gs.includes(d.group)?m|(1<<i):m,0);
 return groupMask|mask(cs)|mask([...new Set(goals.flatMap(g=>GOAL_RULES[g]))]);
}
// A combined equality over active binary dimensions, with a separate evidence-availability mask.
export function matchThresholds(active,known,actual,target){
 for(const v of [active,known,actual,target])if(!Number.isInteger(v)||v<0||v>511)throw Error('Mask outside 9-bit range');
 const missing=active&~known&511,failed=active&known&(actual^target);
 return {matched:missing===0&&failed===0,missing,failed};
}
export function evaluateControl(control){
 exact(control,['selection','facts']);
 const active=selectChecks(control.selection);
 const target=active; // Approval means every selected suitability condition is true. Alternate target masks are branch-matching only.
 if(!control.facts||typeof control.facts!=='object'||Array.isArray(control.facts))throw Error('Invalid facts');
 let known=0,actual=0;const evidence={};
 // Only selected facts are inspected. Facts are supplied, not inferred or learned.
 for(const d of DIMENSIONS){const b=bit(d.id);if(!(active&b)||!Object.hasOwn(control.facts,d.id))continue;
  const f=control.facts[d.id];exact(f,['value','evidence']);if(!bool(f.value)||typeof f.evidence!=='string'||!f.evidence.trim())throw Error('Binary fact needs explicit evidence: '+d.id);
  known|=b;if(f.value===1)actual|=b;evidence[d.id]=f.evidence;
 }
 const r=matchThresholds(active,known,actual,target);
 const branches=['physical','human','knowledge'].map(group=>{
  const mask=DIMENSIONS.reduce((m,d,i)=>d.group===group?m|(1<<i):m,0),a=active&mask;
  if(!a)return {group,active:false};
  const x=matchThresholds(a,known,actual,target);
  return {group,active:true,selected:bits(a),missing:bits(x.missing),failed:bits(x.failed),matched:x.matched};
 });
 return {action:r.matched?1:0,decision:r.matched?'YAP':'YAPMA',reason:r.failed?'UNSUITABLE':r.missing?'EVIDENCE_REQUIRED':'APPROPRIATE',active_mask:active,known_mask:known,actual_mask:actual,target_mask:target,selected:bits(active),missing:bits(r.missing),failed:bits(r.failed),branches,evidence,policy:'selective-not-cumulative'};
}
// Gate is independent of (and cannot bypass) normal QKV validation/runner isolation.
export function createControlledMachine(runner){
 return createMachine({id:'RAR-adaptive-9D',initial:'Q',context:({input})=>({input,query:null,decision:null,result:null,error:null}),states:{
  Q:{invoke:{src:fromPromise(({input})=>Promise.resolve(Q(input))),input:({context})=>context.input.request,onDone:{target:'selectiveGate',actions:assign({query:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>({code:event.error?.code??'INVALID_INPUT',message:event.error?.message})})}}},
  selectiveGate:{invoke:{src:fromPromise(({input})=>Promise.resolve(evaluateControl(input))),input:({context})=>context.input.control,onDone:{target:'route',actions:assign({decision:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>({code:'INVALID_POLICY',message:event.error?.message})})}}},
  route:{always:[{guard:({context})=>context.decision.action===1,target:'QKV'}, {target:'blocked'}]},
  QKV:{invoke:{src:fromPromise(({input})=>runCoordinator(input,runner)),input:({context})=>context.query,onDone:{target:'completed',actions:assign({result:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>({code:'QKV_ERROR',message:event.error?.message})})}}},
  blocked:{type:'final'},completed:{type:'final'},failed:{type:'final'}
 },output:({context})=>context.error?{ok:false,error:context.error}:context.result?{...context.result,control:context.decision}:{ok:false,error:{code:'CONTROL_BLOCKED',message:'Seçilen eşikler karşılanmadı.'},control:context.decision}});
}
export async function runControlled(input,runner){
 exact(input,['request','control']);const actor=createActor(createControlledMachine(runner),{input});const trace=[];actor.subscribe(s=>trace.push(s.value));actor.start();return {...await toPromise(actor),control_states:trace};
}
