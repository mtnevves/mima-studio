# Referências de design do Polaris

Montado em 02/12/2026 a partir de 11 repositórios que o Matheus mandou. Objetivo: entregar sites, painéis, PDFs e apresentações com acabamento profissional e sem "cara de IA".

Os textos originais mais úteis estão copiados, com a licença de cada um, em `agentes/polaris/referencias-design/`. Este arquivo é o resumo prático em português. Consulte o original quando precisar do detalhe.

---

## 1. O que é cada repositório e quando usar

| Repositório | O que é | Serve para a MIMA? | Copiado? |
|---|---|---|---|
| **Jakub's Skills** (github.com/jakubkrehel/skills, MIT) | Regras com valores exatos de tipografia, cor, layout, movimento, acabamento, acessibilidade e texto de interface | **Sim, é a base.** Tudo vale para HTML/CSS puro | Sim, `jakub-skills/` |
| **Hallmark** (github.com/Nutlope/hallmark, MIT) | Método completo de página: regras mínimas ("Floor"), fluxo, revisão e o verificador `sloplint` | **Sim.** Usar o Floor como checklist e rodar o `sloplint` (precisa de Node, que temos) | Sim, `hallmark/` (sem scripts nem imagens) |
| **Taste Skill** (github.com/Leonxlnx/taste-skill, MIT) | Decide o desenho da página pelo tipo de negócio (lugar, serviço, produto, software) | **Sim, muito.** Quase todos os nossos clientes são "lugar" ou "serviço" | Sim, `taste-skill/` |
| **UI/UX Pro Max** (github.com/nextlevelbuilder/ui-ux-pro-max-skill, MIT) | Banco pesquisável de estilos, paletas, pares de fontes e 141 regras de UX | **Em parte.** A tabela de prioridades e o checklist final ajudam. As paletas prontas tendem ao genérico | Só o SKILL e as 2 referências |
| **Frontend Slides** (github.com/zarazhangrui/frontend-slides, MIT) | Apresentações em HTML de arquivo único, palco fixo 1920×1080 | **Sim**, para propostas apresentadas ao cliente | Sim, `frontend-slides/` |
| **Diagram Design** (github.com/cathrynlavery/diagram-design, MIT) | Diagramas em SVG dentro de HTML, com sistema editorial | **Às vezes**, para fluxos e esquemas em propostas | Sim, `diagram-design/` |
| **Archify** (github.com/tt-a1i/archify, Apache 2.0) | Diagramas técnicos de sistemas, com CLI própria | **Pouco.** É técnico demais para cliente final | Não |
| **Liquid Glass** (github.com/bilalgursen/liquid-glass, MIT) | Componentes com efeito de vidro líquido estilo Apple: botões, abas, menus, slider etc. (demonstração: liquidglass.onemorethink.dev) | **Sim, o Matheus quer usar.** O kit verdadeiro exige React 19 + Tailwind v4 + WebGL2. Em site HTML puro, usamos uma versão em CSS (seção 9) | Sim, `liquid-glass/` |
| **Scroll World** (github.com/oso95/scroll-world, MIT) | Página com "voo" de câmera pelo scroll, vídeos gerados por IA | **Não por agora.** Depende de serviços pagos por vídeo e só cabe em marca de tecnologia | Não |
| **AI Website Cloner** (github.com/JCodesMore/ai-website-cloner-template, MIT) | Recria um site existente em código | **Com cuidado.** Só para refazer o site do próprio cliente. Nunca copiar site de terceiro | Não |
| **Google Stitch Skills** (github.com/google-labs-code/stitch-skills, Apache 2.0) | Ferramentas para o Google Stitch. A `taste-design` resume regras anti-genérico | **A ideia, não a ferramenta.** Usamos o conceito de um `DESIGN.md` por cliente | Não |

---

## 2. Primeiro decida o tipo de negócio (Taste Skill)

O tipo de negócio define a página antes de qualquer cor ou fonte.

- **Lugar**: as pessoas vão até ele. Exemplos: loja, café, salão, academia, clínica de bairro, pousada. É o caso da Triana e da VK Store.
  - As fotos mandam: 8 a 12 na página compacta, 12 a 20 na completa.
  - Hero com foto real sempre que houver.
  - Endereço e "como chegar" logo na segunda tela.
  - Fundos lisos e um só estilo de botão.
  - Sem efeitos, gradientes, partículas ou animação em loop.
