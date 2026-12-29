import numpy as np,soundfile as sf,json
L=json.load(open('tl.json'));S=44100;N=int(L['T']*S);o=np.zeros(N);r=np.random.default_rng(2);tt=lambda d:np.arange(int(d*S))/S
def add(t,x,g):
    i=int(t*S)
    if 0<=i<N:x=x[:N-i];o[i:i+len(x)]+=g*x
def pop(a,b,d=.13):
    t=tt(d);f=a+(b-a)*np.minimum(1,t/.06);return np.sin(2*np.pi*np.cumsum(f)/S)*np.exp(-t*28)*np.minimum(1,t/.003)
key=lambda:np.convolve(r.normal(size=int(.02*S)),np.ones(4)/4,'same')*np.exp(-tt(.02)*220)
for m in L['m']:
    if m['w']=='r':add(m['t']+.02,pop(660,990),.6);add(m['t']+.1,pop(990,1320),.4)
    else:
        add(m['t'],pop(420,760),.6)
        for x in np.arange(m['d'],m['t']-.1,.085):add(x+r.uniform(0,.03),key(),.5)
    if 'del' in m:add(m['del'],pop(500,180,.2),.6)
# base leve, com respiro antes do "boleto" e do "vencido"
f=lambda m:440*2**((m-69)/12);ch=[[48,55,64],[45,52,60],[41,48,57],[43,50,59]];b=.5;k=0;t=0
qu=[(5.2,6.4),(9.2,10.3)]
while t<L['T']:
    if not any(a<=t<z for a,z in qu):
        c=ch[(k//4)%4];n=c[k%3]+12;x=tt(.4);add(t,(np.sin(2*np.pi*f(n)*x)+.3*np.sin(4*np.pi*f(n)*x))*np.exp(-x*9)*np.minimum(1,x/.004),.13)
        if k%2==0:x=tt(.35);add(t,np.sin(2*np.pi*f(c[0]-12)*x)*np.exp(-x*7)*np.minimum(1,x/.005),.22)
    t+=b;k+=1
add(L['cta'],pop(520,1040,.2),.5);o[-int(.3*S):]*=np.linspace(1,0,int(.3*S));sf.write('som.wav',o/np.abs(o).max()/1.15,S)
