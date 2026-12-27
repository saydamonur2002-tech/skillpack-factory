import test from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { byTask,byJob,catalogInfo,inputSchema } from '../factory-catalog.mjs';
import { runFactoryTask } from '../factory-task.mjs';
import { runCoordinator } from '../coordinator.mjs';
import { SkillpackHttpRunner } from '../runner-http.mjs';
const fixtures=JSON.parse(readFileSync(process.env.SKILLPACK_TEST_FIXTURES??new URL('../../../chain/fabrika/otomasyon/kabul.json',import.meta.url),'utf8'));
const hash=b=>createHash('sha256').update(b).digest('hex');
test('221 accepted jobs, 204 archive hashes and 20 excluded tasks',()=>{
 const c=catalogInfo();assert.deepEqual(c.counts,{tasks:241,accepted:221,blocked:20,archives:204});
 assert.equal(new Set([...byTask.values()].flatMap(x=>x.steps.map(s=>s.archive_sha256))).size,204);
 assert.deepEqual([...byTask.keys()].sort(),Object.keys(fixtures).sort());
 for(const b of c.blocked)assert.equal(byTask.has(b.task_id),false);
});
test('all 221 explicit task routes through actual HTTP adapter: fixture server, not live skill execution',async()=>{
 let active=null,posts=0,broken=false,ready=true,corrupt=false;
 const id='k-'+'b'.repeat(32);
 const server=createServer(async(req,res)=>{
  try{
   let body;
   if(req.url==='/v1/saglik')body={durum:ready?'hazir':'yalitim_yok',yalitim_gecti:ready};
   else {
    assert.equal(req.headers.authorization,'Bearer test-only');
    if(req.url==='/v1/isler')body={isler:[...byJob.values()].map(r=>({is:r.job,girdi_semasi:broken?{}:inputSchema(r),plan_sha256:r.plan_sha256}))};
    else if(req.url==='/v1/kosular'&&req.method==='POST'){
      const chunks=[];for await(const c of req)chunks.push(c);const q=JSON.parse(Buffer.concat(chunks));active=byJob.get(q.is);assert.ok(active);assert.deepEqual(q.girdiler,fixtures[active.task_id].input);posts++;
      body={kosu_id:id,is:active.job,durum:'tamamlandi'};res.statusCode=202;
    }else if(req.url==='/v1/kosular/'+id+'/sonuc'){
      const expected=fixtures[active.task_id].expected;
      body={kosu_id:id,ciktilar:Object.fromEntries(Object.entries(active.outputs).map(([k,v])=>{
       const b=v.encoding==='json'?Buffer.from(JSON.stringify(expected[k])+'\n'):Buffer.from(expected[k],'base64');
       return [k,{dosya:v.file_name,boyut:b.length,sha256:corrupt?'0'.repeat(64):hash(b),icerik_base64:b.toString('base64')}];
      }))};
    }else throw Error('unexpected endpoint');
   }
   res.setHeader('content-type','application/json');res.end(JSON.stringify(body));
  }catch(e){res.statusCode=500;res.end(JSON.stringify({hata:{kod:'TEST_FAILURE'}}))}
 });
 await new Promise(y=>server.listen(0,'127.0.0.1',y));
 try{
  const runner=new SkillpackHttpRunner({baseUrl:'http://127.0.0.1:'+server.address().port,token:'test-only'});
  for(const [tid,f] of Object.entries(fixtures)){
   const route=byTask.get(tid),r=await runFactoryTask({task_id:tid,inputs:f.input},runner);
   assert.equal(r.ok,true,tid+': '+JSON.stringify(r.error));assert.equal(r.job,route.job);assert.equal(r.plan_sha256,route.plan_sha256);
   for(const [k,v] of Object.entries(route.outputs))if(v.encoding==='json')assert.deepEqual(r.result[k],f.expected[k],tid);else assert.equal(r.result[k].content_base64,f.expected[k],tid);
  }
  assert.equal(posts,221);
  const tid='8.18',q={task_id:tid,inputs:fixtures[tid].input};
  for(const b of catalogInfo().blocked)assert.equal((await runFactoryTask({task_id:b.task_id,inputs:{}},runner)).error.code,'TASK_NOT_ACCEPTED');
  const denied=await runFactoryTask({...q,control:{selection:{checks:['H2']},facts:{}}},runner);assert.equal(denied.error.code,'CONTROL_BLOCKED');
  broken=true;assert.equal((await runFactoryTask(q,runner)).error.code,'CATALOG_MISMATCH');broken=false;
  ready=false;assert.equal((await runFactoryTask(q,runner)).error.code,'RUNNER_NOT_READY');ready=true;
  assert.equal(posts,221);
  corrupt=true;assert.equal((await runFactoryTask(q,runner)).ok,false);assert.equal(posts,222);
 }finally{await new Promise(y=>server.close(y))}
});
