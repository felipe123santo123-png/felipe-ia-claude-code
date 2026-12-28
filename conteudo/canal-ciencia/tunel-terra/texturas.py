# Texturas geradas por ruido: corte da Terra e parede de rocha
import numpy as np
from PIL import Image
rng=np.random.default_rng(5)
def noise(h,w,fh,fw,wrap=True):
    g=rng.random((fh,fw)).astype('f4')
    if wrap:g=np.concatenate([g,g[:1]],0);g=np.concatenate([g,g[:,:1]],1)
    y=np.linspace(0,g.shape[0]-1,h,endpoint=False);x=np.linspace(0,g.shape[1]-1,w,endpoint=False);a=y.astype(int);b=x.astype(int);u=y-a;v=x-b;u=(u*u*(3-2*u))[:,None];v=(v*v*(3-2*v))[None]
    return (g[a][:,b]*(1-u)+g[a+1][:,b]*u)*(1-v)+(g[a][:,b+1]*(1-u)+g[a+1][:,b+1]*u)*v
def fbm(h,w,fh,fw,o=6):
    s=0;A=.5;t=0
    for i in range(o):s=s+A*noise(h,w,fh*2**i,fw*2**i);t+=A;A*=.55
    return s/t
# corte da Terra (coordenadas polares)
n=1500;c=n/2;R=n/2-30;Y,X=np.mgrid[0:n,0:n].astype('f4');d=np.hypot(X-c,Y-c)/R;an=(np.arctan2(Y-c,X-c)/(2*np.pi))%1
P=fbm(512,2048,7,20,6);Q=fbm(512,2048,14,60,5);pi=np.clip((d*480).astype(int),0,511);ai=(an*2048).astype(int)%2048
p=P[pi,ai];q=Q[pi,ai];p=.5+(p-.5)*np.clip((d-.05)/.35,0,1);dd=d+(p-.5)*.035*(d<.97)
st=[(0,(255,252,225)),(.185,(255,240,170)),(.196,(255,205,80)),(.35,(255,170,40)),(.535,(247,120,20)),(.552,(196,52,22)),(.75,(158,36,24)),(.885,(118,30,28)),(.9,(100,36,34)),(.97,(72,34,36)),(.982,(60,40,38)),(1.2,(60,40,38))]
rgb=np.stack([np.interp(dd,[s[0] for s in st],[s[1][k] for s in st]) for k in range(3)],-1)
rgb*=(.72+.62*p)[...,None];cr=np.clip((np.abs(q-.5)<.02)*1.,0,1)*((d>.56)&(d<.95));rgb+=cr[...,None]*np.array([90,35,5])
rgb*=(1-.28*np.clip((d-.55)/.45,0,1))[...,None]
al=np.clip((1-d)*R,0,1);Image.fromarray(np.dstack([np.clip(rgb,0,255),al*255]).astype('u1')).save('terra.png')
# rocha: cinza, ladrilhavel na vertical
a=fbm(1600,540,10,4,6);b=fbm(1600,540,26,7,5);k=np.clip(1-np.abs(b-.5)*16,0,1)**2
gx=np.roll(a,-2,0)-np.roll(a,2,0)+np.roll(a,-2,1)-np.roll(a,2,1);z=np.clip(.62*a+.28+gx*2.2-k*.28,0,1)
Image.fromarray((z*255).astype('u1')).convert('RGB').save('rocha.jpg',quality=88)
