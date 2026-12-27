import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {dirname,resolve,relative} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
const root=dirname(fileURLToPath(import.meta.url));
const data=resolve(root,'data'), pack=resolve(root,'data-pack');
const hash=b=>createHash('sha256').update(b).digest('hex');
const manifest=JSON.parse(readFileSync(resolve(pack,'manifest.json'),'utf8'));
const integrity=JSON.parse(readFileSync(resolve(data,'INTEGRITY.json'),'utf8')).files;
if(manifest.format!=='rar-data-pack/1'||!Number.isInteger(manifest.parts)||manifest.parts<1||manifest.parts>100)throw Error('Invalid data pack');
const blob=Buffer.concat(Array.from({length:manifest.parts},(_,i)=>readFileSync(resolve(pack,`part-${String(i).padStart(3,'0')}.bin`))));
if(hash(blob)!==manifest.sha256)throw Error('Data pack mismatch');
const entries=Object.entries(JSON.parse(gunzipSync(blob,{maxOutputLength:64*1024*1024}).toString('utf8')));
if(entries.length!==manifest.files)throw Error('Data pack coverage mismatch');
const checked=entries.map(([name,value])=>{
 if(!Object.hasOwn(integrity,name)||!/^([a-zA-Z0-9_.-]+\/)*[a-zA-Z0-9_.-]+$/.test(name)||name.split('/').some(x=>x==='.'||x==='..'))throw Error('Invalid data path');
 const p=resolve(data,name);if(relative(data,p).startsWith('..'))throw Error('Path outside data');
 const b=Buffer.from(value,'base64');if(hash(b)!==integrity[name])throw Error('Data file mismatch: '+name);return [p,b];
});
for(const [p,b] of checked){mkdirSync(dirname(p),{recursive:true});writeFileSync(p,b)}
for(const [p,sha] of Object.entries(integrity)){if(hash(readFileSync(resolve(data,p)))!==sha)throw Error('Data integrity mismatch: '+p)}
console.log('Verified '+Object.keys(integrity).length+' static data files');
