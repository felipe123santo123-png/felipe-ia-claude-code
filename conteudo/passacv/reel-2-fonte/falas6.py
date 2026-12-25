import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part,parts=map(int,sys.argv[1:])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
V={'r04': ['Erro um, objetivo vago. |Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.', 'Érro um: objetivo vago.|Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.', 'Erro 1: objetivo vago.|Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.', 'O erro um: objetivo vago.|Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.', 'Primeiro erro: objetivo vago.|Crescer profissionalmente todo mundo quer, e não diz qual vaga ela procura.'], 'r08': ['Erro três: escrever só informática.|Quais programas? Escreve os que você sabe usar, como Word ou Excel.'], 'r07': ['Só que ajudar também conta.|Por exemplo: se você anotou as vendas, conferiu o caixa, ou atendeu o público, escreve isso.']}
j=0
for n,vs in V.items():
  for i,t in enumerate(vs):
    for sp in(1.0,1.08):
      j+=1
      if j%parts!=part: continue
      P=[]
      for x in t.split('|'):
        a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.08*sr),a.dtype)]
      sf.write(f'tk6/{n}_{i}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
