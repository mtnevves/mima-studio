# Triana: escopo e preço da vitrine com painel (Astrid, interno)

14/11/2026. Documento interno: não mostrar ao cliente. Os preços abaixo são minha recomendação; o valor final é decisão do Matheus.

Base: `PLANO-TECNICO.md` do Polaris e o que sabemos da Triana (moda masculina, Centro, Google 5,0 com 12 avaliações, hoje só bio.site com 2 botões). A Triana gostou do protótipo, e a reunião é na segunda.

---

## 1. O problema antes da solução

Na reunião, confirme qual destas dores é a maior para o dono:
- **a)** O cliente pergunta no WhatsApp "tem M?", "tem azul?", e alguém precisa responder um por um.
- **b)** O dono não sabe direito o que vendeu, o que sobrou e se o valor bate com o que ele calculou (a frase dele: "tenho 3 camisas, vendi as 3, bate?").
- **c)** A loja não aparece bem no Google, além da nota.

Se for só **a)**, a etapa 1 resolve, e o resto pode esperar. Se for **b)**, a etapa 2 é o que ele está comprando de verdade. Isso muda o preço e a ordem das etapas.

---

## 2. Custo da MIMA (A)

**Revisão de 14/11/2026, pedida pelo Matheus:** o preço deve ser realista para quem está começando. Não uso mais a conta de horas × R$ 80 como base. Ela levava a valores de agência estabelecida (R$ 5 mil ou mais), que a MIMA ainda não tem portfólio para sustentar.

**Custos que saem do bolso, por mês:**

| Item | Plano | Custo |
|---|---|---|
| Domínio .com.br, no nome da loja | R$ 49,90/ano (valor do Matheus) | **≈ R$ 4,16/mês** |
| Site (hospedagem) | Cloudflare Pages gratuito, que permite uso comercial segundo comparativos (confirmar nos termos oficiais) | R$ 0 |
| Banco, login e fotos | Supabase gratuito: 500 MB de banco, 1 GB de fotos, 5 GB de tráfego/mês | R$ 0 |
| **Total hoje** | | **≈ R$ 4,16/mês** |

**Vercel:** o plano gratuito (Hobby) é só para uso pessoal e não comercial, como confirma a página de uso justo da própria Vercel. Para sites de clientes, usar o Cloudflare Pages ou o Vercel Pro (US$ 20/mês).

**Supabase gratuito: o risco é a pausa.** O projeto pausa depois de 7 dias com pouca atividade no banco.
- Com a loja lançando peças e vendas, e um agendamento simples no próprio banco (pg_cron) que grava algo todo dia, isso não deve acontecer.
- O Supabase avisa por e-mail antes de pausar, e o projeto pode ser reativado.
- Como a MIMA cuida do sistema, dá para acompanhar.
- Quando a loja passar dos limites, ou quando a MIMA tiver vários clientes, o plano pago custa US$ 25/mês (≈ R$ 140, com dólar a R$ 5,50 como exemplo).

**Tempo:** o Polaris estimou de 8 a 12 dias. O que pesa de verdade para a MIMA é o tempo do Matheus: reunião, revisão, cadastro inicial das peças com o dono e treinamento. Vale anotar essas horas, para saber se o preço se paga.

---

## 3. Valor para o cliente (B)

- **Menos tempo no WhatsApp** com perguntas de tamanho e cor. O cliente já chega sabendo qual peça quer.
- **Controle que ele hoje não tem:** quanto vendeu, quanto entrou de lucro e o que está acabando. É a resposta direta ao "bate com o que calculei?".
- **Saber o que repor:** a combinação de peça muito procurada com pouco estoque.
- **Presença própria no Google**, no lugar do bio.site com 2 botões.

**O que eu não sei, e por isso não dá para calcular o retorno:** quanto a loja vende por mês, quantas peças tem e quanto tempo gasta no WhatsApp. **Não prometer aumento de vendas.**

---

## 4. Preço recomendado (C)

Preço de quem está começando, para um cliente que já gostou do protótipo. A Triana também vira o **primeiro caso de sistema com painel** no portfólio da MIMA, e isso tem valor para nós.

