# python3 voz.py <pasta kokoro> -> narracao.wav + tl.json (voz provisoria)
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
d=sys.argv[1];k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin')
S=[("h1",[("Esse garoto ficou onze dias sem dormir.","Esse garoto ficou 11 dias sem dormir.",.05),("De propósito.",0,.15)]),
("h2",[("E o pior só apareceu mais de quarenta anos depois.","E o pior só apareceu mais de 40 anos depois.",.22)]),
("feira",[("Randy tinha dezessete anos, e precisava de um projeto pra feira de ciências.","Randy tinha 17 anos e precisava de um projeto pra feira de ciências.",.08),("Um colega faria um vulcão. Ele decidiu: não dormir.",0,.22)]),
("d1",[("Dia um: tranquilo.","Dia 1: tranquilo.",.08),("Só que vinte e quatro horas acordado, já é parecido com estar bêbado.","Só que 24 horas acordado já é parecido com estar bêbado.",.22)]),
("d3",[("Dia três: enjoo, e um mau humor do cão.","Dia 3: enjoo e um mau humor do cão.",.22)]),
("d4",[("Dia quatro: segundo o médico que acompanhava,","Dia 4: segundo o médico que acompanhava,",.03),("ele começou a ver coisa que não existe.",0,.25)]),
("micro",[("E tem mais: o cérebro dele, provavelmente, desligava por uns segundos,",0,.03),("de olho aberto.",0,.06),("Isso se chama microssono.",0,.25)]),
("d11",[("Dia onze: duzentas e sessenta e quatro horas acordado.","Dia 11: 264 horas acordado.",.08),("Bateu o recorde da época por quatro horas!","Bateu o recorde da época por 4 horas!",.25)]),
("dorme",[("Aí ele finalmente deitou, e dormiu catorze horas seguidas.","Aí ele finalmente deitou e dormiu 14 horas seguidas.",.2)]),
("bem",[("Acordou bem. Fim da história?",0,.15),("Não.",0,.3)]),
("ins",[("Mais de quarenta anos depois, ele parou de conseguir dormir.","Mais de 40 anos depois, ele parou de conseguir dormir.",.08),("Insônia pesada. E ele culpava o experimento.",0,.25)]),
("guin",[("Hoje, nem o Guinness aceita mais esse recorde.",0,.06),("É perigoso demais.",0,.25)]),
("cta",[("Agora, manda isso pra quem tá acordado até essa hora.",0,.08),("E vai dormir!",0,1.0)])]
sr=24000;out=[];t=0;tl=[]
VEL={'De propósito.':.95,'Não.':.85,'E vai dormir!':1.0,'de olho aberto.':.98}
P={'264':16,'40':8,'11':6,'17':9,'24':12,'14':8}
def trim(a):
    i=np.where(np.abs(a)>.008)[0];return a[max(0,i[0]-700):i[-1]+1300]
for n,fs in S:
    c={"n":n,"a":round(t,3),"f":[]}
    for fala,leg,p in fs:
        a,_=k.create(fala,voice='pm_alex',speed=VEL.get(fala,1.07),lang='pt-br');a=trim(a);a=a*(.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
        L=len(a)/sr;ws=(leg or fala).split();q=[P.get(w,len(w)+2) for w in ws];x=t;W=[]
        for w,v in zip(ws,q):W.append([round(x,3),w]);x+=L*v/sum(q)
        c["f"].append({"a":round(t,3),"b":round(t+L,3),"w":W});out+=[a,np.zeros(int(p*sr))];t+=L+p
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False)
print('total',round(t,1));print(*[f"{c['n']} {c['a']}+{c['b']-c['a']:.1f}" for c in tl])
