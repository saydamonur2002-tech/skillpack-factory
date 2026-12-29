import { runCoordinator,catalogSummary,extensionSummary } from './coordinator.mjs';
import { evaluateControl,runControlled } from './adaptive-control.mjs';
import { isAutomationRequest,loadWorkflowMemory,runAutomationRequest } from './workflow-entry.mjs';
import { catalogInfo,taskInfo } from './factory-catalog.mjs';
import { SkillpackHttpRunner } from './runner-http.mjs';
try{
 if(process.argv.includes('--factory-catalog')){console.log(JSON.stringify(catalogInfo(),null,2));}
 else if(process.argv.includes('--task-info')){const route=taskInfo(process.argv[process.argv.indexOf('--task-info')+1]);if(!route)throw Error('Task not accepted');console.log(JSON.stringify(route,null,2));}
 else if(process.argv.includes('--catalog')){console.log(JSON.stringify({...catalogSummary(),...extensionSummary()},null,2));}
 else{
  const chunks=[];let n=0;
  for await(const c of process.stdin){n+=c.length;if(n>524288)throw Error('Input size limit');chunks.push(c)}
  const q=JSON.parse(Buffer.concat(chunks).toString('utf8'));
  if(process.argv.includes('--policy')){const d=evaluateControl(q);console.log(JSON.stringify(d,null,2));if(!d.action)process.exitCode=2;}else{const runner=new SkillpackHttpRunner({baseUrl:process.env.SKILLPACK_URL,token:process.env.SKILLPACK_TOKEN});
  const r=isAutomationRequest(q,process.argv.slice(2))?await runAutomationRequest(q,runner,{workflows:loadWorkflowMemory(process.argv.slice(2))}):Object.hasOwn(q,'control')?await runControlled(q,runner):await runCoordinator(q,runner);
  console.log(JSON.stringify(r,null,2));if(!r.ok)process.exitCode=2;}
 }
}catch(e){console.log(JSON.stringify({ok:false,error:{code:'CLI_ERROR',message:e.message}}));process.exitCode=2}
