// Existing independent acceptance vectors. Never derive the oracle from the target output.
import {isDeepStrictEqual as equal} from 'node:util';
import {byTask} from './factory-catalog.mjs';
export function acceptanceVerifier(fixtures={}){
 return ({workflow_id,inputs,vector})=>{
  const route=byTask.get(workflow_id),f=Object.hasOwn(fixtures,workflow_id)?fixtures[workflow_id]:null;
  if(!route||!f||!equal(inputs,f.input))return null;
  if(!Array.isArray(vector)||vector.length!==1||vector[0].part!=='job')return false;
  const out=vector[0].output;
  return !!out&&Object.keys(out).length===Object.keys(route.outputs).length&&Object.entries(route.outputs).every(([k,s])=>equal(s.encoding==='base64'?out[k]?.content_base64:out[k],f.expected[k]));
 };
}
