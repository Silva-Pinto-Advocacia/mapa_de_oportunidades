# Bia e Sentinela: decisões, o que está pronto e o que falta

Situação em 18/12/2026, de manhã. Junta três documentos:

1. **A auditoria da Bia** (AUDITORIA_ESTRATEGICA_BIA.md, 17/12).
2. **A Central de Follow-ups** (Prompt_Claude_Central_Followups_Sentinela.md, 17/12).
3. **O Sentinela como gerente comercial** (prompt de 15/12, depois que o Bruno saiu da equipe).

**Regra que vale para tudo, decidida pelo dono em 17/12:** nenhuma mudança pode gastar crédito da API da Anthropic. Isso quer dizer nenhuma chamada nova à IA e nenhuma chamada mais frequente ou maior. Só regras, consultas ao banco e dados que o sistema já guarda.

---

## 1. Decisões

### 1.1 O que vamos fazer

**Critério do diagnóstico**
- O lead se qualifica quando a nota dele, somada às questões da nossa lista que ele errou (cada uma vezes o valor da questão naquele concurso), chega à mínima.
- Não se presume nada: nem mínima, nem valor da questão (nada de "50%", nada de "2 pontos").
- Tese fraca soma igual à tese forte.
- Fora da prova objetiva, quem decide o diagnóstico é uma pessoa da equipe.
- Saber quais questões o lead errou é obrigatório no diagnóstico.

**Matéria zerada e mínima já atingida**
- O lead se qualifica, mas a lista de questões vai para ele antes de o caso passar à equipe.

**Mínima e valor da questão**
- Saem do edital pelo Radar, aplicados direto, sem clique.
- A nota de corte só entra depois das etapas do concurso.

**Ficha de cada concurso**
- Montada com o que o Radar já lê do edital.
- O Radar atualiza a ficha a cada novidade e a cada concurso novo.
- Sem pesquisa paga.

**Textos novos da Bia**, aprovados:
- o balão do qualificado, sem "cadastro de reserva";
- "Dessas questões da lista, quais você marcou errado e quais deixou em branco?";
- "Você me falou de dois concursos: X e Y. Qual deles você quer que eu analise primeiro?";
- matéria zerada: o texto manda a lista e diz que o advogado analisa a **viabilidade jurídica de entrar com a ação**.

**Os três textos do lembrete de 4 horas**, aprovados:
- falta a nota;
- recebeu a lista e falta dizer quais questões errou;
- falta o concurso.

**Lembrete "quais daquelas questões você errou"**
- Só sai para quem já recebeu a lista.
- Quem ainda não recebeu recebe a lista primeiro.

**Quem continua a conversa**
- Respostas a campanhas de nutrição: a Bia continua a conversa.
- Se ninguém responde o lead, ele entra no cartão de urgências.

**Espera do lead**
- Aos 10 minutos sem resposta, o aviso vai para o dono do lead.
- Aos 20 minutos, sobe para o Casil.
- O aviso continua no cartão do atendente até alguém responder o lead.
- O lead fica sempre com o mesmo vendedor.

**Nenhum lead some**
- Todo lead ativo aparece na Minha fila, na Central ou no cartão de urgências.

**Mais de 30 dias sem o lead falar**
- O lead vai para a Nutrição e sai dos cartões de urgência.
- Vale para todo o Comercial, inclusive para quem não tem etapa marcada.

**Desistiu da ação ou está sem dinheiro agora**
- O lead vai para a Nutrição e sai da Central.
- Exceção: quem combinou uma data futura fica na Central até essa data e mais 1 dia útil.

**Cadência das propostas**
- 1º follow-up no 1º dia útil depois da proposta.
- 2º follow-up no 3º dia útil.
- Último follow-up no 7º dia útil.
- A data combinada com o lead vale mais que a cadência.
- Proposta atrasada vira uma ação só, sem acumular toques.
- Os rascunhos são os textos do documento da Central. O vendedor revisa e envia.

**Depois do último follow-up sem resposta**
- O lead vai para a Nutrição. Não espera 30 dias.

**Blocos protegidos de follow-up**

| Vendedor | Manhã | Início da tarde | Fim da tarde |
|---|---|---|---|
| Alan | 9h–9h30 | 13h30–13h50 | 16h30–17h10 |
| Isabella | 9h30–10h | 13h50–14h10 | 17h10–17h50 |

- Durante o bloco de um vendedor, o rodízio manda os leads novos para o outro.
- Se um vendedor estiver sozinho na escala, ele continua recebendo os leads novos.

**Gerente virtual (Sentinela)**
- Sempre informa; quem decide é o Casil (descontos, exceções).
- Plano do dia às 8h.
- Resumo às 12h30.
- Fechamento às 18h, no sistema e no WhatsApp do dono.
- Modelo `fechamento_do_dia` aprovado.

**Página Gerência**
- Ocupa o lugar de Indicadores.
- Visual no estilo de Relatórios, com gráficos.
- Seletor de período.
- Funil.
- Lista "Decisões do Casil", com o link para abrir cada conversa.

**Relatórios**
- Entram os funis da Nutrição e dos Follow-ups.
- Reativação conta a primeira fala do lead em até 72 h.
- Quem pede para sair fica de fora.
- Proposta e contrato só contam depois da resposta do lead.
- Coletado é só parcela paga.

**Indicadores da recuperação, com o denominador sempre visível**
- taxa de resposta;
- conversão;
- valor recebido;
- passivo por idade e por vendedor;
- tempo de resposta aos leads novos.

