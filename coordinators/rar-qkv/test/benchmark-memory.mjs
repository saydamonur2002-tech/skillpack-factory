// Measures equivalent existing application jobs; local test-only CLI bridge, not a production deployment.
import {readFileSync,writeFileSync} from 'node:fs';import {performance} from 'node:perf_hooks';import {isDeepStrictEqual} from 'node:util';
import {byTask,byJob,catalogInfo} from '../factory-catalog.mjs';import {runFactoryTask} from '../factory-task.mjs';import {MemoryAutomation} from '../memory-task.mjs';import {LocalFixtureRunner} from './memory-local.mjs';
const fixtures=JSON.parse(readFileSync(new URL('../../../chain/fabrika/otomasyon/kabul.json',import.meta.url)));
const expected=(tid,result)=>{const route=byTask.get(tid), f=fixtures[tid];return result&&Object.keys(result).length===Object.keys(route.outputs).length&&Object.entries(route.outputs).every(([k,s])=>isDeepStrictEqual(s.encoding==='base64'?result[k]?.content_base64:result[k],f.expected[k]));};
const selected=[...byTask.keys()];const limit=Number(process.env.SKILLPACK_TEST_LIMIT??selected.length);const ids=selected.slice(0,limit);
const parallel=Number(process.env.SKILLPACK_TEST_CONCURRENCY??4);
async function batch(mode){const runner=new LocalFixtureRunner(),m=new MemoryAutomation({runner}),u=process.cpuUsage(),t=performance.now();let rows=[];
 for(let i=0;i<ids.length;i+=parallel){rows.push(...await Promise.all(ids.slice(i,i+parallel).map(async tid=>{const start=performance.now();const x=mode==='memory'?await m.run({workflow_id:tid,inputs:fixtures[tid].input}):await runFactoryTask({task_id:tid,inputs:fixtures[tid].input},runner);const result=mode==='memory'?x.results?.job:x.result;return {tid,ok:x.ok&&expected(tid,result),error:x.ok?null:x.error?.message,wall_ms:performance.now()-start};})));if((i/parallel)%10===0)console.error(mode,rows.length,'/',ids.length,'ok',rows.filter(r=>r.ok).length);}
 const end=process.cpuUsage(u);const wall=performance.now()-t;
 return {mode,count:rows.length,correct:rows.filter(r=>r.ok).length,wall_ms:wall,parent_cpu_ms:(end.user+end.system)/1000,child_cpu_ms:runner.cpuSeconds*1000,total_cpu_ms:(end.user+end.system)/1000+runner.cpuSeconds*1000,parent_peak_rss_kib:process.resourceUsage().maxRSS,peak_single_child_rss_kib:runner.peakChildRssKiB,runner_calls:runner.calls,package_calls:runner.packageCalls,max_local_workers:runner.maxActive,failed:rows.filter(r=>!r.ok)};
}
const mode=process.argv[2]??'memory';const r=await batch(mode);console.log(JSON.stringify(r,null,2));if(process.argv[3])writeFileSync(process.argv[3],JSON.stringify(r,null,2));
