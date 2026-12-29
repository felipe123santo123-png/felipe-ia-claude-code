# python3 voz.py <pasta kokoro> -> narracao.wav + tl.json (voz provisoria)
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
d=sys.argv[1];k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin')
S=[("h1",[("Esse homem pulou de um avião com duzentos mil dólares.","Esse homem pulou de um avião com 200 mil dólares.",.05),("E sumiu pra sempre.",0,.2)]),
("h2",[("E quem achou a melhor pista, foi um menino de oito anos.","E quem achou a melhor pista foi um menino de 8 anos.",.25)]),
("a1",[("Estados Unidos, mil novecentos e setenta e um.","Estados Unidos, 1971.",.05),("Um homem compra uma passagem com o nome de Dan Cooper.",0,.2)]),
("a2",[("No voo, ele entrega um bilhete pra aeromoça, e fala:","No voo, ele entrega um bilhete pra aeromoça e fala:",.08),("é melhor você ler. Eu tenho uma bomba.",0,.25)]),
("a3",[("O avião pousa. Ele troca os passageiros, por dinheiro e paraquedas.","O avião pousa. Ele troca os passageiros por dinheiro e paraquedas.",.2)]),
("a4",[("Decola de novo. À noite, no meio da tempestade,",0,.05),("ele abre a escada de trás.",0,.2),("E pula.",0,.45)]),
("a5",[("A polícia procurou por anos.",0,.1),("E nada.",0,.25)]),
("a6",[("Até que, em mil novecentos e oitenta, um menino acha um bolo de dinheiro na beira de um rio.","Até que, em 1980, um menino acha um bolo de dinheiro na beira de um rio.",.1),("Era dele.",0,.25)]),
("a7",[("Quase seis mil dólares.","Quase 6 mil dólares.",.08),("E o resto? Ninguém sabe.",0,.2)]),
("a8",[("Em dois mil e dezesseis, o FBI parou de procurar.","Em 2016, o FBI parou de procurar.",.08),("Até hoje, ninguém descobriu quem ele era.",0,.25)]),
("cta",[("Morreu na queda, ou escapou rico?",0,.12),("O que você acha?",0,1.0)])]
sr=24000;out=[];t=0;tl=[]
VEL={}
P={'200':10,'1971.':20,'1980,':18,'2016,':16}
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
