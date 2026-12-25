import numpy as np,soundfile as sf,json
D='/tmp/claude-0/s/267808636322/scratchpad/tts/'
F="tk5/r01_0_105 tk5/r02_0_105 tk5/r03_0_105 tk6/r04_0_100 tk5/r05_0_105 tk5/r06_0_105 tk5/r07_0_105 tk5/r08_0_105 tk5/r09_0_114 tk5/r10_0_105".split()
A=[];sr=24000
for f in F:
    a,sr=sf.read(D+f+'.wav');A.append(a*(0.09/np.sqrt(np.mean(a[np.abs(a)>.01]**2))))
gap=.2;T=np.ceil((sum(map(len,A))/sr+gap*10+.7)*30)/30;out=np.zeros(int(T*sr)+sr);t=0;tl=[]
for a in A:
    d=len(a)/sr+gap;s=int((t+gap/2)*sr);out[s:s+len(a)]+=a;tl.append([round(t,3),round(t+d,3)]);t+=d
tl[-1][1]=round(float(T),4);out=out[:int(T*sr)];sf.write('narr.wav',out/max(1,np.abs(out).max()*1.02),sr);json.dump(tl,open('tl.json','w'));print(T,'CTA',tl[-1][0]/T,[round(b-a,1) for a,b in tl])
