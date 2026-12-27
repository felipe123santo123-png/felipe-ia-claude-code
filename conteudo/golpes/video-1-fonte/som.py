# trilha + efeitos sintetizados aqui (sem direito autoral de terceiros) -> mix.wav
import json,numpy as np,soundfile as sf
tl=json.load(open('tl.json'));sr=48000;D=tl[-1]['b'];N=int(D*sr);m=np.zeros(N);x=np.zeros(N);rng=np.random.default_rng(3)
c={k['n']:k for k in tl};T=lambda d:np.arange(int(d*sr))/sr;f=lambda n:440*2**((n-69)/12)
def ad(b,t,s,g):
    i=int(t*sr)
    if 0<=i<N: s=s[:N-i];b[i:i+len(s)]+=g*s
def pz(n,d=.4):t=T(d);return (np.sin(2*np.pi*f(n)*t)+.5*np.sin(4*np.pi*f(n)*t)+.2*np.sin(6*np.pi*f(n)*t))*np.exp(-t*9)*np.minimum(1,t/.004)
def bass(n):t=T(.42);return np.tanh(1.6*np.sin(2*np.pi*f(n)*t))*np.exp(-t*5)
kick=np.sin(2*np.pi*(45*T(.25)+5*(1-np.exp(-T(.25)*32))))*np.exp(-T(.25)*13)
hat=np.diff(rng.normal(size=int(.04*sr)+1))*np.exp(-T(.04)*110)
sn=rng.normal(size=int(.12*sr))*np.exp(-T(.12)*32)
B=60/112;vt=c['virada']['a'];gp=c['golpe']['a'];t=0;k=0
mn=[(45,[69,72,76]),(41,[65,69,72]),(38,[62,65,69]),(40,[64,68,71])];mj=[(48,[72,76,79]),(43,[67,71,74]),(45,[69,72,76]),(41,[65,69,72])]
while t<D:
    q=mj if t>=vt else mn;b,ch=q[(k//8)%4];mudo=gp-.25<t<gp+.35 or vt-.3<t<vt
    if not mudo:
        ad(m,t,kick,.5);ad(m,t,bass(b if k%4!=3 else b+7),.22);ad(m,t+B/2,hat,.05)
        if k%2:ad(m,t,sn,.07)
        for j in range(2):ad(m,t+j*B/2,pz(ch[(k*2+j)%3]+(12 if (k+j)%4==3 else 0)),.12)
    t+=B;k+=1
def wh(d=.3):n=np.convolve(rng.normal(size=int(d*sr)),np.ones(20)/20,'same');return n*np.sin(np.linspace(0,np.pi,len(n)))**2
def boom():t=T(.7);return np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*18))))*np.exp(-t*5)+.35*rng.normal(size=len(t))*np.exp(-t*28)
def ding(n=84):t=T(.8);return sum(np.sin(2*np.pi*f(n+a)*t)*np.exp(-t*6)*g for a,g in((0,1),(12,.4),(19,.2)))
def snap():t=T(.16);return rng.normal(size=len(t))*np.exp(-t*55)+np.sin(2*np.pi*1500*t)*np.exp(-t*60)
F=lambda n,i:c[n]['f'][i]['a']
for k in tl[1:]:ad(x,k['a']-.12,wh(),.5)
for i in range(9):ad(x,.05+i*.09,pz(84+i,.12),.12)
h=F('gancho',1)+.12;ad(x,h-.02,snap(),.55);ad(x,h,boom(),.75)
a=F('neide',1);ad(x,a,ding(84),.28);ad(x,a+.14,ding(88),.28)
for t in(F('msg',1),F('msg',2),F('msg',2)+.8):ad(x,t,pz(91,.15),.3)
a=F('honesta',1)
for i in range(4):ad(x,a+i*.17,pz(96,.06),.2)
ad(x,a+1.45,wh(.6),.7);ad(x,gp+.42,boom(),.9);ad(x,gp+.4,snap(),.35)
ad(x,F('med',2),boom(),.5);ad(x,F('dobro',0)+1.1,boom(),.45);ad(x,F('dobro',1)+.45,boom(),.7);ad(x,F('dobro',1)+.45,snap(),.3)
ad(x,F('porque',1),pz(50,.5),.5);ad(x,vt+.1,ding(79),.25);ad(x,c['p2']['a']+1.75,ding(88),.3);ad(x,c['p3']['a']+1.15,snap(),.3);ad(x,c['p3']['a']+1.27,snap(),.4);ad(x,F('cta',1),boom(),.7)
v,s0=sf.read('narracao.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);v=v/np.abs(v).max()
e=np.convolve(np.abs(v),np.ones(int(.12*sr))/int(.12*sr),'same') if 0 else None
from scipy.ndimage import uniform_filter1d
e=uniform_filter1d(np.abs(v),int(.2*sr));du=1-.45*np.clip(e/.08,0,1)
m[-int(.6*sr):]*=np.linspace(1,0,int(.6*sr))
o=.9*v+.34*m/np.abs(m).max()*du+.42*x/np.abs(x).max();sf.write('mix.wav',np.tanh(o*1.05)*.93,sr)
