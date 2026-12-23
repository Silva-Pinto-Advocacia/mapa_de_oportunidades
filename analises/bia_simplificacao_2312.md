# Como simplificar o código da Bia sem perder qualidade (23/12/2026)

Estudo, sem nenhuma alteração. Base: o código atual, o registro da semana de 21 a 23/12 e três leituras por área.

## Conclusão
O código não tem regra ruim demais: tem a mesma pergunta respondida em lugares diferentes, com respostas diferentes.
Não recomendo reescrever. Recomendo cinco peças únicas, uma de cada vez, com os caminhos atuais virando só "gatilhos" delas.

## O tamanho do espalhamento
- Responder uma mensagem pode passar por 1.981 funções, em até 11 níveis.
- No caminho da resposta, 81 funções tratam do concurso, 79 da nota, 39 da fase e 33 das questões erradas.
- 136 informações na ficha do lead; o formulário é lido por 102 funções e gravado por 17.
- 164 chaves de liga e desliga; 76 funções mandam texto ao lead por conta própria.

## Defeitos que o espalhamento causa (conferidos no código)
1. **O motor diz "sem caso" e a IA lê "favorável".** O motor grava `sem_caso`; o texto que orienta a IA só reconhece o nome antigo `inviavel` (`_base_da_conta_bruta`). A IA recebe "A análise preliminar fecha".
2. **O 3º lembrete não sai.** Na semana saíram 134 do 1º, 24 do 2º e nenhum do 3º: 25 foram barrados pelo limite de 3 mensagens seguidas. No 2º, em 15 casos foi só o PDF, sem o texto.
3. **"Desisti" não encerra os lembretes.** A marca é gravada com o número da mensagem e comparada com a hora: nunca vale (linhas 28459, 28469, 28492).
4. **Nota de uma matéria vira nota da prova.** "Acertei 15 de português" é lido como nota 15 (`_nota_por_regra`); outra função descarta.
5. **O ano errado.** "Fiz a prova da PMERJ 2024, estudo desde 2014" deixa o lead sem edição; outra função lê 2024 certo.
6. **A fase muda conforme a função.** "Tirei 70 na objetiva e fui eliminado na redação": uma diz objetiva, outra diz discursiva.
7. **Qualificado em lugares diferentes.** A mesma conta positiva às vezes muda a etapa do CRM, às vezes só a ficha.
8. **Lista marcada como enviada sem ter ido.** Sete caminhos mandam a lista e marcam em momentos diferentes; a conta fica esperando as erradas de uma lista que o lead não recebeu.

Os itens 7 e 8 vêm da leitura do código; não medi quantas vezes aconteceram.

## As cinco peças
| Peça | Substitui | Resolve |
|---|---|---|
| 1. **Ficha única do caso** (concurso, ano, cargo, fase, nota, erradas, com origem e certeza) | cerca de 30 leitores | 4, 5, 6 |
| 2. **Motor único** (reunir, contar, conferir, gravar, comunicar) | 7 entradas da conta e 5 formas de marcar qualificado | 1, 7 |
| 3. **Liberação única de envio** por tipo de mensagem (pausa, gente, fase, horário, limite) | travas repetidas em cada rotina | 2, 3 |
| 4. **Entrega única da lista** | 7 caminhos | 8 |
| 5. **Próximo passo único** ("o que falta e quem deve agir") | 4 relógios de cobrança | cobrança repetida ou no caso errado |

Já existe base para quase todas: `ficha_do_caso`, `motor_diagnostico`, `_pode_enviar`, `proximo_passo`. É ampliar, não criar do zero.

## Ordem
1. **Correções pontuais** (itens 1 a 4): pequenas, sem esperar a simplificação.
2. **Peças 1 e 2 junto com a etapa 1 da Bia:** a conta sair do formulário já exige um motor único. Fazer separado seria criar mais um caminho.
3. **Peças 3, 4 e 5 junto com a etapa 2.**
4. **Limpeza:** cerca de 20 blocos sem uso, depois de conferir os testes; por fim, separar a Bia em arquivo próprio e reduzir chaves.

Método: a peça nova roda ao lado da antiga, comparando as respostas nas conversas da semana. Só troca quando empata ou melhora. Cada troca apaga o caminho velho; senão a simplificação vira mais uma camada.

## O que não mexer
O estudo listou 24 travas que parecem repetidas e têm motivo registrado, como: a frase do botão do anúncio não conta como palavra do lead; etiqueta posta por pessoa não é trocada; a régua do soldado não vale para oficial; o "é isso mesmo?" antes do sem caso.

## Anexo técnico — repetições e caminhos no código da Bia (23/12/2026)

Leitura do código (commit 2cb5b2cd), só leitura. Linhas de `app/routes/sentinela_ops.py`. Itens de remoção: conferir os testes antes de apagar.

### Mensagens automáticas

### A mesma decisão em lugares diferentes

**Quantas mensagens nossas seguidas cabem sem o lead responder?** (risco alto)

- Funções: `_enviar_wa` (18348): Conta as saídas no banco e barra com MAX_SEGUIDAS=3 (18215), só para quem='bia' sem empilha_ok.; `_atender_um` (38104): No laço da IA usa outro teto: MAX_BALOES_SEGUIDOS=2, contado pelo histórico (trecho 40165-40181).; `_lembrete_do_diagnostico` (104334): Faz a própria conta (MAX_SEGUIDAS + feitos, 104442) e passa empilha_ok=True.; `_lembrete_form_um` (35426): Passa empilha_ok=True; o limite é só o próprio (número de toques em 24 h).; `_enviar_decisao` (18783): Manda o arquivo por _enviar_midia_id_wa, que não olha teto nenhum.; `_passada_followup` (35807): Os 3 toques não passam empilha_ok; barrado (36500), a etapa é consumida sem mensagem.
- Onde divergem: Divergem, e quebram os 3 toques que o dono pediu em 17-18/12. Com o padrão de 3: a Bia responde (1), sai o toque 1 (2), no toque 2 sai o PDF da decisão (3) e o texto 'Olha só essa vitória...' (36420) é barrado, porque já há 3. O lead recebe o PDF sem a frase. O toque 3 (Google e Instagram) também é barrado e a etapa é marcada como feita. Com cartão ou lista na resposta, barra antes ainda. No toque barrado o arquivamento da etapa de 4 h também não roda. Só não acontece se SENTINELA_MAX_SEGUIDAS estiver maior no servidor (não dá para ver no código).
- Unificar: Um teto por tipo de mensagem, no ponto único de liberação: resposta da IA conta balões do turno; lembrete espaçado (30 min ou mais) conta toques, não balões. Correção imediata: mandar o toque 2 como UMA mensagem, com o texto na legenda do PDF (_texto_como_legenda, 18278, já faz isso na resposta da IA), e dar aos 3 toques a mesma folga do lembrete do diagnóstico (MAX_SEGUIDAS + toques já feitos). Preservar: o bloqueio de 3 a 6 mensagens de uma vez (motivo em 18207-18214) e o teto de 3 toques por âncora.

**A Bia pode falar com este lead agora (gente na conversa, pausa, cliente, janela)?** (risco alto)

- Funções: `_bia_motivo` (24552): Régua geral: opt-out, cliente, Jurídico, Pessoal, importado, pausa, virada, gente, 24 h. Tem exceções (espera de gente, novidade).; `_bia_pode_falar_no_diagnostico` (105817): Régua do diagnóstico: gente, pausa e, no copiloto, cala se funil_feito ou motor_passou. Não conhece as exceções da geral.; `_regua_chegou_pode_falar` (117521): Repete pausa, gente e 24 h, e depois chama as duas acima.; `_lembrete_form_um` (35426): Chama _bia_motivo e refaz optout, Pessoal, Jurídico, arquivado e gente recente.; `_passada_followup` (35807): Refaz Pessoal, Jurídico e optout antes de _bia_motivo, e abre exceção com _fu_segue_sem_gente.; `_erradas_pendentes_vencidas` (113597): Usa só a régua do diagnóstico; não chama _bia_motivo.; `_reativa_um` (84753): Tem régua própria: etapa, setor, optout, pausa, gente em 24 h, reunião.
- Onde divergem: Sim. Exemplo 1 (diagnóstico que não fecha sozinho): o pedido 'quais você errou' só vale para quem tem funil_feito='qualificado' ou 'reserva' (_faltam_as_erradas, 113525). No copiloto, _bia_pode_falar_no_diagnostico devolve Falso justamente quando funil_feito existe. Resultado: em horário comercial esse pedido nunca sai, a pendência fecha como 'com a pessoa' (113634) e não volta. Só sai fora do horário. Exemplo 2: lead já atendido por gente que responde a uma novidade da nutrição: _bia_motivo libera (_novidade_da_bia), mas a régua do diagnóstico vê o toque humano antigo e recusa. A Bia conversa, mas não manda lista nem diagnóstico.
- Unificar: Uma função só, por exemplo liberar_envio(numero, tipo, linha, hist), que devolve 'enviar', 'esperar', 'encerrar' ou 'chamar gente', com o motivo. O miolo é _bia_motivo; cada tipo só declara o que muda: resposta da IA, passo do diagnóstico, lembrete do formulário, toque, modelo fora da janela, reunião, aviso da madrugada. Preservar: calar depois do diagnóstico no copiloto, com exceção declarada para o pedido das erradas; a exceção da novidade; e a regra de que a leitura que falha não libera.

**Esta conversa acabou, não é de lead, ou quem deve agora é o escritório?** (risco medio)

- Funções: `_conversa_fora_de_contexto` (25771): Não quer, vendedor, não fez prova, encerrada, engano.; `_fu_segura_fora_de_contexto` (25657): Pergunta dele sem resposta, equipe prometida que não veio, não candidato.; `_proximo_passo_segura` (27268): Já chama as duas acima por dentro (27138 e 27149) e acrescenta preço, documento, motivo de saída.; `_fu_bola_do_escritorio` (34688): Diagnóstico passado à equipe ou lead atribuído depois da última fala dele.; `_nao_e_lead` (0): Conferido à parte no lembrete do formulário (35501), na trava do formulário (93384) e dentro de _fu_segura_fora_de_contexto.
- Onde divergem: Quem confere varia por rotina. Cadência (36225-36301): as quatro, em sequência, com ações diferentes. Lembrete do formulário: três das quatro. Lembrete do diagnóstico: contexto e próximo passo, sem a bola do escritório. FALTAM em: pedido das erradas (113597), régua que chegou (117604), porta do follow-up agendado (63184) e toques por modelo e de 48 h do anúncio (28066 e 27998), que só olham a bola e a reunião. Exemplo: lead escreveu 'não quero mais, obrigado'; dias depois a régua chega ao Radar. A cadência calaria; _regua_chegou_um não confere contexto e, com as demais travas livres, pode mandar a lista.
- Unificar: _proximo_passo como a única fonte de 'quem deve'. Incluir nele a bola do escritório e usá-lo dentro do ponto único, para toda mensagem não pedida. Preservar: as três ações de hoje (só esperar; encerrar a âncora; chamar gente) e a exceção _lembrete_form_fecha_o_buraco (35369), em que o cartão pendente não é dívida nossa.

