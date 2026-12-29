// Read-only explicit task memory; the existing loopback runner keeps its normal security gates.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { createInterface } from 'node:readline';
import { MemoryAutomation } from './memory-task.mjs';
import { SkillpackHttpRunner } from './runner-http.mjs';
const args=process.argv.slice(2),stream=args[0]==='--stream';if(stream)args.shift();const vector=args[0]==='--vector';if(vector)args.shift();let workflows=[];
if(args.length){if(args.length!==3||args[0]!=='--memory'||!/^[a-f0-9]{64}$/.test(args[2]))throw Error('Usage: memory-cli.mjs [--stream] [--vector] [--memory local-workflows.json sha256]');const raw=readFileSync(args[1]);if(createHash('sha256').update(raw).digest('hex')!==args[2])throw Error('Workflow memory integrity mismatch');workflows=JSON.parse(raw);if(!Array.isArray(workflows))throw Error('Memory file must be an array');}
const runner=new SkillpackHttpRunner({baseUrl:process.env.SKILLPACK_URL,token:process.env.SKILLPACK_TOKEN});
const memory=new MemoryAutomation({runner,workflows});
async function handle(raw){try{const request=JSON.parse(raw),result=await (vector?memory.runVector(request):memory.run(request));console.log(JSON.stringify(result));return result.ok;}catch(e){console.log(JSON.stringify({ok:false,error:{code:'INVALID_REQUEST',message:String(e.message)}}));return false;}}
if(stream){for await(const line of createInterface({input:process.stdin,crlfDelay:Infinity}))await handle(line);}else if(!await handle(readFileSync(0,'utf8')))process.exitCode=2;
