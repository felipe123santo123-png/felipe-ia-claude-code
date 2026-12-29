from ep import *
def c1():
    mundo((.02,.05,.13),.3);d=davi();chuva_luz();l=luz('AREA',(.1,-2.6,-2.6),(0,-.5,-.1),46,(.5,.72,1),1.3);luz('AREA',(2.6,-4.5,1.2),(0,0,0),60,(1,.6,.35),2);bokeh(26,12,17,6,-6,8,QU+FR);c=camera((.5,-7.6,-.6),(0,0,-.5),75,1.6)
    def u(t):
        k=rp(t,1.3,1.75);d.expr(ab=.10*rp(t,1.6,2)+.04*S(t*3)*k,olhar=(.02,mx(-.42,-.30,k)),pal=max(mx(.42,.92,k)-pisca(t,[.7,1.35]),-.1),inf=.6,sob=mx(-.1,.9,k),brava=.35*(1-k));d.h.rotation_euler=(mx(.20,.12,k)+.01*S(t*2),0,.08+.03*S(t*1.1));l.data.energy=46+8*S(t*9)*(t<1.5)
        c.location=(.5-.05*t,-7.6+.42*t,-.6);mira(c,(0,0,-.38+.02*S(t*2)))
    return u
def c2():
    mundo((.02,.05,.13),.3);cel(B+'t1.png');bpy.data.objects['tela'].data.materials[0]=tex('t1b',B+'t1.png',1.25);bokeh(34,8,13,6,-9,9,QU+FR,6);luz('AREA',(-4,-3,3),(0,0,0),60,(.3,.55,1),2);c=camera((.6,-7.6,0),(0,0,0),50,1.2)
    def u(t):
        k=rp(t,1.5,2.0);z=mx(.1,.45,k);c.location=(mx(.7,.0,k)+.03*S(t*7),mx(-8.2,-5.9,k)+.1*t,z);mira(c,(0,0,z),.05*(1-k))
    return u
def c3():
    mundo((.02,.045,.12),.8);rua();[luz('SPOT',(x,-2,5),(0,40,0),40000,(1,.9,.7),.3) for x in(0,)];p=mat('gu',(.01,.01,.012),.3,coat=.5);n=vazio('moto');tubo('gui',[[(-3.4,1.8,4.0),(-2.2,2.6,4.35),(0,3,4.2),(2.2,2.6,4.35),(3.4,1.8,4.0)]],.13,p,n);[tubo('man',[[(q*3.5,1.7,4.0),(q*2.5,2.35,4.3)]],.23,mat('bo',(.02,.02,.02),.7),n) for q in(-1,1)];esfera('pa',.62,p,n,loc=(0,3.2,4.35),sc=(1.2,.6,.7));x=quad('cel',1.0,2.0,tex('t',B+'t1.png',1.3),loc=(0,2.75,5.2),rot=(-.35,0,0));x.parent=n;caixa('cp',(1.12,.1,2.12),p,n,.05,loc=(0,2.83,5.2),rot=(-.35,0,0))
    sp=[o for o in bpy.data.objects if o.type=='LIGHT' and o.data.type=='SPOT'][0];sp.data.spot_size=1.1;c=camera((0,-1.6,7.4),(0,30,5),24)
    def u(t):
        y=20*t;n.location=(0,y,.05*S(t*21));n.rotation_euler=(0,.05*S(t*1.6),0);sp.location=(0,y+4,4.6);c.location=(.1*S(t*1.6),y-1.6,7.5+.06*S(t*17));mira(c,(.4*S(t*1.6),y+30,6),.05*S(t*1.6))
    return u
def c4():
    mundo((.03,.06,.15),.7);e=casa();luz('AREA',(-9,-16,20),(0,0,8),5200,(.25,.45,1),5);luz('AREA',(9,-9,16),(2,0,10),900,(1,.5,.2),2);d=davi();d.r.scale=(1.35,)*3;d.r.location=(-.5,-14,7.2);d.r.rotation_euler=(0,0,math.pi);d.expr();q=mat('fr',(1,.5,.15),emi=14);caixa('fr',(6.2,.05,.12),q,None,0,loc=(0,-.32,.62));luz('AREA',(0,-1.2,.8),(0,-6,0),420,(1,.5,.15),3);c=camera((1.6,-34,10.5),(0,0,10.5),45)
    def u(t):c.location=(1.8-.25*t,-34+1.5*t,10.3);mira(c,(0,0,10.6));d.h.rotation_euler=(-.10*rp(t,1,2),0,.12*S(t*.9))
    return u
