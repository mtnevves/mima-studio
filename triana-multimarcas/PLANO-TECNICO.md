# Triana Multimarcas: vitrine com painel do lojista

Documento interno da MIMA (Polaris), 14/11/2026. Serve para você se preparar para a reunião de segunda-feira e para alinhar escopo e preço com a Astrid.

## 1. O que a demonstração mostra (e o que é de mentira)

**Pasta:** `triana-multimarcas/` (site em `index.html`, painel em `admin/`, dados em `triana-store.js`, logo em `fotos/logo-triana.svg`). Zip pronto: `triana-multimarcas.zip`.

**Atualização de 14/11 (à noite), a partir do seu retorno:** site reorganizado em páginas (Início, Coleção, A loja, Visite) com barra fixa de endereço e "aberto agora"; painel em largura total, com gráficos coloridos, filtro de período (hoje, 7, 30, 90 dias, este mês e datas livres), aba Configurações, venda registrada em 3 passos e tamanhos que podem ser acrescentados; logo refeita em vetor e fotos de destaque em alta resolução.

| Parte | Funciona de verdade na demo? |
|---|---|
| Site em páginas: Início (categorias, novidades, ocasiões), Coleção (filtro por categoria, tamanho, disponibilidade e preço), A loja, Visite. 22 peças, ficha da peça, "Esgotado" e WhatsApp com a peça na mensagem | Sim |
| Login do lojista (tela em `/admin/`) | Só a tela. A senha é conferida no próprio navegador, **sem segurança nenhuma** |
| Adicionar, editar, esconder e excluir peça, trocar fotos, preço, custo e estoque por tamanho (com tamanhos extras como XG ou 48) | Sim, mas os dados ficam **só no navegador** de quem mexeu |
| Foto enviada do celular (reduzida sozinha antes de guardar) | Sim |
| Registrar venda em 3 passos (peça, tamanho, confirmar), desfazer venda, estoque descendo e voltando | Sim |
| Configurações: WhatsApp do site, meta do mês, alerta de estoque baixo, preços visíveis ou não, modelos de tamanhos, exportar vendas em planilha | Sim: o que mudar aqui muda o site e o painel |
| Resumo: vendido e lucro (com comparação ao período anterior), meta do mês, formas de pagamento, previsto × realizado, mais vendidas, estoque acabando. Filtro de período em Resumo, Vendas e Visitas | Sim, calculado em cima das vendas de exemplo + as que você lançar |
| Visitas: origem, peças mais abertas, cliques no WhatsApp | Números de exemplo + os cliques que você fizer no site |

Tudo que você alterar no painel aparece no site na hora (mesmo navegador). Se algo sair do controle: **Restaurar dados de exemplo** no menu do painel.

**Acesso de demonstração:** está escrito na própria tela de login.

**Importante:** peças, preços, custos, estoque e vendas são de exemplo. O site avisa isso no rodapé e na vitrine. Não apresente como números da loja.

## 2. Roteiro sugerido para segunda (cerca de 6 minutos)

1. **Abrir o site no celular** e mostrar a vitrine: filtrar "Camisas", abrir uma peça, escolher tamanho, tocar no WhatsApp (a mensagem já vai com o nome e o tamanho).
2. **Entrar no painel** (celular ou notebook). Mostrar o **Resumo**: "quanto vendi, quanto lucrei, o que está acabando".
3. **Peças → Nova peça:** tirar uma foto de uma camisa ali mesmo, nome, preço, quantidade por tamanho, Salvar. Abrir o site: a peça já está lá.
4. **Vendas → Nova venda:** três toques (peça, tamanho, confirmar) e mostrar o estoque descendo. Quando a última sai, a peça aparece como **Esgotada** no site.
5. **Peça → "Entraram / Vendidas / Previsto / Realizado":** é a resposta direta ao "tenho 3 camisas, vendi as 3, bate com o que eu calculei?". Aparece "Vendeu tudo e o valor confere".
6. **Configurações:** desligar "Mostrar preços no site" e ver o site passar para "Consulte o valor"; trocar a meta do mês.
7. **Visitas:** de onde vem o público (Instagram, Google) e quais peças mais geram pedido no WhatsApp.

Antes da reunião: abrir `/admin/`, entrar uma vez e conferir o **Restaurar dados de exemplo** para começar limpo.

## 3. O que precisa para funcionar de verdade

