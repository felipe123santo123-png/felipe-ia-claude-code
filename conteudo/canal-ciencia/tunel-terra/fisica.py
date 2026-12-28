# Queda por um tunel de polo a polo, sem ar, com a densidade real da Terra (modelo PREM, 1981)
import numpy as np,json
R=6371.;G=6.6743e-11
L=[(1221.5,[13.0885,0,-8.8381]),(3480,[12.5815,-1.2638,-3.6426,-5.5281]),(3630,[7.9565,-6.4761,5.5283,-3.0807]),(5701,[7.9565,-6.4761,5.5283,-3.0807]),(5771,[5.3197,-1.4836]),(5971,[11.2494,-8.0298]),(6151,[7.1089,-3.8045]),(6346.6,[2.691,.6924]),(6356,[2.9]),(6368,[2.6]),(6371,[1.02])]
r=np.arange(0,R+.5,.5);rho=np.array([np.polyval(next(p for a,p in L if x<=a)[::-1],x/R)*1000 for x in r])
f=4*np.pi*(r*1e3)**2*rho;M=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2*500)]);g=np.zeros_like(r);g[1:]=G*M[1:]/(r[1:]*1e3)**2
x,v,t=R*1e3,0.,0.;dt=.1;T=[]
a=lambda x:-np.sign(x)*np.interp(abs(x)/1e3,r,g)
n=0
while True:
    if n%100==0:T.append([round(t,1),round(R-x/1e3,1),round(-v*3.6)])
    v+=a(x)*dt/2;x+=v*dt;v+=a(x)*dt/2;t+=dt;n+=1
    if v>=0:break
T.append([round(t,1),round(R-x/1e3,1),0])
json.dump({'T':T,'g':[[float(q),round(float(np.interp(q,r,g)),2)] for q in range(0,6372,100)]},open('fisica.json','w'))
print('massa',M[-1],'g sup',g[-1],'total min',t/60)
for q in (10,60,300,600,900,1140):print(q,min(T,key=lambda k:abs(k[0]-q)))
print('max',max(k[2] for k in T),'prof',T[-1])
