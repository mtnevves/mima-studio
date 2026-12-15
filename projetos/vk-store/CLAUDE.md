# VK — marca, Instagram e site

Projeto de identidade visual, Instagram e site novo para a VK (hoje "VK Apple Store", @vk.applestore), loja de produtos Apple em Sinop-MT que vende online pelo WhatsApp. Não tem loja física.

**Antes de tudo, leia `vk-store/APRENDIZADOS.md`** e registre nele toda correção do Matheus ou retorno do cliente, na mesma hora, sem ele pedir.

> **ATUALIZAÇÃO 24/11/2026 (vale sobre o resto deste arquivo):** o cliente fechou **só o Instagram** (R$ 380/mês, 6 posts por semana, 2 por dia em seg/qua/sex, imagem única, com fotos de produto real). Não fazer site. As perguntas estão em `docs/perguntas-whatsapp.md` e as respostas em `docs/respostas-do-cliente.md`. Em `vk-store/instagram/`, leia antes de qualquer trabalho: `CONTRATO-E-ROTINA.md`, `BANCO-DE-CONTEUDO.md`, `REFERENCIAS.md`. Artes: `semanas/`, `exportar.py`. Cronogramas: `cronogramas/`, `gerar.py`. Identidade: `marca/VK-manual-da-marca.pdf` (e `.md`; o antigo `VK-identidade-visual.pdf` ficou só de histórico).

> **29/11/2026:** o Instagram agora é **@vkstore.sinop**. Onde este arquivo cita @vk.applestore, é o perfil antigo.

**Status:** o cliente aprovou a proposta (`proposta/VK-proposta.pdf`) em novembro de 2026. Próximo passo: construir o site e começar o Instagram novo. Muitas informações do negócio ainda dependem de respostas do cliente (ver `docs/perguntas-ao-cliente.md`).

## Decisões já tomadas

- **A marca é só "vk".** Sai o "Apple Store": parece a loja de aplicativos e usa marca registrada da Apple. Nome provisório para o site: "vk store" (a confirmar com o cliente).
- **Logo:** "vk" em Unbounded ExtraBold, laranja sobre preto. Foi a opção C dos protótipos, na versão de fundo preto.
- **Caminho de compra:** link da bio do Instagram → catálogo no site → botão "Quero este" → WhatsApp com mensagem pronta (modelo, armazenamento, cor e condição). Sem pagamento no site por enquanto; pode entrar numa segunda fase.
- **O site é novo, do zero.** Não vamos usar o Lovable. Hospedagem na Vercel com domínio próprio .com.br (sugestão: vkstore.com.br, disponibilidade não verificada).
- **Imagens:** nada de fotos ou logos da Apple (nem a maçã). Até chegarem fotos reais do cliente, usamos os renders 3D de `renders/`, que foram feitos para a marca.
- **Entregas ao cliente** são feitas em PDF.

## Marca

| Token | Valor | Uso |
|---|---|---|
| Laranja vk | `#FF7A1A` | marca, botões principais, destaques sobre fundo escuro |
| Laranja escuro | `#C2410C` | links e preços sobre fundo claro (o `#FF7A1A` não passa contraste sobre branco) |
| Preto | `#0B0B0C` | fundos escuros, texto sobre laranja |
| Branco | `#FFFFFF` | tema claro |
| Cinza fundo | `#F4F4F5` | seções claras e cards |
| Cinza borda | `#E4E4E7` | bordas no tema claro |
| Cinza texto | `#52525B` / `#3F3F46` | texto secundário no claro |
| Cinza texto escuro | `#A1A1AA` / `#D4D4D8` | texto secundário no escuro |

- **Fontes:** Unbounded 700/800 para marca, títulos e preços (arquivos em `marca/fontes/`, licença OFL). Inter 400/500/600 para textos e botões (Google Fonts ou `@fontsource/inter`). Títulos usam `letter-spacing: -0.03em`.
- **Glow laranja** atrás dos produtos: `radial-gradient(circle, rgba(255,122,26,.85) 0%, rgba(255,122,26,.25) 38%, transparent 70%)`. Sobre fundo claro, use a versão suave (`.45` → 0).
- **Sem cantos arredondados** (Matheus, 25/11/2026): nada de botão em pílula, cartão ou caixa nos posts. Chamada em texto com seta; destaque com degradê integrado à foto.
- **Temas:** no protótipo, o hero é escuro e o resto é claro. O usuário cogitou ter tema claro e escuro; ainda não está decidido.

### Arquivos da logo (`marca/logo/`)
Todos os SVGs estão em curvas e não dependem de fonte instalada.
- `vk-perfil.svg`: círculo preto com vk laranja. É a versão principal.
- `vk-perfil-instagram-1080.png`: quadrado preto cheio para subir como foto de perfil (o Instagram recorta em círculo).
- `vk-invertida.svg`: círculo laranja com vk preto.
- `vk-simbolo-{laranja,preto,branco}.svg/.png`: só as letras, com fundo transparente.
- `favicon.svg`, `favicon.ico`, `favicon-32.png`, `apple-touch-icon-180.png`, `app-icon.svg/-512.png`.

## Site

**Objetivo:** passar segurança e levar ao WhatsApp em poucos toques. O público é de classe média, usuário Apple (principalmente iPhone), e quase todo mundo chega pelo celular via link da bio. Por isso o site é pensado primeiro para o celular.