### Banco de dados: sim, precisa
Hoje os dados moram no navegador de cada pessoa. Para o dono mexer no celular e o cliente ver no site, precisa de um banco na nuvem.

**Recomendação: Supabase.** Reúne banco de dados (Postgres), login com e-mail e senha, recuperação de senha por e-mail e armazenamento das fotos. O site conversa direto com ele, sem servidor próprio nosso.

- Python **não é necessário**.
- Trocar de framework **não é necessário** na primeira versão: dá para manter HTML, CSS e JavaScript puros, como a demo. Se mais tarde a loja quiser pagamento online ou pedidos, migrar para Next.js.
- A demo já está organizada para isso: toda leitura e escrita passa por `triana-store.js`. Na versão real, esse arquivo passa a falar com o Supabase e o resto da tela quase não muda.

### Segurança (parte que a demo não tem)
- Só o lojista logado altera peças, estoque e vendas. Visitante só **lê** as peças marcadas como visíveis.
- **Custo e lucro nunca podem chegar ao site público.** Ficam em tabela separada, protegida por regra de acesso do banco.
- A baixa de estoque na venda roda dentro do banco, para nunca vender o que não existe (duas vendas ao mesmo tempo).

### Fotos
Upload do celular, redução automática antes de enviar (a demo já faz), guardadas no armazenamento do Supabase. No plano gratuito são 1 GB; com fotos reduzidas (cerca de 150 a 250 KB cada) cabem milhares.

### Hospedagem e custos (alinhado com a Astrid em 15/11, ver `ESCOPO-PRECO-astrid.md`)
Infraestrutura embutida na mensalidade de R$ 159 (cliente fundador).

1. **Hospedagem: Cloudflare Pages gratuito.** Não usar a Vercel Hobby, que é só para uso não comercial. **Pendente:** confirmar nos termos oficiais da Cloudflare que o plano gratuito permite site comercial. A Astrid só achou isso em comparativos.
2. **Banco: Supabase gratuito**, que pausa depois de 7 dias sem atividade. A sugestão da Astrid é um `pg_cron` gravando algo todo dia. **Atenção:** não confirmei se tarefa interna do banco conta como atividade para o Supabase. Mais seguro é um acesso externo diário à API (ex.: agendamento gratuito no GitHub Actions ou num Cloudflare Worker com cron). Testar antes de entregar.
3. **Domínio .com.br:** R$ 49,90/ano, no nome da loja, pago com a entrada.
4. **Supabase Pro:** só se a loja crescer. Nesse caso o custo é repassado ao cliente, combinado antes.

## 4. Análise do Google: o que dá e o que não dá

| Fonte | Dá para ligar? | Observação |
|---|---|---|
| **Google Analytics 4** (visitas, origem, aparelho, páginas) | Sim | Grátis. Precisa de aviso de cookies/privacidade (LGPD). Dá para mostrar os números dentro do painel; o começo mais simples é o painel "Visitas" próprio (contagem nossa, no banco) e um link para o GA4 |
| **Google Search Console** (buscas que levam ao site) | Sim | Grátis. Exige domínio próprio verificado |
| **Perfil da Empresa no Google** (ligações, rotas, avaliações) | **Depende de aprovação** | A API não é aberta: é preciso pedir acesso ao Google e passar por análise (a documentação fala em até 14 dias). Precisa ser dono ou gerente do perfil. No começo: relatório mensal feito à mão ou só o link |

A tela **Visitas** da demo já mostra, de exemplo, o que a contagem própria entregaria: visitas, origem, peças mais abertas e cliques no WhatsApp. O cruzamento "muita procura + pouco estoque = repor" é o que o Google sozinho não entrega.

## 5. O que NÃO está no escopo (ou não é possível sem mais trabalho)

- **Integração com o caixa ou sistema que a loja já usa** (PDV, ERP, emissão de nota fiscal). Se a Triana usa um sistema, a venda de balcão precisa ser lançada também no painel (um toque, mas é manual). Perguntar na reunião.
- **Pagamento online, carrinho e entrega.** Hoje o pedido termina no WhatsApp, que é o desejado. Se virar loja virtual, é outro projeto.
- **Controle de compras e fornecedores, contas a pagar, relatório contábil.** O "lucro" do painel é estimativa (preço vendido menos custo informado), não contabilidade.
- **Conferir o estoque físico:** o painel confia no que o lojista lança. Venda não lançada = estoque errado.
- Painel de **vários usuários com permissões diferentes** (dono vs. vendedor): possível, mas fica fora da primeira versão.

