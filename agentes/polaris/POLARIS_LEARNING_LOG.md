# POLARIS — Registro por projeto

Um bloco por projeto: o que foi feito, o que funcionou, o que deu errado, o que ficou pendente. Padrões que se confirmarem vão para `POLARIS_KNOWLEDGE.md`.

---

## Movi Auto Center — site de demonstração (13/11/2026)

**Pedido do Matheus:** protótipo moderno e minimalista com a paleta da empresa (preto, laranja, branco), a partir de prints do Instagram e do Google.

**Entregue:** `projetos/movi-auto-center/index.html` e `projetos/movi-auto-center/movi-auto-center.zip` (copiado em `MIMA/`). Seções: topo, abertura com Combo Revisão Completa, serviços, combo, oficina (galeria de ilustrações), diferenciais, como funciona, nota do Google, contato com mapa.

**Funcionou:** tipografia condensada em itálico lembrando a logo; logo refeita em SVG vetorial depois de o Matheus pedir mais nitidez; galeria de ilustrações SVG no lugar de fotos; menu mobile.

**Deu errado:** `moviauto.com.br` não abriu por erro de certificado, então o conteúdo veio só dos prints. Menu quebrou linha em ~1024 px ao incluir o item "Oficina" (corrigido). Sem fotos reais.

**Pendente / confirmar:** horário de funcionamento é provisório ("Seg a Sex · até 17:30 (confirmar)"); logo é reprodução minha, não o arquivo original; fotos reais da fachada, do alinhamento e da equipe; o Matheus sobe o zip na Vercel sozinho.

---

## Triana Multimarcas — site de demonstração (13/11/2026)

**Pedido:** via Astrid (`projetos/triana-multimarcas/PROMPT-site.md`).

**Entregue:** `projetos/triana-multimarcas/index.html` e `projetos/triana-multimarcas/triana-multimarcas.zip` (index.html + `fotos/` vazia). Verde-garrafa, creme e madeira, títulos em serifada, logo recriada em SVG, JSON-LD `ClothingStore`, WhatsApp com mensagem pronta por categoria, sem preços e sem marcas.

**Funcionou:** blocos de cor com comentário no HTML indicando a foto de cada espaço; conferido em desktop e celular, sem rolagem horizontal.

**Deu errado:** a linha "Prévia criada por MIMA Studio" ficou escondida atrás do botão flutuante (corrigido com `padding-bottom` no rodapé). A pasta `fotos/` não existia, foi criada vazia.

**Pendente / confirmar:** fotos (abertura, 6 categorias, 3 do ambiente); marcas trabalhadas; bairro (Centro no Google, Jd. dos Estados no Instagram); `og:image` depois que houver foto.

---

## Abrace Malwee CG — proposta em PDF (13/11/2026)

**Pedido:** via Astrid.

**Entregue:** `projetos/abrace-malwee/Abrace-Malwee-Proposta.pdf` (A4, 3 páginas) e `proposta.html`. Capa, situação atual (Google 4,6/172 e loja online; Instagram vazio e página sem a cara da loja), proposta com dois mockups de celular, próximo passo.

**Funcionou:** verde `#0B5430` lido do cabeçalho da loja online; "Abrace Malwee CG" em tipografia, sem o logo oficial; mockups em HTML/CSS; conferência página a página por imagem.

**Ajustes feitos na revisão:** espaço vazio nas páginas 2 e 3 (aumentei proporções e usei `zoom` nos celulares); "Sem compromisso" repetido (removi o selo); frase da introdução suavizada para não afirmar algo que não foi medido.

**Pendente / confirmar:** os números (4,6, 172 avaliações, 0 posts e 7 seguidores) vieram da mensagem da Astrid e não foram reconferidos; mockups ilustrativos, sem fotos reais; avatar "AM" provisório.

---

## Triana Multimarcas — vitrine com login e painel do lojista (14/11/2026)

**Pedido do Matheus:** a Triana gostou do protótipo; evoluir para mostrar na segunda-feira como funcionaria: login do dono, subir/tirar fotos, preço, estoque e vendas ("tenho 3 camisas, vendi as 3, bate com o que calculei"), análise do Google, login que não pareça feito por IA, e explicar o que é preciso (banco, framework, Python).

**Entregue:** `projetos/triana-multimarcas/` com `index.html` (vitrine com 22 peças, filtro, ficha da peça, tamanhos, WhatsApp com a peça), `admin/index.html` (login + painel: Resumo, Peças, Vendas, Visitas), `triana-store.js` (dados no navegador, trocável por banco) e `PLANO-TECNICO.md`. Zip atualizado (48 arquivos, 3,7 MB). Fotos novas (38 do Instagram) viraram 35 WebP 4:5 em `fotos/produtos/`.

