import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+1800]
R="Sem contato. Nem dá pra chamar a pessoa."
for i,t in enumerate(["Erro um, sem contato. Nem dá pra chamar a pessoa.","Érro um: sem contato. Nem dá pra chamar a pessoa.","Erro 1: sem contato. Nem dá pra chamar a pessoa.","Êrro, um: sem contato. Nem dá pra chamar a pessoa.","Erro um!|"+R,"O erro um:|"+R,"Erro... um.|"+R]):
  for sp in(.9,1.0):
    P=[]
    for x in t.split('|'):
        a,sr=k.create(x,voice='pf_dora',speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.1*sr),a.dtype)]
    sf.write(f'tk/05_{i+3}_{int(sp*100):03d}.wav',np.concatenate(P[:-1]),sr)
