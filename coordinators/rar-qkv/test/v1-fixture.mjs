export function isV1(job,inputs){
 return job==='sp03-5-15'&&Array.isArray(inputs.facts)&&inputs.facts.length===1&&inputs.facts[0]==='workflow-goal'&&Array.isArray(inputs.rules)&&inputs.rules.every(r=>r.if.length===1&&r.if[0]==='workflow-goal'&&r.then.startsWith('part:'));
}
export function v1Result(inputs){
 return {facts:[...inputs.facts,...inputs.rules.map(r=>r.then)],derived:inputs.rules.map((r,i)=>({fact:r.then,rule:i}))};
}
