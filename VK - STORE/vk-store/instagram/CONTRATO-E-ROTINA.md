# VK · contrato e rotina (interno MIMA)

> Ler e atualizar sempre `../APRENDIZADOS.md` (correções e checklist).

- Fechado em novembro/2026: **só Instagram**, R$ 380/mês. Site fora do escopo (não citar catálogo, "Quero este" nem domínio).
- **6 posts por semana: 2 na segunda, 2 na quarta, 2 na sexta. Só imagem única (sem carrossel).** Arte + legenda.
- **O cliente publica.** Alterações são feitas nesta conversa com o Matheus; meta: fechar tudo no sábado, no máximo domingo, conforme a resposta do cliente.
- **Carrossel é cobrado à parte.** Valor sugerido: R$ 45 (até 6 páginas), aguardando decisão do Matheus.
- **Fotos de produto real, nunca aparelho fictício** (Matheus, 24/11/2026). Os renders de `renders/` e os posts de `posts/` ficam só como referência de layout.
- Questões de garantia, troca em 7 dias e regras de indique e ganhe são **responsabilidade do cliente** (Matheus, 24/11/2026). Não travar post por isso nem repetir o alerta; ainda assim, não inventar dado.
- **Fotos da Apple:** as regras de canal da Apple proíbem revenda de usar fotos do site e da imprensa e de pôr texto em cima. Usar `fotos/recortes/`, `fotos/livres/`, `fotos/livres-by-sa/` (crédito na legenda) e, de preferência, fotos do cliente. `fotos/recortar.py` faz o recorte.

| Quando | O quê |
|---|---|
| Sábado, 6h | Cronograma em texto de WhatsApp (`cronogramas/AAAA-MM-DD.txt`), sem PDF |
| Sábado, manhã | Matheus envia ao cliente; cliente manda promoções e aprova ou troca |
| Sábado, tarde | Artes e legendas; cliente pede alterações |
| Domingo | Fechamento |
| Seg, qua, sex | Publicação |

## Calendário interno mensal (Matheus, 26/11/2026)
`calendario/2026-12.py` é a fonte; `calendario/gerar.py` grava o `.md` e o `.pdf`. **Vale sobre o rodízio de pilares:** no sábado, a semana sai dele.
1. Abrir a semana no calendário e usar aqueles temas e códigos; trocar só se houver notícia forte, oferta do cliente ou pedido do Matheus.
2. Pôr na mensagem o que está em "pedir ao cliente". Sem resposta, entra o plano B.
3. Atualizar a situação de cada post (planejado, dados pedidos, arte pronta, enviado, publicado) e rodar `gerar.py`.
4. O cliente **nunca** recebe o mensal: recebe só a semana (o que está em produção ou pronto).
5. No último sábado do mês, montar o calendário do mês seguinte (com `FOCOS`).

**Mensagem semanal (Matheus, 26/11):** toda mensagem ao cliente abre com o **foco da semana e o porquê** (`FOCOS`) e dá uma frase de motivo em cada post. Formato: `cronogramas/2026-11-30.txt` (vale sobre o formato de 2026-11-25). Linguagem do cliente: sem código de modelo, plano B ou termo interno; sem prometer resultado. Se o arquivo da semana já existir, revisar e usar.

**Prévia (Matheus, 26/11):** a mensagem semanal vai com a prévia das 6 artes. No sábado: montar `semanas/AAAA-MM-DD/` (se já existir, revisar, **não** rodar `novo.py`), `modelos/gerar.py <pasta> --rascunho`, `modelos/previa.py <pasta>`. Dado que falta fica entre [ ] na prévia; arte final só sem colchetes.

**Linha "estúdio" (APROVADA pelo Matheus em 28/11; é o padrão atual e vale sobre os M01 a M48):** o Matheus achou feia a prévia de 30/11 (muito texto em fundo chapado, pouco produto). Refeita com layouts `e_dica`, `e_oferta`, `e_passos`, `e_duelo`, `e_par`, `e_historia` em `gerar.py` (modelo: `semanas/2026-11-30/posts.json`). Regra: **todo post com foto de produto grande como protagonista**, título Unbounded 600, rótulo em maiúsculas espaçadas, luz laranja discreta, margem 72. Nas próximas semanas, usar esta linha: os temas e códigos do calendário seguem valendo como assunto, mas a arte sai nos layouts `e_` (não usar o resultado de `novo.py` como arte final). Tema sem layout `e_` pede variação nova no mesmo padrão. M01 a M48 só se o Matheus pedir.

**Fotos sem repetição (Matheus, 28/11):** nenhuma semana usa foto igual nem parecida (mesma sessão) com a de semana anterior; `gerar.py` trava (mapa `SERIE`: ao baixar foto da mesma sessão ou criar versão tratada, incluir lá). Quando faltar opção, buscar mais no Pexels, de modelos variados, e anotar em `fotos/estudio/LICENCAS.md`.

## Pilares e rodízio
1. Dica ou curiosidade · 2. Produto · 3. Novidade/notícia · 4. Pergunta e dúvida (produto ou loja) · 5. Promoção (vem do cliente) · 6. Comparação · 7. Indique e ganhe
8. (sugeridos) Seminovo da semana · Depoimento/entrega real · Qual modelo é para você · Troca do usado · Bastidor da conferência

Semana padrão: **seg** dica + produto · **qua** novidade + dúvida ou comparação · **sex** promoção ou indique e ganhe + curiosidade da loja. Evitar dois fundos iguais seguidos.