**A cadência deste lead já foi encerrada?** (risco alto)

- Funções: `_passada_followup` (35807): Compara a âncora gravada com o HORÁRIO da última fala dele (36123); diferente, recomeça da etapa 0.; `_atalho_de_botao` (28197): Em 'Desisti', 'Agora não' e 'Não, obrigado' grava etapa -1 com o ID da mensagem (28247, 28257, 28280).; `_fu_marcar` (28387): Grava o que receber, sem conferir se é horário ou ID.; `_fu_toque_template` (28066): Lê a mesma âncora, também como horário.
- Onde divergem: Sempre divergem: _ultima_do_lead_id (20857) devolve MAX(m.id), algo como 48213, e a cadência compara com 1798000000. A marca nunca vale. Exemplo: o lead escreve 'Desisti' (texto digitado também cai aqui, 28206), a Bia responde 'Encerro por aqui' e, 30 min depois, a cadência está na etapa 0 e pode mandar 'Ficou alguma dúvida...'. Testei _ctxc.fora_de_contexto com as três frases: devolveu vazio nas três, então essa trava não segura. Outra trava pode segurar em alguns casos (motivo de saída, atribuição). São os únicos 3 usos de _fu_marcar que não passam int(ancora).
- Unificar: Uma função encerrar_cadencia(numero, motivo) que calcula a âncora ela mesma, por _ultima_do_lead_epoch. Trocar os 3 usos errados. Preservar: se ele voltar a escrever depois, a cadência recomeça (âncora nova).

**A mensagem saiu de verdade, e a lista já foi enviada?** (risco alto)

- Funções: `_form_trava_pergunta` (93361): Dentro do envio, pode engolir a fala ou TROCAR por outro texto. A troca não é avisada a quem chamou.; `_mandar_lista_pelo_atalho` (102742): Ignora o retorno do envio e grava funil_lista_enviada.; `_lista_primeiro_no_laco` (33285): Trata 'engolido', mas não a troca; grava a marca.; `_lista_a_pedido` (31864): Grava a marca ANTES do envio (31890).; `_lista_depois_saiu` (33257): Certo: só grava se o texto da lista está nos balões que saíram.; `_lista_ja_saiu` (27481): Procura a lista no histórico das últimas 24 h.; `_passada_followup` (35807): Conta 'enviou' e grava a lista do toque sem olhar o retorno.
- Onde divergem: Sim. Exemplo: com o cartão pendente, o lead escreve 'o formulário não abriu, me manda a lista'. _lista_primeiro_no_laco monta a lista; a trava reconhece o cartão que falhou e, na primeira vez, troca tudo por 'Sem problema, vamos por aqui mesmo' (93469). O retorno diz ok, e a ficha grava a lista como enviada. Daí em diante a conferência espera as erradas de uma lista que ele nunca recebeu. Em _lista_a_pedido, se gente entra enquanto a IA escreve, a marca também fica sem a lista ter saído.
- Unificar: _enviar_wa devolver sempre 'saiu', 'engolida' ou 'trocada' e o texto final; e um único registrar_lista_enviada(numero, atalho, texto_que_saiu) com a regra de _lista_depois_saiu. O valor é o mesmo hoje gravado em 11 pontos do arquivo. Preservar: a marca da lista marcada na página (funil_lista_pela_lp) e a devolução da lista dada como saída antes do formulário (_lista_primeiro_conta_como_saida).

**É hora de silêncio para mensagem não pedida?** (risco medio)

- Funções: `_fu_hora_silenciosa` (34653): 21h às 8h, configurável por SENTINELA_FU_SILENCIO. Cadência, lembrete do diagnóstico, régua, modelos.; `_lf_mudo` (34986): 21h às 8h fixo no código (LEMBRETE_FORM_MUDO). Só o lembrete do formulário.; `_madrugada_agora` (52013): 0h às 6h. Feita para o aviso da madrugada; usada também no pedido das erradas e na pergunta da fase.; `_reativa_hora` (84579): Dias úteis, 9h às 18h.; `_fu6_hora_de_enviar` (83800): Segunda a sexta, 10h, fora dos feriados.
- Onde divergem: Sim. O pedido das erradas (113629) é cobrança a lead calado, mas usa a janela de 0h às 6h: pode sair às 23h ou às 6h30, quando todos os outros lembretes estão mudos. E, como no copiloto ele nunca sai (ver a segunda repetição), é justamente fora do horário que ele tem chance de sair. Mudar SENTINELA_FU_SILENCIO não muda o lembrete do formulário. Quem espera a resposta das 8h (_noite_estado) é respeitado pela cadência, pelo lembrete do formulário e pelo do diagnóstico, mas não pelo pedido das erradas nem pela régua que chegou.
- Unificar: Uma função hora_permitida(tipo) com uma tabela: não pedida 21h-8h; modelo em massa só em horário útil; resposta ao lead, sempre, com o aviso da madrugada. O 'espera a retomada das 8h' entra junto. Preservar: _madrugada_agora como regra da RESPOSTA, e não de cobrança.

**Ainda cabe mensagem automática hoje (por pessoa e no total)?** (risco medio)

- Funções: `_cota_automatica` (62303): Máximo de 3 por pessoa e 200 no dia; gasta a vaga ANTES do envio.; `_lembrete_form_cota` (35260): Só olha o total do dia; a vaga é gasta depois, em _lembrete_form_contar (35279).; `_passada_reuniao` (71924): O lembrete de reunião disputa as mesmas 3 vagas; sem vaga, é marcado como feito (72102-72105).; `_fu_toque_template` (28066): Os modelos dos dias 2, 5 e 8 não contam em cota nenhuma.; `_erradas_pendentes_vencidas` (113597): Envia sem consultar nem contar.; `_fu6_outra_automatica_hoje` (84172): Lê a mesma tabela com outra régua: qualquer 1 no dia segura.
- Onde divergem: Sim, e o prejudicado é a reunião. Exemplo: toque 1 às 9h (1 vaga) e toque 2 às 12h30 (2 vagas: decisão e texto). A pessoa usou as 3. A reunião é marcada para as 18h do mesmo dia: o lembrete de 30 minutos antes é freado e dado como feito, sem nova tentativa. O mesmo vale para todos se o total do dia chegar a 200. A tentativa que falha ou é barrada pelo empilhamento também gasta a vaga, erro que o lembrete do formulário já corrigiu (motivo escrito em 34926-34929).
- Unificar: Uma cota com duas operações, 'cabe?' e 'contar depois que saiu', e prioridade por tipo: reunião com vaga reservada, lembretes do caso, e por fim toques. Preservar: o teto por pessoa contra bloqueio da Meta (62214-62236) e a decisão do dono de deixar a reativação fora do teto.

**Por que o follow-up não saiu para este lead?** (risco baixo)

- Funções: `_passada_followup` (35807): A verdade: cerca de 25 pontos de saída, em ordem.; `followup_diagnostico` (48584): Rota da gestão que reescreve a lista de travas à mão e diz 'espelha a ordem'.; `_bia_registro` (24674): Mostra o registro real da conversa (sp_bia_log).
- Onde divergem: Sim. A rota não confere: lembretes do formulário cuidando do lead, silêncio noturno, bola do escritório, fora de contexto, próximo passo, reunião marcada, follow-up só de reunião, cota, empilhamento e piloto. Exemplo: lead com diagnóstico passado à equipe, parado há 40 min: a rota diz 'nada segura, próximo: agora'; a passada encerra a âncora em 36229. A equipe espera uma mensagem que nunca virá.
- Unificar: A rota chamar o mesmo ponto único de liberação em modo de consulta (sem gravar nada) e mostrar o motivo devolvido. Preservar: o filtro do Pessoal da rota.

### O mesmo resultado por caminhos diferentes

**Mandar a lista de questões ao lead**

- _lista_primeiro_no_laco (33285): antes do formulário, ou quando ele pede
- _com_a_lista_depois + _lista_depois_saiu (33236/33257): colada no fim da resposta da IA
- _com_a_lista_prometida (27823): a IA prometeu a lista na fala
- _lista_a_pedido (31864): troca a resposta da IA pela lista
- _mandar_lista_pelo_atalho (102742): funil do diagnóstico, 8 chamadas (91514, 104814, 107679, 108192, 108229, 108338, 113261, 114530) e a régua que chegou (117761)
- _passada_followup (36425-36429): a lista dentro do toque de 4 h
- a própria IA escrevendo a lista do manual, conferida por _lista_da_ia_pela_do_atalho (27555)
- Problema: Cada caminho confere travas diferentes e grava funil_lista_enviada em momento diferente (antes, depois ou sem saber se saiu). A marca errada faz a conta esperar as erradas de uma lista que não chegou, e o diagnóstico para.
- Proposta: Uma função entregar_lista(numero, motivo, junto_de=texto): escolhe o atalho, confere se já saiu, passa pelo ponto único, envia (sozinha ou junto) e só marca com a lista de fato no texto que saiu. Os caminhos atuais viram só gatilhos.

**Cobrar a nota ou as erradas de quem parou no diagnóstico**

- _lembrete_do_diagnostico (104334): pergunta do funil aberta, 28 min e depois 2 h, até 2 vezes
- _passada_followup (35807): toque de 4 h pela pendência (_fu_no_contexto, 25483)
- _erradas_pendentes_vencidas (113597): qualificado sem as erradas, uma vez
- _regua_chegou_um (117604): a régua chegou e falta a lista ou a resposta
- _com_o_pedido_do_que_falta_da_lista (32574): no fim da resposta da IA
- Problema: Quatro relógios independentes para o mesmo pedido, com travas, horário e cota diferentes. O das erradas não sai no copiloto. O próximo passo (_pp_falta, no trecho 27075-27110) já calcula a mesma pendência, mas aqui só serve para segurar.
- Proposta: Uma cobrança só, guiada por _proximo_passo: ele diz o que falta, um relógio diz quando, o ponto único diz se pode. Manter os textos aprovados, o limite de 2 lembretes e a passagem à equipe quando ele não responde.

**Cobrar o formulário não preenchido**