| Opção | O que inclui | Implantação | Mensalidade |
|---|---|---|---|
| **Essencial** | Vitrine real, login, peças, fotos, estoque por tamanho, domínio, publicação | **R$ 1.200** | **R$ 99** |
| **Completa (recomendada)** | Essencial + vendas, resumo, previsto × realizado, visitas, Analytics e Search Console, treinamento | **R$ 1.900** (ou 2x de R$ 950) | **R$ 119** |
| Avançada | + vários usuários, relatório mensal, pagamento online | a orçar | a orçar |

- **A mensalidade inclui:** domínio, hospedagem, banco, fotos, backup, correções e até 1 h de ajustes por mês. Ajustes além disso: R$ 50/h (preço de iniciante).
- Se escolher a Essencial, a parte de gestão depois sai por **R$ 700**, que é a diferença.
- **Referências:**
  - A tabela antiga da MIMA ia de R$ 69 a R$ 129 de mensalidade.
  - Fontes de mercado (Infinitepay, JobRise) citam sites de R$ 400 a R$ 10.000 e R$ 40 a R$ 80/h para dev júnior. São fontes de empresas do setor; servem só como referência.
- **Confiança média.** Ainda não temos nenhum preço aceito por cliente. A resposta da Triana vai calibrar os próximos.

### O que dizer ao cliente sobre os custos
> "Na mensalidade já está tudo: o endereço do site, a hospedagem, o banco onde ficam as peças e fotos, o backup e os ajustes do mês. O domínio fica registrado no nome da loja, então o endereço é seu. Se um dia a loja crescer muito (milhares de fotos ou muito acesso), o serviço do banco passa a ter um custo em dólar, de cerca de R$ 140 por mês hoje. Aí a gente conversa antes de mudar qualquer coisa."

### Embutir ou repassar?
**Embutir.** O custo real hoje é de cerca de R$ 4 por mês. O cliente paga um valor fixo e não lida com cobrança em dólar. Se um dia precisar do plano pago, o reajuste é combinado antes.

**Domínio no nome do cliente** (Registro.br), mesmo que a MIMA cuide dele. Se a parceria acabar, o endereço continua sendo da loja, e isso passa confiança.

---

## 4b. Cenário do Matheus: R$ 400 líquidos + R$ 150/mês líquidos (14/11/2026)

O Matheus quer receber R$ 400 líquidos pela implantação e pelo menos R$ 150 líquidos por mês. Os custos vão por cima disso.

**Custos de implantação (uma vez):**

| Item | Custo |
|---|---|
| Domínio .com.br, 1º ano, no nome da loja | R$ 49,90 |
| Hospedagem (Cloudflare Pages gratuito) | R$ 0 |
| Banco, login e fotos (Supabase gratuito) | R$ 0 |
| Analytics e Search Console | R$ 0 |
| **Total** | **R$ 49,90** |

**Custos por mês:**

| Item | Custo |
|---|---|
| Renovação do domínio (R$ 49,90 ÷ 12) | R$ 4,16 |
| Hospedagem e banco (gratuitos) | R$ 0 |
| **Total** | **R$ 4,16** |

**Preço para o cliente:**
- **Implantação: R$ 450**, que são R$ 400 + R$ 49,90 do domínio.
- **Mensalidade: R$ 155**, que são R$ 150 + R$ 4,16 do domínio, arredondado.
- No 1º ano o cliente paga R$ 2.310, e a MIMA fica com R$ 2.200 líquidos.

**Fora desta conta:**
- **Impostos:** os dois são pessoa física, sem MEI (Briefing v3), então não há imposto por nota. Se a renda mensal passar da faixa de isenção do IR, entra o carnê-leão. Confirmar com um contador quando houver mais clientes.
- **Pagamento:** Pix entre pessoas físicas não tem taxa. Cartão ou boleto têm taxa da maquininha ou do banco; se o cliente quiser pagar assim, somar a taxa.
- **Plano pago do banco** (US$ 25/mês, ≈ R$ 140 com dólar a R$ 5,50 como exemplo): só se a loja crescer. É repassado ao cliente e combinado antes.
- **Assinatura do Claude e deslocamento** até a loja: custos da MIMA que hoje não entram por cliente.
- **Divisão com o Miguel:** os R$ 400 são da MIMA ou de cada um?