## 6. Etapas e esforço (estimativa minha, para alinhar preço)

| Etapa | O que entrega | Esforço aproximado |
|---|---|---|
| 0. Demonstração | O que você está vendo | Feito |
| 1. Painel real | Banco, login seguro, peças, fotos, estoque, regras de acesso | 3 a 5 dias |
| 2. Gestão | Vendas, resumo, previsto × realizado, visitas próprias | 3 a 4 dias |
| 3. Google e publicação | Domínio, Analytics, Search Console, aviso de privacidade, publicação, treinamento do dono | 2 a 3 dias |
| Opcional | Mais de um usuário, relatório mensal em PDF, pagamento online | a orçar |

Os dias dependem de a loja entregar fotos e dados a tempo e de decidir as perguntas abaixo.

## 7. Perguntas para fazer ao cliente

1. Quem vai usar o painel? Só o dono ou também vendedores?
2. Hoje a loja usa algum sistema de caixa ou de nota fiscal? Qual?
3. Quantas peças novas entram por semana? Quem tira as fotos?
4. O preço deve aparecer no site ou "consulte"? (O painel permite escolher por peça.)
5. A loja já tem domínio próprio?
6. Posso mostrar marcas nas peças? Nas fotos aparecem etiquetas de marca.
7. Bairro correto: Centro (Google) ou Jd. dos Estados (Instagram)?
8. O que mais incomoda hoje: perguntas no WhatsApp ou não saber o que vendeu?
9. Como controla o estoque hoje?
10. Quantas peças tem a loja e quantas vende por semana?
11. Quem lança a venda de balcão?
12. Quem é o dono do Perfil da Empresa no Google?
13. Pretende vender fora de Campo Grande? (Se quiser pagamento online, uma plataforma pronta pode ser melhor, e devemos dizer isso.)
14. "Desde 2006" ou "54 anos"?
15. O homem de polo marrom é o dono? Autoriza aparecer no site?
16. Autoriza usar as fotos do Instagram no site definitivo?

Não prometer aumento de vendas nem prazo fixo antes de receber fotos e dados. Prometer que os dados são da loja, com exportação em planilha (o painel já exporta).

## 8. Pontos de atenção sobre as fotos

- Usei as fotos do Instagram da própria loja (pasta `Triana fotos/`). As de peças ficam em `fotos/produtos/` (até 1100 px de largura, com leve nitidez) e as de destaque (abertura, login, categorias, loja) em `fotos/site/`, escolhidas entre as de maior resolução (3000 px ou mais na origem). As fotos antigas de 720 a 768 px não são mais usadas, porque ficavam borradas em tamanho grande. É prévia para a loja ver; para publicar, confirmar com o dono que pode usar.
- **Não usei** as duas fotos com uma pessoa (homem de polo marrom) porque não sei se é o dono ou um modelo, nem se autorizou. Se for o dono e ele topar, ficam ótimas na seção "A loja".
- Várias fotos mostram etiquetas de marca (nomes visíveis). Não citei marca em texto nenhum.
- O vídeo (`.mp4`, 20 s) não foi usado. Dá para virar abertura animada se o dono quiser.
- As fotos de interior (prateleiras amplas) agora estão na página "A loja".

## 9. Pendências

- **Site em páginas por rota com `#`** (ex.: `#/colecao`). Para o Google indexar cada página, a versão real precisa de endereços próprios (`/colecao`, `/loja`).

- Nomes, categorias e preços das peças são **inventados para a demo** (a loja não informou). Trocar na versão real.
- **Logo:** o Matheus enviou a imagem original (150 × 150 px, pequena demais para ampliar). Redesenhei em vetor fiel a ela (círculo verde `#163A1E`, dois anéis, TRIANA, MODA MASCULINA e Desde 2006 em serifada), nítida em qualquer tamanho. É uma redesenhada a partir da imagem, não o arquivo de origem: se a loja tiver o arquivo em vetor ou PNG grande, trocar `fotos/logo-triana.svg` (e o símbolo `logo` dentro dos HTML).
- `og:image` (imagem de compartilhamento) ainda não definida.
- Antes de publicar a versão real: Cloudflare Pages (confirmar uso comercial nos termos) e manter o Supabase ativo (item 3). A Vercel Hobby fica só para a demonstração.
