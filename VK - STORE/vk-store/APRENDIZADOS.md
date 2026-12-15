# VK · aprendizados (ciclo de melhoria)

## Como funciona
1. **Antes** de qualquer trabalho: ler este arquivo e aplicar as regras.
2. **Antes de entregar:** passar no checklist.
3. **A cada correção do Matheus ou retorno do cliente:** na mesma hora, registrar no histórico (o que foi dito, causa, regra nova). Se a regra já existia e foi quebrada, marcar REPETIDO e levar para o checklist.
4. **Todo sábado:** reler o histórico, juntar regras duplicadas, apagar as que caíram e anotar os posts aprovados sem mudança (o que repetir).
5. Regra que serve para outros clientes vai também para `agentes/polaris/POLARIS_KNOWLEDGE.md`. Arquivos SYSTEM só mudam com aprovação do Matheus.
6. Feedback mais recente vence o antigo. Não generalizar além do que foi dito.

## Checklist antes de entregar
- [ ] Fiz só o que foi pedido, na quantidade pedida? Imagem única?
- [ ] Foto com qualidade de estúdio, sem reflexo de quem fotografou, sem recorte aparente?
- [ ] Minimalista: 1 foto grande, vk pequeno, título de até 2 linhas, 1 apoio?
- [ ] "Curiosidade" é da loja, não do iPhone?
- [ ] Todo fato da loja foi confirmado pelo cliente ou está marcado para confirmar?
- [ ] Legenda curta, sem emoji, com uma ação só no fim?
- [ ] Texto para o cliente é mensagem de WhatsApp, não PDF?
- [ ] Sem linhas, sem faixa, sem caixa e sem canto arredondado? Degradê integrado? Espaços em múltiplos de 8 px?
- [ ] @vkstore.sinop e (66) 99262-7559? Nenhuma foto repetida entre posts e stories?
- [ ] Usei um modelo de `instagram/modelos/`, sem texto em cima do produto e sem [campo] vazio?
- [ ] Olhei a imagem final em tamanho real?
- [ ] Não repeti alerta legal, que é assunto do cliente?

## O que foi aprovado (repetir)
- 24/11 · fotos de estúdio do Pexels e posts "Visual novo" (laranja no preto) e "A VK não tem loja física" (branco no claro): "gostei das fotos", "ficou boa".

- 28/11 · linha "estúdio" (posts de 30/11 com foto protagonista, fundo escuro, luz laranja, título 600): "Aprovado". É o padrão atual.
- 26/11 · calendário interno mensal com um foco por semana: "gostei", "não tem nada a melhorar".
- 25/11 · os 36 modelos (M01 a M36): "gostei muito", "parece até muito profissional". É o padrão; não redesenhar sem pedido.
- 25/11 · modelo de lista "Para levar hoje".
- 25/11 · logo em cima + só o nome do tema no canto; tamanho das fontes; Comparação; Seminovo com preço, bateria, memória e garantia.