- _passada_lembrete_form / _lembrete_form_um (35288/35426): a régua própria, por tempo
- _passada_followup (36072-36114 e 36158-36170): espera, consome etapas ou cobra em 10 min se a régua não assumir
- _form_trava_pergunta (93361): troca a fala da Bia por LEMBRETES_FORM (só com o formulário pela conversa desligado) ou engole
- _com_lembrete_do_form (92378): cola o lembrete no fim da resposta
- FU_POR_ETAPA['pre_form'] (24755): textos antigos da cadência, que _estagio_followup só devolve com bia_form_conversa desligada
- Problema: A régua de 16/11 virou a oficial, mas a antiga segue inteira atrás de chaves. A passagem de uma para a outra exige que a cadência leia os motivos de fim do lembrete.
- Proposta: Ficar só com _lembrete_form_um como cobrança e, ao esgotar, com UMA saída (arquivar ou manter). Retirar da cadência os ramos do formulário depois de confirmar bia_lembrete_form e bia_form_conversa ligadas em produção.

**Retomar por modelo quem está com a janela de 24 h fechada**

- _reativa_um (84753): modelos retomada_caso_*, a cada 5 min; termina em 28/12/2026
- _fu6_um (84269): a mesma família retomada_caso_*, 3 toques; desligada desde 26/11
- _fu_toque_template (28066): followup_dia2/5/desistiu; só com cadencia_completa (desligada por padrão)
- _fu_anuncio_48h (27998): toque de 48 h na janela grátis do anúncio
- _passada_followup_agendado e _passada_agendados com _bater_na_porta (63184/63266/62361): follow-up ou mensagem agendada com a janela fechada
- _passada_post_avisos / _post_aviso_um (80996/80929): novidade para a nutrição
- Problema: Seis filas, cada uma com sua conferência de etapa, reunião, gente e cota. Três delas falam da mesma retomada do caso. Quando a reativação acabar em 28/12, com o fu6 desligado, não sobra retomada automática por modelo do caso, a não ser a da janela do anúncio e a nutrição.
- Proposta: O dono escolher UMA sequência de retomada do caso (sugestão: a regra do fu6, com o alcance da reativação) e manter à parte só a nutrição e o que uma pessoa agendou. Conferência no ponto único, tipo 'modelo fora da janela'.

**Mandar uma decisão do banco com um texto**

- _atender_um (40150-40210) com _texto_como_legenda (18278): PDF e fala numa mensagem só
- _passada_followup (36405-36420) com _enviar_decisao (18783): PDF numa mensagem, texto em outra
- decisao_enviar (124124): a equipe, pela tela
- Problema: O toque 2 usa o jeito antigo: gasta 2 vagas da cota, é cobrado duas vezes pela Meta (motivo escrito em 18268) e faz o texto bater na trava de 3 seguidas.
- Proposta: O toque 2 usar o mesmo _texto_como_legenda da resposta da IA. Se o anexo não se preparar, sai só o texto de antes, como hoje em _sem_a_decisao. Some também a segunda vaga da cota.

**Mandar o cartão do formulário**

- _form_apos_convite (93746): depois de cada fala da Bia, com todas as conferências
- _ritmo_solta_cartoes (32944): o cartão adiado; passa por _form_apos_convite
- _form_reenviar_a_pedido (93222): ele pediu de novo, ou a Bia prometeu
- _form_trava_pergunta (93422-93445): ele perdeu o cartão; chama o envio direto
- flow_qualif_enviar (93975): botão da equipe
- Problema: A regra 'reenvia uma vez a cada 24 h, só com janela aberta, a candidato, sem gente por perto' está escrita duas vezes (93222 e 93425), e o segundo lugar está dentro do envio de texto: mandar uma fala pode disparar um cartão. Contexto encerrado (_conversa_fora_de_contexto) só é conferido em _form_apos_convite.
- Proposta: _form_trava_pergunta só decidir (deixa passar, engole ou pede reenvio) e chamar _form_reenviar_a_pedido, sem a cópia da regra. A conferência de contexto vai para o ponto único, tipo 'cartão'.

### Pode sair

- _reativa_sobra_no_dia, com REATIVA_TETO_DIA (84564) e REATIVA_RESERVA (84565), que só ela usa (linha 84630). É o teto próprio da reativação, que o dono mandou tirar em 14/12 ('sem teto', 84855). Ninguém chama. Não apagar _reativa_dia_lido nem _reativa_dia_somar, que seguem em uso. Prova: Busca do nome em todo o app (Python e HTML, inclusive textos): só a definição. As duas constantes aparecem só em comentário, na definição e dentro dela.
- _fu6_dia_falhou (linha 84234). Embrulha _fu6_falha_do_dia em verdadeiro ou falso; _fu6_um usa _fu6_falha_do_modelo direto. Prova: Uma única ocorrência em todo o app, a própria definição.
- _tpl_post_aprovado (linha 79931). O envio do post escolhe o modelo por _nutri_modelo_do_envio (80963). Esta conferência não é mais consultada. Prova: Uma única ocorrência em todo o app, a própria definição.
- _passada_proc_antigos (só a função; conferir antes as constantes _PROC_ANTIGOS*) (linha 77447). Era uma passada única por versão. O laço chama _passada_antigos, _passada_desfaz_mapa e _passada_proc_v2 (40846-40859), não esta. Prova: Uma única ocorrência em todo o app. Não está entre as chamadas de _loop_auto que conferi.
- _reparo_isa_para_alan (101098), os ajudantes _reparo_isa_alan_candidatos (101051), _isa_escreveu_depois (101066), _reparo_isa_alan_quem_falou (101080), as constantes REPARO_ISA_ALAN* e a chamada no laço (40593) (linha 101098). Só age em 18 e 19/12/2026 (REPARO_ISA_ALAN_DATAS, 101036). Fora dessas datas grava a marca e não faz nada. Prova: Os ajudantes só são chamados por ela. Manter _transferir_um_lead (121448), que também serve à rota de transferir carteira.
- _passada_reabre_cadencias_seguradas e a chamada em 41007 (linha 34727). Reparo único de 16/09, com carimbo. Deixar é que é arriscado: se o carimbo sumir, reabre toda cadência segurada desde 16/09, inclusive as seguradas de propósito. Antes de apagar, confirmar fu_reabre_seguradas_1609 gravada em sp_config. Prova: Só a definição e uma chamada no laço. O comando de atualização não olha o motivo da segurada.
- _reenvio_131042 (84983), _reenvio_131042_falhas (84963), _reenvio_ja_entregue (84973) e o trecho do laço (40535-40538) (linha 84983). Reenvio único das mensagens recusadas por pagamento em 14/12. Texto livre já passou da janela de 24 h. Antes, confirmar a marca REENVIO_131042_MARCA gravada; sem ela, o reinício ainda reenviaria modelos. Prova: Os dois ajudantes só são chamados por ela, e ela só pelo laço (40536).
- A passada de reativação de 14/12 depois de 28/12/2026: _passada_reativacao, _reativa_um, _reativa_candidatos, _reativa_hora, _reativa_modelo, _reativa_marcar, _reativa_etapa_fora (linha 84886). REATIVA_PRAZO (84546) encerra tudo em 28/12, mesmo com bia_reativa_continua ligada (84897). NÃO apagar hoje: ainda está no prazo. Antes, o dono decide se quer uma retomada contínua no lugar. Prova: Essas funções só se chamam entre si e pelo laço. Precisam ficar: _reativa_nao_lead_virou_lead (usada em 25800), _reativa_fora_pela_conversa (usada em 37534), REATIVA_MARCA (lida em 102243) e REATIVA_QUEM (101004).
- O piloto de 4 vagas da cadência: FU_TESTE, FU_TESTE_MAX, _fu_teste_lista e o ramo do piloto em _fu_liberado_para (linha 34529). Só vale quando fu_auto não é 'sim'. Nesse caso é pior que desligado: ocupadas as 4 vagas, ninguém novo recebe follow-up e nada avisa (o próprio código conta isso em 61163-61172). Confirmar fu_auto='sim' antes; depois, a cadência fica só ligada ou desligada. Prova: _fu_liberado_para é usada em 28048, 28143 e 36378. _fu_teste_lista ainda alimenta 48684 e 61221, que mudam junto, assim como a rota de regime (61160).
- O ramo dos modelos dos dias 2, 5 e 8 em _fu_toque_template (de 28086 em diante) e FU_TEMPLATES[1:] (linha 28066). Só roda com cadencia_completa ligada; nasce desligada pela trava B contra spam (62223). São modelos de marketing. Confirmar a chave no servidor antes. Manter a chamada a _fu_anuncio_48h e o molde fu_dia2, que ela usa. Prova: Chamada única em 36121. _fu_anuncio_48h lê TPL_FOLLOWUP['fu_dia2'] (28024) e FU_TEMPLATES[0] (28020). As telas em 64413-64508 também leem TPL_FOLLOWUP.

### Não mexer

- _pode_enviar (1501) devolve sempre Verdadeiro e parece inútil. O comentário explica: fica de propósito como o lugar único para voltar a restringir envio (teste novo, número em quarentena). É candidata natural a virar o ponto único.
- A pausa conferida no laço (40380) e de novo em _bia_motivo (24587). O comentário diz: a poda no laço é economia (a volta gastava 75 s com conversas pausadas); a garantia é a conferência uma a uma. A tela /bia/estado precisa do motivo.
- Gravar a marca ANTES do envio na reativação (84860) e no aviso da madrugada (52327). Motivo escrito: se o banco falhar depois, ninguém recebe duas vezes. É o contrário da marca da lista, que deve vir depois.
- empilha_ok=True nos lembretes do formulário (35628) e nos de reunião (72107). Motivo em 34888-34900 e 18213: resposta, frase e cartão já gastavam as 3 saídas e o lembrete nunca saía. É a mesma correção que falta aos 3 toques.
- _lembrete_form_cota (35260) olhar a cota sem gastar e contar só depois. Motivo em 34926: um número que a Meta recusava gastava 60 vagas por hora do teto de todos. É o modelo certo a copiar.
- Funções quase iguais com resposta oposta na falha de leitura: _saidas_desde_a_ultima_dele (18218, falha libera) e _nada_saiu_depois_da_ultima_dele (18235, falha segura); _tem_reuniao_futura (62350, Falso) e _fu6_reuniao_futura (84128, Verdadeiro). Motivo escrito: quem vai mandar aviso não pedido, na dúvida, não manda. Se unir, o lado da falha precisa ser um parâmetro.
- A reativação fora do teto diário (84855-84857) parece esquecimento, mas é ordem do dono de 14/12 ('Não quero nenhuma limitação para reativação') e evita tirar a vaga dos lembretes de reunião.
- O opt-out conferido em cada rotina e outra vez em _post_graph (18035). O de baixo é a última barreira para os mais de 100 pontos que enviam direto; o de cima evita gastar cota e etapa. Aqui não achei motivo escrito, é leitura do código: manter os dois até existir o ponto único.

### Conta e diagnóstico

### A mesma decisão em lugares diferentes

**Depois da conta feita, qual é o veredito deste lead? (o que o resumo da equipe e a IA leem)** (risco alto)