**Funcionou:** login em duas colunas (foto da loja + formulário com campos sublinhados, sem gradiente, sem botões sociais); painel mobile com abas inferiores; foto do celular reduzida no navegador antes de guardar; "Entraram / Vendidas / Previsto / Realizado" por peça respondendo à pergunta do dono; mesma origem (localStorage + IndexedDB) faz a peça nova aparecer no site na hora; vitrine põe peças esgotadas no fim.

**Deu errado e foi corrigido:** `fld()` devolvia texto e eu usava `appendChild` (criei `fe()`); grade do painel estourava a largura (`minmax(0,1fr)`); rótulos do gráfico minúsculos e colidindo; preço aparecia "249,9" (agora `toFixed(2)`); algarismos da Cormorant ficavam "antigos" (`lining-nums`).

**Fatos conferidos (nov/2026):** Vercel Hobby é só uso pessoal/não comercial (termos); Supabase gratuito pausa após 1 semana sem uso (500 MB banco, 1 GB arquivos, 5 GB tráfego); API do Perfil da Empresa no Google exige pedido de acesso e aprovação.

**Pendente / confirmar:** nomes, categorias e preços das peças são inventados (de exemplo, avisado no site); fotos 02 e 06 (homem de polo marrom) não usadas por falta de autorização conhecida; fotos mostram etiquetas de marca; vídeo mp4 não usado; logo ainda é recriação; `og:image`; preço e escopo a alinhar com a Astrid; Matheus sobe o zip sozinho (Hobby não serve para site comercial); senha da demo é conferida no navegador, sem segurança, só para demonstração.

---

## Triana Multimarcas — segunda rodada: organização do site, painel e nitidez (14/11/2026, noite)

**Retorno do Matheus:** painel muito reduzido (sobrava espaço), logo e fotos do login sem nitidez, gráficos difíceis de ler, faltava aba de configurações, filtro de período maior, mais tamanhos além de P/M/G/GG, registro de venda com informação demais; no site, localização só no fim, "A loja" e "Ocasiões" soltas, peças sem destaque, sem padrão (referência: Ralph Lauren).

**Feito:** site em páginas por rota (`#/`, `#/colecao/<cat>`, `#/ocasiao/<x>`, `#/loja`, `#/visite`) com barra fixa de endereço, horário e "aberto agora", menu com categorias e ocasiões, Início em ordem de importância (abertura, categorias, novidades, ocasiões, avaliações+endereço), Coleção com filtros (categoria, tamanho, disponibilidade, preço). Painel em largura total (fonte escala com a tela), ícones novos, aba Configurações (WhatsApp, meta, alerta de estoque, preços, modelos de tamanhos, exportar CSV), período (hoje/7/30/90/mês/datas), comparação com o período anterior, meta do mês, formas de pagamento, venda em 3 passos, tamanhos avulsos por peça. Logo refeita em vetor com texto em curvas (Noto Serif Display). Fotos de destaque reexportadas das originais de 3000 px.

**Funcionou:** paleta de gráficos validada com o script do skill dataviz (ordem violeta, verde, azul, laranja passou nas checagens de daltonismo); gráfico de barras em HTML/CSS com eixo, média e dica ao passar o mouse; configurações que mudam o site de verdade (WhatsApp, preços).

**Deu errado e foi corrigido:** `backdrop-filter` no cabeçalho prendeu o menu móvel `position:fixed` (menu ficou com altura 0); barra de período estourava a largura no celular (`min-width:0`); parêntese faltando que quebrou o painel; capturas do navegador do app vêm um quadro atrasadas (tirar duas).

**Logo:** o Matheus mandou a imagem original (150 px); redesenhei em vetor fiel a ela, comparando lado a lado em screenshot, e troquei nos dois HTML e no SVG.
**Pendente:** arquivo de origem da logo (a atual é redesenhada da imagem de 150 px); rotas com `#` não são boas para SEO (versão real precisa de URLs próprias); fotos 02 e 06 continuam de fora; preços e peças de exemplo.

### Triana, rodada 3 (14/11/2026, noite)
**Retorno do Matheus:** fontes sem padrão; rodapé desorganizado; A loja com vazio; Ocasiões e Avaliações/Visite sem nexo; dois submenus abertos juntos; login sem a identidade da loja; painel grande demais; Configurações crua (sem cor, muito texto).
**Feito:** uma serifada (Noto Serif Display, mesma família da logo, peso 400, sem itálico) + Inter; cartões com foto em cima e texto embaixo para categorias e ocasiões (fotos novas); bloco Visite com foto + endereço + nota do Google; A loja com números, galeria e avaliações; rodapé em colunas iguais (padrão Ralph Lauren); submenu controlado por JS (um por vez); login com painel verde e logo grande; painel em 15px, números em Inter, cartões com ícone colorido; Configurações em cartões com ícone, prévia, botões +/− e edição de tamanhos em pílulas.


