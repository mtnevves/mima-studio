---
name: direcao-de-arte
description: Direção de arte e design gráfico da MIMA Studio para sites, landing pages, posts, carrosséis, stories, identidade/logo, propostas em PDF, mockups e apresentações dos clientes. Use SEMPRE que o trabalho envolver criar ou melhorar a aparência de algo (Polaris), e quando a Astrid for analisar a identidade visual de um cliente ou concorrente para o briefing. Evita "cara de template/IA": define conceito próprio por cliente, sistema visual, referências legítimas, e obriga a renderizar e olhar desktop e celular antes de entregar.
---

# Direção de arte da MIMA

Complementa `agentes/polaris/POLARIS_SYSTEM.md` (§3 a §4), `POLARIS_KNOWLEDGE.md` e `ASTRID_KNOWLEDGE.md`. Onde houver conflito, valem os arquivos dos agentes e as decisões do Matheus. Use junto com a skill global `design-profissional` (briefing, sistema visual, renderizar e olhar, checklist).

## Lições do Matheus que já estão no histórico (valem sempre)
- **Nada de "cara de IA"**: sem emojis, sem slogan forçado, sem paleta de cores exibida na peça, sem texto demais. Uma frase forte de capa basta.
- **Com a cara do cliente**: cores do logo/loja (leia o valor real no navegador, `getComputedStyle`), tipografia que combina. Minimalista, moderno, pouco texto.
- Logo de marca franqueada (ex.: Malwee) **não** se usa: escreva o nome em tipografia. Logo ruim: recriar em SVG (curvas, não fonte) e testar ampliando e em 16 px.
- Sem fotos do cliente: bloco de cor com o nome da categoria ou ilustração SVG própria, com aviso "foto em breve". Sem banco de imagens com pessoas.
- Nunca inventar dado, avaliação, preço, horário ou endereço. Provisório vem marcado "(confirmar)".

## Processo
1. **Leitura da marca** (`mima/briefings/MIMA_Briefing_v3.md`, briefing da Astrid, prints, site/Instagram do cliente). Anote: segmento, público, posicionamento, o que já existe de identidade, o que o cliente **não** é.
2. **Conceito próprio, não template.** Escreva **3 direções** (nome de 2 palavras + 1 frase + cor/tipografia/forma/atmosfera + por que combina). Recomende uma e justifique. Em projeto novo, mostre ao Matheus antes de construir (uma prancha simples de cada, se ele quiser ver).
3. **Sistema visual** (vira variáveis `:root`): 1 cor de assinatura + 1 apoio + neutros; 1 serifa/display com personalidade + 1 sans de leitura; raio de canto e espessura de linha únicos; escala tipográfica (ex.: 12/14/16/20/32/56/96); espaçamento em múltiplos de 8.
4. **Construa** seguindo o tipo de peça (abaixo) e as regras de `agentes/polaris/REFERENCIAS-DESIGN.md` (tipo de negócio, piso, valores exatos de tipografia/cor/movimento). Antes de mostrar, passe o checklist anti-"cara de IA" desse arquivo.
5. **Renderize e olhe** (obrigatório): desktop 1440×900, tablet 768×1024 e celular 390×844. Corrija e repita.
6. **Entregue** dizendo: conceito, o que veio de referência, o que é provisório, o que não consegui verificar.

## Por tipo de peça
**Site / landing**
- Abertura com **uma** ideia e **um** apelo à ação; hierarquia por escala (título muito maior que o resto), muito respiro, assimetria controlada.
- Ritmo entre seções (alternar denso/respirado, claro/escuro, texto/imagem); evitar "3 cartões iguais" em tudo.
- Produto/serviço do cliente em primeiro lugar; informação prática (endereço, horário, WhatsApp) fácil de achar.
- Responsivo de verdade: `minmax(0,1fr)` em grids, nada de rolagem horizontal, botão flutuante não cobre o rodapé, menu móvel testado.
- SEO básico, JSON-LD do tipo certo, `alt`, `lang`. Sem `og:image` enquanto não houver foto.
- Armadilhas já vividas: ver `POLARIS_KNOWLEDGE.md` (blur no cabeçalho, fixed dentro de filtro, algarismos antigos, viewBox largo).

**Post, carrossel, story**
- Feed/carrossel **1080×1350**, quadrado 1080×1080, story/reel **1080×1920** (topo livre até ~270, base livre a partir de ~1540).
- Slide 1 = gancho (uma frase forte + visual marcante); um ponto por slide; último = chamada para ação. Margem interna ≥ 64 px; mesmo grid em todos os slides.
- Texto mínimo, fonte grande (título ≥ 64 px, apoio ≥ 32 px em 1080); consistência de cor, fonte e posição do número/logo.
- Pipeline existente: `mima/carrosseis/apresentacao/exportar.sh` (Chrome headless → PNG). Conferir cada slide olhando o PNG.

**Proposta em PDF (A4)**
- `@page{size:A4;margin:0}`; conferir página a página (`pdftoppm -r 80 -png` e olhar). Sem páginas vazias pela metade; mockups com `zoom` para preencher.

**Logo / marca**
- Forma simples, funciona em 1 cor, em 16 px e sobre claro/escuro. Texto convertido em curvas. Não imitar marca existente.

## Tipografia: pontos de partida (Google Fonts, licença OFL; confira cada família)
| Segmento | Combinação inicial |
|---|---|
| Moda, boutique, beleza | Fraunces ou Cormorant + Inter/Manrope |
| Restaurante, bistrô | Instrument Serif/Playfair + DM Sans |
| Automotivo, oficina | Barlow Condensed/Oswald (itálico) + Inter |
| Saúde, clínica | Manrope/Plus Jakarta Sans + serifa leve em destaque |
| Tecnologia, serviços | Bricolage Grotesque/Space Grotesk + Inter |
São **ponto de partida**, não receita: se a combinação virou hábito, troque.

## Evite (sinais de template)
Mesma combinação de fonte/cor em todo cliente · gradiente roxo-azul · cartões arredondados com sombra em tudo · emoji · ícones de estilos misturados · hero genérico "Transforme seu negócio" · tudo centralizado · seção de 3 colunas iguais repetida · foto de banco de imagens.

## Referências
Guia técnico da dupla (resumo de Hallmark, Taste, Jakub e outros, com originais em `agentes/polaris/referencias-design/`): `agentes/polaris/REFERENCIAS-DESIGN.md`. Em cliente novo, crie `<cliente>/DESIGN.md` com o sistema visual dele.
Awwwards, Behance, Dribbble, Pinterest e sites de marcas do segmento servem para **entender qualidade, composição e linguagem**. Pergunte ao Matheus o que ele quer aproveitar de uma referência (estrutura, atmosfera, cor, tipografia, animação). Nunca copiar layout, texto ou identidade protegidos. Recursos livres (diagramas, ícones, fontes, skills): `~/.claude/skills/design-profissional/references/recursos-gratuitos.md`; instalar algo externo só com o OK dele.

## Para a Astrid: leitura visual de cliente e concorrente
Ao analisar uma empresa, registre no briefing para o Polaris: (1) cores e tipografia reais (valores lidos da página), (2) qualidade e consistência do Instagram/site (grade, fotos, padrão de posts), (3) tom (formal, popular, premium), (4) o que a marca **não** tem e o mercado do segmento faz, (5) 2 a 3 referências do segmento com o que aproveitar de cada. Marque o que foi medido e o que foi impressão.