- Funções: `_bia_decide_conta` (113657): Decide e grava em funil_diag; o sem caso é gravado com resultado "sem_caso"; `_conferencia_veredito` (118407): Calcula outro veredito na mesma conferência (motor.veredito) e grava o sem caso como "inviavel"; `_caso_tecnico` (14651): Refaz a triagem com a lista INTEIRA e escreve o veredito do resumo da equipe; `_base_da_conta_bruta` (33777): Refaz a triagem e diz à IA se pode falar em análise favorável; `_portao_diagnostico` (45998): Diz se o diagnóstico fechou, olhando só funil_feito; `_cartao_diagnostico` (58527): Rótulo do cartão, por resultado, grau e caso; `_status_do_diagnostico` (112725): Status no CRM, lendo palavras do texto do motivo
- Onde divergem: Divergem, e é o erro mais grave da área. Executei as duas funções isoladas, com apoios simulados: nota 45, errou 4 (conta 49), mínima 50, lista de 12. O motor grava "sem_caso". O _caso_tecnico escreve "VAI para reunião — o caso fecha na conta (alcance 57, mínima 50)". O _base_da_conta_bruta diz à IA "A ANÁLISE PRELIMINAR FECHA — pode dizer que é favorável". O mesmo acontece com resultado "depende". A guarda da linha 34023 só reconhece o rótulo antigo "inviavel"; com ele, a IA é proibida de dizer que alcança. Normalmente a Bia fica calada depois do sem caso (_motor_segura_a_bia), mas o texto errado chega ao resumo, ao "Bia sugerir" (50594), ao rascunho (75888) e a ela mesma se a equipe devolver a conversa.
- Unificar: Uma função pura veredito_atual(ficha) que só lê a decisão gravada (funil_diag.decisao, conta, corte, depende_de) e nunca recalcula com a lista inteira quando já existe conta. As seis telas e textos passam a ler dela. Preservar: grau, caso, renda parada, resposta tardia, acima_de (PMERJ 2014) e nomeação. Correção imediata e pequena, antes da unificação: aceitar "sem_caso" e "depende" com conta abaixo da mínima nas linhas 34023 e 14856.

**A nota mais as erradas alcançam a mínima? (a conta inteira: triagem, lista, decisão, montagem do funil_diag)** (risco alto)

- Funções: `_bia_decide_conta` (113657): Motor central: trava, fatos, segunda opinião, conflito de ano, regra da banca, gravação e desfecho; `_conta_antes_do_cartao` (32777): Refaz os mesmos passos antes do formulário, sem trava, fatos ou regra da banca; `_diag_pela_conversa_miolo` (88799): Refaz os passos com leitura por IA ou cartão do atendente; monta os campos à mão; `_conferencia_tardia_lida` (116606): Refaz os passos para a resposta depois da passagem; soma nota + k × ponto por conta própria; `_funil_conferencia_resposta` (118862): Decide uma vez (119468) para saber se confirma, e chama o motor, que decide de novo
- Onde divergem: Divergem na prova certo ou errado. Só o motor central calcula o ganho exato (_ganho_pela_regra_da_banca, 113774); as outras três contas não o passam. Rodei decisao_da_bia com nota 56, mínima 60, 3 erradas marcadas (errada vale 2, em branco 1): com o ganho dá qualificado, 62; sem ele dá "depende". Pela conferência o lead fecha sozinho; pela conversa, antes do cartão ou na resposta tardia, vai para a equipe. A conferência dos fatos por IA e a do ano dito também só existem no motor central. E o miolo pela conversa e o antes do cartão não pegam _trava_bia_decide, então dois fios podem gravar o mesmo lead.
- Unificar: Um contar(fatos) puro que devolve decisão e campos prontos, usado por todas as entradas, incluindo a regra da banca. Preservar: a dupla leitura de unidade que hoje só existe pela conversa (88963), a prova das citações (_dpc.conferir), o "0 marcadas" do atendente e o veredito vazio de grau e caso na tardia.

**Ele citou uma questão que não está na nossa lista: isso impede o veredito?** (risco medio)

- Funções: `_fora_da_lista_na_conta` (118661): Conferência: só pesa se mudar o resultado; pergunta a fundamentação; tira anuladas; olha outras versões do caderno; `_diag_pela_conversa_miolo` (88799): Passa a quantidade crua de números de fora ao motor (88944); `_conferencia_tardia_lida` (116606): Passa a quantidade crua (116761); `_conta_antes_do_cartao` (32777): Passa a quantidade crua (32820); `_conta_no_limite` (105565): Passa a lista crua ao motor central (105607); `_regua_vencida` (105331): Descarta os de fora quando a régua é a de verdade (105370)
- Onde divergem: Rodei: nota 45, mínima 50, errou 4 da lista e citou mais 1 fora dela. Com o número cru dá "depende" (equipe). Quando a régua chega durante a espera, o mesmo número é jogado fora e dá "sem_caso". Na conferência normal, como 49 + 1 = 50 muda o resultado, a Bia pergunta se ele tem fundamentação. São três respostas para a mesma fala.
- Unificar: Chamar _fora_da_lista_na_conta dentro do passo único da conta, antes de decidir. Preservar a pergunta de fundamentação só onde a Bia pode falar, e o destino "equipe" quando a pergunta já foi feita ou há gente na conversa.

**A nota que ele deu é em acertos ou em pontos?** (risco medio)

- Funções: `_funil_conferencia_resposta` (118862): Usa nota_unidade; usa a coleta só se ela não veio marcada como "dita" (118913); `_conferencia_tardia_lida` (116606): Usa a coleta sempre, mesmo marcada como "dita" (116628); `_regua_vencida` (105331): Passa a coleta crua, que pode ser o texto "não dita" (105339); `_conta_no_limite` (105565): Só nota_unidade; ignora a coleta e desiste se a nota ficar ambígua (105591); `_conta_ate_aqui` (114391): nota_unidade ou a coleta crua (114412); `_diagnostico_automatico` (107750): Só nota_unidade (108040)
- Onde divergem: Divergem na leitura do código (não executei este caso). Ficha com funil_coleta_unidade = "pontos" e funil_coleta_unidade_dita = True: a conferência trata a unidade como não sabida e pode perguntar; a resposta tardia aceita "pontos" e decide. No limite de falas, uma unidade já respondida por ele e guardada só na coleta é ignorada: a nota pode voltar a ambígua e o caso vai ao manual.
- Unificar: Uma unidade_da_nota(ficha, form) que devolva acertos, pontos ou None, com a origem. Preservar a regra de 21/10: "pontos" só escrito junto da nota não decide sozinho, a resposta à pergunta decide; e "não dita" nunca vira unidade.

**O lead já qualifica só pelo que disse na conversa?** (risco medio)

- Funções: `_qualificado_pela_conversa` (126847): Qualifica se a nota mais a lista INTEIRA alcança a mínima (triagem viavel); segura o arquivamento; `_diag_pela_conversa_miolo` (88799): Decide pelo motor, com as erradas lidas; `_cartao_espera_a_conta` (32698): Exige nota e erradas, ou nota já na mínima, antes do cartão; `_inviavel_por_conta` (34105): Conta própria no laço para dizer que não alcança
- Onde divergem: Nota 45, mínima 50, 12 questões, sem dizer quais errou: _qualificado_pela_conversa usa viavel (57 ≥ 50) e registra "a conversa já qualifica"; o motor responde "espera" (executado). O lead não é arquivado, mas também não fica como qualificado para ninguém: só há um registro no log.
- Unificar: Usar a mesma decisão do motor. "Pode alcançar com a lista" continua impedindo o arquivamento, mas com esse nome, e abre a pendência das erradas. Preservar a regra de 15/12 de não arquivar quem tem nota e concurso.

**Faltam a mínima ou o valor do ponto no Radar: pode dar veredito? E quem já está na mínima sem errar nenhuma, qualifica?** (risco baixo)

- Funções: `_bia_decide_conta` (113657): Dois portões escritos dentro dela (113734 e 113750) que passam à equipe; `_sem_ponto_nao_decide` (113171): As mesmas duas regras para os caminhos que só falam com a equipe; `_sem_ganho_na_objetiva` (114976): Qualifica quem já está na mínima, no motor central; `_sem_ganho_qualifica` (113308): A mesma regra para conversa, antes do cartão e tardia
- Onde divergem: Não achei divergência na decisão; o desfecho muda. Pelo motor central, a falta do dado leva à etapa "Diagnóstico manual" com aviso; pela conversa com gente ou pelo cartão do atendente fica só nota ou alerta, e a etapa não muda. Cada regra nova do dono precisa ser escrita duas vezes.
- Unificar: Pôr os dois portões e a regra do sem ganho dentro da conta única. Preservar: quem já passa da mínima segue mesmo sem o valor do ponto, e qualifica_acima vence a mínima presumida.

### O mesmo resultado por caminhos diferentes

**Fazer a conta e fechar o diagnóstico (visão geral das entradas)**

- _diagnostico_seguro → _diagnostico_automatico (102533 / 107750): formulário respondido, edição corrigida, fase, renda. Chama o motor em 4 pontos
- _funil_conferencia_resposta (118862): ele diz quais errou, ou que não sabe. Chama o motor
- _conta_no_limite (105565): a Bia chegou ao limite de falas. Chama o motor; descarta incertas
- _regua_vencida (105331): a espera da régua venceu e ela chegou. Chama o motor, com confirmação antes do sem caso
- _conta_antes_do_cartao (32777): antes de mandar o formulário. NÃO chama o motor
- _diag_pela_conversa (88787): gente na conversa (89307), formulário que não voltou (89194), saída por silêncio (89408), equipe moveu para Qualificado (90058) e botão da equipe (89152). NÃO chama o motor
- _conferencia_tardia (116505): resposta depois da passagem ou do veredito. Só chama o motor quando a Bia pode retomar
- Problema: Passos comuns a todas: concurso, cargo, nota, unidade → _triagem_do_funil → _lista_estruturada → erradas_do_lead → _decisao_com_a_lista → funil_diag → sp_diag_decisao → funil_feito → etapa → lead e equipe. As quatro primeiras já convergem em _bia_decide_conta. As três últimas repetem a conta e param em pontos diferentes: antes do cartão, o que não qualifica não grava nem funil_diag nem sp_diag_decisao, só um alerta.
- Proposta: Cabe em um motor com uma entrada: diagnosticar(numero, origem, fatos, modo). Etapas: (1) reunir fatos com origem; (2) contar, função pura; (3) conferir (fatos, segunda opinião, "é isso mesmo?"); (4) gravar, um formato só; (5) comunicar por tabela. O modo só muda a etapa 5: fala com o lead, só equipe, ou equipe preencheu. O que cada entrada tem de próprio (leitura por IA, janela de 14 dias, limite de 3 rodadas) fica em adaptadores finos. Migrar uma por vez, comparando em paralelo sem agir: antes do cartão, conversa, tardia, e por último formulário e conferência.

