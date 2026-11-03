# Estratégias Comerciais — Silva Pinto Advocacia

Base de conhecimento das estratégias comerciais adotadas de 01/08 a 03/11/2026, para abrir a sessão "Estratégias Comerciais" sem precisar perguntar nada. Montada em 03/11/2026, só por leitura do repositório `silvapinto-comercial` (CLAUDE.md, código em `app/`, histórico do git). Não há commits entre 31/10 e 03/11.

**Como ler as fontes entre colchetes**
- `[CM §…]`: seção do `CLAUDE.md` do repositório (o título vem abreviado).
- `[ops:N]`: `app/routes/sentinela_ops.py`, linha N. Outros arquivos aparecem com o caminho: `[kpis.py:112]`, `[lp_principal.py:64]`.
- `[c abc1234 dd/mm]`: commit e data. O número `#NNN` é o do PR.
- Leads aparecem só como "…" mais os 4 últimos dígitos. A equipe aparece pelo primeiro nome: **Casil** (dono), **Bruno** (Bruno Soares, head comercial, que as fontes também chamam de "gerente comercial", "Direção Comercial" e "Diretoria Comercial"), Isabella (SDR do rodízio), Maíra (controller), Rafaela (SDR em 15/09), Guilherme (closer até 20/10), Camilla e Melissa (atendentes).

---

## 1. Resumo de uma página: o modelo comercial hoje (03/11/2026)

**A estratégia é inside sales.** Nas palavras do dono, em 21/10: "a estratégia comercial virou inside sales". Antes havia uma prancha para cada papel (Bia, SDR, Closer). Hoje é **um pipeline só, com as 11 etapas do relatório do head**. O desenho de três pranchas continua guardado como um modo que o dono ou o head religam [CM §"O inside sales: um pipeline só"; ops:47855-47983; c 671379c6 22/10]. A SDR e o closer dedicados saíram em 20/10, e o dono passou a vender pelo texto, fechando no chat com a Bia como copiloto [CM §"O checklist do inside sales"; ops:31517-31525; c 4909b871 20/10].

**A Bia é o portão** (assistente de IA no WhatsApp, modo copiloto v2 desde 15/10):
1. Recebe o lead, manda o formulário de qualificação e sempre contextualiza antes de enviá-lo [CM §"A frase do formulário nunca vai sozinha"].
2. Faz o diagnóstico. Na prova objetiva, a conta é a nota em pontos mais as questões da lista de anuláveis que o lead errou, comparada à **mínima do edital**. Sem régua cadastrada, vale a **mínima presumida de 50%** [CM §"A Bia decide o diagnóstico"; §"mínima presumida de 50%"].
3. Dá o veredito ao lead: "Fiz a análise preliminar do seu caso", sempre sem promessa, e faz a pergunta do investimento mínimo (R$ 1.500 à vista ou 12x de R$ 149). Essa pergunta é critério de qualificação do dono, não proposta [CM §"As respostas do dono no portão"; ops:41695].
4. **Qualifica** o lead e passa para a equipe ("Qualificado", com aviso à SDR do rodízio) ou **dispensa sozinha** ("Desqualificado · Sem caso", com quem desqualificou = Bia). A gestão pode reverter a dispensa num clique [CM §"A lista do dia das dispensas"; §"A Bia e as automações no inside sales (E2)"].
5. Fora da prova objetiva (TAF, saúde, heteroidentificação etc.), a própria fase qualifica: "em 99% dos casos o lead tem direito" [CM §"Os critérios de qualificação do dono"].

**A SDR e a equipe atendem e vendem.** Toda passagem chama uma SDR do rodízio, mesmo fora do ar. A primeira pessoa que escreve depois da Bia vira dona da conversa. O prazo do primeiro contato é de 15 minutos úteis, e o lead vencido é cobrado pelo head [CM §"O rodízio sempre dá uma SDR"; §"A equipe depois da Bia"; c dc5112b7 21/10]. A equipe percorre o **checklist de 5 etapas**: Diagnóstico (Bia) → Apresentação com Autoridade → Dor/Desejo → Prova Social → Apresentação de Valores. Só na última etapa sai o **menu dos 3 planos** (Básico, Blindado e Carreira), e quem o apresenta é sempre uma pessoa, nunca a Bia [CM §"O checklist do inside sales"; ops:31564-31660].

**O closer/head.** O head (Bruno) é a gestão comercial. Ele configura as etapas, é o socorro de todo lead parado, recebe o chamado do prazo vencido, vê os relatórios e é, com o dono, quem troca o modo do pipeline [CM §"O head comercial configura as etapas"; c 980ad079 16/10; CM §"O menu de cima do Sentinela"]. A reunião presencial é sempre com o dono, na agenda contato@ [c 7e209d94 24/09].

**O copiloto.** No copiloto a Bia só faz diagnóstico e qualificação: "a venda é da equipe". Com o diagnóstico fechado, ou com alguém da equipe na conversa, ela não escreve conteúdo. Ela nunca diz preço, e a proposta nunca sai automaticamente [CM §"A Bia copiloto"; §"As respostas do dono no portão"]. Dois botões controlam isso: "✦ Bia Copiloto" devolve a conversa à Bia no copiloto; "🎯 Bia SDR" liga o modo SDR antigo naquele contato [CM §"✦ Bia Copiloto e 🎯 Bia SDR"].

**A captação.** Há anúncios da Meta de dois tipos: os que levam direto ao WhatsApp (marca "#WA-<SIGLA>") e os que levam a uma landing page por concurso (marca "#LP-<SIGLA>"). Seis LPs de concurso e uma temática estão no site, todas com a VSL do dono antes de "Por que a Silva Pinto". A home tem a VSL na primeira dobra. Todo botão de LP é verde e leva ao WhatsApp, e o formulário das LPs foi retirado em 29/10. O CAC usa o gasto da Meta, lido às 18h [CM §"As landing pages de concurso"; §"A VSL"; §"O pixel"; §"O CAC"; §"A marca do anúncio direto"].

---

## 2. Linha do tempo das decisões (01/08 a 03/11/2026)

Legenda de quem decidiu: **D** = dono; **H** = head (Bruno); **D+H** = os dois; **E** = "o escritório" (a fonte não diz quem).