- **Serviço**: as pessoas contratam. Exemplos: consultório, escritório, agência, estética. É o caso do Emagrecentro.
  - Fotos das pessoas, do espaço e do trabalho.
  - No máximo um diagrama.
  - Fundos lisos e uma faixa com a cor da marca.
- **Produto**: o produto aparece grande, com uma foto diferente em cada seção e cada promessa do texto mostrada em foto.
- **Software ou tecnologia**: só aqui cabem efeitos, fundo escuro, animações e telas do sistema.

Quando faltar foto do cliente, use foto de banco **do mesmo tipo de coisa** e avise no relatório que é provisória. Nunca a apresente como se fosse do cliente.

---

## 3. O piso: regras que nunca quebram (Hallmark e Jakub)

Toda página nossa passa nestes pontos antes de ir para o Matheus:

1. **Tokens.** Toda cor e toda fonte vêm de variáveis no `:root`. Nenhuma cor solta no meio do CSS.
2. **Animação.** Nada de `transition: all`. Nunca animar `width`, `height`, `top` ou `left`: use `transform` e `opacity`.
3. **Overflow.** Use `overflow-x: clip` no `html` e no `body`, nunca `100vw`.
4. **Grades com imagem.** Use `minmax(0,1fr)`. Títulos grandes levam `overflow-wrap: break-word; min-width: 0`.
5. **Foco.** Todo link, botão e campo tem `:focus-visible` aparente.
6. **Movimento reduzido.** Toda animação tem a alternativa `prefers-reduced-motion: reduce`, e o conteúdo aparece mesmo sem JavaScript.
7. **Nada inventado.** Nenhum número, depoimento, logo de cliente ou "+500 clientes" que o cliente não tenha confirmado. O Matheus já cobra isso, e o Hallmark também.
8. **Sem clichês de IA:**
   - gradiente roxo para azul;
   - card dentro de card;
   - emoji no lugar de ícone;
   - uma palavra em itálico solta no meio do título;
   - "role para baixo" com seta pulando;
   - fade-in em toda seção ao rolar;
   - parallax em texto.
9. **Primeira tela.** O título, uma frase e o botão principal aparecem em 1280×800 sem rolar.
10. **Pouco texto.** Cerca de 80 palavras por tela. O título do hero tem até 7 palavras e a frase de apoio até 12.
11. **Container.** Largura máxima fixa e centralizada. Em telas de 1920 crescem só as margens.
12. **Consistência:**
    - um estilo de botão principal;
    - uma largura de container;
    - um espaço entre colunas;
    - um raio de borda por nível;
    - no máximo duas famílias de fonte.

**Ferramenta.** O verificador do Hallmark roda na página e aponta as falhas. Ele está no repositório original, que não foi copiado. Para usar: baixar o Hallmark de novo e rodar `node scripts/sloplint.mjs pagina.html --render`.

---

## 4. Valores exatos (Jakub)

### Tipografia
- **Altura de linha:**
  - título grande: 1.1;
  - títulos: 1.2 a 1.3;
  - texto corrido: 1.5 a 1.6;
  - texto com 3 linhas ou mais: nunca abaixo de 1.4.
- **Espaçamento entre letras:**
  - títulos a partir de 24px: -0.01em a -0.02em;
  - rótulos em MAIÚSCULAS de até 14px: +0.05em;
  - texto corrido: 0.
- **Largura da linha:** 60 a 75 caracteres no texto longo.
- **Quebra de linha:** `text-wrap: balance` em títulos e `text-wrap: pretty` em parágrafos. Use `nowrap` em etiquetas e selos.
- **Números que mudam** (preços, contadores, tabelas): `font-variant-numeric: tabular-nums`.
- **Escala:** poucos tamanhos e pesos, com nomes de função (título, subtítulo, corpo, legenda). Corpo com 16px ou mais.

