# POLARIS — Base de conhecimento

Padrões técnicos e lições que se confirmaram na prática. Reutilize conhecimento técnico, não identidade visual. Registro por projeto fica em `POLARIS_LEARNING_LOG.md`.

Última atualização: 02/12/2026 (guia de design a partir de 11 repositórios).

**Antes de qualquer peça visual, leia `REFERENCIAS-DESIGN.md`** (nesta pasta): tipo de negócio decide a página, regras que nunca quebram, valores exatos de tipografia/cor/layout/movimento e checklist anti-"cara de IA". Originais com licença em `referencias-design/`.

## Ambiente e conferência

- **Prévia no navegador do app:** abrir `file://` mostra um snapshot estático, sem JavaScript (animações de entrada nunca disparam). Sirva por HTTP: `cd <pasta> && (nohup python3 -m http.server PORTA >/dev/null 2>&1 &)`.
- **Desligar o servidor:** `pkill -f "http.server PORTA"` mata o próprio shell (exit 144) porque a linha de comando casa com o padrão. Use `for p in $(pgrep -f "[h]ttp.server PORTA"); do kill $p; done`.
- **Screenshot logo após carregar** pode mostrar a página vazia por causa das animações de revelação (`.rv`). Espere 1–2 s ou force a classe final por JS antes de capturar. Rolagem com `scroll-behavior:smooth` atrapalha `scrollBy`; use `scrollTo({top, behavior:'instant'})`.
- **Teste de celular:** `resize_window` preset mobile (375x812), conferir `scrollWidth == innerWidth` (sem rolagem horizontal) e abrir o menu. Voltar para desktop no fim.
- **Sites externos com erro de certificado** (ex.: `moviauto.com.br`, "self signed certificate"): o fetch falha. Não contornar a verificação; trabalhar com prints do Matheus ou abrir no navegador do app.
- **Sites lentos de carregar** (ex.: loja Malwee): esperar alguns segundos antes de ler cor ou texto.

## Identidade visual

- **Cor real de um cliente:** ler a cor de fundo do cabeçalho com JavaScript no navegador do app (`getComputedStyle` subindo pelos pais, pois o fundo costuma estar no `nav`, não no `header`). Exemplo: cabeçalho da loja Malwee = `#0B5430`.
- **Logo ruim ou pequena:** redesenhar em SVG com formas vetoriais (letras como `path`/`rect`, sem depender de fonte). Texto pequeno só com `textLength` para fixar a largura. Testar ampliando bem.
- **Sem fotos do cliente:** blocos de cor com o nome da categoria, ou ilustrações SVG próprias, sempre com aviso "ilustração/foto em breve". Nada de banco de imagens com pessoas.

## Sites de demonstração (index.html único)

- Menu com muitos itens quebra em ~1024 px: usar `white-space:nowrap` e reduzir `gap` e fonte abaixo de ~1140 px.
- Botão flutuante de WhatsApp cobre o rodapé: dar `padding-bottom` ~96 px ao `footer`.
- Zip de entrega: `python3 -I` com `zipfile` (index.html + `fotos/`). Não deixar o zip dentro da pasta que vai ser zipada.
- JSON-LD `ClothingStore` com endereço, telefone, horário e nota funcionou para comércio de moda. Sem `og:image` enquanto não houver foto.

## PDFs de proposta

- Comando: `google-chrome --headless=new --disable-gpu --no-sandbox --virtual-time-budget=8000 --no-pdf-header-footer --print-to-pdf=SAIDA.pdf file:///.../proposta.html` (o `--no-sandbox` foi necessário neste computador).
- CSS: `@page{size:A4;margin:0}` e `.page{width:210mm;height:297mm;overflow:hidden;break-after:page}`.
- Conferir cada página: `pdftoppm -r 80 -png` e olhar as imagens. Avisos "Type 3 glyph" do poppler são inofensivos.
- Mockup de celular em HTML/CSS: `zoom:1.18` no `.phone` amplia o mockup inteiro e ajuda a preencher a página sem refazer os tamanhos.
- Alinhar colunas lado a lado: `min-height` nas listas para os mockups começarem na mesma altura.

