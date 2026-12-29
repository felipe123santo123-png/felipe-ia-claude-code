# upscale + interpolacao vem do ffmpeg; aqui: chuva, legenda, barras e final
import sys,subprocess,numpy as np,glob,random,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B='/tmp/claude-0/s/341734460906/scratchpad/b/';W,H=1080,1920
D=[4.2,4.4,3.2,3.8,3.4,3.2,3.6,4.0,3.0,4.8,2.6];n=int(sys.argv[1]);dur=D[n-1];NF=round(dur*30);F=ImageFont.truetype(B+'lilita.ttf',84);G=ImageFont.truetype(B+'lilita.ttf',150)
L={1:[(0,1.9,'RECEBI UM PEDIDO DO MEU PAI','w'),(1.9,9,'ELE MORREU HÁ 5 ANOS','r')],2:[(0,1.7,'E AINDA TINHA','w'),(1.7,9,'UM RECADO PRA MIM','y')],3:[(0,9,'EU FUI MESMO ASSIM','w')],4:[(0,1.7,'A CASA TAVA VAZIA','w'),(1.7,9,'DESDE O ENTERRO','r')],5:[(0,1.0,'MANDEI MENSAGEM...','w')],6:[(1.7,9,'QUEM TÁ AÍ?!','y')],7:[],8:[(1.6,9,'VOCÊ DEMOROU, DAVI','b')],9:[(1.3,9,'...PAI?','y')],10:[(0.3,2.2,'NÃO ERA O MEU PAI','w'),(2.3,9,'ELE TINHA A MINHA CICATRIZ','r')],11:[]}
CO=dict(w='white',y=(255,217,26),r=(255,70,60),b=(120,190,255));ch={1:260,3:240,4:260,6:240,7:140}.get(n,0);random.seed(n);go=[(random.uniform(-200,W+200),random.uniform(0,H),random.uniform(.5,1.4)) for _ in range(ch)]
if n<11:
    p=subprocess.run(['ffmpeg','-loglevel','error','-framerate','10','-i',f'{B}fr/c{n}/%03d.png','-vf',f'tpad=stop_mode=clone:stop_duration=0.5,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none,scale={W}:{H}:flags=lanczos,unsharp=5:5:.5,noise=alls=5:allf=t','-frames:v',str(NF),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE).stdout
yy,xx=np.mgrid[0:H,0:W];SR=[np.asarray(Image.open(q).convert('RGB').resize((W,H),Image.LANCZOS)) for q in sorted(glob.glob(f'{B}fr/c{n}/*.png'))] if n<11 else []
bl=lambda a:a[::4,::4].mean(2).reshape(H//4//10,10,W//4//10,10).mean((1,3))
RP=[np.abs(bl(SR[j].astype('f4'))-bl(SR[j+1].astype('f4'))).max()>13 for j in range(len(SR)-1)]+[False]
LUT=(255*(np.arange(256)/255)**.80).astype('f4')
vi=(1-.24*np.clip(((xx/W-.5)**2*1.5+(yy/H-.47)**2*1.8)*2,0,1))[...,None].astype('f4')
o=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',f'{B}s{n}.mp4'],stdin=subprocess.PIPE)
last=None
for i in range(NF):
    t=i/30
    if n==11:im=Image.new('RGB',(W,H),(6,6,10));d=ImageDraw.Draw(im)
    else:
        k=i*W*H*3;a=np.frombuffer(p[k:k+W*H*3],'u1') if len(p)>=k+W*H*3 else last;last=a;j=min(i//3,len(SR)-1);a=SR[j] if RP[j] and n in(1,5,6,9,10) else a;im=Image.fromarray((LUT[a.reshape(H,W,3)]*vi).astype('u1'))
    if ch:
        c=Image.new('L',(W,H),0);d=ImageDraw.Draw(c)
        for x,y,q in go:
            Y=(y+t*2600*q)%(H+200)-100;X=x-(Y*.10);d.line((X,Y,X-9*q,Y+88*q),fill=int(75*q),width=2 if q<1.1 else 3)
        im.paste((190,210,240),(0,0),c.filter(ImageFilter.GaussianBlur(1)))
        if n==4 and .0<t<.35:im=Image.blend(im,Image.new('RGB',(W,H),(200,215,255)),.55*(1-t/.35)*(1 if i%4<3 else .3))
    d=ImageDraw.Draw(im)
    if n==11:
        z=min(1,t/.25);d.text((W/2,640),'O ENTREGADOR',font=ImageFont.truetype(B+'lilita.ttf',132),fill='white',anchor='mm')
        if t>.35:d.text((W/2,900),'QUEM É ELE?',font=ImageFont.truetype(B+'lilita.ttf',172),fill=(255,70,60),anchor='mm')
        if t>.8:d.text((W/2,1120),'COMENTA TUA TEORIA',font=F,fill=(255,217,26),anchor='mm')
    for a0,a1,s,co in L[n]:
        if a0<=t<a1:
            z=.8+.2*min(1,(t-a0)/.1);f=ImageFont.truetype(B+'lilita.ttf',int(92*z));ls=[s]
            if f.getlength(s)>900:
                w=s.split();m=min(range(1,len(w)),key=lambda q:abs(len(' '.join(w[:q]))-len(' '.join(w[q:]))));ls=[' '.join(w[:m]),' '.join(w[m:])]
            for j,l in enumerate(ls):d.text((W/2,{2:235,3:560}.get(n,1420)+j*100),l,font=f,fill=CO[co],anchor='mm',stroke_width=9,stroke_fill=(8,8,12))
    o.stdin.write(im.tobytes())
o.stdin.close();o.wait();print(n,'ok',NF)
