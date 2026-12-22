import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lines import *
from kokoro_onnx import Kokoro
import soundfile as sf,numpy as np
v,sp=sys.argv[1],float(sys.argv[2]);k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');os.makedirs(v,exist_ok=True)
A=[]
L[1]="Algumas empresas usam um sistema de triagem: o á, tê, ésse. Antes de alguém abrir o arquivo."
L[4]="Erro um.|Sem e-mail e sem telefone. Nem dá pra chamar a pessoa."
L[8]="Mesma pessoa, com contato, datas e resultados: nota estimada, oitenta e oito. É estimativa, não garante, vaga."
def tr(a):
    i=np.where(np.abs(a)>0.01)[0];return a[max(0,i[0]-600):i[-1]+1500]
for t in L:
    P=[]
    for x in t.split('|'):
        a,sr=k.create(x,voice=v,speed=sp,lang='pt-br');P+=[tr(a),np.zeros(int(.16*sr),a.dtype)]
    A.append(np.concatenate(P[:-1]))
T=45.0;gap=(T-sum(len(a) for a in A)/sr)/len(A)
out=np.zeros(int(T*sr));t=0;tl=[]
for n,a in enumerate(A,1):
    d=len(a)/sr+gap;s=int((t+min(.12,gap/2))*sr);a=a[:len(out)-s];out[s:s+len(a)]+=a
    sf.write(f'{v}/{n:02d}.wav',a,sr);tl.append([round(t,3),round(t+d,3)]);t+=d
tl[-1][1]=T
sf.write(f'{v}/narr.wav',out,sr);json.dump(tl,open(f'{v}/tl.json','w'))
print(v,'gap',round(gap,2),'CTA%',round(tl[-1][0]/T*100,1),[round(b-a,1) for a,b in tl])
