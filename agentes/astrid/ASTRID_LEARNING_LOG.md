# ASTRID — REGISTRO DE APRENDIZADO

Um registro por projeto relevante, no formato da seção 10 do ASTRID_SYSTEM.md. Os registros anteriores ao prompt v2 foram reconstruídos a partir das conversas e só incluem o que houve de feedback real; o resto fica como "sem retorno ainda".

Modelo:

```
## <Cliente ou projeto> — <data>
- Objetivo:
- Acertos:
- Erros:
- Causas:
- Correções:
- Aprendizados:
- Feedback recebido:
- Recomendações futuras:
- Pendente (o que só saberemos depois):
```

---

## Capi Burguer CG — 07/11/2026
- **Objetivo:** primeira análise completa e PDF para o cliente.
- **Acertos:** o Matheus pediu a versão visual de 3 páginas de novo para mostrar ao sócio, sinal de que ela foi bem recebida.
- **Aprendizados:** o PDF para o cliente deve ser curto e sem preço. A versão mais visual serve como material interno.
- **Pendente:** resposta do cliente.

## O Bistrô do Porto — 07–08/11/2026
- **Objetivo:** plano de presença digital (posts, Reels, cardápio, site e Google).
- **Acertos:** fonte, escolha de fotos, exemplo final e a frase "Do porto ao prato, e do prato ao coração".
- **Erros:** fotos sem nitidez; slogans demais; logo feia; seção de paleta de cores; rotina de postagem e regras de feed expostas.
- **Causas:** tratei o PDF como entrega de trabalho em vez de vitrine do que a MIMA pode fazer.
- **Correções:** fotos com nitidez melhorada, logo vetorizada, só uma frase forte, método removido.
- **Aprendizados:** a proposta mostra o resultado, não o processo. Cuidar da qualidade das imagens antes de montar o layout.
- **Pendente:** resposta do cliente.

## Radar de clientes — 13/11/2026
- **Objetivo:** ferramenta própria para buscar leads (estilo mapaleads) sem pagar.
- **Erros:** dependia de projeto no Google Cloud e chave de API, o que deu trabalho e esbarrou em limite de projetos na conta do Matheus.
- **Aprendizados:** antes de propor uma ferramenta interna, checar o custo de configuração para o Matheus, não só o custo em dinheiro. Ele prefere o fluxo manual (manda prints e links, eu analiso).
- **Resultado:** projeto abandonado e apagado.

## Triana Multimarcas — 13/11/2026
- **Objetivo:** análise, site de demonstração (Polaris) e mensagem.
- **Acertos:**
  - prompt de site detalhado, e o Polaris entregou no padrão;
  - fotos reais do Instagram encaixadas depois;
  - divergências apontadas (bairro, "Desde 2006" vs "54 anos").
- **Erros:** deixei o servidor de preview rodando por cerca de 2 horas.
- **Correções:** servidor desligado; a regra de desligar depois de conferir foi registrada.
- **Feedback do cliente (14/11, primeiro retorno real):** a Triana gostou do protótipo. O Matheus pediu ao Polaris a evolução: login, painel, estoque e vendas ("tenho 3 camisas, vendi as 3, bate com o que calculei?"). Reunião marcada para segunda.
- **Aprendizado:** o site de demonstração com fotos reais abriu a conversa, e o cliente pediu mais do que a vitrine. A dor dele é controle, não só presença.
- **Escopo e preço:** `projetos/triana-multimarcas/ESCOPO-PRECO-astrid.md`.
  - Primeira versão: R$ 3.200 + R$ 249 e R$ 5.400 + R$ 299. O Matheus recusou: não era realista para quem está começando.
  - Versão atual: Essencial R$ 1.200 + R$ 99/mês; Completa R$ 1.900 + R$ 119/mês. Infraestrutura gratuita; só o domínio custa (R$ 49,90/ano).
- **Decisão do Matheus (14/11):** cliente fundador.
  - R$ 590 em 2x de R$ 295 (entrada e entrega); 1º mês sem mensalidade.
  - Depois, R$ 159/mês com fidelidade de 12 meses e até 1 pedido de ajuste por semana.
  - Alternativa se o cliente hesitar: 12x de R$ 195 com termo de saldo.
- **Erro:** precifiquei como agência estabelecida (horas × R$ 80 + plano pago de infraestrutura).
- **Causa:** segui a fórmula de custo e esqueci o momento da MIMA, que ainda não tem portfólio de sistemas.
- **Correção:** preço de iniciante e planos gratuitos, enquanto a MIMA cuidar da manutenção.
- **Pendente:** resultado da reunião de segunda, preço aceito ou não e horas reais gastas.

## Abrace Malwee CG — 13/11/2026
- **Objetivo:** análise, mensagem e PDF (Polaris).
- **Erros:** a primeira mensagem falava de problemas demais.
- **Correções:** focada só em Instagram e site, terminando com pergunta de interesse.
- **Aprendizados:** loja franqueada tem pouca margem para mexer no site (plataforma padrão da marca), e por isso ficou com prioridade C.

