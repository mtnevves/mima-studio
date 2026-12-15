# VK · Manual da marca
Identidade visual e briefing · dezembro de 2026 · MIMA Studio
(Versão em PDF: `VK-manual-da-marca.pdf`, gerada por `manual/gerar.py`. Mudou um, mude o outro.)

## 1. Briefing da marca
- **Quem é:** revenda de iPhone e produtos Apple em Sinop-MT. Vende só pelo WhatsApp e não tem loja física.
- **O que vende:** iPhone, Mac, iPad e AirPods, novos e seminovos. Também vende acessórios e Starlink. O novo segue lacrado e o seminovo é conferido por completo.
- **Mais procurados:** iPhone 17 Pro Max prateado e iPhone 18 Pro Max, em todas as cores.
- **Para quem:** classe média, usuário Apple, principalmente de iPhone. Quase todos chegam pelo celular, pelo Instagram, e fecham a compra no WhatsApp.
- **Posicionamento:** comprar iPhone com segurança e atendimento direto, sem sair de casa. O visual é de produto premium: escuro, limpo e com a foto como protagonista.
- **Atendimento:** WhatsApp **(66) 99262-7559**, de segunda a sábado, das 9h às 19h. Instagram **@vkstore.sinop**.

## 2. Nome, perfil e tom
- **Nome:** a marca é só **vk**, em minúsculas no logo. VK quer dizer **Vision & Knowledge** (visão e conhecimento). Não usar "Apple Store" no nome nem a maçã como marca.
- **Nome do perfil:** VK · iPhone e produtos Apple
- **Bio:**
  ```
  iPhone, Mac, iPad e AirPods
  Novos e seminovos
  Acessórios e Starlink
  Sinop-MT · Seg a sáb, 9h às 19h
  Chame no WhatsApp ↓
  ```
- **Tom de voz:** direto, seguro e próximo. Cada texto diz o que é, o que a pessoa ganha e o que fazer agora.
- **Usar:** fato concreto (modelo, memória, cor, condição) e uma ação só no fim, como "Chame no WhatsApp".
- **Evitar:**
  - emoji;
  - palavras como "imperdível", "corra" e "incrível";
  - "últimas unidades" sem número real;
  - citar concorrente;
  - prometer prazo ou garantia sem confirmação;
  - divulgar quantas vendas fez.

## 3. Logo
| Versão | Arquivo | Uso |
|---|---|---|
| Principal | `logo/vk-perfil.svg` | Círculo preto com o vk laranja. Foto de perfil e assinatura |
| Invertida | `logo/vk-invertida.svg` | Círculo laranja com o vk preto. Destaques e capas |
| Só as letras | `logo/vk-simbolo-{laranja,preto,branco}.svg` | Preto no fundo claro; laranja ou branco no escuro |

- As letras "vk" são em Unbounded ExtraBold, desenhadas em curvas: não dependem de fonte instalada.
- **Espaço livre em volta:** pelo menos a altura do "v".
- **Tamanho mínimo:** 16 px na tela e 96 px de largura nos posts.
- **Nos posts e stories:** sempre no canto superior esquerdo, a 72 px das bordas (80 px nos stories). Do outro lado fica um rótulo em maiúsculas espaçadas.
- **Não fazer:**
  - esticar ou achatar;
  - trocar a cor;
  - pôr sombra ou brilho;
  - pôr dentro de caixa ou fundo arredondado;
  - escrever "Apple Store" junto ou pôr a maçã ao lado;
  - usar sobre foto poluída sem sombra escura.

## 4. Ícones e foto de perfil
- `logo/vk-perfil-instagram-1080.png`: quadrado preto de 1080 px. O Instagram recorta em círculo.
- `logo/vk-perfil-natal.svg`: versão de Natal, com o gorro sobre o "v". Só em dezembro.
- `logo/app-icon-512.png` / `app-icon.svg`: ícone para atalhos e destaques.
- `logo/favicon.svg`, `favicon.ico`, `favicon-32.png`, `apple-touch-icon-180.png`: ícones para o navegador.

## 5. Cores
| Cor | HEX | RGB | Uso |
|---|---|---|---|
| Laranja vk | `#FF7A1A` | 255, 122, 26 | Marca, preços e destaques no escuro |
| Preto | `#0B0B0C` | 11, 11, 12 | Fundo principal dos posts |
| Cinza claro | `#F4F4F5` | 244, 244, 245 | Fundo claro (novidade, seminovo) |
| Laranja escuro | `#C2410C` | 194, 65, 12 | Laranja sobre fundo claro |
| Branco | `#FFFFFF` | 255, 255, 255 | Texto no escuro |
| Cinza borda | `#E4E4E7` | 228, 228, 231 | Divisões no claro |
| Cinza texto 1 | `#D4D4D8` | 212, 212, 216 | Apoio no escuro |
| Cinza texto 2 | `#A1A1AA` | 161, 161, 170 | Rótulos no escuro |
| Cinza texto 3 | `#52525B` | 82, 82, 91 | Apoio no claro |
| Cinza texto 4 | `#3F3F46` | 63, 63, 70 | Texto no claro |

