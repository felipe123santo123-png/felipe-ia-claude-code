// node render.js <tl.json> <saida> prova|full <parte> <partes>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,tlf,out,mode,part=0,parts=1]=process.argv;fs.mkdirSync(out,{recursive:true});
const TL=JSON.parse(fs.readFileSync(tlf)),M=JSON.parse(fs.readFileSync(__dirname+'/m.json'));
const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERRO',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(([a,m])=>init(a,m),[TL,M]);
const shot=(t,f)=>p.evaluate(t=>{seek(t);return new Promise(r=>requestAnimationFrame(r))},t).then(()=>p.screenshot({path:path.join(out,f),type:'jpeg',quality:93}));
if(mode=='prova'){await shot(-1,'p00.jpg');for(let i=0;i<10;i++){const [a,c]=TL[i];await shot(a+(c-a)*(i==7?.8:.62),`p${String(i+1).padStart(2,'0')}.jpg`)}}
else{const N=45*30;for(let f=0;f<N;f++)if(f%parts==part)await shot(f/30+1e-4,String(f).padStart(5,'0')+'.jpg')}
await b.close()})()
