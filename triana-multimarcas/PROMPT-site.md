# Prompt: site de demonstração da Triana Multimarcas

Crie um site de demonstração de uma página para a **Triana Multimarcas**, loja de moda masculina em Campo Grande – MS. O site vai ser mostrado ao dono como prévia, para ele ver como a loja ficaria com uma vitrine própria na internet. Hoje o link da loja é um bio.site gratuito com só dois botões, WhatsApp e "Avalie no Google", e não mostra as peças.

Entregue um único `index.html` (HTML, CSS e JavaScript puro, sem framework) na pasta `triana-multimarcas/`, com as imagens em `triana-multimarcas/fotos/`, seguindo o mesmo padrão do `movi-auto-center/index.html` desta pasta. No fim, gere `triana-multimarcas.zip` pronto para subir na Vercel.

## Dados reais (use só estes, não invente nada)

- **Nome:** Triana Multimarcas, moda masculina
- **Desde:** 2006 (está no logo). Não use "54 anos", que aparece no bio.site e conflita com o logo.
- **Endereço:** R. Euclides da Cunha, 577 – Centro, Campo Grande – MS, 79020-230
- **WhatsApp:** (67) 99681-2903 → https://wa.me/5567996812903
- **Horário:** segunda a sexta, 8h às 18h · sábado, 8h às 12h · domingo fechado
- **Instagram:** @triana_multimarcas → https://www.instagram.com/triana_multimarcas
- **Avaliar no Google:** https://g.page/r/CbT2w00r5956EBM/review
- **Google:** nota 5,0 com 12 avaliações
- **Produtos (descrição do Google):** ternos, costumes, blazers, camisas sociais, polos, camisetas, calças, bermudas, jeans e acessórios. Moda social e casual, "para o trabalho, eventos, festas ou para o dia a dia". Trabalham com "grandes marcas", mas os nomes das marcas não foram confirmados, então não cite nenhuma.
- **Frase da bio do Instagram:** "Elegância e qualidade em moda masculina para todas as ocasiões, com peças que unem estilo, tradição e bom gosto."
- **Trechos de avaliações do Google (sem nome do autor):**
  - "Você encontra roupas e acessórios desde o casual até roupa formal."
  - "Loja maravilhosa e super atendimento, recomendo a todos!!"
  - "Atendimento impecável e produtos de ótima qualidade."

## Identidade visual

- **Logo:** círculo verde-escuro (verde-garrafa) com borda dupla clara, "TRIANA" em serifada maiúscula branca, "MODA MASCULINA" embaixo e "• Desde 2006 •". Se não houver arquivo do logo, recrie em SVG simples com essa descrição.
- **Cores:** verde-garrafa (por volta de `#1F3D2B`), creme ou off-white para fundos, madeira ou caramelo como cor de apoio (a loja tem móveis de madeira) e um toque dourado discreto. Nada de preto puro.
- **Tipografia:** uma serifada clássica para títulos (Cormorant Garamond ou Playfair Display) e uma sem serifa limpa para texto (Inter ou DM Sans).
- **Clima:** alfaiataria clássica, sóbrio e elegante, com bastante espaço em branco. Nada de visual de "template de IA", gradientes chamativos ou emojis.

## Seções

1. **Topo fixo:** logo, menu (Coleção, Ocasiões, A loja, Visite) e botão "Falar no WhatsApp".
2. **Abertura:** foto da loja ou de uma arara de camisas. Título no sentido de "Moda masculina em Campo Grande desde 2006", subtítulo com a frase da bio e dois botões, "Ver a coleção" e "Como chegar".
3. **Coleção (vitrine por categoria):** cards com foto para Ternos e blazers, Camisas sociais, Polos e camisetas, Calças e jeans, Bermudas e Acessórios. Cada card tem o botão "Ver opções no WhatsApp" com mensagem pronta, por exemplo: `Olá! Vi o site da Triana e quero ver opções de ternos e blazers.` **Sem preços.**
4. **Ocasiões:** três blocos, Trabalho, Eventos e festas e Dia a dia, cada um com uma linha de texto e um link para o WhatsApp.
5. **A loja:** um texto curto sobre a Triana desde 2006 e o atendimento pessoal, mais uma pequena galeria com fotos do ambiente. Não invente história, nomes de pessoas nem números.
6. **Avaliações:** destaque "5,0 no Google · 12 avaliações", os três trechos acima (sem nome do autor) e o botão "Avaliar no Google".
7. **Visite:** endereço, horário, telefone, mapa incorporado do Google Maps e botões "Como chegar" e "WhatsApp".
8. **Rodapé:** logo, Instagram, WhatsApp e endereço, mais a linha discreta "Prévia criada por MIMA Studio".
9. Botão flutuante de WhatsApp no canto inferior direito.

## Fotos

- Use as fotos de `triana-multimarcas/fotos/`, tiradas do Instagram e do Google Maps da loja: peças em cabides, araras, ambiente com madeira, manequim de terno.
- Se a pasta estiver vazia, use blocos de cor com o nome da categoria como espaço reservado e liste no fim quais fotos faltam. **Não use banco de imagens com modelos**, para não parecer que são roupas da loja.

## Requisitos técnicos

- Mobile-first. A maioria vai abrir pelo celular, a partir do Instagram.
- Sem rolagem horizontal, com botões grandes para tocar.
- Carregamento rápido: imagens com `loading="lazy"` e `width`/`height` definidos.
- SEO local:
  - `<title>`: "Triana Multimarcas | Moda Masculina em Campo Grande-MS"
  - meta description
  - Open Graph
  - JSON-LD `ClothingStore` com endereço, telefone, horário e nota
- Acessibilidade: `alt` nas imagens, contraste bom, foco visível e links do WhatsApp com `rel="noopener"`.
- Nenhum formulário, cookie, rastreador ou analytics.

## Ao terminar

Mostre um print da versão desktop e um da versão celular. Liste também o que ficou como espaço reservado e precisa de confirmação da loja:
- fotos que faltam;
- marcas trabalhadas;
- se o bairro é Centro ou Jd. dos Estados, já que o Instagram diz Jd. dos Estados e o Google diz Centro.