**Contraste:**
- Laranja sobre preto: 7,5:1.
- Laranja escuro sobre o cinza claro: 4,7:1.
- Laranja sobre o cinza claro: só 2,4:1. Por isso, no fundo claro, o texto laranja usa `#C2410C`.

## 6. Tipografia
- **Unbounded:** títulos, preços e números.
  - Pesos: 600 nos títulos dos posts; 700 e 800 no logo e nos preços.
  - Espaçamento entre letras: −0,035em.
  - Licença OFL. Arquivos em `marca/fontes/`.
- **Inter:** textos de apoio e legendas, nos pesos 400, 500 e 600. Vem do Google Fonts, com licença OFL.

| Escala nos posts (1080 × 1350) | |
|---|---|
| Título | 56 a 80 px · Unbounded 600 |
| Preço | 64 a 96 px · Unbounded 800 |
| Apoio | 32 a 34 px · Inter 400/500 |
| Chamada | 34 px · Inter 600, laranja, com → |
| Rótulo | 24 a 28 px · Inter 600, maiúsculas, +0,2em |

## 7. Elementos gráficos
- **Luz laranja:** brilho suave atrás do produto (`radial-gradient` com `rgba(255,122,26,…)`). É discreta e nunca vira uma mancha forte.
- **Foto que dissolve:** a foto se funde ao fundo com degradê, sem moldura e sem recorte aparente.
- **Rótulo e seta:** o rótulo vai em cima, com letras espaçadas. A seta laranja guia a leitura e o último item fica laranja.
- **Chamada em texto:** a ação é texto laranja com seta, por exemplo "Chame no WhatsApp →". Não usar botão.
- **Regra da marca:**
  - Nos posts, nada de canto arredondado, botão em pílula, cartão, caixa, faixa ou linha divisória.
  - Espaços em múltiplos de 8 px.
  - Separar com espaço; destacar com cor e degradê.

## 8. Fotografia
- Produto real, com qualidade de estúdio, grande e como protagonista. Fundo escuro ou neutro, luz quente e suave.
- **Prioridade:**
  1. Fotos do próprio cliente, dos aparelhos em estoque.
  2. Banco de imagens com licença livre (Pexels), com o crédito anotado em `fotos/estudio/LICENCAS.md`.
- **Não usar:**
  - foto oficial da Apple ou de imprensa;
  - render 3D ou aparelho fictício;
  - foto encenada ou artificial;
  - reflexo de quem fotografou;
  - a mesma foto em semanas diferentes.
- **Fotos por tipo de post:** post de data (Natal, presente) pede contexto: produto com presente, árvore ou mão. Oferta pede o produto isolado.

## 9. Posts do feed
- **Formato:** 1080 × 1350 (4:5), imagem única. São 6 por semana: 2 na segunda, 2 na quarta e 2 na sexta.
- **Grade:**
  - Margem de 72 px.
  - Topo: logo e rótulo.
  - Meio: a foto.
  - Base: título, apoio e chamada.
  - O texto nunca fica em cima do produto.
- **Texto:** título de 2 ou 3 linhas curtas, um apoio com fato concreto e uma ação.
- **Geração:** `instagram/modelos/gerar.py` ("linha estúdio": e_dica, e_oferta, e_passos, e_duelo, e_lista, e_par, e_historia, e_alem).

## 10. Stories
- **Formato:** 1080 × 1920. O topo fica livre até 200 px e a base a partir de 1760 px, onde fica a interface do Instagram.
- **Estrutura:**
  - No topo, logo e "SINOP · MT".
  - Saudação curta e foto.
  - Na base, o WhatsApp em destaque, o horário e o @.
- **Versões:** escura e clara, alternando. O story de produto traz modelo, condição e um destaque (ex.: "Peça única. Sai hoje.").
- **Geração:** `instagram/stories/gerar.py` (dia a dia) e `produto.py` (produto).

## 11. Onde estão os arquivos (a partir de `VK - STORE/vk-store/`)
| Caminho | O que tem |
|---|---|
| `marca/logo/` | Logo em SVG e PNG: principal, invertida, só as letras, perfil, Natal, favicon e ícone |
| `marca/fontes/` | Unbounded 600, 700 e 800 (woff2) e a licença OFL |
| `marca/VK-manual-da-marca.pdf` / `.md` | Este manual |
| `instagram/modelos/gerar.py` | Posts da linha estúdio, a partir do `posts.json` da semana |
| `instagram/stories/` | Stories do dia a dia e de produto |
| `instagram/COPY.md` | Regras de texto e legenda |
| `APRENDIZADOS.md` | Histórico de correções e checklist antes de entregar |
| `fotos/estudio/LICENCAS.md` | Origem e licença de cada foto |

Dados da loja confirmados pelo cliente até 08/12/2026.
