import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');part=int(sys.argv[1])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
V=["Comenta,|teste,|e vê a nota do seu currículo,|grátis.","Comenta teste,|e vê a nota do seu currículo,|grátis.","Comenta,|teste,|e vê a nota do seu currículo, grátis."]
j=0
for i,t in enumerate(V):
  for sp in(.92,1.0):
    j+=1
    if j%2!=part: continue
    P=[]
    for x in t.split('|'):
        a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.14*sr),a.dtype)]
    sf.write(f'tk3/{i}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
