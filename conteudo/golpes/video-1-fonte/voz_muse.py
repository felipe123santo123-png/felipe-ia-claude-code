# python3 voz_muse.py -> corta as pausas da narracao do Muse, acelera e gera narracao.wav + tl.json
import subprocess,json,re,numpy as np,soundfile as sf
TEMPO=1.1
subprocess.run('ffmpeg -loglevel error -y -i narracao-muse.mp3 -ac 1 -ar 24000 -af highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120 /tmp/muse.wav'.split(),check=True)
a,sr=sf.read('/tmp/muse.wav')
# cena: [(legenda, [trechos do audio], pausa depois)]
S=[("gancho",[("Caiu R$ 800 na sua conta?",[(.03,2.21)],.06),("NÃO devolve ainda!",[(2.58,3.83)],.2)]),
("neide",[("Essa é a Dona Rosa.",[(4.43,5.69)],.08),("O celular toca:",[(6.11,6.96)],.08),("Pix de R$ 800, de um desconhecido.",[(7.42,10.31)],.18)]),
("msg",[("Um minuto depois, chega mensagem.",[(10.89,12.76)],.12),("Moça, mandei errado!",[(13.34,14.61)],.08),("É o dinheiro do remédio da minha mãe!",[(15.0,16.78)],.2)]),
("chave",[("E junto, uma chave Pix pra devolver.",[(17.23,19.49)],.1),("Guarda esse detalhe da chave.",[(19.97,21.29)],.2)]),
("honesta",[("A Dona Rosa é honesta.",[(22.09,23.66)],.08),("Digita a chave, manda os R$ 800,",[(24.09,26.36)],.06),("e fica de consciência limpa.",[(26.73,28.24)],.32)]),
("golpe",[("Só que era golpe.",[(28.77,29.76)],.45)]),
("banco",[("O golpista procura o banco dele,",[(30.34,32.1)],.06),("e diz que aquele primeiro Pix foi fraude.",[(32.44,34.82)],.18)]),
("med",[("Existe um mecanismo pra isso: o MED.",[(35.43,37.73)],.1),("Foi criado pra proteger a vítima.",[(38.2,40.03)],.1),("Ele usa contra ela.",[(40.43,41.57)],.2)]),
("dobro",[("O banco pode tirar mais R$ 800 da conta da Rosa.",[(42.24,45.62)],.1),("Ela pagou duas vezes.",[(46.05,47.48)],.25)]),
("porque",[("E a chave? Era de outra conta.",[(47.98,48.57),(49.01,50.09)],.12),("Pro sistema, ela não devolveu nada.",[(50.6,52.58)],.1),("Ela fez um Pix novo.",[(53.02,54.27)],.25)]),
("virada",[("Então, faz assim.",[(54.84,55.77)],.12)]),
("p1",[("Um:",[(56.18,56.4)],.1),("Confere no extrato se o dinheiro caiu mesmo.",[(56.86,59.27)],.16)]),
("p2",[("Dois: abre aquele Pix e toca em DEVOLVER.",[(59.74,60.16),(60.52,62.9)],.1),("O dinheiro volta pra conta de onde saiu.",[(63.39,65.45)],.18)]),
("p3",[("Três: NUNCA faz um Pix novo pra chave que te mandarem.",[(66.03,66.39),(66.72,69.81)],.22)]),
("caiu",[("Já caiu? Chama o seu banco e pede o MED.",[(70.46,70.99),(71.43,73.48)],.1),("O prazo é de até 80 dias.",[(73.92,76.09)],.2)]),
("dado",[("São cerca de 26 milhões de brasileiros que perderam dinheiro em golpe por internet ou celular",[(76.65,82.87)],.06),("em um ano.",[(83.17,83.87)],.22)]),
("cta",[("Manda esse vídeo pra pessoa mais honesta que você conhece.",[(84.46,87.55)],.12),("Ela é o alvo.",[(88.08,89.2)],1.1)])]
P={'R$':8,'800':10,'800,':10,'26':11,'80':8}
def st(x):
    sf.write('/tmp/i.wav',x,sr);subprocess.run(f'ffmpeg -loglevel error -y -i /tmp/i.wav -af atempo={TEMPO} -ar {sr} /tmp/o.wav'.split(),check=True);return sf.read('/tmp/o.wav')[0]
out=[];t=0;tl=[]
def bota(x):
    global t
    out.append(x);t+=len(x)/sr
for n,fs in S:
    c={"n":n,"a":round(t,3),"f":[]}
    for leg,sg,p in fs:
        ws=leg.split();parts=[ws]
        if len(sg)==2: k=next(i for i,w in enumerate(ws) if w[-1] in ':?')+1;parts=[ws[:k],ws[k:]]
        W=[];ini=t
        for j,((x,y),pw) in enumerate(zip(sg,parts)):
            if j:bota(np.zeros(int(.09*sr)))
            s=st(a[int(max(0,x-.05)*sr):int((y+.07)*sr)]);h=int(.008*sr);s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h)
            q=[P.get(w,len(w)+2) for w in pw];z=t
            for w,v in zip(pw,q):W.append([round(z,3),w]);z+=len(s)/sr*v/sum(q)
            bota(s)
        c["f"].append({"a":round(ini,3),"b":round(t,3),"w":W});bota(np.zeros(int(p*sr)))
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False)
print('total',round(t,1));[print(c['n'],c['a'],round(c['b']-c['a'],1)) for c in tl]
