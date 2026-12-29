from PIL import Image,ImageDraw,ImageFont
B='/tmp/claude-0/s/341734460906/scratchpad/b/'
import glob
F=lambda s,b=1:ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0] if b else glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True)[0],s)
W,H=970,2050
def base():
    im=Image.new('RGB',(W,H),(12,14,22));d=ImageDraw.Draw(im);d.text((60,50),'23:47',font=F(46),fill='white');d.rounded_rectangle((W-140,58,W-60,96),8,outline='white',width=5);d.rectangle((W-132,66,W-112,88),fill=(255,70,60));return im,d
im,d=base();d.rounded_rectangle((40,170,W-40,1560),50,fill=(245,245,248));d.rounded_rectangle((40,170,W-40,390),50,fill=(226,40,40));d.text((W/2,282),'NOVO PEDIDO',font=F(84),fill='white',anchor='mm')
d.text((90,450),'CLIENTE',font=F(42),fill=(130,130,140));d.text((90,515),'Antônio Ramos',font=F(88),fill=(15,15,20));d.line((90,680,W-90,680),fill=(210,210,215),width=4)
d.text((90,720),'ENTREGAR EM',font=F(42),fill=(130,130,140));d.text((90,785),'Rua das Acácias, 33',font=F(62),fill=(15,15,20));d.line((90,920,W-90,920),fill=(210,210,215),width=4)
d.text((90,960),'OBSERVAÇÃO',font=F(42),fill=(130,130,140));d.rounded_rectangle((80,1035,W-80,1480),30,fill=(255,236,170));d.multiline_text((125,1085),'Vem logo, filho.\nNão conta pra\ntua mãe.',font=F(78),fill=(15,15,20),spacing=34)
d.rounded_rectangle((40,1640,W-40,1840),100,fill=(40,190,100));d.text((W/2,1740),'ACEITAR',font=F(84),fill='white',anchor='mm');im.save(B+'t1.png')
for k in(0,1):
    im,d=base();d.rounded_rectangle((0,150,W,370),0,fill=(26,30,44));d.ellipse((50,185,200,335),fill=(90,95,115));d.text((125,258),'A',font=F(90),fill='white',anchor='mm');d.text((235,200),'Antônio Ramos',font=F(60),fill='white');d.text((235,285),'online' if k else 'digitando...',font=F(42,0),fill=(70,220,130))
    d.rounded_rectangle((210,470,W-90,630),40,fill=(20,95,75));d.text((255,515),'Cheguei. Quem é?',font=F(56),fill='white')
    if k:d.rounded_rectangle((50,730,800,1200),40,fill=(42,47,66));d.multiline_text((100,780),'Tá frio aí\nfora, Davi.\nEntra.',font=F(100),fill='white',spacing=30)
    else:
        d.rounded_rectangle((50,730,330,860),60,fill=(42,47,66));[d.ellipse((110+i*60,780,142+i*60,812),fill=(170,175,190)) for i in range(3)]
    im.save(B+f't{2+k}.png')
