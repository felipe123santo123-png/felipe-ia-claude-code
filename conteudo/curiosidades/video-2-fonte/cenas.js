// emu: y = chao. dir 1 olha pra direita
const emu=(x,y,s,t,o={})=>{const r=o.run?S(t*(o.v||17)+(o.f||0)):0,q=o.run?Math.abs(CO(t*(o.v||17)+(o.f||0)))*22:0,n=o.n||0;
 const pe=(ox,a)=>g(ox,-210,1,P('M0 0L14 100L-6 200M-6 200L40 204M-6 200L22 184','none',13),a);
 return g(x,y-q,s,`<g transform="scale(${o.dir||1} 1)">${pe(-24,r*38)}${pe(26,-r*38)}`+P('M-170 -300Q-190 -400 -60 -420Q60 -440 120 -350Q140 -250 20 -215Q-120 -200 -170 -300Z','#8A6242',12)+P('M-165 -290L-215 -250L-172 -262L-200 -215L-130 -236M-90 -370L-110 -330M-30 -390L-50 -345M30 -380L10 -335M-60 -300L-80 -262M0 -310L-20 -268','none',9)
 +`<g transform="rotate(${n+S(t*5+(o.f||0))*4} 90 -350)">`+P('M95 -330Q150 -420 120 -560','none',50)+P('M95 -330Q150 -420 120 -560','none',28,'#6D8FB5')+C(128,-600,56,'#6A4A34',11)+P('M90 -645L70 -690M112 -655L108 -706M136 -655L150 -700','none',10)+(o.bico?P('M172 -625L262 -606L176 -598ZM176 -590L246 -568L166 -570Z','#FFB400',9):P('M174 -618L256 -594L172 -578Z','#FFB400',9))
 +C(138,-612,25,'#fff',7)+C(138+(o.ex??8),-612+(o.ey||0),10,K,0)+(o.brav?P('M112 -648L160 -630','none',10):'')+(o.cap?P('M66 -640Q70 -720 132 -716Q190 -710 186 -642ZM50 -640H214','#8E8B4F',10):'')+`</g></g>`)};
