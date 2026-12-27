import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createMachine, createActor, fromPromise, assign, toPromise } from 'xstate';
const HOME=dirname(fileURLToPath(import.meta.url));
const DATA=resolve(HOME,'data');
const integrity=JSON.parse(readFileSync(resolve(DATA,'INTEGRITY.json'),'utf8')).files;
const read=p=>{const file=resolve(DATA,p);if(!file.startsWith(DATA+'/')||!Object.hasOwn(integrity,p))throw Error('Unregistered data file');const bytes=readFileSync(file);if(createHash('sha256').update(bytes).digest('hex')!==integrity[p])throw Error('Data SHA-256 mismatch: '+p);return JSON.parse(bytes.toString('utf8'))};
const OP=['symbol','template','compose','edit'];
class QKVError extends Error { constructor(code,message,details){super(message);this.code=code;this.details=details;} }
const fail=(code,msg,details)=>{throw new QKVError(code,msg,details)};
const isObj=x=>x!==null&&typeof x==='object'&&!Array.isArray(x);
function keys(x,required,optional=[]){if(!isObj(x)||required.some(k=>!Object.hasOwn(x,k))||Object.keys(x).some(k=>!required.includes(k)&&!optional.includes(k)))fail('INVALID_INPUT','Alanlar sözleşmeye uymuyor.',{required,optional});}
function str(x,name,max=65536){if(typeof x!=='string'||[...x].length>max||!x.isWellFormed())fail('INVALID_INPUT',name+' geçersiz.');return x}
function array(x,name,max=100){if(!Array.isArray(x)||x.length>max)fail('INVALID_INPUT',name+' geçersiz.');return x}
const byteLength=x=>Buffer.byteLength(JSON.stringify(x),'utf8');
function budget(x,limit=65536){if(byteLength(x)>limit)fail('INPUT_TOO_LARGE','JSON girdi sınırı aşıldı.');}
const symbols=new Map(Object.values(read('symbols.json')).flat().map(x=>[x.symbol,x]));
const index=read('memory/INDEX.json');
const rules=read('memory/prior-inference-reference.json').rules;
const nativeWat=new Map(read('native-wat-catalog.json').instructions.map(x=>[x.symbol,x]));
const recovered=new Map(read('recovered-templates.json').templates.map(x=>[x.id,x]));
const ruleMap=new Map(rules.map(r=>[r.symbol+'|'+r.language,r]));
const langs=new Set(rules.map(r=>r.language));
for(const r of rules){let s=symbols.get(r.symbol);if(!s||s.english.split(' — ')[0]!==r.mnemonic)fail('CATALOG_MISMATCH','Sembol-hafıza eşlemesi uyuşmaz.')}
const scopes=new Map();
function scopeRecords(scope){
 if(!Object.hasOwn(index.scopes,scope))fail('UNKNOWN_SCOPE','Bilinmeyen kaynak kapsamı.');
 if(!scopes.has(scope))scopes.set(scope,read('memory/'+index.scopes[scope].file).templates);
 return scopes.get(scope);
}
export function extensionSummary(){return {nativeWat:nativeWat.size,recovered:recovered.size,explicitContext:[...recovered.values()].filter(r=>!r.requires_source_override_confirmation).length,sourceReview:[...recovered.values()].filter(r=>r.requires_source_override_confirmation).length};}
export function catalogSummary(){return {symbols:symbols.size,sourceTemplates:index.templates,scopes:Object.keys(index.scopes).length,symbolRules:rules.length,linkedSymbols:new Set(rules.map(r=>r.symbol)).size,renderVerified:index.counts.existing_skill_render_verified,blocked:index.counts.needs_explicit_upstream_adapter};}
// Q: explicit command only. No natural-language prediction.
export function Q(request){
 budget(request,524288);
 if(!isObj(request)||!OP.includes(request.operation))fail('UNKNOWN_OPERATION','Dört işlevden birini açıkça seç.');
 switch(request.operation){
  case 'symbol':if(Object.hasOwn(request,'instruction')){keys(request,['operation','language','instruction']);if(request.language!=='wat')fail('NATIVE_WAT_ONLY','Native instruction mode is WAT only.');keys(request.instruction,['symbol','immediate']);str(request.instruction.symbol,'symbol',40);str(request.instruction.immediate,'immediate',4096);}else{keys(request,['operation','language','expr']);str(request.language,'language',30);}break;
  case 'template':keys(request,['operation','scope','trigger','values'],['candidate_id','source_override_confirmed']);if(Object.hasOwn(request,'source_override_confirmed')&&typeof request.source_override_confirmed!=='boolean')fail('INVALID_INPUT','source_override_confirmed boolean olmalı.');str(request.scope,'scope',100);str(request.trigger,'trigger',200);if(Object.hasOwn(request,'candidate_id'))str(request.candidate_id,'candidate_id',100);if(!isObj(request.values))fail('INVALID_INPUT','values nesne olmalı.');break;
  case 'compose':keys(request,['operation','parts','separator'],['edges']);array(request.parts,'parts');str(request.separator,'separator',1024);if(Object.hasOwn(request,'edges'))array(request.edges,'edges',900);break;
  case 'edit':keys(request,['operation','text','edits']);str(request.text,'text',4096);array(request.edits,'edits');break;
 }
 return structuredClone(request);
}
function literalCode(language,v){
 if(language==='c')return 'UINT32_C('+v+')';
 if(language==='rust')return v+'u32';
 if(language==='go')return '(func() uint32 { return '+v+' })()';
 if(language==='wat')return '(i32.const '+v+')';
 return String(v);
}
// K: use previous internal typed adapters. No new semantic rules, no unsupported opcode guessing.
// A flat assemble request protects all literal source chunks against re-interpretation.
function symbolMatch(q){
 if(Object.hasOwn(q,'instruction')){
  const i=q.instruction,r=nativeWat.get(i.symbol);if(!r)fail('UNKNOWN_SYMBOL','Sembol sözlükte yok.');
  if(r.wat_parser.immediate===null&&i.immediate.trim()!=='')fail('UNEXPECTED_IMMEDIATE','Kaynak parser bu komut için immediate tanımlamıyor.');
  if(i.immediate.includes('\n')||i.immediate.includes('\r'))fail('INVALID_IMMEDIATE','Tek WAT komut parçası bekleniyor.');
  if(r.semantic_variant?.startsWith('typed select')&&!/^\s*\(result\s+[^)]+\)\s*$/.test(i.immediate))fail('VARIANT_MISMATCH','Typed select için açık (result ...) gerekli.');
  if(r.semantic_variant==='untyped select'&&i.immediate.trim()!=='')fail('VARIANT_MISMATCH','Untyped select için immediate boş olmalı.');
  if(r.semantic_variant==='nullable target ref type'&&!/^\s*\(ref\s+null\s+[^)]+\)\s*$/.test(i.immediate))fail('VARIANT_MISMATCH','Nullable reference type gerekli.');
  if(r.semantic_variant==='non-null target ref type'&&!/^\s*\(ref\s+(?!null(?:\s|\)))[^)]+\)\s*$/.test(i.immediate))fail('VARIANT_MISMATCH','Non-null reference type gerekli.');
  const fill={template:i.immediate.trim()? '{{mnemonic}} {{immediate}}':'{{mnemonic}}',values:{mnemonic:r.mnemonic,...(i.immediate.trim()?{immediate:i.immediate.trim()}:{})},missing:'error'};
  budget(fill);
  return {mode:'symbol',fill,outputType:'wat-instruction-fragment',language:'wat',variables:{},requirements:['Full module context and actual WAT parser/validator required before execution.'],trace:[{symbol:r.symbol,mnemonic:r.mnemonic,parser:r.wat_parser,provenance:'official WebAssembly spec + Bytecode Alliance wast parser',validation:'source correspondence only; instruction immediate and stack not validated',relaxed_simd:r.relaxed_simd}]};
 }
 if(!langs.has(q.language))fail('UNSUPPORTED_LANGUAGE','Bu hedef dile doğrulanmış iç eşleme yok.');
 let count=0;const trace=[],variables=new Set(),requirements=new Set();
 function walk(node,depth){
  if(++count>1000||depth>80)fail('INPUT_TOO_LARGE','İfade ağacı sınırı.');
  if(!isObj(node))fail('INVALID_INPUT','İfade düğümü nesne olmalı.');
  if(Object.hasOwn(node,'u32')){keys(node,['u32']);if(!Number.isInteger(node.u32)||node.u32<0||node.u32>4294967295)fail('INVALID_U32','u32 değeri geçersiz.');return {segments:[literalCode(q.language,node.u32)],type:'u32'};}
  if(Object.hasOwn(node,'variable')){keys(node,['variable']);if(typeof node.variable!=='string'||!/^[A-Za-z_][A-Za-z0-9_]{0,63}$/.test(node.variable))fail('INVALID_VARIABLE','Değişken adı geçersiz.');const v='v_'+node.variable;variables.add(v);return {segments:[q.language==='wat'?'(local.get $'+v+')':v],type:'u32'};}
  keys(node,['symbol','args']);if(typeof node.symbol!=='string'||!symbols.has(node.symbol))fail('UNKNOWN_SYMBOL','Sembol sözlükte yok.');
  const r=ruleMap.get(node.symbol+'|'+q.language);if(!r)fail('NO_RULE','Sembol var ancak bu hedef için hazır çıkarım şablonu yok.',{symbol:node.symbol,language:q.language});
  if(!Array.isArray(node.args)||node.args.length!==r.inputs.length)fail('ARITY_MISMATCH','Sembolün girdi sayısı uyuşmaz.');
  const children=node.args.map(n=>walk(n,depth+1));
  if(children.some((c,i)=>c.type!==r.inputs[i]))fail('TYPE_MISMATCH','Girdi türleri eşleşmedi.');
  const segments=r.template.split(/(@a@|@b@)/g).filter(Boolean).flatMap(x=>x==='@a@'?children[0].segments:x==='@b@'?children[1].segments:[x]);
  trace.push({symbol:r.symbol,mnemonic:r.mnemonic,rule_id:r.id,provenance:r.provenance});
  r.requirements.forEach(x=>requirements.add(x));
  return {segments,type:r.output};
 }
 const result=walk(q.expr,0);if(q.language==='c')requirements.add('#include <stdint.h>');
 const values={},tokens=[];result.segments.forEach((s,i)=>{const name='piece_'+i;values[name]=s;tokens.push('{{'+name+'}}')});
 const fill={template:tokens.join(''),values,missing:'error'};budget(fill);
 return {mode:'symbol',fill,outputType:result.type,language:q.language,variables:Object.fromEntries([...variables].sort().map(v=>[v,'u32'])),requirements:[...requirements].sort(),trace};
}
function templateMatch(q){
 const candidates=scopeRecords(q.scope).filter(t=>t.trigger===q.trigger);
 if(!candidates.length)fail('NO_TEMPLATE','Kesin kapsam/tetikleyici eşleşmesi yok.');
 let chosen;
 if(q.candidate_id!==undefined){chosen=candidates.find(t=>t.id===q.candidate_id);if(!chosen)fail('UNKNOWN_CANDIDATE','Aday seçilen kapsam/tetikleyiciye ait değil.');}
 else if(candidates.length===1){chosen=candidates[0];}
 else fail('NEEDS_SELECTION','Birden fazla kaynak şablon var; aday kimliğini seç.',candidates.map(t=>({id:t.id,description:t.source_description,path:t.source_path,line:t.source_line,status:t.status})));
 let mapped=chosen;
 if(!chosen.call||chosen.status!=='existing_skill_render_verified'){
  mapped=recovered.get(chosen.id);
  if(!mapped)fail('UPSTREAM_ADAPTER_REQUIRED','Kaynak şablon için açık bağlam eşlemesi yok.');
  if(mapped.requires_source_override_confirmation&&q.source_override_confirmed!==true)fail('SOURCE_REVIEW_REQUIRED','Kaynak sözdizimi kullanıcı tarafından düzeltilmeli; açık onay gerekli.',{id:chosen.id,slots:mapped.source_review_slots});
 }
 const expected=mapped.call.required_user_values;const unknown=Object.keys(q.values).filter(k=>!expected.includes(k));const missing=expected.filter(k=>!Object.hasOwn(q.values,k));
 if(unknown.length||missing.length)fail('SLOT_MISMATCH','Tüm slot değerleri açıkça verilmelidir.',{missing,unknown});
 for(let k of expected)str(q.values[k],k);
 const fill={template:mapped.call.input_template,values:{...mapped.call.fixed_values,...q.values},missing:'error'};
 budget(fill);
 return {mode:'template',fill,templateId:chosen.id,source:{path:chosen.source_path,line:chosen.source_line,scope:chosen.scope,trigger:chosen.trigger,status:mapped.status,explicit_context:mapped!==chosen}};
}
function matchPart(part){
 if(Object.hasOwn(part,'text')){keys(part,['id','text']);return {id:part.id,mode:'literal',text:str(part.text,'part text')};}
 keys(part,['id','request']);const b=Q(part.request);if(!['symbol','template'].includes(b.operation))fail('INVALID_PART','Parça sadece sembol, şablon veya açık metin olabilir.');
 return {id:part.id,...K(b)};
}
export function K(q){
 if(q.operation==='symbol')return symbolMatch(q);
 if(q.operation==='template')return templateMatch(q);
 if(q.operation==='compose'){
  const ids=new Set(),parts=q.parts.map(p=>{if(!isObj(p)||typeof p.id!=='string'||!/^[A-Za-z0-9_.-]{1,64}$/.test(p.id)||ids.has(p.id))fail('INVALID_PART_ID','Parça kimliği geçersiz veya yinelenmiş.');ids.add(p.id);return matchPart(p)});
  const nodes=parts.map(p=>p.id);let edges=nodes.slice(1).map((id,i)=>[nodes[i],id]);
  for(let e of q.edges??[]){if(!Array.isArray(e)||e.length!==2||!ids.has(e[0])||!ids.has(e[1])||e[0]===e[1])fail('INVALID_EDGE','Bağımlılık geçersiz.');if(nodes.indexOf(e[0])>=nodes.indexOf(e[1]))fail('ORDER_CONFLICT','Bağımlılık, açık parça sırası ile çelişiyor.');if(!edges.some(x=>x[0]===e[0]&&x[1]===e[1]))edges.push(e)}
  if(edges.length>1000)fail('INPUT_TOO_LARGE','DAG kenar sınırı.');
  return {mode:'compose',parts,nodes,edges,separator:q.separator};
 }
 if(q.operation==='edit'){
  let previousStart=-1,previousEnd=0,len=[...q.text].length;
  const edits=q.edits.map((e,i)=>{
   if(!isObj(e))fail('INVALID_EDIT','Düzenleme nesne olmalı.');
   if(!Number.isInteger(e.start)||!Number.isInteger(e.end)||e.start<0||e.start>e.end||e.end>len||e.start<=previousStart||e.start<previousEnd)fail('INVALID_EDIT_RANGE','Aralıklar sıralı, örtüşmesiz ve Unicode kod noktası cinsinden olmalı.');
   previousStart=e.start;previousEnd=e.end;
   if(Object.hasOwn(e,'replacement')){keys(e,['start','end','replacement']);return {start:e.start,end:e.end,part:{mode:'literal',text:str(e.replacement,'replacement',1024)}};}
   keys(e,['start','end','request']);const b=Q(e.request);if(!['symbol','template'].includes(b.operation))fail('INVALID_EDIT','Düzenleme yalnız sembol veya şablon çıktısı alır.');
   return {start:e.start,end:e.end,part:K(b)};
  });
  return {mode:'edit',text:q.text,edits};
 }
 fail('UNKNOWN_OPERATION','İşlev bilinmiyor.');
}
// V: actual accepted workflow ordering, with total-order edges from explicit user sequence.
// No ambiguous lexicographic fallback is admitted.
export async function V(k,runner,signal){
 if(k.mode!=='compose')return k;
 const out=await runner.run('sp03-8-17',{nodes:k.nodes,edges:k.edges},signal);
 if(JSON.stringify(out.order)!==JSON.stringify(k.nodes))fail('ORDER_MISMATCH','Mevcut sıralama becerisi açık sıraya uymadı.');
 return {...k,order:out.order};
}
async function render(p,runner,signal){
 if(p.mode==='literal')return {text:p.text};
 budget(p.fill);
 const res=await runner.run('sp03-8-18',p.fill,signal);
 if(typeof res.text!=='string'||!Array.isArray(res.missing)||res.missing.length)fail('FILL_FAILED','Şablon doldurma sonucu eksik veya geçersiz.');
 return {text:res.text,...(p.mode==='symbol'?{type:p.outputType,language:p.language,variables:p.variables,requirements:p.requirements,ruleTrace:p.trace}:{templateId:p.templateId,source:p.source})};
}
// Four user-approved writer algorithms. All rendering and edit operations invoke accepted SkillPack tasks.
export async function writeSymbol(k,runner,signal){return render(k,runner,signal)}
export async function writeTemplate(k,runner,signal){return render(k,runner,signal)}
export async function writeCompose(k,runner,signal){
 const byId=new Map(k.parts.map(p=>[p.id,p]));const values={},tokens=[],parts=[];
 // Consolidate all already-selected templates into one actual template-fill invocation.
 // Prefix bindings to avoid collisions, retaining literal source data as values.
 for(const [i,id] of k.order.entries()){
  if(signal?.aborted)fail('CANCELLED','İptal edildi.');
  const p=byId.get(id),prefix='p_'+i+'_';
  if(i){tokens.push('{{sep}}');values.sep=k.separator;}
  if(p.mode==='literal'){values[prefix+'literal']=p.text;tokens.push('{{'+prefix+'literal}}');parts.push({id,mode:p.mode});continue;}
  const merged=p.fill.template.replace(/\{\{([A-Za-z_][A-Za-z0-9_]*)\}\}/g,(_,key)=>{
   if(!Object.hasOwn(p.fill.values,key))fail('SLOT_MISMATCH','Parça bağlamı eksik.');
   const bound=prefix+key;values[bound]=p.fill.values[key];return '{{'+bound+'}}';
  });
  tokens.push(merged);
  parts.push({id,mode:p.mode,...(p.mode==='symbol'?{language:p.language,type:p.outputType,ruleTrace:p.trace,requirements:p.requirements,variables:p.variables}:{templateId:p.templateId,source:p.source})});
 }
 const fill={template:tokens.join(''),values,missing:'error'};budget(fill);
 const res=await runner.run('sp03-8-18',fill,signal);if(typeof res.text!=='string'||!Array.isArray(res.missing)||res.missing.length)fail('FILL_FAILED','Birleştirme başarısız.');
 return {text:res.text,order:k.order,parts};
}
export async function writeEdit(k,runner,signal){
 const edits=[];const replacements=[];
 for(const e of k.edits){const part=await render(e.part,runner,signal);str(part.text,'replacement',1024);edits.push({start:e.start,end:e.end,replacement:part.text});replacements.push(part);}
 const req={text:k.text,edits};budget(req);
 const out=await runner.run('sp03-8-1',req,signal);
 if(typeof out.text!=='string'||!Array.isArray(out.ops))fail('PATCH_FAILED','Düzenleme sonucu geçersiz.');
 return {...out,replacements};
}
const WRITERS={symbol:writeSymbol,template:writeTemplate,compose:writeCompose,edit:writeEdit};
function problem(e){return {code:e?.code??'COORDINATOR_ERROR',message:e?.message??'İş tamamlanamadı.',...(e?.details===undefined?{}:{details:e.details})}}
export function createCoordinator(runner){
 if(!runner||typeof runner.run!=='function')throw Error('Existing runner adapter required');
 return createMachine({
  id:'RAR-QKV',initial:'Q',
  context:({input})=>({request:input,query:null,knowledge:null,plan:null,result:null,reflection:null,error:null}),
  states:{
   Q:{invoke:{src:fromPromise(({input})=>Promise.resolve(Q(input))),input:({context})=>context.request,onDone:{target:'K',actions:assign({query:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>problem(event.error)})}}},
   K:{invoke:{src:fromPromise(({input})=>Promise.resolve(K(input))),input:({context})=>context.query,onDone:{target:'V',actions:assign({knowledge:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>problem(event.error)})}}},
   V:{invoke:{src:fromPromise(({input,signal})=>V(input,runner,signal)),input:({context})=>context.knowledge,onDone:{target:'writing',actions:assign({plan:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>problem(event.error)})}}},
   writing:{invoke:{src:fromPromise(({input,signal})=>WRITERS[input.mode](input,runner,signal)),input:({context})=>context.plan,onDone:{target:'reflecting',actions:assign({result:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>problem(event.error)})}}},
   reflecting:{invoke:{src:fromPromise(({input})=>Promise.resolve({format:'text',operation:input.operation,characters:[...input.result.text].length,message:'Metin çıktısı hazır; kaynak dosya veya çalıştırma yapılmadı.'})),input:({context})=>({operation:context.query.operation,result:context.result}),onDone:{target:'completed',actions:assign({reflection:({event})=>event.output})},onError:{target:'failed',actions:assign({error:({event})=>problem(event.error)})}}},
   completed:{type:'final'},failed:{type:'final'}
  },
  output:({context})=>context.error?{ok:false,error:context.error}:{ok:true,operation:context.query.operation,result:context.result,reflection:context.reflection}
 });
}
export async function runCoordinator(request,runner){
 const machine=createCoordinator(runner),actor=createActor(machine,{input:request}),states=[];
 actor.subscribe(s=>{if(states.at(-1)!==s.value)states.push(s.value)});
 actor.start();const output=await toPromise(actor);return {...output,states};
}