## Cuidados
- **Comparação:** nunca citar nem insinuar concorrente identificável. Comparar "comprar sem garantia escrita" × "comprar na VK", e só com fato confirmado pelo cliente.
- Preço "de/por" só se o preço antigo foi praticado de verdade.
- Sem logo da Apple como marca (a maçã no próprio aparelho fotografado pode). Sem número inventado. Posts 02, 04 e 08 antigos são modelos.

## Bio sem site (versão de 25/11/2026, com acessórios e Starlink)
```
iPhone, Mac, iPad e AirPods
Novos e seminovos
Acessórios e Starlink
Sinop-MT · Seg a sáb, 9h às 19h
Chame no WhatsApp ↓
```
Nome: VK · iPhone e produtos Apple. Link atual (wa.me/message/...) fica.
Perfil visto em 24/11/2026: @vk.applestore, 97 seguidores. A bio cita também acessórios e Starlink. O feed usa a maçã, fotos oficiais e pelo menos quatro estilos (roxo, preto, laranja, foto). Já faz posts de avaliação do usado e "como comprar".

## Semana de 25/11/2026 (decisão do Matheus, 24/11)
Só 2 posts: quarta = visual novo + parceria com a MIMA (um único post); sexta = curiosidade. Os 3 posts antigos estão em `semanas/2026-11-25/reserva/`. A rotina de 6 por semana começa com o cronograma de sábado, 28/11. Kit pronto para o cliente: `kit-perfil/` e `VK-kit-instagram.zip`. Assinatura MIMA: `marca/mima-assinatura.png`.

## Fotos e estilo (feedback do Matheus, 24/11; vale sobre o resto)
- Só foto com qualidade de estúdio: foco, luz limpa, sem reflexo de quem fotografou, sem recorte aparente. Não usar mais `fotos/recortes/`, `livres/` nem `livres-by-sa/` em arte final. Fonte: `fotos/estudio/` (Pexels) ou foto boa do cliente.
- Padrão: 1 foto ocupando o quadro, muito respiro, vk pequeno no canto superior esquerdo, 1 título de até 2 linhas, 1 linha de apoio. Produto laranja no preto (`marca-17pro-laranja.jpg`) ou branco no claro.
- Modelo da foto não é necessariamente o à venda: em post de produto, usar foto do modelo certo.
- "Curiosidade" = curiosidade da LOJA/EMPRESA, não do iPhone. Dica de iPhone é pilar separado. Fatos só confirmados pelo cliente.
- Posts em `reserva/` foram feitos no padrão antigo: refazer antes de usar.

## Modelos de post (48 modelos; M01 a M36 APROVADOS em 25/11; M37 a M48 criados em 26/11, a aprovar)
Catálogo com códigos: `modelos/modelos-vk-1.png` a `-6.png` (M01 a M48). Layout em `modelos/gerar.py`, exemplos e "o que pedir" em `modelos/exemplos/posts.json`. Copy em `COPY.md`.
**Fluxo rápido (executado pelo agente, dentro de `instagram/`; o Matheus só manda os dados no chat):**
1. No cronograma de sábado, cada tema leva um código.
2. `python3 modelos/novo.py AAAA-MM-DD m01 m02 ...` cria a semana, o `pedir-ao-cliente.txt` e o esqueleto das legendas.
3. Preencher o que está entre [ ] no `posts.json` com o que o cliente mandar.
4. `python3 modelos/gerar.py semanas/AAAA-MM-DD` (trava se faltar dado; `--rascunho` para ver antes). Olhar os PNG.
- Estilo (vale sempre): sem canto arredondado, botão, cartão, caixa ou linha. Degradê com desfoque integrado à foto. Chamada em texto com seta. Margem 64, base 72, vãos em múltiplos de 8.
- Cores por tema (`"tema"`): preto, claro, brasa (laranja queimado) e laranja.
- Não repetir modelo nem foto na mesma semana. Em produto à venda, foto do modelo e da cor certos.
- Campos `subir` (px) e `sombra` (altura do degradê) ajustam a foto sem mexer no layout.

## Extras
- Gorro de Natal na foto de perfil: recomendação de cortesia (decisão do Matheus). Arquivo `kit-perfil/foto-de-perfil-natal.png`.
- Semana de estreia mudou para quinta 26/11 (visual novo) e sexta 27/11 (curiosidade).
- Posts de 26 e 27/11 refeitos no padrão aprovado: visual novo com a MIMA (modelo `parceria`) e "O que quer dizer VK?". Opção de sexta: primeiro iPhone vendido (XR branco). Versões antigas, inclusive "sem loja física" (reserva), em `semanas/2026-11-25/versao-anterior/`.
- Foto de Natal: gorro sobre o V (`../marca/logo/gorro.py`).

## @ do Instagram (29/11/2026)
O perfil agora é **@vkstore.sinop** (nome "VK | Store"). O antigo @vk.applestore não aparece mais em arte, legenda ou mensagem.

## Stories "já estamos atendendo" (28/11/2026, pedido do cliente)
7 modelos prontos em `stories/png/` (1080×1920). O cliente posta quando quiser; é só enviar as imagens. Para trocar texto, foto ou número: editar `stories/stories.json` ou `stories/gerar.py` e rodar `gerar.py` dentro de `stories/`.

As fotos usadas nos stories contam como já usadas: não repetir nos posts da mesma época.