### Cor
- **Cor de destaque:** só uma ação por tela leva fundo colorido. As outras ficam neutras.
- **Um significado por cor:** se verde é "pago", não pode ser "novo" em outro lugar.
- **Paleta:** uma escala do claro ao escuro de cada cor, com o mesmo tom ao longo da escala.
- **Contraste:** pelo menos 4,5:1 no texto e 3:1 em ícones e bordas de campo. Meça na tela renderizada, não pelo código.
- **Preto e roxo:** nunca preto puro `#000` (use um quase preto). Nada de roxo ou lilás no design, a menos que seja a marca do cliente.

### Layout
- Agrupar com espaço, não com linhas.
- Alinhar tudo a bordas comuns.
- Uma ação principal por tela.
- Ordem por importância.
- Botões afastados das bordas.
- Prever textos maiores e nomes longos sem quebrar o layout.

### Movimento
- **Duração pelo tamanho:**
  - dica (tooltip): 150ms;
  - menu suspenso: 250ms;
  - modal ou gaveta: 350 a 450ms.
- **Saída:** mais curta que a entrada. Por exemplo, um menu abre em 250ms e fecha em 150ms.
- **Curva:** `ease-out` em tudo. Sem biblioteca, use `cubic-bezier(0.2,0,0,1)` para o que tem "peso".
- **Botão pressionado:** `scale(0.96)` em 150ms.
- **Escala de entrada:** menus entram de `scale(0.96–0.97)` e modais de `0.98–0.99`.
- **Entrada em sequência** (só no hero): título, frase e botões com 100ms de intervalo entre eles. Cada um vem de opacidade 0, 12px abaixo e 4px de desfoque, em 300ms.
- **Frequência:** quanto mais vezes a pessoa vê algo, menos ele deve se mexer. Painel do dia a dia quase não anima.

### Acabamento
- **Raio aninhado:** raio de fora = raio de dentro + espaçamento interno.
- **Sombra ou borda:** sombra para dar elevação, borda para dar estrutura (divisórias, tabelas, campos).
- **Hover:** só em dispositivos com mouse, `@media (hover:hover)`.
- **Ícones:**
  - espessura de traço combinando com o peso do texto;
  - um tamanho padrão;
  - não misturar ícone cheio com ícone de contorno no mesmo nível.
- **Alvo de toque:** no mínimo 44×44px no celular.

### Texto da interface
- Um termo para cada coisa: se o menu diz "Arquivar", a mensagem não diz "Mover para o arquivo".
- Botões dizem o que fazem: "Salvar produto", não "OK".
- Erros dizem o que fazer em seguida.

---

## 5. Por tipo de trabalho

| Trabalho | Usar |
|---|---|
| Site de loja ou serviço local | Tipo de negócio (seção 2), piso (seção 3), valores exatos (seção 4) e a skill `direcao-de-arte` |
| Painel do lojista | Jakub `better-ui`, `better-layout`, `better-colors` e `better-accessibility`. Movimento mínimo, números tabulares, uma ação colorida por tela |
| Proposta apresentada ao cliente | Frontend Slides: palco 1920×1080, HTML único, escala inteira no celular sem reorganizar |
| PDF de proposta ou protótipo | Mesmas regras de tipografia e cor. Pouco texto por página |
| Diagrama ou fluxo | Diagram Design: cada nó é uma ideia, cada linha carrega informação, destaque em 1 ou 2 nós, "o melhor ajuste costuma ser apagar" |
| Refazer o site atual do cliente | Ideias do Website Cloner: observar desktop e celular, medir valores reais, usar o texto e as fotos do próprio cliente |

---

## 6. Checklist anti-"cara de IA" (antes de mostrar ao Matheus)

- [ ] Escrevi o tipo de negócio e o conceito do cliente antes de começar?
- [ ] As fotos são do cliente, ou estão marcadas como provisórias?
- [ ] Algum número, depoimento ou selo foi inventado? (Se sim, tirar.)
- [ ] Título, frase e botão aparecem na primeira tela em 1280×800 e em 375px?
- [ ] Só uma ação colorida por tela?
- [ ] No máximo 2 fontes, poucos tamanhos e títulos com espaçamento negativo leve?
- [ ] Todas as cores vêm de variáveis?
- [ ] Nenhum gradiente roxo, emoji como ícone, card dentro de card ou fade-in em toda seção?
- [ ] Foco visível, `prefers-reduced-motion` e alvos de 44px no celular?
- [ ] Nenhuma rolagem horizontal em 375px?
- [ ] Renderizei e olhei as telas de desktop e celular?

