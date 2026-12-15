# Skills da pasta MIMA

Levantamento de 07/12/2026. São 24 skills na pasta. Duas estão ativas no projeto. As outras 22 são material de referência do Polaris, guardado em arquivos: o Polaris lê como guia, mas elas não carregam sozinhas.

## Ativas no projeto
Ficam em `.claude/skills/` e carregam automaticamente para quem abrir a pasta (inclusive pelo GitHub).

| Skill | Para que serve |
|---|---|
| direcao-de-arte | Direção de arte da MIMA: sites, posts, carrosséis, PDFs de proposta, logo e mockups, sempre com a cara do cliente e sem "cara de IA" |
| design-carrosseis-instagram | Analisa, planeja e refaz carrosséis de Instagram slide a slide: diagnóstico, hierarquia, tipografia, cores, ritmo, prompts de imagem e checklist. Adicionada em 08/12/2026 |

## De referência (Polaris)
Ficam em `agentes/polaris/referencias-design/`. O resumo delas está em `REFERENCIAS-DESIGN.md`. Para usar alguma como skill de verdade, é preciso instalá-la.

### Criar peças
| Skill | Para que serve |
|---|---|
| hallmark | Sites e páginas novas que parecem desenhadas, não geradas |
| taste-skill (design-taste-frontend) | Gosto e acabamento no front-end |
| ui-ux-pro-max | Design de interface para web, mobile e desktop |
| frontend-slides | Apresentações em HTML com animação, ou conversão de PowerPoint |
| diagram-design | Diagramas de marca: fluxo, linha do tempo, organograma e outros |
| liquid-glass | Efeito de vidro líquido em apps React |
| build-design | Constrói a interface a partir de um arquivo do Figma ou de uma imagem |

### Melhorar o que já existe (conjunto Jakub)
| Skill | Para que serve |
|---|---|
| better-interface | Revisa uma tela inteira e devolve um relatório com prioridades |
| better-layout | Alinhamento, ordem de leitura e comportamento ao redimensionar |
| better-typography | Escala, espaçamento e quebra de texto |
| better-colors | Paleta, nomes das cores e contraste |
| better-ui | Acabamento: cantos, sombras, ícones |
| better-motion | O que animar e com que tempo e curva |
| better-writing | Textos de botão, erro e tela vazia |
| better-accessibility | Teclado, leitor de tela e acessibilidade (WCAG 2.2) |
| interface-review | Revisa uma mudança (branch ou PR) procurando problemas de interface |
| break | Testa um componente em todos os cenários possíveis |
| state-machine | Mostra todos os estados de um componente numa página de teste |
| variant | Cria várias versões de um componente para escolher |
| explain-interface | Explica como um site ou efeito foi feito, a partir de um link ou print |
| upskill | Estuda o projeto e sugere skills e automações novas |
| afk | Trabalha sozinho enquanto você está fora e deixa um relatório |

## Fora da pasta
Cada pessoa também pode ter skills pessoais instaladas no próprio Claude, como a `design-profissional` do Matheus. Elas não vêm no repositório, então o outro sócio só as tem se instalar por conta própria.

## Quais usar em cada peça
- **Site, PDF, post, carrossel:** `direcao-de-arte` (já ativa).
- **Carrossel ou post de Instagram:** `design-carrosseis-instagram` junto com a `direcao-de-arte`.
- **Site novo com cara própria:** `hallmark` e `taste-skill` como guia.
- **Revisão final:** `better-colors`, `better-typography` e `better-layout`.
