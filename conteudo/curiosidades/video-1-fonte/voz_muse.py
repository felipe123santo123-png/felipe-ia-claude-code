# python3 voz_muse.py -> encurta as pausas da narracao do Muse e gera narracao.wav + tl.json
import subprocess,json,numpy as np,soundfile as sf
subprocess.run('ffmpeg -loglevel error -y -i narracao-muse.mp3 -ac 1 -ar 24000 -af highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120 /tmp/muse2.wav'.split(),check=True)
a,sr=sf.read('/tmp/muse2.wav')
e=np.convolve(a**2,np.ones(1200)/1200,'same');x0,x1=int(37.2*sr),int(38.1*sr);CUT=round((x0+int(np.argmin(e[x0:x1])))/sr,2);print('corte',CUT)
# frase: [(legenda, inicio, fim)...], pausa depois
S=[("h1",[([("Esse garoto ficou 11 dias sem dormir.",.04,2.83)],.1),([("De propósito.",3.23,4.29)],.2)]),
("h2",[([("E o pior só apareceu mais de 40 anos depois.",4.9,8.02)],.25)]),
("feira",[([("Randy tinha 17 anos e precisava de um projeto pra feira de ciências.",8.61,12.99)],.15),([("Um colega faria um vulcão.",13.55,14.88),("Ele decidiu:",15.28,15.92),("não dormir.",16.26,16.98)],.25)]),
("d1",[([("Dia 1:",17.7,18.27),("tranquilo.",18.66,19.16)],.18),([("Só que 24 horas acordado já é parecido com estar bêbado.",19.68,23.47)],.25)]),
("d3",[([("Dia 3:",24.14,24.96),("enjoo e um mau humor do cão.",25.19,27.56)],.25)]),
("d4",[([("Dia 4:",28.16,28.85),("segundo o médico que acompanhava,",29.1,30.89)],.12),([("ele começou a ver coisa que não existe.",31.25,33.12)],.25)]),
("micro",[([("E tem mais: o cérebro dele, provavelmente, desligava por uns segundos,",33.68,CUT)],0),([("de olho aberto.",CUT,38.71)],.15),([("Isso se chama microssono.",39.16,40.73)],.25)]),
("d11",[([("Dia 11:",41.4,42.05),("264 horas acordado.",42.44,45.31)],.15),([("Bateu o recorde da época por 4 horas!",45.71,48.32)],.25)]),
("dorme",[([("Aí ele finalmente deitou",48.92,50.51),("e dormiu 14 horas seguidas.",50.86,53.02)],.22)]),
("bem",[([("Acordou bem.",53.51,54.12),("Fim da história?",54.59,55.24)],.25),([("Não.",55.66,56.08)],.4)]),
("ins",[([("Mais de 40 anos depois,",56.73,58.85),("ele parou de conseguir dormir.",59.16,60.68)],.18),([("Insônia pesada.",61.13,62.27),("E ele culpava o experimento.",62.73,64.24)],.25)]),
("guin",[([("Hoje, nem o Guinness aceita mais esse recorde.",64.97,67.9)],.15),([("É perigoso demais.",68.2,69.55)],.25)]),
("cta",[([("Agora, manda isso pra quem tá acordado até essa hora.",70.19,72.76)],.12),([("E vai dormir!",73.04,73.95)],1.3)])]
Q={'264':16,'40':8,'11':6,'17':9,'24':12,'14':8}
out=[];t=0;tl=[]
def bota(x):
    global t
    out.append(x);t+=len(x)/sr
for n,fs in S:
    c={"n":n,"a":round(t,3),"f":[]}
    for ps,p in fs:
        W=[];ini=t
        for j,(leg,x,y) in enumerate(ps):
            if j:bota(np.zeros(int(.1*sr)))
            i0=x if x==CUT else max(0,x-.08);i1=y if y==CUT else y+.09;s=a[int(i0*sr):int(i1*sr)].copy();h=int(.008*sr);s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h)
            ws=leg.split();q=[Q.get(w,len(w)+2) for w in ws];z=t
            for w,v in zip(ws,q):W.append([round(z,3),w]);z+=len(s)/sr*v/sum(q)
            bota(s)
        c["f"].append({"a":round(ini,3),"b":round(t,3),"w":W});bota(np.zeros(int(p*sr)))
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False)
print('total',round(t,1),*[f"{c['n']} {c['b']-c['a']:.1f}" for c in tl])
