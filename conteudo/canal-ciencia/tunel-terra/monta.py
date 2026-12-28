# python monta.py en|pt <saida>  : mistura voz-<l>.mp3 (Muse) com musica e efeitos sintetizados
import sys,json,os,subprocess,numpy as np
L,OUT=sys.argv[1:3];os.makedirs(OUT,exist_ok=True);SR=24000;H=os.path.dirname(os.path.abspath(__file__))
Q=json.load(open(f'{H}/falas-{L}.json'))
vz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/voz-{L}.mp3','-af','highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=4','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout,'f4').astype(float)
c=Q['par'];t=c[-1][1]+1.6
D=round(t,2);C0=c;c=c[1:];N=int(D*SR);X=np.arange(N)/SR;v=np.zeros(N);m=np.zeros(N);fx=np.zeros(N);rng=np.random.default_rng(2)
def add(b,a,s,g=1.):
    i=max(0,int(s*SR));a=a[:max(0,N-i)];b[i:i+len(a)]+=a*g
add(v,vz,0)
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
mix=v+m*.5*du*np.minimum(1,(D-X)/.8)+fx*.6*(1-.45*np.clip(env/.06,0,1));mix=np.tanh(mix*1.05);mix*=.92/abs(mix).max();import wave;o=wave.open(OUT+'/mix.wav','wb');o.setparams((1,2,SR,0,'NONE',''));o.writeframes((mix*32767).astype('<i2').tobytes());o.close()
json.dump({'I':C0[0],'c':c,'D':D,'L':L,'seg':Q['seg'],'ev':Q['ev']},open(OUT+'/tl.json','w'));print(L,D)
