# python3 montar.py -> narracao.wav, tl.json e index.html (base do video 1 + cenas.js)
import subprocess,json,numpy as np,soundfile as sf
subprocess.run('ffmpeg -loglevel error -y -i narracao-muse.mp3 -ac 1 -ar 24000 -af highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,atempo=1.12 /tmp/muse3.wav'.split(),check=True)
a,sr=sf.read('/tmp/muse3.wav')
S=[("h1",[("Esse exército perdeu uma guerra pra um bando de galinha gigante.",.04,3.91,.1)]),("h2",[("E eles tinham metralhadora!",4.44,5.76,.18)]),
("inv",[("Austrália, 1932.",6.26,8.03,.1),("Uns 20 mil emus invadem as fazendas e acabam com o trigo.",8.33,12.22,.18)]),
("gov",[("O governo manda o exército: duas metralhadoras e dez mil balas.",12.71,16.97,.18)]),
("facil",[("Era pra ser fácil.",17.57,18.4,.15),("Só que os emus se espalham e correm demais.",18.87,21.48,.2)]),
("emb",[("Aí eles armam uma emboscada.",22.07,23.68,.12),("Os emus chegam pertinho...",24,25.36,.35),("E a metralhadora trava!",25.78,27.11,.3)]),
("cam",[("Plano B:",27.75,28.22,.15),("metralhadora em cima do caminhão.",28.62,30.1,.12),("Balança tanto que ninguém acerta nada.",30.5,33.21,.2)]),
("res",[("Resultado?",33.78,34.32,.25),("Quase dez mil balas gastas.",34.8,36.85,.15),("Dez balas pra cada emu, nas contas do próprio major.",37.2,40.42,.25)]),
("fim",[("O exército foi embora.",41.09,42.26,.25),("Os emus ficaram.",42.58,43.56,.4)]),
("cta",[("Agora me diz:",44.11,44.71,.15),("quem você mandava pra essa guerra?",45.19,46.85,.9)])]
Q={'1932.':18};out=[];t=0;tl=[]
for n,fs in S:
    c={"n":n,"a":round(t,3),"f":[]}
    for leg,x,y,p in fs:
        x,y,p=x/1.12,y/1.12,p*.8
        s=a[int(max(0,x-.08)*sr):int((y+.09)*sr)].copy();h=int(.008*sr);s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h)
        ws=leg.split();q=[Q.get(w,len(w)+2) for w in ws];z=t;W=[]
        for w,v in zip(ws,q):W.append([round(z,3),w]);z+=len(s)/sr*v/sum(q)
        out+=[s,np.zeros(int(p*sr))];c["f"].append({"a":round(t,3),"b":round(t+len(s)/sr,3),"w":W});t+=(len(s)+int(p*sr))/sr
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False);print('total',round(t,1))
s=open('../video-1-fonte/index.html').read();i=s.index('const F={');j=s.index('function legenda')
s=s[:i]+open('cenas.js').read()+s[j:]
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("const ca=o.velho?","const ca=o.cap?P('M-72 -52Q-70 -140 0 -136Q70 -140 72 -52Z',VD,10,ln)+P('M-112 -50Q0 -84 112 -50','none',18,'#5E5C32'):o.velho?")
r("if(!f||(c.n=='h1'&&f==c.f[1])||(c.n=='bem'&&f==c.f[1])||(c.n=='cta'&&f==c.f[1]))return'';","if(!f)return'';")
r("c.f.map(f=>f.a-c.a));const z=TL.indexOf(c)?1+.06*(1-eo(pr(u,0,.2))):1;","c.f.map(f=>f.a-c.a),k=>c.f.flatMap(f=>f.w).find(x=>x[1].startsWith(k))[0]-c.a);const fa=(c.f.findLast(f=>t>=f.a-.05)||c.f[0]).a-.05,z=t>.3?1+.07*(1-eo(pr(t,fa,.2))):1;")
open('index.html','w').write(s)
