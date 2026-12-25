import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part,parts=map(int,sys.argv[1:])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
V={'v4':["Olha esse exemplo fictício. Nota estimada: quinze, de cem.","Olha esse exemplo fictício.|Nota estimada: quinze, de cem."],
'r01':["Nunca trabalhou? O erro do seu currículo não é esse."],
'r02':["Olha a Lívia, um exemplo fictício. Dezenove anos, ensino médio completo e nenhum emprego até hoje."],
'r03':["A gente colocou o currículo dela no teste. Nota estimada: trinta e cinco, de cem."],
'r04':["Erro um.|Objetivo vago.|Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.","Erro... um.|Objetivo vago. Crescer profissionalmente, todo mundo quer, e não diz qual vaga ela procura."],
'r05':["Troca pelo nome da vaga, tipo auxiliar administrativo. Uma linha, e quem lê já entende."],
'r06':["Erro dois.|Ajudei na feira da escola.|Ajudou como? Fazendo o quê? Ninguém sabe."],
'r07':["Só que ajudar também conta.|Por exemplo: se você anotou as vendas, conferiu o caixa ou atendeu o público, escreve isso."],
'r08':["Erro três: só informática. Quais programas? Escreve os que você sabe usar, como Uórd ou Excél.","Erro três.|Só informática. Quais programas? Escreve os que você sabe usar, como Word ou Excel."],
'r09':["Mas só coloca o que você fez de verdade. Se perguntarem, você precisa saber explicar."],
'r10':["Manda pra quem tá procurando o primeiro emprego."]}
j=0
for n,vs in V.items():
  for i,t in enumerate(vs):
    for sp in(1.05,1.15):
      j+=1
      if j%parts!=part: continue
      P=[]
      for x in t.split('|'):
        a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.08*sr),a.dtype)]
      sf.write(f'tk5/{n}_{i}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
