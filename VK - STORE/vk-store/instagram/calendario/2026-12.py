# Calendário interno MIMA · VK · 30/11/2026 a 01/01/2027 (fonte única: editar aqui e rodar gerar.py)
# post: (código, tema, base, pedir ao cliente, plano B, situação)
# base: "pronto" = não depende do cliente e o fato já está conferido
#       "conferir" = não depende do cliente; conferir o fato na semana
#       "cliente" = precisa de dado dele; se não chegar, sai o plano B
P, C, K = "pronto", "conferir", "cliente"
def p(cod, tema, base=P, pedir="", planob="", sit="planejado"):
    return dict(cod=cod, tema=tema, base=base, pedir=pedir, planob=planob, sit=sit)

SEMANAS = [
 ("Cyber Monday e 13º", "05/12" , "28/11", [
  ("30/11", "Cyber Monday · 1ª parcela do 13º", [
    p("M01", "Vai aproveitar a Cyber Monday? 3 dicas simples"),
    p("M05", "Cyber Monday: 18 Pro Max por R$ 9.599,90", K, "memória, condição e se é o azul Glacial (preço R$ 9.599,90 confirmado)", "M36 · Os mais procurados: 17 Pro Max prateado e 18 Pro Max")]),
  ("02/12", "", [
    p("M24", "Como comprar na VK"),
    p("M08", "18 Pro ou 18 Pro Max: o que muda")]),
  ("04/12", "", [
    p("M14", "Qual está na sua lista? (no lugar do Indique e ganhe, a pedido do cliente)"),
    p("M19", "O primeiro foi um iPhone XR branco (se já saiu em 27/11: M06, sem loja física)")]),
 ]),
 ("Presente se escolhe cedo", "12/12", "05/12", [
  ("07/12", "", [
    p("M01", "Limite de carga em 80% (iPhone 15 ou mais novo)"),
    p("M20", "AirPods para presentear", K, "modelo, condição e preço do AirPods", "M14 · Enquete: de presente, AirPods ou Apple Watch?")]),
  ("09/12", "", [
    p("M03", "Novidade da Apple da semana", C, "", "M13 · 50%: a carga para guardar o aparelho parado"),
    p("M28", "O que a VK confere no seminovo", K, "lista do que é conferido no seminovo", "M27 · A VK tem loja física? Não, atende pelo WhatsApp")]),
  ("11/12", "", [
    p("M23", "Combo de presente", K, "2 produtos, preço dos dois juntos e validade", "M11 · Carregar à noite estraga a bateria?"),
    p("M06", "Além do iPhone: acessórios e Starlink", K, "quais acessórios e como funciona a venda de Starlink", "M25 · Atendimento de segunda a sábado, 9h às 19h")]),
 ]),
 ("Semana do 13º", "19/12", "12/12", [
  ("14/12", "", [
    p("M01", "Vai vender ou dar o antigo? Faça isto antes"),
    p("M07", "Seminovo da semana", K, "modelo, preço, bateria, memória e garantia (com foto dele)", "M14 · Enquete: novo ou seminovo?")]),
  ("16/12", "", [
    p("M30", "17 Pro Max ou 18 Pro Max", K, "cor e preço dos dois", "M08 · Mesma comparação, sem preço (conferir ficha)"),
    p("M17", "Como funciona a troca do usado", K, "como a troca funciona", "M27 · Que horas a VK atende?")]),
  ("18/12", "2ª parcela do 13º", [
    p("M32", "Ofertas de Natal", K, "produtos ou faixa de preço", "M19 · Presente de Natal se resolve pelo WhatsApp"),
    p("M34", "Faltam 7 dias para o Natal", K, "até que dia pedir para receber antes do Natal", "M34 · Só a contagem, sem prometer prazo")]),
 ]),
 ("Natal", "26/12", "19/12", [
  ("21/12", "Começa o verão", [
    p("M13", "35 °C: acima disso o calor prejudica a bateria"),
    p("M18", "Para levar antes do Natal", K, "3 aparelhos com memória, cor, preço e prazo", "M24 · Como comprar na VK")]),
  ("23/12", "", [
    p("M25", "Horário de fim de ano", K, "horário em 24, 25, 31/12 e 01/01", "M26 · Salve o nosso número novo"),
    p("M29", "Último chamado: o que tem para hoje", K, "modelo e cor lacrados disponíveis", "M14 · Enquete: o que você pediu de Natal?")]),
  ("25/12", "Natal · agendar antes", [
    p("M19", "Feliz Natal"),
    p("M01", "Ganhou um iPhone? 3 ajustes do primeiro dia", C)]),
 ]),
 ("Virada do ano", "02/01", "26/12", [
  ("28/12", "", [
    p("M01", "Como passar tudo do iPhone antigo para o novo", C),
    p("M17", "Dê o antigo na troca", K, "se a troca segue valendo (resposta de 16/12)", "M27 · A VK tem loja física?")]),
  ("30/12", "", [
    p("M36", "2026 na VK: os mais procurados", K, "o que mais procuraram no fim do ano", "M36 · Lista já confirmada: 17 Pro Max prateado e 18 Pro Max"),
    p("M14", "Enquete: o que você quer ver aqui em 2027?")]),
  ("01/01", "Ano-Novo · agendar antes", [
    p("M19", "Feliz 2027"),
    p("M10", "Foto à noite no iPhone", C)]),
 ]),
]

# Situação por semana
for _, _, ps in SEMANAS[0][3]:
    for x in ps: x["sit"] = "arte pronta"

# Texto que vai ao cliente na mensagem da semana (mesma ordem de SEMANAS): foco e o porquê
FOCOS = [
 "Segunda é Cyber Monday e vence o prazo da primeira parcela do 13º. É quando muita gente pensa em trocar de aparelho, então a semana passa segurança a quem está pesquisando, traz oferta e mostra como comprar com a VK.",
 "Quem vai presentear começa a pesquisar agora. A semana dá ideias de presente e aumenta a confiança no seminovo antes da correria.",
 "A segunda parcela do 13º sai até 18/12 e o Natal está perto. É a semana mais voltada para venda: oferta, comparação e troca do usado.",
 "É a hora da compra de última hora. Vamos mostrar o que está disponível, avisar o horário de fim de ano e, no dia 25, só desejar um bom Natal.",
 "Quem ganhou aparelho precisa de ajuda para usar. A semana ensina, agradece o ano e pergunta o que o público quer ver em 2027.",
]

TAREFAS = [
 ("28/11 sáb", "Montar a semana de 30/11. Pedir a oferta de Cyber Monday."),
 ("01/12 ter", "Conferir se a foto de perfil com gorro entrou."),
 ("05/12 sáb", "Semana de 07/12. Já perguntar o horário de 24, 25, 31/12 e 01/01 e o prazo para receber antes do Natal."),
 ("12/12 sáb", "Semana de 14/12. Cobrar as respostas de fim de ano."),
 ("19/12 sáb", "Semana de Natal. Avisar para agendar os posts de 25/12."),
 ("26/12 sáb", "Semana da virada. Avisar para agendar os posts de 01/01."),
 ("02/01 sáb", "Voltar a foto de perfil normal, revisar o que foi publicado e montar janeiro."),
]