**Risco:** R$ 400 é pouco para um sistema completo. O que faz valer a pena é a mensalidade. Se o cliente cancelar em 2 meses, a MIMA fica com cerca de R$ 700 por todo o trabalho.
- **Recomendação:** fidelidade mínima de 12 meses.
- **Ou:** se cancelar antes de 6 meses, paga R$ 500 de diferença da implantação.

---

## 4c. Opções para fechar com a Triana (14/11/2026)

**A ideia do Matheus:**
- Implantação de R$ 450, com metade na entrada e metade na entrega.
- O domínio (R$ 50) sai da entrada.
- Sobram R$ 400: R$ 200 para cada sócio.
- Mensalidade de R$ 155 para ajustes rápidos.

**Opções:**

| | Implantação | Mensalidade | Cada sócio recebe | Observação |
|---|---|---|---|---|
| 1. Ideia do Matheus | R$ 450 | R$ 155 | R$ 200 + R$ 77,50/mês | simples, mas sem proteção |
| **2. Cliente fundador (recomendada)** | ~~R$ 1.200~~ **R$ 590** (2x R$ 295) | R$ 159, fidelidade 12 meses | R$ 270 + R$ 77/mês | desconto em troca de depoimento, portfólio e indicação |
| 3. Por etapas | R$ 350 agora + R$ 250 na gestão | R$ 129 → R$ 159 | R$ 150 + R$ 125 depois | entrada mais barata, sobe junto com o sistema |

**Por que a 2:**
- O preço baixo vira uma condição especial de primeiro cliente, e não o preço da MIMA. Assim o próximo cliente não espera pagar R$ 450.
- A fidelidade protege a mensalidade, que é onde está o dinheiro: R$ 159 × 12 = R$ 1.908.
- A contrapartida (depoimento, uso no portfólio, indicação) vale para a MIMA tanto quanto o dinheiro.

**O que a mensalidade cobre (escrever na proposta):**
- Site, banco e domínio no ar.
- Backup e correção de erros.
- Até 1 h de ajustes por mês.
- O cadastro de peças é feito pelo próprio lojista no painel. A mensalidade não é para cadastrar peças.

---

## 4d. Decisão do Matheus: cliente fundador (14/11/2026)

**Proposta principal:**
- Implantação de ~~R$ 1.200~~ **R$ 590**: R$ 295 na entrada (no aceite) e R$ 295 na entrega.
- O domínio (R$ 49,90) é pago com a entrada.
- O sistema completo (vitrine + gestão) é entregue de uma vez, porque a gestão já está sendo feita.
- **1º mês:** a manutenção está incluída, sem mensalidade.
- **A partir do 2º mês:** R$ 159/mês, com fidelidade de 12 meses e renovação ao fim.
- **Ajustes:** até 1 pedido por semana.
- **Contrapartida:** depoimento, uso no portfólio e indicação.

**Quanto cada sócio recebe:**
- Na entrada: (R$ 295 − R$ 49,90) ÷ 2 = R$ 122,55.
- Na entrega: R$ 147,50.
- Total da implantação: ≈ R$ 270.
- Por mês: (R$ 159 − R$ 4,16) ÷ 2 ≈ R$ 77.

**Definir na proposta o que é "1 pedido por semana":**
- **Cabe no pedido:** ajuste pequeno, de até ~30 min (trocar foto da capa, texto, banner, destaque, corrigir algo).
- **Não acumula:** semana sem pedido não passa para a seguinte.
- **Funcionalidade nova** (ex.: vários usuários, pagamento online): orçamento à parte.
- **Cadastro de peças:** é o lojista quem faz, no painel.

