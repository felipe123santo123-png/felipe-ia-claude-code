import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');p=int(sys.argv[1])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+2200]
V=['Eu atendi os clientes.|Eu organizei o estoque.|Eu fechei o caixa.','Atendi os clientes.|Organizei todo o estoque.|Fechei o caixa.','Atendí, clientes.|Organizêi, o estoque.|Fechei o caixa.']
P=[]
for x in V[p].split('|'):
    a,sr=k.create(x,voice='pf_dora',speed=1.05,lang='pt-br');P+=[tr(a),np.zeros(int(.1*sr),a.dtype)]
sf.write(f'r3/d{p}_110.wav',np.concatenate(P[:-1]),sr)
