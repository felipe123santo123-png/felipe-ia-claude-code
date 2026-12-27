# python3 voz.py <pasta dos modelos kokoro> -> narracao.wav + tl.json
import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
d=sys.argv[1];k=Kokoro(d+'/kokoro-v1.0.onnx',d+'/voices-v1.0.bin')
# cena: [(fala, texto da legenda ou None, pausa depois)]
S=[
("gancho",[("Caiu oitocentos reais na sua conta?","Caiu R$ 800 na sua conta?",.04),("Não devolve ainda!","NÃO devolve ainda!",.22)]),
("neide",[("Essa é a Dona Rosa.",0,.06),("O celular apita:",0,.05),("Pix de oitocentos reais, de um desconhecido.","Pix de R$ 800, de um desconhecido.",.2)]),
("msg",[("Um minuto depois, chega mensagem.",0,.08),("Moça, mandei errado!",0,.05),("É o dinheiro do remédio da minha mãe.",0,.2)]),
("chave",[("E junto, uma chave Pix pra devolver.",0,.06),("Guarda esse detalhe da chave.",0,.2)]),
("honesta",[("A Dona Rosa é honesta.",0,.05),("Digita a chave, manda os oitocentos,","Digita a chave, manda os R$ 800,",.04),("e fica de consciência limpa.",0,.3)]),
("golpe",[("Só que era golpe.",0,.4)]),
("banco",[("O golpista procura o banco dele,",0,.03),("e diz que aquele primeiro Pix foi fraude.",0,.2)]),
("med",[("Existe um mecanismo pra isso: o Médi.","Existe um mecanismo pra isso: o MED.",.06),("Foi criado pra proteger a vítima.",0,.05),("Ele usa contra ela.",0,.22)]),
("dobro",[("O banco pode tirar mais oitocentos reais da conta da Rosa.","O banco pode tirar mais R$ 800 da conta da Rosa.",.06),("Ela pagou duas vezes.",0,.25)]),
("porque",[("E a chave? Era de outra conta.",0,.06),("Pro sistema, ela não devolveu nada.",0,.05),("Ela fez um Pix novo.",0,.25)]),
("virada",[("Então, faz assim.",0,.12)]),
("p1",[("Um: confere no extrato se o dinheiro caiu mesmo.","Confere no extrato se o dinheiro caiu mesmo.",.16)]),
("p2",[("Dois: abre aquele Pix, e toca em devolver.","Abre aquele Pix e toca em DEVOLVER.",.06),("O dinheiro volta pra conta de onde saiu.",0,.16)]),
("p3",[("Três: nunca faz um Pix novo, pra chave que te mandarem.","NUNCA faz um Pix novo pra chave que te mandarem.",.22)]),
("caiu",[("Já caiu? Chama o seu banco e pede o Médi.","Já caiu? Chama o seu banco e pede o MED.",.06),("O prazo é de até oitenta dias.","O prazo é de até 80 dias.",.24)]),
("dado",[("Cerca de vinte e seis milhões de brasileiros,","Cerca de 26 milhões de brasileiros",.03),("perderam dinheiro em golpe por internet ou celular, em um ano.","perderam dinheiro em golpe por internet ou celular em um ano.",.25)]),
("cta",[("Manda esse vídeo pra pessoa mais honesta que você conhece.",0,.08),("Ela é o alvo.",0,.7)]),
]
sr=24000;out=[];t=0;tl=[]
def trim(a):
    i=np.where(np.abs(a)>.008)[0];return a[max(0,i[0]-700):i[-1]+1300]
for nome,fs in S:
    c={"n":nome,"a":round(t,3),"f":[]}
    for fala,leg,p in fs:
        a,_=k.create(fala,voice='pf_dora',speed=float(sys.argv[2]) if len(sys.argv)>2 else 1.1,lang='pt-br')
        a=trim(a);a=a*(.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2)))
        L=len(a)/sr;ws=(leg or fala).split();w=[len(x)+2 for x in ws];s=sum(w);x=t;W=[]
        for wd,q in zip(ws,w): W.append([round(x,3),wd]);x+=L*q/s
        c["f"].append({"a":round(t,3),"b":round(t+L,3),"w":W});out+=[a,np.zeros(int(p*sr))];t+=L+p
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False)
nw=sum(len(x["w"]) for c in tl for x in c["f"]);print('total',round(t,1),'s',round(nw/t*60),'ppm')
for c in tl: print(c['n'],c['a'],round(c['b']-c['a'],1))