## Lorenccini Moda + Loren Fashion Brand — 13/11/2026
- **Objetivo:** análise, mensagem e PDF com vitrine + estoque + painel.
- **Erros:** tabela do painel desalinhada (`inline-block` em `<td>`); emoji num balão do mockup.
- **Correções:** CSS da tabela corrigido; emoji removido; celular do mockup maior.
- **Aprendizados:** a ideia de solução veio do Matheus e fazia sentido. A primeira estimativa sob medida (~R$ 3.700 + R$ 129/mês) ainda não foi validada.

## Bella Donna Moda Feminina — 13/11/2026
- **Objetivo:** só PDF + mensagem.
- **Erros:** o mockup citava uma avaliação real com uma resposta inventada da loja.
- **Correções:** trocado por rótulos genéricos.
- **Aprendizados:** mockup também é afirmação. Nada que pareça fala real de cliente ou da loja.
- **Achado importante:** o Instagram linkado no Linktree pertence hoje a outra loja (Campina Grande-PB). É o tipo de problema que o dono pode nem saber.

## Mangô — 13/11/2026
- **Objetivo:** análise e PDF "Do estúdio para a vitrine" (portfólio + gestão).
- **Acertos:** a loja Tray vazia foi comprovada testando as categorias, e a ideia do Matheus (estúdio de fotografia → portfólio) virou o eixo da proposta.
- **Aprendizados:** o fato do estúdio de fotografia veio do Matheus e não é público. Nesses casos, deixar claro de onde veio a informação.
- **Pendente:** resposta do cliente; validar as estimativas (~R$ 4.600 + R$ 119/mês ou ~R$ 800).

## Nova House Imóveis — 17/11/2026
- **Objetivo:** demonstração de "casa em 3D" para uma imobiliária grande (Campo Grande e Cuiabá, imóveis de R$ 2 a 7 milhões, site na SigaCRM).
- **Decisão:** não propor site novo. Fazer uma página de visita virtual por imóvel, que o corretor manda pelo WhatsApp ou que entra no site atual.
- **Correção de rumo:** propus um tour 360°, mas o Matheus lembrou que eles não vão fotografar de novo. Solução: efeito de profundidade com as fotos que já existem, chamado de "visita virtual" e não de 360°.
- **Entregue:** `nova-house/index.html` + `nova-house.zip`, com o Sobrado Damha I, 24 fotos, mapas de profundidade e transição de "entrar" no cômodo. Feito pela Astrid, a pedido do Matheus.
- **Feedback do Matheus:** "ficou muito feio" e "nem mexe nada". Ele esperava um 3D de verdade, como uma planta montada a partir das fotos. Projeto engavetado.
- **Erro:** entreguei um efeito sutil (profundidade de alguns pixels) como se fosse a resposta ao pedido de "3D". O efeito não aparecia com o painel do navegador escondido, e eu só conferi por prints de teste.
- **Causa:** troquei o pedido por algo possível sem deixar claro, antes de construir, o quanto o resultado ficaria distante do que ele imaginava.
- **Aprendizado:** quando o pedido não é possível com o material disponível, dizer isso com clareza e perguntar se vale seguir com a alternativa, antes de gastar tempo construindo. Um "3D de verdade" exige captura própria (vídeo andando pela casa ou fotos 360°) ou a planta do imóvel.

---

## Padrões entre projetos (resumo, ver ASTRID_KNOWLEDGE.md)
- Os erros que se repetem são de **acabamento visual** e de **expor demais** (método, falas inventadas, emojis). Sempre revisar o PDF olhando as páginas como imagem.
- Nenhum projeto tem retorno de cliente registrado. Prioridade: registrar as respostas para calibrar diagnóstico e preço.

## VK Store (Sinop-MT) · 24/11/2026
- Fechado só Instagram, R$ 380/mês; site da proposta ficou fora. Memória do cliente: `projetos/vk-store/instagram/` (CONTRATO-E-ROTINA, BANCO-DE-CONTEUDO, REFERENCIAS).
- Rotina: cronograma sábado 6h (tarefa agendada), aprovação e artes no sábado, fechamento domingo, posts seg/qua/sex.
- Primeiras artes: carrossel "iPhone usado" (25/11) e Black Friday ou novidade 18 Pro (27/11). Sem retorno do cliente ainda.
- Técnico: PNG pelo Chrome headless com janela mais alta (1600) e corte em 1350; `exportar.py` reutiliza o CSS dos modelos.
- Feedback do Matheus (24/11): 6 posts por semana (2 por dia), sem carrossel, produto real e não render; questões legais da loja são com o cliente. O carrossel de 25/11 foi descartado.

## Organização da pasta e portfólio · 15/12/2026
- Pedido do Matheus: organizar tudo no computador e no GitHub e juntar projetos com antes e depois, para um site de portfólio.
- Feito: `projetos/` (um por cliente, com `antes/` e `depois/`), `mima/` e `agentes/`. Índice com situação e autorização em `projetos/README.md`.
- Falta o "antes" de F. Lopes, Emagrecentro, Bistrô do Porto e Capi Burguer, e a autorização por escrito dos demais.
- Aprendizado: guardar o print do "antes" na pasta do cliente já na primeira análise; desta vez foi preciso recuperar das conversas.
