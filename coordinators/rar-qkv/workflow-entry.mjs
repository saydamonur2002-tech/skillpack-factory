// The only new entry grammar is a closed JSON contract: explicit workflow or task ID + inputs.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { MemoryAutomation } from './memory-task.mjs';
export function loadWorkflowMemory(args=[]){
 const i=args.indexOf('--memory');
 if(i===-1)return [];
 const [path,digest]=args.slice(i+1,i+3);
 if(!path||!/^[a-f0-9]{64}$/.test(digest??''))throw Error('--memory requires a reviewed JSON file and its SHA-256');
 const raw=readFileSync(path);
 if(createHash('sha256').update(raw).digest('hex')!==digest)throw Error('Workflow memory integrity mismatch');
 const workflows=JSON.parse(raw);
 if(!Array.isArray(workflows))throw Error('Memory file must be an array');
 return workflows;
}
export function isAutomationRequest(q,args=[]){
 return args.includes('--factory-task')||args.includes('--workflow')||
  (q!==null&&typeof q==='object'&&(Object.hasOwn(q,'task_id')||Object.hasOwn(q,'workflow_id')));
}
export async function runAutomationRequest(q,runner,{workflows=[]}={}){
 const memory=new MemoryAutomation({runner,workflows});
 if(q!==null&&typeof q==='object'&&Object.hasOwn(q,'task_id'))return memory.runTask(q);
 return memory.runVector(q);
}
