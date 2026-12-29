import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const script=fileURLToPath(new URL('./memory-local.py',import.meta.url));
export class LocalFixtureRunner{
 calls=0;packageCalls=0;cpuSeconds=0;peakChildRssKiB=0;maxActive=0;active=0;
 async run(job,inputs,signal){
  this.calls++;this.active++;this.maxActive=Math.max(this.maxActive,this.active);
  try{return await new Promise((resolve,reject)=>{
   const p=spawn(process.env.PYTHON??'python3',[script],{stdio:['pipe','pipe','pipe'],signal});let out='',err='';p.stdout.on('data',d=>out+=d);p.stderr.on('data',d=>err+=d);p.on('error',reject);
   p.stdin.on('error',reject);p.stdin.end(JSON.stringify({job,inputs}));p.on('close',()=>{try{const x=JSON.parse(out);this.cpuSeconds+=x.cpu_seconds??0;this.packageCalls+=x.calls??0;this.peakChildRssKiB=Math.max(this.peakChildRssKiB,x.peak_child_rss_kib??0);if(!x.ok)reject(Error(x.error));else resolve(x.result);}catch(e){reject(Error('Test bridge: '+err.slice(0,300)+' '+e.message));}});
  });}finally{this.active--;}
 }
}
