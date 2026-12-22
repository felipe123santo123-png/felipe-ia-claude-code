import sys,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part=int(sys.argv[1])
# '|' = pausa curta real
V={1:["Você manda currículo e ninguém responde. Não é azar."],
2:["Algumas empresas usam um sistema de triagem: o á, tê, ésse. Antes de alguém abrir o arquivo.","Algumas empresas usam um sistema de triagem,|o á, tê, ésse,|antes de alguém abrir o arquivo."],
3:["Se ele não acha o que procura, seu currículo pode ficar pra trás sem ninguém ler.","Se ele não acha,|o que procura, seu currículo pode ficar pra trás, sem ninguém ler."],
4:["Olha esse exemplo fictício. Nota estimada: quarenta e um, de cem.","Olha esse exemplo fictício.|Nota estimada: quarenta e um, de cem."],
5:["Erro um: sem contato. Nem dá pra chamar a pessoa.","Erro um.|Sem contato.|Nem dá pra chamar a pessoa.","Erro um:|sem contato. Nem dá pra chamar a pessoa."],
6:["Erro dois: experiência sem data. Ninguém sabe se foi um mês ou quatro anos.","Erro dois.|Experiência sem data.|Ninguém sabe se foi um mês, ou quatro anos."],
7:["Erro três: português errado e escrita sem organização. Olha aqui: atendia os cliente.","Erro três.|Português errado, e escrita sem organização.|Olha aqui: atendia os cliente."],
8:["Só que a experiência dela era boa. Faltava escrever direito."],
9:["Mesma pessoa, com contato, datas e resultados: nota estimada, oitenta e oito. É estimativa, não garante, vaga.","Mesma pessoa, com contato, datas e resultados.|Nota estimada: oitenta e oito.|É estimativa, não garante vaga."],
10:["Comenta teste,|e vê a nota de um currículo de exemplo,|grátis.","Comenta TESTE.|E vê a nota de um currículo de exemplo, grátis.","Comenta: teste!|E vê a nota, de um currículo de exemplo.|Grátis.","Comênta téste,|e vê a nota de um currículo de exemplo,|grátis.","Comenta,|teste,|e vê a nota de um currículo de exemplo,|grátis."]}
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
SP={10:[.85,.92,1.0]}
j=0
for n,vs in V.items():
  for vi,t in enumerate(vs):
    for sp in SP.get(n,[1.05,1.13]):
        j+=1
        if j%2!=part: continue
        P=[]
        for x in t.split('|'):
            a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int((.14 if n==10 else .08)*sr),a.dtype)]
        sf.write(f'tk/{n:02d}_{vi}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
