# python audio.py en|pt <pasta_kokoro> <saida>
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
L,KD,OUT=sys.argv[1:4];os.makedirs(OUT,exist_ok=True);SR=24000
T={'en':["Imagine a hole that goes straight through the Earth, from one side to the other. What happens if you jump in?",
"You fall, and fall, and come out the far side in 38 minutes.",
"No engine. Just gravity. Here's how it works.",
"Gravity pulls you toward the center of the Earth. So every second, you fall faster.",
"Ten minutes in, you're deep inside the hot mantle, at 21,000 kilometers per hour.",
"But the deeper you go, the more of the planet is above you, pulling you back up.",
"And at the exact center, every side pulls the same. It all cancels out. Gravity is zero.",
"So do you stop there? No. You're at top speed, and nothing is there to brake you.",
"You shoot right past the center. Now gravity is behind you, slowing you down, little by little.",
"Until, at the far side, your speed hits zero, exactly at the surface. Grab the edge, or you'll fall all the way back.",
"Could we build it? Not even close. The center is over 5,000 degrees.",
"And the deepest hole we ever dug? Just 12 kilometers. Out of 12,742."],
'pt':["Imagina um buraco que atravessa a Terra inteira, de um lado até o outro. O que acontece se você pular dentro?",
"Você cai, cai, e sai do outro lado em 38 minutos.",
"Sem motor. Só com a gravidade. Olha como funciona.",
"A gravidade te puxa pro centro da Terra. Então, a cada segundo, você cai mais rápido.",
"Em dez minutos, você já está no manto quente, a 21 mil quilômetros por hora.",
"Só que quanto mais fundo, mais planeta fica em cima de você, te puxando de volta.",
"E bem no centro, todos os lados puxam igual. Tudo se anula. A gravidade é zero.",
"Então você para ali? Não. Você está na velocidade máxima, e não tem nada pra te frear.",
"Você passa direto pelo centro. Agora a gravidade fica atrás de você, e te freia aos poucos.",
"Até que, do outro lado, a velocidade chega a zero, bem na superfície. Segura na borda, ou você cai tudo de volta.",
"Dá pra construir? Nem perto disso. O centro passa de 5 mil graus.",
"E o buraco mais fundo que a gente já cavou? Só 12 quilômetros. De 12.742."]}[L]
FALA=lambda s:s.replace('12.742','doze mil, setecentos e quarenta e dois').replace('38','trinta e oito').replace('21 mil','vinte e um mil').replace('5 mil','cinco mil').replace('Só 12 ','Só doze ') if L=='pt' else s
voz,lang,sp=('am_michael','en-us',1.08) if L=='en' else ('pf_dora','pt-br',1.1)
hold=[.45,.4,.25,.3,.3,.25,.45,.3,.25,.4,.3,1.3]
k=Kokoro(KD+'/kokoro-v1.0.onnx',KD+'/voices-v1.0.bin');t=.05;c=[];cl=[]
for x,h in zip(T,hold):
    a,_=k.create(FALA(x),voice=voz,speed=sp,lang=lang);i=np.where(abs(a)>.006)[0];a=a[max(0,i[0]-400):i[-1]+1200]
    d=len(a)/SR;c.append([round(t,3),round(t+d,3)]);cl.append(a);t+=d+h
D=round(t,2);C0=c;c=c[1:];N=int(D*SR);X=np.arange(N)/SR;v=np.zeros(N);m=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(2)
def add(b,a,s,g=1.):
    i=max(0,int(s*SR));a=a[:max(0,N-i)];b[i:i+len(a)]+=a*g
for (s,_),a in zip(C0,cl):add(v,a,s)
v*=.85/abs(v).max();f=lambda n:440*2**((n-69)/12)
s0=lambda i:c[i][0]-.1
# vento: sobe e desce com a velocidade da queda
w=rng.normal(size=N);w=np.convolve(w,np.ones(14)/14,'same');lo=np.convolve(w,np.ones(40)/40,'same')*2.2
e=np.interp(X,[s0(0)-.05,s0(0),s0(1),s0(1)+.4,s0(2),s0(3),s0(4)-.1,s0(4)+.2,s0(5),s0(6),s0(6)+.4,s0(7),s0(8),s0(8)+2,D],[0,.5,.7,.1,.35,.6,.8,.15,0,0,1.1,.4,.25,0,0]);fx+=(w+lo)*e*.32
# baixo pulsante + colchao; silencio no centro da Terra
b=60/112;j=0;roots=[33,33,29,31]
while j*b/2<D-.3:
    s=j*b/2;r=roots[int(s/(8*b))%4]
    if not(s0(5)+.1<s<s0(6)):
        x=np.arange(int(.3*SR))/SR;add(m,(np.sin(2*np.pi*f(r)*x)+.5*np.sin(4*np.pi*f(r)*x)+.25*np.sin(6*np.pi*f(r)*x))*np.exp(-8*x)*np.minimum(1,x*300),s,.5 if j%2==0 else .3)
        if j%2==0:x=np.arange(int(.25*SR))/SR;add(m,np.sin(2*np.pi*(48*x+5*(1-np.exp(-30*x))))*np.exp(-11*x),s,.55)
        n=[69,72,76,81,76,72,69,64][j%8]-(0,0,4,2)[int(s/(8*b))%4];x=np.arange(int(.25*SR))/SR;add(m,np.sin(2*np.pi*f(n)*x)*np.exp(-12*x)*np.minimum(1,x*300),s,.10)
    j+=1
n=int((s0(6)-s0(5)+.4)*SR);x=np.arange(n)/SR;E=np.minimum(1,x/.6)*np.minimum(1,(x[-1]-x)/.4)
for q in(57,64,69,76):add(m,E*np.sin(2*np.pi*f(q)*x+.6*np.sin(2*np.pi*.4*x)),s0(5),.07)
def boom(d=1.1):
    x=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(38*x+7*(1-np.exp(-10*x))))*np.exp(-4*x)
def rise(d):
    x=np.arange(int(d*SR))/SR;q=rng.normal(size=len(x));q=np.convolve(q,np.ones(5)/5,'same');return q*(x/d)**2.5
add(fx,rise(2.2),C0[0][0]+.8,.3);add(fx,boom(),.05,.6);add(fx,boom(),C0[0][0]+3.0,.7)
for i in(0,1,3,4,7,8,9,10):add(fx,boom(),s0(i),.55)
add(fx,rise(.9),s0(6)-.9,.5);add(fx,boom(1.6),s0(6),1.)
env=np.convolve(abs(v),np.ones(4800)/4800,'same');du=1-.55*np.clip(env/.06,0,1)
mix=v+m*.5*du*np.minimum(1,(D-X)/.8)+fx*.6*(1-.45*np.clip(env/.06,0,1));mix=np.tanh(mix*1.05);mix*=.92/abs(mix).max();sf.write(OUT+'/mix.wav',mix,SR)
json.dump({'I':C0[0],'IT':T[0],'c':c,'D':D,'L':L,'T':T[1:]},open(OUT+'/tl.json','w'));print(L,D,C0)