**Lead qualificado: etapa "Qualificado pela Bia" no CRM**

- _entregar_o_qualificado (114835): motor central. Balão ao lead quando pode, funil_feito, pergunta de prazo ou renda, depois _virada_de_mao move a etapa
- _qualificado_com_a_lista (113247): já na mínima sem errar, zerou matéria, ou conta antes do cartão. Move a etapa, sem balão e sem pergunta de renda
- _diag_pela_conversa_miolo (88799): grava funil_feito = qualificado e NÃO mexe na etapa
- _tardia_qualifica (117257): move a etapa, mas não grava funil_feito
- _diagnostico_automatico (108066 e 108386): dois ramos próprios, com balão escrito ali
- Problema: A mesma conta positiva deixa o lead em estados diferentes. Com gente na conversa (89307) ou formulário que não voltou (89194), a ficha diz qualificado e sai um alerta, mas o card fica na etapa antiga. Na tardia é o contrário: o card vai a Qualificado e funil_feito continua "sem-dados" ou "manual-limite", então o portão responde que a SDR ainda confirma. Para quem quer fechamento automático, é aqui que o fechado não aparece como fechado.
- Proposta: Uma função registrar_qualificado que sempre grava, juntos, funil_diag, funil_feito, sp_diag_decisao e a etapa. Balão, renda e prazo ficam na etapa de comunicar. Preservar: não mover etapa que a equipe pôs (_etapa_posta_por_gente), não falar com gente na conversa e não mover quando o motivo do manual é outro. A documentação diz que pela conversa "a etapa não muda"; mudar isso precisa do sim do dono.

**Formulário que chega depois de a conta já ter qualificado**

- _conta_antes_do_cartao (32777): grava funil_feito = qualificado e conferência = feita; depois o cartão sai do mesmo jeito (93960)
- _diagnostico_automatico (107750): o formulário volta e a conta roda do zero
- _perguntas_do_motor_vencidas (104029): cerca de 28 minutos depois, a conferência reaberta vence por silêncio
- Problema: _diagnostico_automatico não lê funil_feito em nenhum ponto. No ramo da linha 108212 ele reabre a conferência de um lead já qualificado. O motor recusa decidir de novo (113689), mas não fecha a conferência. O relógio então chama _para_a_sdr_ja, que regrava funil_diag como parcial e funil_feito como "sem-dados". A proteção (_diag_fechado_a_mao, 94450) só vale para contas marcadas pela_conversa ou pelo_atendente, e esta não tem a marca. Seguido por leitura do código, não reproduzido em execução.
- Proposta: No início do motor, se já houver veredito positivo com os mesmos concurso, nota e erradas, o formulário só completa os dados (nome, renda, cargo). Se algum desses três mudou, refaz e diz o que mudou. Correção imediata: estender a proteção do diagnóstico fechado a decidido_pela_bia e a origem "conta antes do cartão".

**A conta não alcança a mínima (sem caso)**

- _bia_decide_conta → _dispensa_automatica (114072 / 96015): fatos e segunda opinião; com o padrão atual vira _dispensa_para_revisar (97274)
- _diag_pela_conversa_miolo (88799): só a nota interna, funil_feito vazio; o alerta depende de quem chamou
- _conta_antes_do_cartao (32841): só um alerta, sem gravar decisão
- _conferencia_tardia_lida → _tardia_no_cartao (117038): cartão, nota e aviso
- _inviavel_para_a_sdr (34197): lead sem formulário, conta lida no laço; dispensa sugerida
- _qualificado_com_a_lista não se aplica; _veredito_presumido (105071) é o ramo antigo, com a chave desligada
- Problema: São cinco destinos para o mesmo resultado, e só dois passam pela fila "Para revisar" ou dispensa sugerida. Pela conversa, o cartão ainda mostra "DESQUALIFICADO PELA BIA — sem caso" (58477), embora ninguém tenha sido dispensado e a documentação diga que ali é só nota interna.
- Proposta: Um destino único: sem caso confirmado vai sempre para a revisão da equipe com a conta, uma vez por lead. O modo decide apenas se sai a frase de passagem. O rótulo do cartão muda para "não alcança a mínima, a confirmar" enquanto não houver dispensa real. Preservar fatos e segunda opinião antes, e nunca dispensar com gente na conversa.

**Passar o diagnóstico para a equipe ("Diagnóstico manual")**

- _diagnostico_para_gente (105440): o caminho padrão, com frase, etapa, resumo, aviso e decisão gravada
- _para_a_sdr_ja (103150): grava a conta e chama o padrão
- _diagnostico_automatico (107816): edição divergente, copiado à mão, sem funil_feito e sem decisão gravada
- _diagnostico_automatico (108092): abaixo da mínima sem lista, copiado à mão
- _diagnostico_automatico (108348): edição sem corte, copiado à mão e com dois avisos
- Problema: Três cópias dentro da mesma função fazem os mesmos passos sem a proteção do diagnóstico fechado, sem motor_passou e sem gravar em sp_diag_decisao. Pela leitura, os casos 108092 e 108348 só ocorrem com chaves desligadas ou fase em branco no caminho antigo; o 107816 pode ocorrer hoje.
- Proposta: Trocar as três por _diagnostico_para_gente. Preservar o texto próprio de cada aviso e o feito "sem-dados".

**Ele não sabe quais errou**

- _fecha_sem_as_erradas (112384, usada em 108151): já na mínima; qualifica e abre pendência
- _espera_das_erradas (114350): manda o caminho do cartão-resposta e espera
- _bia_decide_conta (113884): cartão fora do site; qualifica sem saber quais
- _bia_decide_conta (113867) → _sem_regua_avisa_e_passa: régua presumida; equipe
- _funil_erradas_pendentes_resposta (113555): "não lembro" depois do veredito; orienta uma vez
- _diag_pela_conversa_miolo (88799): pela conversa vira "espera", só na nota interna
- _nota_nao_sabida e _erradas_nao_sabidas (103073 / 103130): versão antiga, com a chave desligada
- Problema: A regra de negócio está dividida entre a decisão pura (decisao_da_bia) e trocas feitas depois dela, dentro de _bia_decide_conta. A mesma frase "não sei quais errei" qualifica no caminho do formulário e fica em "espera" sem dono na leitura pela conversa.
- Proposta: Pôr as exceções (cartão fora do site, régua presumida) dentro da função de decisão, com a informação do cartão como entrada, para valer em toda origem. Preservar uma única orientação por lead e a mensagem do cartão obtido na Justiça.

### Pode sair

- _edicoes_sem_corte (28 linhas) (linha 95144). Nenhum código a chama; só monta uma lista de leitura, sem efeito no atendimento. Prova: Busquei o nome em todo o projeto (.py, .html, .js, .json, .md), inclusive em textos: só a própria definição. Os testes não estão no pacote; conferir antes.
- _tamanho_da_prova (15 linhas) (linha 105001). Não é chamada. O código que a usava deixou de aceitar a resposta do lead sobre o tamanho da prova em 21/10. Prova: Busca no projeto: a definição e um comentário na linha 105120.
- _portao_qualificacao (70 linhas) e as três listas _FEITOS_CASO_* (94945 a 94949) (linha 94976). O modo sombra foi desligado em 27/10. Nada em produção chama a regra. Manter _portao_criterios, que ainda serve duas rotas (95702 e 95756). Prova: Busca no projeto: só a definição, um comentário e a documentação. O comentário 94922 diz que os testes do diagnóstico a usam; mover para a pasta de testes em vez de apagar.
- _funil_total_resposta (118 linhas), _total_na_resposta (105048), o ramo "total" do relógio (104162) e as mensagens MSG_PERGUNTA_TOTAL* (linha 105211). A pergunta do tamanho da prova saiu do ar em 21/10. A função só age quando funil_pergunta é "total", e ninguém mais grava esse valor. Antes, limpar uma vez as fichas antigas que ainda o tenham, porque o relógio só olha fichas mexidas nos últimos 2 dias. Prova: Listei todas as gravações de funil_pergunta: só "nota", "fase", "concurso", "unidade" e vazio. sentinela_bia.py linha 1610 só a cita em comentário.
- _funil_maximo_resposta (116 linhas), _erradas_relidas_na_conta (107567) e o resultado "espera_maximo" (linha 107632). Mesmo caso: a pergunta da nota máxima não sai mais. Manter _maximo_na_resposta e _maximo_que_e_questao_da_lista, usadas pela resposta tardia (116889 e 116957). Exige a mesma limpeza única das fichas. Prova: Nenhuma gravação de funil_pergunta com "maximo" nem de resultado "espera_maximo"; só leituras. _erradas_relidas_na_conta tem um único chamador, a linha 107719.
- Final antigo da conferência: linhas 119520 a 119530 e 119584 a 119639 (linha 119584). Só roda com bia_decide_diagnostico desligada. Com ela ligada, a função sempre retorna antes (119513, 119511, 119546 ou 119583). Remover só depois de confirmar o valor da chave em produção e de trocar o comportamento na falha do banco: hoje, sem leitura boa, a chave cai para desligada e o lead recebe os textos antigos; passar a mandar à equipe. Prova: Segui os retornos do bloco 119317 a 119583: decisão diferente de sem caso retorna ao motor; sem caso não confirmado pergunta; confirmado retorna ao motor. Não tenho acesso ao valor gravado da chave.
- Corpo antigo de _qualificado_pela_conta (114896 a 114973) e _veredito_presumido (105071, 138 linhas) (linha 105071). _veredito_presumido só é alcançada com a chave da Bia desligada (104957) ou pela resposta à pergunta "total", que não existe mais. Ela ainda qualifica e dispensa pela mínima presumida sem consultar bia_sem_minima_presumida, regra que o dono mudou depois. Mesma condição do item anterior. Prova: Chamadores: 104957 (depois do retorno em 104955 com a chave ligada) e 105321. O corpo antigo só recebe chamada sem decisão de 105180 e 119530, ambos do caminho desligado.
- _nota_nao_sabida (103073) e _erradas_nao_sabidas (103130) (linha 103073). Versões antigas do "não sei", substituídas por _nota_desconhecida e _espera_das_erradas. Mesma condição sobre a chave e a falha do banco. Prova: Chamadores 104784, 108033, 104902 e 119252: todos no ramo em que _bia_decide_ligado é falso. A documentação (bia-diagnostico.md, linhas 133 a 137) confirma.
- Ramos de cadastro de reserva: _funil_reserva_abrir (115014) e _reserva_para_gente (115109) (linha 115014). Com bia_so_minima_ponto_lista ligada, a linha das vagas não entra na conta e a decisão "reserva" não acontece. Remover só se o dono confirmar que o critério de 16/12 é definitivo. Manter _funil_reserva_resposta até não haver ficha com a reserva pendente. Prova: _decisao_do_tri passa corte_vagas e ultimo_vagas vazios (111165). Rodei decisao_da_bia com notas de 30 a 60 e k de 0 a 12 ou desconhecido: nunca devolveu reserva. Chamadores: 114006, 114008 e 119597.
- Segunda conta _de_antes em _decisao_do_tri, que só alimenta o registro criterio_1612 (linha 111150). Recalcula tudo pela regra anterior a cada decisão só para anotar a diferença. Não muda a decisão. Tirar junto com o ramo da chave desligada, quando a comparação não interessar mais. Prova: O resultado "antes" (111176) só escreve dec["criterio_1612"], que é copiado ao cartão e ao log. É também o que a função devolve se a chave for desligada (111156).

