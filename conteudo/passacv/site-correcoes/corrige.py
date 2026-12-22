import sys,re
src,out=sys.argv[1:3]
G='<strong>Atenção — este site usa o plano GRATUITO do Google Gemini.</strong>'
def run(f,subs):
    s=open(f'{src}/{f}').read()
    for a,b,n in subs:
        assert s.count(a)==n,(f,a[:60],s.count(a)); s=s.replace(a,b)
    s=re.sub(r'\s*(?:—|·)?\s*Lançamento real — Gemini gratuito',' ',s,flags=re.I) if False else s
    return s
P={}
det='<span class="preco">R$ 9,90</span><span class="preco-detalhe">pagamento único · via Pix</span>'
detn='<span class="preco">Em breve</span><span class="preco-detalhe">preço previsto: R$ 9,90</span>'
P['index.html']=run('index.html',[
('A maioria das empresas usa um robô de triagem (ATS)','Algumas empresas usam um robô de triagem (ATS)',1),
('<strong>Corrija por R$ 9,90 — só se quiser</strong><span>Receba o currículo reescrito profissionalmente e baixe o PDF pronto para enviar.</span>','<strong>Reescrita do currículo — em breve</strong><span>Você vai poder receber o currículo reescrito em PDF, só se quiser.</span>',1),
(det,detn,1),('<span class="selo-oferta">Só pague se quiser</span>','<span class="selo-oferta">Em breve</span>',1),
('<a class="btn btn-grande" href="teste.html">Quero meu currículo profissional</a>','<button class="btn btn-grande" type="button" disabled>Em breve</button>',1),
('Você faz o teste grátis primeiro — a correção é feita a partir da sua análise.','A reescrita ainda não está à venda. O teste é grátis.',1),
('com PDF pronto, custa R$ 9,90 — e só se você quiser.','com PDF pronto, será paga: preço previsto de R$ 9,90. Ela ainda não está à venda.',1),
('O que recebo por R$ 9,90?','O que vou receber na reescrita, quando for lançada?',1),
('por R$ 29,90</a> (oferta em teste futuro).','</a> (em breve).',1),
])
P['teste.html']=run('teste.html',[(det,detn,1),('<span class="selo-oferta">Só pague se quiser</span>','<span class="selo-oferta">Em breve</span>',1),
('id="btn-comprar" type="button">Quero meu currículo profissional — R$ 9,90<','id="btn-comprar" type="button" disabled>Em breve<',1)])
s=P['teste.html'];s,n=re.subn(r'\n\s*<div class="aviso aviso-teste">\s*'+re.escape(G)+r'.*?</div>\n','\n',s,flags=re.S);assert n==2,n;assert s.count(G)==1;P['teste.html']=s
s=open(f'{src}/kit.html').read()
s,n=re.subn(r'<div class="aviso aviso-teste">\s*<strong>Pagamento indisponível.*?</div>\s*<div class="aviso aviso-teste">\s*<strong>Oferta em teste futuro\.</strong>.*?</div>','<div class="aviso aviso-teste">\n        <strong>Em breve.</strong><br>\n        O Kit Emprego Completo ainda não está à venda.\n      </div>',s,flags=re.S);assert n==1
for a,b in [('por R$ 29,90. Oferta em teste futuro.','. Em breve.'),('<span class="selo-oferta">Só pague se quiser</span>','<span class="selo-oferta">Em breve</span>'),('Os 4 itens do funil num só pacote, num único pagamento:','Os 4 itens num só pacote (preços previstos):'),(' Pagamento único, via Pix (ainda não disponível — Cakto não configurada).',''),('type="button">Quero o kit completo — R$ 29,90<','type="button" disabled>Em breve<')]:
    assert s.count(a)==1,a; s=s.replace(a,b)
P['kit.html']=s
P['privacidade.html']=run('privacidade.html',[(' (lançamento real, Gemini gratuito — decisão do Felipe)','',1),(' (decisão do responsável, 22/12/2026)','',1),('<strong>a definir pelo responsável</strong>','<a href="mailto:felipeboks@gmail.com">felipeboks@gmail.com</a>',1)])
for f,s in P.items():
    s,n=re.subn(r'Lançamento real — Gemini gratuito','A nota é uma estimativa',s,flags=re.I);print(f,'rodapé',n);open(f'{out}/{f}','w').write(s)