const VD='#8E8B4F';
const sol=(x,y,s,t,o={})=>pal(x,y,s,t,Object.assign({cap:1},o));
const mg=(x,y,s,o={})=>g(x,y,s,P('M0 20L-60 130M0 20L70 130M0 20V120','none',13)+R(-150,-26,170,46,8,'#5B5F6B',10)+R(20,-18,210,30,8,'#5B5F6B',10)+`<ellipse cx="-40" cy="-46" rx="62" ry="20" fill="#3E414B" stroke="${K}" stroke-width="9"/>`+(o.fogo?P('M240 -4L300 -50L290 -14L360 -4L290 12L304 46Z',YE,9,RE):''),o.r||0);
const chao=(c='#F2C879')=>`<rect x="-60" y="1700" width="1200" height="300" fill="${c}"/>`+P('M-60 1700H1160','none',12);
const deserto=(c='#FFE9BE')=>`<rect x="-60" y="-60" width="1200" height="2040" fill="${c}"/>`+chao();
const trigo=(n,t,cor='#E0A92E')=>[...Array(n)].map((_,i)=>g(40+i*1010/(n-1),1710,1,P(`M0 0Q${S(t*3+i)*10} -90 ${S(t*3+i)*22} -170`,'none',9,'#B98518')+`<ellipse cx="${S(t*3+i)*22}" cy="-190" rx="17" ry="42" fill="${cor}" stroke="${K}" stroke-width="7"/>`)).join('');
const po=(x,y,t,n=5)=>[...Array(n)].map((_,i)=>{const p=(t*1.8+i/n)%1;return C(x-p*190,y-p*60-i%2*30,16+p*44,'#fff',7)}).join('');
const corre=(t,k)=>{const a=S(t*17+k)*48;return{pl:a,pl2:a-30,pr:-a,pr2:-a-30,bl:-120,bl2:-165,br:120,br2:165}};
const F={
h1(t,d,w,W){const G=W('galinha'),k=t>=G-.05;
 if(k){const p=eo(pr(t,G-.05,.18));return deserto(YE)+emu(420,2640,mix(1.6,3.1,p),t,{bico:S(t*24)>0,brav:1,ex:9,n:S(t*8)*5})+g(540,330,pop(t,G-.05,.22),T(0,0,178,'GALINHA',{f:RE,k:30})+T(0,170,178,'GIGANTE',{f:RE,k:30}),-3+S(t*40)*.8)}
 const P2=W('perdeu')-.05;if(t>=P2){const q=t-P2;return deserto(RE)+emu(180+q*60,2150,2.1,t,{bico:S(t*26)>0,brav:1,ex:9,n:10+S(t*16)*6})+g(760,1130,2.5+q*.12,cab(t,{cap:1,m:'grita',nb:1,ex:-1,ey:-.2}),S(t*34)*5)+g(540,370,pop(t,P2,.18),T(0,0,235,'PERDEU',{f:YE,k:30,kc:K}),S(t*44)*1.3)+(t>W('guerra')-.05?rot('A GUERRA',t,W('guerra')-.05,{y:560,s:165,f:'#fff',kc:K,k:26}):'')}
 let s=deserto();const z=S(t*3)*30;s+=po(200,1680,t,6);
 s+=emu(330+z,1700,1.35,t,{run:1,bico:S(t*20)>0,brav:1,n:22})+emu(20-z,1700,1,t,{run:1,f:2,bico:1,n:14});
 s+=sol(790+z*.6,1255,1.5,t,{m:'grita',nb:1,ex:-1,inc:12,p:corre(t,0)});
 return s+g(540,400,1,marca(0,-175,960,330)+T(0,-20,150,'EXÉRCITO')+T(0,118,128,'X GALINHA',{f:RE}),-3)},
h2(t,d,w){const f=S(t*70)>0;let s=deserto(RE);s+=sol(250,1190,1.7,t,{m:'feliz',nb:1,rc:f?-5:3,p:{bl:60,bl2:85,br:75,br2:95}})+mg(520+(f?-14:8),1310,1.45,{fogo:f});
 for(let i=0;i<6;i++){const p=(t*2.4+i/6)%1;s+=g(560-p*260,1180-S(p*3.1)*330,1,R(-11,-26,22,52,8,YE,6),p*700)}
 return s+g(540,480,pop(t,.02,.2),T(0,0,205,'TINHAM',{f:'#fff',k:24,kc:K})+T(0,170,132,'METRALHADORA',{f:YE,k:24,kc:K}),S(t*60)*1.4)},
inv(t,d,w,W){const v=t>w[1]-.05;if(!v)return deserto('#BFE6FF')+C(900,860,110,YE,12)+g(540,1700,1,P('M-260 0V-230L-90 -350L80 -230V0Z','#fff',13)+P('M-300 -215L-90 -375L120 -215','none',18,RE)+R(-130,-150,80,150,4,'#B9794A',11)+P('M250 0V-420M190 -480L310 -370M310 -480L190 -370','none',14))+trigo(9,t)+g(540,420,pop(t,0,.2),marca(0,-120,860,160)+T(0,8,150,'AUSTRÁLIA'),-3)+rot('1932',t,W('1932.')-.1,{y:640,s:210,f:RE});
 const u=t-w[1],n=Math.round(20000*eo(pr(t,w[1],1.0))),c=t>W('acabam');let s=deserto('#BFE6FF');
 if(!c)for(let r=0;r<3;r++)for(let i=0;i<4;i++)s+=emu(mix(-500,1300,((i/4+u*.42+r*.13)%1)),1330+r*185,.62+r*.17,t,{run:1,f:i*2+r,bico:i%2});
 else{const e=pr(t,W('acabam'),1.3);s+=trigo(Math.max(2,Math.round(11*(1-e))),t)+emu(260,1700,1.25,t,{n:78+S(t*24)*14,bico:S(t*24)>0})+emu(860,1700,1.15,t,{dir:-1,n:72+S(t*22+1)*14,bico:S(t*22)>0})+g(540,1010,1,T(0,0,74,'nhac nhac',{g:1,f:K}),S(t*20)*6)}
 return s+g(540,430,1,marca(0,-155,900,200)+T(0,8,170,c?'CADÊ O TRIGO?':n.toLocaleString('pt-BR')+' EMUS',{}).replace('font-size="170"','font-size="122"'),-2)+(c?'':T(540,1850,44,'desenho ilustrativo',{g:1}))},
gov(t,d,w,W){const a=W('duas'),b=W('dez');let s=deserto('#DDE8C4');
 for(let i=0;i<3;i++)s+=sol(230+i*310,1245-Math.abs(S(t*9+i*.3))*24,1.45,t,{m:i==1?'feliz':'reta',brav:1,p:{pl:-22*S(t*9),pr:22*S(t*9),bl:-24*S(t*9),bl2:10,br:150,br2:-150}});
 if(t>a)s+=g(280,830,pop(t,a),mg(0,0,1.05))+g(730,830,pop(t,a+.15),mg(0,0,1.05));
 if(t>b)for(let i=0;i<30;i++){const p=ei(pr(t,b+i*.03,.4));if(p)s+=g(70+(i*137)%950,mix(-80,1690-Math.floor(i/10)*46,p),1.5,R(-11,-26,22,52,8,YE,6),i*47)}
 const n=Math.round(10000*eo(pr(t,b,.8)));
 return s+g(540,400,1,marca(0,-140,900,185,t<a?YE:RE)+T(0,8,t<a?140:t<b?92:140,t<a?'O EXÉRCITO!':t<b?'2 METRALHADORAS':n.toLocaleString('pt-BR')+' BALAS',{f:t<a?K:'#fff'}),-2)},
facil(t,d,w){const v=t>w[1]-.05;if(!v)return deserto('#BFF0D0')+sol(540,1080,1.9,t,{m:'feliz',nb:0,rc:S(t*5)*5,p:{bl:-60,bl2:60,br:60,br2:-60}})+rot('MOLEZA!',t,0,{y:520,s:200,f:GR,k:22});
 const u=t-w[1];let s=deserto();for(let i=0;i<9;i++){const a=i*.7+.2,q=(u*.75+i*.11)%1,dx=CO(a)>0?1:-1;s+=emu(540+dx*q*900,1150+(i%4)*180,.5+(i%4)*.16,t,{run:1,v:24,f:i,dir:dx,bico:i%2})}
 s+=sol(540,1262,1.35,t,{m:'o',nb:1,ex:S(t*13),rc:S(t*13)*14,p:{bl:-95+S(t*13)*20,bl2:-95,br:95+S(t*13)*20,br2:95}});
 return s+rot(u>1.2?'CORREM DEMAIS':'SE ESPALHARAM',t,u>1.2?w[1]+1.2:w[1],{y:440,s:124,f:RE,m:0})},
emb(t,d,w){const a=t>w[1]-.05,b=t>w[2]-.05;const moita=x=>g(x,1700,1,P('M-260 0Q-300 -170 -170 -190Q-130 -330 0 -270Q130 -330 170 -190Q300 -170 260 0Z','#39B26A',13));
 if(b){const u=t-w[2],k=t>w[2]+.55;return deserto(k?'#FFD0CC':'#FFE9BE')+sol(230,1190,1.6,t,{m:k?'grita':'o',nb:1,ex:k?S(t*20):1,p:{bl:60,bl2:85,br:75,br2:95+S(t*30)*8}})+mg(560+S(t*50)*(k?3:0),1330,1.5)+emu(960,1700,1.35,t,{dir:-1,ex:4,n:-6})+(k?g(560,1080,pop(t,w[2]+.55),T(0,0,120,'CLIC?',{g:1,k:20}),-8):'')+rot(k?'TRAVOU!':'FOGO!',t,k?w[2]+.55:w[2]-.05,{y:500,s:230,f:k?RE:'#FF9A1F',k:24,r:S(t*50)*1.5})}
 let s=deserto('#CFE3FF');const pp=a?eo(pr(t,w[1],1.1)):0;
 for(let i=0;i<4;i++)s+=emu(mix(1300,720,pp)+i*120,1700-i*36,1.05-i*.1,t,{dir:-1,run:a&&pp<.97,f:i*2,v:10});
 s+=g(300,1430-Math.abs(S(t*3))*30,1.35,cab(t,{cap:1,m:a?'feliz':'ok',ex:1,nb:1,brav:!a}))+moita(300);
 return s+rot(a?'PERTINHO...':'EMBOSCADA',t,a?w[1]:0,{y:480,s:165,f:a?'#FF7A1A':GR,k:22})},
cam(t,d,w){const v=t>w[1]-.05;if(!v)return`<rect x="-60" y="-60" width="1200" height="2040" fill="${YE}"/>`+g(540,1050,mix(1.8,1,eo(pr(t,0,.16))),T(0,0,250,'PLANO B',{}),-4);
 const y=S(t*19)*38,r=S(t*13)*7,b=t>w[2]-.05,f=S(t*60)>0;let s=deserto();for(let i=0;i<6;i++)s+=g(1180-((t*900+i*230)%1400),1712,1,P('M-70 0Q0 -70 70 0Z','#C99A4B',10));
 s+=po(120,1680,t,5)+g(470,1480+y,1.25,R(-330,-120,440,150,14,VD,13)+P('M110 30V-210H220L290 -90H330V30Z',VD,13)+P('M135 -100V-185H205L250 -100Z','#CFE3FF',10)+[-210,210].map(x=>C(x,50,74,'#33353E',13)+C(x,50,28,'#fff',9)+P(`M${x} 50L${x+CO(t*20)*60} ${50+S(t*20)*60}`,'none',8,'#fff')).join('')+sol(-190,-290,.95,t,{m:b?'grita':'feliz',nb:1,rc:-r*3,p:{bl:60,bl2:80,br:75,br2:95}})+mg(-20,-235,.95,{fogo:f&&b,r:r*(b?4:1)}),r);
 if(b)for(let i=0;i<7;i++){const p=(t*3+i/7)%1,a=-.2-(i*1.3)%2.6;s+=P(`M${560+CO(a)*p*800} ${1120+S(a)*p*800}l${CO(a)*70} ${S(a)*70}`,'none',14,RE)}
 s+=emu(960+S(t*2)*30,1700,.95,t,{run:1,ex:-8,bico:S(t*9)>0,f:1});
 return s+rot(b?'ERROU TUDO':'NO CAMINHÃO!',t,b?w[2]:w[1],{y:450,s:138,f:b?RE:K,k:20})},
res(t,d,w,W){const M=W('contas')-.25;if(t>M){return deserto('#CFE3FF')+sol(540,1150,2,t,{m:'feliz',nb:1,brav:1,ex:S(t*5)*.8,p:{bl:-70,bl2:120,br:70,br2:-120}})+g(540,1330,pop(t,M),R(-250,-150,500,270,16,'#fff',12)+T(0,-30,92,'986 EMUS',{f:K})+T(0,78,92,'(CONFIA)',{f:RE}),-4+S(t*9)*2)+rot('DISSE O MAJOR',t,M,{y:470,s:140,k:22})}const i=t>w[2]-.05?2:t>w[1]-.05?1:0;
 if(!i)return`<rect x="-60" y="-60" width="1200" height="2040" fill="${NI}"/>`+g(540,1050,mix(1.8,1,eo(pr(t,0,.16))),T(0,0,190,'RESULTADO?',{f:'#fff'}).replace('font-size="190"','font-size="165"'),-3);
 if(i==1){const n=Math.round(9860*eo(pr(t,w[1],.9)));let s=papel();for(let j=0;j<46;j++){const p=ei(pr(t,w[1]+j*.02,.35));if(p)s+=g(90+(j*173)%910,mix(-90,1690-Math.floor(j/10)*62,p),1.7,R(-11,-26,22,52,8,YE,6),j*53)}return s+sol(540,1150,1.5,t,{m:'onda',nb:1,ex:S(t*6)*.6})+g(540,440,1,T(0,0,260,n.toLocaleString('pt-BR'),{f:RE,k:26})+T(0,130,104,'BALAS GASTAS',{k:16}))}
 let s=papel();for(let j=0;j<10;j++)s+=g(130+(j%5)*105,960+Math.floor(j/5)*230,pop(t,w[2]+j*.07,.2),R(-22,-74,44,120,20,YE,10)+R(-22,20,44,34,4,'#C98A3C',9));
 s+=T(690,1150,230,'=',{})+emu(860,1500,.95,t,{ex:8,bico:S(t*9)>0});
 return s+rot('10 BALAS',t,w[2],{y:430,s:190,f:RE,k:22})+rot('POR EMU',t,w[2]+.5,{y:600,s:150,k:20})},
fim(t,d,w){const v=t>w[1]-.05;if(!v){const p=pr(t,0,1.4);let s=deserto('#CFD6EA');for(let i=0;i<3;i++)s+=sol(mix(420,1250,ei(p))+i*170-170,1310,1.2,t,{m:'triste',d:.5,ex:.4,inc:10,p:{pl:26*S(t*8+i),pr:-26*S(t*8+i),bl:-8,bl2:0,br:8,br2:0}});return s+rot('FOI EMBORA',t,0,{y:480,s:160,k:22})}
 let s=deserto(YE);for(let i=0;i<20;i++)s+=g((i*157)%1080,(i*211+t*800)%1700,1,`<rect x="-12" y="-20" width="24" height="40" fill="${[RE,'#fff',BL,GR][i%4]}"/>`,t*300+i*40);
 for(const[i,x]of[[0,200],[1,860],[2,520]])s+=emu(x,1700-Math.abs(S(t*9+i))*70,i==2?1.55:1.1,t,{cap:i==2,bico:S(t*18+i)>0,dir:i==1?-1:1,f:i});
 return s+rot('EMUS 1 X 0',t,w[1],{y:470,s:180,f:RE,k:24})},
cta(t,d,w){const v=t>w[1]-.05;let s=deserto('#BFE6FF');s+=emu(330,1700,1.42,t,{brav:1,ex:9,bico:S(t*14)>0});
 s+=g(810,1215,1,`<g opacity=".9">${pal(0,0,1.55,t,{c:'#C9CDD8'}).replace(/#E5322D/g,'#C9CDD8')}</g>`+(v?g(0,-190,pop(t,w[1]),C(0,0,150,'#fff',13)+T(0,75,220,'?',{f:RE}),S(t*8)*7):''));
 return s+rot(v?'QUEM VOCÊ':'ME DIZ:',t,v?w[1]:0,{y:400,s:v?150:190,f:K,k:22})+(v?rot('MANDAVA?',t,w[1]+.35,{y:570,s:170,f:RE,k:22})+g(540,1650,pop(t,w[1]+.8),R(-330,-85,660,140,70,RE,11)+T(0,20,88,'COMENTA AQUI',{f:'#fff'})):'')}};
