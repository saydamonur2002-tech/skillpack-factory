import {isV1,v1Result} from './v1-fixture.mjs';
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { byTask,catalogInfo } from '../factory-catalog.mjs';
import { runFactoryTask } from '../factory-task.mjs';
import { isAutomationRequest,runAutomationRequest } from '../workflow-entry.mjs';
import { MemoryAutomation } from '../memory-task.mjs';
const fixtures=JSON.parse(readFileSync(new URL('../../../chain/fabrika/otomasyon/kabul.json',import.meta.url)));
const memory=JSON.parse(readFileSync(new URL('../examples/memory-workflows.json',import.meta.url)));
const fixtureResult=r=>Object.fromEntries(Object.entries(r.outputs).map(([k,s])=>[k,s.encoding==='base64'?{content_base64:fixtures[r.task_id].expected[k]}:fixtures[r.task_id].expected[k]]));
function topo({nodes,edges}){let order=[];while(order.length<nodes.length){const n=nodes.filter(n=>!order.includes(n)&&edges.every(([s,t])=>t!==n||order.includes(s))).sort()[0];if(!n)throw Error('cycle');order.push(n);}return {order};}
function runner(){return {calls:[],async run(job,inputs){this.calls.push(job);if(isV1(job,inputs))return v1Result(inputs);if(job==='sp03-8-17')return topo(inputs);return fixtureResult([...byTask.values()].find(r=>r.job===job));}};}
test('closed automation grammar, no RAR writer routing for explicit goals',async()=>{
 assert.equal(isAutomationRequest({task_id:'8.18'}),true);
 assert.equal(isAutomationRequest({workflow_id:'example'}),true);
 assert.equal(isAutomationRequest({operation:'symbol'}),false);
 assert.equal(isAutomationRequest({request:{operation:'symbol'},control:{}}),false);
 const r=runner();
 for(const bad of [{workflow_id:'unknown',inputs:{}},{task_id:'no',inputs:{}},{task_id:'8.18',workflow_id:'8.18',inputs:{}},{task_id:'8.18',inputs:{},operation:'symbol'}])
  assert.equal((await runAutomationRequest(bad,r)).ok,false);
 assert.equal(r.calls.length,0);
});
test('new single-task path preserves actual Factory Task envelope for all accepted routes',async()=>{
 const r=runner(),old=runner(),a=new MemoryAutomation({runner:r});
 for(const [id] of byTask){
  const q={task_id:id,inputs:fixtures[id].input};
  assert.deepEqual(await a.runTask(q),await runFactoryTask(q,old),id);
 }
 assert.equal(old.calls.length,221);
 assert.equal(r.calls.length,223);
 for(const b of catalogInfo().blocked)assert.equal((await a.runTask({task_id:b.task_id,inputs:{}})).error.code,'TASK_NOT_ACCEPTED');
 assert.equal(r.calls.length,223);
});
test('Multi/Data/CODER executes concurrent ready parts; vector is ordered combined outputs',async()=>{
 let active=0,max=0,completed=[];const r={async run(job,inputs){
  if(isV1(job,inputs))return v1Result(inputs);if(job==='sp03-8-17')return topo(inputs);
  active++;max=Math.max(max,active);
  const id=[...byTask.values()].find(x=>x.job===job).task_id;
  await new Promise(y=>setTimeout(y,id==='8.18'?20:1));
  if(id==='8.1'){assert.ok(completed.includes('8.18'));assert.equal(inputs.text,'hello');}
  completed.push(id);active--;
  return id==='8.18'?{text:'hello',missing:[]}:id==='8.1'?{text:'world',added:1,removed:1,unchanged:0,ops:[]}:fixtureResult(byTask.get(id));
 }};
 const q={workflow_id:memory[0].id,inputs:{template:'{{x}}',values:{x:'hello'},missing:'keep',edits:[{start:0,end:5,replacement:'world'}],...fixtures['1.10'].input,...fixtures['5.15'].input}};
 const a=await runAutomationRequest(q,r,{workflows:memory});assert.equal(a.ok,true,JSON.stringify(a.error));assert.equal(max,3);assert.notEqual(completed[0],'8.18');
 assert.deepEqual(a.vector.map(x=>x.part),['a-render','b-edit','c-table','d-rules']);
 assert.equal(a.vector.find(x=>x.part==='b-edit').output.text,'world');
 assert.deepEqual(a.vector.find(x=>x.part==='c-table').output,fixtureResult(byTask.get('1.10')));
 assert.equal(Object.hasOwn(a,'results'),false);
});

