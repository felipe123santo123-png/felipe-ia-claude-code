# trilha de suspense + efeitos, tudo sintetizado
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
D=[4.2,4.4,3.2,3.8,3.4,3.2,3.6,4.0,3.0,4.8,2.6];A=np.r_[0,np.cumsum(D)];sr=48000;N=int(A[-1]*sr);r=np.random.default_rng(3);T=lambda d:np.arange(int(d*sr))/sr;f=lambda n:440*2**((n-69)/12)
def lp(x,a,b=None):return sosfilt(butter(2,a if b is None else[a,b],'low' if b is None else 'band',fs=sr,output='sos'),x)
bu={k:np.zeros(N+sr*3) for k in'cmxr'}
def ad(k,t,s,g):i=int(t*sr);bu[k][i:i+len(s)]+=g*s[:len(bu[k])-i]
no=lambda d:r.normal(size=int(d*sr))
def boom(d=1.6,q=36):t=T(d);return np.sin(2*np.pi*(q*t+9*(1-np.exp(-t*14))))*np.exp(-t*3)+.25*lp(no(d),900)*np.exp(-t*22)
def piano(n,d=2.2):t=T(d);return sum(np.sin(2*np.pi*f(n)*h*(1+.0004*h*h)*t)*np.exp(-t*(1.6+h*.9))/h**1.4 for h in range(1,8))
def ding():t=T(.7);return (np.sin(2*np.pi*1318*t)*np.exp(-t*9)+np.where(t>.11,np.sin(2*np.pi*1760*t)*np.exp(-np.maximum(0,t-.11)*8),0))
def vib(d=.35):t=T(d);return np.tanh(3*np.sin(2*np.pi*155*t))*(np.sin(2*np.pi*24*t)>-.3)*.5
def cor():t=T(.8);b=lambda a:np.where(t>a,np.sin(2*np.pi*52*(t-a))*np.exp(-np.maximum(0,t-a)*20),0);return b(0)+.7*b(.22)
def sobe(d):t=T(d);return lp(no(d),500,5000)*(t/d)**3+.5*np.sin(2*np.pi*np.cumsum(90*2**(2.2*t/d))/sr)*(t/d)**2
def cord(ns,d):
    t=T(d);e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.6);return lp(sum(((f(n)*t*(1+q*.0025)+.003*np.sin(5.2*t*6.28+n))%1-.5) for n in ns for q in(-1,0,1)),1100)*e/len(ns)
def range_(d):t=T(d);q=95+70*np.sin(t*2.1)+45*np.cumsum(r.normal(size=len(t)))/sr**.5;return lp(np.sign(np.sin(2*np.pi*np.cumsum(q)/sr))*(.4+.6*np.abs(np.sin(2*np.pi*13*t+3*np.sin(t*5)))),300,2600)*np.sin(np.pi*t/d)**.6
def moto(d):t=T(d);q=62+16*t/d+4*np.sin(t*3);p=np.cumsum(q)/sr;return lp(np.tanh(2.4*((p%1)-.5)+1.2*np.sin(2*np.pi*p*.5)),900)*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.25)
ch=lp(no(A[-1]),900,9000);g=np.interp(np.arange(N)/sr,[0,A[6]+.5,A[7],A[7]+.1,A[-1]],[1,1,.6,.25,.2]);bu['c'][:N]+=ch*g*.11+lp(no(A[-1]),400)*g*.12
t=T(A[-1]);bu['m'][:N]+=.20*np.sin(2*np.pi*36.7*t)*(1+.3*np.sin(t*.9))+.07*np.sin(2*np.pi*73.6*t)
for a,ns,d in[(0,(50,57),4.4),(A[1],(50,57,61),4.6),(A[2],(46,53,58),3.4),(A[3],(45,52,57),4),(A[4],(50,56),3.6),(A[5],(50,56,62),3.4),(A[6],(51,57,63),3.8),(A[7],(50,57,65),4.2),(A[8],(50,57,65,69),3.2),(A[9],(46,53,62,65),3),(A[9]+2.4,(50,56,62,68),2.6),(A[10],(38,50,57),2.8)]:ad('m',a,cord(ns,d),.55)
for a,n in[(0,74),(.55,77),(1.1,73),(A[1]+.1,74),(A[2]-1,69),(A[3],70),(A[3]+1.2,69),(A[7]+.3,74),(A[7]+1,77),(A[7]+2.6,81),(A[8]+.2,77),(A[8]+1,76),(A[8]+1.8,74),(A[9]+.2,70)]:ad('r',a,piano(n),.16)
ad('x',.02,vib(),.35);ad('x',.02,ding(),.35);ad('x',1.35,boom(),.8);ad('x',A[1]+1.5,boom(),.9);ad('x',A[2],moto(3.2),.32);ad('x',A[4]+1.0,vib(),.5);ad('x',A[4]+1.0,ding(),.45);ad('x',A[4]+1.05,boom(),.7)
for a in np.arange(A[5]-.2,A[7]-.3,.72):ad('x',a,cor(),.6)
for a in np.arange(A[8],A[9]+1.5,.95):ad('x',a,cor(),.55)
ad('r',A[6]+.55,range_(2.7),.30);ad('x',A[6]+.5,boom(.4,90),.4);ad('x',A[6]-.7,sobe(.7),.25);ad('x',A[7]+1.6,boom(2,32),.55)
ad('x',A[9]+.9,sobe(1.3),.35);ad('x',A[9]+2.2,boom(2.4,31),1.2);ad('x',A[10],boom(2.2,34),1.);ad('r',A[4]-1.1,boom(3,28)+.8*lp(no(3),160)*np.exp(-T(3)*1.3),.5)
ir=no(2.6)*np.exp(-T(2.6)*2.6);ir=lp(ir,3500);ir/=np.sqrt((ir**2).sum());o=bu['c']+bu['m']*.7+bu['x']*.8+bu['r'];o+=.35*fftconvolve(bu['r']+.25*bu['x'],ir)[:len(o)]
o=o[:N];o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));o/=np.abs(o).max();sf.write('mix.wav',np.tanh(o*1.7)*.9,sr);print(A)