def c5():
    mundo((.02,.05,.13),.3);cel(B+'t2.png');o=bpy.data.objects['tela'];m1=o.data.materials[0];m2=tex('t3',B+'t3.png');bokeh(30,8,13,6,-9,9,QU,6,3);luz('AREA',(-4,-3,3),(0,0,0),60,(.3,.55,1),2);c=camera((0,-5.4,.7),(0,0,.7),50,1.2)
    def u(t):
        k=t>1.0;o.data.materials[0]=m2 if k else m1;tr=.05*S(t*60)*(1-rp(t,1,1.45)) if k else 0;c.location=(.15+tr,-5.6+.32*t-.35*rp(t,1,1.3),.55);mira(c,(tr,0,.52),-.04)
    return u
def c6():
    mundo((.02,.05,.13),.3);d=davi();chuva_luz();l=luz('AREA',(.6,-5,-.6),(0,0,-.2),55,(1,.55,.25),2);bokeh(26,12,17,6,-6,8,QU+FR,4,5);c=camera((-.3,-6.6,-.35),(0,0,-.35),75,1.6)
    def u(t):
        a=mx(mx(-.5,.45,rp(t,.3,.9)),0,rp(t,1.35,1.7));f=rp(t,1.7,1.85)*(1-rp(t,2.6,2.8));d.expr(ab=f*(.35+.3*abs(S(t*11))),olhar=(a*.8,0),pal=.95-pisca(t,[.35,1.4]),inf=.65,sob=.9,brava=-.4);d.h.rotation_euler=(-.02+.02*S(t*8)*f,0,a*.8);c.location=(-.3+.02*S(t*13),-6.6+.25*t,-.35+.02*S(t*11));mira(c,(0,0,-.28))
    return u
def c7():
    mundo((.03,.06,.15),.5);e=casa();luz('AREA',(-9,-16,20),(0,0,8),3600,(.25,.45,1),5);luz('AREA',(-1,9,10),(0,-8,3),16000,(1,.45,.12),7);malha('fu',[(-30,16,0),(30,16,0),(30,16,40),(-30,16,40)],[(0,1,2,3)],mat('fu',(1,.42,.1),emi=.45),liso=False);pt=mat('pt',(.16,.035,.02),.75);caixa('cad',(5.4,1,6.4),pt,None,.5,loc=(1.3,9,3.2));[caixa('br',(1.1,3,3.4),pt,None,.4,loc=(1.3+q*3,10.5,1.7)) for q in(-1,1)];v=Pessoa('p2',velho=1,sem=7);v.jaqueta(c=(.035,.045,.06),capuz=False);v.expr();v.r.scale=(1.35,)*3;v.r.rotation_euler=(0,0,math.pi);v.r.location=(1.3,10.6,9.0);c=camera((2.2,-17,7.5),(0,0,9),38)
    def u(t):e.rotation_euler=(0,0,.04+1.25*rp(t,.6,3.2)+.012*S(t*23)*(t>.6));c.location=(2.2-.3*t,-18+1.1*t,7.2);mira(c,(.2,0,9))
    return u
def velho(d=1):
    v=Pessoa('pai',velho=1,sem=7);v.jaqueta(c=(.035,.045,.06),detalhe=(.5,.4,.2),capuz=False);return v
def c8():
    mundo((.05,.03,.02),.3);interior();v=velho();v.r.location=(0,5.5,.0);v.r.rotation_euler=(0,0,math.pi);v.expr(pal=.5);ps=mat('pol',(.16,.035,.02),.75,bump=.5,bs=4);caixa('enc',(3.7,.8,6),ps,None,.35,loc=(0,4.3,-4.55));[caixa('br',(.8,3,2.6),ps,None,.3,loc=(q*2.1,6,-5)) for q in(-1,1)];luz('AREA',(4,9,4),(0,5,0),900,(1,.6,.25),1.2);luz('AREA',(-4,8,3),(0,5,0),160,(1,.5,.2),1);luz('AREA',(-3,-6,3),(0,5,-1),420,(.25,.45,1),4);luz('POINT',(1.9,7.6,4.6),(0,0,0),260,(1,.6,.25),.4);c=camera((.6,-12,.2),(0,5,-.5),45,2.8)
    def u(t):c.location=(.9-.2*t,-10.5+1.05*t,.3);mira(c,(.25,6,-.2));v.h.rotation_euler=(.05,0,-.22*rp(t,1.6,2.4))
    return u