## VK Store (Sinop-MT) · 24/11/2026
- Fechado só Instagram, R$ 380/mês; site da proposta ficou fora. Memória do cliente: `projetos/vk-store/instagram/` (CONTRATO-E-ROTINA, BANCO-DE-CONTEUDO, REFERENCIAS).
- Rotina: cronograma sábado 6h (tarefa agendada), aprovação e artes no sábado, fechamento domingo, posts seg/qua/sex.
- Primeiras artes: carrossel "iPhone usado" (25/11) e Black Friday ou novidade 18 Pro (27/11). Sem retorno do cliente ainda.
- Técnico: PNG pelo Chrome headless com janela mais alta (1600) e corte em 1350; `exportar.py` reutiliza o CSS dos modelos.
- Feedback do Matheus (24/11): 6 posts por semana (2 por dia), sem carrossel, produto real e não render; questões legais da loja são com o cliente. O carrossel de 25/11 foi descartado.

### VK · kit de perfil e post de visual novo (24/11/2026)
Kit do Instagram (perfil, bio, 6 capas de destaque, guia) em zip; post de estreia com logo inteira e assinatura da MIMA. Semana reduzida a 2 posts a pedido do Matheus. Em post que apresenta a marca, não cortar a logo. Ainda sem retorno do cliente.

- VK (24/11, noite): fotos de estúdio e posts minimalistas aprovados pelo Matheus. Cronograma passa a ser texto de WhatsApp. Ciclo de melhoria em `projetos/vk-store/APRENDIZADOS.md`.

- VK (25/11): sem balões arredondados; degradê com desfoque integrado à foto; 36 modelos com código e montagem da semana por `modelos/novo.py`. Aguardando aprovação.

---

## Emagrecentro Campo Grande — PDF de protótipo: site, agendamento e gestão (28/11/2026)

**Pedido:** via Astrid (`projetos/emagrecentro/BRIEFING-astrid.md`), em sessão separada. PDF (não o site) com site, agendamento online, profissionais, fluxo de atendimento, serviços, sobre e gestão. Eles já têm sistema de gestão (resposta automática ao Matheus), então o foco é o agendamento.

**Entregue:** `projetos/emagrecentro/Emagrecentro-Prototipo.pdf` (A4, 7 páginas) e `prototipo.html`; `PESQUISA-polaris.md` (fontes e dados conferidos) e `CONCEITO.md` (3 direções e a escolhida). Páginas: capa, ponto de partida, o site (navegador), unidade e equipe (2 celulares), agendamento (3 celulares + lembrete), fluxo cliente × equipe, gestão (painel) + próximo passo.

**Conceito:** "Linha do cuidado": azul `#084482` lido do site da rede, papel quente, névoa azul, Instrument Serif (itálico numa palavra, conversa com os posts deles) + Manrope. Rosa descartado: é o laço da foto de perfil (provável Outubro Rosa); destaques e rede são azul-marinho.

**Pesquisa (fatos):** Maps 4,7/68, R. Pedro Celestino 1815, seg–sex 9–19, sáb 8–12, **sem site no perfil**. Instagram 25,3 mil, link da bio é WhatsApp com número **diferente** do Google. Rede: franquia com 450+ unidades e app próprio de cliente; "agendar avaliação" da rede é formulário de contato; a página de MS da rede lista só Três Lagoas.

**Deu errado e foi corrigido na conferência:** site no navegador estourava o rodapé (recorte com `height` + `overflow:hidden` no fim de uma linha de cartões); dois celulares sobrepostos escondiam informação (lado a lado com deslocamento vertical); rótulos de status sobre o título dos blocos da agenda (bolinha colorida + legenda); botões escondidos atrás do botão fixo do celular; texto solto virando item de grid; agenda pulando 12h; KPI que não batia com os blocos; duas frases que afirmavam mais do que foi medido.

**Pendente / confirmar:** qual WhatsApp é o de agendamento; tratamentos da unidade (lista veio da rede + "facial" do nome no Google); equipe, durações, horários e números do painel são exemplo; regras da franqueadora para site de unidade; o que o sistema atual faz e se aceita integração; custo da API oficial do WhatsApp; sem fotos da unidade (blocos "em breve").


## 02/12/2026 — Estudo de repositórios de design (11 repos enviados pelo Matheus)
Lidos: Jakub's Skills, Hallmark, Taste Skill, UI/UX Pro Max, Frontend Slides, Diagram Design, Archify, Liquid Glass, Scroll World, AI Website Cloner e Google Stitch Skills. Resumo prático em `REFERENCIAS-DESIGN.md`; textos originais (MIT) com licença e origem em `referencias-design/`.
**Liquid Glass:** o Matheus pediu para incluir. Kit verdadeiro em projeto React; em HTML puro, versão própria em CSS (`REFERENCIAS-DESIGN.md` seção 9).
**Ficou de fora e por quê:** Scroll World (vídeos pagos por clipe, só serve a marca de tecnologia), Archify (técnico demais), Cloner (só para refazer site do próprio cliente).
**Decisão registrada:** maiúsculas espaçadas só quando a marca pede (ex.: Triana, luxo masculino); Inter ok em painel, título com fonte de caráter; `DESIGN.md` por cliente novo.