### Não mexer

- _trava_bia_decide (111230) junto de _funil_vez (59234): parecem duas travas iguais. A primeira impede duas decisões do mesmo lead; a segunda garante um ouvinte por vez e desiste depois de 15 segundos, ou seja, sozinha não protege a decisão.
- "É isso mesmo?" antes do sem caso, na conferência e em _sem_caso_espera_o_sim (107596): regra de 07/10, "a dispensa só sai com a confirmação". Vale também para a conta adiada desde 17/10.
- _dispensa_automatica reconferir fatos e segunda opinião (96053 e 96066) já conferidos no motor: ela tem outros chamadores, como disciplina zerada e recusa de renda. O retorno segunda_nao_muda evita a leitura repetida.
- _bia_decide_chave (102848) desligar quando o banco falha, ao contrário das outras chaves: o "nao" é o freio das dispensas, e uma falha não pode reativá-las. Pode mudar para onde o caso vai na falha, não o fato de fechar.
- _ficha_desfaria_o_fechado e _diag_fechado_a_mao (94450 a 94495): impedem que uma rotina automática desfaça o que a equipe ou a leitura da conversa fechou. O certo é ampliar, não tirar.
- _por_que só falas claras com gente na conversa (_par_solto_que_e_conversa, 116472, e lista_clara): com a equipe falando, "15, 16" ou "23 ou 24" é horário ou dia de reunião, não questão errada (caso …7638).
- Resposta tardia só no cartão, com janela de 14 dias e retomada de 48 horas (_conferencia_tardia, 116505): depois da passagem quem responde é a equipe; a Bia atualiza a conta sem falar por cima.
- _regua_contada_de_outro_cargo e _lista_que_pode_nao_ser_dele dentro de _decisao_com_a_lista (111434): parecem conferência a mais, mas evitam aprovar ou reprovar um cadete com a régua do soldado (caso CBMMG).

### Dados do lead

### A mesma decisão em lugares diferentes

**Em que ano (edição) o lead fez a prova? É a leitura que mais causa erro na conversa.** (risco medio)

- Funções: `_anos_ditos_pelo_lead` (20200): Leitor raso: qualquer 19xx/20xx nas últimas 40 mensagens. Chamado por _edicao_da_familia, _edicao_conferida, _com_a_linha_da_edicao, _edicao_da_conversa_que_muda e _outra_edicao_dita; `_anos_da_prova_ditos` (27369): Leitor bom: só o ano dito junto da prova; descarta nascimento, 'desde', data e ano negado; `_ano_dito_na_conversa` (26162): O ano do bloco 'o que ele já disse' (_dados_ja_ditos), sobre o leitor bom; `_edicao_que_ele_disse` (27399): Troca a edição, mas só para a lista (_lista_de_um_concurso_agora, _lista_a_pedido); `_ano (dentro de _form_prefill)` (91633): Quarto leitor, com regex próprias (91622-91623), para preencher o cartão do formulário; `_memoria_anos_da_prova` (57401): Quinto leitor, na releitura do lead antigo; `pergunta_repetida.ano_das_falas (servicos)` (84): Sexto leitor, o único que entende 'esse ano'; usado por _concurso_pela_regra_do_ano (127181)
- Onde divergem: Rodei as funções originais fora do ar, com banco vazio. (1) Etiqueta PPRS: 'Quero saber da PPRS' + 'tirei 46 pontos' dá PPRS2026 (mínima 50, 11 questões). Com 'nasci em 2001, tem limite de idade?' o leitor raso pega 2001, _concurso_do_lead volta a 'PPRS' e o texto da conta diz à Bia que o escritório não tem a nota de corte. O mesmo acontece com 'estudo desde 2023' e com CBMMG + 'trabalho desde 2019'. (2) Etiqueta PMERJ: 'fiz a prova da PMERJ 2024' + 'estudo desde 2014' fica sem edição; o leitor bom responde 2024. (3) 'não é 2014, é a 2024': o raso lê os dois anos, o bom lê 2024. (4) 'fiz a prova esse ano': só o sexto leitor responde 2026.
- Unificar: Um leitor só: _anos_da_prova_ditos com o 'esse ano/ano passado' de ano_das_falas. _edicao_da_familia, _edicao_conferida, as três de conflito de edição e o pré-preenchimento passam a chamá-lo. Preservar: a frase do botão do anúncio não conta como palavra dele; dois anos sem desempate continuam em dúvida; vale o ano repetido por último; o ano do formulário vem primeiro. Primeiro passo pequeno: trocar só dentro de _edicao_da_familia.

**Qual é o concurso (edição) deste lead agora?** (risco alto)

- Funções: `_concurso_do_lead` (20408): A principal: etiqueta, formulário, anúncio, conversa. Usada na conta do prompt, no formulário e nos lembretes; `_cod_do_funil` (106018): A do motor: etiqueta crua do banco + ano do formulário; no diagnóstico também troca pelo cargo; `_edicao_que_ele_disse` (27399): A da lista: o ano dito por ele vence o da etiqueta; `_dados_ja_ditos` (26234): A do bloco 'já disse': formulário, memória, _concurso_no_texto; `_concurso_dito_contra_o_form` (106232): Outro reconhecedor de sigla e estado (_concursos_ditos_1612, linha 106172), só no motor; `_lead_disse_outro_concurso` (32000): Outro reconhecedor, contra o anúncio; `_concursos_ditos_pelo_lead` (32244): Outro reconhecedor, só para o caso de duas listas
- Onde divergem: Etiqueta 'PMERJ2014' e o lead escreve 'fiz a PMERJ 2024 e tirei 46 pontos'. Na mesma volta: _concurso_do_lead e _cod_do_funil dizem PMERJ2014; _dados_ja_ditos diz ano 2024; a lista não sai ('não há lista da edição dele'). E _base_da_conta manda a Bia dizer que a análise fecha: 'nota 46, mínima 20, alcance 52, pode dizer que é favorável'. A mínima de 2024 é 60. As conferências de edição (_edicao_em_conflito 106370, _edicao_da_conversa_que_muda 112259) só rodam dentro do diagnóstico; não protegem o texto da conta na conversa.
- Unificar: Uma função que devolve código, origem, data e 'em conflito', lida pela conta do prompt, pela lista, pelo formulário e pelo motor. Com conflito de edição ninguém faz conta e sai uma pergunta só. Preservar: a etiqueta posta por gente manda; o formulário respondido depois da etiqueta vence; a troca pelo cargo só no diagnóstico, porque nas telas ela gravava etiqueta.

**Qual é a nota dele na prova?** (risco alto)

- Funções: `_nota_por_regra` (29370): Régua base, chamada crua por conta do prompt, inviável, cartão, lembretes, memória e pré-preenchimento; `_nota_clara_da_conversa` (26180): A mesma régua com filtro: exige clareza, descarta nota de matéria e questão da lista. Só em _dados_ja_ditos e na ficha do caso; `_hist_sem_a_nota_da_materia` (115706): Outro filtro de matéria, chamado só por _diagnostico_automatico; `_nota_do_cartao` (32518): Régua base + motor.nota_dita_na_fala, antes do formulário; `_nota_do_chat_com_rotulo / _nota_de_memoria_no_chat` (126768): Dois reforços (o segundo na 115730), só no motor e só com 'não sei' no formulário; `_nota_dita_depois_do_form / _nota_dele_na_fala_tardia` (115646): Mais duas leituras (a segunda na 116409): depois do formulário e resposta tardia; `_nota_do_form / _nota_no_form / _form_nota_lida` (103236): Três leituras do campo do formulário (também 25068 e 94217)
- Onde divergem: Com as funções originais: 'acertei 15 de português' e 'tirei 6 em matemática' viram 15 e 6 em _nota_por_regra; _nota_clara_da_conversa e o motor as descartam. Etiqueta PMERJ2024 + 'acertei 15 de português', sem formulário: _inviavel_por_conta devolve 'nota 30, mínima 60, chega a 46' e _inviavel_para_a_sdr segue para dispensa sugerida; no caminho só há a leitura do Fable ou a segunda opinião da IA. PMERJ2014 + 'tirei 8 em português' dá o mesmo. O cartão do formulário sai preenchido com nota 15; com 'fiz a prova dia 12/05/2026' sai com nota 5. 'Fiz 15 ou 17 pontos': régua base nada, _nota_do_cartao 15, _nota_dita_com_rotulo 17.
- Unificar: Uma função 'nota do lead' que devolve valor, unidade, origem (formulário, foto, fala) e certeza (clara, de memória, faixa, 'não sabe'), sempre com os filtros de matéria, data e questão da lista. Preservar: a foto do boletim vence a fala; a nota corrigida depois do formulário vale; o número solto só vale depois da nossa pergunta da nota. Primeiro passo: aplicar o filtro de matéria dentro de _inviavel_por_conta, _base_da_conta_bruta, _nota_do_cartao e _form_prefill.

**Em que fase ele foi eliminado?** (risco medio)

