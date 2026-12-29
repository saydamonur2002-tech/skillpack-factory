// Synthetic, independently specified micro examples. No external data or target output read.
// Every task has 32 unique inputs; the last eight are held out from training.
const pad=(n,w=2)=>String(n).padStart(w,'0');
const hm=n=>pad(Math.floor(n/60))+':'+pad(n%60);
const timestamp=n=>pad(Math.floor(n/3600000))+':'+pad(Math.floor(n/60000)%60)+':'+pad(Math.floor(n/1000)%60)+','+pad(n%1000,3);
const ascii=(a,b)=>a<b?-1:a>b?1:0;
const delimiters=[',',';','\t'];
const years=['tr','en'];
// Expected CSV input data is constructed from known rows; this is not a target parser.
const encode=(v,d)=>v.includes(d)||/["\r\n]/.test(v)||/^[ \t]|[ \t]$/.test(v)?'"'+v.replaceAll('"','""')+'"':v;
const generators={
 '2.10':i=>{
  const files=[{directory:'b'+(i%4),bytes:i*13},{directory:'a'+i,bytes:i+1},{directory:'b'+(i%4),bytes:7+i%3}];
  return {input:{files},expected:{directories:[{directory:'a'+i,bytes:i+1},{directory:'b'+(i%4),bytes:i*13+7+i%3}]}};
 },
 '3.8':i=>{
  const a={path:'a/item-'+i,bytes:i,sha256:i.toString(16).padStart(64,'0')},z={path:'z/item-'+i,bytes:3*i+1,sha256:(i+32).toString(16).padStart(64,'0')};
  return {input:{files:[z,a]},expected:{files:[a,z],total_bytes:4*i+1}};
 },
 '3.11':i=>{
  const field='record_'+i,value=i%3===0?"O'Brien "+i:i%3===1?'Türkçe '+i:'v-'+i;
  return {input:{field,value},expected:{sql:'SELECT * FROM records WHERE '+field+' = ?',parameters:[value]}};
 },
 '6.10':i=>{
  const columns=1+i%4,rows=1+(i>>2)%4,gap=i%3,width=25+i,height=20+i*2;
  const w=Math.floor((width-(columns-1)*gap)/columns),h=Math.floor((height-(rows-1)*gap)/rows);
  const cells=Array.from({length:columns*rows},(_,j)=>({x:j%columns*(w+gap),y:Math.floor(j/columns)*(h+gap),width:w,height:h}));
  return {input:{width,height,columns,rows,gap},expected:{cells}};
 },
 '7.14':i=>{
  const start=1000+i*137,offset_ms=(i%2?1:-1)*(100+i*11),cues=[{index:1,start_ms:start,end_ms:start+850,text:'Sentetik '+i},{index:2,start_ms:start+900,end_ms:start+1777,text:'İkinci\nSatır '+i}];
  const text=cues.map(c=>c.index+'\n'+timestamp(c.start_ms+offset_ms)+' --> '+timestamp(c.end_ms+offset_ms)+'\n'+c.text+'\n\n').join('');
  return {input:{cues,offset_ms},expected:{text}};
 },
 '8.17':i=>{
  const [a,b,c,d]=['a','b','c','d'].map(s=>s+pad(i));
  const patterns=[{edges:[[a,d],[b,c]],order:[a,b,c,d]},{edges:[[d,a],[b,c]],order:[b,c,d,a]},{edges:[[c,a],[a,b]],order:[c,a,b,d]},{edges:[[d,b],[b,a],[c,a]],order:[c,d,b,a]}];
  const p=patterns[i%4];return {input:{nodes:[d,b,a,c],edges:p.edges},expected:{order:p.order}};
 },
 '8.18':i=>{
  const prefix='İş-'+i+' ',template=prefix+'{{n}} / {{x}}',n='N'+i;
  if(i%3===0)return {input:{template,values:{n,x:'X'+i},missing:'error'},expected:{text:prefix+n+' / X'+i,missing:[]}};
  if(i%3===1)return {input:{template,values:{n},missing:'keep'},expected:{text:prefix+n+' / {{x}}',missing:['x']}};
  return {input:{template,values:{n},missing:'empty'},expected:{text:prefix+n+' / ',missing:['x']}};
 },
 '9.1':i=>{
  const delimiter=delimiters[i%3],columns=['code','value'],rows=[['X'+i,i%2?'a'+delimiter+'b':'ç'+i],['Y'+i,i%4===0?'x"y':'']];
  const line=i%2?'\r\n':'\n',csv_text=(i%5===0?'\uFEFF':'')+[columns,...rows].map(r=>r.map(c=>encode(c,delimiter)).join(delimiter)).join(line)+(i%2?line:'');
  return {input:{csv_text,delimiter},expected:{table:{columns,rows}}};
 },
 '9.14':i=>{
  const delimiter=delimiters[i%3],line_ending=i%2?'crlf':'lf',end=line_ending==='lf'?'\n':'\r\n',columns=['id','note'],rows=[['R'+i,i%2?'note'+delimiter+'value':'note '+i],['S'+i,i%4===0?'a"b':'']];
  return {input:{delimiter,line_ending,table:{columns,rows}},expected:{csv_text:[columns,...rows].map(r=>r.map(c=>encode(c,delimiter)).join(delimiter)+end).join('')}};
 },
 '9.4':i=>{
  const minimum=i,maximum=i+7,instance=i%2===0?i+4:i+8;
  return {input:{instance,schema:{type:'integer',minimum,maximum}},expected:{valid:i%2===0}};
 },
 '10.5':i=>{
  const d=new Date(Date.UTC(2024,1,20+i*9)),date=d.toISOString().slice(0,10),language=years[i%2],style=i%4<2?'long':'short';
  let text;
  if(style==='long')text=new Intl.DateTimeFormat(language==='tr'?'tr-TR':'en-US',{timeZone:'UTC',day:'numeric',month:'long',year:'numeric',weekday:'long'}).format(d);
  else text=language==='tr'?pad(d.getUTCDate())+'.'+pad(d.getUTCMonth()+1)+'.'+d.getUTCFullYear():(d.getUTCMonth()+1)+'/'+d.getUTCDate()+'/'+d.getUTCFullYear();
  return {input:{date,language,style},expected:{text}};
 },
 '10.12':i=>{
  const start=480,end=700+i,busy=[[560+i,585+i],[500,540+i],[525,550+i],[680+i,720+i]],min_minutes=10+i%20;
  // Minute-by-minute occupancy is independent of the target interval-union algorithm.
  const free=[];for(let t=start;t<end;t++)if(!busy.some(([s,e])=>s<=t&&t<e))free.push(t);
  const slots=[];for(let j=0;j<free.length;){let k=j+1;while(k<free.length&&free[k]===free[k-1]+1)k++;if(k-j>=min_minutes)slots.push({start:hm(free[j]),end:hm(free[k-1]+1),minutes:k-j});j=k;}
  return {input:{day_start:hm(start),day_end:hm(end),busy:busy.map(([s,e])=>({start:hm(s),end:hm(e)})),min_minutes},expected:{slots}};
 },
 '11.6':i=>{
  const lines=[{quantity:i,unit_cents:13},{quantity:2,unit_cents:100+i},{quantity:0,unit_cents:999}];
  return {input:{lines},expected:{total_cents:15*i+200}};
 },
 '16.1':i=>{
  const zoom=6+i%2,x=i,y=(i*7+11)%64;
  const xx=x.toString(2).padStart(zoom,'0'),yy=y.toString(2).padStart(zoom,'0');
  const quadkey=[...xx].map((bit,j)=>String(Number(bit)+2*Number(yy[j]))).join('');
  return {input:{x,y,zoom},expected:{quadkey}};
 },
 '17.2':i=>{
  const command='SIM_'+i,allowed=i%2===0?['SIM_A',command]:['SIM_A','SIM_B'];
  return {input:{allowed,command},expected:{allowed:i%2===0}};
 },
 '17.4':i=>{
  const intervals=[{seconds:i+1,watts:2},{seconds:3,watts:i+7},{seconds:0,watts:999}];
  return {input:{intervals},expected:{watt_seconds:5*i+23}};
 }
};
export function corpus(){
 const out=Object.fromEntries(Object.entries(generators).sort(([a],[b])=>ascii(a,b)).map(([id,gen])=>[id,Array.from({length:32},(_,i)=>gen(i))]));
 for(const cases of Object.values(out))if(new Set(cases.map(c=>JSON.stringify(c.input))).size!==cases.length)throw Error('Duplicate input in corpus');
 return out;
}