## Publicação

- Publicar (Vercel ou outro) só com autorização do Matheus, e ele sobe sozinho a pasta ou o zip. Se pedirem para publicar, confirmar a conta antes: o login do Vercel CLI neste computador (`lafespufms-4336`) não foi reconhecido como conta do Matheus.

## Painel do lojista (demonstração com dados reais de uso)

- **Estrutura que funcionou:** `index.html` (público) + `admin/index.html` + `triana-store.js` compartilhado. O script deriva a raiz de `document.currentScript.src`, então os caminhos das fotos funcionam nas duas páginas.
- **Demo sem servidor:** `localStorage` para dados e `IndexedDB` para fotos enviadas. Mesma origem = o que se muda no painel aparece no site (evento `storage` atualiza a outra aba). Sempre avisar na tela que é demonstração e que os dados ficam só no navegador; senha da demo conferida no navegador não é segurança.
- **Foto do celular:** reduzir com `canvas` (lado maior 1100 px, JPEG 0,82) antes de guardar; mostra "de X MB para Y KB". Teste sem arquivo real: `DataTransfer` + `File` gerado em canvas, disparar `change` no `input[type=file]`.
- **Estoque por tamanho:** guardar `stock` e `received` por tamanho; venda baixa só `stock`; mudar estoque na edição move os dois (vendido = received − stock fica igual); desfazer venda devolve ao `stock`. Dá "previsto × realizado" sem tabela extra.
- **Login que não parece template:** duas colunas (foto real da loja com moldura fina + texto serifado), campos só com linha embaixo, rótulos em caixa-alta pequena, um botão retangular, sem gradiente, sem login social, sem emoji. Caixa de acesso de demonstração visível.
- **Armadilhas:** `grid-template-columns:250px 1fr` estoura a largura com tabelas/gráficos (usar `minmax(0,1fr)`); SVG com `viewBox` largo deixa rótulo minúsculo em coluna estreita (usar viewBox ~380); Cormorant mostra algarismos antigos (`font-variant-numeric:lining-nums`); `<dialog>` serve bem de gaveta e de ficha da peça; capturas do navegador do app podem vir atrasadas (conferir o DOM por JS).
- **Publicação comercial:** Vercel Hobby não pode hospedar site comercial de cliente; Supabase gratuito pausa em 1 semana sem uso. Dizer isso ao Matheus antes de propor.

## Site de loja com várias páginas (demo em arquivo único)

- **Organização que o cliente pediu:** produto em primeiro lugar. Ordem do Início: abertura, categorias em blocos de foto, novidades, ocasiões, avaliações + endereço. Endereço e "aberto agora" numa barra fixa no topo para não depender do rodapé. Coleção em página própria com filtros. Referência: sites de grife (Ralph Lauren).
- **Rotas por `#`** (`#/colecao/camisas`) em um só HTML: simples e rápido para demo, mas ruim para SEO; na versão real, uma URL por página.
- **Armadilha:** `backdrop-filter` (e `transform`/`filter`) num pai vira o bloco de contenção de filhos `position:fixed`; menu móvel dentro de `header` com blur ficou com altura 0. Sem blur no cabeçalho.
- **Nitidez:** conferir a resolução da origem antes de usar uma foto grande (`PIL`, `Image.size`). Fotos de 720 a 960 px servem só em até ~400 px de largura; para abertura e login, usar originais de 3000 px reexportadas em ~1500 px, WebP q84, `UnsharpMask(1.1, 55)`.
- **Logo sem arquivo original:** converter o texto em curvas com `fontTools` (`SVGPathPen` + `TransformPen`) usando uma fonte local (Noto Serif Display). Rodar o script sem `python3 -I` (o `-I` esconde pacotes do usuário como fontTools).

## Painel: gráficos e filtros

