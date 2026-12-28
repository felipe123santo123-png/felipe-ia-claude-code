# python audio.py en|pt <pasta_kokoro> <pasta_saida>  -> mix.wav + tl.json (musica e efeitos sintetizados aqui)
import sys,json,os,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
L,KD,OUT=sys.argv[1:4];os.makedirs(OUT,exist_ok=True);SR=24000
T={'en':["Light just left Earth. This is real time.",
"There. The Moon. One point three seconds, at true scale.",
"That fast, it could circle the Earth seven and a half times, in one second.",
"But the Sun? Eight minutes, twenty seconds. You see it as it was eight minutes ago.",
"Neptune? Four hours.",
"And Voyager 1? In November 2026, it became the first human-made object, one light-day away.",
"Say hello, and the reply takes two days.",
"The nearest star? Over four years.",
"And the light from the start of this video? It still hasn't reached Mars."],
'pt':["A luz acabou de sair da Terra. Isso é tempo real.",
"Chegou. A Lua. Um vírgula três segundos, em escala real.",
"Nessa velocidade, ela daria sete voltas e meia na Terra, em um segundo.",
"Mas e o Sol? Oito minutos e vinte segundos. Você vê o Sol de oito minutos atrás.",
"Netuno? Quatro horas.",
"E a Voyager 1? Em novembro de 2026, virou o primeiro objeto humano a um dia-luz da Terra.",
"Diga oi, e a resposta leva dois dias.",
"A estrela mais próxima? Mais de quatro anos.",
"E a luz do começo deste vídeo? Ainda não chegou em Marte."]}[L]
voz,lang,sp=('am_michael','en-us',1.06) if L=='en' else ('pm_alex','pt-br',1.08)
hold=[.35,.3,.35,.35,.35,.35,.4,.45,1.5]
k=Kokoro(KD+'/kokoro-v1.0.onnx',KD+'/voices-v1.0.bin');t=.1;c=[];cl=[]
for n,(x,h) in enumerate(zip(T,hold)):
    a,_=k.create(x.replace('Voyager 1','Vóiager um').replace('2026','dois mil e vinte e seis') if L=='pt' else x,voice=voz,speed=sp,lang=lang);i=np.where(abs(a)>.006)[0];a=a[max(0,i[0]-500):i[-1]+1200]
    d=len(a)/SR;c.append([round(t,3),round(t+d,3)]);cl.append(a);t+=d+h
D=round(t,2);N=int(D*SR);v=np.zeros(N);m=np.zeros(N);fx=np.zeros(N);X=np.arange(N)/SR
def add(b,a,s,g=1.):
    i=int(s*SR);a=a[:max(0,N-i)];b[i:i+len(a)]+=a*g
for (s,_),a in zip(c,cl):add(v,a,s)
v*=.85/abs(v).max();f=lambda n:440*2**((n-69)/12)
bar=4.0
for i in range(int(D/bar)+1):   # colchao de acordes
    n=int((bar+1.2)*SR);x=np.arange(n)/SR;e=np.minimum(1,x/1.2)*np.minimum(1,(bar+1.2-x)/1.2)
    for q in [(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)][i%4]:
        add(m,e*(np.sin(2*np.pi*f(q)*x)+.5*np.sin(2*np.pi*f(q)*1.004*x)+.2*np.sin(4*np.pi*f(q)*x)),i*bar,.10)
s=0;j=0
while s<D-.4:                    # arpejo
    x=np.arange(int(.35*SR))/SR;q=[(69,72,76,72),(65,69,72,69),(67,72,76,72),(67,71,74,71)][int(s/bar)%4][j%4]
    add(m,np.sin(2*np.pi*f(q)*x)*np.exp(-9*x)*np.minimum(1,x*300),s,.13);s+=.25;j+=1
def ping(q,d=.9):
    x=np.arange(int(d*SR))/SR;return (np.sin(2*np.pi*q*x)+.4*np.sin(4*np.pi*q*x))*np.exp(-6*x)*np.minimum(1,x*400)
rng=np.random.default_rng(1)
def boom(d=.9):
    x=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*(45*x+6*(1-np.exp(-12*x))))*np.exp(-4.5*x)
add(fx,boom(),.1,.8);add(fx,ping(1320),.1+1.282,.5)
for i in range(1,9):add(fx,boom(.7),c[i][0]-.12,.5)
env=np.convolve(abs(v),np.ones(4800)/4800,'same');m*=(1-.5*np.clip(env/.06,0,1))*np.minimum(1,(D-X)/1.)
mix=v+m*.55+fx*.45;mix*=.92/abs(mix).max();sf.write(OUT+'/mix.wav',mix,SR)
json.dump({'c':c,'D':D,'L':L,'T':T},open(OUT+'/tl.json','w'));print(L,D,c)
