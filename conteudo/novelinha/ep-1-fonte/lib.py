import bpy,math,numpy as np,random
from mathutils import Vector,Euler
V=Vector
def reset(w=540,h=960,sp=32):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene
    s.render.engine='CYCLES';c=s.cycles;c.samples=sp;c.use_denoising=True;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.max_bounces=4;c.diffuse_bounces=1;c.glossy_bounces=2;c.transmission_bounces=4;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.use_persistent_data=True;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
    s.world=bpy.data.worlds.new('w');s.world.use_nodes=True;return s
def mundo(c,f):
    b=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'][0];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=f
def mat(n,c,r=.5,m=0,sss=0,emi=0,coat=0,bump=0,bs=60,vc=False,trans=0,sheen=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;t=M.node_tree;b=[x for x in t.nodes if x.type=='BSDF_PRINCIPLED'][0];I=b.inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=r;I['Metallic'].default_value=m
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.06
    if emi:I['Emission Color'].default_value=(*c,1);I['Emission Strength'].default_value=emi
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.05
    if trans:I['Transmission Weight'].default_value=trans;I['IOR'].default_value=1.34
    if sheen:I['Sheen Weight'].default_value=sheen
    if bump:
        n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=bs;n1.inputs['Detail'].default_value=3;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;t.links.new(n1.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],I['Normal'])
    if vc:a=t.nodes.new('ShaderNodeVertexColor');a.layer_name='c';t.links.new(a.outputs[0],I['Base Color'])
    return M
def obj(n,me,ma=None,pai=None,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1)):
    o=bpy.data.objects.new(n,me);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=sc
    if ma and me and hasattr(me,'materials'):me.materials.append(ma)
    if pai:o.parent=pai
    return o
def vazio(n,pai=None,loc=(0,0,0)):return obj(n,None,None,pai,loc)
def malha(n,v,f,ma,pai=None,liso=True,**k):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(x) for x in v],[],f);me.update()
    if liso:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return obj(n,me,ma,pai,**k)
def grade(nu,nv,wrap=True):
    F=[]
    for j in range(nv-1):
        for i in range(nu if wrap else nu-1):F.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    return F
def esfera(n,r,ma,pai=None,nu=48,nv=32,z0=0,z1=math.pi,**k):
    P=[(r*math.sin(a)*math.cos(b),r*math.sin(a)*math.sin(b),r*math.cos(a)) for a in np.linspace(z0+1e-4,z1-1e-4,nv) for b in np.linspace(0,2*math.pi,nu,endpoint=False)]
    return malha(n,P,[f[::-1] for f in grade(nu,nv)],ma,pai,**k)
