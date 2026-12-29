// node render.js <saida> prova | node render.js <saida> full <parte> <partes>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
(async()=>{const [,,out,mode,part=0,parts=1]=process.argv;fs.mkdirSync(out,{recursive:true});const TL=JSON.parse(fs.readFileSync(__dirname+'/tl.json'));
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});
p.on('pageerror',e=>console.log('ERRO',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(async a=>{init(a);await document.fonts.ready},TL);
const shot=async(t,f)=>{await p.evaluate(t=>{seek(t);return new Promise(r=>requestAnimationFrame(r))},t);await p.screenshot({path:path.join(out,f),type:'jpeg',quality:93})};
if(mode=='prova'){let i=0;for(const c of TL)for(const q of [.3,.88])await shot(c.a+(c.b-c.a)*q,String(i++).padStart(3,'0')+'.jpg')}
else{const N=Math.ceil(TL.at(-1).b*30),k=Math.ceil(N/parts);for(let f=part*k;f<Math.min(N,(+part+1)*k);f++)if(!fs.existsSync(path.join(out,String(f).padStart(5,'0')+'.jpg')))await shot(f/30+1e-4,String(f).padStart(5,'0')+'.jpg')}
await b.close()})()