- Funções: `_fase_dita` (31647): Marcas das frentes ou da objetiva. Usada em fase em branco, memória, pré-preenchimento e lembretes; `_frente_do_caso` (31516): Mesmas marcas, regra diferente. Usada na conta do prompt e nos FATOS; `_fase_dita_na_conversa` (26208): _fase_dita com trava na objetiva, para o bloco 'já disse'; `_fase_fora_da_objetiva_dita` (103589): Regex próprias; só quando o formulário marca objetiva; `_fase_fora_do_form_dita / _fase_pela_fala` (103335): Só toxicológico e heteroidentificação (a segunda na 108830); `_ctxc.fase_dita (servicos) / caso_novo.fase_dita` (534): Mais dois leitores por palavra solta: lembrete e reabertura de caso; `_diag_pela_conversa_miolo` (88866): A fase lida pela IA, gravada em funil_fase_lida sem a marca como_form
- Onde divergem: Com as funções originais. 'tirei 70 na objetiva e fui eliminado na redação': _fase_dita diz objetiva; _fase_fora_da_objetiva_dita diz discursiva. Com a fase em branco no formulário, _fase_em_branco (103425) manda para a coleta de questões da objetiva; com 'objetiva' marcada, a mesma frase gera a pergunta da fase. 'passei na objetiva, mas travei no psicológico': fase em branco vai à coleta da objetiva; 'objetiva' marcada é corrigida para psicotécnico. 'fui eliminado na corrida' e 'caí na investigação social': _frente_do_caso acha TAF e social; _fase_dita não acha, e a Bia pergunta a fase que ele acabou de dizer. 'ainda não fiz o taf': _fase_dita diz TAF, e saem as perguntas do TAF.
- Unificar: Um leitor que devolve fase, fala, empate e origem, com a regra mais completa (_fase_fora_da_objetiva_dita: prejuízo na frase, 'nem fui', outro concurso) e as marcas de _FRENTES, e um só nome para cada fase. Preservar: na resposta à nossa pergunta, a palavra solta ('TAF') vale; no empate se pergunta, não se troca; fase que ainda vai acontecer não conta.

**Quais questões da lista ele errou?** (risco medio)

- Funções: `_motor.erradas_do_lead (servicos)` (1861): O leitor bom: entende 'todas', 'só acertei a 8', 'menos a 8', tipo de prova; `_ctxc.numeros_respondidos (servicos)` (585): Leitor paralelo: todo número da lista na fala. Usado em _dados_ja_ditos e _ja_dito_so_da_conversa; `_erradas_lidas` (116302): Chama o bom na conferência e grava funil_erradas; `_erradas_ditas_antes_do_form / _erradas_de_antes_da_nota` (113453): Mesmo leitor, outra janela: antes do formulário e antes da nota (119902); `_erradas_ditas_desde_a_lista / _erradas_relidas_na_conta` (116972): Mesmo leitor, janela desde a lista (a segunda na 107567); `_conta_antes_do_cartao` (32778): Mesmo leitor, janela própria, antes do formulário; `_leitura_erradas_confere` (118567): Compara a leitura da IA com a da régua
- Onde divergem: Lista 8, 13, 14, 18, 37, 74, 91, com as funções originais. 'acertei a 8 e errei a 13': motor [13]; 'já disse' [8, 13]. 'errei todas menos a 8': motor lê as outras seis; 'já disse' lê só a 8, a única que ele acertou. 'acertei só a 8': motor seis; 'já disse' nada. 'errei todas': motor sete; 'já disse' nada. 'fiz 37 pontos e errei a 13': motor [13]; 'já disse' [13, 37]. O 'já disse' entra no prompt como fato que a Bia deve afirmar.
- Unificar: _dados_ja_ditos e _ja_dito_so_da_conversa passam a usar _motor.erradas_do_lead com _lista_estruturada (116135); numeros_respondidos fica só como reserva quando não há lista estruturada. As janelas de falas viram um parâmetro de uma função só. Preservar: o número que responde à pergunta da nota é nota; número que ele não escreveu não vira errada; a conferência 'é isso mesmo?'.

**Qual é o cargo dele?** (risco medio)

- Funções: `_cargo_do_lead` (31724): Só o formulário; é o que entra na conta do prompt; `_cargo_para_a_lista` (31750): Formulário e, sem ele, o título do anúncio (_cargo_do_anuncio, 31741); `_cargo_dito_para_a_lista` (31765): A conversa, com lista própria de cargos; só no atalho da lista; `_RE_CARGO_DITO` (25888): Outra lista de cargos, para o 'já disse' e a ficha do caso; `_cargos_do_card / _edicao_pelo_cargo` (106526): Os cargos do Radar, para achar o concurso (a segunda na 106630) e preencher o cartão; `_cargo_do_card_no_form / _cargo_pelas_iniciais_no_form` (106710): Correções do cargo escrito no formulário, só no motor (a segunda na 106347)
- Onde divergem: 'Agente, cota, interior': a lista lê 'agente'; o 'já disse' não lê cargo, então nada impede a Bia de perguntar de novo. 'fiz para inspetor': o 'já disse' lê; a lista não. 'sou soldado da pm e fiz a pc ma investigador': o 'já disse' afirma soldado (a profissão); a lista lê 'investigador soldado'. O cargo dito na conversa escolhe a lista, mas não chega a _base_da_conta (33762), que usa só o do formulário.
- Unificar: Uma função 'cargo do lead' com origem: formulário, card do Radar, conversa, anúncio, com uma tabela única de cargos e sinônimos. Preservar: os cargos do Radar mandam; o cargo do anúncio serve para escolher a lista, não para a conta; tirar a profissão atual antes de ler; a régua de um cargo só (_REGUA_DO_CARGO, 20286).

**O que já sabemos deste lead? (o mesmo dado guardado em vários lugares)** (risco alto)

- Funções: `funil_form (gravação)` (120278): Dado central: concurso, ano, cargo, etapa, nota. Gravado em 19 pontos de 16 funções; `_ficha_do_caso` (26744): Descrita como 'porta única', com origem e conflito; o motor e a conta não leem dela; `_memoria_do_lead` (57657): Outra cópia (memoria_lead.fatos): concurso, ano, fase, nota; `_dados_ja_ditos` (26234): Terceira montagem, refeita a cada turno; `_erradas_lidas` (116302): Grava funil_erradas; as mesmas erradas também ficam em outras chaves; `_conta_no_limite` (105581): Lê as erradas em ordem diferente das outras telas
- Onde divergem: Concurso: sp_concurso, funil_form.concurso, concurso_dito, concurso_manual, funil_diag.concurso, bia_anuncio_outro, bia_concurso_do_lead, memoria_lead, funil_concurso_pelo_cargo. Nota: funil_form.nota, nota_bruta, nota_dita, nota_texto, nota_formulario, funil_nota_fala, funil_unidade_nota, funil_diag.nota, memoria_lead. Fase: funil_form.etapa, etapa_lida, funil_fase_lida, funil_fase_corrigida, memoria_lead. Erradas: funil_erradas.certos, funil_conferencia_erradas, funil_diag.erradas, funil_conferencia_nums, funil_conferencia_numeros, funil_erradas_antes_da_nota, funil_erros_fracas. As linhas 16427, 26581 e 57838 leem primeiro funil_diag.erradas; a 105581 lê primeiro funil_conferencia_erradas. Se a equipe refaz a conta, as duas podem mostrar listas diferentes.
- Unificar: _ficha_do_caso vira a leitura única de verdade: _base_da_conta, _inviavel_por_conta, _form_prefill, _dados_ja_ditos e _diagnostico_automatico pedem a ela concurso, cargo, nota, fase e erradas. As chaves antigas continuam gravadas por enquanto; muda quem lê. Preservar: valor escrito por ele e valor convertido em pontos separados; tese fraca soma; mínima presumida nunca entra como fato. Fazer por último, depois dos leitores únicos, comparando em sombra antes de valer.

### O mesmo resultado por caminhos diferentes

**Marcar o concurso do lead (etiqueta na tabela sp_concurso)**

- _formulario_recebido (120278; grava em 120362 e 120401, apaga em 120393 e 120434): chega o formulário
- _gravar_edicao_pelo_cargo (106689): formulário 'Outros', card achado pelo cargo
- _edicao_trocar (112116): ele confirmou outra edição
- _concurso_do_lead_vale_mais (32972): ele nomeou outro concurso que o do anúncio
- _concurso_pela_regra_do_ano (127181): sigla e ano ditos, sem etiqueta
- _etiquetar_pela_conversa (103879): página do escritório ou resposta à pergunta
- _caso_novo_reabre (55933): lead antigo volta com caso novo
- _wh_salvar (59406) e _varrer_concursos (67030): anúncio GRAM e varredura
- concurso_set (90101): pessoa na tela ou regra automática da tela
- Problema: Cada um repete o mesmo INSERT e decide sozinho se pode trocar. _concurso_do_lead_vale_mais respeita a etiqueta posta por gente; _formulario_recebido e _edicao_trocar trocam sem perguntar quem pôs. _varrer_concursos e _edicao_trocar não chamam _venda_acompanha_etiqueta, que as outras gravações de concurso chamam. O caso 'etiqueta PMERJ2014, ele diz 2024' não é resolvido por nenhum antes do formulário: _concurso_pela_regra_do_ano sai se já há etiqueta e _concurso_do_lead_vale_mais só compara a sigla.
- Proposta: Uma função marcar_concurso(numero, codigo, origem, prova) com a ordem de quem vence escrita uma vez (gente, formulário, fala do lead, anúncio, varredura), que registra a origem, avisa a venda e grava o log. Os nove caminhos só a chamam. Incluir aqui o mesmo concurso com outro ano dito pelo lead.

**Dizer que o caso não fecha pela conta e sugerir dispensa**

- _inviavel_por_conta + _inviavel_para_a_sdr (34105 e 34197): conversa sem formulário, a cada mensagem, por _atender_um (38810)
- _conta_antes_do_cartao (32778): nota e erradas ditas antes do cartão; só alerta
- _diagnostico_automatico + _bia_decide_conta (107750 e 113657): formulário respondido
- _diag_pela_conversa_miolo (88800): IA lê a conversa, com gente atendendo ou card movido
- Problema: Cada caminho lê a nota com um cuidado diferente. O motor tira a nota de matéria; a conversa não. Testado: etiqueta PMERJ2024 e 'acertei 15 de português' percorre o primeiro caminho até _dispensa_sugerida. A leitura do Fable e a segunda opinião da IA ficam antes e podem segurar, mas dependem de chave e de resposta da IA.
- Proposta: Todos recebem os mesmos quatro dados da mesma leitura (concurso com edição, cargo, nota com certeza, erradas) e chamam a mesma decisão. Antes do formulário, sem nota clara ou com edição em conflito, o único resultado permitido é perguntar.

**Saber a fase e abrir as perguntas dela**

- _fase_em_branco (103425): formulário sem fase; lê o histórico ou pergunta
- _fase_fora_da_objetiva_pela_fala (103677): formulário 'objetiva' e a fala diz outra
- _funil_fase_resposta / _fase_empate_resposta (103745 e 103726): resposta à pergunta da fase
- _fase_corrigida_para_a_objetiva (110247): era outra fase e volta para a objetiva
- _diag_pela_conversa_miolo (88866): fase lida pela IA, vai à pessoa
- Problema: A mesma frase tem dois destinos conforme o formulário veio em branco ou com 'objetiva' ('passei na objetiva, mas travei no psicológico'). A fase achada pela IA é gravada sem como_form, e _fase_em_branco só aproveita a que tem essa marca ou é objetiva; fora isso, relê a conversa e pode perguntar de novo.
- Proposta: Uma função 'definir fase' chamada uma vez no começo do diagnóstico, com formulário, falas e leitura da IA juntos e três saídas: fase certa, empate (pergunta uma vez), sem fase (pergunta uma vez). Tudo que muda a fase grava no mesmo lugar, com origem.