test('actual CLI routes structured task and vector through unchanged HTTP Factory Task adapter',async()=>{
 const {createServer}=await import('node:http'),{createHash}=await import('node:crypto'),{spawn}=await import('node:child_process');
 const {fileURLToPath}=await import('node:url'),{inputSchema,byJob}=await import('../factory-catalog.mjs');
 const calls=[],runs=new Map(),server=createServer(async(req,res)=>{
  try{
   let body;
   if(req.url==='/v1/saglik')body={durum:'hazir',yalitim_gecti:true};
   else{
    assert.equal(req.headers.authorization,'Bearer test-only');
    if(req.url==='/v1/isler')body={isler:[...byJob.values()].map(r=>({is:r.job,girdi_semasi:inputSchema(r),plan_sha256:r.plan_sha256}))};
    else if(req.url==='/v1/kosular'&&req.method==='POST'){
     const chunks=[];for await(const c of req)chunks.push(c);const q=JSON.parse(Buffer.concat(chunks));
     const route=byJob.get(q.is),result=isV1(q.is,q.girdiler)?v1Result(q.girdiler):q.is==='sp03-8-17'?topo(q.girdiler):fixtureResult(route);
     calls.push(q.is);const id='k-'+String(calls.length).padStart(32,'0');runs.set(id,{route,result});
     body={kosu_id:id,is:q.is,durum:'tamamlandi'};res.statusCode=202;
    }else{
     const id=req.url.split('/')[3],{route,result}=runs.get(id);
     body={kosu_id:id,ciktilar:Object.fromEntries(Object.entries(route.outputs).map(([k,s])=>{
      const b=Buffer.from(JSON.stringify(result[k])+'\n');
      return [k,{dosya:s.file_name,boyut:b.length,sha256:createHash('sha256').update(b).digest('hex'),icerik_base64:b.toString('base64')}];
     }))};
    }
   }
   res.setHeader('content-type','application/json');res.end(JSON.stringify(body));
  }catch(e){res.statusCode=500;res.end(JSON.stringify({hata:{kod:'TEST_FAILURE'}}));}
 });
 await new Promise(y=>server.listen(0,'127.0.0.1',y));
 const cli=fileURLToPath(new URL('../cli.mjs',import.meta.url));
 const call=(q,args=[],script=cli,stream=false)=>new Promise((resolve,reject)=>{
  const p=spawn(process.execPath,[script,...args],{env:{...process.env,SKILLPACK_TOKEN:'test-only',SKILLPACK_URL:'http://127.0.0.1:'+server.address().port},stdio:['pipe','pipe','pipe']});
  let out='',err='';p.stdout.on('data',d=>out+=d);p.stderr.on('data',d=>err+=d);p.on('error',reject);
  p.on('close',code=>{try{assert.equal(code,0,err+out);resolve(stream?out.trim().split('\n').map(line=>JSON.parse(line)):JSON.parse(out));}catch(e){reject(e);}});p.stdin.end(stream?q.map(item=>JSON.stringify(item)).join('\n')+'\n':JSON.stringify(q));
 });
 try{
  const q={task_id:'10.5',inputs:fixtures['10.5'].input};
  const old=await call(q,['--factory-task']);assert.equal(old.ok,true);assert.deepEqual(old.result,fixtureResult(byTask.get('10.5')));
  const vector=await call({workflow_id:'10.5',inputs:q.inputs});assert.deepEqual(vector,{ok:true,workflow_id:'10.5',vector:[{part:'job',output:old.result}]});
  assert.deepEqual(calls,['sp03-5-15','sp03-8-17','sp03-10-5','sp03-5-15','sp03-8-17','sp03-10-5']);
  const before=calls.length,request={workflow_id:'10.5',inputs:q.inputs};
  const repeated=await call([request,request],['--stream','--vector'],fileURLToPath(new URL('../memory-cli.mjs',import.meta.url)),true);
  assert.deepEqual(repeated,[vector,vector]);
  assert.deepEqual(calls.slice(before),['sp03-5-15','sp03-8-17','sp03-10-5','sp03-10-5']);
 }finally{await new Promise(y=>server.close(y));}
});

test('V1 rule output is checked against memory; invalid results never start V2; retry recomputes',async()=>{
 const calls=[];let broken=true;
 const r={async run(job,inputs){
  calls.push(job);
  if(isV1(job,inputs))return broken?{facts:['workflow-goal','part:unknown'],derived:[{fact:'part:unknown',rule:0}]}:v1Result(inputs);
  if(job==='sp03-8-17')return topo(inputs);
  return fixtureResult(byTask.get('10.5'));
 }};
 const a=new MemoryAutomation({runner:r}),q={workflow_id:'10.5',inputs:fixtures['10.5'].input};
 assert.equal((await a.runVector(q)).error.code,'PARTS_INVALID');
 assert.deepEqual(calls,['sp03-5-15']);
 broken=false;
 assert.equal((await a.runVector(q)).ok,true);
 assert.deepEqual(calls,['sp03-5-15','sp03-5-15','sp03-8-17','sp03-10-5']);
});
