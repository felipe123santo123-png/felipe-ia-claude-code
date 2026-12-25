import numpy as np,soundfile as sf,json,sys
tl=json.load(open(sys.argv[1]));sr=44100;N=int(52.1667*sr);o=np.zeros(N);rng=np.random.default_rng(1);beat=.6
def add(t,x,g):
    i=int(t*sr)
    if 0<=i<N: x=x[:N-i];o[i:i+len(x)]+=g*x
T=lambda d:np.arange(int(d*sr))/sr
kick=np.sin(2*np.pi*(48*T(.3)+18*(1-np.exp(-T(.3)*30))))*np.exp(-T(.3)*11)
hat=np.diff(rng.normal(size=int(.05*sr)+1))*np.exp(-T(.05)*90)
f=lambda m:440*2**((m-69)/12)
def pad(ms,d):
    t=T(d);e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.25);return sum(np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t*1.002) for m in ms)*e/len(ms)
def pluck(m):
    t=T(.35);return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(4*np.pi*f(m)*t))*np.exp(-t*10)
cut,op=tl[6][0],tl[6][0]+.5
dark=[[45,57,60,64],[41,53,57,60]];light=[[48,60,64,67],[43,55,59,62],[45,57,60,64],[41,53,57,60]]
t=0;k=0
while t<52.1667:
    if t<cut: ch=dark[(k//8)%2]
    else: ch=light[(int((t-op)/beat)//4)%4 if t>=op else 1]
    sil=cut-.05<=t<cut+.5
    if not sil:
        on=t<cut or t>=op
        if on: add(t,kick,.55);add(t+.3,hat,.05);add(t+.15,hat,.02)
        add(t,pluck(ch[1+k%3]+12),.13 if t<cut else .18);add(t+.3,pluck(ch[1+(k+1)%3]+12),.09)
        if t<cut and k%4==0: add(t,pad(ch,min(beat*4,cut-t)),.2)
        if t>=op and round((t-op)/beat)%4==0: add(t,pad(ch,beat*4),.24)
    nt=t+beat
    if t<op<=nt+1e-6: nt=op
    t=nt;k+=1
for a,b in tl[1:]:
    n=rng.normal(size=int(.25*sr));n=np.convolve(n,np.ones(12)/12,'same')*np.sin(np.linspace(0,np.pi,len(n)));add(a-.15,n,.25)
o[int(cut*sr):int((cut+.5)*sr)]*=np.linspace(.5,0,int(.5*sr))[:int((cut+.5)*sr)-int(cut*sr)]
o[-int(.8*sr):]*=np.linspace(1,0,int(.8*sr));o/=np.abs(o).max()*1.1;sf.write(sys.argv[2],o,sr)
