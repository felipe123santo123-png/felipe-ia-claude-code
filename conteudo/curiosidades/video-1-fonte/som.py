# trilha comica + efeitos sintetizados aqui -> mix.wav
import json,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d
tl=json.load(open('tl.json'));sr=48000;D=tl[-1]['b'];N=int(D*sr);m=np.zeros(N);x=np.zeros(N);rng=np.random.default_rng(5);c={k['n']:k for k in tl}
T=lambda d:np.arange(int(d*sr))/sr;f=lambda n:440*2**((n-69)/12);F=lambda n,i:c[n]['f'][i]['a'];A=lambda n:c[n]['a']
def ad(b,t,s,g):
    i=int(t*sr)
    if 0<=i<N:s=s[:N-i];b[i:i+len(s)]+=g*s
def tuba(n):t=T(.3);return np.tanh(2*np.sin(2*np.pi*f(n)*t)+.6*np.sin(4*np.pi*f(n)*t))*np.exp(-t*7)*np.minimum(1,t/.01)
def pz(n,d=.25):t=T(d);return (np.sin(2*np.pi*f(n)*t)+.4*np.sin(6*np.pi*f(n)*t))*np.exp(-t*15)
def clap():n=rng.normal(size=int(.08*sr));return n*np.exp(-T(.08)[:len(n)]*50)
def boom():t=T(.6);return np.sin(2*np.pi*(40*t+8*(1-np.exp(-t*18))))*np.exp(-t*5)+.3*rng.normal(size=len(t))*np.exp(-t*30)
def wh(d=.28):n=np.convolve(rng.normal(size=int(d*sr)),np.ones(18)/18,'same');return n*np.sin(np.linspace(0,np.pi,len(n)))**2
def ding(n,d=.7):t=T(d);return (np.sin(2*np.pi*f(n)*t)+.3*np.sin(2*np.pi*f(n+12)*t))*np.exp(-t*6)
def slide(a,b,d):t=T(d);q=f(a)*(f(b)/f(a))**(t/d);return np.sin(2*np.pi*np.cumsum(q)/sr)*np.sin(np.pi*t/d)**.5
def tic():t=T(.03);return np.sin(2*np.pi*2200*t)*np.exp(-t*160)
B=60/118;CH=[(36,[60,63,67]),(36,[60,63,67]),(41,[60,65,68]),(43,[59,62,67])];t=0;k=0
def mudo(t):return any(a<=t<b for a,b in[(F('bem',1)-.35,c['bem']['b']),(A('d4')+0,F('d4',1)),(F('cta',1)-.2,F('cta',1)+.3)])
while t<D:
    b,ch=CH[(k//4)%4]
    if not mudo(t):
        ad(m,t,tuba(b if k%2==0 else b+7),.4)
        ad(m,t+B/2,sum(pz(n+12) for n in ch)/2,.3)
        if k%2:ad(m,t,clap(),.12)
        if k%8 in(5,6,7):ad(m,t+B/2,pz(ch[k%3]+24),.22)
    t+=B;k+=1
for i in tl[1:]:ad(x,i['a']-.1,wh(),.5)
for i in range(11):ad(x,i*.1,pz(72+i,.15),.3)
ad(x,1.25,boom(),.8);ad(x,F('h1',1),boom(),.5)
for i in range(16):ad(x,A('h2')+.2+i*.1,tic(),.3)
ad(x,F('feira',1)+.5,rng.normal(size=int(.9*sr))*np.exp(-T(.9)*3)*.3,.5);ad(x,F('feira',1)+1.4,ding(79),.3)
ad(x,F('d1',1)+.3,slide(76,60,.8),.2);ad(x,F('d1',1)+2.3,boom(),.4)
ad(x,A('d3')+.95,slide(55,45,.6),.25);ad(x,A('d3')+(c['d3']['b']-A('d3'))*.56,boom(),.6)
ad(x,F('d4',1)-.05,slide(60,90,.9),.2);ad(x,F('d4',1)+.7,slide(90,66,.9),.15)
u=.62
while A('micro')+u<c['micro']['b']-.1:ad(x,A('micro')+u,slide(70,46,.3),.25);ad(x,A('micro')+u+.53,tic(),.5);u+=1.15
for n in(72,76,79,84):ad(x,F('d11',1)+.28+(n-72)*.012,ding(n),.22)
ad(x,A('dorme')+.65,boom(),.5);ad(x,A('bem')+.15,ding(84),.25);ad(x,F('bem',1),boom(),1.)
for i in range(5):ad(x,A('ins')+i*.6,tic(),.4)
ad(x,F('ins',1),boom(),.6);ad(x,A('guin')+1.88,boom(),.8);ad(x,F('cta',1),boom(),.8);ad(x,F('cta',1)+.75,ding(84),.3)
v,s0=sf.read('narracao.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);v/=np.abs(v).max()
e=uniform_filter1d(np.abs(v),int(.2*sr));m[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))
o=.9*v+.32*m/np.abs(m).max()*(1-.45*np.clip(e/.08,0,1))+.42*x/np.abs(x).max();sf.write('mix.wav',np.tanh(o*1.05)*.93,sr)