---

## 7. Onde as referências discordam (decidir caso a caso)

- **Rótulos em MAIÚSCULAS espaçadas.** O Hallmark proíbe, porque virou vício de IA. O Jakub aceita, com +0.05em. Na Triana usamos de propósito, no estilo Ralph Lauren, porque combina com moda masculina de luxo. Regra prática: só quando a marca pede (luxo, moda, editorial), nunca como enfeite automático.
- **Fonte Inter.** O Stitch e o Frontend Slides dizem para evitar a Inter em sites "criativos". O Jakub e o UI/UX Pro Max a aceitam bem em interfaces. Na prática: Inter vai bem em painel e texto de apoio. No título e na identidade do site, prefira uma fonte com caráter que combine com a marca.
- **Animação.** Taste e Hallmark querem quase nada em lugares físicos e serviços. O Frontend Slides incentiva animação em apresentações. Em apresentação pode ter uma entrada bem feita. Em site de loja, só a entrada do hero e o hover.

---

## 8. Ideia para adotar: `DESIGN.md` por cliente

O Stitch e o Hallmark usam um arquivo curto por projeto com:
- clima (denso ou arejado, sóbrio ou ousado);
- cores com nome, código e função;
- fontes e escala;
- botões e cards;
- espaçamento;
- o que é proibido naquele cliente.

Sugestão: em cada cliente novo, criar `<cliente>/DESIGN.md` logo depois do briefing da Astrid. Assim, quem pegar o projeto depois (Matheus, Miguel ou outra sessão) mantém o mesmo padrão.

---

## 9. Liquid Glass (vidro líquido): como usar

O Matheus pediu para incluir esse efeito no nosso repertório (02/12/2026). Há dois caminhos:

**A) Kit verdadeiro (projeto em React).** Quando o projeto for feito em React 19 + Tailwind v4 (por exemplo, um painel mais elaborado), instalamos os componentes pelo comando oficial, um por vez:
`npx shadcn@latest add https://liquidglass.onemorethink.dev/r/<item>.json` (ex.: `button`, `tabs`, `switch`).
Regras do próprio kit:
- não editar os arquivos instalados nem reescrever o efeito; personalizar só pelas opções documentadas e pela variável `--glass-tint`;
- sem WebGL2 o componente mostra sozinho uma versão simples, então não criar alternativa própria.
Detalhes em `referencias-design/liquid-glass/SKILL.md`.

**B) Site HTML puro (nosso padrão).** O kit não roda aqui. Fazemos uma versão própria e simples em CSS, sem copiar o código dele:
```css
.vidro{
  background: color-mix(in srgb, var(--superficie) 55%, transparent);
  backdrop-filter: blur(14px) saturate(160%);
  -webkit-backdrop-filter: blur(14px) saturate(160%);
  border: 1px solid color-mix(in srgb, white 35%, transparent);
  box-shadow: inset 0 1px 0 color-mix(in srgb, white 45%, transparent), 0 8px 24px rgb(0 0 0 / .12);
}
@supports not (backdrop-filter: blur(1px)){ .vidro{ background: var(--superficie); } }
```
Testar o contraste do texto em cima da foto mais clara e da mais escura.

**Onde fica bonito (e onde não):** as regras do kit valem nos dois caminhos.
- **Vidro só nos controles:** menu fixo sobre a foto do hero, botão flutuante de WhatsApp, abas, filtros, um cartão pequeno sobre foto. Painéis, colunas e caixas grandes ficam lisos.
- **O vidro precisa de algo atrás para "dobrar":** foto, cor ou movimento. Em fundo liso e vazio vira uma pílula cinza, e aí use fundo colorido em vez de transparente.
- **Medidas:** cada linha de controles tem uma altura só, 40px ou 48px. Use 8px entre os controles e 12px entre as linhas. Dois botões de vidro a menos de 6px parecem um só.
- **Combinando com o tipo de negócio (seção 2):** em loja e serviço, use o vidro com moderação, em um ou dois elementos, como o menu e o botão de WhatsApp. É o "efeito único" da página, não o tema dela.
