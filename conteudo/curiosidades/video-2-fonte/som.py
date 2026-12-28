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
def tiro():n=rng.normal(size=int(.09*sr));t=np.arange(len(n))/sr;return n*np.exp(-t*45)+np.sin(2*np.pi*90*t)*np.exp(-t*30)
def honk(q=62):t=T(.22);w=f(q)*(1-.25*t/.22);p=2*np.pi*np.cumsum(w)/sr;return np.tanh(3*np.sin(p)+1.5*np.sin(2*p))*np.sin(np.pi*t/.22)**.4
def W(n,k):return next(w[0] for g in c[n]['f'] for w in g['w'] if w[1].startswith(k))
def raj(a,b,g=.4,d=.075):
    while a<b:ad(x,a,tiro(),g);a+=d
B=60/132;CH=[(40,[59,64,67]),(40,[59,64,67]),(45,[60,64,69]),(47,[59,63,66])];t=0;k=0
def mudo(t):return any(a<=t<b for a,b in[(F('emb',2)-.4,c['emb']['b']),(A('cam'),F('cam',1)-.05),(A('res'),F('res',1)-.05)])
while t<D:
    b,ch=CH[(k//4)%4]
    if not mudo(t):
        ad(m,t,tuba(b if k%2==0 else b+7),.4);ad(m,t+B/2,sum(pz(n+12) for n in ch)/2,.28)
        for q in(0,.5,.75)if k%2 else(.5,):ad(m,t+B*q,clap(),.13)
        if k%8 in(4,5,6):ad(m,t,pz(ch[k%3]+24),.22)
    t+=B;k+=1
for i in tl:
    for j in i['f'][(1 if i is tl[0] else 0):]:ad(x,j['a']-.1,wh(.22),.4)
ad(x,.02,honk(66),.35);ad(x,.35,honk(63),.3);ad(x,W('h1','perdeu'),boom(),.7);ad(x,W('h1','galinha'),boom(),.9);ad(x,W('h1','galinha')+.15,honk(57),.45)
ad(x,W('res','contas')-.25,boom(),.6);raj(A('h2')+.05,A('h2')+1.35,.3);ad(x,W('inv','1932'),boom(),.6)
for i in range(6):ad(x,F('inv',1)+.2+i*.3,honk(60+i%3*3),.16)
for i in range(6):ad(x,W('inv','acabam')+.15+i*.2,tic(),.6)
ad(x,W('gov','duas'),boom(),.5);ad(x,W('gov','duas')+.15,boom(),.4)
for i in range(14):ad(x,W('gov','dez')+i*.06,ding(88+i%5,.12),.1)
ad(x,A('facil')+.1,ding(84),.3);ad(x,F('facil',1),slide(60,84,.5),.2);ad(x,F('facil',1)+1.2,slide(64,90,.5),.2)
ad(x,F('emb',1)+.3,slide(50,62,.9),.15);ad(x,F('emb',2)+.5,tic(),1.);ad(x,F('emb',2)+.65,tic(),1.);ad(x,F('emb',2)+.7,slide(62,40,.6),.3);ad(x,c['emb']['b']-.35,honk(64),.3)
ad(x,A('cam'),boom(),.7);raj(F('cam',2),F('cam',2)+2.2,.22,.09)
for i in range(6):ad(x,F('cam',1)+.2+i*.4,slide(45,57,.12),.2)
ad(x,A('res'),boom(),.7)
for i in range(16):ad(x,F('res',1)+i*.055,tic(),.35)
ad(x,F('res',1)+.95,boom(),.6)
for i in range(10):ad(x,F('res',2)+i*.07,ding(72+i,.15),.15)
ad(x,A('fim')+.1,slide(62,45,1.),.25)
for n in(72,76,79,84):ad(x,F('fim',1)+(n-72)*.012,ding(n),.25)
for i in range(3):ad(x,F('fim',1)+.4+i*.2,honk(62+i*3),.25)
ad(x,F('cta',1),boom(),.5);ad(x,F('cta',1)+.8,ding(84),.3)
v,s0=sf.read('narracao.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);v/=np.abs(v).max()
e=uniform_filter1d(np.abs(v),int(.2*sr));m[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr))
o=.9*v+.32*m/np.abs(m).max()*(1-.45*np.clip(e/.08,0,1))+.42*x/np.abs(x).max();sf.write('mix.wav',np.tanh(o*1.05)*.93,sr)
