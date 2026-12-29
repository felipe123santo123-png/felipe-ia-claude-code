import sys,os,time;B='/tmp/claude-0/s/341734460906/scratchpad/b/';sys.path.insert(0,B)
from lib import *
from PIL import Image,ImageDraw,ImageFont
FP='/home/user/felipe-ia-claude-code/conteudo/golpes/video-1-fonte/'
FPS=12;S=math.sin;io=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)));rp=lambda t,a,b:io((t-a)/(b-a));mx=lambda a,b,p:a+(b-a)*p
pisca=lambda t,L:max([0]+[1-abs(t-a)/.13 for a in L if abs(t-a)<.13])
def tex(n,png,emi=3):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(png);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=emi;b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=.12;return M
def quad(n,w,h,ma,**k):
    o=malha(n,[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],ma,liso=False,**k);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])];return o
def bokeh(n,y0,y1,X,z0,z1,cs,e=5,sd=1):
    random.seed(sd)
    for i in range(n):esfera('bk',random.uniform(.10,.26),mat('bk',random.choice(cs),emi=random.uniform(.5,1)*e),nu=12,nv=8,loc=(random.uniform(-X,X),random.uniform(y0,y1),random.uniform(z0,z1)))
QU=[(1,.42,.10),(1,.65,.28),(1,.3,.08)];FR=[(.15,.4,1),(.3,.6,1)]
def chuva_luz(q=1):
    luz('AREA',(-3.6,-.4,2.2),(0,0,0),230*q,(.18,.40,1),2);luz('AREA',(-1.4,3.4,2.8),(0,0,.2),420*q,(.35,.6,1),1.5);luz('AREA',(3.2,1.5,2),(0,0,0),190*q,(1,.45,.15),1)
def davi(**k):d=Pessoa('davi');d.jaqueta(mochila=True,**k);return d
def cel(p):
    # celular preso no suporte da moto
    pr=mat('pr',(.01,.01,.012),.25,coat=.6);caixa('cel',(2.1,.18,4.3),pr,None,.09);quad('tela',1.94,4.1,tex('tl',p),loc=(0,-.101,0))
def rua(n=16,sd=2):
    random.seed(sd);as_=mat('asf',(.012,.013,.016),.16,bump=.5,bs=3);malha('ch',[(-60,-40,0),(60,-40,0),(60,400,0),(-60,400,0)],[(0,1,2,3)],as_,liso=False)
    fx=mat('fx',(.7,.55,.1),.5);[caixa('f',(.35,5,.02),fx,None,0,loc=(0,i*12,.02)) for i in range(30)]
    jl=[mat('jl',c,emi=e) for c,e in(((1,.55,.18),5),((1,.4,.1),3),((.25,.5,1),2.5))];ap=mat('ap',(.01,.012,.02),.3)
    for i in range(n):
        for q in(-1,1):
            h=random.uniform(13,24);w=random.uniform(9,12);cor=random.choice([(.16,.07,.05),(.07,.09,.13),(.15,.11,.06),(.05,.10,.09)]);x=q*(15+random.uniform(0,2));y=i*12+4
            caixa('cs',(10,w,h),mat('cs',cor,.8,bump=.3,bs=2),None,.1,loc=(x,y,h/2));caixa('tt',(11.4,w+1,.7),mat('tt',(.09,.03,.02),.8),None,.05,loc=(x,y,h+.3))
            for k in range(2):
                for a in(-1,1):caixa('jn',(.2,2.2,2.8),random.choice(jl) if random.random()<.45 else ap,None,.04,loc=(x-q*5.05,y+a*w*.24,5+k*7))
        if i%2:
            for q in(-1,1):tubo('po',[[(q*8.6,i*12,0),(q*8.6,i*12,14),(q*8.4,i*12,16.5),(q*6,i*12,17)]],.16,ap,None);esfera('la',.45,mat('la',(1,.62,.25),emi=28),loc=(q*5.9,i*12,16.8),nu=16,nv=10);luz('POINT',(q*5.8,i*12,16),(0,0,0),2600,(1,.55,.2),.6)
def casa():
    pa=mat('pa',(.13,.12,.10),.9,bump=1,bs=1.6);md=mat('md',(.09,.035,.018),.55,bump=.8,bs=5)
    caixa('p1',(14,1,34),pa,None,.05,loc=(-10.4,0,17));caixa('p2',(14,1,34),pa,None,.05,loc=(10.4,0,17));caixa('p3',(8,1,18),pa,None,.05,loc=(0,0,27.4))
    malha('ch',[(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],mat('ch',(.02,.021,.025),.13,bump=.45,bs=1.4),liso=False)
    for x in(-3.6,3.6):caixa('ba',(.6,1.5,18.6),md,None,.08,loc=(x,-.1,9.3))
    caixa('ba',(7.8,1.5,.7),md,None,.08,loc=(0,-.1,18.6));caixa('dg',(9,3,.5),pa,None,.08,loc=(0,-1.6,.25))
    e=vazio('dob',None,(-3.3,0,0));caixa('porta',(6.6,.5,18),md,e,.06,loc=(3.3,0,9.2))
    for z in(4.5,9.7,14.6):
        for x in(1.75,4.85):caixa('alm',(2.3,.7,3.6),md,e,.18,loc=(x,0,z))
    esfera('mac',.3,mat('mac',(.8,.5,.15),.25,m=1),e,loc=(6,-.6,8.6))
    ft=ImageFont.truetype('/tmp/claude-0/s/341734460906/scratchpad/b/f.ttf',300);im=Image.new('RGB',(512,360),(14,22,60));dr=ImageDraw.Draw(im);dr.rectangle((14,14,497,345),outline=(230,230,235),width=10);dr.text((256,180),'33',font=ft,fill=(240,240,245),anchor='mm');im.save(B+'33.png');quad('n33',2.4,1.7,tex('n',B+'33.png',.55),loc=(5.6,-.56,13.2))
    return e
def interior():
    pa=mat('pa',(.17,.09,.05),.9,bump=.5,bs=2);malha('ch',[(-30,-30,-7),(30,-30,-7),(30,30,-7),(-30,30,-7)],[(0,1,2,3)],mat('chm',(.07,.03,.015),.3,bump=.4,bs=3),liso=False);caixa('fd',(40,1,40),pa,None,0,loc=(0,13,6))
    jm=mat('mo',(.2,.09,.03),.4);random.seed(3)
    for i,(x,z,w,h) in enumerate([(-5,3.4,2.2,2.8),(4.8,3.9,2.6,2),(5.4,.6,1.7,2.1),(-5.6,-.3,1.6,2)]):caixa('q',(w,.2,h),jm,None,.05,loc=(x,12.4,z));caixa('q2',(w-.4,.22,h-.4),mat('qf',(.35,.28,.18),.6),None,.02,loc=(x,12.36,z))
    esfera('lamp',.42,mat('lm',(1,.6,.22),emi=16),loc=(1.9,8,5.0),nu=20,nv=12);tubo('fio',[[(1.9,8,5.3),(1.9,8,9),(1.9,8,20)]],.04,jm)
