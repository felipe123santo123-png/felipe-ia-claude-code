import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part=int(sys.argv[1])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
V=["Mesma pessoa, texto corrigido e organizado.|Contato e datas? Ela preenche.|Nada inventado, e nota não garante vaga.",
"Agora, corrigido e organizado.|Contato e datas, só ela preenche.|Nada inventado. E a nota não garante vaga.",
"Mesma pessoa, com o texto corrigido.|Contato e datas? Ela preenche. Nada inventado.|E a nota não garante vaga."]
j=0
for i,t in enumerate(V):
  for sp in(1.05,1.13):
    j+=1
    if j%2!=part: continue
    P=[]
    for x in t.split('|'):
        a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.1*sr),a.dtype)]
    sf.write(f'tk4/{i}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