| Data | Decisão | Quem | Fonte |
|---|---|---|---|
| 01/08 | Nada encerra sozinho: o pedido de parada vai para gente | E | c 2a4caa89 |
| 02/08 | Experimento: a Bia conduz a proposta de honorários (opt-in). Removido em 27/10 | E | c cc22bfb4; CM §"varredura… etapa B" |
| 05/08 | Nutrição e disparo viram um sistema só; o cliente nunca é nutrido. Fechar a venda entrega a conversa ao Jurídico; o Dia da Equipe é alimentado pelo WhatsApp | E | c 00296743, 34eb6f10, 82246eab |
| 06–07/08 | O portão da oferta usa o checklist do escritório (diagnóstico, provas, gatilhos). Depois vira checklist por etapa (4 portões, 15 itens como menu). Desqualificar se despede: agradece, pede as 5 estrelas e arquiva | E | c 1965decc, d82427c7, 2a53314d; ops:31380 |
| 10/08 | Honorários por faixa: atalhos /honorariosfaixa1 (polícia e militares), 2 (tribunais e carreiras administrativas), 3 (carreiras jurídicas). Fora das três faixas, a proposta é do atendente | E | c f114ac63, a1a79709; ops:30389 |
| 11/08 | "Os três planos do CBMMG, exatamente como o escritório ditou": a origem do menu dos 3 planos | E/D | c 0223e687 |
| 14/08 | "Nenhum lead sem dono" | E | c c44930f6 |
| 17/08 | Três funis (Bia, SDR, Closer) com motivo obrigatório nas saídas. "Bruno é gerente comercial, ele deve ter acesso integral a tudo" | D | c 72259a87 |
| 20/08 | Um rodízio por setor: Comercial com a Camilla, Jurídico com a Maíra. Na reunião, o closer é o organizador, 1 h por padrão | E | c 0f21bed4, 724a240a |
| 21/08 | **Funil definitivo** (spec do escritório): formulário v4 com 7 perguntas e renda em 4 faixas; diagnóstico automático; filtro de renda (R$ 1.500 ou 12x R$ 149); dispensa vigiada; "**regra do Bruno**": nota abaixo de 1/4 do corte é provável erro de digitação, e nada sai ao lead | E + H | c 9461357f; ops:65515 |
| 25/08 | **Os 69 KPIs do head**, meta de R$ 120 mil, regras #35, #38 e #52. Bruno sai do Dia da Equipe ("head não tem meta de atendimento") | H | c d35aad9a, 889ee177; kpis.py:112; dia_equipe.py:32 |
| 27/08 | **Decisões D1–D6** sobre o "Fluxo de Qualificação da Bia" da Direção Comercial. D1: a proposta da reserva sai pela Bia ("decisão expressa do Casil, contra a recomendação"). D2: vigia de 6 h úteis. D3: pergunta do investimento para quem recebe até 1 salário mínimo | D sobre doc do H | c 39bf4e9c, c44930f6, 3bff27bd |
| 27/08 | "Sem dinheiro" vira etapa da SDR, com porta para a nutrição | E | c 70e8760d |
| 01/09 | "Já comece a fazer tudo o que foi pedido pelo meu gerente comercial que não necessite das decisões": nasce o **Manual da SDR**. Regra dura do dono: o escritório nunca promete devolução se o candidato for convocado | D sobre doc do H | c 24504d86; ops:36953-36964 |
| 02/09 | Checklist de **9 etapas**. Horário da Bia: copiloto de 9h às 18h, contenção de 18h às 9h. Ajustes do dashboard pedidos pela Direção Comercial | E/H | c 7382bfb0, 90b78e5c, 18781d2c |
| 03/09 | Dossiê "Atendimento da Bia" (Direção Comercial): preço só depois do veredito; fatos já informados em toda resposta | H | c 62f514ae, a9246f9b |
| 07/09 | Power BI, com "Autorize o Bruno a fazer essa configuração". KPIs no modelo B ("veredito primeiro") | D | c 0f79e3c8, 633945da |
| 09/09 | Auditoria de 08/09: a renda baixa vira sinal; aviso de prescrição; aviso de espera aos 15 min | E | c cee9211d |
| 15/09 | **Documento da Diretoria Comercial (Bruno)**: três pipelines com uma fonte só, os critérios de cada coluna e as duas saídas da Bia. Três regras contra o no-show | H | c 44fd60ea, 6dd19ab2; ops:47561 |
| 16/09 | O escritório fica sem SDR: o **modo SDR** (a Bia conduz até a reunião) é ligado para todos | D | c e26a2317, d12a6f3b |
| 21–24/09 | Presencial: a Bia oferece e o aceite chama o escritório inteiro. A presencial vai à agenda contato@, sempre com o dono. "Closer" e "SDR" nunca chegam ao lead, só "especialista" | D | c 653dd80c, d0b4bdb8, 7e209d94, e7eacc73 |
| 22/09 | Três lembretes de reunião (véspera às 11h, 9h do dia, 30 min antes), pelo documento "CADENCIA fu reunioes" | D | c 538b990d |
| 23/09 | A Bia assina com o nome do atendente. Os perfis de referência do Bruno entram em Redes | D / H | CM §"Os cortes da Bia"; c 8a12c157 |
| 28/09 | **A agenda da Bia é pausada**: quem marca é a SDR | D | CM §"A agenda da Bia está pausada" |
| 06/10 | Critérios do auditor: renda mínima de R$ 2.000; lista fechada de motivos de desqualificação; resposta ambígua | auditor* | c 477ec620; ops:47607 |
| 07/10 | **Auditoria do Head Comercial**: dispensa, edição, horário, nome, empilhamento e reunião | H | c 7d166208 |
| 10/10 | Os 12 cortes da Bia. **Só o follow-up de reunião sai sozinho**. A Bia cala depois que alguém da equipe escreve | D | CM §"Os cortes da Bia"; §"Só o follow-up de reunião" |
| 14/10 | **Critérios de qualificação do dono**; motor do diagnóstico; "toda dispensa é da equipe"; silêncio de 30 min chama a SDR; a equipe depois da Bia (prazo de 15 min); o head configura as etapas; relatórios do comercial (pedido do head); "não existe esperar o resultado para vender" | D / H | CM §§ correspondentes; c 0cdecfc1 |
| 15/10 | **O dono aprova o modelo do head**: a Bia decide e dispensa sozinha; SPEC do dono e do head (itens A–F). Copiloto v2 em vigor e SDR da casa desligado. Rodízio sempre com SDR; toda passagem avisa a SDR. O pipeline novo vira padrão. Primeiras LPs de concurso | D+H | CM §"A Bia decide"; §"✦ Bia Copiloto"; §"O rodízio"; §"As landing pages" |
| 16/10 | **Mínima presumida de 50%**. "Quem vê o lead parado é o head." A anulação pedida só aumenta a nota do cliente. "A Bia sempre empolga" | D | CM §"mínima presumida"; c 980ad079 |
| 17/10 | Respostas do dono no portão: a proposta não sai sozinha no copiloto; PMSP com mínima 30; "PMDF: siga o edital". Fim dos pop-ups gigantes | D | CM §"As respostas do dono no portão"; §"Sem pop-ups gigantes" |
| 20/10 | A SDR e o closer saem; volta o inside sales com a Bia copiloto. Checklist de 4 etapas com o menu dos 3 planos. Honorário só por faixa. Proposta por texto → SDR; primeira fala de gente → "Abordado". CAC pela Meta. Marca de LP. Concurso prescrito. SLA de 5 min. Volta o toque de 4 h. Follow-up zerado e "cumprido". A Bia fecha o diagnóstico (lembretes) | D | CM §§; c 5a127fe4, 0ebc7f28, 20f14566, 4909b871, 748d367e |
| 21/10 | Checklist de **5 etapas** (entra Dor/Desejo). **Pipeline único de inside sales com as 11 etapas do relatório do head**. "Já vi" passa a valer por contato. O primeiro atendente que escreve vira dono. **A Bia nunca pergunta ao lead como é a prova** | D (+H no pipeline) | CM §"O checklist"; §"O inside sales"; §"A Bia nunca pergunta"; c dc5112b7 |
| 22/10 | Remanejo dos leads pelo de/para do head (D6: parado há mais de 30 dias → Nutrição). Cartão de urgências por departamento | D+H | CM §"O remanejo (E4)"; §"Sem pop-ups" |
| 27/10 | Varredura dos Ajustes: o modo SDR fica guardado e desligado; saem o "experimento" e o modo fim de semana. Menu por perfil; o modo do pipeline é só do dono e do head | D | CM §"varredura… etapa B"; §"O menu de cima" |
| 28/10 | **VSL** em todas as LPs, nunca no topo. **"Nova LP e VSL" do head** (prévia, fora do ar). **Leves alterações do head na home** (versão B, publicada) | D+H | CM §"A VSL"; §"A LP principal"; c e5aa6a91 |
| 29/10 | **Formulário retirado de todas as LPs**. Pixel na home e públicos de remarketing. LPs PC PR, PPRS e Heteroidentificação aprovadas. "Leads por dia" (LP × WhatsApp direto). Marca "#WA-<SIGLA>". Contador de cliques | D | CM §"O pixel"; §"Leads por dia"; §"#WA-<SIGLA>"; c 288a8a33 |
| 30/10 | Ficha da inicial v2 só depois da Proposta apresentada. "Aguardando assinatura" em vermelho vivo no chat | D | CM §"A ficha da inicial v2" |

\* O "auditor" de 06/10 não tem nome nas fontes. No dia seguinte (07/10) vem a "Auditoria do Head Comercial", o que sugere que o auditor seja o head, mas isso não está confirmado.

---

## 3. Os materiais do Bruno, um a um

O que foi possível reconstituir com texto e estrutura vem transcrito. O que só aparece mencionado está marcado **[só mencionado]**.

### 3.1 Manual da SDR, "a qualificação com a Bia de copiloto" (agosto/2026)

**O que era:** o "Documento da Direção Comercial (agosto/2026)". Virou dado editável em `/sentinela/wa/manual-sdr` e no painel 📖 do inbox; o que a direção edita fica em `sp_config` (`manual_sdr_override`) [ops:36953-37117; c 24504d86 01/09]. **Ficou de fora, por ordem do dono (01/09):** o passo 1 da virada emocional ("se você for convocado… a gente cancela sem custo"). "Não existe nada nesse sentido." A virada tem dois passos.

**Princípio:** "A Bia entrega o lead DIAGNOSTICADO (critério 1). Dali em diante quem conduz é a SDR, degrau por degrau, até o lead chegar aquecido, convicto e com urgência à proposta da reunião. Cada resposta do script sobe o lead um degrau."

**Três regras:** (1) *Resolva e emende no próximo passo*: a dúvida vira ponte, não beco. (2) *Colecione micro-compromissos*: perguntas curtas, uma de cada vez. (3) *A conversa nunca morre no ar*: o lead nunca fica sem próximo passo ("dominância da SDR").

**Os nove critérios** (antigo = concurso em que já houve eliminação; novo = concurso em andamento):

| # | Critério | Objetivo / texto | Verde · Amarelo · Vermelho |
|---|---|---|---|
| 1 | Diagnóstico (Bia), fixo | Já vem preenchido: a Bia calculou a viabilidade | — |
| 2 | Apresentação com Autoridade, fixo | Duas mensagens, a apresentação e o gancho | — |
| 3 | Histórico, fixo | Antigo: "Há quanto tempo você vem estudando e tentando esse concurso? Imagino que não tenha sido fácil chegar até aqui." Novo: "Há quanto tempo você vem estudando e se preparando pra chegar até aqui? Imagino que tenha sido bastante dedicação." | V: conta a trajetória · A: responde seco → "e como foi esse período pra você?" · Vm: recua → acolhe e reduz o ritmo |
| 4 | Dor / Medo | Antigo: a dor da eliminação; novo: o medo de perder o que está perto | V: emoção concreta · A: "o que mais te incomoda nisso, de verdade?" · Vm: minimiza → volta ao Histórico |
| 5 | Implicação | Antigo: o que os anos parado custaram; novo: o peso da incerteza | A: "e no seu dia a dia, como isso te afeta?" |
| 6 | Desejo (a trava) | O lead VERBALIZA o que muda na vida dele. "Nenhum lead vai para a reunião sem cumprir este critério" | A: "o que isso representaria de verdade pra você?" · Vm: NÃO agenda |
| 7 | Prova | A SDR MOSTRA uma decisão real (botão Decisões). "Nada de percentual de sucesso ou vitória certa" | Vm: acolhe a dúvida, sem prometer |
| 8 | Urgência | Antigo: o prazo jurídico enfraquece a liminar; novo: a janela é o calendário do concurso | Vm: quer aguardar o resultado → virada emocional |
| 9 | Qualificado pra call, fixo | Decisor, compromisso e intenção, emendados no convite. "É o ÚNICO momento em que o especialista e a reunião aparecem" | Vm: não é o decisor → nutrição |

**Textos fixos:**
- *Apresentação 1:* "Oi (nome do lead), tudo bem? Aqui é (nome do SDR), do escritório Silva Pinto Advocacia. A Bia me passou o seu caso (do concurso X). Só pra você saber com quem tá falando: a gente atua só com concurso público há 12 anos, com equipe técnica própria que analisa prova por questão, e processos em 22 estados."
- *Apresentação 2:* "Antes de eu te explicar os próximos passos, queria entender melhor a sua história."
- *Decisor:* "…se você decidir seguir com a gente, é uma decisão sua ou tem mais alguém envolvido?"
- *Convite:* "…uma conversa rápida com o nosso especialista… Uns 30 minutos, pelo Google Meet. Consegue essa semana? Prefere amanhã de manhã ou à tarde?" *Fechado:* "Fechado! Te mando os horários e o link do Meet."
- *Encerramento:* "…acho que o momento ideal ainda não chegou. Prefiro ser honesto com você do que te colocar numa reunião que não vai fazer sentido agora…"
- *Nutrição:* "…vou respeitar o seu tempo… Posso te chamar daqui (X dias) pra ver como ficou?"
- *Virada emocional* (dois passos): (1) "Se não vier a convocação, cada dia sem a ação enfraquece a liminar. Esperar te coloca na mesma posição, só mais tarde e com argumento mais fraco." (2) "Se sair o resultado e não vier o que você espera, como vai se sentir sabendo que tinha uma janela antes?" Em 14/10 o dono acrescentou: não existe esperar o resultado para vender; o lead fica em acompanhamento ativo.

