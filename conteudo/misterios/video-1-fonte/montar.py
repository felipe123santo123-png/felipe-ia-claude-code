# python3 montar.py -> narracao.wav e tl.json a partir da narracao do Muse (legenda, trechos [ini,fim], pausa)
import subprocess,json,numpy as np,soundfile as sf
V=1.12
subprocess.run(f'ffmpeg -loglevel error -y -i narracao-muse.mp3 -ac 1 -ar 24000 -af highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120,atempo={V} /tmp/muse4.wav'.split(),check=True)
a,sr=sf.read('/tmp/muse4.wav')
# corte entre "dolares" e "E sumiu": ponto mais baixo
e=np.convolve(a**2,np.ones(720)/720,'same');i0,i1=int(2.5/V*sr),int(3.5/V*sr);m=(i0+np.argmin(e[i0:i1]))/sr*V;print('corte h1',round(m,2))
S=[("h1",[("Esse homem pulou de um avião com 200 mil dólares.",[(.10,m-.09)],.0),("E sumiu pra sempre.",[(m+.08,4.32)],.15)]),
("h2",[("E quem achou a melhor pista foi um menino de 8 anos.",[(4.9,8.0)],.2)]),
("a1",[("Estados Unidos, 1971.",[(8.64,10.73)],.08),("Um homem compra uma passagem com o nome de Dan Cooper.",[(11.2,14.08)],.18)]),
("a2",[("No voo, ele entrega um bilhete pra aeromoça e fala:",[(14.58,17.42)],.1),("é melhor você ler. Eu tenho uma bomba.",[(17.89,19.73)],.35)]),
("a3",[("O avião pousa. Ele troca os passageiros por dinheiro e paraquedas.",[(20.35,21.24),(21.61,24.62)],.18)]),
("a4",[("Decola de novo. À noite, no meio da tempestade,",[(25,25.98),(26.5,'q')],0),("ele abre a escada de trás.",[('q',29.79)],.3),("E pula.",[(30.22,30.7)],.5)]),
("a5",[("A polícia procurou por anos.",[(31.31,32.86)],.12),("E nada.",[(32.98,33.54)],.35)]),
("a6",[("Até que, em 1980, um menino acha um bolo de dinheiro na beira de um rio.",[(34.19,36.21),(36.66,39.31)],.2),("Era dele.",[(39.78,40.26)],.25)]),
("a7",[("Quase 6 mil dólares.",[(40.46,41.84)],.18),("E o resto? Ninguém sabe.",[(42.44,42.9),(43.27,43.92)],.25)]),
("a8",[("Em 2016, o FBI parou de procurar.",[(44.51,47.39)],.18),("Até hoje, ninguém descobriu quem ele era.",[(47.95,50.1)],.25)]),
("cta",[("Morreu na queda, ou escapou rico?",[(50.62,52.82)],.2),("O que você acha?",[(53.31,53.86)],1.0)])]
i0,i1=int(28.0/V*sr),int(28.7/V*sr);q=(i0+np.argmin(e[i0:i1]))/sr*V;print('corte a4',round(q,2))
P={'200':10,'1971.':20,'1980,':18,'2016,':16};out=[];t=0;tl=[]
for n,fs in S:
    c={"n":n,"a":round(t,3),"f":[]}
    for leg,tr,p in fs:
        cs=[]
        for x,y in tr:
            px=.0 if x=='q' else .07;py=.0 if y=='q' else .08;x=q if x=='q' else x;y=q if y=='q' else y
            s=a[int(max(0,x/V-px)*sr):int((y/V+py)*sr)].copy();h=int(.008*sr);s[:h]*=np.linspace(0,1,h);s[-h:]*=np.linspace(1,0,h);cs+=[s,np.zeros(int(.07*sr))]
        s=np.concatenate(cs[:-1]);L=len(s)/sr;ws=leg.split();u=[P.get(w,len(w)+2)+(4 if w[-1] in '.,?:' else 0) for w in ws];z=t;W=[]
        for w,v in zip(ws,u):W.append([round(z,3),w]);z+=L*v/sum(u)
        c["f"].append({"a":round(t,3),"b":round(t+L,3),"w":W});out+=[s,np.zeros(int(p*sr))];t+=L+int(p*sr)/sr
    c["b"]=round(t,3);tl.append(c)
o=np.concatenate(out);sf.write('narracao.wav',o/np.abs(o).max()*.97,sr);json.dump(tl,open('tl.json','w'),ensure_ascii=False);print('total',round(t,1),*[f"{c['n']} {c['a']}" for c in tl])