def c9():
    mundo((.05,.03,.02),.3);d=davi();luz('AREA',(2.4,-4,1.4),(0,0,0),200,(1,.55,.22),1.6);luz('AREA',(-3.4,.4,2),(0,0,0),190,(.2,.42,1),2);luz('AREA',(0,3.5,2.6),(0,0,.2),260,(.35,.6,1),1.5);bokeh(16,12,17,6,-6,8,FR,3,6);g=esfera('lag',.035,mat('lag',(.75,.85,.95),.04,coat=1,emi=.25),d.h,nu=20,nv=14,sc=(.75,.45,1.5));c=camera((.1,-5.2,-.15),(0,0,-.15),75,1.6)
    def u(t):
        f=rp(t,1.3,1.5)*(1-rp(t,1.75,2.1));d.expr(ab=.05+f*.4,sor=-.15,olhar=(.02+.02*S(t*9),.03),pal=.86-pisca(t,[.9]),inf=.5,sob=.9,brava=-.6);d.h.rotation_euler=(0,.03,.05);q=rp(t,.5,2.6);X,Z=.33+.05*q,mx(-.14,-.46,q);w=d.P[d.P[:,1]<0];w=w[np.argmin((w[:,0]-X)**2+(w[:,2]-Z)**2)];g.location=(X,w[1]-.004,Z);c.location=(.1,-5.4+.3*t,-.12);mira(c,(0,0,-.14))
    return u
def c10():
    mundo((.05,.03,.02),.3);interior();v=velho();l=luz('AREA',(2.8,-3.6,1.6),(0,0,0),240,(1,.6,.28),1.4);luz('AREA',(-3.2,1.5,2.4),(0,0,0),260,(1,.45,.15),1.5);luz('AREA',(-3.4,-2.4,.6),(0,0,0),90,(.2,.42,1),2);c=camera((0,-7.6,-.3),(0,0,-.4),70,1.8)
    def u(t):
        k=rp(t,.1,1.5);v.r.rotation_euler=(0,0,mx(2.9,-.34,k));z=rp(t,1.9,2.4);s=rp(t,2.7,3.5);v.expr(sor=.55*s,olhar=(mx(-.3,.20,k),0),pal=.62-pisca(t,[1.7]),inf=.5,sob=.1,brava=.3);v.h.rotation_euler=(.02,0,mx(-.3,-.02,k));p=v.r.matrix_world;x=mx(0,.12,z);c.location=(x,mx(-7.6,-5.2,z)+.04*t,mx(-.35,-.22,z));mira(c,(mx(0,-.02,z),0,mx(-.4,-.20,z)))
    return u
D=dict(c1=4.2,c2=4.4,c3=3.2,c4=3.8,c5=3.4,c6=3.2,c7=3.6,c8=4.0,c9=3.0,c10=4.8);FPS=10
if __name__=='__main__':
    modo=sys.argv[1]
    for n in(sys.argv[2:] or D):
        s=reset(540,960,8 if modo=='prova' else 12);s.render.threads_mode='FIXED';s.render.threads=4;u=globals()[n]()
        T=[D[n]*q for q in(.2,.85)] if modo=='prova' else [i/FPS for i in range(round(D[n]*FPS))]
        a=time.time()
        for i,t in enumerate(T):
            f=B+(f'prova/{n}_{i}.png' if modo=='prova' else f'fr/{n}/{i:03d}.png')
            if modo!='prova' and os.path.exists(f):continue
            u(t);s.render.filepath=f;bpy.ops.render.render(write_still=True)
        print(n,'OK',round((time.time()-a)/len(T),1),'s/quadro',flush=True)