def caixa(n,s,ma,pai=None,b=.03,**k):
    x,y,z=[a/2 for a in s];P=[(i*x,j*y,l*z) for i in(-1,1) for j in(-1,1) for l in(-1,1)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=malha(n,P,F,ma,pai,liso=False,**k)
    if b:m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=3
    return o
def tubo(n,L,r,ma,pai=None,raios=None,res=3,ciclo=False,**k):
    # L: lista de curvas (cada uma lista de pontos)
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=res;c.use_fill_caps=True;c.resolution_u=5
    for q,pts in enumerate(L):
        s=c.splines.new('NURBS');s.points.add(len(pts)-1);s.order_u=min(4,len(pts));s.use_endpoint_u=not ciclo;s.use_cyclic_u=ciclo
        for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=raios[i] if raios else 1
    return obj(n,c,ma,pai,**k)
def luz(t,loc,alvo,e,c=(1,1,1),tam=1):
    l=bpy.data.lights.new('l',t);l.energy=e;l.color=c
    if t=='AREA':l.size=tam
    elif t!='SUN':l.shadow_soft_size=tam
    o=obj('l',l,loc=loc);o.rotation_euler=(V(alvo)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,alvo,f=70,ab=None,foco=None):
    c=bpy.data.cameras.new('c');c.lens=f;c.sensor_fit='VERTICAL';c.sensor_height=36;o=obj('cam',c,loc=loc);bpy.context.scene.camera=o;mira(o,alvo)
    if ab:c.dof.use_dof=True;c.dof.aperture_fstop=ab;c.dof.focus_distance=foco or (V(alvo)-V(loc)).length
    return o
def mira(o,alvo,rol=0):q=(V(alvo)-o.location).to_track_quat('-Z','Y');o.rotation_euler=(q.to_matrix()@Euler((0,0,rol)).to_matrix()).to_euler()
G=lambda x,s:np.exp(-(x/s)**2)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Pessoa:
    """rosto olha para -Y. estilizado, original."""
    def __init__(s,nome,pele=(.42,.2,.105),cabelo='cachos',velho=0,sem=1,olho=(.10,.045,.015),pai=None):
        s.n=nome;s.velho=velho;random.seed(sem);s.r=vazio(nome,pai);s.h=vazio(nome+'h',s.r)
        NU,NV=220,170;a=np.linspace(1e-3,math.pi-1e-3,NV)[:,None];b=np.linspace(0,2*math.pi,NU,endpoint=False)[None,:]
        s.p=np.stack([np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)*np.ones_like(b)],-1).reshape(-1,3);s.pele=np.array(pele)
        P,C=s.forma(0,0);s.mp=mat(nome+'pele',pele,.42,sss=.18,bump=.06,bs=90,vc=True)
        s.cab=malha(nome+'cab',P,[f[::-1] for f in grade(NU,NV)],s.mp,s.h);at=s.cab.data.color_attributes.new('c','FLOAT_COLOR','POINT');at.data.foreach_set('color',np.c_[C,np.ones(len(C))].ravel())
        s.plana=mat(nome+'palp',tuple(np.array(pele)*.86),.4,sss=.15)
        br=mat('br',(.86,.84,.8),.12,coat=1,sss=.05);iris=mat('iris',olho,.25,coat=1);pup=mat('pup',(.002,.002,.002),.1,coat=1);s.ol=[];s.pa=[];s.pb=[]
        for q in(-1,1):
            e=vazio('e',s.h,(q*.3,-.62,.09));g=vazio('g',e);esfera('br',.2,br,g)
            for r0,r1,m in((.098,.203,iris),(.048,.2065,pup)):
                an=math.asin(r0/r1);esfera('i',r1,m,g,nu=40,nv=10,z1=an,rot=(math.pi/2,0,0))
            s.ol.append(g);pu=vazio('pu',e);pd=vazio('pd',e)
            esfera('pu',.222,s.plana,pu,z1=math.pi/2,nu=56,nv=24);esfera('pd',.219,s.plana,pd,z1=math.pi/2,nu=56,nv=24,rot=(math.pi,0,0));s.pa.append(pu);s.pb.append(pd)
            arc=[(.225*math.cos(t),.225*math.sin(t),0) for t in np.linspace(math.pi*1.08,math.pi*1.92,9)]
            tubo('cil',[arc],.013,mat('cil',(.008,.005,.004),.6),pu)
        hc=(.012,.007,.005) if not velho else (.5,.5,.52);s.mh=mat(nome+'cabelo',hc,.62,sheen=.15);s.so=[]
        for q in(-1,1):
            L=[]
            for i in range(110):
                u=random.random();x=.13+.34*u;z=.40+.085*math.sin(u*2.5)-.07*u+random.uniform(-.036,.036)*(1.15-u);y=-(.80-.33*x*x-.12*u)-.02
                L.append([(q*x,y,z),(q*(x+.035),y-.012,z+.02),(q*(x+.08),y+.018,z+.018-.03*u)])
            o=tubo('sob',L,.0105,s.mh,s.h,raios=[1,1,.3],res=1);s.so.append(o)
        for q in(-1,1):
            esfera('or',1,s.mp2(),s.h,loc=(q*.79,.05,.02),sc=(.07,.13,.2),rot=(0,q*.15,q*.35));tubo('or2',[[(0,-.1,-.14),(q*.05,-.11,.05),(q*.06,-.03,.2),(q*.05,.1,.15),(q*.02,.1,-.02)]],.03,s.mp2(),s.h,loc=(q*.81,.03,.02))
        if cabelo=='cachos':s.cachos()
        elif cabelo=='curto':s.curto()
        s.expr()
    def mp2(s):
        if not hasattr(s,'_m2'):s._m2=mat(s.n+'or',tuple(s.pele*.92),.45,sss=.2)
        return s._m2
    def forma(s,ab,sor):
        p=s.p.copy();x,y,z=p.T;f=sm(-y,.1,.7);X=x*.80;Y=y*.86;Z=z*1.04
        k=sm(-z,.05,1);X*=1-.27*k;Y=Y*(1-.10*k)-.10*k*f;Z-=.10*k
        X*=1+.05*G(z-.35,.35);d=np.zeros(len(x));ax=np.abs(X)
        d-=.13*G(ax-.30,.17)*G(Z-.09,.15)                     # orbita
        d+=.05*G(ax-.36,.2)*G(Z-.36,.09)                       # testa/sobrolho
        d+=.055*G(ax-.42,.17)*G(Z+.18,.17)                     # maca do rosto
        d+=.12*G(X,.075+.02*(Z<0))*sm(.32-Z,0,.42)*sm(Z+.36,0,.08) # nariz
        d+=.115*G(X,.095)*G(Z+.20,.085)+.05*G(ax-.095,.05)*G(Z+.235,.05)
        d+=.05*G(X,.16)*G(Z+.90,.14)                           # queixo
        zb=-.505+sor*.10*ax-.15*sor*0;L=.215+.05*sor
        m=G(X,L);d+=.05*m*G(Z-zb,.13);d+=.045*m*G(Z-(zb+.043),.036)*(1-.25*G(X,.03))+.055*m*G(Z-(zb-.055),.043);d-=.05*np.exp(-(X/L)**6)*G(Z-zb,.016)
        dz=np.where(Z<zb,-1,.25)*ab*.16*np.exp(-(X/(L*.95))**2)*np.exp(-((Z-zb)/.30)**2)
        dent=np.exp(-(X/(L*.8))**4)*G(Z-zb,.03+.05*ab)*sm(np.array(ab),.02,.12);d-=.24*dent
        if s.velho:d-=.012*np.abs(np.sin(Z*38+np.sin(X*6)*.6))*f*sm(Z,.38,.5)
        Y=Y-d*f;Z=Z+dz*f;P=np.stack([X,Y,Z],-1)
        C=np.repeat(s.pele[None],len(x),0);lab=np.exp(-(X/L)**4)*np.maximum(G(Z-(zb+.043),.04),G(Z-(zb-.055),.05))*f
        C=C*(1-.75*lab[:,None])+np.array([.36,.10,.075])*(.75*lab[:,None]);bo=(dent*f)[:,None];C=C*(1-np.clip(bo*1.2,0,1))+np.array([.02,.004,.004])*np.clip(bo*1.2,0,1)
        c=(.35*G(ax-.42,.16)*G(Z+.18,.14)*f)[:,None];C=C*(1-c)+np.array([.5,.13,.08])*c
        c=(.22*G(X,.1)*G(Z+.2,.08)*f)[:,None];C=C*(1-c)+np.array([.5,.14,.08])*c
        barba=(.32*f*sm(-Z,.52,.75)*sm(1.12+Z,0,.2)+.42*np.exp(-(X/.2)**4)*G(Z+.385,.04)*f)[:,None];C=C*(1-barba)+np.array([.03,.018,.014])*barba
        cou=(sm(Z+.55*Y+.05*np.sin(X*20),.42,.50)*sm(Y+.62+0*Z,0,.16)+0)[:,None]*(.9 if not s.velho else .3);cou=np.clip(cou,0,1);C=C*(1-cou)+np.array([.015,.009,.007])*cou
        u=(X-.40)*.55+(Z+.26)*.83;w=(X-.40)*.83-(Z+.26)*.55;ci=((.95 if not s.velho else 1)*np.exp(-(w/(.017 if not s.velho else .021))**2)*np.exp(-(u/.17)**6)*f)[:,None]
        C=C*(1-ci)+(np.array([.80,.40,.32]) if not s.velho else np.array([1,.42,.36]))*ci
        if s.velho:
            bb=(np.clip(sm(-Z,.30,.50)*(1-lab)+.9*np.exp(-(X/.24)**4)*G(Z+.385,.05),0,1)*f*sm(1.2+Z,0,.1)*(.5+.35*np.random.RandomState(1).rand(len(X))))[:,None];C=C*(1-bb)+np.array([.42,.42,.43])*bb
        return P,C
    def cachos(s):
        L=[];N=470;g=math.pi*(3-5**.5)
        for i in range(N):
            z=1-1.25*i/N;r=math.sqrt(max(0,1-z*z));t=g*i;x,y=r*math.cos(t),r*math.sin(t)
            lim=.52 if y<-.35 else (.28 if abs(x)>.6 and y<.25 else -.18)
            if s.velho:lim+=.16 if y<-.2 else 0
            if z<lim+random.uniform(-.05,.05):continue
            c=V((x*.82,y*.88,z*1.06));n=c.normalized();vol=1+.10*max(0,z);c=c*vol
            u=n.orthogonal().normalized();w=n.cross(u);R=random.uniform(.045,.078);f0=random.random()*6.28;tw=random.choice((-1,1));vo=random.uniform(1.5,2.2);inc=V((random.uniform(-.09,.09),-.09 if y<0 else .05,random.uniform(-.05,.05)))
            L.append([tuple(c+n*(.0+.17*k/11)+inc*(k/11)**2+(u*math.cos(f0+tw*vo*6.283*k/11)+w*math.sin(f0+tw*vo*6.283*k/11))*R*(1-.45*k/11)) for k in range(12)])
        for j in range(4):
            q=len(L)//4+1;tubo('cacho',L[j*q:(j+1)*q],.027,s.mh,s.h,raios=[1,1.1,1.1,1.05,1,1,.95,.9,.8,.65,.45,.2],res=2)
    def curto(s):
        L=[]
        for i in range(2600):
            z=random.uniform(-.2,1);t=random.random()*6.283;r=math.sqrt(1-z*z);x,y=r*math.cos(t),r*math.sin(t)
            if z<(.72 if y<-.3 else .05):continue
            c=V((x*.81,y*.875,z*1.05));n=c.normalized();L.append([tuple(c),tuple(c+n*.05+V((random.uniform(-.03,.03),.03,-.01))),tuple(c+n*.07+V((random.uniform(-.05,.05),.08,-.02)))])
        tubo('cur',L,.012,s.mh,s.h,raios=[1,.9,.2],res=1)
    def expr(s,ab=0,sor=0,olhar=(0,0),pal=.72,inf=.55,sob=0,brava=0):
        brava=-brava;s.P=None
        P,C=s.forma(ab,sor);s.P=P;s.cab.data.vertices.foreach_set('co',P.ravel());s.cab.data.color_attributes['c'].data.foreach_set('color',np.c_[C,np.ones(len(C))].astype('f4').ravel());s.cab.data.update()
        for i,q in enumerate((-1,1)):
            s.ol[i].rotation_euler=(-olhar[1],0,olhar[0]);s.pa[i].rotation_euler=(-(pal-.05)*.95+.0,q*(-.10+.18*brava),0);s.pb[i].rotation_euler=(inf*.95,q*.05,0)
            o=s.so[i];o.location=(0,-.01*sob,.09*sob);o.rotation_euler=(0,q*(.22*brava-.10*max(0,sob)),0);o.location.z+=(-.05*abs(brava))-(o.rotation_euler.y*q*-.3)*1
    def jaqueta(s,c=(.42,.012,.012),detalhe=(.7,.7,.72),mochila=False,capuz=True):
        m=mat('jaq',c,.6,bump=.55,bs=5);n=vazio('corpo',s.r)
        NU=96;R=[(-3.4,1.18,.80),(-2.7,1.22,.80),(-2.2,1.30,.78),(-1.85,1.26,.70),(-1.62,1.02,.60),(-1.46,.72,.52),(-1.34,.52,.47)];zz=np.linspace(R[0][0],R[-1][0],48);A=np.array(R);P=[]
        for z in zz:
            a,b=np.interp(z,A[:,0],A[:,1]),np.interp(z,A[:,0],A[:,2])
            for t in np.linspace(0,2*math.pi,NU,endpoint=False):
                w=.018*math.sin(5*t+z*7)+.014*math.sin(11*t-z*13);ct,st=math.cos(t),math.sin(t);P.append(((a+w)*abs(ct)**.86*np.sign(ct),(b+w)*st+.12,z))
        malha('tor',P,[f for f in grade(NU,48)],m,n)
        for q in(-1,1):
            for pts in([[(q*1.05,.12,-1.95),(q*1.42,.10,-2.4),(q*1.5,.02,-3.1),(q*1.46,-.12,-3.8)]]):tubo('man',[pts],.33,m,n,raios=[.95,1.05,1,.95],res=8)
        gola=[(.53*math.cos(t),.10+.50*math.sin(t),-1.27+.09*math.sin(t)) for t in np.linspace(-math.pi/2+.07,1.5*math.pi-.07,18)]
        tubo('gola',[gola],.115,m,n,res=6)
        if capuz:tubo('cap',[[(.62*math.cos(t),.30+.62*math.sin(t),-1.30-.12*math.cos(2*t)) for t in np.linspace(-.35,math.pi+.35,14)]],.23,m,n,res=8,raios=[.4]+[1]*12+[.4])
        tubo('zip',[[(0,-.40,-1.36),(0,-.47,-1.62),(0,-.60,-1.88),(0,-.685,-2.2),(0,-.70,-2.7),(0,-.70,-3.3)]],.022,mat('zip',detalhe,.25,m=1),n)
        esfera('pes',1,s.mp2(),n,loc=(0,.10,-1.12),sc=(.36,.36,.55))
        if mochila:
            k=mat('moc',(.012,.012,.014),.5,bump=.2,bs=30);caixa('box',(2.0,1.2,2.1),k,n,.1,loc=(0,1.45,-2.0))
            for q in(-1,1):tubo('al',[[(q*.62,.75,-1.35),(q*.60,.2,-1.36),(q*.62,-.42,-1.62),(q*.72,-.66,-2.2),(q*.9,-.4,-3.0)]],.085,k,n,res=4)
        s.corpo=n