**Semáforo:**
- Verde: continua e anota para o resumo.
- Amarelo: aprofunda com mais uma pergunta.
- Vermelho "quer esperar": aplica a virada.
- Vermelho "sem interesse ou expectativa irreal": encerra com elegância.

**Decisão de agendamento:**
- Bate o corte e passou nos critérios: SIM. Concurso novo e passou nos critérios: SIM.
- Não verbalizou o desejo: NÃO. Quer esperar o resultado: NÃO ainda, aplica a virada.
- Sem condição financeira: NÃO, vai para a nutrição ("caso forte parado por renda").
- Cadastro de reserva sem viabilidade: NÃO, a Bia apresenta pelo WhatsApp.
- Não bate o corte de jeito nenhum: descarte (fica na base para remarketing).
- Não sabe a nota: não trava.

**Nutrição:** guarda três tipos de lead: o caso forte sem renda, o que quer esperar o resultado (acompanhamento ativo) e o desqualificado com potencial futuro.

**Resumo para o especialista**, em cinco blocos: Veredito, Caso técnico, Histórico/Dor/Desejo, Contexto emocional e Dúvidas técnicas [ops:37106-37110].

### 3.2 "Fluxo de Qualificação da Bia" (Direção Comercial, agosto) → decisões D1–D6 (27/08)  [conteúdo do documento só mencionado]

O documento não está no repositório. Restaram as decisões tomadas sobre ele, implementadas em quatro fases do "Portão da Bia":
- **A1:** concurso sem corte no banco deixa de qualificar por descarte. Edição do ano ou do anterior qualifica; edição mais velha fica "em diagnóstico".
- **A3:** o alerta à SDR nasce no desfecho, não no preenchimento.
- **D2:** o selo do estágio aparece ao lado do nome; o vigia chama gente após 6 h úteis.
- **D3:** a pergunta do investimento sai também para quem recebe até 1 salário mínimo.
- **D1/D5:** o "cenário 2" do documento (habilitado mas abaixo das vagas é cadastro de reserva) segue uma sequência "obrigatória e sem atropelo": primeiro o resultado, depois a pergunta do recurso, e só o SIM destrava a proposta. A proposta sai pela Bia com o texto do escritório, por "decisão expressa do Casil, contra a recomendação registrada no modelo". Desde 17/10 isso só vale onde a Bia conduz sozinha, nunca no copiloto.
- **D6:** citada junto com a D2 [c 39bf4e9c, c44930f6, 3bff27bd 26–27/08].

### 3.3 Os 69 KPIs do head (25/08) e a meta

**O que era:** a lista dos indicadores que o head olha todo dia, por etapa do funil. Para cada um ele pediu o número absoluto (o sistema conta) e o percentual (o painel calcula). A tela é `/kpis`; os dados saem também em `/api/kpis` e no Power BI. **Regra da tela:** não inventar número. O que o banco não sabe sai em âmbar, nunca como zero [kpis.py:1-40; c d35aad9a].

**Meta:** R$ 120 mil por mês "como ele ditou" (`META_PADRAO`). A projeção é a média diária × 22 dias úteis [kpis.py:112-113].

**Três regras do head que viraram conta** [c 889ee177 25/08]:
- **#35** "Como todas as vendas são por reunião, aquelas que não forem lançadas no dia em que a reunião foi realizada, automaticamente foram feitas por follow up."
- **#38** A nota de 1 a 5 da qualidade do lead é dada "apenas no painel do closer… após a reunião". No inside sales, é dada no Follow-up e nas saídas.
- **#52** "A venda sempre é lançada após a assinatura, então pode ser naquele mesmo dia": a data do contrato vale como data da assinatura.

**A lista** [kpis.py:829-1220] (blocos: I.A (Bia), SDR, Closer, Contrato, Financeiro, Visão geral, Marketing):
- **Bia (1–12):**
  - 1 Entrada de leads no WhatsApp · 2 Formulários iniciados · 3 Formulários concluídos · 4 MQL · 5 Desqualificados
  - 6 Desqualificação por renda · 7 Desqualificação por sem caso · 8 Não preencheram o formulário · 9 Sem resposta à Bia
  - 10 Reengajamento · 11 SLA do 1º contato da Bia · 12 SLA até a virada para a SDR
- **SDR (13–22, 70, 71):**
  - 13 Recebidos da Bia · 14 Checklist completo · 15 Abordados · 16 SLA de receber até o 1º contato · 17 Sem resposta à atendente
  - 18 Prontos para proposta não convertidos · 19 No-shows · 20 Show rate · 21 Remarcados · 22 Tentativas médias de agendamento
  - 70 SLA da SDR · 71 Perdas por abandono
- **Closer (23–38, 72):**
  - 23 Reuniões realizadas · 24 Propostas em reunião · 25 Taxa de proposta · 26 Receita por reunião · 27 Vendas fechadas
  - 28 Conversão reunião → venda · 29 Ticket médio · 30–32 Vendas por Faixa 1 (polícia e militares), 2 (tribunais e administrativas) e 3 (carreiras jurídicas)
  - 33 Tempo de fechamento · 34 Follow-up pós-reunião · 35 Vendas por follow-up · 36 Tempo em Negociação · 37 Negociação → Venda
  - 38 Nota média do lead · 72 Vendas perdidas por motivo
- **Contrato (39–42):** 39 Contratos assinados · 40 Taxa de assinatura · 41 Fechamento até a assinatura · 42 Tempo aguardando assinatura/pagamento
- **Financeiro (43–54):**
  - 43 Receita vendida · 44 Valor coletado · 45 A receber · 46 Meta · 47 % da meta · 48 Faltam
  - 49 Projeção · 50 Dias úteis restantes · 51 Receita necessária por dia · 52 Pagamento após assinatura · 53–54 Inadimplência
- **Visão geral (55–63):** conversões entre etapas e custo por MQL, por reunião e por venda.
- **Marketing (64–69):** 64 Investimento · 65 CPL · 66 CPQ · 67 Custo por SQL · 68 CAC · 69 ROAS

**No inside sales (21/10):** os KPIs de reunião, no-show e negociação saem da tela (10, 19–26, 28, 33–37, 41, 57–59, 62, 71). Entra o **KPI 73, conversão proposta → venda** [kpis.py:52-90, 1254-1300].

### 3.4 Pedidos da Direção Comercial de 01 a 03/09 (dashboard e dossiê "Atendimento da Bia")  [dossiê só em parte]

**Ajustes do dashboard (02/09)** [c 18781d2c]:
- A Nova Venda ganha "Detalhes da negociação" e "Contrato assinado/pendente".
- A nota da reunião ganha o motivo.
- "Perdido" vira "Venda perdida".
- Na SDR, entram as colunas "No-show" e "Perda por abandono" e o contador de tentativas de agendamento.

**Dossiê "Atendimento da Bia" (setembro, 12 pontos).** Só os pontos 1, 6–9 e 12 aparecem nas fontes:
- (1) **O preço só depois do veredito**: o veredito negativo nunca ouve preço.
- (6/7) O veredito conclui e anuncia a passagem conforme o horário ("amanhã, a partir das 9h" fora do expediente).
- (8) O modo da Bia aparece no `/health`.
- (9) Os fatos já informados vão em toda resposta (nome, concurso, fase, nota, renda), para a Bia não perguntar de novo.
- (12) Testes [c 62f514ae, a9246f9b 03/09].

### 3.5 Documento da Diretoria Comercial de 15/09 (Bruno): três pipelines e os critérios de cada coluna

**O que era:** um relatório de defeito ("os atalhos de etapa que aparecem na conversa não correspondem às colunas do quadro") somado a um pedido de medir cada papel separado ("o pipeline único atual mistura etapas da Bia com etapas da SDR, impossibilitando medir performance individual"). O resultado foi uma lista única de etapas em Python, embutida nas telas. Hoje esse desenho é o **modo guardado `tres_pipelines`** [ops:47559-47852; c 44fd60ea].

- **Pipeline 1 — BIA (automático):** "Nenhuma etapa aqui é movida à mão: elas servem para MEDIR o topo do funil."
  - Etapas: Novo lead → Formulário enviado → Formulário concluído → MQL.
  - Saídas: Sem resposta (motivos: nunca respondeu à abertura, número errado, não era o lead); Não preencheu (abriu e não terminou, nem abriu, disse que preencheria e sumiu); Desqualificado pela Bia, "DIFERENTE do Desqualificado da SDR de propósito".
- **SDR (Rafaela):** "Do MQL à reunião marcada."
  - Etapas: Novo lead (o mesmo cartão do MQL) → Abordado → Qualificado → Aquecimento ("Autoridade, Prova e Valor") → Pronto pra call ("É o SQL") → Reunião agendada.
  - Desvios: No-show (fica na SDR), Diagnóstico manual, Dispensa sugerida.
  - Saídas: Desqualificado, Perdido (motivos: parou de responder, desistiu, não reagendou, número não atende).
  - Em 20/10 o dono acrescentou Proposta apresentada, Aguardando assinatura/pagamento e Venda realizada.
- **Closer (Guilherme):** "Da reunião realizada ao primeiro pagamento confirmado."
  - Etapas: Reunião realizada → Follow-up ("COM data. Sem data marcada ele não está pensando: está saindo") → Negociação → Venda fechada → Aguardando assinatura/pagamento.
  - Saídas: Venda realizada (= "Cliente"); Venda perdida (motivos: achou caro, não decide sozinho, fechou com outro escritório, desistiu da ação, sumiu depois da proposta, outro).
- **Campos do cartão:** checklist da SDR (Autoridade, Prova, Valor) e faixa do produto, gravados campo a campo [ops:35598].
- **As duas saídas da Bia** (Sem resposta, Não preencheu) são gravadas quando a cadência desiste [ops:58413].

