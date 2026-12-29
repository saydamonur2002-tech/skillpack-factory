// Train approved automations, using only a reviewed local acceptance corpus.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {createInterface} from 'node:readline';
import {AntiJepaMemory} from './anti-jepa-memory.mjs';
import {acceptanceVerifier} from './anti-jepa-verifier.mjs';
import {SkillpackHttpRunner} from './runner-http.mjs';
try{
 const args=process.argv.slice(2),stream=args[0]==='--stream';if(stream)args.shift();
 if(args.length!==3||args[0]!=='--fixtures'||!/^[a-f0-9]{64}$/.test(args[2]))throw Error('Use --fixtures <reviewed corpus> <sha256>');
 const raw=readFileSync(args[1]);if(createHash('sha256').update(raw).digest('hex')!==args[2])throw Error('Corpus integrity mismatch');
 const fixtures=JSON.parse(raw),memory=new AntiJepaMemory({runner:new SkillpackHttpRunner({baseUrl:process.env.SKILLPACK_URL,token:process.env.SKILLPACK_TOKEN}),verifyOutput:acceptanceVerifier(fixtures)});
 async function handle(raw){try{
  const q=JSON.parse(raw);if(!q||Object.keys(q).length!==1||typeof q.workflow_id!=='string'||!Object.hasOwn(fixtures,q.workflow_id))throw Error('Unknown training goal');
  const r=await memory.train({workflow_id:q.workflow_id,examples:[fixtures[q.workflow_id].input]});console.log(JSON.stringify(r));return r.ok;
 }catch{console.log(JSON.stringify({ok:false,error:{code:'INVALID_REQUEST'}}));return false;}}
 if(stream){for await(const line of createInterface({input:process.stdin,crlfDelay:Infinity}))await handle(line);}
 else if(!await handle(readFileSync(0,'utf8')))process.exitCode=2;
}catch{console.log(JSON.stringify({ok:false,error:{code:'INVALID_CONFIGURATION'}}));process.exitCode=2;}
