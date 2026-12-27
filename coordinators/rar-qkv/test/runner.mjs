import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const SCRIPT=fileURLToPath(new URL('./run_plan.py',import.meta.url));
export class TestRunner {
 calls=[];
 async run(job,inputs,signal){
  this.calls.push(job);
  return new Promise((yes,no)=>{
   const p=spawn(process.env.PYTHON??'python3',[SCRIPT],{stdio:['pipe','pipe','pipe'],signal});
   let out='',err='';p.stdout.setEncoding('utf8');p.stderr.setEncoding('utf8');p.stdout.on('data',c=>out+=c);p.stderr.on('data',c=>err+=c);p.on('error',no);
   p.on('close',code=>{if(code!==0)no(Error('Test bridge: '+err.slice(0,800)));else try{yes(JSON.parse(out))}catch(e){no(e)}});
   p.stdin.on('error',no);p.stdin.end(JSON.stringify({job,inputs}));
  });
 }
}
