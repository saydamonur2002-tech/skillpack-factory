// Test-only demonstration, uses original archived CLIs without sandbox.
// For production use npm start and the isolated SkillPack HTTP server.
import { readdirSync,readFileSync } from 'node:fs';
import { runCoordinator } from './coordinator.mjs';
import { TestRunner } from './test/runner.mjs';
const dir=new URL('./examples/',import.meta.url);
const r=new TestRunner();
for(const f of readdirSync(dir).filter(s=>/^0[1-5]-.*\.json$/.test(s)).sort()){
 const output=await runCoordinator(JSON.parse(readFileSync(new URL(f,dir),'utf8')),r);
 console.log(JSON.stringify({example:f,...output},null,2));if(!output.ok)process.exitCode=2
}