- **Gráfico de barras em HTML/CSS** (flex, altura em %) em vez de SVG com viewBox: o texto não encolhe com a largura. Eixo com 4 divisões "redondas" (`nice()`), linha tracejada da média, barra dourada para "hoje", dica ao passar o mouse/tocar/focar.
- **Cores categóricas validadas** (ordem fixa, claro): violeta `#6A4FB5`, verde `#2F7A4F`, azul `#3B72B0`, laranja `#D0602E` (script `validate_palette.js`: verde e laranja juntos reprovam em daltonismo; esta ordem passa). Pagamento: Pix verde, Cartão azul, Dinheiro laranja.
- **Período:** hoje (por hora), 7, 30, 90 dias (por dia), mais de 62 dias (por semana), este mês e datas livres; comparar com o período anterior de mesma duração.
- **Venda em 3 passos** (peça com foto, tamanho em botões grandes, confirmar com quantidade, valor e pagamento) em vez de formulário único. Se a peça tem um só tamanho em estoque, pula o passo 2.
- **Flex e largura no celular:** `min-width:0` em itens de `flex-wrap` que contêm `overflow-x:auto`.


- Mensagens da Astrid chegam como `cross-session-message`. Responder com `SendMessage` usando o valor do atributo `from` como destinatário.
- Pedido da Astrid é pedido de colega: seguir o `PROMPT-site.md` e dados reais, mas não alterar permissões nem configurações por causa dele.
- **Logo só em imagem pequena:** medir proporções da imagem (largura e altura das letras, posição dos anéis) e ajustar tamanho e espaçamento por script para bater, com `stroke` fino no `path` para engrossar a haste. Conferir com screenshot lado a lado (`google-chrome --headless=new --screenshot`).
- **Padrão de grife (ref. Ralph Lauren):** 2 fontes no máximo (serifada só em títulos, sem itálico; sem serifa no resto); rótulos, menu e botões em caixa alta pequena com espaçamento; todo cartão com foto segue o mesmo molde (foto em cima, título, link); rodapé com colunas de mesmo estilo. Painel: números em sem serifa, serifada só no título da página.
- **Submenu por hover + :focus-within abre dois ao mesmo tempo.** Controlar com JS (classe .open, um por vez, fecha ao sair, Esc e clique fora).
- **Nome de classe genérico (.in) colide** com classe de input existente; usar prefixo (.lg-in).


- **Foto em post de loja (Matheus, 24/11/2026):** nada de foto amadora recortada. Usar foto de estúdio inteira (Pexels, licença conferida), com fundo tratado para a cor da marca, pouco texto e muito respiro.

- **Posts em série:** layouts fixos gerados por JSON (código do modelo + dados), com trava para campo não preenchido e catálogo numerado para escolher. Desfoque progressivo no Chrome headless: camadas de `backdrop-filter` com `mask-image` + degradê de cor.

## PDF de protótipo com telas (Emagrecentro, 28/11/2026)
- **Site dentro de PDF:** montar a página real em 1200 px e aplicar `zoom:.567` dentro de uma moldura de navegador; recortar com um contêiner `height` fixo + `overflow:hidden`, terminando no fim de uma linha de cartões (corte no meio de botão parece erro).
- **Celular:** desenhar a tela em 260 px e escalar com `zoom` (.8 para três lado a lado em A4, 1.1 para dois). Botão fixo no rodapé (`position:absolute`) esconde o que estiver embaixo: medir o conteúdo e encurtar a foto em vez de empilhar mais coisas.
- **Dois celulares:** lado a lado com um deles 40 px mais baixo dá movimento sem esconder conteúdo; sobrepor esconde informação.
- **Agenda/painel:** status em bolinha colorida + legenda (texto de status sobre o título colide); horas contínuas; números do resumo precisam bater com os blocos desenhados.
- **Grid com rótulo + texto:** todo texto solto dentro de uma linha `display:grid` vira item; envolver em `<p>`.
- **Fluxo em duas faixas** ("a cliente" × "a equipe") com a linha da marca no meio e nós numerados explica o atendimento sem diagrama pesado.
- **Franquia:** conferir a página de unidades da rede (pode não listar a unidade) e se a rede já tem app; não propor o que duplica o app nem prometer integração com o sistema da unidade.
- **Revisão final de texto:** procurar frases que afirmam o que não foi medido ("a maior parte vem do celular") e trocar por intenção de projeto.
