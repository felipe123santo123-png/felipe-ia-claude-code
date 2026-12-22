import numpy as np,soundfile as sf,json
F="01_0_112 02_0_112 03_0_112 04_0_105 05_3_100 06_0_112 07_0_112 08_0_112 09_0_112 10_4_100".split()
A=[];sr=24000
for f in F:
    a,sr=sf.read(f'tk/{f}.wav');A.append(a*(0.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2))))
T=45.0;gap=(T-sum(map(len,A))/sr)/10;out=np.zeros(int(T*sr)+sr);t=0;tl=[]
for a in A:
    d=len(a)/sr+gap;s=int((t+gap/2)*sr);out[s:s+len(a)]+=a;tl.append([round(t,3),round(t+d,3)]);t+=d
tl[-1][1]=T;out=out[:int(T*sr)];sf.write('fem/narr.wav',out/max(1,np.abs(out).max()*1.02),sr);json.dump(tl,open('fem/tl.json','w'))
print('gap',round(gap,2),'CTA',tl[-1][0],round(tl[-1][0]/T*100,1),'%',[round(b-a,1) for a,b in tl])