### 3.6 Auditoria do Head Comercial (07/10, #885)

Três blocos [c 7d166208]:

1. **Dispensa, edição e horário.**
   - Conta que não fecha pede a confirmação do lead antes da dispensa ("errou 2 — é isso mesmo?").
   - A dispensa não sai para lead em reunião, negociação, proposta, contrato ou com gente na conversa.
   - O ano do formulário fora do catálogo não etiqueta.
   - "Segunda" é dia da semana, e "das 17" é hora.
2. **Nome e empilhamento.**
   - Um nome único por lead.
   - No máximo **3 mensagens seguidas** da Bia sem resposta do lead.
3. **Reunião.**
   - O lead entra como convidado do Meet; o Google lembra 15 min antes (tela) e 30 min antes (e-mail).
   - Sem link, a confirmação sai mesmo assim.
   - Na terceira remarcação, intervenção.
   - O contrato de caso que a triagem deu como inviável só sai com justificativa escrita.

### 3.7 Relatórios do comercial, no molde dos "Insights" de CRM (14/10, pedido do head)

Em `/sentinela/wa/relatorios`, só para a gestão: doze cartões comparados ao período anterior. Os principais:
- Leads novos; MQL e taxa Bia; reuniões e taxa SDR.
- Vendas e taxa Closer; conversão ponta a ponta.
- Funil, perdas, tempo, desempenho por pessoa e metas do mês.

Todo número abre a lista dos leads. Regras de contagem [relatorios_comercial.py:3-60]:
- taxa Bia = MQL ÷ leads novos;
- taxa SDR = agendadas ÷ MQL;
- taxa Closer só com quem teve a reunião antes da venda.

**No inside sales:**
- **taxa de proposta** = propostas ÷ qualificados;
- **taxa de fechamento** = vendas de quem teve proposta antes ÷ propostas;
- os cartões de reunião somem.

Também em 14/10, a pedido do dono, **o head ganha o editor de etapas** (como o "Editar pipeline" do Pipedrive): renomear, mudar a ordem, criar etapa, apagar a que ele criou e definir os dias até o cartão ficar parado. Há duas restrições: etapa de fábrica não se apaga, e nome com palavra de automação ("proposta", "cliente", "qualific"…) é recusado [CM §"O head comercial configura as etapas"].

### 3.8 O modelo do head e a "SPEC do dono e do head" (15/10)

**O modelo do head, aprovado pelo dono ponto a ponto:**
- "A Bia passa a dispensar sozinha" → "sim".
- "O silêncio de 30 min tem que ir para a SDR sim".
- Frases do head: "**Qualificar é fazer a conta e dar o veredito**"; "**A Bia não atribui o lead à SDR antes de terminar o diagnóstico**"; "Não bate nem com todas as questões anuladas → desqualificado"; "não bate [o corte], mas sai de reprovado para cadastro de reserva → reserva"; fora da objetiva, "investiga um pouco mais e aí sim aciona a SDR".

Isso revogou o "toda dispensa é da equipe" e a "coleta sem veredito" de 14/10 [CM §"A Bia decide o diagnóstico"; c 6118e5d7].

**A SPEC** (os itens conhecidos):
- **A:** concurso sem régua → a gestão recebe a lista `/certames/sem-regua` [ops:60115].
- **B:** a leitura de quais questões o lead errou (a lista solta, a rajada, a resposta depois da passagem) [CM §"A Bia lê quais ele errou"].
- **D:** com renda abaixo de R$ 1.500 (ou desempregado), a pergunta do investimento sai sempre; o "não" é caso forte na nutrição [ops:68572].
- **E:** o Radar guarda tudo o que a Bia lê do certame (prova, anuláveis com os números, classificação, cartão-resposta) [CM §"O Radar diz tudo"].
- **F:** a lista do dia das dispensas da Bia, com o "reverter" [CM §"A lista do dia das dispensas"].
- O item C não aparece nas fontes.

Também do head:
- "regra D do head": caso forte sem renda vai para a nutrição [ops:60945, 61092];
- "regra do head" da imagem: imagem de novo → popup para a SDR [ops:14824].

### 3.9 O relatório do head para o inside sales (≈20–21/10): o pipeline de 11 etapas

**O que era:** o relatório que troca as três pranchas por uma, com as 11 etapas, o de/para de onde vem cada uma e os motivos das saídas. O "item 5" do mesmo relatório pede **"a LP com VSL e prova social, que passa a ficar entre o anúncio e o WhatsApp"** [origem_lp.py:3-5]. Os demais itens só aparecem por esses efeitos. O texto (`cri`) de cada coluna vem do código [ops:47890-47961]:

| # | Etapa (nome gravado) | Critério | Engole (de/para) |
|---|---|---|---|
| 1 | Novo lead ("Novo") | "Acabou de chegar no WhatsApp. Primeiro contato: ninguém atendeu ainda." | Novo lead |
| 2 | Em diagnóstico | "A Bia está fazendo o diagnóstico… ou a equipe faz o diagnóstico manual quando ela não fecha sozinha." | Formulário enviado, Formulário concluído, Diagnóstico manual |
| 3 | Qualificado | "Diagnóstico concluído: o lead tem caso confirmado e está pronto para ser atendido pela equipe." | Qualificado pela Bia |
| 4 | Em atendimento | "A equipe roda o checklist obrigatório do inside sales e prepara o lead para receber a proposta." | Atendendo, Aquecimento, Pronto pra call, Reunião agendada, No-show, 1ª/2ª tentativa, Reaquecimento |
| 5 | Proposta apresentada | "…enviada no WhatsApp ou apresentada por ligação: ele já sabe o valor e as condições." | Reunião realizada, Reserva · proposta enviada |
| 6 | Follow-up | "Recebeu a proposta e não fechou: a equipe acompanha, trabalha as objeções e reforça o valor." | Negociação |
| 7 | Aguardando assinatura/pagamento | "Aceitou a proposta: contrato enviado, esperando assinar e pagar." | Venda realizada (do closer), Venda fechada, Contrato enviado |
| 8 | Nutrição | "Acompanhamento de longo prazo: não está pronto para comprar agora, mas tem futuro. Fica fora da cobrança de vácuo." | Sem dinheiro, Perda por abandono |
| 9 | Desqualificado (saída) | "…sempre com o motivo e com quem desqualificou." | Desqualificado pela Bia, Sem resposta, Não preencheu, Dispensa sugerida |
| 10 | Venda realizada ("Cliente", saída) | "Contrato assinado e primeiro pagamento confirmado. O cartão passa ao Jurídico." | — |
| 11 | Venda perdida ("Perdido", saída) | "Recebeu a proposta, não fechou e desistiu. Sempre com o motivo." | Venda perdida, Não fechou |

**Motivos fechados** [ops:47614-47620]:
- Desqualificado (7): Sem caso · Sem condição financeira · Sem disposição para investir · Fora do escopo · Nunca respondeu · Não preencheu formulário · Sem urgência.
- Venda perdida (6): Achou caro · Não decide sozinho · Fechou com outro escritório · Desistiu da ação · Sumiu depois da proposta · Outro.

**Decisões D2–D7 do inside sales** [CM §"O inside sales" E2–E4]:
- D2: motivos da lista fechada.
- D3: quem desqualificou é obrigatório (`sp_desqualificacao`).
- D4: a Bia dispensa sozinha.
- D5: entrar na Nutrição inscreve na nutrição de longo prazo.
- D6: remanejo; o parado há mais de 30 dias em Atendendo, Reunião ou No-show vai para a Nutrição.
- D7: o dono pode religar as três pranchas.
- **A reunião deixou de ser etapa**: marcar leva o lead a "Em atendimento".

### 3.10 "Nova LP e VSL" (28/10): a LP principal do diagnóstico

**O que era:** o desenho do head para uma página com um único trabalho: "fazer o candidato chegar ao diagnóstico já confiando no escritório". São **17 blocos em três etapas** (impactar 1–3, conectar 4–9, converter 10–17). A VSL do Dr. Casil fica logo abaixo da manchete. **Todos os botões dizem "Quero meu diagnóstico"** (o head: "Um único botão evita dúvida sobre o próximo passo"); a mensagem do botão é "Olá! Quero meu diagnóstico.", com a marca `#LP-DIAGNOSTICO`. O dono: "Vamos começar a construir desse jeito… Antes de colocar no ar aquilo que você mudar, mande aqui para mim." **Situação:** prévia em `/lp/diagnostico`, NÃO aprovada para o site [lp_principal.py:1-60; CM §"A LP principal"].

**Os blocos** (títulos do `lp_principal.html:228-470`):
1–3. Manchete "Foi eliminado do concurso? *A decisão da banca pode não ser definitiva.*", com "Há 12 anos defendemos exclusivamente candidatos de concurso público…" e "A banca erra. E um erro dela não vira regra só porque ela decidiu manter." Depois a VSL ("Assista antes de pedir seu diagnóstico", com legendas), o botão e os selos verificáveis (12 anos, 22 estados, OAB com link ao CNA, avaliações do Google).
4. Depoimentos em vídeo.
5. "Você sabe o que custou *chegar até aqui.*" Quatro momentos: o sacrifício, o quase, a porta fechada, o que ficou.
6. "Não é impressão sua. *A banca também erra.*" Um exemplo de agora, tirado da LP da PMES 2026 (anuladas pela banca × as que a equipe identificou).
7. "Qual decisão tirou você *do concurso?*" Seis cartões: objetiva, discursiva, TAF ou médico, psicotécnico ou investigação, heteroidentificação, títulos, classificação ou nomeação.
8. "O que pode mudar *no seu caso*": anular, recalcular, reclassificar, voltar, seguir. "A validade do concurso ≠ o prazo para ir à Justiça."
9. "Não é promessa. *São decisões.*" Seis decisões do escritório, com os dados tarjados.
10. "Antes de qualquer ação, *uma análise de verdade.*" Quatro passos, terminando em "Se não houver [fundamento], dizemos isso com clareza".
11. Quem está à frente: as falas do dono na VSL ("Já fui candidato de concurso público por muitos anos…"; "Nós não somos mais um escritório de advocacia que também advoga para concurseiros. A gente só faz isso.").
12. "A gente não some *depois do contrato.*": contrato antes do pagamento, canal direto, atualização a cada movimentação, acompanhamento nas etapas seguintes.
13. "Para quem é, *e para quem não é.*"
14. "Alguém em casa está desconfiado? *Mostre esta parte.*" Botão para enviar a página pelo WhatsApp.
15. FAQ, com o título "Dúvidas que podem estar impedindo você de lutar pela sua vaga". Treze perguntas na ordem dos medos: "Como sei que vocês não são golpe?", "Depois que eu fechar, vou ter atendimento?", "Vocês garantem…?" ("Não, e desconfie de quem garante"), "Quanto custa o diagnóstico?", validade/prazo, eliminado há anos, estado, ir ao escritório, tempo, "E se eu perder a ação?", retaliação da banca, pagamento ("condições apresentadas depois do diagnóstico… no contrato, que chega antes de qualquer pagamento"), a família na conversa [lp_principal.py:100-156].
16. Fechamento: "O prazo para ir à Justiça *não espera.*"
17. Rodapé de verificação: OAB, Google, Instagram, endereço, CNPJ, atendimento.

