import { createHash } from 'node:crypto';
import { setTimeout as delay } from 'node:timers/promises';
import {byJob,inputSchema} from './factory-catalog.mjs';
const canonical=x=>x===null||typeof x!=='object'?JSON.stringify(x):Array.isArray(x)?'['+x.map(canonical).join(',')+']':'{'+Object.keys(x).sort().map(k=>JSON.stringify(k)+':'+canonical(x[k])).join(',')+'}';
const fail=(code,msg)=>Object.assign(Error(msg),{code});

export class SkillpackHttpRunner {
 constructor({baseUrl='http://127.0.0.1:8765',token,timeoutMs=180000}={}){
  const u=new URL(baseUrl);if(u.protocol!=='http:'||!['127.0.0.1','[::1]'].includes(u.hostname)||u.username||u.password||u.pathname!=='/'||u.search||u.hash)throw Error('Only the existing loopback SkillPack HTTP runner is permitted');
  if(typeof token!=='string'||!token)throw Error('SKILLPACK_TOKEN required');
  this.base=u.origin;this.token=token;this.timeoutMs=timeoutMs;
 }
 async call(path,{method='GET',body,signal,auth=true}={}){
  const res=await fetch(this.base+path,{method,redirect:'error',headers:{...(auth?{Authorization:'Bearer '+this.token}:{}),...(body?{'Content-Type':'application/json'}:{})},...(body?{body:JSON.stringify(body)}:{}),signal});
  let x=await res.json();
  if(!res.ok)throw Object.assign(Error('SkillPack API: '+(x?.hata?.kod??res.status)),{code:'RUNNER_API_ERROR'});
  return x;
 }
 async run(job,inputs,outerSignal){
  const route=byJob.get(job);if(!route)throw fail('TASK_NOT_ACCEPTED','Unapproved plan');
  const signal=outerSignal?AbortSignal.any([outerSignal,AbortSignal.timeout(this.timeoutMs)]):AbortSignal.timeout(this.timeoutMs);
  let runId;
  try {
   const health=await this.call('/v1/saglik',{signal,auth:false});if(!health.yalitim_gecti||health.durum!=='hazir')throw Object.assign(Error('Runner isolation not ready'),{code:'RUNNER_NOT_READY'});
   const visible=await this.call('/v1/isler',{signal});
   const selected=visible.isler?.filter(x=>x.is===job);
   if(selected?.length!==1||canonical(selected[0].girdi_semasi)!==canonical(inputSchema(route)))throw fail('CATALOG_MISMATCH','Runner job/schema does not match accepted catalog');
   if(selected[0].plan_sha256!==undefined&&selected[0].plan_sha256!==route.plan_sha256)throw fail('CATALOG_MISMATCH','Runner plan digest does not match accepted catalog');
   const start=await this.call('/v1/kosular',{method:'POST',body:{is:job,girdiler:inputs},signal});runId=start.kosu_id;if(!/^k-[a-f0-9]{32}$/.test(runId))throw Error('Invalid run id');
   if(start.is!==job)throw Error('Unexpected run job');let state=start;
   while(['kuyrukta','calisiyor'].includes(state.durum)){await delay(100,undefined,{signal});state=await this.call('/v1/kosular/'+runId,{signal});}
   if(state.kosu_id!==runId||state.is!==job)throw Error('Unexpected run identity');
   if(state.durum!=='tamamlandi')throw Object.assign(Error('SkillPack run '+state.durum),{code:'RUNNER_JOB_FAILED'});
   const result=await this.call('/v1/kosular/'+runId+'/sonuc',{signal});if(result.kosu_id!==runId)throw Error('Unexpected result id');
   if(!result.ciktilar||canonical(Object.keys(result.ciktilar).sort())!==canonical(Object.keys(route.outputs).sort()))throw Error('Output coverage mismatch');
   const out={};for(const [name,spec] of Object.entries(route.outputs)){
    const x=result.ciktilar?.[name];if(!x||typeof x.icerik_base64!=='string'||x.dosya!==spec.file_name)throw Error('Missing plan output '+name);
    const b=Buffer.from(x.icerik_base64,'base64');if(b.toString('base64')!==x.icerik_base64||b.length!==x.boyut||createHash('sha256').update(b).digest('hex')!==x.sha256)throw Error('Result hash mismatch');
    out[name]=spec.encoding==='json'?JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(b)):{encoding:'base64',file_name:spec.file_name,content_base64:x.icerik_base64,sha256:x.sha256,bytes:b.length};
   }
   return out;
  }catch(e){
   if(runId&&signal.aborted){try{await this.call('/v1/kosular/'+runId+'/iptal',{method:'POST',signal:AbortSignal.timeout(3000)})}catch{}}
   throw e;
  }
 }
}
