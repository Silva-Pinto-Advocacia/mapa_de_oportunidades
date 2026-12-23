# Bia — análise consolidada para decidir (23/12/2026)

Junta três coisas: as conversas de 21 a 23/12 (263 lidas, 166 com diagnóstico), o registro interno do sistema
na mesma semana (8.728 eventos) e o código atual (commit 2cb5b2cd). Inclui a conferência do estudo externo
feito sobre o código. Nada foi alterado no sistema. Leads citados pelos 4 últimos dígitos.

## 1. Conclusão
A Bia não precisa ser refeita. O cálculo, as listas e as perguntas por fase já existem e funcionam.
Os problemas vêm de quatro pontos de coordenação, todos localizados no código:
1. A conta só é tentada na hora de enviar o formulário.
2. A fase do concurso é detectada por palavras soltas e, na dúvida, o sistema assume prova objetiva.
3. Lembretes, decisões e a regra do TAC saem por rotinas que não conferem a fase nem o concurso do lead.
4. Quando o sistema decide antes do formulário, avisa a equipe e não diz o resultado ao lead.

## 2. O estudo externo, conferido
| Achado do estudo | Conferência | Medida na semana |
|---|---|---|
| Decisão de outro concurso no 2º toque (`_decisao_do_toque2`, 35757) | Confirmado. O 3º degrau ("mesma fase") aceita qualquer decisão de prova objetiva | 17 decisões enviadas: 11 de outro concurso (TJRJ recebeu PMERJ; CBM MA, PMES e um caso de TAF receberam "LIMINAR PPRJ"), 4 do mesmo, 2 sem concurso conhecido |
| Fase detectada errada (`lista_primeiro.py`) | Confirmado nos mesmos testes. Com anúncio de objetiva, "Me eliminaram por causa da CNH", "Não fui convocado", "Faltei a prova de barra" e "Passei em tudo e nunca me chamaram" caem em objetiva; "quero saber se vou pro TAF" cai em TAF | 22 de 46 conversas de outra fase tratadas como objetiva |
| Pendência antiga vence a proteção do lembrete (`_fu_pendencia`, 25550) | Confirmado. A pendência registrada substitui a leitura da conversa | "Me manda só a sua nota?" saiu 31 vezes: 14 em prova objetiva e 17 fora dela (4 de outra fase, 11 sem fase identificada, 2 que nem eram caso de concurso) |
| TAC ligado só ao concurso (`PRAZO_RESTAURADO`, 55246) | Confirmado. Vale para PMERJ 2014 em qualquer fase, e a correção automática manda dizer "dá para entrar normalmente" | A Bia falou do TAC em 13 conversas; 4 eram de outra fase (…2144, …4683, …8789, …9889) |
| O motor de cálculo é bom | Confirmado (`decisao_da_bia` em `motor_diagnostico.py`) | — |
| O formulário pesa demais | Confirmado, e é a causa principal (item 3) | — |
| Excesso de regras distorce a resposta | Em parte. Existe, mas é menor do que parece | 684 respostas: 646 da IA e 38 fixas. 34 bateram no limite de uma reescrita e 27 viraram frase pronta (10 por só repetir, 7 por falha da IA). Travas mais acionadas: preço cedo 22, pergunta já respondida 20, pergunta repetida 19, sigla presumida 15, pergunta do lead sem resposta 15, frase proibida 13 |

### As perguntas que o estudo deixou abertas
- **Quantas vezes o motor rodou:** das 166 conversas, 62 tinham a nota. O motor rodou em 47 conversas. Em 23 havia nota e ele não rodou.
- **Resultado certo e não comunicado:** nas 65 de prova objetiva, o sistema decidiu em 24 e o lead não soube em 8.
- **Mensagens erradas: IA ou automação?** O lembrete da nota e as decisões do 2º toque são 100% automação, sem IA. Na semana saíram 158 lembretes automáticos, 75 listas fixas, 63 formulários e 36 decisões.
- **Passagens sem resposta humana:** 87 passagens à equipe nas 166; 15 sem resposta humana até o levantamento.
- **Configurações ativas:** não li a tabela de configuração (restrição de segurança desta sessão). Pelo painel: modo copiloto, horário e aviso da noite ligados, "a Bia decide" ligado.
- **Crédito da IA:** em 21/12, das 14h30 às 19h (Brasília), 88 falhas por saldo esgotado.