**Pendências "a confirmar"** (a publicação é recusada enquanto não esvaziarem) [lp_principal.py:64-73]:
- o vídeo editado no YouTube como não listado;
- a frase de cada cliente nos depoimentos;
- os compromissos depois do contrato;
- "o contrato é enviado antes de qualquer pagamento";
- o horário de atendimento;
- as respostas de "E se eu perder a ação?" e "Posso sofrer alguma retaliação da banca?".

### 3.11 As leves alterações do head na home (28/10)

O dono escolheu "Manter a principal atual" e aplicar de leve o que o head propôs (a "versão B"). São quatro trocas, e depois de ver a prévia o dono disse "pode publicar" [ferramentas/home_do_site/ajustar_home.py:1-20; home_no_site.py:1-20; c e5aa6a91]:
1. a VSL no topo, à direita do título;
2. "Quero meu diagnóstico" em todos os botões verdes;
3. um formulário curto antes do WhatsApp, com a marca `[LP-SITE]`; o formulário caiu em 29/10 com o de todas as LPs, e o botão passou a ir direto;
4. o cartão das avaliações leva ao Google, e a OAB leva ao CNA.

O aviso vermelho do prazo passou para depois do topo. A cópia anterior ficou em `public_html/index.html.bak-20261028`.

### 3.12 Outros materiais menores do Bruno

- **Perfis de referência para Redes (23/09):** os 9 links de bio que ele mandou viraram perfis de referência [c 8a12c157; redes.py:468].
- **Power BI:** ele é o primeiro autorizado (`powerbi_autorizados` = "bruno") [powerbi.py:332].
- **Daily brief do head:** o template `daily_comercial`, com 7 variáveis [daily_brief.py:12]. **[só mencionado: o conteúdo não está no repositório]**
- **"Regra do Bruno" (21/08):** nota abaixo de 1/4 do corte é provável erro de digitação; nada sai ao lead e uma pessoa confere [ops:65515].

### 3.13 Atribuição nas fontes: o checklist de 5 etapas e o menu dos 3 planos são do DONO

As fontes **não** os atribuem ao head:
- O checklist de 4 etapas (20/10) e depois de 5 (21/10) foi pedido pelo dono: "Nesse período que eu fiz inside sales, eram apenas 4 etapas…" e "inclua mais uma etapa no check-list".
- O menu dos 3 planos é "o de agosto, mandado pelo dono nas conversas do inside sales" (origem: os três planos do CBMMG, 11/08) [ops:31507-31525, 31614-31620; c 0223e687].

Os textos vêm transcritos em 4.6.

---

## 4. Regras vigentes por tema

### 4.1 Captação e origem: anúncios, LPs, VSL, pixel
- **Duas formas de anúncio, cada uma com sua marca.**
  - O anúncio de clique para o WhatsApp termina com "(Vim pelo anúncio #WA-PMERJ)" (`FRASE_WA`); quem troca os anúncios é a sessão de tráfego.
  - A LP termina o botão com "(Vim pela página do escritório #LP-<SIGLA>)".
  - A origem do lead é a primeira marca. A mensagem com `referral` é sempre do anúncio.
  - A frase "Olá! Quero uma análise gratuita do meu caso de concurso público." nunca identifica LP, porque é também a frase do anúncio [CM §"De qual landing page veio o lead"; §"A marca do anúncio direto"].
- **LPs por concurso, regra do dono "para sempre":** todo botão leva ao WhatsApp, é verde, e cada dobra tem um.
  - O fio da página: dor → o que a banca fez → o que a análise achou → simulador → caminho judicial → prazo → 12 anos de autoridade → como funciona → WhatsApp.
  - "**A escrita convence, custe o que custar; a única proibição é prometer resultado**" (dono, 15/10). Nada inventado: número, data, decisão e depoimento só os que existem. As avaliações do Google são as reais, com 629 de reserva.
  - Razão social e CNPJ vão em toda página.
  - Duas páginas vizinhas não repetem o mesmo topo [CM §"As landing pages de concurso"].
- **No site** (APROVADAS): /pmes, /pmsp2026ii, PMERJ (dois caminhos, 2014 e 2024), /tjrj (Técnico e Analista), /pcpr (Delegado, Agente e Papiloscopista), /pprs (Policial Penal) e /heteroidentificacao. A /diagnostico ainda não [lp_no_site.py:81-89]. A próxima página que o dono pediu em 21/10 foi a da heteroidentificação, já publicada.
- **VSL** (28/10): o vídeo de 4 min do dono, "A palavra da banca não é a última", entra em toda LP **logo antes de "Por que a Silva Pinto"**, nunca no topo (o dono: "Não faz sentido colocar a VSL na primeira dobra substituindo esse vídeo"). Na home, a VSL vai na primeira dobra.
  - Toca sem som, com legenda gravada no vídeo; o botão "Falar com a equipe" fica logo abaixo.
  - O pixel recebe `VSL` com as etapas mudo, som, 25, 50, 75 e fim.
  - O texto em volta segue o Provimento 205/2021: sem "gratuito" e sem promessa [CM §"A VSL"].
- **Pixel da Meta** (um só, `LP_META_PIXEL_ID`). Para cada página há dois públicos de remarketing, "visitou e NÃO chamou no WhatsApp" (14 dias) e "chamou pela página" (30 dias), além de "assistiu a metade da VSL" (30 dias). Página nova ganha os dois públicos dela. A home voltou a ter pixel em 29/10. **Google: nenhuma tag instalada** [CM §"O pixel"].
- **Leads por dia** (29/10): uma comparação de safra entre a campanha que leva ao WhatsApp direto e a que leva à LP, com o gasto por campanha. O contador de cliques no WhatsApp das LPs mostra cliques × leads [CM §"Leads por dia"; c 288a8a33].

### 4.2 Qualificação: os critérios da Bia
- **Os dois critérios do dono** (14/10): "O primeiro é saber se ele tem direito a fazer o processo e se o nosso processo terá um resultado útil para ele. O outro é… enviar o formulário e ver a capacidade financeira do lead. Quando for impossível fechar o diagnóstico pela Bia, é necessário acionar imediatamente a SDR" [CM §"Os critérios de qualificação do dono"].
- **Na objetiva, decide a MÍNIMA do edital.** A linha das vagas só gradua: vagas imediatas, reserva ou corte a publicar. **Os quatro casos:**
  - abaixo da mínima, mas chega a ela com as que errou: QUALIFICADO · APTO À CONVOCAÇÃO;
  - na mínima ou acima, e errou ao menos uma da lista: QUALIFICADO · RECLASSIFICAÇÃO;
  - na mínima ou acima, sem nenhuma da lista: sem ganho na objetiva, e a SDR decide;
  - abaixo mesmo com todas: sem caso [CM §"Os critérios"; motor_diagnostico.py:1985-2000].
- **Sem régua, mínima presumida de 50%** da nota máxima, desde que o sistema saiba o total (pela régua ou pelo atalho). "Lead nenhum pode ficar parado esperando." A dispensa pela presumida sai marcada e, no inside sales, vira dispensa SUGERIDA [CM §"mínima presumida"; §"E2"].
- **As questões de tese fraca somam** ("não tem problema incluir na conta"). Número fora da lista ou incerto não soma e nunca deixa dispensar (DEPENDE, a SDR decide). Quem alcança a mínima das cotas não é dispensado [CM §"A Bia decide"; §"A revisão"].
- **Fora da objetiva, a fase qualifica.** A Bia pergunta o motivo uma vez (mais uma pergunta se faltar a data) e anima sem promessa (`MSG_FRENTE_ENCORAJA`). O aprovado que espera a nomeação tem perfil próprio: perguntas sobre posição, preterição e validade [CM §"Os critérios"; §"Chamar gente não cala a Bia"].
- **Renda:** o formulário tem 4 faixas (desempregado, 1 SM, 2–3 SM, 3+ SM). Renda baixa (desempregado ou 1 SM) ouve a pergunta do investimento depois do veredito positivo. "Sim" passa. "Não" vira "Sem condição financeira", caso forte na nutrição e nunca "sem caso". A resposta ambígua ganha uma reformulação e, na segunda, vai à SDR. "À vista não tenho, mas 12x consigo" não é recusa [c 9461357f; c 477ec620; CM §"A revisão da Bia decide"].
- **Nenhuma lista sai sem o concurso identificado.** Policial penal sem estado não tem lista; a Bia pergunta o estado uma vez [CM §"Os critérios"].
- **"Vou esperar o resultado" é MQL para a SDR vender agora.** A Bia nunca manda aguardar [CM §"Os critérios"].

### 4.3 Dispensa
- **A Bia dispensa sozinha** com "Desqualificado · Sem caso" (quem = Bia), usando o balão de sempre ("Por honestidade…", com "a nota mínima do edital"). O lead vai à base de nutrição e não passa pela SDR [CM §"A Bia decide"; §"E2" D4].
- **Ela não dispensa quando:**
  - há gente na conversa;
  - a dispensa seria pela mínima presumida ou o número é ambíguo (nesses casos a dispensa é sugerida);
  - a mínima não está confirmada (`corte_e_minima`);
  - a lista que saiu pode não ser a do lead;
  - o lead alcança as cotas.

  Antes de toda dispensa vem o "é isso mesmo?" [CM §"(16/10) Quando a Bia NÃO dispensa"].