**Páginas previstas**
1. **Início:** hero com produtos, faixa de confiança (garantia Apple nos novos, 90 dias nos seminovos, troca em 7 dias, CNPJ), mais procurados, como comprar, depoimentos e FAQ curto.
2. **Catálogo:** filtros Todos / iPhone / Mac / iPad / AirPods / Seminovos, preço visível e botão "Quero este" em cada card.
3. **Produto:** foto, condição (novo lacrado / seminovo revisado), armazenamento, cores, preço, garantia e um botão fixo "Quero este no WhatsApp". Seminovo mostra também bateria, estado e garantia.
4. **Garantia, pagamento e trocas:** as perguntas de `docs/perguntas-ao-cliente.md`, respondidas.
5. **Sobre / contato:** quem é a VK, CNPJ, cidade, horário e WhatsApp.

**WhatsApp:** `https://wa.me/5566992627559?text=` + mensagem codificada, por exemplo: "Olá! Tenho interesse no iPhone 18 Pro 256 GB Burgundy, novo. Ainda está disponível?"

**Dados:** os produtos devem ficar num arquivo de dados (JSON ou similar), para trocar preço e estoque sem mexer no layout. O ponto de partida está em `docs/catalogo-atual.json`, com os 12 produtos lidos do site antigo.

**O que o site antigo tinha de problema** (e não pode se repetir): textos com cara de IA, layout desorganizado, nada sobre entrega, nota fiscal, CNPJ ou endereço, e parcelamento contraditório (18x nos produtos, 12x na página de pagamento).

**Referência visual:** páginas 8 e 9 do PDF. O HTML das telas está em `proposta/proposta.html`, nas seções "8 SITE DESKTOP" e "9 SITE CELULAR".

## Instagram

**Nome do perfil:** "VK · iPhone e produtos Apple". Esse campo entra na busca do Instagram.

**Bio proposta:**
```
iPhone, Mac, iPad e AirPods
Novos com garantia Apple · Seminovos com 90 dias
Pix ou parcelado no cartão · Sinop-MT
Veja os preços no catálogo ↓
```
Link da bio: direto para `/catalogo`.

**Destaques:** Catálogo, Seminovos, Garantia, Entregas e Clientes, com capas no padrão da marca.

**Três tipos de post** (4:5, 1080×1350):
- **Produto** (fundo preto, produto em 3D com glow, preço em laranja e "Chame no WhatsApp").
- **Seminovo** (fundo claro, selo laranja, bateria, estado e garantia).
- **Conteúdo** (fundo laranja, dica ou curiosidade em carrossel).

Também tem "Como comprar", "Garantia" e "Depoimento".

**Cadência sugerida:** 3 posts de produto, 1 de conteúdo e 1 de cliente por semana.

**Prontos:** `instagram/posts/` tem os 9 primeiros posts em PNG 1080×1350, e `instagram/posts.html` tem os modelos editáveis (cada `<section>` é um post de 360×450, exportado a 3x).
- `02-seminovo-...-EXEMPLO.png`: os números (96%, R$ 6.199,90) são ilustrativos. **Não publicar** sem os dados reais.
- `08-depoimento-MODELO.png`: falta a frase e o nome reais de um cliente.

**Sugestões para o cliente:** usar fotos reais dos aparelhos e aparecer nos vídeos (rosto vende mais que só produto).

## Renders 3D (`renders/`)
Aparelhos genéricos feitos em three.js, que lembram os modelos atuais sem copiar fotos da Apple: iPhone Burgundy, Black e Glacial (frente e verso), MacBook, AirPods e uma tela de bateria. Todos em PNG com fundo transparente.

Para gerar outros (cor, ângulo ou tela diferente), use `renders/gerador/`. O `scene.html` aceita parâmetros na URL: `model=phone|laptop|case`, `color`, `rx`, `ry`, `rz`, `front=1`, `screen=brand|battery|light` e `dist`. O `shoot.py` gera as imagens a partir de um JSON de trabalhos, como o `jobs2.json`. Precisa de `npm install three@0.170.0` na pasta, de uma pasta `out/` e de Chrome com Playwright. O `shoot.py` aponta para `/usr/bin/google-chrome`; ajuste o caminho na sua máquina.

## Estrutura

```
CLAUDE.md                  este briefing
proposta/VK-proposta.pdf   proposta aprovada (12 páginas)
proposta/proposta.html     fonte do PDF (mockups de posts e site em HTML/CSS)
marca/logo/                logo em SVG/PNG/ICO
marca/fontes/              Unbounded (woff2, OFL)
renders/                   aparelhos 3D em PNG transparente
renders/gerador/           gerador dos renders (three.js + Playwright)
instagram/posts/           9 posts em 1080×1350
instagram/posts.html       modelos de post editáveis
docs/catalogo-atual.json   produtos, preços e políticas do site antigo
docs/perguntas-ao-cliente.md  22 pendências com o cliente
```

## Regras para este projeto
- Não inventar dados do negócio: CNPJ, endereço, prazos, juros, avaliações de seminovo, depoimentos. O que não foi confirmado fica como `[PLACEHOLDER]` visível e entra em `docs/perguntas-ao-cliente.md`.
- Não usar logo, maçã, fotos oficiais nem o nome "Apple Store" como marca. Citar nomes de produtos ("iPhone 18 Pro") é ok.
- Textos curtos e diretos, sem cara de IA: sem emoji em título, sem adjetivos vazios ("incrível", "experiência única"), sem frases de efeito que não informam nada.
- Contraste mínimo de 4.5:1. Sobre fundo claro, use `#C2410C` para texto laranja.
