# junta a narração, marca os tempos (tl.json) e faz a trilha
import numpy as np,soundfile as sf,json
D='/tmp/claude-0/s/267808636322/scratchpad/tts/r3/';sr=24000;gap=.12;A=[];marks=[]
for n in 'abcde':
    a,_=sf.read(D+{'d':'d1'}.get(n,n)+'_110.wav');g=0.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2))
    z=(a==0).astype(int);d=np.flatnonzero(np.diff(np.r_[0,z,0]));runs=[(p,q) for p,q in zip(d[::2],d[1::2]) if q-p>=int(.1*sr)]
    marks.append([q/sr for p,q in runs]);A.append(a*g)
T=np.ceil((.08+sum(len(a)/sr+gap for a in A)+.7)*30)/30;o=np.zeros(int(T*sr));t=.08;tl=[]
for a,m in zip(A,marks):
    s=int(t*sr);o[s:s+len(a)]+=a;e=t+len(a)/sr+gap;tl.append({'a':round(t,3),'b':round(e,3),'m':[round(t+x,3) for x in m]});t=e
tl[0]['a']=0;tl[-1]['b']=float(T);sf.write('narr.wav',o/max(1,np.abs(o).max()*1.02),sr);json.dump(tl,open('tl.json','w'));print(T,tl)
S=44100;N=int(T*S);u=np.zeros(N);r=np.random.default_rng(3);tt=lambda d:np.arange(int(d*S))/S
def add(t,x,g):
    i=int(t*S)
    if 0<=i<N:x=x[:N-i];u[i:i+len(x)]+=g*x
f=lambda m:440*2**((m-69)/12);kick=np.sin(2*np.pi*(48*tt(.3)+.6*(1-np.exp(-tt(.3)*30))))*np.exp(-tt(.3)*11)
hat=np.diff(r.normal(size=int(.05*S)+1))*np.exp(-tt(.05)*90);pl=lambda m:np.sin(2*np.pi*f(m)*tt(.35))*np.exp(-tt(.35)*10)
ch=[[48,60,64,67],[43,55,59,62],[45,57,60,64],[41,53,57,60]];k=0;t=0
while t<T:
    c=ch[(k//4)%4];add(t,kick,.5);add(t+.27,hat,.05);add(t,pl(c[1+k%3]+12),.2);add(t+.27,pl(c[1+(k+1)%3]+12),.1);t+=.54;k+=1
for x in tl[1:]:
    n=r.normal(size=int(.22*S));n=np.convolve(n,np.ones(12)/12,'same')*np.sin(np.linspace(0,np.pi,len(n)));add(x['a']-.12,n,.25)
u[-int(.6*S):]*=np.linspace(1,0,int(.6*S));sf.write('mus.wav',u/np.abs(u).max()/1.1,S)