- A gestão vê a lista do dia (`/sentinela/wa/bia/dispensas`) e **reverte num clique**. O lead revertido vai para "Diagnóstico manual" com a SDR, e nada sai para ele [CM §"A lista do dia das dispensas"].
- **Concurso prescrito nunca dispensa.** Ver 4.14.

### 4.4 Passagem para a SDR e rodízio
- **A porta é única** (`_virada_de_mao` → `_chamar_gente` → `_atribuir_na_passagem`). Toda passagem chama a SDR **em todo modo**, mesmo com a janela de 24 h fechada (aí com aviso de mandar um modelo). Só gente apaga o aviso [CM §"Toda passagem chama a SDR"; §"A passagem… com a janela fechada"].
- **O rodízio sempre dá uma SDR**, esteja on-line ou não: "TEM QUE SEMPRE ATRIBUIR A UM SDR, esteja online ou não". Só conta ativa entra. A cadeia é rodízio → SDRs ativas → head, e nunca o dono [CM §"O rodízio"].
- **O primeiro atendente que escreve depois da Bia vira o dono** da conversa até uma troca manual. Dono do escritório, head e controller não tomam a conversa ao escrever. Todos veem todos os leads, com o filtro "Só os meus" [c dc5112b7 21/10].
- **Prazo de 15 minutos úteis** do lead passado até a primeira mensagem de gente. Vencido, vira alerta e chamado ao **head comercial**. "Quem vê o lead parado é o head" [CM §"A equipe depois da Bia"; c 980ad079].
- **A Bia não atribui antes de terminar o diagnóstico** (o head). Silêncio do lead nas perguntas do diagnóstico: a Bia cobra aos 30 min e de novo 2 h depois; só sem resposta a SDR recebe, calada. Nas perguntas depois do veredito (investimento, reserva), na frente e na régua, o silêncio de 30 min vai à SDR [ops:62346-62364].
- **Proposta por texto vai à SDR.** A fala de gente com parcela, juros, desconto ou valor que não é o do mínimo leva o lead a "Proposta apresentada". A primeira fala de gente sem preço leva a "Abordado"/"Em atendimento". Quem decide é uma regra escrita, nunca a IA [CM §"A proposta por texto vai à SDR"].

### 4.5 Abordagem e checklist do atendimento (inside sales, 5 etapas)
| # | Etapa | Como fecha | Texto fixo / modelo |
|---|---|---|---|
| 1 | DIAGNÓSTICO (Bia) | Pelo fato (o portão), nunca por frase | — |
| 2 | APRESENTAÇÃO COM AUTORIDADE | Um item de autoridade basta (12 anos só com concurso, equipe técnica, 22 estados, o método) | "Antes de a gente seguir, quero que você saiba com quem está falando: aqui é o Escritório Silva Pinto Advocacia, do Dr. Casil da Silva Pinto (OAB/RJ 189.781). São 12 anos dedicados só a concurso público, com uma equipe técnica própria que compara edital, ato e prova, peça a peça, em vez de recurso genérico. Temos clientes em 22 estados, tudo 100% digital. É esse trabalho que vai olhar o seu caso." [ops:31450] |
| 3 | DOR / DESEJO | A dor por frase nossa; o desejo só com a resposta do lead | Modelo: "Me conta uma coisa: se esse concurso ficar para trás, o que você perde de verdade — o tempo de estudo, a vaga, o plano que você tinha? E se der certo e você entrar, o que muda na sua vida e na da sua família daqui em diante?" [ops:31611] |
| 4 | PROVA SOCIAL | Depoimento, relatório técnico, resultado ou espelho. O cartão mostra o que já foi enviado | — |
| 5 | APRESENTAÇÃO DE VALORES | Só quando o menu SAI (linha de preço do texto fixo, ou um plano com preço) | O menu dos 3 planos (4.6) |

O menu só abre com as quatro primeiras etapas cumpridas. A Bia nunca diz número nessa etapa: "o menu dos 3 planos vem dessa pessoa". O "Bia sugerir" leva o menu como único preço. Para voltar às 9 etapas sem deploy: `bia_checklist_inside_sales=nao` [CM §"O checklist do inside sales"; ops:31640-31660].

### 4.6 Proposta e planos
**O menu dos 3 planos** (texto fixo `script_valores`, trocável em `sp_config`) [ops:31620-31637]:

> Esse concurso tem diversas fases, como objetiva, discursiva, TAF, exame de saúde, psicológico, investigação social etc. Contratando uma de cada vez, só nesse exemplo, seriam seis contratos de R$ 1.500: totalizando R$ 9.000 (e você decidindo tudo de novo seis vezes, sempre logo depois de ser eliminado, que é o pior momento pra decidir).
>
> Por isso *nós temos 3 planos de serviço*:
>
> PLANO CARREIRA cobre este concurso inteiro e qualquer outro concurso para o mesmo cargo (no período de 12 meses), incluindo eliminação no curso de formação e ação por preterição na nomeação. O Dr. Casil acompanha pessoalmente e a ação sai em 24 horas.
> R$ 5.000 à vista no PIX, ou 12x de R$ 499 no cartão.
>
> PLANO *BLINDADO cobre TODAS AS FASES DO CONCURSO, em todas as instâncias, até STJ e STF*.
> R$ 3.000 à vista no PIX, ou 12x de R$ 299 no cartão.
> *Você economiza R$ 6.000* em relação a contratar fase por fase.
>
> PLANO BÁSICO é essa fase para qual você nos procurou, sozinha, também em todas as instâncias.
> R$ 1.500 à vista no PIX, ou 12x de R$ 149 no cartão.
>
> Qual plano fica melhor para você?

- **O investimento mínimo** (critério, não proposta): "…o investimento mínimo para o escritório atuar no seu caso é R$ 1.500 à vista ou 12x de R$ 149. Você teria condição de fazer esse investimento?" [ops:41695].
- **Honorário só por faixa** (dono, 20/10: "Os honorários não serão mais por concurso, e sim por faixas, com 3 planos, como estão nos atalhos"). Os atalhos são /honorariosfaixa1 (policiais e militares), /honorariosfaixa2 (tribunais e carreiras administrativas) e /honorariosfaixa3 (juiz, promotor, defensor, procurador, delegado). Fora das três, a proposta é da atendente. O texto dos atalhos fica no banco, não no repositório [c 0ebc7f28; ops:30389-30391].
- **A Bia nunca diz preço no copiloto**, e a proposta nunca sai sozinha no copiloto. Na reserva aceita, ela diz só "Que ótima decisão! Já passei o seu caso para a nossa especialista: é ela quem te apresenta as condições do trabalho, aqui mesmo pela conversa." [CM §"As respostas do dono no portão"].
- **Cadência da proposta:** marcos aos 30, 60, 120, 240 e 360 min úteis depois da etapa quente; a etapa Proposta pausa a nutrição [ops:4750; CM §"O head comercial configura"].

### 4.7 Follow-up
- **Sai sozinho:** os lembretes da reunião, o envio que uma pessoa agendou, os avisos internos e (desde 20/10) **o toque de 4 h** da cadência enxuta, dentro da janela de 24 h. Os de 30 min e 20 h e os templates do dia 2/5/8 não saem; o resto a SDR faz à mão pelo WhatsApp Web [CM §"Só o follow-up de reunião"; c 4909b871].
- **Follow-up cumprido:** a mensagem de gente, ou o agendamento depois do vencimento, tira o contato do card. A fala da Bia e o template automático não contam [c f307d74a].
- A lista foi **zerada em 20/10 às 17h30**: o que venceu antes do corte não aparece [c 890dd156].
- **Lembretes do diagnóstico** da Bia: aos 30 min e 2 h depois [ops:62346].
- **Urgências:** SLA de **5 min** (as faixas de cor são 5, 15 e 60 min). Primeiro vem o lead que espera a NOSSA resposta ("Lead que está aguardando resposta nossa é sempre prioridade"), na ordem dinheiro na mesa → qualificado → resto. "Já vi" tira só aquele contato por 5 min. O cartão é do departamento inteiro. Nada de pop-up gigante [CM §"As urgências"; §"Sem pop-ups"; c 20f14566].

### 4.8 Reunião online e presencial
- No inside sales **a reunião não é etapa**: marcar leva a "Em atendimento", e o no-show fica em `sp_reuniao.compareceu=0` [CM §"E2"].
- **A agenda automática da Bia está pausada** desde 28/09. Quem marca é a SDR: a Bia avisa o lead, uma vez a cada 6 h, que a equipe vai passar os horários, e abre o chamado "MARQUE A REUNIÃO". Para religar: `bia_agenda_automatica=sim` [CM §"A agenda da Bia está pausada"].
- **Online:** Meet, 1 h, com o closer como organizador e o lead convidado. "Quem faz reunião online" fica nos Ajustes (27/10). Lembretes: véspera às 11h, 9h do dia e 30 min antes; só o terceiro leva o link [c 538b990d, 081c7ae3].
- **Presencial:** sempre com o dono, na agenda contato@ ("as reuniões presenciais são todas comigo"). A Bia pode oferecer; o aceite dispara um aviso para todos, e o dono marca à mão, porque a sala varia. Desde 29/10 a presencial vai para a agenda como a online. No copiloto a Bia **não** oferece sala presencial [c 653dd80c, 7e209d94, 46db1a27; CM §"A Bia copiloto"].
- **Contra o no-show:** o lembrete para quando o lead diz que não vem; reunião amanhã com lead calado há mais de 24 h vira urgência na véspera; o horário que o lead diz é conferido com o marcado [c 6dd19ab2].

