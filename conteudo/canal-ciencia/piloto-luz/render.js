// node render.js <tl.json> <saida> prova|full  -> quadros jpg (4 paginas em paralelo)
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const[,,tl,out,mode]=process.argv;fs.mkdirSync(out,{recursive:true});const TL=JSON.parse(fs.readFileSync(tl));
const ts=mode=='prova'?[[.9,'a'],...TL.c.slice(1).map(([a,b],i)=>[a+(b-a)*(i==0?.7:.8),'b'+i]),[TL.D-.3,'z']]:Array.from({length:Math.floor(TL.D*30)},(_,f)=>[f/30,String(f).padStart(5,'0')]);
await Promise.all([0,1,2,3].map(async w=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage();p.on('pageerror',e=>console.log('ERRO',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(t=>init(t),TL);
for(let i=w;i<ts.length;i+=4){const d=await p.evaluate(t=>{seek(t);return document.getElementById('c').toDataURL('image/jpeg',.94)},ts[i][0]);fs.writeFileSync(`${out}/${ts[i][1]}.jpg`,Buffer.from(d.split(',')[1],'base64'))}await b.close()}))})()