## 3. Por que ela não fecha o diagnóstico sozinha (65 conversas de objetiva)
| Situação | Conversas |
|---|---|
| O lead não disse a nota | 14 |
| Deu a nota e a conta nem rodou | 15 |
| A conta rodou e não decidiu (faltou mínima, lista, ano ou concurso) | 12 |
| O sistema decidiu e o lead não soube | 8 |
| O sistema decidiu e o lead soube | 16 |

- Na conversa, a conta só é chamada por `_cartao_espera_a_conta`, dentro da rotina que envia o formulário (linha 93936). Se o formulário é segurado (a Bia fez uma pergunta, a resposta não era ao lead, espera da lista), a conta não roda. Exemplo: …8080 disse 62 pontos e seis erradas, mínima 40, e não houve conta.
- A regra "PMERJ 2014 acima de 14 qualifica na hora" (`_fecha_sem_as_erradas`) só é usada depois do formulário respondido (…3700, 17 pontos, ficou esperando).
- `_conta_antes_do_cartao` avisa a equipe e não fala com o lead ("Nada ao lead", no próprio código).
- 27 leads deram a nota, receberam a lista e não disseram as erradas; 10 receberam a lista sem dar nada.

## 4. Onde discordo do estudo
- **Classificador de intenção por IA:** é uma chamada nova à IA, contra a regra de não gastar crédito. Proponho detector por regra corrigido e, na dúvida, uma pergunta única ao lead (a que o próprio estudo sugere).
- **Camada central nova:** já existe o serviço "próximo passo" (`proximo_passo.py`). Em vez de criar outra camada, proponho uma conferência única no ponto por onde tudo sai (`_enviar_wa`): fase e concurso do lead contra o tipo da mensagem.
- **Auditoria do registro antes de mexer:** está feita neste documento.
- **PMERJ 2014 com 18 pontos:** pela regra do dono já é qualificado, não "potencial".
- **Alertas de 10/20 minutos:** já existem; o que falta é a resposta da equipe.

## 5. Plano único
**Etapa 0 — parar o dano (mesmo dia)**
1. Decisão no 2º toque só do mesmo concurso e da mesma fase; sem decisão compatível, vai o texto.
2. TAC só para questão objetiva da PMERJ 2014.
3. Lembrete da nota só com fase objetiva confirmada pela conversa; pendência antiga não vence a conversa.
4. Recarga automática na Anthropic (ação do dono).

**Etapa 1 — a conta fecha na conversa**
5. A conta roda a cada mensagem, com concurso e nota, sem depender do formulário.
6. O resultado é dito ao lead com texto fixo aprovado, e só então passa à equipe.
7. Sem as erradas: se a nota mais a lista alcança a mínima, fecha e passa; as erradas viram pendência.

**Etapa 2 — a fase antes de tudo**
8. Detector de fase corrigido (separa "onde foi eliminado" de "aonde quer chegar"; inclui documento, CNH, registro, não convocação, barra).
9. Sem sinal claro: uma pergunta única, e nenhuma lista antes da resposta.
10. Fora da objetiva: perguntas da fase na conversa, sem formulário antes; lista, nota e corte bloqueados no envio.

**Etapa 3 — formulário e cadastro**
11. Formulário no fim, só com o que faltar.
12. Quatro situações separadas no cadastro: diagnóstico, financeiro, comercial e pendência.
13. Aviso no mesmo dia quando falta mínima ou lista de um concurso com lead esperando.

**Etapa 4 — enxugar (depois de estabilizar)**
14. Manual menor e sem contradições (IA honesta, balões); revisão das chaves.

**Método:** nenhuma função nova até a etapa 2 terminar. Cada correção é reexecutada nas conversas da semana antes de publicar, por regra e sem IA, com o antes e depois mostrado ao dono. Textos novos só com aprovação.

## 6. Decisões do dono
1. Fechar o diagnóstico sem as erradas quando a nota mais a lista alcança a mínima? (muda a regra de 16/12)
2. Decisão no 2º toque: só do mesmo concurso e fase, ou desligar até segunda ordem?
3. Na dúvida de fase, a Bia pode fazer a pergunta única antes de mandar qualquer lista?
4. Aprovar os textos fixos do resultado (serão apresentados antes de publicar).