**Ter as questões erradas e abrir a conferência**

- _funil_conferencia_resposta (118862): resposta direta à lista
- _erradas_da_lista_primeiro (33047): lista mandada antes do formulário
- _erradas_ditas_antes_do_form (113453): ditas antes do formulário
- _guarda_erradas_antes_da_nota / _erradas_de_antes_da_nota (119841 e 119902): ditas antes da nota
- _lp_conferencia (91501): marcadas na página
- _conferencia_tardia_lida: resposta fora do prazo, usa _erradas_ditas_desde_a_lista (116972)
- _erradas_relidas_na_conta (107567): completa a conta adiada
- Problema: Sete entradas para o mesmo fato, cada uma com janela de falas e chave próprias. _erradas_da_lista_primeiro entrega só a última fala (ditas[-1]) como gatilho e depende da releitura de _falas_desde_a_lista para achar as outras. _dados_ja_ditos não usa nenhuma delas.
- Proposta: Um estado só: erradas da lista = números, em dúvida, de onde vieram, confirmadas ou não. As entradas só acrescentam falas; uma única função relê todas contra a lista e decide se confirma, pergunta ou fecha.

**Preencher ou corrigir a nota do formulário na ficha**

- _formulario_recebido (120278): o campo do formulário
- _diagnostico_automatico (107863, 107952 e 107997): texto livre, nota do chat, e a volta atrás
- _nota_da_faixa (112489): nota em dúvida que não muda o resultado
- _nota_da_foto_vence (23212): boletim em pontos
- _conferencia_nota_dita e _leitura_nota_corrigida (115795 e 118481): corrigida na conversa
- _funil_nota_resposta, _funil_unidade_resposta, _nota_nova_na_resposta_da_unidade (120040, 119787 e 119663): resposta às perguntas
- _funil_coleta_unidade_resposta e _coleta_para_a_sdr (104848 e 104751): coleta sem régua
- Problema: Cada um regrava funil_form inteiro com seu jeito de preencher nota, nota_bruta, nota_dita, nota_unidade e nota_fonte. _ficha_por (94489) lê e regrava a ficha toda a cada chave, então uma leitura no fundo (foto, áudio) pode gravar por cima do que o laço acabou de escrever.
- Proposta: Uma função gravar_nota(numero, valor, unidade, origem) com a ordem de quem vence (foto do boletim, correção dita depois, formulário, fala de memória) e a conversão para pontos feita só ali. É também o lugar certo para gravar uma vez só, sem passar por cima de outra gravação.

**Não perguntar de novo o que ele já disse**

- _dados_ja_ditos + _adendo_do_que_ja_disse (26234 e 26356): aviso no prompt
- _bloco_fatos com _memoria_fatos (58095): os FATOS do prompt
- _memoria_na_conta (57790 em diante): corrige o texto da conta
- _form_conversa_falta / _falta_para_perguntar (93256 e 93306): próximo dado a pedir
- _sem_a_pergunta_repetida: corta a pergunta antes do envio
- _fu_nota_dita, _fu_fase_ja_pedida, _fu_concurso_assentado (25317, 25460 e 25425): lembretes
- Problema: Seis respostas à mesma pergunta, cada uma com sua leitura. _fu_nota_dita usa a nota crua, então 'tirei 6 em matemática' faz o lembrete achar que a nota já veio. No caso PMERJ2014 × 2024, o mesmo prompt recebe 'o ano é 2024', 'não há lista da edição dele' e 'a conta de 2014 fecha'.
- Proposta: Todos leem _ficha_do_caso. No prompt vai um único bloco 'o que já sabemos e o que falta', no lugar de já disse + FATOS + remendo da conta. Com dado em conflito, o bloco diz só qual pergunta fazer.

### Pode sair

- Função _tamanho_da_prova (15 linhas) (linha 105001). Lê a resposta à pergunta do tamanho da prova, proibida pelo dono em 21/10. Ninguém a chama. Prova: Grep no sentinela_ops.py original, em todo o app, em servicos/ e nos docs: só a definição e um comentário (105120). Varredura da árvore do código, incluindo nomes em texto e templates: zero uso.
- Função _edicoes_sem_corte (28 linhas) (linha 95144). Relatório de edições sem corte que nenhuma tela ou rota chama. Existe _concursos_sem_regua, na mesma região (95260), com assunto parecido; confira se ela cobre o que se quer antes de apagar. Prova: Grep no app inteiro, servicos/, docs e avaliações: só a própria definição. Sem rota decorada e sem o nome em texto.
- _funil_total_resposta (118 linhas), _total_na_resposta (105048), MSG_PERGUNTA_TOTAL e MSG_PERGUNTA_TOTAL_PONTOS (104992-104993), e a chamada na linha 59191 (linha 105211). Só age quando funil_pergunta é 'total', e nenhuma linha grava mais esse valor. O silêncio já fecha pergunta antiga e passa à equipe. Antes, contar no banco se sobrou ficha com esse valor; levar junto os trechos 'total' de 104161, 104039 e 47614. Prova: Listei todas as gravações literais de funil_pergunta: fase, nota, concurso, unidade e vazio, nunca 'total'. Os dois textos só aparecem na definição e em comentários. Chamador único: _funil_ouve (59191). sentinela_bia.py só os cita em comentário.
- _funil_maximo_resposta (116 linhas) e a chamada na linha 59190 (linha 107632). Só age quando funil_pergunta é 'maximo', que ninguém grava mais. NÃO levar junto _maximo_na_resposta (106871), _maximo_que_e_questao_da_lista (107518), nem MSG_PERGUNTA_MAXIMO: ainda são usados em outras leituras. Conferir no banco se sobrou ficha com 'maximo'. Prova: Mesma listagem de gravações: 'maximo' não aparece. Único chamador: _funil_ouve (59190); as outras duas menções (107534 e 116951) estão em textos de explicação.
- Chaves de ficha funil_total_questoes, funil_total_pontos, funil_ponto_cada, funil_coleta_pendente e a leitura de funil_total_perguntado (linha 120574). Só existem por causa da pergunta do tamanho da prova. funil_total_perguntado é apagada, mas nunca gravada. Sai junto com o item de _funil_total_resposta. Prova: Contei gravação e leitura de cada chave: total_perguntado tem 0 gravações; as outras só são gravadas em _funil_total_resposta e lidas nela, em _tamanho_da_prova, no ramo 'total' da linha 104165 e na limpeza da 120574.
- Chave de ficha funil_prescricao_em (duas gravações: 55703 e 115244) (linha 55703). É gravada e nunca lida; tirar as gravações não muda comportamento. Prova: Grep no app inteiro, incluindo templates e serviços: só as duas gravações. Nenhuma consulta ao banco a procura pelo nome.
- Função _linha_de_conexao (25 linhas) (linha 91218). Montava 'Entendi, Fulano: PMERJ 2014.'. O dono mandou tirar o nome do concurso da saudação em 16/09, e o comentário diz que ela fica 'sem uso na intro'. Prova: Grep no app, serviços e docs: só a definição e o comentário da linha 91557.
- Função _falas_do_lead_lidas (4 linhas) (linha 1091). Mais um jeito de listar as falas do lead, sem nenhum uso. Prova: Grep no app inteiro e em servicos/: só a definição.
- cargo_dito e a expressão _RE_CARGO em servicos/contexto_da_conversa.py (linha 522 desse arquivo, não do sentinela_ops) (linha 522). Leitor de cargo que ninguém usa; o sistema usa _RE_CARGO_DITO e _cargo_dito_para_a_lista. A tabela dela é a mais ampla: aproveite as palavras no leitor único antes de apagar. Prova: Grep por cargo_dito no app: só a definição; as outras ocorrências são de _cargo_dito_para_a_lista. _RE_CARGO só é usada dentro dela.
- _passada_varredura, a rodada única que etiqueta conversas sem concurso, e a chamada na linha 40848. Manter _varrer_concursos, usada pela rota /concursos/varredura (67116) (linha 67094). Roda uma vez na vida e depois sai na primeira linha pelo carimbo concursos_varridos_v2. Só remover depois de confirmar que o carimbo existe na configuração de produção, o que não dá para ver daqui. Prova: Chamador único: o laço, linha 40848. A função começa com a volta imediata se o carimbo existe (67098).

### Não mexer

- A frase pronta do botão do anúncio não é a palavra do lead (_hist_sem_botao, 20218). Motivo escrito: o clique manda 'Quero ser aprovado na PMERJ 2014!' em nome dele; leads de CBMERJ 2010 e de PMERJ 2008 foram tratados como PMERJ 2014.
- A fala da Bia nunca serve de prova do concurso, e os anos que nós oferecemos não contam (_concurso_no_texto, 20577). Motivo escrito: 'Entendi: PPRS 2026' dito por ela virava etiqueta, e a pergunta '2014 ou 2024?' empatava e apagava o concurso.
- A troca do concurso pelo cargo só no diagnóstico (pelo_cargo em _cod_do_funil, 106018). Parece diferença gratuita para _concurso_do_lead, mas foi separada porque as telas gravavam etiqueta e moviam a venda só por serem abertas.
- A edição única presumida vale só para a lista (_EDICAO_PRESUMIDA_OK, 31783). O comentário diz que o funil e os outros caminhos seguem esperando o ano; não estender à conta ao unificar.
- A régua de um cargo só (_REGUA_DO_CARGO, 20286, e _regua_de_outro_cargo, 20308). Motivo escrito: o candidato a oficial do CBMMG recebia a mínima e as questões do soldado e podia ser dispensado por elas.
- As travas da foto do boletim (_nota_da_foto_vence, 23212): só corrige nota que já existe, só boletim do mesmo concurso e ano, e avisa a equipe se a conta já fechou. Motivo escrito: 'acertei 34' virou 68 pontos quando o boletim dizia 34 pontos; e gravar por cima do 'não sei' travava o funil.
- Duas regras para a fase no histórico e na resposta (_fase_dita com resposta=True, 31647) e a pergunta no empate (_fase_fora_da_objetiva_pela_fala, 103677). 'TAF' solto responde à nossa pergunta, mas no meio da conversa pode ser fase futura ou outro concurso. O leitor único precisa manter as duas.
- A etiqueta posta por pessoa não é trocada pela regra, e na falha da leitura conta como posta por pessoa (_etiqueta_posta_por_gente, 106146). E _portao_qualificacao (94976) parece morta no app, mas o comentário e docs/areas/servidor-e-telas.md dizem que os testes a usam como régua; os testes não vieram neste pacote, então não apagar sem olhar lá.