**Piloto de 5 dias úteis**
- Resumo em 24/12, comparando antes e depois.

**Pagamento recusado**
- O sistema não recebe a recusa automaticamente.
- Fica um botão manual que coloca o lead como urgente (P0).
- Sem desconto e sem mensagem automática.

**Ordem do que falta** (18/12)
1. P2.4.
2. Indicadores e piloto.
3. Operação Caixa completa.
4. Prioridade 3 da auditoria.

### 1.2 O que ficou de fora

| Sugestão | Decisão |
|---|---|
| Base permanente de 200 casos de referência (auditoria, prioridade 3) | Fora agora ("não quero no momento essa base de 200 casos"). |
| Passar o lead para outro vendedor quando o dono do lead demora | Fora: o lead fica sempre com o mesmo vendedor. |
| Pausar a reativação ou a nutrição em massa quando a equipe está sobrecarregada (Central, 3.3) | Fora: as duas continuam **sem limite** de envios. |
| Limite de 2 mensagens de nutrição por mês por lead | Continua desligado. |
| Pesquisa da mínima no edital com IA e busca na web | Desligada em 17/12: gastou cerca de US$ 11 em poucas horas. Substituída pela ficha do Radar. |
| Tirar as frases de venda sem base (ex.: "centenas de posições") | Fora: o dono quer mantê-las. |
| Disparos automáticos de follow-up de proposta ao lead | Fora nesta fase: o vendedor revisa e envia o rascunho. |
| Plantão de sábado para leads qualificados na sexta à noite | Fora: ficam para segunda. |
| Exigir data de volta ao mandar para a Nutrição | Fora: a Nutrição é com um clique, e as voltas que estavam marcadas foram canceladas. |
| Tabela da OAB e limites automáticos de desconto | Fora: o Bruno decidia caso a caso, e agora decide o Casil. |
| Gerente virtual mexendo em orçamento de anúncio ou dando desconto sozinho | Fora: ele só informa e recomenda. |

---

## 2. Já está no ar

**Auditoria: prioridade 1 (estabilização)**
- Correções C1 a C7.
- Motor de diagnóstico D1 a D12, com o critério do dono.
- Lista de questões antes do formulário.
- Os quatro textos novos.
- Lead que respondeu à nutrição continua com a Bia e entra no cartão de urgências.
- Cartão "Lead sem resposta da equipe".
- Espera no mesmo vendedor, que fica no cartão até alguém responder.

**Auditoria: prioridade 2**
- P2.1: memória do lead (Ficha do caso).
- P2.3: próximo passo e quem deve responder.
- P2.5: motivos de saída.
- P2.6: perfil do lead.

**Concursos**
- Radar com mínima e valor da questão aplicados direto.
- Pesquisa paga desligada.
- Ficha de cada concurso enviada pelo Radar ao Sentinela, aplicada só quando o número é claro.

**Central de Follow-ups**
- "Nenhum lead some".
- Mais de 30 dias vai para a Nutrição.
- "Desistiu" e "sem dinheiro" vão para a Nutrição.
- Blocos protegidos e resumo das 12h30.
- Cadência das propostas, com rascunhos.
- Plano do dia e lista visíveis.
- Aba Indicadores, com "Abrir conversa".
- Relatório da Nutrição e dos Follow-ups.

**Gerente**
- Página Gerência.
- Decisões do Casil.
- Plano das 8h.
- Fechamento das 18h dentro do sistema.
- Modelo `fechamento_do_dia` enviado à Meta.

**Outros**
- Reenvio das mensagens recusadas quando faltou pagamento na Meta.
- Correção do teste antigo que travava as publicações.

---

## 3. Em andamento agora

| Item | Situação |
|---|---|
| P2.2: status do diagnóstico no CRM (pré-qualificado, completo, especial, pendente, revisão), com selo, filtro e o indicador "completos entre qualificados" (meta de 90%) | Testes finais. |
| Indicadores da recuperação, resumo do piloto em 24/12 e botão "pagamento recusado" | Testes finais, logo depois da P2.2. |
| P2.4: lembrete de 4 h pela pendência real, com a lista primeiro para quem não recebeu | Pronta e testada; entra depois dos indicadores. |

---

## 4. Esperando as tarefas atuais terminarem

1. **Ajuste do resumo do piloto:** dar ao "antes" e ao "depois" o mesmo tempo para fechar contrato. Antes de 24/12.
2. **Operação Caixa completa:**
   - metas do dia e da semana (hoje só existe a do mês);
   - separar vendido, pago no ato, parcelado e líquido depois das taxas;
   - quanto falta para a meta.
3. **Auditoria: prioridade 3** (sem a base de 200 casos):
   - medir os erros do diagnóstico, de qualificar quem não devia e de não qualificar quem devia;
   - ligar diagnóstico, validação jurídica e resultado comercial;
   - valor recebido por lead qualificado;
   - capacidade e carga de cada vendedor;
   - gerente virtual chamando o Casil só nas exceções.
4. **Conferência final** das configurações ativas no sistema.

## 5. Depende de terceiros ou de dados

- **Fechamento das 18h no WhatsApp do dono:** espera a Meta aprovar o modelo `fechamento_do_dia`.
- **Mínima e valor da questão de cada concurso:** chegam pelas fichas do Radar. O que o edital não trouxer claro aparece como "preencher à mão" no cartão do concurso.
- **Pagamento recusado automático:** precisaria de um aviso do InfinitePay ou do link de pagamento, e hoje não existe. Por enquanto vale o botão manual.
