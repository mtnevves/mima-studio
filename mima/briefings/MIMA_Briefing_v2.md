# MIMA Studio — Briefing de Marca e Site (v2)

Data: 11/11/2026 · Status: rascunho para validação (campos [ ] dependem das suas respostas)

> Este documento substitui o "Briefing de Conformidade" de 09/11. Aquele PDF era uma triagem técnica/jurídica do HTML. Ele continua válido como **checklist** (Parte 6), mas não explicava a marca. Aqui ficam: quem somos, para quem, como falamos, como o site deve se comportar e o que corrigir.

---

## 1. A MIMA em uma página

| Item | Hoje (extraído do site) | A definir |
|---|---|---|
| Nome | MIMA Studio — "Creative Digital Studio" | Significado do nome MIMA? |
| Fundadores | Miguel Arthur e Matheus Neves | Papel de cada um (design? código? atendimento?) |
| Cidade | Não informada no site (o único cliente é de Sorriso/MT; os telefones têm DDD 66 e 67) | Onde a MIMA está sediada? Atende o Brasil todo? |
| Posicionamento atual | "Criatividade com direção. Digital com propósito." | Frase única que diferencia a MIMA de qualquer freelancer |
| Assinatura do rodapé | "Crie. Conecte. Evolua." | Vale ter **uma** só assinatura (hoje são duas frases concorrendo) |
| Serviços | Web (sites/landing pages), Design (identidade e peças), Social (conteúdo), Business (catálogos/materiais comerciais) | Qual é o carro-chefe? Qual gera mais receita? |
| Prova social | 1 case (F. Lopes Barbershop) | Mais cases, depoimentos, números |

### 1.1 Proposta de valor (rascunho para você ajustar)

> A MIMA ajuda pequenos negócios a **parecerem tão profissionais quanto são** — com identidade, site e redes sociais que trabalham juntos, feitos por duas pessoas que você fala direto, sem agência no meio.

Pontos que sustentam isso (confirmar se são verdade): atendimento direto com os sócios · entrega de pacote completo (marca + site + social) · foco em negócio local · prazo e preço claros.

### 1.2 Público-alvo

- **Primário (hipótese):** donos de pequenos negócios locais (barbearias, clínicas, lojas, autônomos) que hoje só têm Instagram e querem site/identidade.
- **Secundário:** profissionais liberais que precisam de catálogo, landing page ou material comercial.
- **A confirmar:** faixa de ticket, região, e quem decide a compra (dono? marketing?).

### 1.3 Concorrência e referências

- Concorrentes diretos: [ ] (agências locais, freelancers, Canva/Wix/Instagram "faz tudo")
- Marcas/sites que vocês admiram em estilo: [ ] (3 a 5 links)
- O que a MIMA **não** quer parecer: [ ]

---

## 2. Identidade verbal

**Personalidade (proposta):** direta · moderna · próxima · profissional sem ser fria.

| Fazemos | Evitamos |
|---|---|
| Frases curtas, verbos de ação | "Presença digital forte e profissional" (genérico, serve para qualquer estúdio) |
| Falar de resultado concreto do cliente ("mais horários agendados") | Promessas numéricas ou garantias ("aumente vendas em X%") |
| Tratar por "você" | Jargão técnico (landing page, branding) sem explicar |

**Tom em 3 palavras:** [ ] _(sugestão: direto, criativo, confiável)_

---

## 3. Identidade visual (levantada do site atual)

| Elemento | Atual | Observação |
|---|---|---|
| Logo | Wordmark "MIMA" geométrico + triângulo lima no "A"; legenda "CREATIVE DIGITAL STUDIO" espaçada | Forte e reconhecível. O triângulo é o ativo mais proprietário da marca. |
| Cores | Carvão `#111315` · Lima `#B7F34A` · Off-white `#F4F4F0` · Cinza `#777D84` | Paleta curta e boa. Falta definir proporção de uso e regras (ver abaixo). |
| Tipografia | Space Grotesk (títulos) + Inter (texto) | Combinação segura e moderna. Ambas têm licença livre (SIL OFL). |
| Formas de apoio | Triângulos, círculos, cruzes (+), grade de pontos | Funcionam como "linguagem" mas hoje estão espalhadas sem regra (ver Parte 4). |
| Movimento | Logo 3D no hero, marquee no mockup | Respeita `prefers-reduced-motion`, ponto positivo. |

**Regras a documentar (mini manual de marca):**
1. Lima nunca como cor de texto sobre fundo claro (contraste 1,2:1).
2. Proporção sugerida: 70% carvão/off-white · 25% neutros · 5–10% lima.
3. Área de respiro e tamanho mínimo do logo.
4. Quando usar o ícone (triângulo) sozinho, ex.: favicon e foto de perfil.
5. Versões do logo: claro, escuro, verde (já existem em `carrossel/assets`).

---

## 4. Direção criativa do site (decisão pendente)

Vocês perguntaram se deve ser mais criativo, moderno ou minimalista. Recomendação: **não trocar de identidade, evoluir**. Três caminhos:

| Caminho | Como fica | Prós | Contras | Indicado se… |
|---|---|---|---|---|
| **A. Minimalista com personalidade** (recomendado) | Mesmo dark + lima, mas tipografia gigante, muito respiro, menos formas decorativas, cases em tela cheia | Passa "estúdio de design sério"; o trabalho vira protagonista; rápido e leve; fácil de manter | Exige bons cases para sustentar a página | O foco é fechar clientes pequenos/médios |
| **B. Criativo/experimental** | Interações, cursor customizado, transições, 3D em mais seções | Impressiona designers e a comunidade criativa | Pesado no celular, caro de manter, cliente local pode não entender | O público é agência/startup/criativo |
| **C. Corporativo limpo** | Fundo claro, azul/neutros, layout de "empresa de TI" | Transmite segurança | Apaga o diferencial visual da MIMA | O público é B2B tradicional |

Como a maior parte dos clientes tende a ser negócio local e o site é o portfólio, **A** é o melhor equilíbrio. O 3D do logo pode ficar só no hero.

---

## 5. Requisitos do site

**Objetivo principal:** fazer o visitante (vindo do Instagram) chamar vocês no WhatsApp.
**Objetivos secundários:** mostrar portfólio; explicar o que fazem; construir confiança.

**Estrutura sugerida (uma página, rolagem):**
1. Hero — promessa em 1 frase + botão "Chamar no WhatsApp" + "Ver trabalhos"
2. Trabalhos — cases com antes/depois, resultado e botão de ver ao vivo
3. Serviços — 4 cartões com "para quem" e "o que entrego" (hoje é 1 linha cada)
4. Como trabalhamos — 3 a 4 etapas (conversa → proposta → criação → entrega) e prazos típicos
5. Sobre — foto/rosto dos dois sócios e a história
6. Contato — 1 botão principal de WhatsApp; Instagram; e-mail

**Métricas de sucesso:** cliques no WhatsApp/semana · tempo na página · pedidos de orçamento/mês. (Para medir é preciso analytics com consentimento. Ver Parte 6.)

---

## 6. Conformidade (resumo do briefing de 09/11, corrigido)

O PDF anterior tinha uma inconsistência: o quadro "3 áreas a corrigir" (Fontes externas, Contraste, Dados da empresa) não coincide com as "3 correções que mais importam" (Identificar a empresa, Política de Privacidade, Autorização do cliente). Unificado abaixo por prioridade real:

### Antes de divulgar mais
- [ ] Rodapé com identificação: razão social, CNPJ/MEI, cidade/UF, e-mail. (Sem CNPJ, não se apresentar como pessoa jurídica.)
- [ ] Autorização por escrito da F. Lopes Barbershop para exibir o case.
- [ ] Política de Privacidade curta, linkada no rodapé.
- [ ] Trocar cinza `#777D84` por `#8A9097` ou mais claro no rodapé (contraste 4,48:1 → acima de 5:1).
- [ ] `aria-hidden="true"` no mockup (.navw e .phone).

### Logo em seguida
- [ ] Hospedar Inter e Space Grotesk localmente (Google Fonts envia o IP do visitante ao Google).
- [ ] Skip link e menu mobile acessível (abaixo de 720px o menu some e não há substituto).
- [ ] Decidir sobre número comercial único (hoje há dois números pessoais).
- [ ] Confirmar titularidade/cessão dos logos.

### Depois
- [ ] Termos de uso curtos · pausar marquee · aviso "prévia ilustrativa" no mockup · banner de consentimento se entrar analytics/pixel.

_Triagem técnica, não é parecer jurídico. Revisar com advogado._

---

## 7. Perguntas para você responder amanhã

**Marca**
1. O que significa "MIMA"? Tem história por trás do nome?
2. Como surgiu o estúdio? Há quanto tempo você e o Miguel trabalham juntos? Já têm CNPJ/MEI?
3. Qual o papel de cada sócio?
4. Em uma frase: por que um cliente deveria escolher a MIMA e não um freelancer ou o Canva?
5. Três palavras que descrevem a MIMA. Três que ela **não** é.
6. Quais valores (ou "regras do jeito MIMA") vocês defendem?

**Clientes e mercado**
7. Quem é o cliente ideal? (segmento, tamanho, cidade, faixa de investimento)
8. Qual o serviço mais pedido e qual vocês querem vender mais?
9. Quem são os concorrentes e quanto cobram?
10. De onde vêm hoje os clientes? (indicação, Instagram, tráfego pago)
11. Quais objeções os clientes têm? ("é caro", "já tenho Instagram"…)

**Portfólio**
12. Além da F. Lopes, quais trabalhos existem? Vi na sua pasta o projeto **logo-dakar** e o **carrossel** (7 slides): são clientes ou projetos próprios? Podem entrar no site?
13. Há depoimentos, números ou resultados que o cliente autorize divulgar?
14. Preço: querem mostrar valores, "a partir de" ou só sob consulta?

**Identidade e site**
15. Gostam do visual atual? O que mudariam? (cor, fontes, formas, logo 3D)
16. Três sites/marcas de referência que vocês amam, e um que acham feio.
17. Querem aparecer com rosto (fotos de vocês) ou manter institucional?
18. Qual o canal principal: WhatsApp, Instagram, e-mail? Pode ter formulário?
19. Querem blog ou conteúdo no futuro? Pretendem usar analytics/pixel?
20. Qual o prazo e orçamento para a nova versão? Quem mantém o site depois?
21. O domínio vai continuar `mimastudio.vercel.app` ou haverá domínio próprio (ex.: mimastudio.com.br)?