## Histórico
| Data | Retorno do Matheus | Regra |
|---|---|---|
| 24/11 | Eram 6 posts por semana, não 3 | Confirmar a quantidade no CONTRATO-E-ROTINA antes de planejar |
| 24/11 | Carrossel é cobrado à parte | Só imagem única |
| 24/11 | Nada de produto fictício | Sem renders 3D |
| 24/11 | Garantia e troca são com o cliente | Não travar nem repetir alerta |
| 24/11 | Curiosidade é da loja | Curiosidade = empresa; dica de iPhone é outro pilar |
| 24/11 | Visual novo podia ter mais requinte | Menos elementos, mais respiro, foto protagonista |
| 24/11 | Fotos pareciam tiradas de celular | Só qualidade de estúdio |
| 24/11 | Cronograma não precisa ser PDF | Texto de WhatsApp em `cronogramas/AAAA-MM-DD.txt` |
| 25/11 | Dúvida sobre o padrão das fotos em 6 posts por semana; pediu modelos em que só se troca a informação | Usar `instagram/modelos/`; foto sempre no tom da marca; layout não muda de semana para semana |
| 25/11 | Não gosta de linhas horizontais (modelo 1) | Sem filetes: separar com espaço |
| 25/11 | Faixa laranja da promoção muito grande, pouco integrada | Painel fosco sobre a foto, sem faixa chapada |
| 25/11 | Queria mais modelos (18) e espaçamento padronizado em px | 18 modelos; margens e vãos em múltiplos de 8 px na arte final |
| 25/11 | Cuidar do copy, que ajuda a vender | Ver `instagram/COPY.md`: gancho, motivo, ação |
| 25/11 | Balões e cantos arredondados (botões e painéis) têm cara de IA | VK: nenhum canto arredondado, nenhum botão em pílula, nenhum cartão; chamada é texto com seta |
| 25/11 | Gostou da cor do fosco, mas quer integrado | Nada de caixa: degradê com desfoque que cresce da foto até o texto |
| 25/11 | Quanto mais modelos, melhor; o trabalho precisa ser rápido | Montar a semana por código de modelo (`modelos/novo.py`); só preencher informação |
| 25/11 | Gorro de Natal é no V | Foto de perfil de Natal: gorro sobre o V |
| 25/11 | Não entendeu o comando `novo.py` | Comandos são trabalho meu: o Matheus só manda os dados no chat. Explicar sem linguagem técnica |
| 25/11 | Cliente trocou o número de atendimento | Usar (66) 99215-8231 em artes, legendas e links; o antigo não usar |
| 26/11 | Quer cronograma interno mensal (Matheus e agente); o cliente só recebe o semanal | Manter `instagram/calendario/`; montar cada semana a partir dele; criar o mês seguinte no último sábado |
| 26/11 | Ao mandar a semana, explicar ao cliente o foco e o porquê | Mensagem abre com o foco da semana e traz um motivo por post (`cronogramas/2026-11-30.txt`) |
| 26/11 | Quer mandar os moldes dos posts junto com o cronograma da semana | Mensagem semanal sempre com a prévia das 6 artes (`modelos/previa.py`) |
| 26/11 | Pediu mais modelos | 12 novos (M37 a M48), aguardando aprovação |
| 28/11 | Achou feia a prévia da semana de 30/11; quer mais bonito e profissional | Todo post com foto grande como protagonista; nada de fundo chapado só com texto; usar a linha `e_` (estúdio) |
| 28/11 | Não repetir imagem nem usar foto parecida com post já feito; buscar mais fotos e modelos | Banco ampliado (14 fotos); trava em `gerar.py`; conferir antes de enviar |
| 28/11 | Cliente não quer "Indique e ganhe" | Não propor de novo sem pedido |
| 28/11 | Dicas do post de iPhone usado difíceis de entender; semana é de Cyber Monday | Dica em linguagem do dia a dia, sem termo técnico (IMEI, Anatel, histórico de peças), ligada à data da semana |
| 28/11 | Cliente quer o 18 Pro Max da oferta em azul | Na oferta, a foto mostra a cor pedida; confirmar a cor antes de gerar |
| 28/11 | Comparativo mal organizado | Comparação centralizada: colunas simétricas, eixo no meio |
| 28/11 | Post da história apagado, tela sem nada e aparelho que não é o citado | Foto clara, tela acesa; o aparelho mostrado é o que o texto cita |
| 28/11 | Foto da lista com aparelhos antigos | Só aparelhos atuais (ou sem sinal claro de geração antiga: botão redondo, bordas grossas) |
| 28/11 | Quer mais referências de celulares: cores atuais e qualidade | Buscar fotos recentes e coloridas antes de repetir o banco |
| 28/11 | Cliente quer modelos de story "já estamos atendendo" para postar (7) | `instagram/stories/`; 1080×1920, identidade VK, número novo |
| 29/11 | Stories saíram com o @ antigo (@vk.applestore) | Instagram agora é **@vkstore.sinop**. Antes de gerar arte com @ ou número, usar o dado mais recente do perfil |
| 29/11 | Foto do comparativo repetida em um story (REPETIDO: foto repetida) | Conferir repetição também entre stories e posts da semana antes de entregar |
| 30/11 | Cliente pediu story de um aparelho com foto real dele (iPhone 17 verde) | `instagram/stories/produto.py` + um JSON em `stories/produtos/`; foto em `fotos/cliente/`. Só os dados que ele mandou; sem preço, usar "Valor no WhatsApp" |
| 30/11 | No story do aparelho: tirar o número do WhatsApp, sem preço; chamar atenção de peça única que sai hoje; é seminovo | Story de produto: dizer "Seminovo", fechar com urgência grande ("Peça única. Sai hoje."), sem número e sem preço |
| 05/12 | Prefere receber a semana numa página (artefato) com as imagens, opções bem detalhadas (A/B por post, motivo, legenda, o que falta pedir) para comentar e mandar ao cliente | Montar `semanas/AAAA-MM-DD/revisao/index.html` e publicar como artefato; enviar o link |
| 05/12 | Passo a passo só com 01, 02, 03 ficou pouco estruturado; quer seta | Passo a passo: uma etapa por linha, com seta laranja entre elas e a última em laranja (`setas: 1` no e_dica) |
| 05/12 | Sexta 2: foto de escritório e enquete de cor pareceram artificiais; gostou do conteúdo "Além do iPhone" | Evitar foto de cena montada (mesa de escritório, flat lay); lista de produtos como protagonista (`e_alem`) |
| 05/12 | Aprovou 1A (carga 80%), 3A (mito carregar à noite); gostou da foto e da cor dos AirPods (2A e 2B) | Repetir: dica útil com caminho no Ajustes; mito ou verdade; foto de produto isolado e nítido |
| 07/12 | Cliente escolheu: bateria 80%, oferta AirPods Pro 3 (R$ 2.200,00), seminovo (falta a lista), presente se escolhe cedo, combo (vai mandar os produtos depois) e Além do iPhone. Não quis o mito nem as enquetes. Matheus pediu para aprimorar as fotos | Oferta com preço e produto isolado vence enquete para este cliente. Fotos tratadas (`-hd`: contraste e nitidez leves) e produto inteiro no quadro, sem encostar no texto |
| 07/12 | Matheus autorizou preencher a lista do seminovo sem esperar o cliente | Itens usados: bateria, tela, câmeras e Face ID (autorização do Matheus, não confirmado pelo cliente) |
| 07/12 | "Presente se escolhe cedo" com só um MacBook ficou com pouca coisa | Post de tema (Natal, presente) pede foto com contexto: produto + presente/árvore (ex.: 40595639). Foto de produto isolado fica para oferta |
| 07/12 | Matheus mandou trocar o WhatsApp para (66) 99262-7559 (é o número que tinha saído em 25/11) | Vale (66) 99262-7559 em artes, legendas, stories e links (wa.me/5566992627559). O 99215-8231 não usar mais. Arquivos de semanas já entregues ficaram como estavam |
| 13/12 | Semana de 14/12 (semana do 13º) montada a partir do calendário: dica vender o antigo, seminovo da semana, 17 × 18 Pro Max, troca do usado, ofertas de Natal, faltam 7 dias. Quatro dependem do cliente ([ ] na arte) | `e_duelo` aceita `linhas` e `tamanhos` (ex.: Memória e Preço) para comparar sem ficha técnica. Fotos novas: 16004744, 8939114, 10914594. Passo a passo da troca é suposição até o cliente confirmar |
| 13/12 | Não gostou do iPhone antigo e sem graça da dica; pediu a comparação melhor e com um iPhone 18; a foto da troca estava vazia; nas ofertas de Natal, quis fundo de Natal desfocado e o iPhone no centro | Aparelho da foto precisa ser bonito e atual, mesmo em tema de "antigo". Foto de passo a passo precisa de ação (mãos, gesto), não só objeto parado. Novos modelos: `e_versus` (claro, dois aparelhos e dados embaixo de cada um) e `e_natal` (foto2 desfocada de fundo + iPhone no centro). Não existe foto livre do iPhone 18: usar aparelho da linha Pro atual e pedir foto ao cliente |
| 13/12 | Ofertas de Natal: quer o iPhone em pé (não deitado na mão) e centralizado. Troca: aumentar a fonte do texto de baixo e o espaçamento | Em oferta, aparelho de pé e de frente, no centro (ex.: 12794497, no suporte). `e_passos` agora usa colunas grandes (número 44, texto 38 em branco, vão 40) |
| 13/12 | Mandou desenho de como quer a oferta: vk e rótulo no topo, título "Oferta de Natal" à esquerda, iPhone no centro, informações embaixo à esquerda, sem nada encostando. Na troca, viu sombra preta no canto direito | Oferta de data comemorativa segue o desenho (e_natal com corpo 96, preço 88, aparelho entre título e informações). Em `e_passos`, usar "quadro" com a foto na largura toda para não sobrar a faixa preta à direita |
| 13/12 | Achou muito feia a oferta de Natal (fundo acinzentado, aparelho antigo, foto borrada nas bordas) | Oferta de data: aparelho atual RECORTADO, nítido, em pé no centro, com sombra no chão e brilho laranja atrás; Natal escuro e desfocado no fundo (`e_natal` com `recorte`, fundo 34689715). Nada de mesclar foto com borda esfumaçada |
| 14/12 | Pediu cartão de visita (refs.: Seethal, Dr. Montoya; desenho: frente com vk + "Store", verso com QR à esquerda e lista iPhone, AirPods, MacBooks, Starlink, Outros). Logo preta ou branca, fundo preto dos dois lados, escrita em laranja, minimalista e fonte delicada; QR minimalista e profissional | `marca/cartao-de-visita/gerar.py` (9×5 cm + 3 mm de sangria): vk branco, "store" em Inter Light laranja espaçada; QR próprio em laranja, quadrados retos, sem logo no meio, para https://instagram.com/vkstore.sinop (o QR do Instagram não deu para ler, então o link foi deduzido do @). QR claro sobre preto: celulares atuais leem, mas testar impresso. |
| 14/12 | Cartão, verso: centralizar tudo no cartão, tirar as barrinhas antes dos itens ("fica feio"), usar a fonte da referência (estilo Gotham), centralizar melhor e diminuir o tamanho | Verso em bloco único centralizado (QR 20 mm + @ | linha fina | lista sem marcadores + WhatsApp, mesma altura). Fonte do cartão: Montserrat (Gotham gratuita, OFL) em `marca/fontes/`, pesos 300/400 fixos para o PDF sair com TrueType comum (variável vira Type 3). Lista 2,35 mm, contatos 1,65 mm. |
| 14/12 | Cartão, verso: mandou exemplo (QR grande à esquerda, contatos pequenos à direita). "O QR tem que ser o maior e as informações menores", ocupando quase todo o cartão com margem bem pequena | QR de 35 mm (de 50 mm de altura) com margem de 5 mm; lista 2,15 mm espalhada na altura do bloco do QR, WhatsApp alinhado com o @. Sem linha divisória, como no exemplo. Em cartão, o QR é o elemento principal. |
| 14/12 | Cartão, verso: informações espalhadas "destoando", sem equilíbrio. Pediu logo vk em laranja, negrito em algumas coisas (principalmente contatos) e lista com título "PRODUTOS" | Coluna direita em 3 grupos na altura do QR (38 mm): vk laranja (13 mm) / PRODUTOS (rótulo cinza espaçado) + lista compacta / WHATSAPP e INSTAGRAM com o valor em Montserrat Bold branco. Lista em bloco compacto, não espalhada item a item. |
| 14/12 | Cartão: quis o vk laranja também na frente | Cartão final: vk laranja nos dois lados (frente com "store" laranja fino embaixo). |
| 15/12 | Seminovo da semana: mandou foto real e dados (iPhone 17 Pro Max, 256 GB, bateria 92%, R$ 7.149,90), para usar no mesmo modelo de arte. Depois pediu fonte menor, iPhone centralizado e sem a mão | Foto do cliente na mão: recortar o aparelho, endireitar e pôr em pé no centro, com brilho laranja atrás e nenhum texto por cima (`e_oferta` com `recorte`). Título 76, preço 72. Original e recorte em `fotos/cliente/`; script `recortar-17-pro-max.py` também cobre a etiqueta de estoque. Não apagar marcas de uso do aparelho. |
