// Read only the verified, 221-job production acceptance snapshot. No dynamic skill/plan selection.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=p=>readFileSync(new URL('./data/'+p,import.meta.url));
const integrity=JSON.parse(read('INTEGRITY.json')).files;
const raw=read('factory-routes.json');
if(createHash('sha256').update(raw).digest('hex')!==integrity['factory-routes.json'])throw Error('Factory catalog SHA-256 mismatch');
const catalog=JSON.parse(raw);
if(catalog.format!=='rar-factory-routes/1'||Object.keys(catalog.routes).length!==221||catalog.blocked.length!==20)throw Error('Factory catalog coverage mismatch');
export const byTask=new Map(Object.entries(catalog.routes));
export const byJob=new Map([...byTask.values()].map(r=>[r.job,r]));
if(byJob.size!==221)throw Error('Duplicate job identifier');
export function taskInfo(id){return byTask.get(id)??null}
export function catalogInfo(){return {source_commit:catalog.source_commit,build_commit:catalog.build_commit,counts:catalog.counts,accepted:[...byTask.values()].map(({task_id,job,category,coordinator,steps})=>({task_id,job,category,coordinator,steps})),blocked:catalog.blocked}}
export function inputSchema(route){return {$schema:'https://json-schema.org/draft/2020-12/schema',type:'object',additionalProperties:false,required:Object.keys(route.inputs).sort(),properties:route.inputs}}
