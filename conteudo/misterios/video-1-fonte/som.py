# suspense sintetizado + efeitos + narracao -> mix.wav
import json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
tl=json.load(open('tl.json'));sr=48000;D=tl[-1]['b'];N=int(D*sr);r=np.random.default_rng(4);c={k['n']:k for k in tl};T=lambda d:np.arange(int(d*sr))/sr;f=lambda n:440*2**((n-69)/12);A=lambda n:c[n]['a'];E=lambda n:c[n]['b'];F=lambda n,i:c[n]['f'][i]['a']
def lp(x,a,b=None):return sosfilt(butter(2,a if b is None else[a,b],'low' if b is None else 'band',fs=sr,output='sos'),x)
b={k:np.zeros(N+4*sr) for k in'amxr'};no=lambda d:r.normal(size=int(d*sr))
def ad(k,t,s,g):
    i=max(0,int(t*sr))
    if i<N:b[k][i:i+len(s)]+=g*s[:len(b[k])-i]
def boom(d=1.4,q=38):t=T(d);return np.sin(2*np.pi*(q*t+9*(1-np.exp(-t*14))))*np.exp(-t*3.2)+.22*lp(no(d),900)*np.exp(-t*22)
def pluck(n,d=.5):t=T(d);return np.tanh(1.6*sum(np.sin(2*np.pi*f(n)*h*t)/h for h in(1,2,3,4)))*np.exp(-t*8)
def piano(n,d=2.2):t=T(d);return sum(np.sin(2*np.pi*f(n)*h*t)*np.exp(-t*(1.6+h*.9))/h**1.4 for h in range(1,8))
def cord(ns,d):t=T(d);e=np.minimum(1,t/.5)*np.minimum(1,(d-t)/.5);return lp(sum(((f(n)*t*(1+q*.0025))%1-.5) for n in ns for q in(-1,0,1)),1000)*e/len(ns)
def tique():t=T(.04);return np.sin(2*np.pi*2600*t)*np.exp(-t*170)
def sobe(d):t=T(d);return lp(no(d),600,6000)*(t/d)**3
def wh():n=no(.35);return lp(n,400,3500)*np.sin(np.linspace(0,np.pi,len(n)))**2
def trov():return lp(no(2.8),170)*np.exp(-T(2.8)*1.2)*3+lp(no(2.8),1800)*np.exp(-T(2.8)*9)
def amb(a,z,s,g):
    n=int((z-a)*sr);t=T(z-a)[:n];x=s(z-a)[:n];e=np.minimum(1,t/.15)*np.minimum(1,(z-a-t)/.15);ad('a',a,x*np.maximum(0,e),g)
jato=lambda d:lp(no(d),500)*1.6+.12*np.sin(2*np.pi*118*T(d));vento=lambda d:lp(no(d),300,1500)*(1+.5*np.sin(T(d)*5));chu=lambda d:lp(no(d),1200,8000);agua=lambda d:lp(no(d),500,2500)*(.5+.5*np.sin(T(d)*2.4)**2)
amb(0,F('h1',1),jato,.35);amb(0,E('h1'),vento,.35);amb(A('h2'),E('h2'),agua,.10);amb(A('a2'),E('a2'),jato,.14);amb(A('a4'),E('a4'),jato,.35);amb(A('a4'),E('a4'),chu,.22);amb(F('a4',1)+.2,E('a4'),vento,.6);amb(A('a5'),E('a5'),lambda d:lp(no(d),600)*(.5+.5*np.sign(np.sin(2*np.pi*13*T(d)))),.35);amb(A('a6'),E('a6'),agua,.10)
B=60/104;t=0;k=0;P=[(38,[50,57,62,65]),(38,[50,57,62,65]),(34,[46,53,58,62]),(33,[45,52,57,61])]
mudo=lambda t:any(x<=t<y for x,y in[(F('a2',1)-.2,E('a2')),(F('a4',2)-.25,F('a4',2)+.1),(F('a5',1)-.1,E('a5')),(F('h1',1)-.1,E('h1'))])
while t<D:
    ba,ch=P[(k//8)%4]
    if not mudo(t):
        ad('m',t,pluck(ba+(12 if k%4==3 else 0)),.42);ad('m',t+B/2,pluck(ba),.22);ad('m',t,tique(),.10 if k%2 else .18);ad('m',t+B/2,tique(),.06)
        if k%8 in(0,3,6):ad('r',t,piano(ch[(k//3)%4]+12),.20)
    if k%8==0:ad('m',t,cord(ch[:3],B*8+.4),.42)
    t+=B;k+=1
for i in tl[1:]:ad('x',i['a']-.12,wh(),.35)
ad('x',.02,boom(),.9);ad('x',F('h1',1)-.6,sobe(.6),.5);ad('x',F('h1',1)+.12,boom(2,33),1.1);ad('x',A('h2')+2.1,boom(),.5);ad('x',A('a1')+.7,boom(),.7);ad('x',F('a1',1)+.9,boom(.4,90),.5)
q=F('a2',1)
for i in range(9):
    if q+i*.62<E('a2')-.5:ad('x',q+i*.62,boom(.35,52),.8);ad('x',q+i*.62+.2,boom(.3,48),.55)
ad('x',q+.75,boom(2,31),1.);ad('x',A('a3')+2.15,boom(),.7)
for a,g in[(A('a4')+.9,.8),(F('a4',1)+.35,.7),(F('a4',2)+.25,1.)]:ad('x',a+.05,trov(),g)
ad('x',F('a4',2)-.7,sobe(.7),.5);ad('x',F('a5',1),boom(2.4,30),1.2);ad('x',A('a6')+.5,boom(),.6);ad('x',A('a6')+(E('a6')-A('a6'))*.42,wh(),.8);ad('x',F('a6',1),boom(2,32),1.)
for i in range(14):ad('x',A('a7')+.1+i*.05,tique(),.4)
ad('x',F('a7',1)+.2,boom(),.8);ad('x',A('a8')+1.05,boom(.6,70),1.1);ad('x',F('a8',1)+.2,boom(),.6);ad('x',A('cta')+.05,boom(),.7);ad('x',A('cta')+(E('cta')-A('cta'))*.3,wh(),.8);ad('x',F('cta',1),boom(),.7)
ir=no(2.2)*np.exp(-T(2.2)*3);ir=lp(ir,3800);ir/=np.sqrt((ir**2).sum());rv=fftconvolve(b['r']+.2*b['x']+.15*b['m'],ir)[:N]
v,s0=sf.read('narracao.wav');v=np.interp(np.arange(N)/sr,np.arange(len(v))/s0,v);v/=np.abs(v).max();e=np.convolve(np.abs(v)[::480],np.ones(20)/20,'same');e=np.interp(np.arange(N),np.arange(len(e))*480,e);du=1-.5*np.clip(e/.08,0,1)
mu=b['m'][:N]*.8+b['r'][:N]+.35*rv;mu/=np.abs(mu).max();am=b['a'][:N];am/=np.abs(am).max();x=b['x'][:N];x/=np.abs(x).max();o=.92*v+(.42*mu+.20*am)*du+.42*x;o[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr));sf.write('mix.wav',np.tanh(o*1.05)*.93,sr)