### 4.9 Assinatura e pagamento
- O contrato sai pelo ZapSign e o link de pagamento logo depois. A etapa é "Aguardando assinatura/pagamento", com a cobrança aos 30, 120 e 1440 min úteis depois de gerar o documento [ops:4749; ops:47706-47724].
- "Venda realizada" = contrato assinado **e** primeiro pagamento confirmado. O cartão passa ao Jurídico e recebe o pedido das 5 estrelas (KPI 39) [ops:47949].
- A venda é lançada no dia da assinatura (regra do head, #52). A Nova Venda registra SDR, closer e faixa [c 889ee177, fae19169].
- No chat, o lead aguardando assinatura aparece com borda vermelha viva (#C8102E) e ✍️, mais forte que o da proposta [CM §"A ficha da inicial v2"].
- A ficha da inicial só é montada depois da Proposta apresentada [CM §"A ficha da inicial v2"].

### 4.10 Nutrição
- A coluna **Nutrição** é de trabalho, fica fora da cobrança de vácuo e da dispensa e não tem prazo no quadro. Entrar nela inscreve na nutrição de longo prazo; sair desinscreve [CM §"O inside sales"; §"E2" D5].
- Vão para lá: o caso forte sem renda, o lead que quer esperar o resultado (acompanhamento ativo, nunca uma retomada marcada para depois do resultado) e o desqualificado com potencial [ops:37103-37105].
- Retomada por motivo: questão financeira 45 dias, desistiu 90, fechou com outro 180, padrão 60 [ops:9947]. O cliente nunca é nutrido [c 00296743].

### 4.11 Metas e relatórios
- **KPIs** (3.3): meta de R$ 120 mil por mês, projeção × 22 dias úteis, cálculo de hora em hora das 8h às 18h [kpis.py:112-130].
- **Relatórios do comercial** (3.7): taxa de proposta, taxa de fechamento, origem por LP e anúncio, painel "Leads por dia", página Perdas com a lista e as conversas [CM §"Leads por dia"; §"A lista dos leads perdidos"].
- **CAC:** o investimento oficial é o gasto da Meta, lido uma vez por dia às 18h de Brasília. As despesas de Publicidade e o /investimento ficam de reserva. Vale a mesma conta no relatório, no /dashboard e no /kpis. O `spend` da Meta não tem os impostos da fatura [CM §"O CAC"].
- **Painel diário da gestão:**
  - MQL sem gente há mais de 15 min;
  - diagnóstico manual parado há mais de 1 dia;
  - etapa da SDR parada há mais de 2 dias úteis;
  - desqualificado sem motivo;
  - frases proibidas enviadas;
  - custo da Bia por lead [CM §"A equipe depois da Bia"].
- **Painel do gerente comercial:** cada gargalo vem com a régua e a fonte. Por exemplo, primeira resposta em até 5 min, pela HBR/2011 [ops:76570-76600].

### 4.12 Dia da Equipe
- É o painel consolidado das vendedoras ativas em `/dia-equipe`, alimentado pelo WhatsApp, com o dia de Brasília, metas individuais (`/admin/metas`) e média de 7 dias [dia_equipe.py; c 82246eab].
- Só entra quem é do comercial. Ficam fora Maíra, Igor, Casil e Bruno ("head não tem meta de atendimento"); a lista é editável em `dia_equipe_fora` [dia_equipe.py:17-34].
- No inside sales não mostra no-show nem reuniões [CM §"E3"].

### 4.13 O que a Bia nunca diz ou faz
- **Nunca promete resultado.** Barradas: "garantido", "praticamente", "na sua exata situação", "boas chances" e "altas chances" antes da conta (o "boas chances" só passa na frase da tese da actio nata), "levantamento em andamento". Nada de percentual de êxito [CM §"A Bia copiloto"; motor_diagnostico.py:1964-1975].
- **Nunca pergunta ao lead como é a prova** (total de pontos, número de questões, peso, mínima, corte, vagas, correção). "Ela faz uma pergunta que derruba nossa autoridade… jamais faça isso novamente." A regra é permanente e tem trava até no envio [CM §"A Bia nunca pergunta"].
- **Nunca diz preço no copiloto**, nem número na etapa de valores. Nunca manda proposta sozinha no copiloto [CM §"As respostas do dono no portão"].
- **Nunca manda esperar o resultado**, nem combina retomar depois dele [CM §"Os critérios"].
- **Nunca diz que a anulação "recalcula a nota de todos"**: a anulação pedida vale só para quem entra com a ação [c 980ad079].
- **Nunca promete devolução ou cancelamento** se o candidato for convocado [ops:37085-37088].
- **Nunca diz "SDR" ou "closer" ao lead**: diz "especialista" [c e7eacc73].
- **Nunca manda a frase do formulário sozinha.** Exemplo do dono: "temos várias passíveis de anulação, já vou te enviar. Mas antes de qualquer coisa…" [CM §"A frase do formulário"].
- **Nunca manda lista sem o concurso identificado.** Nunca pergunta o mesmo argumento duas vezes ("12 anos, 22 estados" vale uma vez por conversa). Nunca manda mais de 2 ou 3 balões seguidos sem resposta [CM §"O argumento vale uma vez"; c 7d166208].
- **No copiloto:** não oferece sala presencial, não escreve como pessoa da equipe e não escreve depois do diagnóstico fechado ou com gente na conversa. À pergunta "estou falando com IA?" responde com a frase honesta do sistema: "Sou a assistente virtual do escritório; uma pessoa da equipe acompanha o seu caso." [CM §"A Bia copiloto"].
- **Sempre empolga e mostra o valor do trabalho**, com `FRASE_VALOR_DO_TRABALHO` ("cada questão anulada pode te fazer subir até centenas de posições") e `FRASE_URGENCIA` (a liminar). Assina com o nome do atendente [CM §"mínima presumida"; §"Os cortes da Bia"].
- **Economia que cala a Bia é prejuízo.** Todo corte termina em frase pronta ou em chamado, nunca em silêncio [CM §"Os cortes da Bia"].

### 4.14 Concurso prescrito
O dono (20/10), sobre a edição com mais de 5 anos da homologação (medida pelo ano da edição): "deixar claro ao lead que a chance de sucesso é pequena… podemos pedir a teoria da ACTIO NATA… Nem todo juiz aceita, mas temos boas chances… se ele quiser contratar, sabendo disso, aceitamos."
- O aviso é do SISTEMA e sai uma vez, depois do veredito positivo (`MSG_PRESCRICAO`), com a pergunta "Você quer seguir com a gente por esse caminho, sabendo disso?" [ops:40753-40780].
- **Sim:** "Combinado! Então seguimos juntos pela tese da actio nata.", e o passo de sempre.
- **Não:** "Entendo, e respeito a sua decisão…", e a passagem à SDR **sem dispensa**.
- **Silêncio de 30 min:** a SDR assume.
- **Prescrição nunca dispensa.** A PMERJ 2014 tem o prazo restaurado pelo TAC e não recebe aviso nenhum [CM §"O concurso prescrito"].

---

## 5. O que foi testado e abandonado (ou guardado), e por quê

| O quê | Período | Por que saiu | Como volta |
|---|---|---|---|
| **Formulário nas LPs** antes do WhatsApp | 20/10 → 29/10 | "Retire todos os formulários de todas as LPs": em 9 dias ele segurou quase todo mundo (5 enviados, com milhares de visitas por dia) | `landing_pages.FORMULARIO_NAS_LPS = True` [CM §"O formulário da landing page"; §"O pixel"] |
| **Agenda automática da Bia** | até 28/09 | Uma lead que combinou 12h apareceu às 15h, com outro lead no meio-dia | `bia_agenda_automatica=sim` [CM §"A agenda da Bia está pausada"] |
| **Modo SDR** (a Bia conduz até a reunião, "a especialista") | 16/09 → 15/10 (casa); guardado em 27/10 | O dono pôs o copiloto v2 em vigor; 219 conversas presas no SDR foram soltas. "SDR não volta, mas fica disponível" | Pílula, `/bia/sdr` ou "🎯 Bia SDR" por contato [CM §"✦ Bia Copiloto"; §"varredura… etapa B"] |
| **Três pranchas** (Bia, SDR, Closer) | 17/08; 15/09 → 21/10 | Inside sales: a SDR e o closer saíram | Menu ☰ "Modo do pipeline", só dono e head [CM §"O inside sales"] |
| **Checklist de 9 etapas** | 02/09 → 20/10 | "Cansa o lead" | `bia_checklist_inside_sales=nao` [CM §"O checklist"] |
| Checklist de 4 etapas do inside sales | 20/10 → 21/10 | O dono pôs a Dor/Desejo | — |
| **Honorário por concurso** (`sp_honorario`) | até 20/10 | Agora é só por faixa, com 3 planos | A tabela ficou no banco, sem leitura [c 0ebc7f28] |
| Experimento "a Bia conduz a proposta" | 02/08 → 27/10 | Removido na varredura | — [CM §"varredura… etapa B"] |
| Modo fim de semana / funil completo | → 27/10 | Desligado; responde sempre "desligado" | — |
| "Toda dispensa é da equipe" e coleta sem veredito | 14/10 → 15/10 | O modelo do head: "Qualificar é fazer a conta e dar o veredito" | `bia_decide_diagnostico=nao` [CM §"A Bia decide"] |
| Lead da objetiva "Em diagnóstico" esperando a régua | 15/10 → 16/10 | "Lead nenhum pode ficar parado esperando" | `bia_minima_presumida=nao` |
| Silêncio de 30 min → SDR nas perguntas do diagnóstico | 14/10 → 20/10 | "A Bia continuava conversando com o lead até fechar o diagnóstico": agora ela cobra com dois lembretes | — [ops:62346] |
| Follow-up só de reunião (todo o resto à mão) | 10/10 → 20/10 | Sem SDR, o lead ficou sem cadência | Volta o toque de 4 h [c 4909b871] |
| Perguntar a nota máxima ou o tamanho da prova | → 21/10 | Derruba a autoridade | Não se revoga |
| Pop-up de tela cheia com bip, faixa vermelha | → 16–17/10 | "Estão atrapalhando o comercial" | — |
| "Já vi" calando tudo | 15/10 → 21/10 | Passou a valer só para aquele contato | — |
| Proposta da reserva enviada pela Bia (D1) | 27/08 → 17/10 (no copiloto) | "As propostas não são enviadas automaticamente no modo copiloto" | Só onde a Bia conduz sozinha |
| Desfazer do remanejo, portão em sombra, /pipeline-antigo | → 27/10 | Varredura dos Ajustes | — |
| "Dinheiro no funil" no painel do gerente | 12/08 (desfeito no dia) | "O painel do gerente é de atendimento" | — [c 032e4a4d] |
| Primeira dobra da LP do TJRJ no mock escuro | 22/10 | "O vídeo tá muito pequeno. E o padrão branco estava melhor." | — [CM §"As landing pages"] |
| 1ª versão da LP PC PR (grafite) | 29/10 | "horrorosa" | — |

---

## 6. Questões em aberto e próximos passos (citados nas fontes)

1. **A LP principal /diagnostico** só vai ao ar depois de confirmar sete pendências: o vídeo no YouTube, as frases dos clientes, os compromissos depois do contrato, o contrato antes do pagamento, o horário e duas respostas da FAQ. Ela ainda não está em APROVADAS [lp_principal.py:64-73].
2. **Google Ads:** nenhuma tag instalada. Recomendação de 20/10: conta nova no e-mail institucional, com perfil de pagamento "Organização" no CNPJ. A tag entra quando houver o AW- e o G- [CM §"O pixel"].
3. **Para o dono ratificar** (CM §"Os cortes da Bia"):
   - `bia_followup_mantidos` vazio;
   - a etapa "Novo" como a única do Haiku;
   - a folga depois das 8h;
   - o esforço do Assistente;
   - a exceção da objeção da liminar;
   - as etapas fora do teto sem avanço ("pronto pra call", "no-show", "negocia", "contrato", "venda", "cliente").
4. **A frase pronta do teto no modo SDR** (`bia_teto_frase_sdr`), se o dono quiser uma própria [CM §"Os cortes da Bia"].
5. **As travas de promessa de resultado, de "caso igual" e da assinatura** por regex foram estudadas mas NÃO aprovadas. Não implementar sem falar com o dono [CM §"Os cortes da Bia"].
6. **O MQL da Bia e o Novo lead da SDR são o mesmo canônico** (renomear um renomeia o outro). O painel diário cobra 2 dias úteis fixos, e não o `parado_dias` do head [CM §"O head comercial configura"]. O KPI 14 continua na régua antiga [CM §"O checklist"].
7. **O total que o lead diz por conta própria** ("fiz 52 de 100") decide a mínima presumida? A chave `bia_presumida_pelo_que_ele_disse` está desligada; a decisão ficou com o dono [CM §"A Bia nunca pergunta"]. E a pergunta do tipo de caderno, que o dono decide se libera.
8. **A PMSP 2025 tem duas provas** (FGV e Vunesp). Como separar: perguntar a banca ou a data? O card 60 da PMDF diz mínima 48 e trata 69/64 como classificação [CM §"As respostas do dono no portão"; §"A revisão da Bia decide"].
9. **As listas de questões no prompt do copiloto** ficam até o dono confirmar que todo certame tem atalho de lista [CM §"A Bia copiloto"].
10. **Prescrito, resposta "não":** a passagem à SDR sem dispensa foi escolha do implementador, a ratificar [CM §"O concurso prescrito"]. A `PONTE_GERAL` ("Vou te ajudar com isso.") também [CM §"A frase do formulário"]. Tirar a chave `bia_form_com_contexto` é pergunta em aberto [CM §"…em todo caminho da Bia"].
11. **O perfil Condutora/Assistente** e os textos do fim de semana nos manuais estão pendentes com o dono [CM §"varredura… etapa B"].
12. **LP do TJRJ, fora do topo:**
    - (a) a nav do celular a 360 px;
    - (b) o vídeo no iPhone;
    - (c) a frase do crédito das fotos (CC BY-SA);
    - o selo "Já atuamos no TJRJ 2026" aparece duas vezes;
    - o contraste do branco sobre o verde em todas as LPs, que pede um PR próprio com o aval do dono [CM §"As landing pages"].
13. **A data da homologação** não existe no sistema. Quando entrar no Radar, a prescrição passa a contar por ela [CM §"O concurso prescrito"].
14. **Materiais do head que não estão no repositório:** o texto original do "Fluxo de Qualificação da Bia", o dossiê inteiro (12 pontos), o relatório do inside sales (fora o item 5 e as 11 etapas), o item C da SPEC, o template do daily brief comercial e os textos dos atalhos /honorariosfaixa1-3 (estão no banco). A sessão nova deve pedi-los ao dono ou ao Bruno se precisar do texto literal.
15. **O "documento de configuração da Bia"** (02/09) está citado sem autor [c 90b78e5c]. A identidade do "auditor" de 06/10 não está confirmada.

---

## 7. Glossário

- **Bia:** a assistente de IA do WhatsApp comercial. Recebe, manda o formulário, diagnostica e qualifica ou dispensa.
- **Copiloto (v2):** o modo em vigor desde 15/10. A Bia só diagnostica e qualifica; a venda é da equipe; sem preço, sem proposta automática e calada com gente na conversa. O botão "✦ Bia Copiloto" devolve a conversa nesse modo.
- **Modo SDR:** o modo antigo (16/09–15/10) em que a Bia conduzia como "a especialista" até a reunião marcada. Está guardado e desligado; liga por contato com "🎯 Bia SDR".
- **Condutora / Assistente:** os dois perfis de prompt da Bia. A Condutora segue conduzindo depois do diagnóstico; a Assistente para no diagnóstico e só responde.
- **Contenção:** o modo fora do horário (18h–9h) de 02/09: acolhe e segura o lead sem valor nem reunião.
- **Portão:** a regra de que o lead só passa do diagnóstico com os critérios cumpridos; a Bia "é o portão".
- **Diagnóstico / veredito:** a conta (nota + erradas da lista × peso, contra a mínima) e o resultado: viável, reserva, inviável, DEPENDE (a SDR decide) ou sem dados.
- **Mínima (do edital):** a nota mínima de aprovação, que decide a dispensa. **Corte das vagas:** só gradua (vagas imediatas, reserva ou corte a publicar).
- **Mínima presumida:** 50% da nota máxima quando não há régua. Vale também para dispensar, mas no inside sales vira dispensa sugerida.
- **Régua:** os números do certame que a conta usa (mínima, questões, peso, anuláveis, linha das vagas), no card do Radar ou em `_CORTES`.
- **Radar:** o quadro de concursos com as fichas e as réguas dos certames.
- **Lista / atalho de lista:** as questões passíveis de anulação do certame, enviadas por atalho (ex.: `/pmes2026`).
- **Tese fraca:** questão com fundamento mais frágil; soma na conta desde 16/10.
- **MQL:** o lead qualificado pela Bia. No inside sales é a entrada em "Qualificado" gravada por ela. **SQL:** o "Pronto pra call" das três pranchas.
- **SDR:** quem recebe o lead da Bia e atende (Isabella, no rodízio). **Closer:** quem fechava na reunião (Guilherme, até 20/10). Hoje o fechamento é de quem atende e do dono.
- **Head comercial:** Bruno, a gestão comercial: configura etapas, socorre o lead parado, vê os relatórios, troca o modo do pipeline.
- **Inside sales:** a venda pelo chat ou por ligação, sem reunião obrigatória, num pipeline só com 11 etapas.
- **Passagem / virada (de mão):** o momento em que a Bia entrega o lead à SDR, pela porta única, com aviso e atribuição.
- **Rodízio:** a distribuição automática dos leads entre as SDRs ativas (on-line primeiro, mas nunca como filtro).
- **Dono do lead:** quem cuida da conversa; o primeiro atendente que escreve depois da Bia passa a ser o dono definitivo.
- **Dispensa / dispensa sugerida:** a desqualificação pela Bia ("Sem caso") / a desqualificação que ela propõe e a equipe decide.
- **Diagnóstico manual:** quando a Bia não fecha e a SDR faz a conta pelos documentos.
- **Reserva:** quem fica entre a mínima e a linha das vagas (cadastro de reserva).
- **Caso forte parado por renda:** tem caso e não tem condição agora; vai para a nutrição, nunca é "sem caso".
- **Nutrição:** o acompanhamento de longo prazo (coluna e régua de mensagens); fora da cobrança de vácuo. **Retomada:** o contato futuro programado por motivo.
- **Régua de cadência / follow-up:** a sequência de toques quando a bola está com o lead. Hoje só o toque de 4 h e os lembretes de reunião saem sozinhos.
- **Vácuo:** nós falamos por último e o lead não respondeu.
- **Checklist (5 etapas):** Diagnóstico → Autoridade → Dor/Desejo → Prova Social → Valores.
- **Menu dos 3 planos:** Básico (R$ 1.500 ou 12x R$ 149), Blindado (R$ 3.000 ou 12x R$ 299) e Carreira (R$ 5.000 ou 12x R$ 499).
- **Investimento mínimo:** R$ 1.500 à vista ou 12x de R$ 149, perguntado como critério de capacidade financeira.
- **Faixas de honorário:** 1 (polícia e militares), 2 (tribunais e administrativas), 3 (carreiras jurídicas).
- **Virada emocional:** dois passos para o lead que quer esperar o resultado (a consequência e o arrependimento).
- **Frase de passagem:** o que o lead ouve quando o caso vai à equipe, sem veredito.
- **Chamado / "assumir já":** o aviso pessoal (cartão no canto) que chama quem cuida do lead.
- **LP / VSL:** landing page de concurso / o vídeo de vendas do dono ("A palavra da banca não é a última").
- **#LP-<SIGLA> / #WA-<SIGLA>:** as marcas de origem do lead (landing page / anúncio direto para o WhatsApp).
- **CAC, CPL, CPQ, ROAS:** custo por venda, por lead, por qualificado e retorno sobre o anúncio, todos pelo gasto da Meta.
- **Taxa de proposta / taxa de fechamento:** propostas ÷ qualificados / vendas de quem teve proposta ÷ propostas.
- **Actio nata:** a tese de que o prazo conta de quando o candidato soube do direito; é o caminho do concurso prescrito.
- **GRAM:** outra linha de produto do escritório (contracheque e desconto), com manual e checklist próprios; não se mistura com concurso.
- **Pessoal:** o departamento privado do dono; nunca aparece no pipeline nem nos relatórios.
