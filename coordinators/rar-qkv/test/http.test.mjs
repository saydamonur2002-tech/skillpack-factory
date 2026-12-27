import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { createHash } from 'node:crypto';
import {byJob,inputSchema} from '../factory-catalog.mjs';
import { SkillpackHttpRunner } from '../runner-http.mjs';
const id='k-'+'a'.repeat(32);
function encoded(value,corrupt=false,name='text'){const b=Buffer.from(JSON.stringify(value)+'\n');return {dosya:name+'.json',boyut:b.length,sha256:corrupt?'broken':createHash('sha256').update(b).digest('hex'),icerik_base64:b.toString('base64')}}
test('production HTTP adapter: loopback API protocol and output integrity (simulated server)',async()=>{
 let corrupt=false;const server=createServer(async(req,res)=>{
  let x;
  try{
   if(req.url==='/v1/saglik')x={durum:'hazir',yalitim_gecti:true};
   else{
    assert.equal(req.headers.authorization,'Bearer test-only');
    if(req.url==='/v1/isler')x={isler:[{is:'sp03-8-18',girdi_semasi:inputSchema(byJob.get('sp03-8-18'))}]};
    else if(req.url==='/v1/kosular'&&req.method==='POST'){
     let b='';for await(const c of req)b+=c;
     const msg=JSON.parse(b);assert.equal(msg.is,'sp03-8-18');assert.deepEqual(msg.girdiler,{template:'{{slot}}',values:{slot:'abc'},missing:'error'});
     x={kosu_id:id,is:'sp03-8-18',durum:'kuyrukta'};res.statusCode=202;
    }else if(req.url===('/v1/kosular/'+id))x={kosu_id:id,is:'sp03-8-18',durum:'tamamlandi'};
    else if(req.url===('/v1/kosular/'+id+'/sonuc'))x={kosu_id:id,ciktilar:{text:encoded('abc',corrupt),missing:encoded([],false,'missing')}};
    else{res.statusCode=404;x={hata:{kod:'NOT_FOUND'}};}
   }
   res.setHeader('content-type','application/json');res.end(JSON.stringify(x));
  }catch(e){res.statusCode=500;res.end(JSON.stringify({hata:{kod:'TEST_ERROR'}}))}
 });
 await new Promise(resolve=>server.listen(0,'127.0.0.1',resolve));
 try{
  const r=new SkillpackHttpRunner({baseUrl:'http://127.0.0.1:'+server.address().port,token:'test-only',timeoutMs:4000});const input={template:'{{slot}}',values:{slot:'abc'},missing:'error'};
  assert.deepEqual(await r.run('sp03-8-18',input),{text:'abc',missing:[]});
  corrupt=true;await assert.rejects(r.run('sp03-8-18',input),/hash mismatch/);
  assert.throws(()=>new SkillpackHttpRunner({baseUrl:'http://example.com',token:'test-only'}),/loopback/);
 }finally{await new Promise(resolve=>server.close(resolve));}
});
