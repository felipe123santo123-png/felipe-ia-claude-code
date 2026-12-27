import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part=int(sys.argv[1])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
V={'a':'"Fazia de tudo um pouco"?|Tira isso do seu currículo.','b':'Quem lê não descobre o que você sabe fazer.','c':'Escreve três coisas que você fez de verdade.','d':'Atendi clientes.|Organizei o estoque.|Fechei o caixa.','e':'Quer ver a nota estimada do seu?|Comenta teste. É grátis.'}
j=0
for n,t in V.items():
  for sp in(1.0,1.1):
    j+=1
    if j%4!=part: continue
    P=[]
    for x in t.split('|'):
      a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.1*sr),a.dtype)]
    sf.write(f'r3/{n}_{int(sp*100)}.wav',np.concatenate(P[:-1]),sr);print(n,sp,round(sum(map(len,P))/sr,2))