**Alternativa se ele hesitar: tudo em 12 parcelas.**
- Ano 1: R$ 590 + 11 × R$ 159 = R$ 2.339 → **12x de R$ 195**.
- **Vantagem:** não há entrada grande.
- **Risco:** se ele cancelar no 3º mês, a MIMA fez todo o trabalho por ~R$ 585.
- **Só oferecer com termo assinado:** se cancelar antes dos 12 meses, quita o saldo da implantação (R$ 590 menos ~R$ 49 por parcela já paga).
- O domínio sai da 1ª parcela.

---

## 5. O que prometer e o que não prometer

**Pode prometer:**
- Vitrine, painel, estoque por tamanho, vendas e resumo, conforme a etapa contratada.
- Só o lojista mexe nos dados, e custo e lucro nunca aparecem no site.
- Os dados são da loja: exportação em planilha quando ele pedir.
- Analytics e Search Console, com domínio próprio.
- Aviso de privacidade (LGPD).

**Não prometer:**
- Aumento de vendas ou de clientes.
- Integração com caixa, PDV, ERP ou nota fiscal.
- Pagamento online, carrinho ou entrega (isso é outro projeto).
- "Lucro" como contabilidade: é uma estimativa (preço vendido menos o custo informado).
- Estoque certo se a venda de balcão não for lançada.
- Dados do Perfil da Empresa no Google dentro do painel: depende de aprovação do Google. No começo, só o link ou um relatório manual.
- Prazo fixo antes de receber as fotos e os dados das peças.

---

## 6. Perguntas para o cliente (acréscimos às 7 do Polaris)

8. **O que mais incomoda hoje:** responder no WhatsApp se tem a peça ou não saber o que vendeu? (define a etapa)
9. **Como controla o estoque hoje:** caderno, planilha, sistema ou de cabeça?
10. **Quantas peças há na loja hoje,** mais ou menos, e quantas vendem por semana? (define o esforço de cadastro)
11. **Quem lança a venda de balcão** no painel, se vários vendedores atendem?
12. **Quem é o dono do Perfil da Empresa no Google?** Precisamos de acesso de gerente.
13. **Pretende vender para fora de Campo Grande?** (se sim, entrega e pagamento entram no radar)
14. **Desde quando a loja existe?** "Desde 2006" no logo e "54 anos" no bio.site não batem.
15. **O homem de polo marrom nas fotos é o dono?** Ele autoriza aparecer no site?
16. **Ele autoriza usar as fotos do Instagram no site definitivo?**

---

## 7. Comparar com plataforma pronta? Sim, com honestidade

Vale a pena levar para a conversa, porque o dono pode já ter ouvido falar delas, e mostrar que conhecemos a alternativa passa confiança.

| | Plataforma pronta (Nuvemshop, Tray etc.) | Sob medida (MIMA) |
|---|---|---|
| Custo inicial | baixo | maior |
| Mensalidade | planos variados (conferir valores do dia) | R$ 99–119 com tudo incluído |
| Feita para | loja com carrinho e pagamento online | vitrine que termina no WhatsApp, como a Triana vende hoje |
| Previsto × realizado, "bate com o que calculei?" | em geral não, ou com relatórios genéricos | sim, do jeito que ele pediu |
| Quem cadastra e mantém | o dono, sozinho | a MIMA ajuda e mantém |
| Visual | modelo da plataforma | com a cara da Triana |

**Evidência nossa:** a Mangô tem loja na Tray com todas as categorias vazias. Plataforma sem ninguém para alimentar não resolve. É o melhor argumento, sem precisar falar mal das plataformas.

Se o dono quiser vender online com pagamento, a plataforma pode ser mesmo a melhor escolha. Nesse caso, diga isso a ele.

---

## Pendente
- Matheus: aprovar ou ajustar os preços e decidir entre embutir ou repassar a infraestrutura.
- Confirmar nos termos oficiais do Cloudflare Pages que o plano gratuito permite uso comercial.
- Conferir o câmbio e o plano pago do Supabase no dia da proposta, caso seja necessário.
- Depois da reunião: registrar a resposta da Triana no LEARNING_LOG. Será o primeiro retorno real de preço.
