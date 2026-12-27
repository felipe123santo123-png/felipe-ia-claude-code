import sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');p=int(sys.argv[1])
def tr(a):
    i=np.where(np.abs(a)>0.006)[0];return a[max(0,i[0]-1200):i[-1]+2000]
V={'a':'Esse e-mail ainda está no seu currículo?|Troca hoje.','b':'Ele aparece logo no topo, junto com o seu nome.','c':'Cria um e-mail novo, com nome e sobrenome.|É de graça.','d':'E testa antes de enviar.|Manda uma mensagem e vê se chega.','e':'Quer ver a nota estimada do seu currículo?|Comenta teste.|É grátis.','a2':'Esse imêiu ainda está no seu currículo?|Troca hoje.'}
for j,(n,t) in enumerate(V.items()):
    if j%4!=p: continue
    P=[]
    for x in t.split('|'):
      a,sr=k.create(x,voice='pf_dora',speed=1.1,lang='pt-br');P+=[tr(a),np.zeros(int(.1*sr),a.dtype)]
    sf.write(f'r4/{n}_110.wav',np.concatenate(P[:-1]),sr);print(n,round(sum(map(len,P))/sr,2))
