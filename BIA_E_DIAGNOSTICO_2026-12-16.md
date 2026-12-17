# A Bia e o diagnóstico: como funciona, o que erramos e o que está sendo corrigido

**Silva Pinto Advocacia · Comercial · documento de 16/12/2026**

Este documento reúne, num lugar só, tudo o que foi levantado até 16/12/2026 sobre a Bia (a IA que atende os leads no WhatsApp) e sobre o diagnóstico que ela faz. Ele tem seis partes:

1. **Como a Bia funciona hoje:** o papel dela, o caminho do lead do anúncio até a equipe, o que ela pode falar, as travas e os envios automáticos.
2. **Como funciona o diagnóstico hoje:** a conta, de onde vêm os dados, a régua de cada concurso, os resultados possíveis e os números de 03 a 16/12.
3. **Os erros que identificamos:** por tipo, com quantidade, exemplos e consequência.
4. **As soluções propostas e as decisões do dono:** o critério do diagnóstico definido em 16/12 e as demais decisões de dezembro, com as falas.
5. **O que já foi corrigido em dezembro:** por tema, com data e número da publicação.
6. **O que está em andamento e o que falta:** as correções em construção, o que aguarda decisão e como o acerto vai ser medido.

## Como ler

- **Leads** aparecem só pelos quatro últimos dígitos do telefone ("…1234"). Não há nome, telefone completo nem e-mail de lead.
- **Horários** são de Brasília.
- **"PR"** é o número de cada publicação no sistema. Serve para localizar a mudança depois.
- **"Chave"** é o interruptor de uma regra: cada comportamento novo nasce com uma chave que liga e desliga, sem precisar de nova publicação.
- As linhas **"Onde mora no sistema"** trazem nomes internos (funções, tabelas, chaves) para quem for mexer no código. Podem ser puladas na leitura.
- Onde um número é **estimativa ou amostra**, o texto diz. As avaliações de conversa (notas de 0 a 10) e a conferência dos 180 diagnósticos foram feitas por IA com critérios fixos, não por um advogado.

## Resumo em uma página

**A Bia hoje.** Ela trabalha no modo copiloto: recebe o lead, identifica o concurso, manda a lista de questões anuláveis, colhe a nota e as questões erradas, faz a conta, qualifica e passa para a equipe. Não fala preço, fora das respostas aprovadas. O modo SDR, em que ela iria até a reunião, está desligado até ficar pronto.

**O diagnóstico hoje (03 a 16/12, 324 leads).** A Bia fechou sozinha 39% dos diagnósticos; 29% foram para uma pessoa decidir; 20% eram de outra fase do concurso, em que ela não dá veredito; 8% o atendente fechou antes. Só na prova objetiva, ela fecha sozinha 49%.

**O acerto.** Na conferência de 180 diagnósticos contra o critério do dono, a Bia acertou 87 das 95 decisões que tomou sozinha (92%). Em 56 dos 85 casos que ela não decidiu, dava para decidir com o que estava na conversa.

**A nota do atendimento.** Em 14/12 a nota média das conversas da Bia foi 5,3; em 16/12, depois das correções da madrugada, 5,4. A ordem lista-formulário e a assinatura melhoraram; lembrete fora de contexto, pergunta repetida e mensagem repetida continuam.

**O critério do dono (16/12).** O lead se qualifica quando as questões da nossa lista que ele errou, somadas à nota, alcançam a mínima. Só três dados do concurso entram: a mínima, o valor do ponto daquela prova e a nossa lista. Tese fraca soma igual à forte. Saber quais questões ele errou é parte obrigatória do diagnóstico. Fora da prova objetiva, quem decide é uma pessoa.

**O que está em construção.** Duas frentes: as correções de conversa da Bia (envios automáticos pelo contexto, não perguntar de novo, lista na hora, raciocínio vazado, não-lead) e o ajuste do motor do diagnóstico ao critério do dono, com a gravação de cada decisão para medir o acerto toda semana.

**O que falta de fora do sistema.** A mínima e o valor do ponto cadastrados em todo concurso anunciado; a equipe cumprir a promessa "a especialista fala com você agora"; e as aprovações pendentes do dono, listadas na parte 6.

---

## Sumário

- [1. Como a Bia funciona hoje](#1-como-a-bia-funciona-hoje)
  - [1.1 O papel da Bia e os modos de trabalho](#11-o-papel-da-bia-e-os-modos-de-trabalho)
  - [1.2 O caminho de um lead, do anúncio até a equipe](#12-o-caminho-de-um-lead-do-anúncio-até-a-equipe)
  - [1.3 O que a Bia pode e não pode falar](#13-o-que-a-bia-pode-e-não-pode-falar)
  - [1.4 As travas que conferem a resposta, e os modelos de IA](#14-as-travas-que-conferem-a-resposta-e-os-modelos-de-ia)
  - [1.5 Os envios automáticos](#15-os-envios-automáticos)
  - [1.6 A memória do lead antigo](#16-a-memória-do-lead-antigo)
  - [1.7 Como a equipe e o dono acompanham](#17-como-a-equipe-e-o-dono-acompanham)
  - [1.8 As principais chaves que ligam e desligam cada comportamento](#18-as-principais-chaves-que-ligam-e-desligam-cada-comportamento)
- [2. Como funciona o diagnóstico hoje](#2-como-funciona-o-diagnóstico-hoje)
  - [2.1 O que é o diagnóstico e qual é a conta](#21-o-que-é-o-diagnóstico-e-qual-é-a-conta)
  - [2.2 As entradas: de onde vêm os dados do lead](#22-as-entradas-de-onde-vêm-os-dados-do-lead)
  - [2.3 A régua e o Radar](#23-a-régua-e-o-radar)
  - [2.4 Como a nota e as questões erradas são lidas](#24-como-a-nota-e-as-questões-erradas-são-lidas)
  - [2.5 Os resultados possíveis e o que cada um faz com o lead](#25-os-resultados-possíveis-e-o-que-cada-um-faz-com-o-lead)
  - [2.6 Todas as condições que hoje mandam o caso para uma pessoa](#26-todas-as-condições-que-hoje-mandam-o-caso-para-uma-pessoa)
  - [2.7 Fora da prova objetiva: como cada frente é tratada](#27-fora-da-prova-objetiva-como-cada-frente-é-tratada)
  - [2.8 A desqualificação: quem pode, a fila "Para revisar" e os 14 dias](#28-a-desqualificação-quem-pode-a-fila-para-revisar-e-os-14-dias)
  - [2.9 Os números de 03 a 16/12/2026](#29-os-números-de-03-a-16122026)
  - [2.10 Onde a Bia pode errar sem perceber](#210-onde-a-bia-pode-errar-sem-perceber)
  - [2.11 O que o sistema não grava hoje e impede medir o acerto](#211-o-que-o-sistema-não-grava-hoje-e-impede-medir-o-acerto)
- [3. Os erros que identificamos](#3-os-erros-que-identificamos)
  - [As sete medições usadas nesta seção](#as-sete-medições-usadas-nesta-seção)
  - [3.1 Erros de conversa da Bia](#31-erros-de-conversa-da-bia)
  - [3.2 Erros dos envios automáticos](#32-erros-dos-envios-automáticos)
  - [3.3 Erros do diagnóstico](#33-erros-do-diagnóstico)
  - [3.4 Erros do formulário](#34-erros-do-formulário)
  - [3.5 Erros na passagem e na equipe](#35-erros-na-passagem-e-na-equipe)
  - [3.6 Erros do sistema em volta](#36-erros-do-sistema-em-volta)
  - [3.7 Tabela-resumo](#37-tabela-resumo)
- [4. As soluções propostas e as decisões do dono](#4-as-soluções-propostas-e-as-decisões-do-dono)
  - [4.1 O critério do diagnóstico definido pelo dono em 16/12/2026](#41-o-critério-do-diagnóstico-definido-pelo-dono-em-16122026)
  - [4.2 As demais decisões de dezembro, por tema](#42-as-demais-decisões-de-dezembro-por-tema)
  - [4.3 As soluções propostas para cada grupo de erro](#43-as-soluções-propostas-para-cada-grupo-de-erro)
  - [4.4 A estimativa de nota e o que falta para chegar perto de 10](#44-a-estimativa-de-nota-e-o-que-falta-para-chegar-perto-de-10)
  - [4.5 O que continua aguardando resposta do dono](#45-o-que-continua-aguardando-resposta-do-dono)
- [5. O que já foi corrigido (dezembro de 2026)](#5-o-que-já-foi-corrigido-dezembro-de-2026)
  - [5.1 Bia: conversa](#51-bia-conversa)
  - [5.2 Bia: diagnóstico e leitura](#52-bia-diagnóstico-e-leitura)
  - [5.3 Formulário e lista de questões](#53-formulário-e-lista-de-questões)
  - [5.4 Follow-ups, lembretes e madrugada](#54-follow-ups-lembretes-e-madrugada)
  - [5.5 Reativação e nutrição](#55-reativação-e-nutrição)
  - [5.6 Passagem, cartão de urgências e espera](#56-passagem-cartão-de-urgências-e-espera)
  - [5.7 Central de Follow-ups e plano do dia](#57-central-de-follow-ups-e-plano-do-dia)
  - [5.8 Checklist](#58-checklist)
  - [5.9 Gerente virtual e supervisão da Bia](#59-gerente-virtual-e-supervisão-da-bia)
  - [5.10 Inbox e avisos](#510-inbox-e-avisos)
  - [5.11 Correções de 16/12/2026](#511-correções-de-16122026)
- [6. O que está em andamento e o que falta](#6-o-que-está-em-andamento-e-o-que-falta)
  - [6.1 Em construção: as correções de conversa da Bia (itens C1 a C7)](#61-em-construção-as-correções-de-conversa-da-bia-itens-c1-a-c7)
  - [6.2 Em construção: o motor do diagnóstico pelo critério do dono (itens D1 a D12)](#62-em-construção-o-motor-do-diagnóstico-pelo-critério-do-dono-itens-d1-a-d12)
  - [6.3 Publicado em 16/12/2026](#63-publicado-em-16122026)
  - [6.4 O plano do dia de 17/12 e os leads sem resposta](#64-o-plano-do-dia-de-1712-e-os-leads-sem-resposta)
  - [6.5 O que aguarda decisão ou aprovação do dono](#65-o-que-aguarda-decisão-ou-aprovação-do-dono)
  - [6.6 O que depende de cadastro e da equipe](#66-o-que-depende-de-cadastro-e-da-equipe)
  - [6.7 Como o acerto vai ser medido daqui em diante](#67-como-o-acerto-vai-ser-medido-daqui-em-diante)
  - [6.8 O que vem depois](#68-o-que-vem-depois)

---

## 1. Como a Bia funciona hoje

Esta seção descreve a Bia como ela está escrita no sistema em 16/12/2026: o que ela faz, em que ordem, o que ela pode dizer, o que confere cada resposta antes de sair, o que sai sozinho e como a equipe e o dono acompanham.

Dois avisos de leitura, para o texto não prometer mais do que a fonte dá:

- **"Padrão" quer dizer o que o sistema faz quando ninguém gravou o contrário.** Quase todo comportamento da Bia tem uma chave de liga e desliga (a lista está no item 1.8). O que está descrito aqui é o padrão escrito no código e na documentação interna. O valor gravado hoje na configuração de produção não foi consultado para este documento.
- **Várias regras são de 15 e 16/12/2026.** Elas estão no código. Onde a documentação interna diz que um texto ainda espera a aprovação do dono, isso está marcado no próprio item.

Alguns termos aparecem o tempo todo e ficam explicados aqui, uma vez:

- **Lead:** a pessoa que chamou o escritório no WhatsApp, quase sempre depois de clicar num anúncio.
- **SDR:** a pessoa do Comercial que recebe o lead depois da Bia e conduz a conversa até a proposta. No dia a dia a Bia chama essa pessoa de "a especialista".
- **Rodízio:** a fila que decide qual pessoa do Comercial recebe cada lead. Desde 30/11/2026 o rodízio do Comercial tem só o Alan e a Isabella.
- **Radar:** o cadastro de concursos do escritório. Cada concurso tem um cartão com os dados da prova.
- **Régua:** os dados do concurso que a conta usa (a nota mínima de aprovação, quantas questões têm fundamento para anulação, quanto vale cada uma).
- **Lista (ou atalho):** a lista de questões passíveis de anulação de um concurso, guardada no sistema e editável pela equipe. É o texto que a Bia manda ao lead.
- **Janela de 24 horas:** o WhatsApp só deixa mandar texto livre a quem escreveu nas últimas 24 horas. Passado esse prazo, só sai "modelo".
- **Meta:** a empresa dona do WhatsApp. É ela que aprova os modelos, cobra as mensagens e pode recusar um envio.
- **Modelo:** mensagem pré-aprovada pela Meta, a única que pode ser enviada com a janela de 24 horas fechada. Na fala do dia a dia, e em algumas falas do dono citadas aqui, aparece como "template".
- **Balão:** cada mensagem separada que aparece na tela do WhatsApp. Uma resposta pode sair em um balão ou em vários.
- **Toque:** cada mensagem de follow-up que o sistema manda sozinho a quem parou de responder ("o toque de 4 horas" é a mensagem que sai depois de 4 horas de silêncio).
- **Chamado:** o aviso que o sistema abre para uma pessoa da equipe assumir uma conversa.
- **Etapa:** a coluna do funil em que o lead está (Novo, Formulário enviado, Qualificado pela Bia, Proposta apresentada e assim por diante).

### 1.1 O papel da Bia e os modos de trabalho

**O papel**

A Bia é a assistente virtual que atende no WhatsApp do escritório quem chega pelos anúncios. O trabalho dela, hoje, é um só: **receber o lead, entender o caso, fazer o diagnóstico (a conta que diz se há caso) e entregar o lead pronto para uma pessoa do Comercial.** Ela não apresenta proposta, não negocia e não fecha contrato. A regra escrita pelo dono em 17/10/2026 é: "As propostas não são enviadas automaticamente no modo copiloto."

A frase que resume o desenho, registrada em 14/10/2026: a Bia diagnostica e passa; daí em diante a conversa é de gente, e o sistema ajuda a equipe com o que a equipe esquece.

Uma regra vale para todos os modos e para todas as economias de custo feitas desde outubro: **economia que cala a Bia é prejuízo.** Nenhum caminho deixa o lead sem resposta sem abrir um chamado para uma pessoa.

**Os modos**

A Bia tem um "modo da casa", escolhido pelo dono, e o relógio decide o resto.

| Modo | Quando vale | O que a Bia faz | Situação hoje |
|---|---|---|---|
| Copiloto | Segunda a sexta, das 9h às 18h | Recebe, faz o diagnóstico e passa à equipe. Não diz preço, não manda proposta, não oferece reunião presencial e não se apresenta como pessoa | É o modo da casa desde 15/10/2026 |
| Contenção | Fora do horário da equipe (noites, fins de semana) | Acolhe, responde dúvida, conduz o diagnóstico e segura o lead até a equipe voltar. Ninguém é chamado de madrugada: os avisos ficam guardados e saem às 9h | Ligado |
| Madrugada sem IA | Da meia-noite às 6h, todos os dias | Um aviso fixo por noite e a retomada às 8h | Ligado |
| SDR | Só se o dono ligar | A Bia conduz a conversa inteira como "a especialista", segue o roteiro de vendas e leva o lead até a reunião | Desligado |
| Funil completo ("modo fim de semana") | Nunca | A Bia conduzia até os honorários | Desativado em definitivo em 27/10/2026: o botão saiu e o sistema responde sempre "desligado" |
| Livre | Só com o horário da Bia desligado | Comportamento antigo, igual a qualquer hora | Não é o padrão |

**O copiloto, que é o modo de hoje**

No copiloto a Bia fala sozinha enquanto o diagnóstico está aberto: a lista de questões, as erradas, o formulário, a nota, o motivo da eliminação. Quando o diagnóstico fecha, ela passa o lead à equipe (item 1.2, passos 9 e 10).

Depois da passagem valem duas regras, nesta ordem:

1. **Enquanto ninguém da equipe escreveu, a Bia continua respondendo** o que o lead perguntar, sem dar veredito novo, sem preço e sem dizer "vou consultar". É a "espera da equipe": o lead não fica falando sozinho.
2. **Depois que uma pessoa da equipe escreve, a Bia se cala** naquela conversa. Ela só volta quando alguém clica no botão "Bia Copiloto". Decisão do dono de 10/10/2026: "Bia cala, botões ficam". Antes disso a Bia chegava a falar por cima da atendente.

Os dois botões da tela da conversa:

- **"Bia Copiloto":** devolve a conversa à Bia no modo copiloto. Está liberado para toda a equipe.
- **"Bia SDR":** devolve a conversa e fixa o modo SDR só naquele lead. Fica restrito à gestão. Desde 15/12/2026, se o lead já está em proposta, reunião, negociação, contrato ou venda, o botão avisa quem clicou e não envia nada: o roteiro de início de conversa não volta para quem já passou dele.

**O SDR, que está desligado**

O modo SDR nasceu em 16/09/2026, quando o escritório ficou sem a pessoa da função. Nele a Bia se apresenta como a especialista, cumpre o roteiro de vendas (autoridade, histórico, dor, prova) e conduz até a reunião. O dono desligou o SDR da casa em 15/10/2026. Na ocasião, 219 conversas continuavam presas ao SDR antigo e foram soltas de uma vez. O registro da decisão diz que o SDR "não volta, mas fica disponível". Em 15/12/2026 o dono reafirmou, ao tratar da reativação: "O modo SDR [...] a gente só vai implantá-lo quando ele estiver redondinho".

Por segurança, o modo SDR só liga com um "sim" gravado. Configuração apagada, valor estranho ou banco de dados fora do ar valem "desligado".

A agenda automática também está pausada desde 28/09/2026, depois de uma lead que combinou 12h aparecer às 15h. Hoje, nos pontos em que a Bia marcaria reunião, ela chama a pessoa responsável para marcar e manda ao lead um recado curto (no máximo uma vez a cada 6 horas) de que a equipe vai passar os horários.

**A contenção fora do horário**

Das 18h às 9h e nos fins de semana, a Bia continua atendendo com inteligência artificial, mas com outro papel: conter, não vender. Ela acolhe, responde a dúvida técnica com o que sabe do concurso, conduz o diagnóstico e diz quando a equipe volta ("hoje, a partir das 9h", "amanhã, a partir das 9h", "na segunda-feira, a partir das 9h"). A passagem para a pessoa, o alerta e o aviso ficam guardados e aparecem às 9h do próximo dia útil.

**A madrugada e a retomada das 8h**

Da meia-noite às 6h não há inteligência artificial. O lead que escreve recebe **um aviso fixo por noite**:

> "Oi! Nossa equipe não está online agora. Às 8h da manhã eu volto aqui e te damos toda atenção na análise do seu caso."

Às 8h a Bia responde cada um desses leads, lendo tudo o que foi mandado de madrugada, com a instrução de cumprir a promessa e não repetir o aviso. Três cuidados em volta disso:

- Quem já recebeu o aviso e escreve de novo antes das 8h não recebe outra resposta até a retomada. Há uma hora de folga depois das 8h para a retomada dar conta da fila; passada a folga, o atendimento comum responde, para ninguém ficar calado até o dia seguinte.
- Desde 11/12/2026, enquanto a retomada está pendente, **nada automático cobra o lead**: nem o follow-up, nem o lembrete do formulário, nem o lembrete da pergunta do diagnóstico. O defeito visto no registro: aviso às 2h15, e às 8h em ponto, um minuto antes da retomada, saíram o toque de 4 horas, a marca "nunca respondeu" e o arquivamento.
- A janela (0h às 6h) e a hora da retomada (8h) podem ser trocadas sem publicar versão nova.

Fica pendente de decisão do dono, segundo a documentação: a retomada que falha não chama ninguém nem tenta de novo sozinha.

Onde mora no sistema: `_modo_da_bia`, `_modo_sdr_config`, `_funil_completo`, `_horario_comercial_agora`, `_na_espera_da_equipe`, `_devolver_para_bia`, `_chamar_sdr_para_agendar`, `TEXTO_NOITE`, `ADENDO_CONTENCAO`, `ADENDO_NOITE_RETOMA`, `_noite_segura`, `_noite_estado`; tabela `sp_noite`.

### 1.2 O caminho de um lead, do anúncio até a equipe

O caminho abaixo é o do caso mais comum: candidato eliminado na prova objetiva, que chegou por um anúncio de questões passíveis de anulação. As outras fases (teste físico, exame médico, heteroidentificação, investigação social, discursiva, aprovado que espera a nomeação) têm perguntas próprias e são tratadas na seção do diagnóstico.

**Passo 1. A chegada**

O lead clica no anúncio e escreve. Três coisas acontecem na hora:

- **Ele ganha um responsável.** O sistema atribui o lead a uma pessoa do rodízio, esteja ela on-line ou não. A ordem do dono de 15/10/2026: "TEM QUE SEMPRE ATRIBUIR A UM SDR, esteja online ou não". Estar on-line é preferência, nunca filtro, e só conta ativa entra em qualquer escolha automática.
- **A Bia responde**, no modo da hora (copiloto, contenção ou o aviso da madrugada).
- **O sistema confere se aquilo é mesmo fala de lead.** Há quatro saídas antes de qualquer diagnóstico:

| Quem chegou | O que a Bia faz |
|---|---|
| Quem claramente não é candidato (fornecedor, engano, "nunca fiz concurso", propaganda) | Manda uma mensagem curta e educada, sem formulário. O lead vai para a fila "Para revisar"; a Bia não o desqualifica sozinha |
| Cliente atual ("já sou cliente", "como está o meu processo?") | Não recebe mensagem da Bia nem formulário: vai direto a uma pessoa |
| Resposta automática de outro WhatsApp (a saudação de outra empresa que volta quando um modelo nosso chega lá) | Fica sem resposta, com registro. Regra de 15/12/2026 |
| Cliente que pede reembolso, estorno ou cancelamento | A Bia não pergunta nada do funil; a conversa vai a uma pessoa com o motivo "pedido financeiro de cliente". Quem só pergunta em hipótese ("se eu perder tem reembolso?") é lead tirando dúvida e segue com a Bia. Regra de 15/12/2026 |

Essas regras são conservadoras de propósito: qualquer sinal de prova (eliminado, nota, edital, questão, teste físico, recurso) mantém o fluxo normal. Na dúvida, é lead.

**Passo 2. O concurso identificado pelo anúncio**

Quando o lead ainda não disse de que concurso é, **vale o concurso do anúncio em que ele clicou**, a não ser que ele diga outro. Se a resposta da Bia troca o estado ou a corporação do anúncio, ela é devolvida para ser reescrita, com aviso.

O motivo é a auditoria dos anúncios do Maranhão (leads de 10 a 15/12/2026): a Bia trocou PM do Maranhão por PM do Mato Grosso e pediu a nota do Corpo de Bombeiros a quem era da Polícia Militar. Na mesma auditoria entrou a leitura da sigla escrita de qualquer jeito ("PM - MA", "Pm ma", "Polícia Militar do Maranhão").

**Passo 3. A lista de questões antes do formulário**

Regra de 15/12/2026. Se o concurso é conhecido, tem lista cadastrada e não há sinal de que o caso é de outra fase, **a primeira resposta da Bia já é a lista de questões passíveis de anulação**, seguida da pergunta fixa:

> "Confere no seu caderno: quais dessas você errou? E qual foi a sua nota na objetiva? Se o seu caso for de outra etapa (TAF, heteroidentificação, exames ou investigação social), me conta qual que eu sigo por ela."

Como o sistema decide se manda a lista:

| Situação | O que acontece |
|---|---|
| O anúncio fala de questões ou da prova objetiva | É objetiva: a lista vai direto |
| A fala do lead cita teste físico, heteroidentificação, exames, investigação social, títulos, discursiva ou nomeação | Sem lista: segue o roteiro daquela fase |
| Nenhum sinal ("boa tarde"), concurso conhecido e com lista | A lista vai; a própria pergunta já oferece a saída para quem é de outra fase |
| Concurso desconhecido | A Bia pergunta o concurso, como antes |

Detalhes da regra:

- A lista não é mandada duas vezes, a não ser que o lead peça.
- Revisão de 16/12/2026: se a primeira fala do lead já traz uma pergunta que a lista não responde, ou a nota, a Bia responde primeiro e a lista vai logo depois, na mesma mensagem. Se ele já disse quais errou, a lista nem vai.
- O formulário só sai depois de o lead responder (quais errou, a nota) ou depois de duas trocas de mensagem sem isso.

Por que mudou: na auditoria do Maranhão, o formulário travou 12 de 17 leads (é uma amostra, não o total do escritório), e a Bia segurava a lista prometida no anúncio para cobrar o formulário antes; um lead pediu a lista três vezes.

Situação: a chave está ligada no código. A documentação da área registra como pendente a aprovação dos textos pelo dono, e avisa que o concurso cuja lista só existe no manual da Bia (sem lista cadastrada no sistema) segue o caminho antigo.

**Passo 4. A conferência das erradas**

O lead responde quais questões errou. A Bia lê isso com regras escritas, conferindo contra a lista:

- Ela lê **todas as falas desde que a lista foi enviada**, e não só a última mensagem. O lead costuma mandar "8, 13, 14" em um balão, "Q51" em outro e "Sim" depois. Uma correção vale a última versão.
- **Questão fora da lista não soma na conta e nunca deixa a Bia dispensar o lead.** O caso vai para uma pessoa decidir.
- **Questão dita com dúvida** ("acho que", "possivelmente") também não fecha a conta sozinha.
- Antes de qualquer conclusão de que não há caso, a Bia repete o que entendeu e pergunta "é isso mesmo?". Só o "sim" confirma.
- Se o lead manda a foto do resultado, do boletim ou do cartão-resposta, ou um PDF, o sistema lê o documento e transforma em texto (item 1.4). A nota do print responde "qual foi a sua nota?" e as questões marcadas como erradas respondem "quais você errou?". **Nada é deduzido:** o cartão só com as marcações não diz o que ele errou, porque o escritório não tem o gabarito cadastrado.
- Se a resposta chega depois de o lead já ter sido passado à equipe, ela ainda entra na conta. Regra do dono de 20/10/2026, depois de um lead (…7638) que mandou as questões erradas quase quatro dias depois da passagem e ficou com o cartão dizendo "sem dados": "a bia deveria ter inserido no diagnóstico as questões que ele errou". Hoje o cartão da pessoa responsável lê a resposta por até 14 dias depois da passagem, refaz a conta e avisa quem cuida do lead. A Bia só retoma a conversa com o lead nas primeiras 48 horas; depois disso, ou com gente já na conversa, a mudança fica só no cartão: nada vai ao lead, ninguém é dispensado e a etapa não muda.

**Passo 5. O formulário de qualificação, já preenchido**

O formulário é um cartão que abre dentro do próprio WhatsApp. Desde 10 e 11/12/2026 ele funciona assim:

- **Conversa primeiro, formulário depois.** Quando a lista não se aplica (concurso desconhecido, por exemplo), a Bia faz pelo menos três trocas de mensagem antes do cartão, perguntando nesta ordem o que faltar: "Me conta: qual concurso você fez e o que aconteceu?", "Entendi. Em qual fase você foi eliminado?", "E você lembra a sua nota?". Na quinta troca o cartão sai de qualquer jeito.
- **O cartão vai pré-preenchido** com o que o lead já contou, só com o que o sistema leu com segurança. A frase que o apresenta: "Já anotei o que você me contou. Para o Dr. Casil analisar o seu caso, só preciso que você confira e complete este formulário. Ele já vai preenchido com o que você me disse."
- **São 6 perguntas.** E-mail, renda e profissão ficaram opcionais, no fim. A lista de concursos do formulário vem dos cartões ativos do Radar e é republicada sozinha quando muda (no máximo uma vez por hora). Há um campo livre "Concurso não está na lista? Digite aqui".
- **A caixa das novidades** vem marcada: quem desmarca não recebe os avisos do concurso (item 1.5).
- **A frase do formulário nunca vai sozinha.** Regra do dono de 15/10/2026, depois de um lead que perguntou sobre as questões e recebeu só o formulário "jogado": "É preciso que a bia sempre contextualize antes de enviar o formulário." A Bia responde ao que ele disse e só então apresenta o formulário. De 01 a 15/10 o sistema contou 13 trocas da resposta inteira pela frase do formulário e outras 27 vezes em que a própria IA mandou só a frase.
- **O formulário não trava a conversa.** Se o lead diz que não chegou, que não abre ou prefere responder por escrito, a Bia segue pela conversa ("Sem problema, vamos por aqui mesmo.") e a conta roda com o que ele disser. "Manda de novo" reenvia o cartão, uma vez a cada 24 horas; o segundo pedido chama uma pessoa. Quem ignorou o cartão não o recebe de novo, a não ser que peça.
- **Quem não recebe o cartão:** cliente, lead na etapa Cliente e quem fala claramente em nome de outra pessoa.
- **Alerta interno "Travou no formulário":** o lead escreveu depois do cartão e não preencheu em 30 minutos. O alerta some se ele preenche, se uma pessoa responde ou quando o diagnóstico fecha.

A base da mudança foi um estudo de 15 dias com 315 cartões: 66% foram preenchidos; quem recebeu o cartão com menos de 2 minutos de conversa preencheu 61%, com 2 a 10 minutos, 75%, e quem só tinha dito "oi", 30%.

**Passo 6. A conta**

Com a nota e as questões erradas na mão, o sistema faz a conta. A lógica, em termos simples:

- **O alcance do lead** é a nota dele mais os pontos das questões da lista que ele errou.
- **Quanto vale cada questão anulada** sai da regra da banca, escrita no código, e não de um cálculo da IA. Em prova de certo ou errado do Cebraspe: mais 2 pontos na questão que ele errou, mais 1 na que deixou em branco, zero na que acertou. Em múltipla escolha: o peso da questão. Regra de 15/12/2026, porque na auditoria do Maranhão a conta saiu de dois jeitos (mais 1 numa conversa, mais 2 em outra). Sem saber quais ele errou, a IA não faz conta. E quando a regra de pontos daquela prova não está cadastrada, a IA é proibida de dizer quanto vale cada anulada: se o lead perguntar, a resposta é que o especialista confere a conta com ele, pela regra da banca.
- **A linha que decide é a nota mínima de aprovação do edital**, nunca a nota de corte das vagas. O dono: "não temos a nota de corte da PMES. Mas temos a nota mínima para ser aprovado".
- **Concurso sem a nota mínima cadastrada** não fica esperando: desde 16/10/2026 a Bia usa a mínima presumida de 50% da prova como referência.

A conta tem três saídas principais: **qualificado** (a conta fecha), **sem caso** (nem com todas as questões da lista ele chega à mínima) e **depende** (falta um dado, há questão fora da lista ou dúvida): neste último quem decide é uma pessoa.

Um ponto que mudou em 13/11/2026 e precisa ficar claro: **a Bia não desqualifica ninguém sozinha.** Quando ela concluiria "sem caso", ou quando o lead some, ele vai para a fila "Para revisar · a Bia ia desqualificar", e uma pessoa decide entre "Desqualificar" e "Assumir". O lead recebe só a frase de passagem ("Obrigada por me contar…"), nunca a despedida. A linha que ninguém olha expira em 14 dias e aí recebe a desqualificação que a Bia teria gravado, sem mensagem ao lead. O motivo: a Bia desqualificava leads novos em cerca de 4 horas sem ninguém ter falado com eles, e um deles respondeu "Nota 45" depois de desqualificado.

**Passo 7. O veredito ao lead**

Quando a conta fecha, o lead recebe **uma mensagem só**, em três parágrafos curtos: a conta (a nota, a mínima, o que cada questão anulada soma), o otimismo com a urgência, e "Ou seja: …" com o próximo passo. Se a equipe cadastrou um depoimento do mesmo concurso (ou da mesma fase), ele entra no meio: "Um caso como o seu: …" com o link. Sem depoimento cadastrado, não entra nada: o sistema não inventa caso.

A formulação é sempre "Fiz a análise preliminar do seu caso". Nunca é promessa de aprovação.

**Passo 8. A pergunta do investimento**

Só ouve a pergunta do investimento quem **marcou renda baixa no formulário** (as faixas "Sem renda no momento" ou "Até R$ 1.600"; nos formulários antigos, "desempregado" ou "1 salário mínimo") **e teve veredito positivo**. Quem não tem caso nunca ouve preço. A ordem foi definida pelo dono: diagnóstico, veredito positivo e só então o investimento.

O texto, com os ajustes pedidos pelo dono em 16/11/2026, vai num balão só: "R$ 1.500 à vista ou 12x de R$ 149.", a frase "É um valor fechado: sem porcentagem no final e sem cobrança surpresa." e a pergunta "Se sim, seria no cartão ou no Pix?".

Como a resposta é lida, sem IA:

| Resposta do lead | Como o sistema entende |
|---|---|
| "Pix", "no cartão", "só parcelado no Pix" | É o sim, com a forma de pagamento |
| "Sim" | É o sim, sem a forma. Ninguém pergunta a forma de novo |
| "Não tenho cartão, seria no Pix" | Sim, no Pix (o "não" é do cartão) |
| "No Pix, mas só dia 10" | Sim com condição: o resto da frase é lido pela regra de sempre |
| "No cartão é muito juros", "tem juros?" | Não é escolha: a conversa segue |
| "Não tenho condição, só se fosse no cartão" | Ambíguo: a Bia reformula a pergunta, não dispensa |
| "Não tenho condição", "nem no cartão nem no Pix" | Não. O caso fica marcado como "caso forte parado por renda", nunca como "sem caso" |

Essa pergunta é **critério de qualificação do dono, não proposta**. A resposta vai para quem atende numa nota interna ("Investimento mínimo (Bia): … forma de pagamento: no Pix.") e aparece no cartão do lead.

Existe uma variação preparada e **desligada**: a Bia não falar o investimento antes de uma pessoa assumir. Ela foi ligada e desligada no mesmo dia, 04/12/2026, por ordem do dono: "A Bia não vai passar preço [...] não pedi para mudar a nossa metodologia de atendimento".

**Passo 9. A passagem à equipe, com aviso e cartão de urgência**

Quando o diagnóstico fecha a favor (ou quando falta algo que só uma pessoa resolve), a Bia passa o lead. Na passagem acontece tudo isto:

- **O lead ouve o fecho.** No veredito da prova objetiva é a versão curta, no fim do próprio balão: "A especialista fala com você por aqui agora, com a estratégia e os próximos passos." Nos outros casos, a versão longa: "Vou te passar agora para a nossa especialista, que conduz esses casos — ela te explica a estratégia e os próximos passos aqui mesmo. Enquanto ela não chega, eu fico por aqui para qualquer dúvida."
- **A promessa de tempo é honesta** (regra de 10/12/2026): "agora" e "em instantes" só saem se há alguém do Comercial on-line. Sem ninguém, no horário, a Bia diz "ainda hoje"; a menos de uma hora das 18h ou em feriado, "no próximo horário de atendimento, amanhã cedo". A revisão de 30 dias que motivou a regra achou, depois do "agora", 17 minutos de mediana de espera e 35 de 172 casos acima de uma hora.
- **O lead muda de etapa** para "Qualificado pela Bia", a primeira coluna da pessoa do Comercial.
- **Uma pessoa do rodízio fica responsável**, se ainda não havia ninguém da equipe.
- **A pessoa recebe o aviso** "A Bia passou um lead para você". Ordem do dono de 15/10/2026: "TEM QUE ABRIR AVISO PARA A SDR". O aviso existe em todos os modos e também com a janela de 24 horas fechada (nesse caso o texto diz que é preciso mandar um modelo). **Só uma pessoa apaga o aviso**: a fala seguinte da Bia não o apaga.
- **O lead entra no cartão de urgências**, com o selo "Esperando a especialista", mesmo que a última fala seja da Bia.
- **A pessoa encontra o trabalho pronto.** No topo do painel do lead há o bloco "Diagnóstico pronto": concurso e cargo, nota, nota mínima, as questões, a conta, o veredito, o que a Bia já perguntou e ele já respondeu ("não repita") e o próximo passo. O motivo, medido em 04/12/2026 numa amostra: em 54 de 64 diagnósticos o lead ouviu a mesma pergunta mais de uma vez, e em 25 de 53 a pessoa refez o diagnóstico da Bia.
- **A primeira mensagem já vem sugerida.** Desde 16/11/2026 ("A abertura pronta para o atendente eu achei muito interessante", disse o dono), quem abre a conversa de um lead passado pela Bia, que ainda não recebeu mensagem de gente, encontra na caixa de texto uma abertura montada sem IA, só com o que a ficha tem: a apresentação de quem atende, o caso dele (a nota e a distância da mínima, ou a fase em que foi eliminado) e uma pergunta de abertura. Ela é editável e nunca é enviada sozinha. Não fala de recurso, de valor nem de ligação, e some quando a primeira mensagem de uma pessoa sai.
- **Quem assume o lead de um colega vê o resumo de passagem** (16/11/2026): um cartão de leitura, sem IA, com o caso, o andamento, a proposta já feita, o que está pendente e quem é o responsável atual.
- **Corre um prazo de 15 minutos úteis** até a primeira mensagem de uma pessoa. Vencido, aparece o selo de atraso na fila e sobe um chamado para o responsável pela equipe.

Sobre o "pop-up": desde 10/12/2026, a pedido da equipe e com aprovação do dono, os avisos pessoais não abrem mais sozinhos por cima da tela. Eles esperam na aba "Responder" e no sininho, com a contagem. Só o aviso de contrato assinado sem venda lançada abre sozinho. O cartão de urgências não mudou, e os chamados continuam existindo e contando o tempo da mesma forma.

A passagem também acontece **pelo silêncio**: se o lead fica 30 minutos sem responder a uma pergunta do diagnóstico (inclusive a do investimento), ele vai para a pessoa com a conta feita até ali no cartão.

Há ainda as passagens por pedido do lead: quem pede uma pessoa, quem pergunta o preço antes do diagnóstico (item 1.3) e quem manda algo que a Bia não resolve. Desde 18/10/2026, na maioria desses casos o sistema **chama a pessoa sem calar a Bia**: numa simulação, uma regra que pausava a Bia deixou uma lead 22 horas sem resposta.

**Passo 10. Quando ninguém responde: a escalada da espera**

Regra de 10/12/2026, a primeira da revisão da Bia que o dono mandou fazer ("Comece pelo item 1 da Bia"). Vale para o lead que espera a pessoa prometida e ainda não recebeu mensagem de gente:

| Tempo de espera | O que o sistema faz |
|---|---|
| Na hora da passagem | O lead já aparece no cartão de urgências com o selo "Esperando a especialista", na frente dos avisos de prazo e de novidade. Quem nos escreveu e espera resposta continua vindo antes |
| 10 minutos de atendimento | Chamado "Lead esperando a especialista" para **outra** pessoa do Comercial que esteja on-line (nunca quem já foi chamado nem o dono do lead) |
| 10 minutos depois (ou aos 20, sem ninguém on-line) | Chamado para o responsável pela equipe. Como o gerente comercial saiu em 15/12/2026, sem responsável ativo esse nível vai para o dono |
| Fora do horário | Nada sobe |

Cada nível sobe uma vez por espera. A escalada é encerrada quando uma pessoa responde ao lead ou quando o chamado é visto por quem o recebeu. Os avisos de prazo, de novidade e de sinal de compra não sobem por esse caminho.

Enquanto espera, o lead continua sendo atendido pela Bia nas dúvidas. Se ele escreve depois da passagem, recebe uma vez: "O seu caso já está com a nossa especialista, e ela fala com você aqui mesmo. Se tiver alguma dúvida enquanto isso, é só me chamar."

Há uma rede separada para o lead que escreveu e ficou sem resposta de quem cuida dele (o "socorro"). Desde 02/12/2026, por ordem do dono ("Quando a Bia pede socorro, vai para um dos 2 SDR, ou caso a gente tenha outro número de SDRs, vai por sorteio para um dos SDR"), o socorro é sorteado entre as pessoas ativas do rodízio do Comercial, nunca para quem está sendo socorrido; sem ninguém ativo no rodízio, vai ao responsável pela equipe.

Dois ajustes de 11/12/2026 tiraram alarmes falsos do cartão:

- **Não é espera quando a última a escrever foi a pessoa da equipe.** Em 11/12, 22 dos 43 leads escalados tinham a especialista por último. O dono: "o card de urgências está vermelho, indicando que alguns leads não receberam atendimento do especialista, porém ao clicar [...] o lead realmente recebeu sim". Um reparo fechou os chamados indevidos de 16 leads.
- **O "ok, obrigado" depois da resposta da pessoa não conta como lead esperando.** A lista é fechada (ok, obrigado, valeu, joinha, figurinha). Qualquer pergunta, áudio, foto ou arquivo volta a contar.

Onde mora no sistema: `_atribuir_novo_lead`, `_saida_nao_lead`, `_fala_que_nao_e_de_lead`, `_financeiro_para_gente`, `app/services/lista_primeiro.py` (`TXT_LISTA_PERGUNTA`), `_lista_primeiro_no_laco`, `_concurso_do_anuncio_que_vale`, `app/services/form_conversa.py` (T1 a T9), `_form_prefill`, `_flow_qualif_json`, `_falas_desde_a_lista`, `erradas_do_lead`, `motor_diagnostico.decisao_da_bia`, `_adendo_da_conta_da_banca`, `_dispensa_para_revisar` e a tabela `sp_revisar_desq`, `_qualificado_pela_bia`, `_prova_social_do_veredito`, `_virada_ou_renda`, `_funil_renda_resposta`, `_fecho_diagnostico`, `_promessa_da_equipe`, `_atribuir_na_passagem`, `_passada_prazo_sdr`, `_passada_escalar_espera` (chamado `bia-espera`), `_gente_falou_por_ultimo`, `_ok_nao_e_espera`, `MSG_ESPERA_SDR`, `app/services/diagnostico_pronto.py`.

### 1.3 O que a Bia pode e não pode falar

**Preço**

A regra geral do copiloto: **a Bia não diz preço, não apresenta proposta, não fala de planos e não negocia.** Isso vale para as respostas escritas pela IA e é conferido por travas (item 1.4). O que existe sobre dinheiro são textos fixos, em situações definidas:

| Situação | O que a Bia faz |
|---|---|
| Renda baixa no formulário e veredito positivo | Faz a pergunta do investimento mínimo (R$ 1.500 à vista ou 12x de R$ 149), descrita no passo 8. É critério de qualificação, não proposta |
| O lead pergunta o preço antes do diagnóstico | Responde o texto fixo abaixo, **aciona de verdade a pessoa responsável** (chamado) e põe o lead no cartão de urgências com o motivo "pediu valor antes do diagnóstico". Uma vez por conversa. Regra de 15/12/2026 |
| O lead pergunta o preço pela segunda vez | Não diz valor, mas também não adia com "antes disso, me conta…" nem faz pergunta de conexão. Diz que quem está atendendo já passa os valores, e a equipe é chamada |
| "Tem que pagar adiantado ou só se ganhar?" | Responde o texto fixo abaixo, na frente da resposta, numa mensagem só. Regra de 15/12/2026 |
| O lead cuja conta só alcança o cadastro de reserva responde "sim" à pergunta sobre recorrer assim mesmo | "Que ótima decisão! Já passei o seu caso para a nossa especialista: é ela quem te apresenta as condições do trabalho, aqui mesmo pela conversa." Sem preço, sem promessa e sem prazo; a pessoa responsável recebe o aviso para mandar a proposta. Regra de 17/10/2026. A documentação do diagnóstico registra que, no copiloto, a Bia hoje diz o resultado da reserva e passa à equipe sem fazer essa pergunta; o texto vale para os caminhos em que a pergunta ainda é feita |

Os dois textos fixos de 15/12/2026, que a documentação marca como pendentes de aprovação do dono:

> "{nome}, o especialista que vai cuidar do seu caso já foi acionado e fala com você em breve sobre os valores. Para ele já chegar com a resposta certa, me ajuda com urgência: confere no seu caderno quais dessas questões você errou e qual foi a sua nota."

> "Os honorários do escritório, na maioria dos casos, são pagos no início, porque o trabalho começa na hora: conferência das questões, prazos e o recurso ou a ação. Para caber no seu orçamento, dá para parcelar em até 12x no cartão de crédito. O valor certo para o seu caso o especialista te passa junto com a estratégia."

Quando uma pessoa da equipe apresenta valores por texto (parcela com número, juros, desconto, forma de pagamento com condição), o sistema entende que houve proposta e move o lead para "Proposta apresentada". A pergunta do investimento mínimo, sozinha, não conta como proposta.

**As respostas fixas**

Boa parte do que o lead lê em momentos delicados não é escrita pela IA na hora: é texto fixo. Isso garante que a frase seja sempre a mesma. As principais, além das já citadas:

| Momento | Texto | Origem |
|---|---|---|
| "Estou falando com IA?" | "Sou a assistente virtual do escritório; uma pessoa da equipe acompanha o seu caso." | Regra de 14/10/2026. Quem responde é o sistema, não a IA |
| O lead pede uma pessoa | "Claro! Vou te passar agora para o especialista da nossa equipe, que segue com você por aqui mesmo. Enquanto ele não chega, se tiver qualquer dúvida é só me perguntar que eu te respondo." | Texto fixo; o sistema passa a conversa |
| A resposta da IA foi barrada e não há o que mandar | "Vou pedir para a especialista te responder em instantes." (fora do horário: "…te responder" com quando a equipe volta) | Texto do dono, decisão de 10/10/2026. Sai junto com um chamado |
| O lead quer adiar ("amanhã te retorno") | "Entendo! Só um ponto importante antes: o principal requisito da medida que buscamos é a urgência — quanto mais tempo passa, mais fraco fica o pedido. Por isso não dá para deixar esfriar: vou te passar agora para a especialista dar sequência com você." | Texto fixo |
| Quem não é lead | "Aqui é o atendimento do Escritório Silva Pinto Advocacia para candidatos de concursos públicos. Se você foi eliminado em algum concurso, me conta que eu te ajudo. Se não era isso, sem problema, obrigada pelo contato!" | Pedido do dono de 16/11/2026 |
| O lead pede as questões antes do formulário | "Temos várias questões passíveis de anulação, já vou te enviar. Mas antes de qualquer coisa eu quero entender…" | Frase ditada pelo dono em 15/10/2026 |
| Formulário recebido | "Recebi as suas respostas. Já estou analisando o seu caso." | Textos T1 a T9, aprovados pelo dono em 10/12/2026 |

A regra do dono para texto novo é: frase nova que chega ao lead só vai ao ar depois de ele aprovar. É por isso que as travas de 15 e 16/12 mandam a IA reescrever em vez de criar frases prontas novas.

**Promessas e afirmações**

O que a Bia não diz:

- **Promessa de resultado:** "garantido", "praticamente", "boas chances", "altas chances", "com certeza você volta ao concurso", "na sua exata situação". A promessa negada passa ("não é garantido"), e explicar com honestidade do que a chance depende continua valendo. Há uma exceção escrita pelo dono: na tese do prazo para concurso antigo, a frase "nem todo juiz aceita, mas temos boas chances" é permitida.
- **Promessa de voltar:** "já te retorno", "vou confirmar com a equipe", "nossa equipe está fechando a análise", "levantamento em andamento". Ninguém volta com essa resposta e o lead fica parado. Em vez disso a Bia segue o diagnóstico na mesma mensagem.
- **Fato sem fonte:** lei, artigo, súmula ou número de processo que não esteja na base; número de corte, vagas, convocados ou data que não veio da ficha, do Radar ou da conversa; e o TAC (termo de ajustamento de conduta), que é fato só da PMERJ 2014.
- **Negar que é máquina.** A resposta "sou eu mesma, aqui da equipe, sem robô nenhum" foi proibida pelo dono em 21/09/2026: é mentira ao lead.
- **Oferecer sala ou reunião presencial, ou escrever como se fosse uma pessoa da equipe.** Vale no copiloto e na contenção.
- **Ligar a explicação ao tamanho do valor**, o que o lead lê como "vou pagar mais caro pelo que você vai me contar".
- **Perguntar ao lead como é a prova** (regra permanente do dono de 21/10/2026).
- **Repetir o mesmo argumento.** "12 anos, 22 estados" e "relatório técnico" valem uma vez por conversa.

**A assinatura da Bia**

Toda mensagem da Bia sai com o nome na primeira linha, no mesmo formato das atendentes: a linha "\*Bia\*:" (que o WhatsApp mostra como **Bia:** em negrito) e, embaixo, o texto. O número do escritório é um só e várias pessoas atendem; a assinatura mostra ao lead quem fala.

Há uma regra do dono, de 23/09/2026, que muda o nome: **depois que uma pessoa da equipe conversou com o lead e a conversa é devolvida à Bia, a Bia continua assinando com o nome daquela pessoa**, "para que o cliente não tenha a sensação de que foi devolvida para a Bia e que ele está sendo atendido por mais de uma pessoa". Só muda se outra pessoa assumir. Se a conta dessa pessoa foi desativada, vale o nome do responsável atual do lead; sem responsável com conta no cadastro, a Bia assina como Bia. Essa regra é tratada como intocável nas revisões: nenhum corte de custo mexeu nela.

Isso não contradiz a proibição de "escrever como pessoa da equipe" do item anterior. A proibição olha o texto que a IA escreve (ela não pode dizer "aqui é a Fulana" nem "sou a advogada"); a assinatura é posta pelo sistema, por ordem do dono. E a pergunta "estou falando com IA?" continua tendo a resposta honesta do sistema.

Os envios em massa (nutrição, reativação, modelos aprovados) saem sem assinatura.

Onde mora no sistema: `_assinar`, `_nome_assinatura`, `FALA_IA_HONESTA`, `FALA_PEDIU_HUMANO`, `FRASE_TETO_HORARIO`, `FRASE_TETO_FORA`, `FALA_ADIAMENTO`, `TEXTO_NAO_LEAD`, `PONTE_DA_LISTA`, `TXT_PRECO_ANTES_DO_DIAGNOSTICO`, `TXT_PAGO_ANTES`, `MSG_RESERVA_SIM_COPILOTO`, `_acionar_pelo_preco`, `motor_diagnostico.frases_proibidas`, `app/services/proposta_por_texto.py`.

### 1.4 As travas que conferem a resposta, e os modelos de IA

**Como uma resposta é conferida**

Toda resposta que a IA escreve passa por uma sequência de conferências antes de chegar ao lead. O molde é o mesmo para todas:

1. A IA escreve a resposta.
2. As travas leem o texto. São regras escritas, não outra IA.
3. Se uma trava acusa, a resposta **não sai**. A IA recebe um aviso interno dizendo o que estava errado e escreve de novo.
4. Se a segunda versão também é barrada, sai o **corte** (a resposta sem a frase problemática, desde que sobre texto suficiente e que ainda conduza a conversa) ou, sem corte que preste, a **frase pronta** ("Vou pedir para a especialista te responder em instantes.") **com um chamado para uma pessoa**.
5. Logo antes do envio, o sistema confere se uma pessoa da equipe escreveu enquanto a IA pensava. Se escreveu, a resposta da Bia não sai.

**O limite de reescritas**

Decisão do dono de 10/10/2026: **no máximo uma reescrita por mensagem do lead, somando todas as travas.** Antes cada trava tinha direito a duas, e uma única mensagem chegava a custar de 3 a 9 gerações (cada geração é uma resposta inteira escrita pela IA, e paga, mesmo quando não é enviada); no pior caso registrado, foram 9 gerações e nada enviado, com a Bia pausada no fim. Hoje todo desfecho manda alguma coisa, libera a conversa ou chama gente. Nenhum termina em silêncio.

**As travas principais**

| Trava | O que ela barra | Se persistir depois da reescrita | Desde |
|---|---|---|---|
| Responder primeiro | O lead fez uma pergunta direta e a resposta abre com outra pergunta, só pede dado ou fala de outra coisa. A primeira frase tem de responder a ele | A resposta sai como veio (o defeito é o que falta, e nenhum corte resolve) | 15/12/2026 |
| Não reconfirmar | "Preciso confirmar", "antes de eu fechar isso", "só para confirmar" sobre um dado que ele já disse com clareza (nota, pontos, ano, fase). Só vale perguntar com conflito de verdade: dois números diferentes para a mesma coisa | Sai o corte sem a frase; sem corte, como veio | 15/12/2026 |
| Fato inventado | Promessa de resultado; lei, artigo, súmula ou processo sem base; TAC fora da PMERJ 2014; número de corte, vagas, convocados ou data sem fonte | Sai o corte; sem corte, a frase pronta com chamado | 16/12/2026 |
| Conexão na hora certa | Pergunta de conexão (histórico, dor, desejo) com pergunta do lead pendente ou com o preço pedido; histórico mais de uma vez, ou depois de ele ver preço; duas perguntas emocionais na mesma mensagem; pergunta emocional colada na frase do formulário | Sai o corte sem a pergunta; sem corte, como veio | 15/12/2026 |
| Lead decidido | Quem já disse "quero contratar", "pode mandar o contrato", "o que eu preciso fazer?" não volta a ouvir perguntas de dor e histórico | Igual à anterior | 15/12/2026 |
| Frases proibidas | Promessa antes da conta, "levantamento em andamento", oferta de sala presencial, escrever como pessoa da equipe | Corte ou frase pronta com chamado | 14/10/2026 |
| Dinheiro | Valor dito ou assunto de preço puxado pela IA fora da pergunta do investimento | Corte ou frase pronta com chamado | anterior a 10/10/2026 |
| Formulário sem contexto | A frase do formulário sozinha, sem resposta ao que ele disse | Entra a frase de ponte antes do formulário | 15/10/2026 |
| Nega ser máquina | "Sou eu mesma, sem robô nenhum" | A resposta não sai; vai a frase pronta com chamado | 21/09/2026 |
| Só repete | A resposta só repete o que a Bia já disse | Frase pronta com chamado, sem calar a Bia | 18/10/2026 no copiloto; 15/12/2026 no modo SDR |

Os casos que deram origem às três mais novas:

- **Responder primeiro e não reconfirmar** vieram do lead …6618. Ele escreveu que fez 19 pontos e que, com 3 pontos de História, voltaria ao certame. A Bia respondeu "Antes de eu fechar isso, preciso confirmar um dado: esses 19 são a sua nota oficial…". Ele perguntou se precisava entrar com ação judicial, repetiu a conta, e a pergunta ficou sem resposta.
- **Fato inventado** veio da avaliação das conversas de 14/12/2026, que contou cerca de 25 respostas com fato inventado (é a contagem da avaliação, sobre as conversas daquele dia). A trava é conservadora de propósito: na dúvida, a resposta passa.
- **Conexão na hora certa** veio da releitura de 303 momentos do roteiro de vendas (14/12/2026): a pergunta de conexão com uma pergunta do lead pendente atrapalhou 18 de 19 vezes; a pergunta de histórico ("há quanto tempo você estuda?") ajudou 3 vezes e atrapalhou 19; a pergunta de dor sobre o caso ajudou 7 e atrapalhou 1.

Há travas mais antigas no mesmo molde, que seguem valendo: sigla de concurso errada, prescrição, anúncio de passagem, oferta de agenda, "zerar não elimina", reversão, cartão-resposta e adiamento. O "zerar" nunca tem corte: o manual manda passar a uma pessoa.

Outras proteções que não são travas de texto:

- **A resposta sai em uma mensagem só** (desde 04/11/2026), porque a Meta passou a cobrar cada mensagem. Em outubro foram 16.468 mensagens do escritório, 8.380 delas da Bia. Só a resposta acima de 3.500 caracteres é dividida. O formulário continua saindo à parte.
- **O "ok" que não pede resposta não vai à IA.** Obrigado, joinha, figurinha e reação a uma fala nossa que não perguntava nada ficam sem resposta, por uma lista fechada. Na dúvida é fala: "sim", "certo", "?" e cumprimento seguem para a IA.
- **Quem já saiu do Comercial** (desqualificado, perdido, arquivado, outro setor) tem duas respostas de IA por dia. Passado o teto, abre-se um chamado por dia.
- **Dez respostas sem a etapa mudar** chamam uma pessoa (a Bia "em círculos"), e a Bia segue respondendo.
- **O documento enviado pelo lead é dado, nunca comando.** O que está escrito numa foto ou num PDF não dá ordem à Bia.

**Os modelos de IA usados em cada tipo de atendimento**

Quem escolhe o modelo é uma regra escrita, nunca uma IA classificando a mensagem.

| Tipo de atendimento | Modelo | Reserva se falhar |
|---|---|---|
| Recepção: antes de o formulário sair, lead na etapa "Novo", primeira versão da resposta | Haiku 5.5 (o mais barato; a documentação registra cerca de 1/20 do preço do Sonnet) | Sonnet 5.5 |
| Fase do diagnóstico: do formulário respondido (ou das erradas e da nota colhidas) até o veredito e a passagem | Opus 5.5 (o mais forte) | Sonnet 5.5, uma vez |
| Segunda opinião em todo "sem caso", que só pode salvar o lead | Opus 5.5 | não se aplica |
| O resto: a fala depois da passagem, os botões "Bia Copiloto" e "Bia sugerir", a reescrita depois de uma trava na recepção | Sonnet 5.5 | Sonnet 5 |
| Leitura de foto e PDF do lead | Haiku 5.5 | Sonnet 5.5 |
| Assistente interno da equipe (o que explica regra e monta frase para a atendente revisar) | Haiku 5.5 | Sonnet 5 |
| Aviso da madrugada, lembretes, follow-ups, respostas fixas, memória do lead antigo, leitura da resposta do investimento | Sem IA: texto fixo e regra escrita | não se aplica |

Histórico curto das escolhas, todas do dono: o Haiku na recepção é de 10/10/2026 ("Haiku em turnos simples da Bia, por regra"); o Opus fazendo a fase do diagnóstico é de 15 e 16/10/2026 (ele faz, não confere o trabalho de outro); em 01/12/2026 começou um teste de 15 dias com outro modelo na fase do diagnóstico, que o dono encerrou em 06/12 ("Pode voltar para o Opus"), junto com a troca do Sonnet 5 pelo Sonnet 5.5 no resto ("Use o Sonnet 5.5").

A leitura de foto e PDF tem limites próprios: imagem JPEG, PNG ou WEBP e PDF, até 8 MB e 10 páginas, no máximo 300 leituras por dia e 8 por lead por dia. Só é lida a conversa que está com a Bia; com gente escrevendo, cliente ou Jurídico, não lê.

Onde mora no sistema: `_atender_um`, `_cabe_reescrita`, `_saida_do_teto`, `_frase_pronta_e_chamado`, `_gente_escreveu_desde`, `_pergunta_sem_resposta`, `_reconfirmacao_sem_conflito`, `app/services/fato_inventado.py`, `_lead_decidido`, `AVISO_*` e `ADENDO_*`, `_um_balao_so`, `_sem_fala`, `_sem_avanco_chama_gente`, `_modelos_da_recepcao`, `_modelos_do_diagnostico`, `MODELO_RECEPCAO`, `MODELO_DIAGNOSTICO`, `ANTHROPIC_MODELOS`, `app/services/leitura_midia.py`; tabelas `sp_bia_log`, `sp_ia_uso`.

### 1.5 Os envios automáticos

"Envio automático" é toda mensagem que sai sem o lead ter acabado de escrever. O princípio que organiza o assunto é o custo: desde 01/10/2026 a Meta cobra também a mensagem de atendimento dentro da janela de 24 horas, e a documentação de 16/11/2026 registra que passou a cobrar toda mensagem enviada. Por isso a regra é o mínimo de mensagens possível, e várias sequências antigas foram desligadas.

Resumo do que existe:

| Envio | Quando sai | Para quem | Situação |
|---|---|---|---|
| Follow-up de 4 horas | 4 horas depois da última fala do lead, dentro da janela de 24 horas | Lead que parou de responder à Bia | Ligado desde 20/10/2026 |
| Toques de 30 minutos e de 20 horas | — | — | Desligados (são consumidos em silêncio) |
| Modelos pagos dos dias 2, 5 e 8 | — | — | Desligados |
| Lembretes do formulário | 30 minutos e 4 horas depois do cartão | Quem recebeu o formulário e não preencheu | Ligado |
| Retomada das 8h | Às 8h | Quem escreveu de madrugada e recebeu o aviso | Ligado |
| Toque que venceu de noite | Na manhã seguinte | Lead cujo toque caiu entre 21h e 8h | Ligado desde 15/12/2026 |
| Lembrete de reunião | Às 8h do dia da reunião | Quem tem reunião marcada | Ligado, um só por reunião (decisão de 05/11/2026) |
| Sequência de 3 toques (dias 1, 4 e 10) | Às 10h, em dia útil | Lead com proposta que parou | Desligada por padrão desde 26/11/2026 |
| Reativação de 14/12 | Dias úteis, das 9h às 18h, até 28/12/2026 | Leads parados | Ligada, com data para acabar |
| Nutrição (post e prazo do concurso) | Das 8h às 21h, quando o dono envia | Leads do concurso marcado | Ligada; o envio é decidido por gente |

**O follow-up de 4 horas**

Em 10/10/2026 o dono desligou todos os follow-ups automáticos, menos os de reunião, para a equipe fazer à mão. Em 20/10/2026, com a saída das pessoas que fariam isso, ele religou **só o toque de 4 horas**. O texto depende de onde o lead parou. Para quem recebeu o formulário e não respondeu, por exemplo: "Enquanto o formulário não vem, eu não consigo dizer se a sua conta fecha: é ele que me dá a nota e o concurso. Se travou em alguma pergunta, me diz qual que eu te ajudo por aqui."

O que mudou em 15 e 16/12/2026:

- **O toque é segurado, sem mandar nada, em três casos:** quando o lead espera a equipe que a Bia prometeu; quando há uma pergunta dele sem resposta; e quando ele não é candidato. Ligado.
- **O toque no contexto:** em vez do texto genérico, o toque de 4 horas leria o que o lead já disse e pediria só a próxima informação que falta (a nota, as questões erradas ou o concurso). **Está desligado**, esperando o dono aprovar os três textos novos. A avaliação de 14/12/2026 contou 13 toques de 4 horas fora de contexto, como "Só preciso da sua nota para fechar a conta" para quem só tinha dito o "Olá!" do anúncio.
- **O toque enxerga além das conversas mais recentes.** A rotina só lia as 750 conversas com mensagem mais nova. Em 14 e 15/12, com a reativação e a nutrição mandando cerca de mil modelos em quatro horas, o lead que ouviu a recepção e ficou calado saía da lista antes de o toque vencer, sem registro nenhum.
- **O "Olá" solto de uma pessoa da equipe, ou a atribuição em que ninguém escreveu, não cala mais a sequência.** Fala com conteúdo continua calando.

Quando a sequência termina sem resposta, o lead não é desqualificado pela Bia: vai para a fila "Para revisar". E, desde 15/12/2026, quem tem a nota e o concurso na conversa, com a conta fechando, não é arquivado como "não preencheu o formulário".

Há ainda a **janela grátis do anúncio**: quem veio de anúncio há menos de 72 horas e foi respondido em até 24 horas do clique pode receber o toque de 20 horas, e um toque de 48 horas apenas como modelo aprovado na categoria de utilidade (nunca como texto livre, porque com 48 horas de silêncio a janela de 24 horas já fechou e a Meta aceita o texto mas não entrega). A documentação de 05/11/2026 registra que o modelo desse toque nasceu na categoria de marketing: enquanto a Meta o mantiver assim, o toque de 48 horas não sai.

**Os lembretes do formulário**

Para quem recebeu o cartão e não preencheu, sem ninguém da equipe na conversa:

- **Aos 30 minutos:** "Seu formulário já está preenchido com o que você me contou. É só conferir e enviar, aqui em cima."
- **Às 4 horas:** "Se preferir, me responde por aqui mesmo: qual foi o concurso, o ano da prova e a sua nota? Eu sigo com a análise pela conversa."

Regras em volta: no máximo dois toques em 24 horas; nada das 21h às 8h; dois toques nunca a menos de 2 horas um do outro; sempre texto livre dentro da janela de 24 horas, nunca modelo pago. Se o lead escreve, a contagem recomeça; se preenche, para. Quem diz que já preencheu não é cobrado de novo; quem pediu tempo ("estou no trabalho") espera. Com a regra antiga (que volta se a chave da conversa antes do formulário for desligada), eram três lembretes, o último às 9h da manhã seguinte.

Um defeito consertado em 17/11/2026 explica parte do desenho: leads que respondiam logo depois do cartão (entre eles …2041, …0053, …7357, …8600, …9576 e …2042) tinham a resposta da Bia gerada, paga e engolida pela trava do formulário, três vezes seguidas, até a frase pronta sair e a equipe ser chamada. Hoje o sistema verifica antes de gerar se a resposta sairia; se não sairia, não gasta a IA.

**O toque que vence de noite e a retomada das 8h**

São duas coisas diferentes que acontecem de manhã:

- **A retomada das 8h** é a resposta da Bia a quem escreveu de madrugada (item 1.1). Enquanto ela está pendente, os outros envios esperam.
- **O toque que vence no silêncio da noite** (das 21h às 8h) sai na manhã seguinte. Antes, o toque de 4 horas que vencia às 22h era simplesmente pulado como "vencido" perto da meia-noite; a auditoria do Maranhão listou oito leads nessa situação. Se dois toques venceram durante a noite, só o mais recente sai, às 8h.

**A reativação de 14/12**

Pedido do dono em 14/12/2026: "veja todos os casos que estão parados e provoque a Bia para reativar esses casos... inclusive com o envio de mensagem de templates se for preciso." Como funciona:

- **Quem entra:** leads do Comercial com conversa nos 30 dias anteriores e sem fala de ninguém há 24 horas. O levantamento feito na hora contou 637. Desde 15/12, quem parou depois de 14/12 também entra, passadas as 24 horas de silêncio.
- **Quem fica fora:** cliente, desqualificado, perdido, quem aguarda assinatura, quem está na nutrição, Jurídico, contato pessoal, quem pediu para não receber, quem nunca escreveu, quem tem reunião marcada, quem já está na sequência de 3 toques, quem não é lead, quem pediu reembolso, o contato que bloqueou o número do escritório e, para quem parou depois de 14/12, a conversa que está com uma pessoa da equipe (em atendimento ou com proposta).
- **O que o lead recebe:** o primeiro modelo aprovado da "retomada do caso", ou o seguinte que ele ainda não recebeu, sempre na ordem.
- **O que acontece depois:** a conversa volta para a Bia **no modo copiloto**. O dono, em 15/12/2026: "quem veio da reativação tem que ir também para o modo copiloto".
- **Quando roda:** de segunda a sexta, das 9h às 18h, em dia útil, com uma rodada a cada 5 minutos. Não há teto por dia: o dono pediu em 14/12 "Não quero nenhuma limitação para reativação". A única trava é a Meta recusando por falta de pagamento da conta.
- **Quando acaba:** em 28/12/2026. Depois disso nada mais sai por esse caminho.

A reativação de 14/12 não é o mesmo que o "disparo em massa", a tela em que uma pessoa da gestão escolhe o público e manda um modelo à mão. Para esse disparo vale outra regra, de 10/12/2026: só entra o lead qualificado ("Disparos segmentados: reativação só para leads qualificados. Nos últimos disparos veio muito lead desqualificado", pediu a equipe, com aprovação do dono). O desqualificado só entra se quem dispara marcar a caixa "Incluir desqualificados", e isso fica registrado.

Na noite de 14/12/2026, das 17h às 22h, a Meta recusou mensagens por falta de pagamento da conta. O dono mandou reenviar ("Corrija e reenvie agora."), e o sistema fez um reenvio único: o texto livre só para quem ainda estava na janela de 24 horas, e o modelo da retomada a qualquer hora.

**A nutrição e a regra dos 30 dias**

A nutrição é o envio de novidades do concurso (um post do escritório, um prazo que se aproxima) a quem já é lead daquele concurso. Ela não é a Bia falando, mas toca a Bia em quatro pontos:

1. **Quem recebe.** Desde 03/12/2026, por decisão do dono ("Não quero todos esses limites. Só os que já são clientes e os que não querem receber"), recebe todo lead do concurso marcado, menos o cliente e quem pediu para não receber. O mesmo post nunca vai duas vezes à mesma pessoa, o envio é só das 8h às 21h e, desde 14/12/2026, quem já recebeu 2 mensagens de nutrição em 7 dias fica de fora, a não ser que o dono marque a caixa para enviar mesmo assim.
2. **A autorização no formulário.** A caixa "Novidades do meu concurso / Quero receber pelo WhatsApp" vem marcada no formulário da Bia. Quem desmarca não recebe.
3. **Quem recebe a nutrição não entra na fila nem no cartão de urgências, a não ser que responda.** Regra do dono de 27/11/2026. Quando o lead responde, a conversa sobe e o chamado "Respondeu à novidade" vai para quem cuida dele.
4. **A regra dos 30 dias.** Pedido do dono em 15/12/2026: "na central de follow ups, preciso que todos os leads com mais de 30 dias sejam movidos automaticamente para a nutrição". O lead do Comercial que está numa etapa da Central de Follow-ups e passou mais de 30 dias sem mensagem vai sozinho para a etapa Nutrição, como se alguém tivesse clicado o botão. Nada é enviado a ele, e ele só volta se escrever. Em 16/12/2026 o dono ajustou o relógio: conta a última fala **do lead**, e não a nossa ("Passou mais de 30 dias sem responder, sai da central de follow-ups e entra na nutrição"). Assim, os follow-ups da equipe sem resposta não seguram o lead na Central. A varredura roda uma vez por hora. Quem está no meio da reativação espera até 28/12, para não perder os toques que faltam.

Onde mora no sistema: `_passada_followup`, `_fu_so_reuniao` (chave `bia_followup_so_reuniao_2010`), `FU_POR_ETAPA`, `_fu_segura_fora_de_contexto`, `FU_CONTEXTO`, `_fu_alem_da_lista`, `_fu_atraso`, `_janela_gratis_do_anuncio`, `_passada_lembrete_form`, `_form_engoliria`, `_passada_reuniao`, `_passada_fu6`, `_passada_reativacao`, `_reativa_um` (marca `reativacao_1412`), `_reenvio_131042`, `_post_aviso_leads`, `_passada_nutri30`, `_nutri30_um`; tabelas `sp_post_aviso_envio`, `sp_nutri`.

### 1.6 A memória do lead antigo

Pedido do dono em 10/12/2026: "é muito importante que a gente releia as conversas do lead que já tem conversa conosco quando ele manda mensagem, ou quando eu clico no BIA modo SDR […] para que a gente não fique pedindo formulário ou fazendo perguntas que ele já respondeu anteriormente."

O defeito era este: a IA lia os últimos 60 balões da conversa, e as regras que procuram a nota liam só os últimos 20. No lead que voltava semanas depois, a nota dita lá atrás virava "não informada", e a Bia perguntava tudo de novo.

Desde 11/12/2026 a memória funciona assim:

- **Quando ela é montada.** Em dois momentos: quando o lead volta a escrever depois de mais de 48 horas de silêncio, tendo conversado antes; e quando uma pessoa da equipe devolve a conversa à Bia por um dos botões, havendo conversa anterior.
- **O que ela faz.** O sistema relê até 500 balões da conversa, uma vez só, com as mesmas regras escritas de sempre, e guarda na ficha do lead o que encontrou: o concurso, a nota, a fase, as questões erradas, a resposta do investimento, e até 10 falas dele que a IA já não alcança.
- **Custo.** Zero de IA: é só leitura por regra.
- **Quem usa.** O resumo de fatos que a Bia recebe, o estado do diagnóstico, a lista do que falta perguntar antes do formulário e a conta.
- **Cada fato pertence à prova em que foi dito.** Se a conversa tem duas siglas, dois anos de prova, "outro concurso" ou "agora fiz…", a nota, a fase e o ano ficam de fora da memória (as falas vão, para a Bia ler). O que o lead disser depois e desmentir o guardado sai da ficha.
- **O formulário respondido vale.** Se a ficha mostra o formulário respondido, a Bia não pede de novo. Para quem ignorou o cartão, a lista vai sem a frase do formulário.
- **Nada disso é texto ao lead.** A memória muda o que a Bia sabe, não o que ela anuncia.
- **Quando não se aplica:** lead novo, conversa em andamento sem clique de ninguém, ou leitura que falhou. Nesses casos vale o comportamento de antes.

Ficam pendentes de decisão do dono, segundo a documentação: usar a nota da memória para fazer a conta de verdade; apagar a ficha inteira quando um contato é excluído; e um resumo da conversa antiga feito por IA.

Onde mora no sistema: `_memoria_gatilho`, `_memoria_do_lead` (campo `memoria_lead` na ficha), `_bloco_fatos`, `_estado_do_diagnostico`, `_form_conversa_falta`, `_memoria_na_conta`, `_memoria_conferida`, `ADENDO_MEMORIA_DO_LEAD`; chaves `bia_memoria_do_lead` e `bia_memoria_lista_sem_form`.

### 1.7 Como a equipe e o dono acompanham

**O cartão de urgências**

É o cartão que fica no topo da lista de conversas, na tela de atendimento. Ele substituiu, em 16 e 17/10/2026, a faixa vermelha e os avisos de tela cheia com som, que o dono mandou tirar ("Temos que parar com aqueles pop-ups gigantes. Eles estão atrapalhando o comercial.").

- **Quem aparece.** O lead com alerta aberto, o lead sem responsável, o lead que escreveu e passou de 5 minutos sem resposta, e o lead que espera a especialista prometida.
- **A ordem**, definida pelo dono em 16/10/2026: primeiro quem falou por último e está sem a nossa resposta, do que espera há mais tempo ("Lead que está aguardando resposta nossa é sempre prioridade"). Só depois, quem não nos respondeu. Entre os qualificados, a prioridade A, B ou C desempata: caso mais forte, renda e sinais de interesse somam pontos. Dados de saúde, deficiência e raça nunca entram nessa conta.
- **Quem vê.** Todos do departamento veem todos os urgentes; o dono vê todo o Comercial (decisão do dono de 22/10/2026). Desde 27/11/2026, o lead de quem está olhando aparece destacado com o selo "SEU" (ou "SUA VEZ", quando o lead não tem responsável e a vez do rodízio é dela). O pedido do dono: "Todos veem todos os leads no card de urgências, mas colocamos algo mais chamativo quando for um lead daquele atendente."
- **O botão "Já vi"** tira só aquele lead do cartão de quem clicou, por 5 minutos. Não dá nada por resolvido.
- **O que tira o lead do cartão:** alguém responder.
- **Motivos novos no cartão:** "pediu valor antes do diagnóstico" (15/12/2026) e "contrato assinado, lance a venda" (10/12/2026).

**Os avisos pessoais e a fila do dia**

O cartão do topo tem abas: **Responder** (com o selo de quantos leads são "seus"), **Promessas**, **Follow-up** e **Revisar**. Os avisos pessoais (passagem da Bia, prazo vencido, sinal de compra, pedido de preço) esperam na aba Responder e no sininho. A aba Revisar é a fila "Para revisar · a Bia ia desqualificar", com os botões "Desqualificar" e "Assumir".

Na ficha do lead a pessoa vê três relógios: quanto tempo a Bia levou para responder, quanto tempo levou o primeiro toque humano depois da passagem (com o alerta vermelho depois de 15 minutos) e há quanto tempo ele está sem resposta. Quando faltam menos de 6 horas para a janela de 24 horas fechar, aparece o selo "janela fecha em …".

**A Central de Follow-ups**

É a tela que organiza o trabalho manual de retomar leads com a janela de 24 horas fechada. Nasceu em 26/11/2026 como "retomadas" e ganhou o nome atual em 04/12/2026, a pedido do dono. Regra de ouro: **nada sai sozinho pela Central.** Ela sugere o lead, o motivo e a mensagem; a pessoa envia pelo WhatsApp Web.

- **Quem entra:** leads do Comercial qualificados ou adiante, com a janela fechada, fora cliente, Jurídico, arquivado e quem tem follow-up agendado.
- **Os marcos:** 1, 3 e 7 dias úteis depois da última fala do lead. Depois do terceiro sem resposta, a sugestão é a Nutrição.
- **Os grupos, por motivo:** aceitou e não pagou (no topo), disse sim e falta o contrato, data combinada que chegou, pergunta de preço sem resposta de gente, promessa nossa vencida, resgate, proposta sem resposta, qualificado que nunca teve gente na conversa.
- **A mensagem pronta** é texto fixo do escritório, aprovado pelo dono em 04/12/2026, editável. Nenhum texto cita valor, promete resultado ou oferece condição fora da tabela.
- **O conta-gotas:** cada pessoa recebe no máximo 8 leads novos por dia útil nos grupos novos, para a fila não virar uma avalanche.
- **As abas:** Minha fila, Feitas e Indicadores (só gestão). Nos indicadores há a taxa de resposta por motivo e o bloco "Recuperadas", com os contratos de quem teve proposta e follow-up antes de fechar.
- **Antes de marcar um lead como perdido por silêncio**, a tela avisa se faltam tentativas de retomada (o padrão são 3) e pede confirmação. Não trava ninguém.

**O gerente comercial virtual: plano do dia, fechamento e Decisões do Casil**

O gerente comercial saiu em 15/12/2026. As decisões que eram dele (desconto, honorário mínimo, condição especial, exceções) passaram ao dono, e o sistema ganhou três peças para apoiar isso. Nenhuma delas manda mensagem a lead.

- **O plano do dia, às 8h.** Em dia de atendimento, cada vendedor recebe até 10 itens tirados da Central de Follow-ups, na ordem: aceitou e não pagou, disse sim, data de hoje, preço, retorno nosso, proposta, qualificado, resgate. Cada item traz o motivo, o porquê, a objeção e a próxima ação. O item conta como feito quando uma pessoa fala com o lead depois do plano. Cada item tem os botões "Acertou" e "Errou" (desde 15/12/2026), que alimentam a taxa de acerto da semana mostrada no fechamento das 18h. Desde 16/12/2026 o plano aparece em cartão compacto, e a gestão pode ver a prévia do plano do dia seguinte, montada com a fila daquele momento e sem gravar nada ("me dê o plano do dia de amanhã pra eu ver e ajustar", pediu o dono). Se a Central de Follow-ups falha às 8h, o plano não sai vazio: o sistema tenta de novo 5 minutos depois.
- **O fechamento do dia, às 18h.** Um resumo com os contratos do dia (o vendido), as parcelas recebidas (o registrado), leads novos, propostas, leads que escreveram e ficaram sem resposta, quanto do plano cada vendedor cumpriu e as decisões pendentes. Fica guardado no sistema, na aba Indicadores. O envio por WhatsApp vai só ao número do dono: com a janela de 24 horas aberta, como texto; fechada, depende de um modelo próprio que, segundo a documentação, ainda não foi criado nem submetido à Meta. Até lá, com a janela fechada, o fechamento fica só no sistema.
- **As Decisões do Casil.** O vendedor pede a condição especial com o motivo, dentro da Central. O dono recebe um aviso no cartão, abre a fila de decisões e aprova ou recusa em um toque, com observação. Aprovada, a condição fica gravada com quem autorizou e quando, e o vendedor é avisado. A segunda condição para o mesmo lead só gera um aviso, nunca bloqueia. Só o dono registra condição "autorizada pelo dono".
- **O que subia para o gerente agora sobe para o dono:** o prazo vencido da passagem, o segundo nível da espera da especialista e o placar. Fica para o dono decidir, segundo a documentação, se quer os cerca de 130 prazos vencidos por semana no cartão dele.
- **O grau de autonomia** é escolhido só pelo dono, em três degraus: **informar** (o padrão), **cobrar** (às 15h o item não feito vira um chamado ao vendedor, até 10 por dia) e **redistribuir** (o lead quente parado há mais de 4 horas úteis vira recomendação na fila do dono; nada é movido sozinho).

**Outras telas de acompanhamento da Bia**

- **Painel da Bia** (só gestão, desde 10/12/2026): formulários enviados e concluídos, respostas sem trava, passagens confirmadas e desqualificadas pela equipe, vendas dos leads que ela passou, a fila "Para revisar" e uma amostra de até 10 conversas da semana em que ela provavelmente errou, com o link para a conversa.
- **Painel diário da equipe** (só gestão): qualificados sem resposta de gente há mais de 15 minutos úteis, diagnósticos manuais parados há mais de um dia, frases proibidas enviadas no dia e o custo da Bia por lead.
- **Simulador da Bia** (só gestão): refaz a conversa mais longa que passou pelo diagnóstico com a Bia de hoje, sem enviar nada a ninguém, com teto de US$ 4,00 ou 60 chamadas por rodada.

Onde mora no sistema: `filaDoCartao`, `_ordem_da_espera`, `_adiar_aviso`, `_avisos_que_abrem_sozinhos`, `app/services/prioridade_do_lead.py`, `app/services/relogios_do_lead.py`, `app/services/retomadas.py`, `app/services/retomadas_central.py`, `app/services/retomada_do_caso.py`, `app/services/tentativas_de_retomada.py`, `app/services/gerente_virtual.py`, `_passada_gerente_plano`, `_passada_gerente_fechamento`, `_gerente_dono`, `app/services/painel_da_bia.py`, `app/services/simulador_bia.py`; tabelas `sp_chamado`, `sp_atribuicao`, `sp_retomada_dia`, `sp_gerente_plano`, `sp_gerente_fechamento`, `sp_gerente_decisao`, `sp_gerente_feedback`, `sp_condicao_concedida`.

### 1.8 As principais chaves que ligam e desligam cada comportamento

Quase tudo o que foi descrito pode ser ligado ou desligado sem publicar versão nova do sistema. Como as chaves funcionam:

- Elas ficam na configuração do sistema. Uma variável no servidor com o mesmo nome em maiúsculas vale por cima da configuração (há exceções de nome, indicadas na tabela).
- **A maioria vale "ligada até alguém gravar não".** Para essas, banco de dados fora do ar ou valor estranho mantêm a decisão do dono.
- **Algumas só ligam com "sim" gravado**, por segurança: é o caso do modo SDR, da Bia desqualificando sozinha e dos textos que esperam aprovação.

A coluna "Estado padrão" é o que o código faz sem nada gravado. O valor gravado hoje em produção não foi consultado.

| Comportamento | Chave | Estado padrão |
|---|---|---|
| Modo SDR da casa (a Bia conduz até a reunião) | `bia_sdr` | Desligado; só liga com "sim" gravado |
| Horário da Bia: copiloto no expediente e contenção fora dele | `bia_horario` | Ligado |
| Madrugada sem IA, com aviso fixo | `bia_noite` | Ligado |
| Janela da madrugada e hora da retomada | `bia_noite_janela`, `bia_noite_retomada` (no servidor: `SENTINELA_BIA_NOITE_JANELA`, `SENTINELA_BIA_NOITE_RETOMADA`) | "0-6" e "8" |
| Quem recebeu o aviso da noite espera a retomada | `bia_noite_segura` | Ligado |
| Follow-ups e lembretes esperam a retomada das 8h | `BIA_NOITE_CADENCIA` | Ligado |
| Agenda automática (a Bia marca a reunião) | `bia_agenda_automatica` | Desligado (pausada desde 28/09/2026) |
| No copiloto, a Bia se cala com o diagnóstico fechado ou com gente na conversa | `bia_copiloto_cala` | Ligado |
| Depois da passagem, a Bia segue respondendo até a equipe escrever | `bia_segue_ate_a_equipe` | Ligado |
| Chamar gente sem calar a Bia | `bia_chama_sem_calar` | Ligado |
| Depois que uma pessoa escreve, a Bia só volta pelo clique | `bia_cala_depois_de_gente` | Ligado |
| A lista de questões antes do formulário | `bia_lista_antes_do_form` | Ligado |
| O concurso identificado pelo anúncio | `bia_concurso_pelo_anuncio` | Ligado |
| Preço antes do diagnóstico aciona o especialista | `bia_preco_aciona_especialista` | Ligado |
| Resposta fixa para "pago antes ou só se ganhar?" | `bia_responde_pago_antes` | Ligado |
| Conta das anuladas pela regra da banca | `bia_conta_pela_regra_da_banca` | Ligado |
| Conversa antes do formulário (textos T1 a T9) | `bia_form_conversa` | Ligado desde 11/12/2026 |
| Formulário pré-preenchido | `bia_form_prefill` | Ligado |
| Lista de concursos do formulário vinda do Radar | `bia_form_lista_do_radar` | Ligado |
| A frase do formulário nunca vai sozinha | `bia_form_com_contexto` | Ligado |
| Alerta interno "Travou no formulário" | `bia_alerta_travou_form` | Ligado |
| Lembretes do formulário | `bia_lembrete_form` | Ligado |
| A resposta engolida pelo formulário não gasta IA | `bia_form_fecha_o_turno` | Ligado |
| Saída curta para quem não é lead | `bia_saida_nao_lead` | Ligado |
| Resposta automática de terceiro fica sem resposta | `bia_ignora_resposta_automatica` | Ligado |
| Pedido financeiro de cliente vai a uma pessoa | `bia_financeiro_para_gente` | Ligado |
| Leitura de foto e PDF | `bia_leitura_midia` | Ligado |
| A Bia faz a conta e dá o veredito | `bia_decide_diagnostico` | Ligado |
| A Bia desqualifica sozinha, sem a fila "Para revisar" | `SENTINELA_BIA_DESQUALIFICA` | Desligado; só liga com "sim" |
| Pergunta do investimento com "cartão ou Pix" | `bia_investimento_forma` | Ligado |
| A Bia não fala o investimento antes de uma pessoa assumir | `bia_sem_preco_cedo` | Desligado (ordem do dono de 04/12/2026) |
| Depoimento no balão do veredito | `bia_veredito_prova_social` | Ligado |
| "Estou falando com IA?" com resposta honesta do sistema | `bia_ia_honesta` | Ligado |
| Trava: responder primeiro | `bia_responde_primeiro` | Ligado |
| Trava: não reconfirmar | `bia_sem_reconfirmar` | Ligado |
| Trava: fato inventado | `bia_sem_fato_inventado` | Ligado |
| Trava: conexão na hora certa | `bia_conexao_no_tempo` | Ligado |
| Lead decidido não volta ao roteiro | `bia_decidido_avanca` | Ligado |
| Preço pedido pela segunda vez chama a equipe | `bia_preco_duas_vezes` | Ligado |
| Trava: frases proibidas pelo dono | `bia_frases_proibidas` | Ligado |
| Limite de reescritas por mensagem do lead | `bia_teto_reescritas` | 1 |
| Frase pronta quando a resposta é barrada | `bia_teto_frase`, `bia_teto_frase_fora` | O texto do dono |
| Resposta em uma mensagem só | `SENTINELA_BIA_UM_BALAO` | Ligado |
| "Ok", joinha e figurinha sem IA | `bia_ok_calado` | Ligado |
| Respostas de IA por dia para quem saiu do Comercial | `bia_teto_do_dia` | 2 |
| Respostas sem avanço de etapa até chamar gente | `bia_teto_sem_avanco` | 10 |
| Haiku na recepção | `bia_haiku_recepcao` | Ligado |
| Só o follow-up de reunião sai sozinho | `bia_followup_so_reuniao_2010` | Desligado (o toque de 4 horas sai) |
| Toques de 30 minutos, 20 horas e modelos dos dias 2, 5 e 8 | `cadencia_completa` | Desligado |
| Segurar o toque para quem espera a equipe ou não é candidato | `bia_followup_segura` | Ligado |
| Toque de 4 horas pedindo só o que falta | `bia_followup_no_contexto` | Desligado; espera a aprovação dos textos |
| Toque que vence de noite sai de manhã | `bia_fu_noite_para_manha` | Ligado |
| Qualificado pela conversa não é arquivado | `bia_qualificado_nao_arquiva` | Ligado |
| Sequência de 3 toques (dias 1, 4 e 10) | `SENTINELA_FU6` | Desligado; só liga com "sim" |
| Reativação dos parados de 14/12 | `bia_reativacao_1412` | Ligado, até 28/12/2026 |
| Reativação inclui quem parou depois de 14/12 | `bia_reativa_continua` | Ligado |
| Nutrição: só cliente e quem recusou ficam de fora | `SENTINELA_NUTRICAO_SO_O_MINIMO` | Ligado |
| Lead parado há mais de 30 dias vai para a Nutrição | `bia_nutricao_30_dias` | Ligado |
| Os 30 dias contam da última fala do lead | `bia_nutricao_30_dias_pelo_lead` | Ligado |
| Memória do lead antigo | `bia_memoria_do_lead` | Ligado |
| "Agora" só com alguém on-line | `bia_promessa_que_se_cumpre` | Ligado |
| Escalada da espera da especialista | `bia_escalar_espera` | Ligado |
| Não é espera com a pessoa por último | `bia_espera_gente_por_ultimo` | Ligado |
| "Ok, obrigado" depois da pessoa não é espera | `sentinela_ok_nao_e_espera` | Ligado |
| Pessoa do rodízio atribuída na passagem | `equipe_sdr_na_passagem` | Ligado |
| Prazo de 15 minutos úteis depois da passagem | `equipe_prazo_sdr` | Ligado |
| Avisos pessoais que abrem sozinhos na tela | `avisos_que_abrem_sozinhos` | Só o de contrato assinado |
| Central de Follow-ups | `retomadas_central`, `retomadas_central_tela` | Ligado |
| Leads novos por pessoa por dia na Central | `retomadas_central_por_dia` | 8 |
| Tentativas antes de marcar perda por silêncio | `retomada_min_tentativas` | 3 |
| Gerente comercial virtual | `gerente_virtual` | Ligado |
| Escaladas ao dono | `gerente_escaladas_ao_dono` | Ligado |
| Decisões do Casil | `gerente_decisoes` | Ligado |
| Plano do dia | `gerente_plano_dia`, `gerente_plano_hora` | Ligado, às 8h |
| Fechamento do dia | `gerente_fechamento`, `gerente_fechamento_hora` | Ligado, às 18h |
| Fechamento do dia por WhatsApp ao dono | `gerente_fechamento_wa` | Ligado; com a janela fechada depende de modelo ainda não aprovado |
| Grau de autonomia do gerente virtual | `gerente_autonomia` | Informar |
| Botões "Acertou" e "Errou" | `gerente_calibrar` | Ligado |

Onde mora no sistema: as chaves ficam na tabela `sp_config`, lidas por `_cfg_get`; o padrão "ligada até alguém gravar não" é a função `_regua_nova_ligada`; o estado de várias delas aparece na página de saúde do sistema (`/health`, blocos `copiloto_v2` e `laco`).

---

## 2. Como funciona o diagnóstico hoje

Esta seção descreve o diagnóstico como ele está escrito no sistema em 16/12/2026. Ela se apoia em quatro fontes: o estudo de 16/12/2026 (cinco partes: o caminho do diagnóstico, a régua, a leitura das respostas, as frentes fora da prova objetiva e a medição de 14 dias) e os três documentos internos do sistema sobre o diagnóstico, o motor da conta e o Radar. Os detalhes da fila "Para revisar" (seção 2.8) vêm do documento interno sobre a conversa da Bia, e os textos exatos das perguntas ao lead foram conferidos no código.

Dois avisos valem para a seção inteira:

- O estudo leu o código e a documentação. Ele não conferiu, uma a uma, se cada chave de liga e desliga está ligada em produção. Onde uma regra depende de chave, isso está dito na linha "Onde mora no sistema".
- Os números de 03 a 16/12/2026 têm uma parte exata (contagens) e uma parte estimada (classificação por lead, motivos, tempos e desfecho). A seção 2.9 separa as duas. O dia 16/12 entrou parcial.

### 2.1 O que é o diagnóstico e qual é a conta

O diagnóstico é a etapa em que a Bia (a IA que atende os leads pelo WhatsApp) responde a uma pergunta: este candidato tem caso para o escritório? Na prova objetiva, a resposta sai de uma conta. Nas outras fases do concurso (TAF, psicotécnico, exame médico e as demais), não há conta: a Bia colhe as informações e uma pessoa decide (seção 2.7).

**A conta da prova objetiva**

> nota do lead em pontos + (questões da nossa lista que ele errou × valor de cada questão) = nota que ele pode alcançar

Essa nota possível é comparada com a **nota mínima de aprovação do edital** (no texto, "a mínima"). Se alcança, há caso. Se não alcança nem com todas as questões da lista, não há.

Cinco termos aparecem o tempo todo:

- **Lista**: as questões da prova que o escritório considera passíveis de anulação. É a lista que o lead recebe no WhatsApp para conferir quais errou.
- **Régua**: os dados do concurso que a conta usa (a mínima, o valor de cada questão, quantas questões a lista tem e quais são). A régua é cadastrada por concurso e, quando muda, por cargo.
- **Linha das vagas**: a nota de corte da classificação (quem entra nas vagas). Ela nunca desqualifica ninguém. Serve só para graduar o resultado de quem já alcançou a mínima.
- **SDR**: a pessoa do comercial que recebe o lead da Bia e faz o primeiro atendimento humano.
- **Diagnóstico manual** (ou só "manual"): a etapa em que o caso fica quando a Bia não fecha e uma pessoa precisa decidir.

Um exemplo real, tirado da documentação, mostra o peso da régua: o mesmo lead, com as duas réguas possíveis. Ele escreveu "prova da PMERJ 2014" na conversa e marcou 2024 no formulário, com nota 16:

| Régua usada | Conta | Mínima | Resultado |
|---|---|---|---|
| PMERJ 2024 (8 questões na lista, 2 pontos cada) | 16 + 16 = 32 | 60 | não alcança |
| PMERJ 2014 (6 questões na lista, 1 ponto cada) | 16 + 6 = 22 | 20 | alcança |

O mesmo lead, com a mesma nota, sai "sem caso" ou "qualificado" conforme a régua. Por isso quase tudo o que vem a seguir é sobre duas coisas: a régua estar certa e a leitura do que o lead disse estar certa.

**O que soma e o que não soma na conta**

| Tipo de questão | Entra na conta? |
|---|---|
| Questão da lista que ele diz ter errado | Sim |
| Questão de "tese fraca" (o escritório vê pouca chance de anulação) | Sim, soma na conta (regra em vigor desde 16/10/2026). O estudo registra, entre os motivos de "depende", a conta que só fecha por causa delas |
| Questão de que ele não tem certeza ("acho que errei a 8") | Não soma. Se ela fecharia a conta, o caso vai para uma pessoa |
| Questão que a banca já anulou | Não. O ponto já foi dado a todos |
| Questão fora da lista | Só se ela decide a mínima e o lead diz ter fundamentação (seção 2.4) |

**Quem decide o resultado**

A decisão é uma tabela fixa no código, não é a IA. A IA escreve as frases e ajuda a ler o que o lead disse. A regra de quem desqualifica é sempre a mínima de aprovação, nunca a nota de corte das vagas.

Os quatro casos da tabela, depois que o lead diz quais errou:

| Situação | Resultado |
|---|---|
| Abaixo da mínima, e chega a ela com as questões que errou | Qualificado, "apto à convocação" |
| Já na mínima ou acima, e errou ao menos uma da lista | Qualificado, "reclassificação" (nota maior, colocação melhor) |
| Já na mínima ou acima, e não errou nenhuma da lista | "Sem ganho na objetiva": vai para uma pessoa decidir pelas outras fases |
| Abaixo da mínima mesmo com todas as questões da lista | Sem caso |

Quem alcança a mínima ainda recebe um grau, pela linha das vagas: "vagas imediatas" (passa a linha publicada), "reserva" (fica entre a mínima e a linha) ou "corte a publicar" (a linha ainda não saiu).

Onde mora no sistema: a tabela é `decisao_da_bia` e os casos são `caso_da_qualificacao` e `grau_da_qualificacao`, em `app/services/motor_diagnostico.py`; quem executa é `_bia_decide_conta`, em `app/routes/sentinela_ops.py`. A conta em si é `_triagem_da_regua`. A cascata de chaves é `bia_motor_diagnostico` → `bia_criterios_do_dono` → `bia_decide_diagnostico`.

### 2.2 As entradas: de onde vêm os dados do lead

O diagnóstico recebe informação por cinco caminhos do lead e dois da equipe.

| Entrada | O que traz | Quem lê |
|---|---|---|
| Formulário | Fase em que foi eliminado, concurso e ano, cargo, nota, renda | Regra fixa. A nota é o primeiro número escrito no campo. Concurso, ano e cargo viram a etiqueta do lead (a marca do concurso na ficha) |
| Conversa por texto | A nota dita quando o formulário diz "não sei", as questões que errou, correções | Duas leituras ao mesmo tempo: regra fixa e IA (seção 2.4) |
| Áudio | O mesmo que o texto, falado | O áudio é transcrito por uma ferramenta de transcrição e entra como se fosse fala escrita do lead. Não há conferência da transcrição |
| Foto ou PDF | Boletim, cartão-resposta, resultado | Uma IA transcreve os campos. O código monta uma "fala" com a nota total e as questões erradas, e essa fala entra no diagnóstico como se o lead a tivesse escrito |
| Anúncio clicado | A sigla do concurso | Regra fixa. O anúncio dá a sigla, nunca o ano. A frase pronta do botão do anúncio não conta como algo dito pelo lead |
| Clique do atendente em "Qualificado" | A conversa inteira | Uma IA lê as 160 mensagens mais novas (com a transcrição dos áudios e a leitura das fotos) e devolve nota, unidade e erradas. Todo número precisa estar escrito na mensagem citada. A conta é a mesma da Bia. Nada é enviado ao lead |
| "Preencher a conta" pelo atendente | Nota, unidade, tipo de caderno, questões marcadas | Sem IA. O atendente marca na tela e a conta do sistema roda |

**Quando o formulário vem incompleto ou errado**

- **Fase em branco**: a Bia procura a fase nas falas do lead. Se ele não disse, pergunta uma vez em qual fase foi eliminado. A fase lida na conversa vale como a do formulário (decisão do dono de 04/12/2026). Sem resposta, uma pessoa.
- **Fase marcada errada**: se o lead marcou, por exemplo, "discursiva" e depois diz que foi eliminado na objetiva, a fase é corrigida e a conta roda. O relato da própria fase ("não atingi o mínimo na barra") não é correção.
- **Concurso não identificado**: nenhuma lista sai sem o concurso identificado. "Policial penal" sozinho não escolhe estado. A Bia pergunta uma vez de qual estado é o concurso; sem identificar, uma pessoa.
- **Formulário com "OUTROS" no concurso**: o sistema tenta achar o card pelo cargo e pelas falas (a sigla ou o órgão com o estado). Na dúvida, nada muda (regra de 06/12/2026, criada depois que nove leads da PC PR 2026 foram a manual com "OUTROS 2026", embora o card existisse).

Sobre a cota: hoje não há leitura estruturada da modalidade de cota do lead. Ela existia dentro de uma leitura de teste, desligada desde 06/12/2026. A consequência está na seção 2.10.

**Quem vence quando as entradas divergem**

| Dado | Regra de hoje |
|---|---|
| Concurso | O formulário respondido depois vence a etiqueta que veio do anúncio. O concurso digitado no formulário desmente o que a conversa sugeria. A sigla do formulário que não tem edição no catálogo (a lista de concursos cadastrados no sistema) perde para a conversa. A etiqueta posta por uma pessoa da equipe manda |
| Ano | O ano do edital e o ano da prova são tratados como a mesma edição (o lead da PMERJ 2024 pode dizer 2023). Quando o ano dito na conversa é de outra edição e isso mudaria o resultado, a Bia pergunta uma vez "É isso mesmo?"; se ele confirma, troca a edição e recomeça com a lista certa; na dúvida ou no silêncio de 30 minutos, vai para uma pessoa. Nunca sai "sem caso" por causa da troca |
| Nota | A última nota dita depois do formulário vence a do formulário, inclusive a que veio de foto. A nota aproximada ("uns 30", "acho que tirei 30") não troca a do formulário |
| Leitura da regra fixa contra a da IA | Iguais, segue. Diferentes, uma pergunta ao lead; se persistir, uma pessoa (seção 2.4) |

Onde mora no sistema: formulário em `_formulario_recebido` → `_diagnostico_seguro` → `_diagnostico_automatico`; mídia em `_ler_midia_fundo` e `_leitura_midia_ao_funil` (modelo Haiku 5.5, com o Sonnet 5.5 de reserva); áudio em `app/services/transcricao.py` (Whisper pela Groq, com a OpenAI de reserva); fase em `_fase_em_branco`, `_fase_do_caso` e `_fase_corrigida_para_a_objetiva`; concurso pelo cargo em `_edicao_pelo_cargo` (chave `bia_reconhece_pelo_cargo`); conta do atendente em `POST /dossie-lead/conta`; anúncio em `_concurso_do_anuncio_que_vale`; nota em `_conferencia_nota_dita`; troca de edição em `_edicao_perguntar` (chave `bia_edicao_confirma`); clique do atendente em `_diag_pela_conversa` (chave `bia_diag_pela_conversa`); tabela de anos em `app/services/apelidos_de_ano.py` e `_EDICOES_IGUAIS`.

### 2.3 A régua e o Radar

O **Radar** é a tela em que o escritório acompanha cada concurso. Cada concurso tem um **card** (a ficha daquele concurso no Radar). A régua da conta fica guardada dentro do card. O card só chega à Bia quando tem o **Código da Bia** preenchido (a sigla com o ano, como PMES2026): sem o código, nada do card entra na conta.

**Quais dados a conta usa**

| Dado da régua | Para que serve | Entra na decisão? |
|---|---|---|
| Mínima de aprovação | É a linha que qualifica ou tira o caso | Sim |
| Mínima das cotas | Protege o cotista: quem não chega à mínima da ampla, mas chega à das cotas, não sai "sem caso" | Sim |
| Linha das vagas | Gradua o qualificado e abre a reserva | Sim, mas nunca desqualifica |
| Valor de cada questão (o peso) | Multiplica as questões erradas | Sim |
| Quantidade de questões da lista, e os números | Diz o teto que ele pode alcançar | Sim |
| Total de questões, nota máxima, nota em acertos ou em pontos | Resolvem a unidade da nota e a mínima presumida | Apoio |
| Peso por disciplina | Provas em que cada matéria vale diferente | Apoio |
| Lista por tipo de caderno, matérias, teses fracas, anuladas pela banca | Conferir as erradas com a lista certa | Apoio |
| Nota do último classificado | Abre a reserva | Apoio |
| Cartão-resposta (link e até quando fica no site) | Diz se a Bia manda o lead buscar o cartão ou explica que só sai pela ação | Apoio |
| Zerar disciplina elimina | Hoje só a PMERJ 2014 | Apoio |
| "Convoca todos os aprovados" | Só libera a frase "este concurso tem histórico de convocar todos os aprovados" no balão e nos avisos | Não. Nunca muda o resultado, e convocação nunca é prometida |
| Vagas, cadastro de reserva, mínima por disciplina, linha das vagas provisória | Vão só no aviso da pessoa que atende | Não |

**Onde fica e quem preenche**

- A régua mora no card do Radar. Existe uma reserva escrita direto no código, com 11 edições (PMERJ 2014, PMERJ 2024, PPRS 2026, TJRJ 2026, PMDF 2026, PMDF CFO 2026, CBMMG 2027, PMES 2026, PMSP 2026, PMSP 2026 II e PMSP 2025). Quando o card e o código têm o mesmo dado, vale o card, campo a campo.
- Três portas gravam a régua: a tela do Radar (só a gestão), o canal do assistente de pesquisa e o "vincular" da tela de consulta. As três passam pela mesma validação.
- Há também a "semente": o resultado das pesquisas feitas em sessões de IA é escrito no código e gravado no card a cada publicação do sistema, só nos campos que estão vazios. Ou seja, parte da régua nasce de pesquisa que virou código, não de digitação da equipe.
- A mínima escrita em texto livre nunca entra na conta. Ela aparece como sugestão, e uma pessoa confirma com um clique ("Pôr na régua").
- O Radar é atualizado duas vezes por semana (segunda às 14h e sexta às 18h) por uma tarefa agendada, que lê as bancas e as notícias e corrige as fichas.
- Só a banca tira questão da lista (anulação ou troca no gabarito definitivo). Decisão judicial em favor de um candidato nunca tira: a questão fica na lista e a decisão vira argumento de venda. É regra do dono de 16/11/2026.
- Quem define quais questões entram na lista é a pesquisa (pela semente ou pelo canal do assistente) ou o dono. A força de cada tese (forte, média ou fraca) é um texto no fim da descrição da questão. Desde 10/12/2026, toda tese do Radar pede anulação, nunca troca de gabarito (regra do dono).
- A gestão tem uma tela com os concursos que receberam leads nos últimos 7 dias e estão sem régua, com o que falta em cada um.
- Sobre o Código da Bia: em 17/10/2026 o dono apontou que nenhum dos 112 cards do Radar tinha o código preenchido. Desde então o sistema grava, a cada publicação, o código de cada card ativo que ainda não tem. Os cards repetidos do mesmo concurso (havia mais de um card para PMES, PMMA, PCSC, PCMA, PMPI, PPRN, PMPE e PMBA) e os arquivados ficam sem código até a equipe juntá-los, ou seja, o que está escrito nesses cards não chega à conta.
- Sobre o valor da questão: em 21/10/2026 a pesquisa leu o edital de cada card ativo e gravou o valor da questão em 34 cards, só nos campos vazios. Só entrou o que o edital confirmou; o que veio apenas de cópia de terceiros (CBMDF, PMPE, PCBA, PMRN, GM Manaus) ficou de fora. As provas caem em três tipos: peso único; peso por disciplina (DEGASE, PPRN, IFCE, IASES, GM Aracaju, PPMG, SEDES DF, GM Paulínia); e Certo ou Errado do Cebraspe (PCDF, PF, PMMA, SESAU AL, CBM AL, PM AL).
- Um cuidado para quem cadastra: na edição em que a mínima já é a linha de convocação (PMERJ 2014, em que o TAC convoca quem alcança 20), a linha das vagas precisa estar cadastrada igual à mínima. Sem ela, o lead sai como "corte a publicar".

**O que acontece quando falta cada dado**

| O que falta | O que o sistema faz hoje |
|---|---|
| A mínima | Usa a **mínima presumida**: 50% da nota máxima da prova. Só vale com o total que o sistema conhece (régua ou texto do atalho); o total que o lead informa não decide. A presumida qualifica e, por decisão do dono, também vale para o "sem caso", que então sai marcado "pela mínima presumida de 50%" (e hoje passa pela revisão, como todo "sem caso"). Todo aviso diz que ela é presumida |
| A mínima e também o total da prova | Sai o alerta "régua incompleta no Radar" para a equipe: no cartão do lead, no chamado de quem cuida dele e num aviso ao administrador (um por edição por dia). O lead não é perguntado: a Bia nunca pergunta ao lead como é a prova (regra permanente do dono, de 21/10/2026). Ela segue com a lista e as erradas; se a régua não chega em 30 minutos, o caso vai para uma pessoa, sem mensagem ao lead |
| O valor da questão | Nas 11 edições do código, vale 1 (foi conferido). Fora delas, a conta usa 1 como **peso presumido**: isso pode qualificar, mas nunca tira o caso; o que seria "sem caso" vai para uma pessoa |
| O valor da questão, em prova com peso por disciplina | Sem saber a matéria de cada questão, a conta não fecha sozinha e a pessoa calcula |
| O valor da questão, em prova de Certo ou Errado | Não há conta automática. A pessoa recebe só o aviso de que a anulada que ele errou vale +2 e a deixada em branco vale +1 |
| A lista contada (quantidade e números) | Nunca sai "sem caso". Já na mínima, qualifica. Abaixo, qualifica "a conferir pela lista" e vai para a pessoa conferir |
| A lista do cargo dele (a régua é por cargo e o dele não está) | A lista "pode não ser a dele": nunca sai "sem caso"; vai para uma pessoa |
| Régua nenhuma, e ele não sabe quais errou | Vai para uma pessoa na hora. O lead ouve o pedido de salvar o cartão-resposta, porque a banca costuma tirá-lo do site em cerca de 15 dias |
| A mínima e qualquer lista (nem atalho, nem a do manual) | Vai para uma pessoa na hora, sem resultado ("não chute nem qualifique") |
| A confirmação de que o número é a mínima do edital (pode ser linha de classificação) | Não tira o caso: vai para uma pessoa |
| O levantamento de questões da edição (lista com zero questões) | Quem alcança a mínima qualifica. Quem está abaixo vai para uma pessoa, nunca "sem caso" |

Quando a equipe cadastra o que faltava, o sistema refaz sozinho o diagnóstico dos leads que tinham ido para uma pessoa por esse motivo nos últimos 14 dias: uma passada a cada 10 minutos, no máximo 5 leads por vez (regra de 06/12/2026).

A conta não tem prazo de validade da régua. O aviso de "informação conferida há mais de 7 dias" existe só no texto que a Bia lê sobre o concurso; ele não segura nenhuma decisão.

**As três cópias da lista**

A mesma lista de questões existe em três lugares, e eles são acertados à mão:

1. **No card do Radar**: as questões com a tese, a fonte e a força. É o texto para a equipe e para a petição. A conta não lê esse campo.
2. **Na régua**: a quantidade de questões e, quando preenchido, os números por tipo de caderno. É o que a conta lê primeiro.
3. **No atalho**: a mensagem pronta que o lead recebe no WhatsApp com a lista (um atalho por concurso, com a sigla e o ano no nome, como `/pmes2026`). A equipe edita esse texto. Na falta dos números na régua, a conta lê o texto do atalho.

Existe ainda a lista dentro do manual da Bia, usada quando não há atalho.

O sistema só percebe a diferença de tamanho entre a lista do atalho e a da régua. Nesse caso o lead não sai "sem caso" e vai para uma pessoa. Se a lista tem o mesmo tamanho e um número trocado, nada é percebido.

Onde mora no sistema: régua em `radar_concurso.regua_json`, lida por `_regua_do_certame` e `_regua_mesclada`; reserva em `_CORTES`; validação em `app/services/regua.py`; semente em `app/services/radar_semente.py` (`CODIGOS_DA_BIA`, `REGUA_DA_PESQUISA`, `REGUA_DOS_PESOS`, `QUESTOES_RETIRADAS`); teses em `radar_concurso.questoes_json`; atalhos em `sp_atalho`, lidos por `_lista_estruturada`; divergência registrada como `lista_nao_bate`; mínima presumida em `_triagem_presumida` (chave `bia_minima_presumida`); alerta de régua incompleta em `_avisar_falta_da_prova`; tela da gestão em `/sentinela/wa/certames/sem-regua`; régua que chega depois em `_passada_regua_chegou` (chave `bia_regua_chegou`).

### 2.4 Como a nota e as questões erradas são lidas

**Regra fixa e IA, lado a lado**

Cada resposta do lead sobre nota e questões erradas passa por duas leituras ao mesmo tempo:

- a **regra fixa**: um conjunto de expressões escritas no código, que reconhece formatos como "8, 13 e 14", "Q51", "errei só a 12", "errei 5 das 6", listas por matéria e linhas marcadas;
- a **IA de leitura** (hoje o modelo Opus 5.5), que lê a fala e devolve a nota, as erradas e o trecho de onde tirou.

Só três respostas usam a IA para valer: a nota, as questões erradas e o tamanho da prova. A fase, a renda, o cartão-resposta, o concurso e o cargo também são lidos pela IA, mas quem decide nesses campos é a regra fixa.

A IA não decide nada. Todo número que ela devolve precisa estar escrito na fala do lead (em algarismo ou por extenso), e todo trecho citado precisa existir. O campo que não se prova é descartado inteiro. As questões erradas são sempre conferidas contra os números da lista que foi enviada.

**A conferência entre as duas leituras**

| Situação | O que acontece |
|---|---|
| As duas leram igual | Segue com a leitura |
| A regra fixa não tinha o que ler (nenhum algarismo: "errei a oito e a treze") e a IA leu ao pé da letra | Vale a IA |
| A IA falhou ou o campo não se provou | Vale a regra fixa, sem aviso |
| As duas discordam, ou a IA se diz insegura | Uma pergunta precisa ao lead, uma vez por campo: "Para eu não errar a sua conta: quais questões da lista você errou?" ou a mesma pergunta para a nota |
| Discordância de novo, depois da pergunta | Vai para uma pessoa |
| Discordância no tamanho da prova | Vai direto para uma pessoa |

Outras regras da leitura:

- **Não repete o que já foi dito.** O dado que o lead disse sem conflito não é reconfirmado.
- **O "é isso mesmo?".** No desacordo, se o lead digitou os números, a Bia repete o que leu e pergunta "é isso mesmo?". A mesma pergunta sai antes de todo "sem caso" que vem depois da conferência das erradas. Só o "sim" limpo confirma; "acho", "vou olhar" e "mas" deixam a pergunta no ar.
- **A dúvida que não muda o resultado não trava** (regra de 06/12/2026). Quando há dois valores possíveis (nota "15 ou 17", ou as duas leituras divergindo em "6 ou 7" erradas), o sistema faz a conta com cada um. Se o resultado é o mesmo, fecha: registra a nota mais baixa quando o resultado é qualificado e a mais alta quando é "sem caso". Se muda, vai para uma pessoa.
- **A linha colada do resultado da banca vale como nota** (regra de 11/12/2026), quando a mensagem inteira é a linha: inscrição, nome, "15,00", situação.
- **Não existe nota de confiança numérica** em nenhuma leitura. O sistema registra se a leitura foi usada, conferida, divergente, descartada ou se falhou, mas não o quanto de certeza havia.

**Quando o lead não sabe quais errou**

O "não sei quais errei" é reconhecido por expressão fixa ou pela IA. O caminho depende de onde a nota dele está:

| Situação | O que a Bia faz |
|---|---|
| A nota já alcança a mínima do edital | Qualifica na hora, com a marca "erradas a conferir" |
| PMERJ 2014, nota acima de 14 e abaixo de 20 | Qualifica na hora (decisão do dono de 04/12/2026). O cartão-resposta dessa prova só sai pela Justiça |
| Abaixo da mínima; com a lista inteira alcançaria; o cartão ainda está no site da banca | Manda só o caminho do cartão-resposta e espera. Não fecha |
| O mesmo, e ele diz que a banca já tirou o cartão do site | Qualifica, explicando que o cartão é obtido na própria ação |
| Segundo "não sei", ou silêncio depois do caminho do cartão | Vai para uma pessoa |
| Nem com a lista inteira alcançaria | Sem caso |
| Concurso sem régua, ou conta pela mínima presumida | Vai para uma pessoa na hora, com o pedido de salvar o cartão |

Quando o lead não sabe a nota, a Bia orienta onde achá-la (área do candidato, espelho) e manda a lista. No segundo "não sei", vai para uma pessoa.

**Tipo de caderno**

Muitas provas têm mais de um caderno, com a ordem das questões diferente. A lista tem uma linha por tipo. Hoje o tipo só é "conhecido" em três situações: o lead disse ("Tipo 1 branca"), marcou na página do formulário, ou a lista tem um tipo só. O estudo não encontrou pergunta ativa da Bia sobre o tipo. A regra do dono de 21/10/2026 põe o tipo ou a cor do caderno entre as coisas que só o lead sabe, e a trava do sistema não barra essa pergunta. Mesmo assim, os manuais da Bia continuam mandando enviar a lista com todas as versões em vez de perguntar; liberar a pergunta ficou como decisão do dono. Sem o tipo dito, a leitura escolhe o tipo em que mais números do lead aparecem, o que puxa o resultado para cima.

Com o tipo conhecido, o número que só está na lista de outro tipo é tratado como fora da lista. Sem o tipo conhecido, esse número manda o caso para uma pessoa.

**Questão fora da lista**

Quando a questão citada não está na lista e é ela que separa o lead da mínima, a Bia pergunta uma vez se ele tem fundamentação para pedir a anulação. Se tem, ela entra na conta com o valor de uma questão da lista, e o aviso à equipe registra a questão e o trecho dele para o relatório técnico. Se não tem, não conta. Resposta em dúvida ou silêncio: uma pessoa, em 30 minutos. Quando a questão de fora não muda o resultado, a Bia não pergunta.

**Em branco não é errada**

- Na foto do cartão, a questão sem marcação não entra como errada.
- Na foto do cartão-resposta que vem sem o gabarito, nada é deduzido: a pergunta sobre quais ele errou continua aberta.
- No texto, o que o lead diz que deixou em branco é lido, mas só aparece num complemento sobre a conta da banca. Não entra na conta que decide.
- Nas provas de Certo ou Errado, em que a anulada vale diferente para quem errou e para quem deixou em branco, não há conta: só o aviso à pessoa.

**Acertos ou pontos**

Quando cada questão vale mais de 1 ponto, "tirei 30" pode ser 30 acertos ou 30 pontos. O sistema resolve por aritmética, nesta ordem:

1. questão vale 1 ponto: tanto faz;
2. o lead disse a unidade ("30 acertos", "acertei 30"): vale o que ele disse;
3. número com vírgula: é ponto;
4. número que não é múltiplo do valor da questão (em prova de peso único): é acerto;
5. número maior que o total de questões: é ponto;
6. como acerto daria nota impossível: é ponto;
7. as duas leituras dão o mesmo resultado: segue;
8. as duas leituras dão resultados diferentes: a Bia pergunta "Só uma conferência rápida: a sua nota, 30, é a quantidade de questões que você acertou, ou a sua nota em pontos?" (com a nota dele no lugar do 30).

Se ele não responde a unidade, vai para uma pessoa. O campo do card que diz se a nota sai em acertos ou em pontos só é usado quando a aritmética não resolve.

**Outras regras de leitura que mudam o resultado**

- "Não errei nenhuma da lista", com nota abaixo da mínima: sem caso, depois do "é isso mesmo?" (decisão do dono de 04/12/2026).
- "Zerei matemática", onde zerar elimina: não há caso pela conta. "Não zerei nenhuma" não é "zerei".
- Nota abaixo de um quarto da mínima: tratada como provável erro de leitura ou de digitação. Nada sai, e uma pessoa confere.

Onde mora no sistema: regra fixa em `erradas_do_lead` (`app/services/motor_diagnostico.py`) e `_erradas_lidas`; IA em `ler_diagnostico` (`app/services/sentinela_bia.py`), rodando por `_leitura_no_fundo`; conferência em `conferir` e `validar` (`app/services/leitura_diagnostico.py`); perguntas `MSG_LEITURA_ERRADAS` e `MSG_LEITURA_NOTA`; registros `leitura_usada`, `leitura_conferida`, `leitura_divergente`, `leitura_descartada`, `leitura_falhou`, `erradas_lidas`, `nota_dita_vale`; mídia em `sp_leitura_midia`; dúvida que não muda em `_fecha_sem_as_erradas` e chave `bia_duvida_que_nao_muda`; "não sei" em `_nao_sabe_quais` e `_espera_das_erradas` (chave `bia_sem_quais_vai_a_sdr`); tipo de caderno em `tipo_do_caderno_dito`; fora da lista em `_fora_da_lista_na_conta`; unidade em `_nota_em_pontos` e `MSG_PERGUNTA_UNIDADE`; nota colada em `_nota_colada_do_resultado` (chave `bia_nota_colada`).

### 2.5 Os resultados possíveis e o que cada um faz com o lead

Nos quadros abaixo, como na seção 2.1, "SDR" é a pessoa do comercial que recebe o lead da Bia e faz o primeiro atendimento humano, e "Diagnóstico manual" é a etapa em que o caso fica quando a Bia não fecha e uma pessoa precisa decidir.

| Resultado | Quando sai | O que o lead recebe | Para onde o lead vai |
|---|---|---|---|
| **Qualificado** | A conta alcança a mínima; ou uma das regras de fechar sem as erradas (já na mínima, PMERJ 2014 acima de 14, banca que tirou o cartão do site) | Um balão só, "Fiz a análise preliminar do seu caso": a conta, o valor do trabalho e a urgência, e o próximo passo. Nunca promessa. Quando há depoimento cadastrado do mesmo concurso ou da mesma fase, ele vai no mesmo balão. Antes de passar, sai a pergunta do investimento mínimo (para a renda baixa) ou o aviso do concurso prescrito | Etapa "Qualificado pela Bia", com aviso na tela da SDR trazendo a conta. O painel do lead mostra o "Diagnóstico pronto" para quem assume não refazer |
| **Reserva** | Alcança a mínima, mas fica abaixo da linha das vagas publicada (ou da nota do último classificado) | O resultado e a pergunta se ele quer recorrer pela reserva. No "sim", segundo a documentação, a Bia só manda a proposta do escritório onde ela conduz a venda sozinha; no modo copiloto (a Bia faz só diagnóstico e qualificação, e a venda é da equipe), a proposta é sempre da SDR | SDR |
| **Sem caso** | Nem com todas as questões da lista ele alcança a mínima confirmada; ou está abaixo da mínima e disse que não errou nenhuma da lista | Só a frase de passagem ("Obrigada por me contar…"), sem resultado e sem despedida | Não é desqualificado. O caso fica marcado como dispensa sugerida, a SDR recebe o aviso e o lead entra na fila "Para revisar" (seção 2.8). Antes disso passa pela segunda opinião de IA |
| **Depende** | A conta não fecha, mas existe um fato que pode mudá-la: cota, cargo, lista que pode não ser a dele, ano, mínima não confirmada, edição sem levantamento, peso presumido, conta que só fecha com tese fraca ou com questões incertas | A mesma frase de passagem do manual (linha abaixo), sem resultado | "Diagnóstico manual", com o aviso "SDR DECIDE" e o motivo |
| **Manual** | A Bia não consegue fechar: falta dado, leituras em desacordo, limite de falas, silêncio, pessoa já na conversa, "sem ganho na objetiva", nota improvável, falha do sistema | Uma frase de passagem ("Recebi tudo, obrigada!" quando chegou formulário ou arquivo; senão "Obrigada pela sua mensagem!") | "Diagnóstico manual", com o que se sabe, o que falta e por que a Bia parou |
| **Lista enviada, esperando as erradas** | A conta preliminar pode fechar e falta saber quais ele errou | A lista do concurso, pelo atalho | Fica com a Bia. No silêncio, dois lembretes; depois, uma pessoa |
| **Espera do cartão-resposta** | Ele não sabe quais errou e o cartão ainda está no site | O caminho do cartão-resposta no site da banca | Fica com a Bia até ele dizer quais errou ou dizer que a banca tirou o cartão |
| **Pergunta da unidade** | Acertos ou pontos mudam o resultado | A pergunta "acertos ou pontos?" | Fica com a Bia; sem resposta, uma pessoa |
| **Fase fora da objetiva** | O formulário ou a conversa dizem TAF, psicotécnico, exame médico e as demais | Um balão com as perguntas da fase e uma mensagem de ânimo, sem resultado | "Qualificado pela Bia" pela fase, com as respostas na nota do atendente (seção 2.7) |
| **Concurso novo** | Dois caminhos: a edição deste ano ou do ano anterior sem mínima cadastrada, fora do caso de quem marcou eliminação na objetiva; e o lead que marcou "Outra fase" e diz que não foi eliminado ("só vi o post"), ou que ainda não sabe se foi | No primeiro caminho, um balão dizendo que o caso entra na frente de acompanhamento do concurso (proteger a aprovação em todas as fases). No segundo, a passagem das fases fora da objetiva | Qualificado sem conta, com a marca "concurso novo"; a SDR confirma o concurso e assume |
| **Sem dados** | Não há conta possível: edição sem mínima cadastrada e sem lista para enviar, ou concurso não identificado | "O seu concurso exige uma análise específica da nossa equipe técnica" | "Diagnóstico manual", com o pedido de levantamento à equipe |

Quatro observações sobre a tabela:

- **O qualificado não passa por segunda opinião.** Só o "sem caso" passa. A segunda opinião lê a conversa inteira e só pode salvar: se concorda, o "sem caso" segue; se discorda, falha ou não responde no formato, o lead vai para "Diagnóstico manual" sem marca de dispensa.
- **Depois de passado, o lead ainda é ouvido.** A resposta que chega depois da passagem refaz a conta. Se ela qualifica e a etapa não foi posta por uma pessoa, o sistema move o lead para "Qualificado pela Bia" sem mandar nada a ele (regra de 04/12/2026). Com alguém da equipe já na conversa, a conta nova vai só para o cartão e para um aviso à SDR.
- **O clique do atendente em "Qualificado" grava o diagnóstico pela leitura da IA**, sem aviso de conferência. O resultado negativo, nesse caminho, fica só na nota interna.
- **O diagnóstico fechado como qualificado ou reserva pode virar um PDF para o lead** (desde 29/11/2026). O atendente abre a prévia e envia; não é automático. O sistema não gera o PDF quando a fase não é a objetiva, a mínima é presumida ou não confirmada, o peso é presumido, a lista está "a conferir", o lead não disse quais errou, a conta não fecha ou o concurso é prescrito.

Onde mora no sistema: qualificado em `_entregar_o_qualificado`, `_qualificado_pela_bia` e `_virada_ou_renda`; sem caso em `_dispensa_automatica` → `_dispensa_para_revisar`; depende e manual em `_diagnostico_para_gente` e `_para_a_sdr_ja`; espera em `_espera_das_erradas`; fase em `_frente_para_bia`; segunda opinião em `app/services/segunda_opiniao.py` (chave `bia_segunda_opiniao`); resposta tardia em `_conferencia_tardia` e `_tardia_qualifica` (chave `bia_tardia_qualifica`); painel em `app/services/diagnostico_pronto.py`. O resultado fica na ficha em `funil_feito` e `funil_diag`.

### 2.6 Todas as condições que hoje mandam o caso para uma pessoa

A lista abaixo junta as quatro partes do estudo. Em todas, a Bia para e uma pessoa decide.

**Por regra, sempre**

1. Todo "sem caso" (revisão humana na fila "Para revisar"; antes, a segunda opinião que não concorda manda para "Diagnóstico manual").
2. Toda fase fora da prova objetiva: a viabilidade é da SDR com o especialista do jurídico.
3. Toda desqualificação, com as duas exceções da seção 2.8.

**Dúvida que pode mudar a conta ("depende")**

4. Cotas: a nota fica entre a mínima das cotas e a da ampla, e a Bia não sabe a modalidade dele.
5. Cargo: a régua é por cargo e a linha do cargo dele não existe.
6. Lista que pode não ser a dele (duas provas com uma lista só; atalho editado que não bate com a régua).
7. Ano dito na conversa diferente do formulário, quando muda o resultado e ele não confirma.
8. Mínima não confirmada como mínima do edital.
9. Edição sem levantamento de questões, com nota abaixo da mínima.
10. Peso presumido.
11. Conta que só fecha com questões de tese fraca, ou com questões de que ele não tem certeza.
12. Número que está na lista de outro tipo de caderno, sem o tipo dele conhecido.

**Régua faltando**

13. Sem mínima e sem lista.
14. Abaixo da mínima em edição sem levantamento.
15. Sem atalho e sem lista no manual.
16. Edição antiga sem mínima cadastrada.
17. Sem régua, e ele não sabe quais errou.
18. Régua incompleta (falta o total da prova) que não chega em 30 minutos.
19. Peso por disciplina sem a matéria de cada questão; prova de Certo ou Errado.
20. Mínima por disciplina: o aviso manda a pessoa conferir no espelho.

**Dado do lead em dúvida**

21. Edição do formulário diferente da etiqueta.
22. Concurso não identificado (o sistema não conseguiu decidir a etiqueta do lead).
23. Nota improvável para a mínima.
24. Nota em faixa ("15 ou 17") quando os dois valores dão resultados diferentes.
25. Segundo desacordo entre a regra fixa e a IA; no tamanho da prova, já o primeiro.
26. Nota corrigida na conversa sem acordo entre as leituras.
27. Segundo "não sei" (da nota ou das erradas).
28. Unidade da nota não dita.
29. Foto ilegível. Com uma pessoa já atendendo, a conta feita pela foto vira só nota interna.
30. Disciplina zerada onde isso elimina.
31. Já na mínima sem ter errado nenhuma da lista ("sem ganho na objetiva").
32. Resposta em dúvida sobre a fundamentação da questão fora da lista.

**Andamento da conversa**

33. Silêncio depois de dois lembretes nas perguntas do diagnóstico (o primeiro aos 30 minutos, o segundo duas horas depois). Nas perguntas de depois do resultado (investimento, reserva), nas fases fora da objetiva e na espera da régua, o silêncio de 30 minutos já passa o caso.
34. Seis falas da Bia no diagnóstico sem fechar. A contagem vale para a conversa atual (a que recomeça depois de 48 horas sem mensagens).
35. Uma pessoa da equipe já escreveu na conversa, ou a conversa está pausada. Vale também fora da objetiva: com gente na conversa, a fase vira "manual".
36. Falha interna do sistema durante o diagnóstico.
37. Resposta ambígua à pergunta do investimento (depois de uma reformulação) ou à pergunta da reserva.

**Fora da objetiva**

38. Preterição e validade do concurso: a pessoa confere nas listas e no edital.
39. Concurso prescrito com resposta em dúvida ou silêncio.
40. Lead que diz já ter tido ação.

**No Radar**

41. Cadastrar e confirmar a mínima, o peso e a quantidade de questões.
42. Aplicar as sugestões que chegam à ficha do concurso.
43. Juntar cards repetidos do mesmo concurso, que ficam sem Código da Bia até alguém juntar.

Onde mora no sistema: os motivos do "depende" ficam em `depende_de` (cotas, lista, mínima, levantamento, ponto, ano); o motivo do manual, em `diag_manual_motivo`; o limite de falas, na chave `bia_limite_falas_diagnostico` (padrão 6) e `bia_limite_da_conversa_atual`; os lembretes, em `LEMBRETES_DO_DIAGNOSTICO` e `_perguntas_do_motor_vencidas`.

### 2.7 Fora da prova objetiva: como cada frente é tratada

"Frente" é o tipo de caso que não depende da nota da objetiva: eliminação em outra fase do concurso, aprovado que espera nomeação, concurso antigo.

**A regra-mãe**

Fora da objetiva a fase qualifica sempre. Não existe "sem caso" nessas frentes. A base é o critério do dono de 14/10/2026 ("em 99% dos casos o lead tem direito"). A Bia fecha a coleta e o rótulo "Qualificado pela Bia"; ela não fecha o diagnóstico. Quem decide a viabilidade é a SDR com o especialista do jurídico. O lead é qualificado até quando não responde: com 30 minutos de silêncio, passa com a marca de que não contou o motivo.

As instruções da IA proíbem dar resultado nessas fases, e nenhuma pergunta trata do prazo do recurso administrativo (decisão do dono de 16/11/2026: a condução é sempre para a ação judicial).

**As três perguntas de cada fase**

Logo depois do formulário sai um balão só, com as três perguntas da fase. São textos fixos, sem IA.

| Fase | Pergunta 1 | Pergunta 2 | Pergunta 3 |
|---|---|---|---|
| TAF | Em qual exercício você foi reprovado? | Faltou quanto (tempo, repetições ou distância)? | Teve algum problema no dia (lesão, chuva, pista, contagem do avaliador, falta de filmagem)? |
| Psicotécnico | Você recebeu o laudo ou a entrevista devolutiva com o motivo? | Já foi aprovado em outro psicotécnico (outro concurso, porte de arma, CNH)? | Em que data saiu o resultado? |
| Investigação social | Disseram qual foi o motivo? | Você imagina qual fato pode ter pesado (processo, ocorrência, dívida, informação omitida no formulário)? | Em que data saiu o resultado? |
| Exame médico | Qual condição ou exame a banca apontou para te considerar inapto? | Você recebeu o motivo por escrito (laudo ou parecer da junta)? | Você tem exame ou laudo do seu médico dizendo o contrário? |
| Toxicológico | O que aconteceu: o exame deu positivo (se souber, para qual substância) ou foi outro motivo, como prazo, documento ou não terem deixado você fazer? | Você usa algum remédio com receita, ou tem outra explicação para o resultado? | Teve contraprova, ou você fez algum exame particular depois? Qual foi o resultado? |
| Heteroidentificação | O que aconteceu: a comissão não confirmou a sua autodeclaração, ou foi outro motivo (falta, prazo, documento)? Se não confirmou, ela explicou o motivo por escrito, só para você? | Você já foi confirmado como pessoa negra ou parda em outro concurso, heteroidentificação ou órgão? | Em que data saiu o resultado? |
| Discursiva | A sua discursiva chegou a ser corrigida? Se foi, qual foi a sua nota nela? | Você recebeu o espelho de correção (a justificativa da nota)? | Em que data saiu o resultado? |

Os textos da tabela são os do código, palavra por palavra. O balão abre com "Recebi o seu formulário, obrigada! Para a nossa especialista analisar a sua eliminação [na fase], me responde três coisas:". Nenhuma das perguntas é sobre como é a prova (o critério de correção, a nota mínima): a Bia só pergunta o que o lead sabe.

**Como cada frente é tratada**

| Frente | Como é reconhecida | O que a Bia faz | Critério escrito de viabilidade |
|---|---|---|---|
| TAF | Formulário | As três perguntas; passa ao atendente com as respostas | Um rol de 5 hipóteses (contagem errada, área inadequada, atraso, tratamento desigual, reprovação por segundos), usado só como "pista de tese, a conferir" |
| Psicotécnico | Formulário | As três perguntas; passa | Nenhum |
| Exame médico | Formulário ("Exame de saúde") | As três perguntas; passa | Rol de 3 hipóteses (condição que não incapacita, inaptidão sem justificativa, laudo dele em contrário), só como pista |
| Toxicológico | Só pela fala do lead (não está no formulário) | As três perguntas; passa | Nenhum |
| Investigação social | Formulário | As três perguntas; passa | Rol de 2 hipóteses (sem condenação definitiva; condenação com reabilitação), só como pista |
| Heteroidentificação | Só pela fala do lead (não está no formulário) | As três perguntas; passa | Nenhum |
| Discursiva | Formulário | As três perguntas; passa. Exceção: se ele diz, sem dúvida, que a discursiva "não foi corrigida" e há régua, o caso volta para a conta da objetiva | Nenhum |
| Títulos e "outra fase" | Formulário | Pergunta genérica do motivo e, depois, "E quando foi essa etapa?" | Nenhum |
| Nomeação e preterição | Expressões fixas na fala (aprovado esperando ser chamado) | Três perguntas: a posição na lista, se alguém classificado depois foi chamado, e até quando vale o concurso. Qualifica sempre, inclusive com "não sei" | Há perguntas, mas nenhum limite. O sistema não confere lista nem edital: o aviso manda a SDR conferir |
| Prescrição (concurso antigo) | Pelo ano da edição: mais de 5 anos | Aviso fixo e uma pergunta (abaixo) | A regra do ano |

Em resumo, o estudo lista como frentes sem nenhum critério escrito de viabilidade: títulos, heteroidentificação, psicotécnico, discursiva, toxicológico e "outra fase". Na nomeação e preterição há perguntas, mas nenhum limite. Também não há critério escrito para o cliente de outro escritório (ou a ação já julgada) nem para prazos além do ano da edição. O sistema guarda uma tese por frente, mas ela serve de argumento de conversa, não de critério de decisão.

O que o lead manda depois da passagem, por 30 minutos e até alguém da equipe escrever, completa as respostas na nota, sem nova mensagem.

O aviso "ele diz que já teve ação" (cliente de outro escritório, ação anterior) existe só em quatro fases: exame médico, toxicológico, heteroidentificação e discursiva. Ele é disparado por expressão fixa e vai à SDR. O sistema não checa processo e não desqualifica por isso.

**Prescrição**

- O sistema mede "mais de 5 anos" pelo ano da edição, não pela data da homologação, porque a data da homologação não está guardada em lugar nenhum. Em 2026, a edição de 2020 conta como prescrita e a de 2021 não.
- A única exceção escrita é a PMERJ 2014, que tem o prazo restaurado por TAC (Termo de Ajustamento de Conduta): nada sobre prescrição é dito ao lead.
- Prescrição nunca tira o caso nem segura a conta. A nota decide como em qualquer edição.
- Com resultado positivo, o sistema manda um aviso fixo (a chance de sucesso é pequena; o caminho é a tese da actio nata, que nem todo juiz aceita) e pergunta: "Você quer seguir com a gente por esse caminho, sabendo disso?".
- A resposta é lida por regra fixa. "Sim": vai para a SDR com a marca "ciente do risco". "Não": o sistema grava "Desqualificado · Não quis seguir (prescrito)", sem passar pela SDR e sem a fila de revisão (regra do dono de 10/12/2026). Dúvida, pergunta de volta ou silêncio de 30 minutos: a SDR confirma com ele. O "ok" ou "entendi" faz a Bia repetir a pergunta, uma vez. Frases como "não quero desistir" e "não vou aceitar a eliminação" são lidas como "sim".

**Outros prazos**

A data do resultado e a validade do concurso são guardadas como texto, do jeito que o lead escreveu. Nunca são calculadas.

Onde mora no sistema: `_frente_qualificar`, `_frente_para_bia`, `_frente_tres_resposta`, `PERGUNTAS_DA_FASE`, `_HIPOTESES_FRENTE`, `_fase_pela_fala`, `_discursiva_nao_corrigida`, `MSG_NOMEACAO_PERGUNTAS`, `_perfil_aprovado_aguardando`, `_ja_teve_acao`, `_ano_antigo_cod`, `PRESCRICAO_ANOS`, `PRAZO_RESTAURADO`, `MSG_PRESCRICAO`, `_funil_prescricao_resposta`, `_desqualificar_prescrito_nao`. Chaves: `bia_perguntas_por_fase`, `bia_fase_lida_como_form`, `bia_prescrito_ciente`, `bia_prescrito_nao_desqualifica`.

### 2.8 A desqualificação: quem pode, a fila "Para revisar" e os 14 dias

**Quem pode desqualificar**

Desde 13/11/2026 a Bia não desqualifica sozinha. A decisão do dono veio de um estudo que mostrou leads novos sendo desqualificados em cerca de 4 horas sem ninguém da equipe ter falado com eles; um deles respondeu a nota depois de já desqualificado.

Hoje a desqualificação só é gravada em quatro situações:

1. **Uma pessoa da equipe desqualifica**, pela troca de etapa de sempre ou pelo botão da fila "Para revisar". O registro leva o nome de quem clicou.
2. **A fila "Para revisar" expira** depois de 14 dias sem decisão (abaixo). O registro leva "fila de revisão (14 dias)".
3. **O lead do concurso prescrito responde "não"** à pergunta de seguir pela actio nata. O sistema desqualifica sem revisão.
4. **A chave de emergência é ligada.** Ela devolve à Bia o poder de desqualificar sozinha. O estudo não verificou o valor dela em produção.

Os motivos de desqualificação são uma lista fechada: Sem caso, Sem condição financeira, Sem disposição para investir, Fora do escopo, Nunca respondeu, Não preencheu formulário e Sem urgência. O motivo "Não quis seguir (prescrito)" fica fora da lista da tela: só o sistema o grava.

**A fila "Para revisar"**

Quando a automação iria desistir de um lead, ele não é desqualificado. Fica na etapa em que está e entra na fila "Para revisar (a Bia ia desqualificar)", que aparece no inbox da equipe. Entram na fila por dois caminhos:

- **Silêncio**: a sequência de mensagens da Bia se esgotou ("Nunca respondeu", "Não preencheu formulário").
- **Dispensa**: a conta deu "sem caso", ou o lead disse "não" ao investimento ou à reserva. Nesse caso a SDR também recebe o aviso de dispensa sugerida, e o lead ouve só a frase de passagem.

Cada linha da fila mostra o motivo, o lead, o atendente, a etapa atual, o que a Bia ia gravar e desde quando. A pessoa tem dois botões:

- **Desqualificar** (com confirmação): grava a desqualificação com o motivo. A mensagem de despedida não é enviada.
- **Assumir**: o lead passa para quem clicou, volta ao inbox e sai da fila.

Nenhum dos dois manda mensagem ao lead. O lead sai sozinho da fila quando volta a escrever, quando sai do funil comercial ou quando uma pessoa muda a etapa dele.

**A expiração de 14 dias**

A linha que fica 14 dias aberta, sem decisão de ninguém e sem o lead ter voltado a escrever, fecha sozinha. O sistema grava a desqualificação que a Bia teria gravado, com o mesmo motivo, e arquiva a conversa. Nenhuma mensagem vai ao lead. Se ele voltar a escrever, a conversa reabre. A verificação roda no máximo uma vez por hora, com até 40 linhas por vez, as mais antigas primeiro. Se a etapa do lead mudou no meio do caminho (reunião marcada, proposta), a linha fecha sem desqualificar. A regra foi aprovada pelo dono em 16/11/2026.

Na prática, isso significa que existem hoje **duas saídas em que um lead é desqualificado sem que uma pessoa tenha olhado o caso**: a expiração dos 14 dias e o "não" do concurso prescrito.

**Do outro lado: a qualificação não tem conferência registrada.** O sistema anota quando a conta foi negativa, mas não barra o contrato nem pede que alguém confirme o qualificado.

Onde mora no sistema: fila em `sp_revisar_desq` (com `origem` silêncio ou dispensa e `acao` desqualificou, assumiu, expirou, voltou a falar, saiu do funil, mudou a etapa); `_dispensa_para_revisar`, `_revisar_desq_entrar`, `_revisar_desq_assumir`, `_revisar_desq_expirar` (`REVISAR_DESQ_EXPIRA_DIAS` = 14); motivos em `MOTIVOS_DESQUALIFICACAO`; chave de emergência `SENTINELA_BIA_DESQUALIFICA` (só "sim" religa); chave `bia_dispensa_pela_equipe`; contagens em `/health` → `laco.revisar_desqualificacao`.

### 2.9 Os números de 03 a 16/12/2026

**Base e confiabilidade**

O estudo leu 32.610 registros de eventos da Bia, 1.766 mudanças de etapa e 12 conversas inteiras. O dia 16/12 entrou parcial.

| O que é exato | O que é estimativa |
|---|---|
| Contagem de eventos e de leads (volume, sinais de leitura por dia) | A classificação de cada lead num resultado e o motivo do manual (regra do autor do estudo aplicada ao texto do registro) |
| | O concurso de cada lead (pela etiqueta atual) |
| | Os tempos |
| | O desfecho (janela curta: 46 dos 119 qualificados são de 14 a 16/12) |

**Volume (exato)**

| Medida | Leads |
|---|---|
| Formulário enviado | 442 |
| Formulário respondido | 279 (62%) |
| Com resultado de diagnóstico | 324 (279 pelo formulário e 45 só pela conversa) |

**Resultado por lead (estimativa, sobre 324)**

| Resultado | Leads | % |
|---|---|---|
| A Bia fechou sozinha (113 qualificado, 6 reserva, 8 sem caso) | 127 | 39 |
| Manual | 93 | 29 |
| Outra fase (TAF, psicotécnico, discursiva): sem resultado automático | 65 | 20 |
| O atendente fechou pela conversa | 25 | 8 |
| A conta pela conversa não fechou (8 sem régua, 3 sem nota) | 11 | 3 |
| Pendente | 3 | 1 |

Leituras desses números:

- Contando só a prova objetiva (259 leads), a Bia fechou sozinha 49%.
- Por semana, a parcela fechada pela Bia foi de 28% (03 a 09/12) e 46% (10 a 16/12). O estudo não diz sobre qual base; os dois números são compatíveis com a base geral de 324.
- Dos 114 qualificados ou em reserva pelo formulário, 96 (84%) saíram com "erradas a conferir": a Bia fechou pela nota, sem saber quais questões ele errou. O estudo detalha dois grupos: PMERJ 2014 acima de 14 pontos (44) e nota já na mínima (35).
- O "sem caso" não vira etapa de desqualificado: fica para revisão.
- O "depende" apareceu em 11 leads, e todos foram a manual.

**Motivos do manual (estimativa, sobre 93)**

| Motivo | Leads | Exemplos |
|---|---|---|
| Falta régua ou lista no Radar | 24 | …7486 (PCPR 2026); …9962 ("para a SDR calcular, errou 20 da lista") |
| Falta a nota | 20 | …4676 (PMERJ 1997); …2255 (PCERJ 2021) |
| Falta saber quais questões errou | 19 | …9880 (nota 17); …3342 (nota 14) |
| A segunda opinião barrou o "sem caso" | 11 | …2862 (nota "10 ou 11"); …3070 (41: acertos ou pontos?) |
| Concurso não identificado | 8 | …5417 (respondeu "São Luís Maranhão"); …6439 (SES-RJ) |
| Limite de 6 falas | 4 | …0794; …4709 |
| Leituras não batem | 3 | …6270; …5178 |
| Falta dizer se quer a reserva | 3 | …1380; …7270 |
| Questões fracas ou fora da lista | 1 | …3769 |

**Por que a Bia não fecha sozinha (estimativa, sobre os 197 leads que ela não fechou)**

| Motivo | Leads | % |
|---|---|---|
| Fase fora da objetiva | 65 | 33 |
| Falta régua ou lista no Radar (24 do manual e 8 da conta pela conversa) | 32 | 16 |
| O atendente fechou antes, pela conversa | 25 | 13 |
| Falta a nota (20 do manual e 3 da conta pela conversa) | 23 | 12 |
| Falta saber quais questões errou | 19 | 10 |

O estudo lista só os cinco maiores motivos; os outros 33 leads estão nos demais motivos do manual e nos pendentes.

**Por concurso (estimativa, pela etiqueta atual)**

| Concurso | Total | Bia sozinha | Manual | Outra fase | Atendente |
|---|---|---|---|---|---|
| PMERJ 2014 | 107 | 68 | 15 | 9 | 13 |
| PCPR 2026 | 34 | 19 | 15 | 0 | 0 |
| Outros e etiquetas antigas | 33 | 1 | 17 | 15 | 0 |
| PMERJ 2024 | 22 | 7 | 10 | 4 | 1 |
| PMERJ 2010 | 17 | 0 | 1 | 15 | 0 |
| PMES 2026 | 12 | 5 | 3 | 4 | 0 |
| PMMA 2026 | 11 | 6 | 4 | 0 | 1 |

As colunas nem sempre somam o total da linha, porque a tabela do estudo não traz os casos pendentes nem os da conta pela conversa que não fechou.

**Sinais de leitura por dia (exato)**

| Sinal | Total em 14 dias | O que significa |
|---|---|---|
| As duas leituras divergiram | 32 | Regra fixa e IA leram diferente |
| A Bia fez a pergunta precisa ao lead | 29 | Consequência da divergência |
| A Bia reconfirmou um dado já dito | 3 | Todos em 16/12 |
| Conta pela foto sem nota | 155 | Ruído: dispara com qualquer documento (RG, holerite) |
| Etiqueta definida pelo formulário | 185 | Não é correção: nos 185 casos só acrescentou o ano à mesma sigla |

Os mesmos sinais, dia a dia (exato):

| Dia | Leituras divergiram | Pergunta precisa ao lead | Reconfirmou dado já dito | Conta pela foto sem nota | Etiqueta pelo formulário |
|---|---|---|---|---|---|
| 03/12 | 2 | 1 | 0 | 14 | 12 |
| 04/12 | 2 | 2 | 0 | 2 | 11 |
| 05/12 | 0 | 0 | 0 | 0 | 3 |
| 06/12 | 0 | 0 | 0 | 0 | 0 |
| 07/12 | 0 | 0 | 0 | 15 | 14 |
| 08/12 | 5 | 5 | 0 | 6 | 15 |
| 09/12 | 2 | 2 | 0 | 21 | 13 |
| 10/12 | 1 | 1 | 0 | 10 | 22 |
| 11/12 | 3 | 3 | 0 | 7 | 18 |
| 12/12 | 0 | 0 | 0 | 0 | 0 |
| 13/12 | 0 | 0 | 0 | 0 | 0 |
| 14/12 | 5 | 4 | 0 | 15 | 24 |
| 15/12 | 7 | 6 | 0 | 38 | 35 |
| 16/12 (parcial) | 5 | 5 | 3 | 27 | 18 |
| **Total** | **32** | **29** | **3** | **155** | **185** |

Os dias com mais divergência foram 15/12 (7), 08/12 (5), 14/12 (5) e 16/12 (5). Em 06/12, 12/12 e 13/12 não houve nenhum sinal. Além disso, o sistema registrou 118 falhas de catálogo ao definir a etiqueta: 60 por ano fora do catálogo e 58 sem decisão.

Onde mora no sistema: `leitura_divergente`, `leitura_pergunta`, `reconfirmou_dado_dito`, `conta_pela_foto_sem_nota`, `etiqueta_form`, `etiqueta_form_ano_fora`, `etiqueta_form_sem_decisao`, todos em `sp_bia_log`.

**Tempos (estimativa)**

A mediana é o tempo do caso do meio: metade dos casos levou até esse tempo.

| Trecho | Mediana | 75% dos casos até | 90% dos casos até |
|---|---|---|---|
| Do envio à resposta do formulário | 3 min | 8 min | 38 min |
| Da resposta ao resultado da Bia | menos de 1 min | 1 min | 25 min |
| Da resposta à passagem ao manual | 13 min | 70 min | 4,5 h |
| Do primeiro evento do dia ao fecho | 20 min | 77 min | 4,6 h |
| Do manual à primeira decisão humana (45 de 93 casos) | 2,1 h | 18,6 h | 68 h |

O ponto mais lento não é a Bia: é a espera por uma pessoa depois que o caso vai a manual. E só 45 dos 93 casos de manual tinham uma decisão humana registrada até 16/12.

**Desfecho: o que a equipe fez depois (estimativa, etapa movida por pessoa até 16/12)**

| Resultado da Bia | Leads | Equipe desqualificou | Avançou | Sem decisão |
|---|---|---|---|---|
| Qualificado ou reserva | 119 | 12 (2 por motivo técnico, 10 por motivo financeiro) | 23 | 86 |
| Sem caso | 8 | 2 | 2 | 4 |
| Manual | 93 | 22 (17 por motivo técnico) | 23 (6 viraram clientes) | 48 |

Na linha do qualificado, as três colunas somam 121, dois a mais que os 119 leads; o estudo não explica a diferença.

O que dá para dizer, com as ressalvas:

- **Erro técnico no qualificado: 2 em 119 (1,7%). É um piso, não a taxa real.** 64 desses leads seguem na etapa "Qualificado" sem ninguém ter tocado, então ninguém conferiu se a conta estava certa.
- **No "sem caso", 2 dos 4 revisados foram contrariados pela equipe.** A amostra é muito pequena.
- **Dos 11 "sem caso" barrados pela segunda opinião, a equipe desqualificou 7 e nenhum virou qualificado.**

### 2.10 Onde a Bia pode errar sem perceber

Esta é a lista completa das quatro partes do estudo. São pontos em que o sistema entrega um resultado sem nenhum sinal de alerta, mesmo podendo estar errado. Os exemplos com final de número vêm das 12 conversas lidas no estudo. O estudo relata cada conversa como um fato, sem apontar a causa; onde um exemplo aparece ao lado de um ponto, a ligação entre os dois é desta seção.

**No caminho do diagnóstico**

1. O qualificado não passa por segunda opinião. Só o "sem caso" passa.
2. A nota é a que o lead declara, e a unidade (acertos ou pontos) é resolvida por aritmética. No lead …9495, "acertei 34" virou 68 pontos; o boletim em foto mostrava 34 pontos e zero em matemática.
3. Régua ou lista errada no Radar contamina toda conta daquele concurso. O atalho editado só é relido antes do "nem com todas as questões".
4. A Bia fecha sem saber quais questões ele errou em dois casos: nota já na mínima, e PMERJ 2014 acima de 14. Foi assim em 96 dos 114 qualificados pelo formulário no período.
5. A mínima presumida de 50% qualifica.
6. O "concurso novo" qualifica sem conta.
7. Ano trocado e cota só são percebidos quando o lead escreve. No lead …3674, a conta usou 34 (nota de 2024) na régua de 2014; a nota de 2014 era 16. No …6821, o anúncio era da PMERJ 2014 e o formulário dizia 2024: a régua de 2024 deu "sem caso" e o atendente tratou como 2014.
8. A fila "Para revisar" expira em 14 dias e desqualifica sem ninguém ter olhado.
9. O clique do atendente em "Qualificado" grava o diagnóstico pela leitura da IA, sem aviso.

**Na régua e no Radar**

10. Três cópias da lista (card, régua, atalho) acertadas à mão. Só a diferença de tamanho é percebida; número trocado com o mesmo tamanho passa.
11. Questão anulada pela banca e ainda não retirada infla o ganho. Depende da rodada de atualização, duas vezes por semana.
12. A tese fraca vale o mesmo que a forte na conta. A regra escrita para a pesquisa ("só entra tese forte ou média") convive com outra instrução, de levantar o máximo de questões ainda que a tese seja fraca.
13. Mínima presumida de 50% quando o edital exige outra. O código registra um caso em que a presumida saiu 30 numa prova de mínima 60, apoiada no total que o lead respondeu. Desde 21/10/2026 a presumida só usa o total da régua ou do atalho.
14. O número digitado no campo "Mínima" do card é tratado automaticamente como mínima confirmada. Se alguém digitar ali uma linha de classificação, ela passa a tirar casos.
15. Nas 11 edições do código, questão sem valor cadastrado vale 1.
16. O cargo é casado por palavras, e o ano por uma tabela de edições iguais. No lead …0512, a conta do cargo estava certa, mas ele tinha três inscrições.
17. A unidade da nota por aritmética (o mesmo do item 2, visto pelo lado da régua).
18. O tipo de caderno só pelo que o lead diz.
19. A conta não tem validade da régua. A marca de "há mais de 7 dias" é só do texto da ficha.
20. O estudo não achou campo de validação jurídica por questão: nada registra que um advogado conferiu aquela tese, nem quando. A força da tese é um texto no fim da descrição da questão.

**Na leitura das respostas**

21. Foto: um dígito trocado pela IA que lê a imagem vira "fala do lead". A conferência seguinte compara contra essa mesma fala, então não pega o erro.
22. Áudio: número mal transcrito entra como fala, sem conferência.
23. Tipo de caderno adivinhado pelos números.
24. Regra fixa e IA concordando no erro. A conferência só confirma que o número está escrito na fala, não o sentido dele.
25. Quando a IA de leitura falha, vale a regra fixa, em silêncio.
26. Cota não lida: a conta usa a mínima da ampla concorrência.
27. Cortes de tamanho: a fala montada a partir da foto é limitada a 1.400 caracteres, e a leitura considera 15 falas de até 600 caracteres. O que passa disso não é lido.
28. Questão em branco tratada como não errada.

**Fora da prova objetiva**

29. Qualifica 100% dos casos: os inviáveis passam como "viável".
30. A fase é detectada por expressão fixa, incluindo a troca para a objetiva.
31. O perfil de nomeação é detectado por expressão fixa.
32. A prescrição é medida pelo ano da edição, não pela homologação. E um TAC que não esteja na lista de exceções do código (hoje só a PMERJ 2014) não é considerado.
33. O "não" do prescrito é lido por expressão fixa e desqualificado sem revisão.
34. O "já teve ação" não é detectado em TAF, psicotécnico, investigação social, títulos e nomeação.
35. A expiração de 14 dias desqualifica sem leitura (o mesmo do item 8).
36. Posição na lista e validade do concurso são as que o lead declara.

**O que as conversas lidas mostraram a mais**

- …7754: o formulário veio com "OUTRO" e o cargo escrito "PC PR", e não casou com a régua. O atendente fechou em 39 minutos, e o lead virou cliente no dia.
- …4127: disse em áudio "acho que foi 15", com "não sei" no formulário. O atendente digitou 15 e qualificou.
- …0823: respondia aos poucos; foi a manual 20 minutos depois da lista e continuou informando as erradas.
- …3070: 41 + 7 = 48, abaixo de 50. O atendente confirmou "sem caso", mas a etapa ficou "Em diagnóstico".
- …8343: régua incompleta, pedido de cota PcD e dúvida de caderno no mesmo caso.
- …4080: a conta usou a nota 6, que ele não disse.
- …3769: ele disse PCERJ, o formulário saiu PMERJ, e ele recebeu a lista e a régua da PMERJ 2024.
- …6439: concurso fora do catálogo (SES-RJ).

### 2.11 O que o sistema não grava hoje e impede medir o acerto

A pergunta "a Bia acerta o diagnóstico?" não tem resposta com os dados de hoje. O estudo conseguiu medir quanto a Bia fecha sozinha, mas não quanto ela acerta. O que falta:

**Sobre a decisão da pessoa**

- **O resultado final de quem decide no manual.** Dos 93 casos de manual, 48 estão sem etapa definida. O motivo "Fora do escopo" foi usado para desinteresse. Falta um registro com o resultado, a nota, as erradas e quem decidiu.
- **O motivo de a equipe contrariar a Bia.** Quando a pessoa muda o resultado, não fica escrito por quê.
- **A conferência do qualificado.** Não há registro de que alguém conferiu a conta de quem a Bia qualificou.
- **O parecer do jurídico.** Fora da objetiva, não existe um campo de "o jurídico confirmou, por este motivo". Existe só uma marca genérica de que o manual foi resolvido.
- **O parecer do advogado e o resultado do processo**, ligados ao diagnóstico que deu origem ao contrato.

**Sobre a conta de cada decisão**

- **A régua usada na hora.** A mínima, o valor da questão e a versão da lista ficam só na ficha atual, sem histórico. Se a régua muda depois, não dá para saber com qual número a decisão foi tomada.
- **O concurso na linha da decisão.** O registro da decisão não traz o concurso e é cortado em 180 caracteres.
- **As questões enviadas ao lead.** O registro guarda só o nome do atalho, não o texto que saiu.
- **A origem e a unidade da nota.** Não fica gravado se a nota veio do formulário, da fala ou da foto, nem se foi tratada como acertos ou pontos.
- **A conferência posterior com o cartão-resposta.** Quando o cartão aparece (na conversa ou na ação), ninguém compara com o que o lead tinha dito.

**Sobre a leitura**

- **Confiança da leitura.** Nenhuma leitura tem nota de confiança.
- **A leitura de mídia.** O registro de eventos guarda só contagens. O texto lido da foto ou do PDF e a "fala" montada a partir dele ficam guardados à parte, mas não existe uma amostra conferida por gente que diga quanto a leitura de foto e a transcrição de áudio acertam.
- **Uma amostra de referência.** Não existe um conjunto de conversas (o estudo sugere de 100 a 200) rotulado por especialista, com nota, erradas, edição e resultado corretos, contra o qual medir a Bia.

**Sobre a régua**

- **Quem validou cada tese e quando.**
- **A data de conferência de cada campo da régua.**
- **A data da homologação de cada concurso.**
- **A modalidade de cota e o tipo de caderno do lead**, coletados como dado e não só como texto solto.

Sem esses registros, três perguntas ficam sem resposta: quantos qualificados estavam errados (o 1,7% é só o piso), quantos "sem caso" estavam errados (4 revisados em 14 dias) e qual das entradas mais erra (formulário, fala, áudio ou foto).

Onde mora no sistema: decisões em `sp_bia_log` (`funil_diagnostico`, `bia_decide`, `segunda_opiniao`, `dispensa_vira_revisao`, `desq_expirou`); etapas em `sp_estagio_log`; fila em `sp_revisar_desq`; marca do manual resolvido em `diag_manual_ok`; conta do lead em `funil_diag`; leitura de mídia em `sp_leitura_midia`.

---

## 3. Os erros que identificamos

Esta seção reúne tudo o que as medições de dezembro de 2026 encontraram de errado no atendimento: na conversa da Bia (a IA que atende os leads pelo WhatsApp), nas mensagens que saem sozinhas, no diagnóstico, no formulário, na passagem para a equipe e no sistema em volta. Os erros estão agrupados por tipo, e não por relatório. Cada um traz o que é, quantas vezes apareceu e em qual medição, exemplos reais, a consequência e a causa, quando a fonte aponta uma.

Alguns termos se repetem e ficam explicados aqui:

- **Lead:** a pessoa que chamou o escritório no WhatsApp. Aparece sempre como "…" e os quatro últimos dígitos do telefone.
- **Lista:** a lista de questões passíveis de anulação de um concurso, que o anúncio promete e a Bia manda ao lead.
- **Régua:** os dados do concurso que a conta usa (a nota mínima de aprovação, quantas questões a lista tem e quanto vale cada uma).
- **Mínima:** a nota mínima de aprovação do edital. É ela que decide se há caso, e não a nota de corte das vagas.
- **Formulário:** o formulário de qualificação que a Bia manda no WhatsApp para o lead conferir e completar (concurso, ano, cargo, nota, renda).
- **Follow-up, lembrete e modelo:** mensagens que saem sozinhas para quem parou de responder. "Modelo" é a mensagem pré-aprovada pelo WhatsApp, a única que pode sair depois de 24 horas sem resposta do lead.
- **Cartão de urgências:** o cartão no topo da tela de atendimento que mostra à equipe quem está esperando resposta.
- **Etapa:** a coluna do funil em que o lead está (Qualificado, Proposta apresentada e assim por diante).
- **Especialista:** como a Bia chama a pessoa do Comercial que assume o lead depois dela. Nos registros do sistema essa pessoa aparece como "SDR".
- **Mediana:** o valor do meio de uma lista de tempos. Metade dos casos ficou abaixo dele e metade acima.

### As sete medições usadas nesta seção

| Medição | Período | O que olhou | Tamanho | Resultado geral |
|---|---|---|---|---|
| Auditoria comercial de 11/12/2026 | Um dia (sexta-feira) | Todas as conversas do Comercial com mensagem no dia: Bia e equipe | 126 conversas | 34 conversas (27%) terminaram o dia sem atendimento adequado |
| Avaliação da Bia de 14/12/2026 | Um dia | A conversa da Bia, com nota de 0 a 10 | Mais de 64 conversas (o número exato não está na fonte) | Nota média 5,3 |
| Medição do checklist | 14/12/2026, com trechos de 08/12/2026 a 11/12/2026 | Cada momento em que a Bia ou um atendente fez uma pergunta do roteiro de vendas | 303 momentos em 101 conversas | 29% ajudaram, 38% foram neutros, 33% atrapalharam |
| Auditoria dos leads do Maranhão | Leads de 10/12/2026 a 15/12/2026, auditados em 15/12/2026 | Bia, envios automáticos, cartão de urgências e equipe | 64 leads | Bia 5,3; equipe 3,3 |
| Reavaliação da Bia de 16/12/2026 | Um dia | A conversa da Bia, com nota de 0 a 10 | 64 conversas, 266 apontamentos de erro | Nota média 5,4 |
| Conferência dos 180 diagnósticos | Casos de dezembro de 2026, quase todos de 03/12/2026 a 16/12/2026 (a fonte não traz o período exato) | Cada diagnóstico comparado com o critério do dono | 180 casos | Quando decidiu sozinha, a Bia acertou 87 de 95 (92%) |
| Estudo de 14 dias do diagnóstico | 03/12/2026 a 16/12/2026 (16/12/2026 parcial) | Os registros do sistema e 12 conversas lidas | 324 leads com desfecho de diagnóstico | A Bia fechou sozinha 127 (39%) |

Cinco avisos de leitura valem para a seção inteira:

- **As medições não se somam.** O mesmo lead e o mesmo erro podem aparecer em mais de uma. Cada número vale dentro da sua medição.
- **A comparação entre 14/12/2026 e 16/12/2026 é entre dois dias diferentes, com leads diferentes.** Serve como indicação, não como prova. A avaliação de 14/12/2026 teve mais conversas que a de 16/12/2026, e a fonte não traz quantas. Por isso, onde o total caiu pouco, não se afirma melhora por conversa.
- **As duas notas 5,3 são de medições diferentes.** Uma é a avaliação da Bia de 14/12/2026. A outra é a nota da Bia nos 64 leads do Maranhão.
- **Várias contagens são julgamento de quem leu cada conversa.** É o caso da gravidade de cada erro, do "dava para fechar sozinha" da conferência e do efeito de cada pergunta do checklist. Onde a fonte marca um ponto como hipótese ou estimativa, isso está dito no texto.
- **Parte dos erros foi medida antes de uma correção.** Esta seção descreve o que foi encontrado. O que já foi corrigido e o que está em correção fica nas seções seguintes. Onde a própria fonte avisa que a regra já mudou, o aviso está no item.

Na reavaliação de 16/12/2026, das 64 conversas, nenhuma foi exemplar (nota 9 a 10), 17 foram boas (7 a 8), 24 cumpriram o papel com falhas (5 a 6,5), 20 atrapalharam (3 a 4,5) e 3 tiveram erro grave (0 a 2,5). Só entre os 56 leads reais a média foi 5,6. Os 8 contatos que não eram leads tiveram média 4,0.

---

### 3.1 Erros de conversa da Bia

O quadro abaixo é o ponto de partida. Ele conta os apontamentos de erro da reavaliação de 16/12/2026 (266 no dia, cerca de 4 por conversa) e compara com a avaliação de 14/12/2026, onde há referência.

| Tipo de erro | Vezes em 16/12/2026 | Conversas | Em 14/12/2026 | Leitura da fonte |
|---|---|---|---|---|
| Falhas diversas ("outro") | 72 | 51 | sem referência | – |
| Afirmação sem base ("fato inventado") | 51 | 31 | cerca de 25 | Piorou: dobrou, com menos conversas |
| Perguntou de novo | 32 | 18 | cerca de 40 | Igual: total menor, mas menos conversas |
| Várias perguntas | 26 | 26 | cerca de 38 | Provável melhora: caiu cerca de um terço |
| Follow-up fora de contexto | 21 | 21 | 13 | Piorou |
| Não respondeu primeiro | 17 | 17 | cerca de 20 | Igual |
| Repetiu mensagem | 15 | 13 | sem referência | – |
| Segurou a lista | 11 | 11 | sem referência | – |
| Falou com quem não é lead | 7 | 7 | sem referência | – |
| Concurso errado | 6 | 6 | sem referência | – |
| Conta errada | 5 | 5 | sem referência | – |
| Preço indevido | 3 | 3 | sem referência | – |

O follow-up fora de contexto é um envio automático e está no item 3.2.1. Os demais vêm a seguir, um a um.

#### 3.1.1 Perguntar de novo o que o lead já disse

**O que é.** A Bia pede concurso, ano, cargo, nota, fase ou questões que o lead já informou na mesma conversa, às vezes um minuto depois de ela mesma ter anotado o dado.

**Quanto apareceu.**

- Avaliação de 14/12/2026: cerca de 40 vezes.
- Reavaliação de 16/12/2026: 32 vezes, em 18 conversas. Pela gravidade dada na avaliação: 2 graves, 7 altas, 17 médias, 6 baixas ou leves.
- Auditoria do Maranhão: é a primeira das cinco falhas mais frequentes da Bia. O relatório sobre esses mesmos leads estima cerca de 12 conversas com esse erro.
- Conferência dos 180 diagnósticos: aparece em casos que foram para uma pessoa sem necessidade. No …4127 a Bia pediu a nota quatro vezes depois de o lead já ter dito "acho que foi 15" (item 3.4.3); no …9853 perguntou a nota três vezes (item 3.3.7); no …8266 perguntou de novo as questões erradas (item 3.3.3).

**Exemplos.**

- …0662, 16/12/2026, entre 09:50 e 10:02: seis apontamentos na mesma conversa. Às 09:54 a Bia perguntou "E você lembra a sua nota?", um minuto depois de ela mesma escrever "Anotado: 45 pontos no total". Às 10:02 pediu "qual é o concurso e em que fase você foi eliminado", um minuto depois de escrever "o seu concurso é a Polícia Civil de 2021".
- …8343, 16/12/2026, 09:42: perguntou se a prova era de 2025 ou 2026 depois de o lead escrever 2026 quatro vezes e de ela mesma confirmar, às 09:36, "Sim, a prova foi em 2026, anotado".
- …3700, 15/12/2026: cobrou a nota quatro vezes entre 13:44 e 16:39. O lead tinha dito "45" às 12:50.

Outros casos do mesmo tipo: …8152 (16/12/2026, 10:32: "Só falta um dado seu: você lembra a sua nota na prova objetiva?", quando o lead tinha dito "Prova 52" às 09:15 e a Bia já havia repetido o 52 em quatro mensagens; a cota foi perguntada três vezes) e …4906 (um dos dois leads com esse final; 14/12/2026: concurso e ano perguntados três vezes entre 17:03 e 17:06).

**Consequência.** O lead tem de repetir, e a conversa se arrasta. No …8343 a Bia levou cerca de 30 minutos e 18 mensagens para um diagnóstico que o lead entregou quase todo nos primeiros minutos. Na medição do checklist, o …3266 reclamou "Já respondi" e o …6996 corrigiu a nota duas vezes porque não foi ouvido. A auditoria do Maranhão põe esse erro entre os três motivos de a Bia travar a conversa.

**Causa.** As fontes apontam duas origens concretas, além da própria Bia não reler a conversa:

- O formulário passa por cima do que foi dito. No …3700, o formulário veio com "não sei" e apagou o 45 que o lead tinha informado (item 3.4.3).
- Os lembretes automáticos têm texto fixo e pedem o que já foi dado (item 3.2.1).

#### 3.1.2 Fazer várias perguntas na mesma mensagem

**O que é.** A regra é uma pergunta por vez. A Bia manda duas ou três juntas, às vezes numeradas, ou emenda uma pergunta na outra sem esperar a resposta.

**Quanto apareceu.**

- Avaliação de 14/12/2026: cerca de 38 vezes.
- Reavaliação de 16/12/2026: 26 vezes, em 26 conversas (7 médias e 19 baixas ou leves). A fonte lê como provável melhora.

**Exemplos.**

- …4257, 16/12/2026, 12:10: três perguntas numeradas, todas já respondidas. Na mesma conversa, às 12:06, a Bia fez uma pergunta e dez segundos depois mandou o formulário.
- …3767, 16/12/2026, 15:15: "me responde três coisas: 1) Você recebeu o laudo... 2) Já foi aprovado em outro psicotécnico... 3) Em que data saiu o resultado?".
- …5989, 16/12/2026, 11:35 e 11:36: a mesma pergunta em três versões, sem esperar resposta.

Na auditoria do Maranhão, o …8872 recebeu três perguntas emocionais seguidas (14/12/2026, 17:37 a 17:39) quando tinha uma dúvida prática.

**Consequência.** A pergunta se perde. No …3933 (16/12/2026, 11:44) a Bia perguntou "O que essa vaga na PM representa para você?" e dez segundos depois mandou o formulário; a pergunta ficou sem resposta. É um erro de gravidade menor que os outros: na reavaliação, 19 das 26 ocorrências foram classificadas como baixas ou leves.

**Causa.** A fonte não aponta.

#### 3.1.3 Não responder primeiro a pergunta do lead

**O que é.** O lead faz uma pergunta direta (preço, se tem chance, se é robô, como funciona) e a Bia segue o roteiro: faz outra pergunta, manda a lista ou manda o formulário, sem responder.

**Quanto apareceu.**

- Avaliação de 14/12/2026: cerca de 20 vezes.
- Reavaliação de 16/12/2026: 17 vezes, em 17 conversas (5 altas, 10 médias, 2 baixas).
- Medição do checklist: em 97 dos 303 momentos, a pergunta do lead tinha ficado sem resposta.

**Exemplos.**

- …0420, 16/12/2026, 13:56: o lead escreveu "Vc é robô ?". A Bia respondeu "Anotado: Polícia Militar do Maranhão, prova deste ano. Uma pessoa da nossa equipe vai conferir o seu caso aqui mesmo". Mais tarde o lead pediu o número da OAB "porque tem muitos golpes hoje em dia".
- …0289, 16/12/2026, 11:01: o lead escreveu "Zerei história prova verde". A Bia não respondeu a isso. Era a informação central do caso: a avaliação aponta que ela não ligou o zero em História às questões 21, 22 e 24 da lista, nem tratou da diferença entre a prova verde e a azul.
- …5315, 14/12/2026, 12:46: perguntou o valor duas vezes e recebeu "quem apresenta os valores é a especialista… Antes, há quanto tempo você se prepara?". Seis minutos depois desistiu: "vou pensar nessa possibilidade… Muito obrigado".

Outros casos de 16/12/2026: …4257 às 12:01 (pediu os custos e não recebeu nem a resposta fixa de que a especialista trata de valores), …2762 às 08:18 (perguntou se ainda pode entrar na Justiça depois de uma fratura no fêmur e recebeu só a lista) e …7498 às 09:00 ("Com sinceridade, você acha que dá pra voltar?" respondido com "A conta fina e o que ela significa para você é com ela").

**Consequência.** É o número mais forte da medição do checklist:

| Situação | Momentos | Ajudou | Atrapalhou |
|---|---|---|---|
| A pergunta do lead ficou sem resposta | 97 | 4 | 60 |
| Não havia pergunta pendente, ou ela foi respondida | 206 | 85 | 39 |

A mesma pergunta do roteiro funciona quando o lead não está esperando nada e dá errado quando ele está esperando uma resposta.

**Causa.** Segundo a medição do checklist, o problema é o momento: o roteiro é seguido mesmo com uma pergunta do lead em aberto. No caso do preço, a Bia usa a resposta fixa ("quem apresenta os valores é a especialista") e emenda uma pergunta de histórico. O item 3.5.7 mostra o mesmo erro na equipe.

#### 3.1.4 Afirmar sem base ("fato inventado")

**O que é.** A Bia afirma como certo algo que não está na conversa nem na base aprovada: que o lead tem chance, que uma lei obriga o juiz, que o prazo não é problema, que a especialista fala "agora". É o erro que mais cresceu.

**Quanto apareceu.**

- Avaliação de 14/12/2026: cerca de 25 vezes.
- Reavaliação de 16/12/2026: 51 vezes, em 31 das 64 conversas (1 grave, 14 altas, 25 médias, 11 baixas ou leves). A fonte lê como piora: dobrou, com menos conversas.
- Auditoria do Maranhão: "conta ou informação errada" é a quinta falha mais frequente da Bia. O …7218 ouviu um "corte de 69" inventado (14/12/2026, 15:58), e o …7575 ouviu duas vezes que o caderno de prova era único (14/12/2026, 14:25 e 14:29); o Alan teve de desmentir.
- Auditoria comercial de 11/12/2026: a promessa "a especialista assume" sem ninguém aparecer foi contada em pelo menos 9 casos (item 3.5.1).

**Os cinco padrões que se repetem, com exemplos de 16/12/2026.**

1. **Chance ou tese afirmada antes de qualquer análise.**
   - …1560, 11:02: "Tem chance sim", sem saber a nota. Às 11:13 o especialista disse que abaixo de 14 pontos a ação fica inviável naquele concurso. O lead respondeu: "Já até desisto".
   - …4591, 13:54: o lead disse que perdeu a data de entrega de títulos. A Bia: "a especialização que você tem entra como título, sem problema. Aliás, a gente não fica preso aos prazos do edital: o nosso pedido é judicial."
   - …5273, 10:07 (o único apontamento desse tipo classificado como "grave"): "ter entrado com ação antes e ter perdido, com o recurso do Estado, não fecha o caso... então ainda dá para agir". Foi dito sem ver o processo.
2. **Lei, acordo ou prazo citados como garantia.**
   - …8333, 13:42: "a Lei 10.516 obriga o juiz a lançar esses pontos para quem entrar na justiça". A avaliação registra que a frase não tem base que se possa conferir no material da conversa: a lista do escritório só fala em "processo judicial mais célere".
   - …8690, 12:28: disse a quem tinha desistido do certame que o prazo "foi restaurado por um Termo de Ajustamento de Conduta (TAC)..., então dá para entrar normalmente". Às 12:42 o especialista corrigiu: o caso dele foge da regra geral daquele acordo.
3. **Promessa de especialista "agora" ou "em instantes" que não veio.**
   - …5642, 12:05: "A especialista fala com você por aqui agora". Ninguém da equipe escreveu depois; o caso foi escalado às 12:25 e de novo às 16:34.
   - …8152, 10:33: "Vou pedir para a especialista te responder em instantes". Ninguém escreveu.
   - …3954, 15/12/2026, 21:26: "Uma pessoa da equipe assume a sua conversa amanhã, a partir das 9h", repetido às 21:31 e 21:33. Nenhum atendente escreveu em 16/12/2026.
   - A medição do checklist (14/12/2026) registra a mesma falha com a frase "uma pessoa da equipe confere com você": a pessoa não apareceu em …5722, …0765 e …6230.
4. **Frases padrão de otimismo.** "Cada questão anulada pode te fazer subir centenas de posições" apareceu em …8333, …7536, …5823, …8758 e …5089, sem dado de classificação. "Existe caminho concreto para buscar a sua vaga" e "isso pesa a seu favor" entram no mesmo grupo.
5. **Pressão de urgência sem base.**
   - …9636, 12:22: "A urgência é requisito da liminar, e cada dia de espera enfraquece o pedido", logo no segundo contato.
   - …4362, 11:17: "quanto mais tempo passa, mais fraco fica um pedido de urgência na Justiça", num caso que a equipe recusou minutos depois.

Há ainda a leitura errada tratada como fato. No …4591 (11:39 a 11:47), o lead escreveu que ficou em 90º na cota, e a Bia respondeu "Com 90 pontos na cota..." e "o seu resultado é muito forte". A prova tinha 70 questões.

**Consequência.** O lead recebe uma expectativa que a equipe desmente minutos depois, e parte deles desiste ali ("Já até desisto"). O relatório dos leads do Maranhão registra que contas e informações contraditórias tiraram credibilidade. Há também o risco jurídico: a auditoria comercial lembra que promessa de resultado não pode sair (regra da OAB).

**Causa.** Para as frases de otimismo, a avaliação aponta que o texto é igual em conversas diferentes e parece ser um bloco padrão do roteiro (…7536 e …5823 receberam a mesma frase). Para a promessa de especialista, a auditoria de 11/12/2026 registra que desde 10/12/2026 a Bia só diz "agora" ou "em instantes" com alguém do Comercial on-line, e conclui que isso não basta: falta a pessoa responsável de fato responder.

#### 3.1.5 Raciocínio interno vazado para o lead

**O que é.** A Bia manda ao lead um trecho do próprio raciocínio, como se estivesse pensando em voz alta sobre o horário ou sobre a ordem das mensagens.

**Quanto apareceu.** Reavaliação de 16/12/2026: 3 conversas. A avaliação contou esses casos dentro de "falhas diversas", com gravidade alta em dois deles. Não há referência de 14/12/2026.

**Exemplos (16/12/2026).**

- …7709, 10:42: "Não: agora são 10h42, então é Bom dia" e, na mesma mensagem, "Não, espera: a lista vem primeiro."
- …5095, 10:01, 10:04 e 10:09: "Não: o contexto diz Bom dia, então sigo com ele."; "Bom dia, não, pelo horário que o sistema me passa agora é bom dia."; "Não: agora são 10h08 de quarta-feira, então o certo é bom dia, e sigo com ele."
- …5560, 11:30: o lead só tinha escrito "PPRJ" e recebeu "Não: agora são 11h30, então é Bom dia". A Bia também não registrou o concurso nem pediu o ano.

**Consequência.** A mensagem não faz sentido para quem lê e deixa claro que é uma máquina falando sozinha. O …5095 terminou com nota 2,5, uma das três piores do dia.

**Causa.** A fonte não aponta. A recomendação é bloquear esse vazamento no mesmo ajuste que faz a Bia consultar o que o lead já disse.

#### 3.1.6 Mensagem repetida

**O que é.** A Bia manda de novo a mesma lista, a mesma frase ou a mesma saudação, na mesma conversa.

**Quanto apareceu.** Reavaliação de 16/12/2026: 15 vezes, em 13 conversas (1 alta, 6 médias, 8 baixas ou leves). Sem referência de 14/12/2026.

**Exemplos (16/12/2026).**

- …0289, 11:01: reenviou a lista da PMERJ 2014 um minuto e meio depois de já ter mandado, em resposta ao "Zerei história prova verde".
- …7857, 17:35: o lead mandou uma imagem e recebeu de novo a lista inteira, idêntica à das 13:24, sem nenhuma menção à imagem.
- …4362: "Vou te passar agora para a especialista" às 11:03, 11:06 e 11:22; a frase "caso funcional, e não de prova" apareceu em seis mensagens.

Outros casos: …1811 (três mensagens seguidas abrindo com "Boa tarde", às 14:09 e 14:12, e a decisão real anunciada duas vezes) e …9636 (a mesma frase em três mensagens seguidas, às 12:19, 12:22 e 12:27).

**Consequência.** Tira naturalidade e, quando a repetição entra no lugar de uma resposta (…0289, …7857), deixa o lead sem retorno ao que ele acabou de dizer.

**Causa.** A fonte não aponta.

#### 3.1.7 Tratar como lead quem não é lead

**O que é.** Vendedor, engano, curioso ou caso fora da área do escritório recebe o roteiro inteiro: pergunta de concurso, formulário, cobrança.

**Quanto apareceu.**

- Reavaliação de 16/12/2026: 7 vezes, em 7 conversas (1 grave, 3 altas, 2 médias, 1 baixa). Os 8 contatos que não eram leads tiveram média 4,0, contra 5,6 dos leads reais. Os três piores atendimentos do dia são desse grupo.
- Auditoria comercial de 11/12/2026: pede o encerramento automático de engano, robô e spam e cita três conversas (…0395, …3105 e …0130). A última gerou chamado de resgate às 21:09 sem motivo.

**Exemplos (16/12/2026).**

- …7664 (nota 2): o contato escreveu "Estou vendendo semijoias banhadas a ouro". A Bia respondeu às 11:24: "vamos olhar o seu caso com calma. Qual concurso você fez e em que ano foi a prova?". Às 15:23 saiu a cobrança automática.
- …3683 (nota 1,5): só queria saber de inscrição e disse que não fez prova. Foi perguntado sobre a fase da eliminação e a nota, recebeu a cobrança da nota às 17:13, avisou que ia bloquear, e ainda recebeu o formulário às 17:17 e a cobrança do formulário às 17:49.
- …4362 (nota 3): servidora perguntou sobre enquadramento funcional. A Bia reconheceu que o caso era "de enquadramento funcional, e não de prova" e mesmo assim mandou o formulário às 11:03 e seguiu pedindo contracheque, ofício e edital por 25 minutos e 13 mensagens.

Do outro lado, a mesma reavaliação registra dois encerramentos corretos: …8676 às 11:33 ("não consigo te indicar uma ação nesta prova") e …0353 às 14:39 (disse que o escritório não atende aquele caso e não mandou formulário).

**Consequência.** Não há venda a perder, mas há desgaste (o …3683 ameaçou bloquear o número), mensagens gastas e ruído para a equipe, que recebe chamados de quem não é lead.

**Causa.** A recomendação da fonte mostra onde está a falha: nenhum formulário ou lembrete deveria sair depois que a Bia encerrou o caso ou viu que não é lead. Hoje o envio automático não olha esse contexto (item 3.2).

#### 3.1.8 Preço indevido

**O que é.** A regra é a Bia não negociar preço. Quando o lead pergunta, ela usa a resposta fixa de que a especialista apresenta os valores; e a pergunta do investimento mínimo tem hora certa, depois do formulário. O erro é falar de valor fora disso.

**Quanto apareceu.**

- Reavaliação de 16/12/2026: 3 vezes (todas médias). A mesma avaliação registra que a resposta fixa foi usada corretamente em …1811 (14:07) e …0662 (09:42).
- Conferência dos 180 diagnósticos: no …7009 (03/12/2026), a Bia disse o preço antes de passar o caso.

**Exemplos (16/12/2026).**

- …8333, 13:45: o lead tinha dito "No momento ainda não" e "Estou pesquisando", e o formulário marcava "Sem renda no momento". A Bia repetiu o preço em tom de negociação: "Além dos R$ 1.500 à vista, também dá para fazer em 12x de R$ 149... caberia no seu orçamento hoje?".
- …5642, 11:00: "pedimos os pontos para você, sem custo adicional".
- …9636, 12:29: o lead só disse "Preciso verificar" e a Bia puxou o assunto: "O que te falta hoje pra decidir seguir com essa ação: é o valor, a chance real do caso, ou algo mais?".

**Consequência.** A Bia entra numa negociação que é da pessoa, com quem já sinalizou falta de renda.

**O outro lado do mesmo assunto.** A medição do checklist mostra que segurar o preço de quem já pediu duas vezes também perde o lead (…5315, …5369, …3266 e …8561, no item 3.5.7). A regra proposta ali é que preço pedido duas vezes nunca fique sem resposta, nem que seja uma faixa.

#### 3.1.9 Segurar a lista, não mandar ou mandar a lista errada

**O que é.** O anúncio promete a lista de questões. O erro tem três formas: a Bia segura a lista até o lead preencher o formulário, promete e não manda, ou manda a lista de outra edição ou de outro concurso.

**Quanto apareceu.**

- Reavaliação de 16/12/2026: a lista foi segurada em 11 conversas (6 altas, 3 médias, 2 baixas). No mesmo dia ela saiu na ordem certa, antes do formulário, em 20 conversas.
- Leads do Maranhão: a lista não foi mandada, ou foi segurada para cobrar o formulário antes, em pelo menos 10 conversas. É a segunda falha mais frequente da Bia naquela auditoria.
- Auditoria comercial de 11/12/2026: lista prometida ("já vou te enviar") e não enviada em …5133, …7583, …1280 e …0243.

**Exemplos.**

- …8343, 16/12/2026, das 09:36 às 09:52: o formulário saiu antes da lista. O lead pediu "gostaria de ver qual que são elas" e ouviu "só consigo te mandar a lista certa quando o concurso estiver identificado aqui", com o concurso já dito. Às 09:43: "Falta só uma coisa do seu lado: o formulário". A lista só saiu às 09:52, depois do formulário respondido.
- …5879, 16/12/2026, 15:04: "Vou te mandar a lista de questões passíveis de anulação... Confira quais você errou:", seguido de nada. Às 17:34 a Bia admitiu "a lista não saiu" e não a enviou. Às 18:26 mandou o formulário, sem a lista. O lead tem 58 pontos e faltam 3.
- …8936, 14/12/2026, 11:27: a Bia disse "não consigo te mostrar a lista". O lead pediu a lista três vezes.
- …6487, 11/12/2026, 07:21: o lead pediu a lista e recebeu o formulário.
- …2626, 16/12/2026, 10:57: a lista foi prometida e nunca enviada.

Lista errada:

- …5307, 16/12/2026, 12:25: o lead disse "Quero ser aprovado na PMERJ 2023" e recebeu a lista da PMERJ 2014, sem aviso da diferença de edição.
- …5823, 16/12/2026, 14:11: o lead disse "Polícia militar Es" e a Bia seguiu com a lista de outro concurso. A lista certa só veio às 17:50, mais de três horas depois.
- …3801 (conferência dos 180), 08/12/2026, 15:23: o atendente pediu desculpas "pela confusão da nossa assistente automática antes, que puxou a lista da prova de 2024" para um concurso de 2012.

**Consequência.** O lead não recebe o que o anúncio prometeu e para de responder antes de qualquer conta. No Maranhão, dos 17 casos viáveis ou prováveis, 9 nunca ouviram preço. Leads a 2 pontos da mínima ficaram sem a lista: …7816 e …6066 (48 pontos, precisavam de 2).

**Causa.** As fontes apontam três:

- **A ordem antiga**, que punha o formulário antes da lista. A reavaliação de 16/12/2026 registra que as correções mudaram essa ordem, e que ela ainda falhou em 11 conversas.
- **Edição não cadastrada ou não reconhecida.** No Maranhão a Bia ficou sem a lista da PM MA 2026 em 7 leads (…3099, …8343, …2445, …3437, …5517, …5430, …6487) e da PC MA em 11/12/2026 em 3 (…0243, …6066, …9920). O sistema não reconhecia escritas como "PM - MA" ou "OUTROS".
- **A Bia dizer que "uma pessoa da equipe confere"** uma lista que ela mesma poderia mandar (…9696 e …7536, em 16/12/2026; …4143, em 15/12/2026, cuja lista já tinha saído sozinha para outros dois leads).

#### 3.1.10 Concurso errado

**O que é.** A Bia presume um concurso que o lead não disse, ou segue com a edição errada depois de o lead dizer a certa.

**Quanto apareceu.**

- Reavaliação de 16/12/2026: 6 vezes (3 altas, 3 médias).
- Conferência dos 180 diagnósticos: 17 casos com concurso ou ano trocado, 3 deles com veredito errado (item 3.3.3).

**Exemplos (16/12/2026).**

- …1380, 09:36: "Para eu conferir o seu caso no PCERJ 2021, preciso saber em que fase você foi eliminado." O lead nunca tinha dito o concurso e respondeu: "Não foi PCERJ".
- …5089, 12:16: o lead pediu "a prova agora mais recente" e disse "A de 2014 eu não lembro mais". A análise saiu sobre 2014: "Sua nota foi 20: você já alcançou a nota mínima do edital (20)". A especialista corrigiu para 2024.
- …5095, 10:01: "em que fase você foi eliminado no concurso de Delegado". O lead só tinha escrito "Ok".

**Consequência.** A lista, a régua e a conta saem todas do concurso errado. É a origem do erro mais grave da conferência (o …6821, no item 3.3.2).

**Causa.** A conferência aponta que o sistema acha o concurso pelo campo do formulário ou pela etiqueta do anúncio, e não pelo que o lead escreveu (itens 3.3.3 e 3.4.4).

#### 3.1.11 Conta errada dita ao lead

**O que é.** A Bia diz ao lead um número de pontos que não confere: soma o valor errado por questão, conta questões que ela mesma disse terem pouca chance, ou fecha a conta sobre uma nota que o lead não confirmou.

**Quanto apareceu.**

- Reavaliação de 16/12/2026: 5 vezes (1 alta, 3 médias, 1 baixa).
- Auditoria do Maranhão: +1 ponto por questão anulada onde o certo seria +2, em …0943 (15/12/2026, 10:54) e …3163 (15/12/2026, 13:01).
- Conferência dos 180 diagnósticos: 3 contas erradas na PM MA 2026, com o veredito certo (item 3.3.4).

**Exemplos (16/12/2026).**

- …5823, 17:53: "com todas, você pode chegar a 73". A soma incluía 12 questões sobre as quais ela tinha dito, dois minutos antes, que "a especialista não vê grandes possibilidades de anulação". O teto realista era 61.
- …8902, 12:10: "a sua pontuação sobe para 52". O Alan corrigiu às 12:35: de 49 para 55 pontos.
- …3933, 12:09: o lead informou cinco itens, um deles em branco. A Bia fechou "errou 4... a sua pontuação sobe para 53". Pelo critério que o especialista usou no mesmo dia em outro caso (errada vale 2, em branco vale 1), seriam 58.

**Consequência.** O lead ouve um número da Bia e outro da pessoa. No Maranhão, isso aconteceu em …6996, …0943, …6225, …5270 e …7575 e, segundo o relatório, tirou credibilidade.

**Causa.** A conferência dos 180 diagnósticos identifica a origem das contas da PM MA: a Bia somou 1 ponto por questão numa prova de certo ou errado, em que a anulada que o lead errou vale 2 e a em branco vale 1. A auditoria do Maranhão acrescenta que encontrou +1 e +2 usados em leads diferentes e que a regra precisa ser padronizada por edição e confirmada pelo jurídico.

#### 3.1.12 Outras falhas de conversa

A reavaliação de 16/12/2026 juntou em "outro" 72 apontamentos, em 51 conversas. A maioria é de gravidade baixa (46 baixos ou leves, 24 médios, 2 altos). Os dois altos são os vazamentos de raciocínio do item 3.1.5. Os demais padrões:

- **Bloco institucional longo no meio do diagnóstico** ("São 12 anos dedicados só a concurso público... clientes em 22 estados"): …3933 às 11:41, …3767 às 15:14, …9696 às 14:28. Na auditoria do Maranhão, o …7218 recebeu esse bloco logo depois de dar a nota (14/12/2026, 16:01) e a conversa morreu ali. Na medição do checklist, a etapa de autoridade ajudou 5 vezes e atrapalhou 7.
- **Saudação repetida no meio da conversa**, como se estivesse começando: …8343 às 09:38 e 10:04, …8152 às 09:10, 09:13 e 09:14, …5989 às 11:36.
- **Emoção atribuída que o lead não sentiu ou tinha acabado de negar:** …1811 às 14:06 ("Essa frustração é justa", depois de o pai dizer que o filho se sente "normal") e …9636 às 12:29 ("imagino o peso de ficar de fora por tão pouco", a um lead que está classificado).
- **Leitura errada do que o lead escreveu:** …8152 às 10:46 (o lead escreveu "Redação 36,75" e a Bia respondeu "Anotado: redação 36. Sobre a 75, você havia dito que não errou").
- **Mensagens que se contradizem:** …8690 às 12:39 e 12:40 ("o seu caso já está completo do meu lado" e, um minuto depois, "Já estou analisando o seu caso") e …0662 às 09:46 ("o que precisávamos do seu lado já está completo", seguido de novos pedidos de cartão-resposta, cargo, fase, nota, formulário e sentença).
- **Comentário sem tato:** …8676 às 11:30 ("Como 16 é uma nota bem abaixo do que a maioria faz").
- **Nome ou tratamento trocado:** …9984 (um nome até 10:42 e outro nos lembretes das 11:13 e 13:13) e …8249 às 12:04 ("A especialista já está com o seu caso", quando o responsável é um atendente homem que já tinha se apresentado).
- **Mensagem que não pôde ser aberta, sem aviso:** …9467 às 12:59 e …6165 às 15:24. A Bia não disse que não conseguiu ver o conteúdo nem pediu para reenviar em texto (item 3.6.4).
- **Passagem prematura:** …9681 às 09:55 (chamou a especialista sem o estado do concurso, que ela mesma tinha pedido; o Alan precisou perguntar às 09:57).
- **Primeira mensagem sem cumprimento nem apresentação**, abrindo direto na lista: …3848 às 13:08, …6847 às 12:13, …5307 às 12:25.

---

### 3.2 Erros dos envios automáticos

São as mensagens que saem sozinhas, por relógio: os lembretes, a cobrança do formulário, os follow-ups de quem parou de responder, a reativação de leads antigos e o pedido de avaliação. O erro comum a quase todas é o mesmo: o envio não olha o que aconteceu na conversa.

#### 3.2.1 Lembrete fora de contexto

**O que é.** O lembrete tem texto fixo e vai para quem não se encaixa nele. O mais comum é "Ainda estou aqui com o seu caso aberto, só preciso da sua nota para fechar a conta", enviado a quem nunca teve nota pedida, não fez prova ou tem um caso que não é de nota.

**Quanto apareceu.**

- Avaliação de 14/12/2026: 13 vezes.
- Reavaliação de 16/12/2026: 21 vezes, em 21 conversas, ou seja, uma em cada três conversas do dia (6 altas, 9 médias, 6 baixas ou leves). A fonte lê como piora.
- Auditoria comercial de 11/12/2026: o mesmo texto foi para quem nunca tinha dito o concurso (…0478, …1698, …4281, …5722, …5377).
- Auditoria do Maranhão: lembretes pediram dados que o lead já tinha dado em …4344 (14/12/2026, 17:16), …2445 (15/12/2026, 16:26) e …8389 (15/12/2026, 08:00).

**Os textos que erram, com exemplos de 16/12/2026.**

| Texto do lembrete | Para quem foi | Exemplo |
|---|---|---|
| "só preciso da sua nota para fechar a conta" | Quem disse que não fez a prova | …3683 às 17:13. Resposta: "não tenho nota nenhuma... vou bloquear" |
| O mesmo | Caso de isenção de taxa, sem prova feita | …9297 às 17:26 |
| O mesmo | Quem não disse nem o concurso | …9641 às 16:38 |
| "Ficou faltando você me dizer o concurso e o ano da prova... eu te respondo com a conta do seu caso na hora" | Um vendedor de semijoias | …7664 às 15:23 |
| "qual foi o concurso, o ano da prova e a sua nota?" | Quem já tinha dado concurso e ano e ouvido da própria Bia que "no seu caso não entra nota" | …3736 às 16:02 |
| "os prazos para agir judicialmente contam a partir da eliminação, e cada dia a menos é chance a menos" | Quem nunca falou em eliminação nem em concurso prestado | …0212 às 15:57 |

**Consequência.** O lead que já estava incomodado se irrita (o …3683 avisou que ia bloquear). O lead com dúvida real fica com a pergunta sem resposta e recebe um pedido que não faz sentido: o …2762 perguntou se ainda dá para entrar com ação depois de uma fratura e recebeu, às 11:22, "só preciso da sua nota para fechar a conta".

**Causa.** O lembrete sai sem conferir se a nota foi pedida, se o caso é de prova objetiva e se a conversa já foi encerrada. A recomendação da reavaliação é travar o envio por esse contexto.

#### 3.2.2 Formulário e cobrança do formulário na hora errada

**O que é.** O formulário, ou a cobrança "Seu formulário já está preenchido... É só conferir e enviar", sai colado numa pergunta que ainda espera resposta, ou segundos depois de a própria Bia encerrar o caso.

**Quanto apareceu.** A reavaliação de 16/12/2026 aponta como um dos três padrões que se repetem dentro das falhas diversas, e não traz uma contagem separada. Lendo os apontamentos do dia um a um, o padrão aparece em mais de dez conversas (contagem feita para este documento). Na medição do checklist, a etapa de diagnóstico e formulário teve 127 momentos: 41 ajudaram, 48 foram neutros e 38 atrapalharam.

**Exemplos (16/12/2026).**

- **Depois de um "não":** …8676 às 11:33 recebeu o formulário dez segundos depois de ouvir "não consigo te indicar uma ação nesta prova". O …0212 às 16:47 recebeu dez segundos depois de "não há prova nem nota para analisar aqui". O …3683 recebeu às 17:17, logo depois de dizer que ia bloquear.
- **Segundos depois de uma pergunta, sem esperar a resposta:** …8152 às 09:15 (nove segundos depois de pedir a nota), …1560 às 11:03 (dez segundos depois de "Como foi para você receber esse resultado?"), …7709 às 10:42 (nove segundos depois de duas perguntas).
- **Cobrança com outra coisa pendente:** …5560 às 12:24 (a pergunta do lead ainda estava sem resposta) e …5273 às 10:37 (o que estava pendente era o número do processo que o lead tinha oferecido).

Na medição do checklist, o …8872 disse "Quero sim" e recebeu uma pergunta de desejo mais o formulário. Sumiu.

**Consequência.** A pergunta da Bia se perde, a do lead fica sem resposta, e quem acabou de ouvir um "não" recebe um pedido para "o Dr. Casil analisar o seu caso".

**Causa.** O envio do formulário e da cobrança não confere se há pergunta em aberto nem se o caso foi encerrado. Sobre o formulário em si, ver o item 3.4.

#### 3.2.3 Follow-up que cai à noite ou de madrugada é descartado

**O que é.** O follow-up de 4 horas ("Vi que você chamou…") e o de 20 horas têm horário para sair. Quando o horário cai à noite ou de madrugada, o envio é pulado e não é remarcado para as 8h do dia seguinte. O lead fica sem o toque.

**Quanto apareceu (auditoria do Maranhão, 49 leads que nunca responderam ou pararam).**

- O follow-up de 4 horas só saiu para 7 dos 49.
- Foi pulado à noite e não remarcado em 8 leads: …3151, …8343, …9920, …3967, …1555, …1788, …8843 e …5417.
- Não aparece no registro, sem motivo, em 11 leads: …2434, …6590, …4283, …3733, …0773, …3132, …0765, …6235, …7218, …4906 e …2756.
- Vários toques de 20 horas foram consumidos sem mensagem, até de madrugada: …3364 às 03:33 e …2937 às 02:55, em 12/12/2026.
- No total, 12 dos 49 não receberam nada automático (8 dos 22 que nunca responderam e 4 dos 27 que pararam).

**Consequência.** O lead que clicou no anúncio e não respondeu, ou que parou no meio, fica dias sem nenhum contato. Entre os pulados está o …3151, com 44 pontos e renda acima de R$ 10 mil, que nunca ouviu preço.

**Causa.** Para os 8 pulados, a regra do sistema descartava o toque que vencia fora do horário. Para os 11 que não aparecem no registro, a auditoria só tem hipóteses, não comprovadas: uma falha do mecanismo que agenda os envios, ou a atribuição do lead a uma pessoa já bloquear a sequência.

Dois casos ligados a horário, fora do Maranhão:

- …6599 (conferência dos 180): a nota chegou às 05:28. A Bia respondeu só o aviso de que a equipe não estava on-line, e a conta nunca foi refeita. O lead tinha 15 pontos na PMERJ 2014 e era qualificado.
- …3700 (16/12/2026): a Bia escreveu "Às 8h da manhã eu volto aqui" e só voltou às 08:46. O aviso de fora do horário saiu 1h49 depois da mensagem do lead, que era das 22:47.

#### 3.2.4 Uma fala de pessoa desliga os follow-ups, e nada os religa

**O que é.** Quando alguém da equipe escreve ou é colocado como responsável, os follow-ups da Bia param. Se a pessoa some, ninguém mais toca o lead.

**Quanto apareceu (auditoria do Maranhão).** Três casos diretos, e a regra vale para todos os leads em atendimento humano, que ficam sem nenhum toque automático.

**Exemplos.**

- …6226: um "Olá" do gerente comercial da época, às 15:50 de 14/12/2026, cortou a sequência. Ninguém continuou.
- …2373: atribuído ao Alan, que nunca escreveu.
- …8936: uma pergunta solta do Dr. Casil às 11:47 de 14/12/2026, sem continuação.

**Consequência.** O lead perde os dois atendimentos ao mesmo tempo: a Bia para porque há uma pessoa, e a pessoa não volta.

**Causa.** É regra do sistema, e não falha de execução: qualquer fala ou atribuição humana desliga a sequência, sem prazo para religar.

#### 3.2.5 Reativação de leads antigos

**O que é.** A reativação é o envio de modelos a leads que pararam, para retomar a conversa. Em 14/12/2026 houve uma reativação manual.

**O que saiu errado (auditoria do Maranhão).**

- Saiu só três dias depois do contato.
- Vários modelos foram com "candidato(a)" no lugar do nome.
- Os leads que chegaram depois de 14/12/2026 ficaram de fora.
- Um modelo foi para um contato bloqueado (…6167).
- No …0243 os modelos saíram fora de ordem: o do dia 3 antes do dia 1.
- Leads de novembro ficaram sem sequência nenhuma: o …6144 ficou 29 dias sem toque e o …9871, 13 dias.

**O que a reavaliação de 16/12/2026 acrescenta.**

- …6187, 09:25: o modelo de retomada foi para um vendedor que a equipe já tinha dispensado em 19/11/2026.
- …5095: respondeu "Ok" a uma reativação automática. Não tinha concurso prestado nem eliminação, e recebeu o roteiro inteiro (item 3.1.7).

**Consequência.** A reativação gasta envio com quem não é lead e deixa de fora leads reais. A auditoria comercial de 11/12/2026 levanta ainda uma hipótese: o reaquecimento de leads antigos cria conversa nova enquanto os leads quentes do dia esfriam por falta de segundo contato (…0126, …4681).

Onde mora no sistema: o modelo citado na avaliação é `retomada_caso_dia1`.

#### 3.2.6 Pedido de avaliação com 5 estrelas a quem foi dispensado

**O que é.** A mensagem que pede avaliação no Google sai para quem acabou de ser desqualificado ou de ouvir um "não".

**Quanto apareceu.**

- Auditoria comercial de 11/12/2026: 7 conversas, quase sempre logo após a desqualificação.
- Auditoria do Maranhão: …0789, …0943 e …9920.
- Reavaliação de 16/12/2026: …8676 às 11:33, junto com o "não consigo te indicar uma ação nesta prova".

**Exemplo.** …0943, 15/12/2026: foi desqualificado às 10:57, dois minutos depois de dizer "Ainda não", sem conversa, e recebeu na hora o pedido de 5 estrelas.

**Consequência.** Soa como deboche para quem acabou de ser dispensado, e fecha uma conversa que podia ser retomada (item 3.5.5).

**Causa.** A auditoria de 11/12/2026 registra que a checagem antes do envio já avisa, mas não bloqueia. A auditoria do Maranhão descreve o pedido como automático na desqualificação.

---

### 3.3 Erros do diagnóstico

O diagnóstico é a etapa em que a Bia responde se o candidato tem caso. Na prova objetiva, é uma conta: a nota do lead, mais as questões da lista que ele errou vezes o valor de cada uma, comparada com a mínima. Os erros aqui são de dois tipos: a Bia decidiu errado, ou a Bia não decidiu quando dava para decidir.

#### 3.3.1 O retrato geral

**Conferência dos 180 diagnósticos.**

- A Bia decidiu sozinha em 95 casos: acertou 87 e errou 8 (92% de acerto). Contando só os casos em que ela deu um veredito (qualificado, sem caso ou "reserva"), são 89: 82 certos e 7 errados, os mesmos 92%.
- Dos 87 acertos, 75 são "qualificado", 8 são "sem caso" e 4 são casos fora da prova objetiva, que ela colheu e passou a uma pessoa.
- A Bia não decidiu em 85 casos: 48 ficaram em "manual" (o caso vai para uma pessoa fazer a conta), 21 foram fechados por gente, 11 ficaram sem desfecho e 5 ficaram em "depende".
- Desses 85, dava para ela decidir sozinha, com o que estava na conversa, em 56 (66%): 43 eram qualificados e 13 eram sem caso.
- Nos outros 29 não dava: em 25 faltava dado (nota, erradas ou lista do concurso), 2 não eram prova objetiva, 1 era matéria zerada fora da lista (…4316) e 1 teve a nota corrigida pelo lead depois (…0420).

**Estudo de 14 dias (03/12/2026 a 16/12/2026).**

- O formulário foi enviado a 442 leads e respondido por 279 (62%). Tiveram desfecho de diagnóstico 324 leads: 279 pelo formulário e 45 só pela conversa.
- A Bia fechou sozinha 127 (39%): 113 qualificados, 6 "reserva" e 8 sem caso. Outros 93 (29%) foram para manual, 65 (20%) eram de outra fase (TAF, psicotécnico, discursiva), 25 (8%) o atendente fechou pela conversa, 11 (3%) a conta pela conversa não fechou e 3 ficaram pendentes.
- Só na prova objetiva (259 leads), a Bia fechou sozinha 49%. Na semana de 03/12/2026 a 09/12/2026 foram 28%; na de 10/12/2026 a 16/12/2026, 46%.

As contagens de eventos e de leads do estudo são exatas. A classificação por lead, os motivos, os tempos e o desfecho são estimativa.

Resumindo os dois retratos: quando a Bia decide, quase sempre acerta. O problema maior é o volume de casos que ela não decide e que dependem de uma pessoa chegar.

#### 3.3.2 Os 8 erros da conferência, um a um

| Nº | Lead | Data e hora | Concurso | O que a Bia fez | O certo |
|---|---|---|---|---|---|
| 1 | …6821 | 03/12/2026, 08:05 | PMERJ 2014 | Usou a régua de 2024 e deu sem caso | Qualificado |
| 2 | …9495 | 15/12/2026, 17:35 | PMERJ 2024 | Leu 34 pontos como 34 acertos (68) e qualificou | Sem caso |
| 3 | …9898 | 10/12/2026, 14:54 | PMERJ 2014 | Leu o número da questão 22 como nota e qualificou | Falta a nota |
| 4 | …8978 | 15/12/2026, 12:30 | TJRJ | Tratou heteroidentificação como prova objetiva | Passar a uma pessoa |
| 5 | …3769 | 14/12/2026, 12:48 | Polícia Penal RJ | Fez a conta na régua da PMERJ 2024 | Qualificado |
| 6 | …3674 | 08/12/2026, 08:03 | PMERJ 2014 | Lançou a nota de 2024 (34) na conta de 2014 | Qualificado, mas com 16 |
| 7 | …1993 | 11/12/2026, 13:16 | PMERJ 2024 | Conta certa (62), rótulo "reserva" | Qualificado |
| 8 | …7009 | 03/12/2026, 16:08 | PMERJ 2024 | Conta certa (64), rótulo "reserva" | Qualificado |

**Erro 1: …6821, o mais grave. A Bia dispensou quem tinha caso.**

- O lead escreveu "PMERJ 2014" na primeira mensagem e disse "fiz apenas 16 pontos". No formulário marcou o ano 2024.
- O sistema seguiu o ano do formulário. Na régua de 2024 (mínima 60, 2 pontos por questão, lista de 8), a conta deu 16 + 16 = 32, e o resultado foi sem caso. A segunda opinião (a conferência automática que relê a conversa antes de uma dispensa) concordou.
- O certo era a régua de 2014 (mínima 20, 1 ponto por questão, lista de 6). O lead zerou História, então errou as 4 questões de História da lista: 16 + 4 = 20, que alcança a mínima. Com as 6, chegaria a 22.
- Uma pessoa reverteu em 33 minutos, apresentou os planos e ofereceu 3x de R$ 500. O lead está em "Proposta apresentada".
- Causa: o ano do formulário venceu o que o lead escreveu. A conferência observa que 16 pontos numa prova de 100 era sinal para perguntar o ano.

**Erro 2: …9495. A Bia qualificou quem não tinha caso.**

- O lead disse "acertei 34 questões". A Bia fez a pergunta certa às 17:23 ("acertos ou pontos?"). O lead respondeu mandando quatro fotos.
- Às 17:34 a pessoa da equipe escreveu que o boletim mostrava 34 pontos. Um minuto depois, a Bia decidiu "qualificado, já na mínima (68 ≥ 60)": tinha lido 34 como acertos e multiplicado por 2.
- O certo: 34 pontos + 8 questões × 2 = 50, abaixo da mínima 60. E o lead ainda tinha zerado Matemática. A especialista corrigiu e desqualificou.
- Causa: a pergunta sobre a unidade ficou sem resposta e a decisão saiu mesmo assim.

**Erro 3: …9898. O número de uma questão virou a nota.**

- A Bia mandou a lista às 14:52 e pediu a nota e as questões erradas. O lead não lembrava a nota e respondeu "22," e "21", depois "24": eram as questões que errou.
- A Bia respondeu às 14:54: "Sua nota foi 22: você já alcançou a nota mínima do edital (20)".
- O certo: falta a nota. Com as três erradas, ele precisaria de nota 17 ou mais.
- A equipe repetiu o erro às 16:01 ("você fez 22 pontos... e já alcançou a mínima"). O lead não respondeu e continua em "Qualificado".

**Erro 4: …8978. Caso de outra fase tratado como prova objetiva.**

- A lead escreveu às 12:21 que foi aprovada, mas não fez a heteroidentificação (perdeu a data). O formulário, preenchido antes pela Bia, saiu como "Prova objetiva".
- Às 12:30 a Bia decidiu "qualificado, já na mínima (38 ≥ 35)".
- Às 13:10 a lead escreveu que o assunto era a heteroidentificação, e não a nota.
- O certo: não é caso de conta. A Bia devia colher o caso e passar a uma pessoa. A especialista pediu desculpas pela confusão.

**Erro 5: …3769. Dois concursos na mesma conversa, e a régua de um terceiro.**

- O lead citou dois concursos: Polícia Penal RJ e Polícia Civil RJ (auxiliar de necropsia). No formulário marcou "PMERJ" e o ano 2023.
- A Bia fez a conta na régua da PMERJ 2024: comparou as questões erradas da Polícia Penal com a lista da PMERJ, somou 2 pontos por questão e registrou "depende: chega a 50,75, abaixo da mínima (60); citou 9 números fora da lista".
- O certo, na Polícia Penal RJ: 48,75 + 9 erradas × 1,25 = 60, exatamente a mínima. Qualificado.
- A especialista separou os dois concursos, mandou a lista certa e fez a conta. A mínima 60 e o ponto 1,25 vêm de uma ficha gravada em 16/12/2026, depois da conversa.

**Erro 6: …3674. Veredito certo por acaso, conta errada.**

- O lead fez a PMERJ 2014 e a PMERJ 2024. Mandou uma foto, escreveu "Último concurso" e respondeu "34" às 08:03.
- A Bia: "Sua nota foi 34: você já alcançou a nota mínima do edital (20)". Usou a nota de 2024 na régua de 2014.
- Às 08:56 o lead explicou ("34 nessa última / A de 2014 não lembro") e às 09:01 colou o resultado de 2014: 16 pontos.
- O certo: qualificado na PMERJ 2014, mas com 16 (acima de 14, regra do dono de 04/12/2026). Na PMERJ 2024 seria sem caso (34 + 16 = 50, abaixo de 60). O rótulo coincidiu; a conta e a frase dita ao lead estavam erradas.

**Erros 7 e 8: …1993 e …7009. Conta certa, rótulo "reserva".**

- …1993: 50 + 6 × 2 = 62, mínima 60. A Bia registrou "reserva: acima da mínima (60) e abaixo da linha das vagas (66)" e disse ao lead: "Isso ainda não é a vaga imediata... te coloca no cadastro de reserva".
- …7009: 54 + 5 × 2 = 64, mínima 60. Mesmo rótulo, com a pergunta "teria interesse em recorrer para garantir a sua posição no cadastro de reserva?". A Bia também disse o preço antes de passar.
- O certo, pelo critério do dono: qualificado. A linha das vagas não entra. Nos dois casos o lead seguiu para a equipe; o erro é o rótulo e a fala de reserva (item 3.3.5).

Onde mora no sistema: a decisão fica registrada como `bia_decide`; a conta pela conversa, como `diag_pela_conversa`.

#### 3.3.3 Por que a Bia erra ou não decide: as causas, com a contagem

A conferência classificou a causa dos 8 erros e dos 85 casos não decididos (93 no total). A coluna "dava para fechar" diz em quantos a Bia tinha, na conversa, o que precisava.

| Causa | Casos | Dava para fechar | Erros de veredito |
|---|---|---|---|
| Gente entrou antes | 19 | 15 | 0 |
| Concurso ou ano trocado | 17 | 9 | 3 |
| Outras causas | 15 | 7 | 1 |
| Lista errada ou faltando | 9 | 2 | 0 |
| Mínima ou valor do ponto não cadastrado | 7 | 7 | 0 |
| Lead sumiu | 6 | 3 | 0 |
| Nota lida errado | 5 | 4 | 1 |
| Acertos confundidos com pontos | 5 | 5 | 1 |
| Questões erradas lidas errado | 4 | 4 | 0 |
| Regra extra que o dono não quer | 3 | 3 | 2 |
| Limite de falas | 3 | 3 | 0 |

**Gente entrou antes (19 casos).** Uma pessoa da equipe assume a conversa, ou o lead volta por um modelo automático e a pessoa responde direto, antes de a Bia fazer a conta. Exemplo: …9696, em 16/12/2026. A Bia pediu as erradas às 14:32, o atendente assumiu às 14:40, e o lead mandou as questões às 15:36. A conta que o sistema fez nesse momento batia com a certa (44 + 3 = 47, abaixo de 50: sem caso), mas uma pessoa já tinha escrito. Outro exemplo: …2595 (03/12/2026, 13:16). É a maior causa, e a conferência a trata como decisão de processo: hoje, quem chega primeiro é a pessoa.

**Concurso ou ano trocado (17 casos, 3 erros).** O sistema acha o concurso pelo campo do formulário ou pela etiqueta do anúncio, e não pelo que o lead escreveu.

- …0274, 03/12/2026, 13:36: registrado como "falta a régua", com o concurso gravado como "OUTROS 2026". O lead tinha dito PC PR 2026, cargo de Papiloscopista. A régua e a lista existiam. Era qualificado (47 + 6 = 53, mínima 50).
- …0848, 03/12/2026: às 12:42 escreveu "Quero saber das questões da PC PR 2026". Às 12:51 o caso foi para manual como "LEGADO 2026". O "OUTRO" do formulário apagou o concurso dito na conversa.
- …5417, 10/12/2026, 18:19: respondeu "São Luís Maranhão" e foi para manual por falta do concurso. Bastava perguntar "PM ou Bombeiros?": com 80 pontos, ele passava a mínima nos dois.

Com dois concursos na mesma conversa, a conta mistura os dois (…3533, …3769, …3674).

**Outras causas (15 casos, 1 erro).** A conferência detalha: lead sem a nota (…4721, …6584), matéria zerada fora da lista (…4316, …2447), fase lida errado (…8978, …9984, …5560), segundo concurso na mesma conversa (…7890), nota que chegou fora do horário sem a conta ser refeita (…6599) e caso fora da área (…5707). Dois exemplos de caso parado sem motivo: …0302 (05/12/2026, 14:45), que com 45 pontos já passava a mínima de 40 e ficou em manual por faltar "quais questões errou", parado sem atendimento humano por 11 dias; e …2862 (07/12/2026, 14:31), em que a segunda opinião segurou um "sem caso" que estava certo.

**Lista errada ou faltando (9 casos).**

- …9703, 04/12/2026, 12:26: foi para manual por "falta a lista de anuláveis desta edição", embora o lead tivesse dito "técnico do TJRJ" um minuto antes e o cargo de Técnico tenha lista de 8 questões.
- …0043, 14/12/2026, 15:47: foi para manual por falta de régua e lista para o cargo "APJ", um minuto depois de a própria Bia confirmar "cargo de Agente de Polícia Judiciária". Era qualificado (55, mínima 50).

Em parte desses casos a lista de fato não existe (Transpetro, SEAP RJ 2012, PMERJ 2008, SES-RJ), e passar a uma pessoa era o certo.

**Mínima ou valor do ponto não cadastrado (7 casos, todos davam para fechar).** O lead entregou tudo e faltou o dado do concurso no sistema. Detalhe no item 3.3.7.

**Lead sumiu (6 casos).** O lead parou de responder antes de o caso fechar, e em três deles a nota já decidia.

- …5483, 15/12/2026, 19:52: Delegado da PC PR, 70 pontos (mínima 50). O sistema ia gravar "Desqualificado: não preencheu formulário", embora concurso, cargo, ano e nota estivessem na conversa.
- …4344, 14/12/2026, 17:18: a Bia disse ao lead que ele já estava acima da mínima (55, mínima 50) e mandou a lista, mas o sistema não registrou veredito porque ele não enviou o formulário.

**Nota lida errado (5 casos, 1 erro).**

- …0767, 04/12/2026, das 13:35 às 13:46: a nota 18 virou 2 e depois 36, que era a idade do lead.
- …2255, 15/12/2026: o lead escreveu "Investigador Nota 59" às 13:28, e a própria Bia tinha escrito "Você fez 59 pontos". O formulário veio às 13:33 com "não sei", e o caso foi para manual por "falta a nota".
- …4080, 07/12/2026, 10:46: a conta usou nota 6, que o lead nunca disse, e daria sem caso. A segunda opinião barrou. A conferência registra que, sem ela, teria sido uma dispensa errada de um lead que já tinha pago a entrada.

**Acertos confundidos com pontos (5 casos, 1 erro) e questões erradas lidas errado (4 casos).** Detalhe no item 3.3.4 e, para as erradas:

- …9990: deu a nota, o tipo de prova e as 6 erradas na primeira mensagem (14/12/2026, 22:29). A Bia anotou tudo e terminou com "E você lembra a sua nota?". No dia seguinte pediu as erradas de novo, cobrou mais duas vezes depois do formulário e o caso foi para manual às 15:24 por "falta quais questões". Era qualificado (54 + 6 × 2 = 66).
- …3342, 16/12/2026, 08:01: o lead escreveu "Lembro de nenhuma". A leitura ficou dividida entre "não sabe quais errou" e "errou 0 da lista", e a Bia perguntou de novo.
- …7575, 14/12/2026, 15:14: com 64 pontos já estava na mínima (36), e a Bia ficou cobrando as erradas.

**Regra extra que o dono não quer (3 casos, 2 erros).** Os dois "reserva" (…1993 e …7009) e o …1363 (13/12/2026, 12:41), em que as questões de tese mais fraca não foram somadas: o registro contou 1 errada em vez de 4. Detalhe no item 3.3.5.

**Limite de falas (3 casos).** A Bia tem um limite de falas no diagnóstico. Quando passa dele, o caso vai para uma pessoa, mesmo com a conta fechada.

- …8266, 11/12/2026, 07:04: o lead mandou "Tipo 2: 31,35,39,45" às 07:01. A Bia pediu confirmação duas vezes, perguntou as erradas de novo, e o caso foi para manual às 07:04 por ter falado 6 vezes. A conta já estava fechada: 45 + 4 = 49, falta 1 ponto para a mínima de 50, ou seja, sem caso. O próprio lead tinha percebido que não chegava ("precisava de mais uma"). Ninguém deu o veredito a ele: cinco dias depois o caso seguia em "Em diagnóstico".
- …3656, 10/12/2026, 14:19: mesmo motivo, depois de 7 falas. A conta também estava fechada (45 + 4 = 49, abaixo de 50), e o próprio lead escreveu que "não é suficiente para atingir o mínimo da nota".

A contagem consolidada da conferência traz 3 casos nessa causa. O arquivo de casos marca 4 leads com ela (…8266, …3656, …4709 e …0794). No …4709, por trás do limite estava a falta da régua da Polícia Penal RJ.

**O que o estudo de 14 dias mostra sobre o mesmo ponto.** Os motivos registrados dos 93 casos que foram para manual:

| Motivo | Casos | Exemplos |
|---|---|---|
| Falta régua ou lista no cadastro | 24 | …7486, …9962 |
| Falta a nota | 20 | …4676, …2255 |
| Falta dizer quais questões errou | 19 | …9880, …3342 |
| A segunda opinião barrou o "sem caso" | 11 | …2862, …3070 |
| Concurso não identificado | 8 | …5417, …6439 |
| Limite de 6 falas | 4 | …0794, …4709 |
| Leituras que não batem | 3 | …6270, …5178 |
| Falta dizer se quer reserva | 3 | …1380, …7270 |
| Questões fracas ou fora da lista | 1 | …3769 |

E os cinco maiores motivos de a Bia não fechar sozinha, nos 197 leads em que isso aconteceu: fase fora da objetiva (65, ou 33%), falta de régua ou lista (32, ou 16%), atendente fechou antes pela conversa (25, ou 13%), falta a nota (23, ou 12%) e falta dizer quais questões errou (19, ou 10%).

Sobre a segunda opinião, as duas medições mostram os dois lados. Na conferência, ela evitou uma dispensa errada (…4080). No estudo de 14 dias, dos 11 casos que ela barrou, a equipe desqualificou 7 e nenhum virou qualificado.

#### 3.3.4 Valor do ponto e unidade da nota

São dois erros parecidos. Um é não saber se o número que o lead disse é de acertos ou de pontos. O outro é somar o valor errado por questão.

**Acertos ou pontos: 5 casos na conferência.** PMERJ 2024 (…9495, …6270, …5186) e PC PR 2026 (…3036, …3070).

- Só no …9495 isso mudou o resultado (qualificou quem não tinha caso; é o erro 2).
- Nos outros quatro, a conta dava sem caso nas duas leituras, e a dúvida mandou o lead para uma pessoa à toa. Na PC PR, acerto e ponto são iguais (1 ponto por questão). Exemplo: …3070, 15/12/2026, 12:28: 41 + 7 = 48, abaixo de 50, segurado porque "o 41 pode ser acertos e não pontos".

**Valor por questão: 3 casos, todos da PM MA 2026** (…5270, …0943, …8902). O veredito saiu certo, mas a conta dita ao lead saiu errada. A Bia somou 1 ponto por questão. Nessa prova, de certo ou errado, a questão anulada que o lead errou vale 2 e a que deixou em branco vale 1.

- …5270, 14/12/2026: a Bia disse às 14:14 "a sua pontuação sobe para 63". O especialista disse às 16:18: "sua nota sobe de 62 para 64 pontos".
- …8902, 16/12/2026: a Bia disse 52 às 12:10. A equipe corrigiu para 55 às 12:35.
- …0943, 15/12/2026, 10:54: "errou 11... sobe para 54". Pela régua, seriam até 65.

**Casos ligados ao mesmo problema, registrados em outras causas.**

- …6821: prova de 2014 contada a 2 pontos por questão (erro 1).
- …3769: Polícia Penal contada a 2 pontos em vez de 1,25 (erro 5).
- Polícia Penal RJ e RS sem o ponto de 1,25 cadastrado: …4709, …7115, …8569, …9853 e …4131.
- …3151: PM MA sem valor de ponto na régua.

**Consequência.** Quando muda o veredito, a Bia qualifica ou dispensa errado. Quando não muda, o lead ouve dois números diferentes, um da Bia e outro da pessoa.

#### 3.3.5 O rótulo "reserva" e as outras regras extras

**O que é.** Pelo critério do dono usado na conferência, quem alcança a mínima é qualificado. O sistema ainda aplicava regras a mais: chamava de "reserva" quem ficava entre a mínima e a linha das vagas (a nota de corte da classificação), citava corte, cota ou barreira ao lead, e deixava de somar questão de tese mais fraca.

**Quanto apareceu (conferência dos 180).**

- Como causa de erro: 3 casos. A linha das vagas virando "reserva" (…1993 e …7009, PMERJ 2024) e a tese fraca que não somou (…1363, PMES).
- Rótulo "reserva" em mais 5 casos, que não foram contados como erro porque o caso não parou: …2403 e …2595 (PMERJ 2024), …7465, …2235 e …3163 (CBM MA).
- Corte, cota ou barreira citados pela Bia sem mudar o veredito: 5 casos (…4999, …9696, …4344, …5270, …7575).
- Um concurso presumido: …1627 (formulário "OUTRO", tratado como PC PR).

No estudo de 14 dias, 6 dos 127 casos fechados pela Bia saíram como "reserva", e 3 foram para manual porque faltava o lead dizer se queria reserva (…1380, …7270).

**Consequência.** O lead ouve que "ainda não é a vaga imediata" quando, pelo critério do dono, o caso dele é simplesmente qualificado. Na reavaliação de 16/12/2026, o …1380 recebeu às 10:07 a frase "recorrer para garantir a sua posição no cadastro de reserva", e a avaliação observa que "garantir" soa a promessa.

**Um aviso sobre a nota de acerto.** A conferência não tratou o "reserva" de modo uniforme: o mesmo comportamento foi contado como acerto em 4 casos e como erro em 2. Se todo "reserva" for erro, o acerto da Bia cai de 92% para 87% (83 de 95). Se nenhum for, sobe para 94% (89 de 95).

#### 3.3.6 Qualificado sem saber quais questões o lead errou

**O que é.** Em boa parte dos qualificados, a Bia fechou pela nota, sem colher os números das questões erradas.

**Quanto apareceu.**

- Conferência dos 180: dos 75 qualificados certos, os números das erradas aparecem na conversa em 21, foram deduzidos em 6 (por exemplo, "zerei História") e não foram colhidos em 48. Desses 48, 35 são da PMERJ 2014. A separação é leitura de quem fez a conferência.
- Estudo de 14 dias: dos 114 qualificados ou "reserva" pelo formulário, 96 (84%) saíram com "erradas a conferir". A fonte detalha dois grupos: PMERJ 2014 acima de 14 pontos (44) e já na mínima (35).

**Por que não é contado como erro.** Para a PMERJ 2014 existe a regra do dono de 04/12/2026: nota acima de 14 qualifica sem saber quais errou. Nessa prova, o cartão-resposta só sai pela Justiça. E quem já está na mínima não depende das erradas para ter caso.

**Por que merece atenção.** A maior parte dos 45 acertos da PMERJ 2014 depende dessa regra. Na conta estrita, vários seriam "falta dado" (…5581, …7963, …5232, …6433). A pessoa que assume recebe um lead qualificado sem a informação que fecha a conta, e precisa colher depois.

O erro oposto também aparece: a Bia cobrar as erradas de quem já tem a nota decidindo. A conferência conta 7 casos em que dava para dar o veredito sem esperar as erradas (por exemplo, …0302 e …7575).

#### 3.3.7 Concursos sem mínima, valor do ponto ou lista cadastrados

**O que é.** O lead entrega nota e questões, e a conta não fecha porque o concurso não tem os dados cadastrados, ou tem e o sistema não os acha pelo nome que o lead escreveu.

**Quanto apareceu.**

- Conferência dos 180: 7 casos por mínima ou ponto não cadastrado, todos com dado suficiente para fechar. Concursos: Polícia Penal RJ, CBM MA, Polícia Penal RS e DEGASE. A Polícia Penal RJ não fechou nenhum dos seus 6 casos.
- Estudo de 14 dias: "falta régua ou lista" é o maior motivo de manual (24 de 93) e o segundo maior motivo de a Bia não fechar sozinha (32 de 197). O estudo registra ainda 8 leads em que a conta pela conversa não fechou por falta de régua.
- Auditoria do Maranhão: PM MA 2026 em 7 leads, PC MA em 3 (em 11/12/2026) e CBM MA sem régua em 1 (…5689).

**Exemplos.**

- …9853, 15/12/2026, 16:51: Polícia Penal RJ, 53,75 pontos e 10 erradas. Foi para manual "para a SDR calcular" (SDR é como o sistema chama a pessoa do Comercial). Faltavam a mínima (60) e o ponto (1,25). Era qualificado (66,25). Antes disso, a Bia tinha perguntado a nota três vezes.
- …5689, 11/12/2026, 11:49: CBM MA, 60 pontos. Registro: "Concurso sem régua cadastrada". Três dias depois, o mesmo concurso já fechava com mínima 40 (…7465).
- …5369, 14/12/2026, 14:06: DEGASE. A Bia disse ao lead "Seus 56 pontos ficam bem acima da mínima de 45 do edital" e, no mesmo minuto, o sistema registrou "sem régua".

**A régua existe, mas o nome não casa.** No …8215 (11/12/2026, 08:37), a régua da PC PR é por cargo ("Agente de Polícia Judiciária") e não casou com o que o lead digitou ("Agente de polícia investigativa"). Na véspera, outro lead que escreveu só "Agente" foi qualificado na hora. O mesmo aconteceu com "APJ" (…0043) e, no Maranhão, com "PM - MA".

**Consequência.** O caso vai para uma pessoa. No estudo de 14 dias, o tempo entre a passagem ao manual e a primeira decisão humana teve mediana de 2,1 horas, com um quarto dos casos acima de 18,6 horas e um décimo acima de 68 horas (medido em 45 dos 93 casos; é estimativa).

Onde mora no sistema: as réguas citadas na conferência estão em `radar_semente.py` e na tabela `_CORTES`.

#### 3.3.8 Por concurso

Da conferência dos 180 diagnósticos:

| Concurso | Casos | Acertos | Erros | Não decididos |
|---|---|---|---|---|
| PMERJ 2014 | 74 | 45 | 3 | 26 |
| PC PR 2026 | 30 | 14 | 0 | 16 |
| PMERJ 2024 | 14 | 3 | 3 | 8 |
| PCERJ 2021 | 9 | 4 | 0 | 5 |
| PMES 2026 | 7 | 4 | 0 | 3 |
| TJRJ 2026 | 7 | 5 | 1 | 1 |
| PM MA 2026 | 7 | 3 | 0 | 4 |
| Polícia Penal RJ | 6 | 0 | 1 | 5 |
| PC MA 2026 | 5 | 3 | 0 | 2 |
| CBM MA 2026 | 4 | 3 | 0 | 1 |
| Outros | 17 | 3 | 0 | 14 |

- A PMERJ 2024 é o pior resultado entre os concursos em que a Bia decidiu: 3 erros em 6 decisões.
- A PC PR 2026 não teve erro, mas mais da metade dos casos ficou sem decisão (16 de 30). As causas que aparecem nos casos lidos são variadas: concurso gravado como "OUTRO", cargo não reconhecido, dúvida entre acertos e pontos e limite de falas.
- "Outros" reúne concursos fora da base (SEAP RJ 2012, Transpetro, PMERJ de 1997 a 2010, entre outros).

#### 3.3.9 O que acontece depois do diagnóstico

O estudo de 14 dias olhou a etapa de cada lead até 16/12/2026 (estimativa, com janela curta: 46 dos 119 qualificados são de 14/12/2026 a 16/12/2026).

| Veredito | Leads | Equipe desqualificou | Avançou | Sem decisão |
|---|---|---|---|---|
| Bia qualificou (ou "reserva") | 119 | 12 (2 por motivo técnico, 10 por motivo financeiro) | 23 | 86 |
| Bia deu sem caso | 8 | 2 | 2 | 4 |
| Manual | 93 | 22 (17 por motivo técnico) | 23 (6 viraram clientes) | 48 |

- O erro técnico conhecido nos qualificados é de 2 em 119 (1,7%), mas esse número é um piso: 64 seguem em "Qualificado" sem ninguém tocar.
- No "sem caso", dos 4 revisados por gente, 2 foram contrariados.
- O "sem caso" não vira etapa: fica para revisão. E os 11 leads que saíram como "depende" foram todos para manual.

**Sinais de erro de leitura registrados pelo sistema, de 03/12/2026 a 16/12/2026 (contagem exata).** A tabela completa está na seção 2. O que interessa aqui:

- Em 32 respostas, as duas leituras que o sistema faz do que o lead escreveu deram resultados diferentes. Em 29, isso virou uma pergunta ao lead. O dia com mais divergências foi 15/12/2026, com 7.
- Em 3 vezes, todas em 16/12/2026, a Bia confirmou de novo um dado que o lead já tinha dito.
- O sinal "conta pela foto sem nota" disparou 155 vezes e é ruído: dispara com qualquer documento (RG, holerite).
- O ajuste da etiqueta do concurso pelo formulário aconteceu 185 vezes e não é correção: só acrescentou o ano à mesma sigla. Ao lado dele há 60 registros de ano fora do cadastro e 58 de concurso sem decisão, que o estudo chama de falha de catálogo, isto é, concurso ou ano que não está na lista de concursos cadastrados.

Onde mora no sistema: `leitura_divergente`, `leitura_pergunta`, `reconfirmou_dado_dito`, `conta_pela_foto_sem_nota`, `etiqueta_form`, `etiqueta_form_ano_fora` e `etiqueta_form_sem_decisao`.

#### 3.3.10 O que a conferência não cobre

- **Matéria zerada e mínimo por disciplina.** O critério usado não trata de quem passa da mínima geral e é eliminado por zerar uma matéria (…4316, …2447, …2255, …8536, …4131, …6007), nem de quem passa da mínima sem errar nenhuma questão da lista (…0420). O dono precisa dizer o que vale.
- **"Dava para fechar sozinha" é julgamento** de quem conferiu cada caso. Em alguns depende de uma pergunta a mais (…2492) ou de nota aproximada (…1051, …5186).
- **O que não deu para ver:** falas anteriores a 01/12/2026 (…9524, …8684, …4080, …0802, …5743) e fotos e áudios (no …9495 a conferência segue a leitura da pessoa; …3533).
- **Como os 180 foram escolhidos** não está registrado. Por isso a conferência não afirma que os números valem para todos os leads.
- **Três finais de telefone se repetem** (…7816, …8357, …9853) e são registros diferentes.
- **A equipe também errou depois da Bia,** e isso não entrou na contagem: …8206 (disse que 15 não dava), …3747 (dispensou por tese fraca) e …6007 (fez a conta com 3 das 17 questões).

---

### 3.4 Erros do formulário

O formulário aparece em quase todos os relatórios como ponto de perda. No estudo de 14 dias, foi enviado a 442 leads e respondido por 279 (62%). No Maranhão, 17 leads receberam o formulário e 12 não preencheram; o relatório chama isso de maior gargalo do funil.

Um aviso da própria auditoria de 11/12/2026: o formulário mudou no mesmo dia, às 17:05. A partir dali a Bia conversa antes de mandar, o formulário sai preenchido com o que o lead contou, a resposta pela conversa passa a valer e quem ignora o formulário segue pela conversa. Os exemplos de 11/12/2026 são quase todos de antes dessa mudança. Os de 14/12/2026 a 16/12/2026 são de depois.

#### 3.4.1 O formulário como trava

**O que é.** O lead já deu concurso e nota na conversa, ou já mandou o cartão-resposta, e mesmo assim a análise fica condicionada ao formulário.

**Quanto apareceu.**

- Auditoria comercial de 11/12/2026: um dos dez maiores gargalos do dia, com 6 exemplos. Pelo menos 5 leads foram arquivados por "não preencheu formulário" com concurso e nota no texto.
- Auditoria do Maranhão: "empurra o formulário antes de dar algum resultado" é a terceira falha mais frequente da Bia.

**Exemplos.**

- …0243, 11/12/2026: PC MA, 58 pontos. Pediu as questões às 09:00 e recebeu o formulário.
- …6365, 11/12/2026: mandou o cartão-resposta e as questões "33, 46, 47", e recebeu o formulário de novo.
- …8681, 11/12/2026, 11:14: caso urgente de TAF adaptado para pessoa com deficiência, preso no formulário. Nenhuma pessoa da equipe assumiu.

Depois da mudança, o padrão ainda aparece: …8343 (16/12/2026, 09:43: "Falta só uma coisa do seu lado: o formulário", com o lead pedindo a lista) e …5560 (16/12/2026: caso de TAF que a Bia colheu, mas não passou a uma pessoa porque ficou preso no formulário).

**Consequência.** Lead com caso para antes da conta. No Maranhão, entre os que pararam no formulário estavam leads com 52 e 58 pontos (…5517, …0243).

#### 3.4.2 Formulário que não abre ou não envia

**O que é.** O formulário não abre no celular do lead ou o botão de enviar não aparece, e não há outro caminho.

**Quanto apareceu.** Três casos nas fontes, todos de 10/12/2026 e 11/12/2026.

- …6066, 11/12/2026, das 15:11 às 15:16: "Não abre pra mim". A Bia insistiu no formulário três vezes e ficou muda quando o lead pediu outro link. O Alan copiou as perguntas à mão às 15:41. Era um lead com 48 pontos, a 2 da mínima, e renda de R$ 5.000.
- …0166, 11/12/2026, das 17:09 às 17:12: "não apareceu o botão ainda para poder enviar" e "não tá funcionando".
- …2166, 10/12/2026, 15:04: o lead disse que preencheu e não conseguiu enviar.

**Causa.** A fonte registra o defeito e a falta de rota alternativa, sem identificar a origem técnica.

#### 3.4.3 Campos do formulário que apagam ou contradizem a conversa

**O que é.** O que vem no formulário vence o que o lead disse na conversa, mesmo quando o formulário está pior.

**Exemplos por campo.**

| Campo | O que aconteceu | Lead |
|---|---|---|
| Nota | Formulário veio com "não sei" e apagou o 45 dito na conversa | …3700 (15/12/2026) |
| Nota | Formulário "não sei", com "Investigador Nota 59" escrito cinco minutos antes | …2255 (15/12/2026, 13:33) |
| Nota | Áudio "acho que foi 15", formulário "não sei"; o atendente digitou 15 e qualificou | …4127 |
| Ano | Conversa dizia "PMERJ 2014", formulário marcou 2024; o sistema seguiu o formulário e dispensou | …6821 (03/12/2026) |
| Concurso | Marcou "PMERJ" com cargo de auxiliar de necropsia; não era nenhum dos dois concursos dele | …3769 (14/12/2026) |
| Fase | Formulário preenchido pela Bia saiu "Prova objetiva" num caso de heteroidentificação | …8978 (15/12/2026) |
| Cargo | Campo preenchido com texto sem sentido | …3342 |

Na auditoria de 11/12/2026, o …8998 tinha dado todos os dados por texto, e o formulário piorou a ficha: "OUTRO" e "não sei".

A própria Bia se contradiz sobre o formulário. No …8152 (16/12/2026), ele foi enviado às 09:15, cobrado às 10:27 ("É só conferir e enviar, aqui em cima") e, às 10:32, diante do "Não entendi" do lead, veio "Falei do formulário, mas você pode ignorar".

**Consequência.** Três dos 8 erros de veredito da conferência nascem de um campo do formulário (…6821, …8978 e …3769), além de vários casos que foram para uma pessoa por "falta a nota" com a nota escrita na conversa. A conferência conta 6 casos de leitura da nota (1 erro) e propõe três regras: a nota dita na conversa vale mais que o "não sei" do formulário, número solto não vira nota, e a conta é refeita quando a nota chega depois.

Onde mora no sistema: o registro que compara a nota do formulário com a dita na conversa é `nota_dita_vale`.

#### 3.4.4 O concurso "OUTRO"

**O que é.** O lead escolhe "OUTRO" no campo de concurso do formulário, ou o sistema grava "OUTROS" ou "LEGADO". A partir daí o caso fica sem régua e sem lista, mesmo que o lead tenha escrito o concurso na conversa.

**Quanto apareceu.**

- Estudo de 14 dias: 33 leads com a etiqueta "OUTROS/LEGADO". A Bia fechou 1. Dos outros, 17 foram para manual e 15 eram de outra fase.
- Conferência dos 180: aparece em vários dos casos de concurso ou ano trocado (…0848, …0274, …9398, …3036) e em um concurso presumido (…1627, formulário "OUTRO", tratado como PC PR).
- Auditoria comercial de 11/12/2026: mensagens saíram para o lead com o texto "concurso OUTROS 2026" (…0851, …7527, …7938).

**Exemplos.**

- …9398, 03/12/2026, 10:33: Delegado da PC PR, 77 pontos, mínima 50. Foi para manual como "OUTROS 2026: falta a régua". A régua existia. Era qualificado.
- …7754: o formulário veio "OUTRO / cargo PC PR" e não casou com a régua. O atendente fechou em 39 minutos e o lead virou cliente no mesmo dia.
- …0848, 03/12/2026: o "OUTRO" do formulário apagou o "PC PR 2026" dito na primeira mensagem.

**Consequência.** Lead qualificado espera uma pessoa para uma conta que o sistema sabia fazer. No …7754 a espera foi curta (39 minutos) e a venda saiu. No estudo de 14 dias, a espera típica por uma decisão humana no manual foi de 2,1 horas, e um décimo dos casos passou de 68 horas (estimativa).

#### 3.4.5 Arquivado como "não preencheu formulário"

**O que é.** O lead tem os dados na conversa, às vezes já diagnosticado como qualificado, e é arquivado porque não enviou o formulário.

**Exemplos.**

- …1509 (Maranhão): arquivado como "não preencheu formulário", embora o sistema o tivesse diagnosticado como qualificado, com 56 pontos.
- …5483, 15/12/2026, 19:52: 70 pontos, mínima 50. O sistema ia gravar "Desqualificado: não preencheu formulário".
- …4344, 14/12/2026, 17:16: o sistema ia gravar "Desqualificado: nunca respondeu" um minuto antes de o lead responder.
- …1280 e …7583, 11/12/2026: arquivados com 17 pontos e 15 acertos informados na conversa (o primeiro às 16:02).

**Consequência.** Um lead qualificado sai da fila de atendimento. No …5483 a dispensa não foi gravada direto: ficou marcada para uma pessoa revisar.

Onde mora no sistema: o registro "a Bia ia gravar Desqualificado" é `desq_para_revisar`.

---

### 3.5 Erros na passagem e na equipe

Aqui estão os erros que acontecem depois da Bia: o lead é passado e ninguém atende, a pessoa responde uma vez e some, a primeira mensagem não diz nada, o preço muda de lead para lead. A auditoria do Maranhão resume em notas: Bia 5,3 e equipe 3,3, nos 32 leads em que a equipe participou ou foi chamada. Dessas, 9 foram nota zero (chamada e não fez nada). Quando a equipe de fato falou com o lead, a média foi 4,5.

#### 3.5.1 Leads passados que ninguém atendeu

**O que é.** A Bia passa o lead, avisa que a especialista assume, e nenhuma pessoa escreve.

**Quanto apareceu.**

- Auditoria comercial de 11/12/2026: 34 das 126 conversas (27%) terminaram o dia sem atendimento adequado, e 10 dos 24 qualificados pela Bia ficaram na mesma situação. Em 15 não houve nenhuma fala humana, embora a Bia tivesse prometido que a especialista assumiria. No dia todo, 46 conversas ficaram sem nenhuma fala humana.
- Auditoria do Maranhão: 41 leads conversaram de verdade, e 19 deles nunca receberam uma única mensagem da equipe. Dos 30 leads passados, a equipe nunca escreveu em 9. Entre os que tinham responsável pelo rodízio (a fila que distribui os leads) e foram chamados, ficaram sem nenhum contato 7 do Alan e 7 da Isabella.
- Reavaliação de 16/12/2026: a Bia passou 31 das 64 conversas. No fim do dia, 12 leads pareciam estar esperando resposta, e na maioria a pendência era da equipe.
- Estudo de 14 dias: 64 dos 119 qualificados pela Bia seguem em "Qualificado" sem ninguém tocar.

**Exemplos.**

- …5582, 11/12/2026: Delegado da PC PR, 83 pontos com corte de 84. Perguntou sobre a questão 27 às 08:44. A atribuição foi vista às 08:44 e não houve nenhuma resposta humana no dia: 670 minutos de espera.
- …4344, 15/12/2026: 55 pontos, acima da mínima. A Isabella, o Alan e o gerente comercial da época foram chamados entre 09:00 e 09:20, com cartão de urgência. Ninguém ligou nem escreveu.
- …8152, 16/12/2026: PMES 2026, qualificado, 52 pontos, cota. Ninguém assumiu desde 10:33.

Entre os 19 do Maranhão sem nenhuma mensagem da equipe havia casos bons: …8872 (60 pontos), …7218 (57), …1509 (56), …4344 (55), …5517 (52) e …3700 (45 mais 6 questões).

**Consequência.** O lead mais próximo da venda é o que fica parado. No Maranhão, dos 17 casos viáveis ou prováveis, 9 nunca ouviram preço.

**Causa.** As fontes separam fato de hipótese:

- Fato: na auditoria do Maranhão, dos 37 leads que entraram no cartão de urgências, em 15 ninguém da equipe falou com o lead depois do cartão. Os avisos aparecem como não vistos em massa.
- Hipótese: a equipe não está com o painel ou os avisos abertos.
- Fato, de 11/12/2026: a Isabella saiu mais cedo e, entre 14:49 e 14:54, cinco leads quentes foram encaminhados ao Alan de uma vez.
- Hipótese fundamentada da mesma auditoria: cerca de um terço do problema é capacidade real (o Alan à tarde, com cerca de 13 horas de trabalho efetivo estimadas num expediente de 12) e dois terços são desorganização.

#### 3.5.2 Demora e falta do segundo contato

**O que é.** A primeira resposta da equipe costuma ser rápida. O que falha é a continuação: a pessoa fala uma vez e não volta.

**Quanto apareceu.**

- Auditoria comercial de 11/12/2026: o Alan levou em mediana cerca de 3,5 minutos para o primeiro contato com os 14 qualificados que recebeu; a Isabella, cerca de 11 minutos. Mesmo assim, o padrão foi primeiro toque rápido, convite de ligação sem horário e nenhum segundo toque. A estimativa é de segundo toque no mesmo dia em cerca de 40% dos qualificados que silenciaram. A mesma auditoria registra que a Isabella escreveu em 31 conversas comerciais e, em pelo menos 9 delas, mandou uma única mensagem, sempre uma pergunta de roteiro, e não voltou.
- Auditoria do Maranhão: quando veio, a primeira resposta teve mediana de cerca de 12 minutos (20 casos). Mas em 15 dos 21 casos em que a equipe respondeu, ela falou e parou de acompanhar.

**Exemplos.**

- …9920, 11/12/2026: mandou as 8 questões que errou às 15:33 de sexta e ficou cerca de 67 horas sem resposta, até segunda às 10:44.
- …6066, 11/12/2026: "Manda pra gente então" às 17:28 e mais nenhum contato, com um lead a 2 pontos da mínima e renda de R$ 5.000.
- …1277, 11/12/2026: aceite verbal do plano às 16:21; última fala do Alan às 16:58, sem fechamento.

Outros tempos medidos: …0789 (14h34 para responder à pergunta do lead), …8389 (a Bia prometeu "às 9h"; o Alan só escreveu às 10:24, depois que o lead cobrou), …2226 (escreveu "se esqueceu de mim" às 12:31, cerca de 7h30 sem resposta) e …6126 (a conversa foi vista às 09:52 e o lead, que tinha perguntado os honorários às 07:44, esperou até 14:50). O relatório dos leads do Maranhão acrescenta …3163 (2h30 de espera) e um dos leads de final …4906 (22 horas de espera).

**Consequência.** A auditoria de 11/12/2026 conclui que o funil perde o lead depois da primeira resposta, e não na hora de responder.

#### 3.5.3 Primeira mensagem vazia ("Olá", "Como vai?")

**O que é.** A pessoa entra na conversa com uma saudação solta, sem retomar a nota, a lista ou a objeção que o lead acabou de dizer.

**Exemplos.**

- …6226, 14/12/2026, 15:50: só "Olá", enviado pelo gerente comercial da época. Além de vazia, a mensagem desligou os follow-ups da Bia (item 3.2.4).
- …2235, 15/12/2026, 13:54: a Isabella mandou só "Como vai?" a um lead que tinha acabado de dizer que não tinha condição de pagar. Às 17:15 ele voltou com "Oi" e ninguém respondeu.
- 11/12/2026: saudação vazia depois de horas de espera em …6599 (09:52), …9920 (10:43) e …8266 (08:25).

Na mesma linha, a auditoria de 11/12/2026 registra que mais da metade dos follow-ups feitos pela equipe eram genéricos ("Ainda está por aí?", "Bom dia, meu amigo").

**Consequência.** O lead não tem a que responder. A auditoria do Maranhão põe "primeira mensagem vazia" entre as cinco falhas mais frequentes da equipe.

#### 3.5.4 Preço diferente para cada lead

**O que é.** A tabela tem três planos (Básico R$ 1.500, Blindado R$ 3.000 e Carreira R$ 5.000). As propostas saem com valores e condições diferentes, sem registro de quem autorizou.

**Quanto apareceu.**

- Auditoria comercial de 11/12/2026: das cerca de 25 propostas do dia, pelo menos 13 saíram fora da tabela. Exemplos: R$ 1.000 em 12x de R$ 100 (…1785), Básico a R$ 2.000 (…1277), Básico a R$ 2.500 (…3983), R$ 8.500 (…0195, …2298, …9522), 3x de R$ 500 (…4686, …6126), R$ 1.700 e R$ 2.700 (…9032), 750 + 750 (…1797) e 12x de R$ 150 em vez de 149 (…1993, …6704).
- Leads do Maranhão: dos 8 que ouviram preço, uns ouviram R$ 1.500 ou 12x de R$ 149, outros R$ 2.000 ou 12x de R$ 200, e o contrato fechado foi de R$ 3.000.

**Exemplo.** …7465, 14/12/2026, 16:01: frentista com renda de R$ 1.600 a R$ 2.500 recebeu R$ 2.000 à vista no Pix, válido por um dia, sem a opção de 12x de R$ 149. Sumiu depois da proposta.

**O que a fonte diz sobre a regra.** Pela decisão do dono de 12/12/2026, as condições eram decididas caso a caso pelo gerente comercial da época. O problema apontado não é haver exceção, é não haver registro dela. Também faltava faixa de honorário cadastrada para PC PR, PC MA e CBM MA.

**Consequência.** Leads parecidos recebem ofertas diferentes, e o lead de renda baixa recebe a oferta que menos cabe no bolso dele. O relatório dos leads do Maranhão registra ainda respostas confusas sobre pagamento: ao …7270, sem renda, foi oferecido só cartão; a pergunta do …8389 ("tem que pagar algo adiantado ou só após vencer o processo?") ficou sem resposta.

#### 3.5.5 Encerrar logo depois do "não tenho"

**O que é.** O lead diz que não tem dinheiro agora, e a conversa é encerrada no ato, sem outra forma de pagamento e sem perguntar quando ele teria.

**Exemplos.**

- …0943, 15/12/2026: 43 pontos, caso viável. Disse "Ainda não". Foi desqualificado dois minutos depois (10:57), sem conversa, e recebeu o pedido de 5 estrelas.
- …2235, 15/12/2026: 57 pontos, caso viável. Disse "Nao tenho condicao de fazer esse investimento" e não recebeu outra forma de pagamento.
- …9920, 11/12/2026, 11:58: desqualificado no meio da qualificação. O preço nunca foi apresentado.

Dois casos de 11/12/2026 na mesma linha: …1785 foi marcado "Desqualificado" depois de dizer "Está bem barato / Tá ok", e um dos leads de final …7816 foi desqualificado em 9 minutos, com despedida pronta e pedido de 5 estrelas, embora o sistema o tivesse marcado como caso forte parado por renda, para uma pessoa revisar.

**Quanto pesa.** No estudo de 14 dias, dos 12 leads qualificados pela Bia que a equipe desqualificou, 10 foram por motivo financeiro. No relatório do Maranhão, só 2 dos 8 que ouviram preço disseram claramente que não tinham dinheiro. O relatório conclui que os dados não mostram o dinheiro como principal motivo das perdas: 37 dos 45 leads confirmados pararam antes do preço. É uma amostra de 6 dias e 8 pessoas, pequena demais para porcentagem confiável.

#### 3.5.6 Duas ou três pessoas no mesmo lead

**O que é.** O lead é passado de uma pessoa para outra no mesmo dia, sem contexto, e no fim ninguém fica responsável.

**Quanto apareceu.** Auditoria comercial de 11/12/2026: pelo menos 8 leads.

**Exemplos (11/12/2026).**

- …0195: passou pela Isabella, pelo gerente comercial da época (13:36) e pelo Alan (14:51), e depois ninguém falou. Era um caso de pessoa com deficiência, com posse marcada para 15/12/2026.
- …1544: às 17:02 o Alan escreveu ao lead "não sei se tu já conversou com a Isa".
- …3079 e …6225: a Bia já tinha feito apresentação, dor e prova antes de a pessoa entrar, e a pessoa recomeçou do zero.

**Consequência.** O lead repete a história, e a responsabilidade se dilui. A auditoria aponta o formato como causa, em hipótese fundamentada: o gerente comercial da época assumia, fazia parte da conversa e repassava para um terceiro fazer a ligação.

#### 3.5.7 O checklist na hora errada

**O que é.** O checklist é o roteiro de vendas com etapas de conexão (histórico, dor, desejo), autoridade, prova social e urgência. O erro é aplicá-lo quando o lead fez uma pergunta objetiva e está esperando a resposta.

**Quanto apareceu (medição do checklist, 303 momentos).**

| Etapa | Total | Ajudou | Neutro | Atrapalhou |
|---|---|---|---|---|
| Diagnóstico e formulário | 127 | 41 | 48 | 38 |
| Outras perguntas (qualificação, fase, investimento) | 51 | 17 | 20 | 14 |
| Histórico ("há quanto tempo estuda") | 34 | 3 | 12 | 19 |
| Autoridade ("12 anos, 22 estados") | 23 | 5 | 11 | 7 |
| Desejo ("o que mudaria na sua vida") | 20 | 5 | 7 | 8 |
| Urgência | 19 | 7 | 5 | 7 |
| Prova social | 14 | 4 | 7 | 3 |
| Dor | 11 | 7 | 3 | 1 |
| Implicação | 4 | 0 | 2 | 2 |

Por quem fez a pergunta:

| Quem | Total | Ajudou | Neutro | Atrapalhou |
|---|---|---|---|---|
| Bia | 221 | 72 | 86 | 63 (29%) |
| Isabella | 60 | 7 | 21 | 32 (53%) |
| Alan | 21 | 10 | 8 | 3 (14%) |
| Perfil "Casil", usado pela Maíra | 1 | 0 | 0 | 1 |

- A pergunta de histórico é a que mais atrapalha: ajudou 3 vezes e atrapalhou 19.
- Nas perguntas de conexão, a Isabella fez 32: 2 ajudaram e 20 atrapalharam. A Bia fez 34: 12 ajudaram e 9 atrapalharam.
- Pergunta de conexão com a pergunta do lead pendente: 25 momentos, 1 ajudou e 18 atrapalharam. Sem nada pendente: 44 momentos, 14 ajudaram e 12 atrapalharam.

**Exemplos (14/12/2026).**

- …5369, 16:22: perguntou "Qual valor pra entrar com a ação?" pela segunda vez. A Isabella respondeu "já te passo os valores… Antes, me conta: há quanto tempo você vem estudando?", a mesma pergunta que ele tinha ignorado às 14:06. Sumiu.
- …3266, 16:08: pediu "valor investido e chance real". Recebeu duas perguntas de desejo e respondeu: "Vc consegue me passar o valor? Minha decisão é particular mesmo, desculpe". O preço só chegou cerca de 2 horas depois do primeiro pedido.
- …8561, 17:34: era o lead mais quente do dia ("Pretendo dar seguimento sim!!", "o que eu preciso fazer?"). O preço ficou retido porque faltava a etapa de prova social. Ele perguntou "E qual o valor do honorário?" e ficou sem resposta até o fim do dia.
- …5165, das 13:34 às 13:39: já negociava o pagamento desde 10/12/2026 (o Alan tinha oferecido 3x de R$ 500). A Bia recusou o valor, mandou o texto de autoridade e perguntou "há quanto tempo esse sonho da farda te acompanha?". Ele cobrou "Entendeu sobre os valores?" e recebeu outro "antes disso, me conta a sua caminhada". Sumiu.

A mesma medição registra a volta ao começo do roteiro com quem já estava adiante: o …4510 já tinha visto a lista, a conta e o preço e recebeu do Alan "antes de conferirmos as questões, há quanto tempo…"; o …7928 já tinha aceitado pagar no cartão e recebeu quatro perguntas de conexão seguidas.

A auditoria de 11/12/2026 mostra o mesmo padrão: …6704 recebeu 7 perguntas de dor antes do valor (preço pedido às 11:26, dado às 15:29) e …5755 escreveu "12x cabe, como faço?" e recebeu, às 12:00, "há quanto tempo você se prepara". O erro oposto também aparece: pular o checklist e mandar o preço por texto sem nenhuma prova, e o lead recusa (…9522, …8133, …1785).

**Consequência.** Nos exemplos acima, quem já tinha dito "quero" ou pedido o preço duas vezes recebeu pergunta de histórico ou de desejo, e a conversa esfriou ou parou. A medição conclui que hoje o checklist atrapalha mais do que ajuda, não pelas perguntas em si, mas pelo momento em que são feitas.

**Cuidados com esses números.** O efeito de cada momento foi julgado pelo que o lead fez em seguida. Em vários casos a causa provável é outra: atendente que não apareceu, lead frio vindo do anúncio ou mensagem não entregue por falha de pagamento do WhatsApp Business. A amostra é praticamente de um dia.

#### 3.5.8 Outras falhas da equipe registradas

- **Não entregar o que o lead pediu.** …0243 (11/12/2026, 09:04): o áudio chamou o lead por outro nome e só pediu o formulário. …7575 (14/12/2026): ficou para o lead descobrir sozinho quais questões errou no caderno dele.
- **Promessa de resultado enviada apesar do aviso do sistema:** …0195 (11/12/2026, 13:57, com "não existe risco nenhum"), …9340 (11:52) e …9117 (18:08).
- **Escassez contraditória entre conversas:** "3 vagas" em duas conversas e "2 últimas vagas" em outra, no mesmo dia; data do recesso informada de três formas diferentes.
- **Marcar a ligação custa mais mensagens que a venda.** "Negociação e agendamento de ligação" foi a maior categoria de esforço de 11/12/2026 (23% das mensagens humanas), e a maior parte era combinar horário. No …4160, a ligação marcada para 17:30 foi perdida.
- **Cobrança manual.** No …3049 foram 16 mensagens de cobrança entre 18:23 e 21:18 e 4 links de pagamento desde 18:04, com o cartão recusado.

---

### 3.6 Erros do sistema em volta

São falhas que não estão na conversa, e sim nas ferramentas que a equipe usa para saber quem atender e nos avisos que o sistema dá.

#### 3.6.1 Cartão de urgências: alarme falso, motivo errado, atraso e falta

**O que é.** O cartão deveria mostrar, na hora, quem está esperando resposta. Foram encontrados quatro defeitos diferentes.

**Alarme falso.** Na auditoria comercial de 11/12/2026 houve 104 chamados de lead esperando a especialista. Desses, 16 foram fechados como falsos (15%): por exemplo …4034, …7337 e …9166. Outros subiram com a última fala sendo da própria equipe (…8133, …8185) ou por um "agradeço" do lead depois da desqualificação (…3347). A mesma auditoria avisa que esses 16 vêm de uma regra antiga, corrigida em 11/12/2026 e 12/12/2026. Ela registra ainda pelo menos 17 conversas com chamado ao gerente comercial da época sem ação visível no texto, com a ressalva de que pode ter havido ação fora do WhatsApp.

**Motivo errado (auditoria do Maranhão).**

- …6226: marcado como "qualificado parado", mas nunca respondeu.
- …1509: "perguntou o preço", mas ele falou de nota de corte.
- …1555 e …8843: "3 mensagens saíram", quando saíram 1 e 2.
- …7270: pedido de intervenção, quando o Alan já estava negociando.

**Atraso ou falta na hora crítica (auditoria do Maranhão).** Dos 40 leads que deveriam ter entrado no cartão, 37 entraram e 3 não (…8343, …2445 e …5517, que só geraram o cartão "cadastre a edição", que não chama ninguém para falar com o lead). Em 12 leads o cartão veio tarde ou faltou quando mais importava:

- …0789: a pergunta das 18:11 de 14/12/2026 só virou cartão às 09:00 do dia seguinte.
- …3163: o cartão chegou 207 minutos depois de o lead parar.
- …0943: o cartão chegou 27 minutos depois de o lead já ter sido desqualificado.
- …2235: o "Oi" das 17:15 de 15/12/2026 não gerou cartão. O …6066 ficou 25 minutos esperando sem cartão, e o …7270, 30 minutos.
- …4344: qualificado às 18:10 de 14/12/2026; o sistema só gerou o resgate às 22:03, e a equipe só foi chamada às 09:00 de 15/12/2026.

**As regras por trás, como estavam na data da auditoria (15/12/2026).**

- Não havia cartão quando o lead escrevia por último já em atendimento humano: …2235, …9920, …0789, …6066, …7270.
- O resgate fora do horário ia para o próximo dia útil, e o de sexta pulava para segunda, sem plantão: …7816, …5689, …6225, …5417.
- Não havia chamada imediata quando o lead era qualificado em horário útil.

**Consequência.** Com alarme falso e motivo errado, a equipe deixa de confiar no cartão. A auditoria de 11/12/2026 escreve, como hipótese, que com esse volume de alarmes é racional ignorá-los, e que corrigir o ruído vem antes de cobrar ação. Com atraso e falta, o lead que escreveu por último fica sem ninguém saber.

Onde mora no sistema: os chamados de espera são `espera_escalada`; os fechados como falsos, `espera_falsa_fechada`; o resgate do qualificado parado, `resgate_qualificado`.

#### 3.6.2 A etapa que não muda quando a proposta é feita por áudio ou ligação

**O que é.** Quando o preço é apresentado por áudio ou numa ligação, sem nada escrito, a etapa do lead não muda para "Proposta apresentada".

**Exemplos (auditoria do Maranhão).**

- …7270: recebeu o preço por áudio, e a etapa ficou "Em atendimento".
- …5689: recebeu a proposta numa ligação, sem nada por escrito na conversa.

**Consequência.** O painel mostra menos propostas do que houve. No Maranhão foram 5 propostas (…0851, …9580, …5689, …7465 e …7270), e a percepção era de 2 ou 3. A auditoria trata como hipótese que o painel conte só pela etapa.

**Outros desencontros de etapa nas fontes.**

- …3070: o atendente confirmou o "sem caso", mas a etapa ficou "Em diagnóstico".
- No estudo de 14 dias, 48 dos 93 casos de manual não tinham etapa que mostrasse a decisão da pessoa, e "Fora do escopo" foi usado para desinteresse.
- Em 11/12/2026, o sistema registrou zero ligações. O registro de ligação no painel só existe desde 12/12/2026. As cinco ligações citadas na auditoria foram encontradas no texto das conversas.

#### 3.6.3 Avisos que não seguram o erro, ou que seguram a venda

**O que é.** O sistema avisa a pessoa antes de certas mensagens saírem. Os avisos erram dos dois lados.

- **Avisam e a mensagem sai mesmo assim.** Em 11/12/2026, o aviso "preço antes da prova" disparou 41 vezes, e em boa parte delas a proposta foi enviada. O aviso de promessa de resultado também foi ignorado em três conversas (item 3.5.8). O pedido de 5 estrelas a quem não é cliente já gerava aviso e saiu em 7 conversas.
- **Seguram o que não deviam.** Na medição do checklist, o aviso de que faltava uma etapa (histórico, dor ou prova) segurou o preço de quem já tinha pedido. O caso é o …8561 (14/12/2026, 17:34).
- **Não são vistos.** Na auditoria do Maranhão, os avisos e cartões aparecem como não vistos em massa (item 3.5.1).

**Consequência.** O aviso não impede a proposta fora da regra e ainda atrasa a resposta ao lead mais quente.

#### 3.6.4 Limites técnicos que deixaram lead sem resposta

Da auditoria do Maranhão:

- **PDF com mais de 10 páginas não é lido:** …0765 e …9920.
- **A transcrição de áudio falhou por limite do serviço:** …7465 e …0851.
- **"Mensagem não suportada" sem pedido de reenvio:** …4283, …3132, …4906 e …3733. Na reavaliação de 16/12/2026 o mesmo aconteceu em …9467 e …6165.

**Consequência.** O lead acha que já contou o caso, e do lado do escritório ninguém leu.

#### 3.6.5 O que o sistema não grava e impede medir

O estudo de 14 dias lista o que não deu para medir, por falta de registro:

- O veredito final da pessoa nos casos de manual, com resultado, nota, erradas e quem decidiu.
- O motivo de a equipe contrariar a Bia.
- O corte, a mínima, o valor do ponto e a versão da lista usados em cada decisão. Só existe a ficha atual, sem histórico.
- As questões que foram enviadas ao lead.
- A origem e a unidade da nota (formulário, fala ou foto; acertos ou pontos).
- A conferência posterior com o cartão-resposta, o parecer do advogado e o resultado do processo.

Na auditoria de 11/12/2026 ficaram sem dado: a arrecadação efetiva do dia, o tempo de tela por pessoa e as ligações feitas fora do painel. Além disso, 128 mensagens de áudio ou arquivo da equipe estavam sem nome de quem enviou e foram atribuídas por inferência.

Onde mora no sistema: o tempo de tela por pessoa fica em `sp_atividade`, que a auditoria não leu.

---

### 3.7 Tabela-resumo

A gravidade é uma leitura pelo efeito na venda, feita para este documento a partir das fontes: **alta** quando o erro perde ou dispensa um lead com caso, deixa um qualificado sem atendimento ou diz ao lead algo errado sobre o direito dele; **média** quando atrasa, irrita ou tira credibilidade; **baixa** quando é ruído. As quantidades valem dentro de cada medição e não se somam.

| Erro | Medição | Quantidade | Gravidade |
|---|---|---|---|
| **Conversa da Bia** | | | |
| Afirmação sem base | Reavaliação de 16/12/2026 (avaliação de 14/12/2026) | 51 vezes em 31 conversas (cerca de 25) | Alta |
| Não respondeu primeiro | Reavaliação de 16/12/2026; medição do checklist | 17 vezes; 97 momentos, 60 atrapalharam | Alta |
| Segurou ou não mandou a lista | Reavaliação de 16/12/2026; leads do Maranhão | 11 conversas; pelo menos 10 conversas | Alta |
| Concurso errado | Reavaliação de 16/12/2026 | 6 vezes | Alta |
| Perguntou de novo | Reavaliação de 16/12/2026 (avaliação de 14/12/2026) | 32 vezes em 18 conversas (cerca de 40) | Média |
| Conta errada dita ao lead | Reavaliação de 16/12/2026; conferência dos 180 | 5 vezes; 3 contas da PM MA | Média |
| Raciocínio interno vazado | Reavaliação de 16/12/2026 | 3 conversas | Média |
| Preço indevido | Reavaliação de 16/12/2026 | 3 vezes | Média |
| Várias perguntas | Reavaliação de 16/12/2026 (avaliação de 14/12/2026) | 26 vezes (cerca de 38) | Baixa |
| Mensagem repetida | Reavaliação de 16/12/2026 | 15 vezes em 13 conversas | Baixa |
| Tratou não-lead como lead | Reavaliação de 16/12/2026 | 7 conversas | Baixa |
| Outras falhas de conversa | Reavaliação de 16/12/2026 | 72 vezes em 51 conversas | Baixa |
| **Envios automáticos** | | | |
| Follow-up que cai à noite é descartado | Auditoria do Maranhão | 8 leads pulados; 11 sem registro; saiu para 7 de 49 | Alta |
| Fala de pessoa desliga os follow-ups | Auditoria do Maranhão | 3 casos diretos; vale para todo lead em atendimento humano | Alta |
| Lembrete fora de contexto | Reavaliação de 16/12/2026 (avaliação de 14/12/2026) | 21 conversas (13) | Média |
| Formulário ou cobrança na hora errada | Reavaliação de 16/12/2026; medição do checklist | Mais de dez conversas (contagem deste documento); 38 de 127 momentos atrapalharam | Média |
| Reativação com falhas | Auditoria do Maranhão; reavaliação de 16/12/2026 | 6 defeitos listados; 2 conversas | Média |
| Pedido de 5 estrelas a dispensado | Auditoria de 11/12/2026; auditoria do Maranhão | 7 conversas; 3 leads | Baixa |
| **Diagnóstico** | | | |
| Não decidiu quando dava para decidir | Conferência dos 180 | 56 de 85 casos não decididos | Alta |
| Dispensou quem tinha caso (…6821) | Conferência dos 180 | 1 caso | Alta |
| Concurso ou ano trocado | Conferência dos 180 | 17 casos, 3 erros | Alta |
| Mínima, ponto ou lista não cadastrados | Conferência dos 180; estudo de 14 dias | 7 casos; 24 de 93 casos de manual | Alta |
| Gente entrou antes de a Bia fazer a conta | Conferência dos 180 | 19 casos, 15 davam para fechar | Média |
| Qualificou quem não tinha caso ou sem a nota (…9495, …9898) | Conferência dos 180 | 2 casos | Média |
| Etapa fora da objetiva tratada como objetiva | Conferência dos 180 | 1 erro, mais 2 presos | Média |
| Nota ou erradas lidas errado | Conferência dos 180 | 9 casos, 1 erro | Média |
| Acertos confundidos com pontos | Conferência dos 180 | 5 casos, 1 erro | Média |
| Valor do ponto errado na conta dita ao lead | Conferência dos 180 | 3 casos (PM MA) | Média |
| Limite de falas e segunda opinião segurando conta fechada | Conferência dos 180; estudo de 14 dias | 3 casos; 11 barrados, nenhum virou qualificado | Média |
| Qualificado sem colher as erradas | Conferência dos 180; estudo de 14 dias | 48 de 75; 96 de 114 | Média |
| Rótulo "reserva" e regras extras | Conferência dos 180 | 3 casos (2 erros), mais 5 rótulos | Baixa |
| **Formulário** | | | |
| Formulário como trava | Auditoria de 11/12/2026; leads do Maranhão | 6 exemplos e 5 arquivados; 12 de 17 não preencheram | Alta |
| Campos que apagam a conversa | Conferência dos 180; auditoria do Maranhão | 6 casos de leitura da nota; origem de 3 dos 8 erros de veredito | Alta |
| Concurso "OUTRO" | Estudo de 14 dias | 33 leads; a Bia fechou 1 | Alta |
| Arquivado como "não preencheu formulário" | Auditoria de 11/12/2026; conferência dos 180 | Pelo menos 5; 2 casos com nota acima da mínima | Alta |
| Formulário que não abre ou não envia | Auditoria de 11/12/2026; conferência dos 180 | 3 casos | Média |
| **Passagem e equipe** | | | |
| Leads passados sem nenhuma resposta | Auditoria de 11/12/2026; auditoria do Maranhão; estudo de 14 dias | 34 de 126 conversas; 19 de 41 leads; 64 de 119 qualificados parados | Alta |
| Falta do segundo contato | Auditoria de 11/12/2026; auditoria do Maranhão | 10 de 24 qualificados; 15 de 21 | Alta |
| Checklist na hora errada | Medição do checklist | 99 de 303 momentos atrapalharam | Alta |
| Encerrar logo depois do "não tenho" | Auditoria do Maranhão; estudo de 14 dias | 3 leads; 10 de 12 desqualificações por motivo financeiro | Alta |
| Preço diferente para cada lead | Auditoria de 11/12/2026 | Pelo menos 13 de cerca de 25 propostas | Média |
| Primeira mensagem vazia | Auditoria do Maranhão; auditoria de 11/12/2026 | 2 exemplos; 3 exemplos | Média |
| Duas ou três pessoas no mesmo lead | Auditoria de 11/12/2026 | Pelo menos 8 leads | Média |
| **Sistema em volta** | | | |
| Cartão de urgências atrasado ou faltando | Auditoria do Maranhão | 12 leads tarde; 3 de 40 fora | Alta |
| Cartão de urgências com alarme falso ou motivo errado | Auditoria de 11/12/2026; auditoria do Maranhão | 16 de 104 chamados; 5 leads com motivo errado | Média |
| Avisos ignorados ou que seguram o preço | Auditoria de 11/12/2026; medição do checklist | 41 disparos de "preço antes da prova"; 1 caso de preço retido | Média |
| Etapa não muda com proposta por áudio ou ligação | Auditoria do Maranhão | 2 leads; 5 propostas vistas como 2 ou 3 | Baixa |
| Limites técnicos (PDF, áudio, mensagem não suportada) | Auditoria do Maranhão; reavaliação de 16/12/2026 | 8 leads; 2 conversas | Baixa |

---

## 4. As soluções propostas e as decisões do dono

Esta seção junta duas coisas: o que foi proposto para corrigir os erros da Bia (a IA que atende os leads pelo WhatsApp) e o que o dono decidiu sobre cada proposta. Ela se apoia em cinco fontes:

- o registro de decisões do dono em dezembro de 2026, que guarda a fala dele entre aspas;
- a lista de pendências do escritório;
- a reavaliação das conversas da Bia de 16/12/2026 (64 conversas, nota média 5,4);
- a conferência de 180 diagnósticos da Bia contra o critério do dono;
- o estudo de 16/12/2026 sobre como o diagnóstico fecha hoje (03 a 16/12/2026, 324 leads).

Três avisos de leitura:

- **Decisão mais nova vale mais.** O dono fixou em 04/12/2026 que, quando duas decisões conflitam, vale a mais recente: "Mas prevalecendo o que decidimos por ultimo, sempre". Por isso o critério de 16/12/2026 (item 4.1) passa na frente de qualquer regra anterior que diga o contrário.
- **Decidir não é o mesmo que estar no ar.** Esta seção diz o que foi proposto e o que o dono respondeu. O que já foi publicado e o que ainda está em construção ficam nas seções seguintes do documento.
- **Quatro estados aparecem nas tabelas do item 4.3:** "Aprovado" (o dono disse sim, com a fala registrada), "Recusado" (o dono disse não), "Decidido pelo critério" (o dono não respondeu item por item, mas o critério de 16/12/2026 resolve a questão) e "Sem resposta registrada" (a proposta foi feita e não há fala do dono sobre ela no registro de decisões).

Alguns termos, explicados uma vez:

- **Lead:** a pessoa que chamou o escritório no WhatsApp.
- **Diagnóstico:** a etapa em que a Bia responde se o candidato tem caso para o escritório.
- **Mínima:** a nota mínima de aprovação que o edital exige na prova objetiva.
- **Lista:** as questões da prova que o escritório considera passíveis de anulação. É o que o lead recebe para conferir quais errou.
- **Régua:** os dados do concurso que a conta usa (a mínima, o valor de cada questão e a lista).
- **Radar:** o cadastro de concursos do escritório, onde a régua e a lista ficam guardadas.
- **SDR:** a pessoa do Comercial que recebe o lead depois da Bia. Nas mensagens ao lead, a Bia a chama de "a especialista".
- **Manual:** a etapa "Diagnóstico manual", para onde o caso vai quando a Bia não fecha a conta e uma pessoa precisa decidir.

Onde mora no sistema: as decisões estão em `decisoes/2026-12.md` e as pendências em `pendencias.md`, no repositório `segundo-cerebro`. As decisões de 16/12/2026 sobre a Bia e o diagnóstico foram registradas pela sessão `011HqPuFGF9ZraD74qHdCBnV`.

### 4.1 O critério do diagnóstico definido pelo dono em 16/12/2026

**De onde veio a decisão**

Em 16/12/2026 o dono recebeu o estudo de como o diagnóstico fecha hoje. O estudo mostrava que a Bia fechava sozinha 39% dos casos (127 de 324 leads) e listava o que precisaria existir para a conta ser exata em todo concurso anunciado: a régua completa de cada concurso por cargo e por cota, uma lista só como fonte, a validação jurídica de cada questão da lista, a data de conferência de cada dado, a modalidade de cota e o tipo de caderno de cada lead. O estudo também apontava que não há critério escrito de viabilidade para as fases fora da prova objetiva e que o sistema não guarda a data de homologação dos concursos.

O dono respondeu com um critério mais simples. O registro da decisão diz: a régua nunca estará completa com o concurso em andamento, e cota, vagas e homologação não seguram o caso.

**A regra, em uma frase**

Na prova objetiva, o lead é qualificado quando errou questões suficientes da lista do escritório para alcançar a mínima.

> "Ele ter errado questões suficientes para atingir a pontuação mínima dentro da nossa lista de questões e ponto. Não tem que ficar inventando."

A conta é esta:

> nota do lead em pontos + (questões da lista que ele errou × valor de cada questão naquele concurso) = nota que ele pode alcançar

Se a nota que ele pode alcançar chega à mínima, ele é qualificado.

Só três dados entram na conta: **a mínima, o valor do ponto e a lista**. A mínima e o valor do ponto são conferidos no edital de cada concurso, e a lista é a do escritório. Ficam de fora, como motivo para segurar o caso: cota, número de vagas, linha de corte da classificação, homologação e qualquer exigência de "régua completa".

**As oito regras do critério, com a fala do dono**

| Nº | Regra | Fala do dono (16/12/2026) |
|---|---|---|
| 1 | Qualifica quem errou questões suficientes da nossa lista para alcançar a mínima. Só isso. | "Ele ter errado questões suficientes para atingir a pontuação mínima dentro da nossa lista de questões e ponto. Não tem que ficar inventando." |
| 2 | Cota, vagas e homologação não seguram o caso. A régua nunca estará completa com o concurso em andamento. | A mesma fala da regra 1. O complemento está no registro da decisão. |
| 3 | O valor do ponto é o de cada concurso. Nunca se presume que um acerto vale 2. | "A gente tem que analisar quantos pontos cada questão vale no concurso. Isso varia de concurso para concurso." |
| 4 | Questão de tese fraca (aquela em que o escritório vê menos chance de anulação) soma na conta igual à de tese forte. | "A tese fraca tem que somar igual a forte mesmo. Isso é um problema do juiz." |
| 5 | Saber quais questões da lista o lead errou é parte obrigatória do diagnóstico, mesmo quando a nota já alcança a mínima e a Bia qualifica. | "Ainda que a Bia qualifique quando já alcança a mínima, faz parte do diagnóstico saber quais questões o lead errou, isso é imprescindível." |
| 6 | Fora da prova objetiva a decisão é humana. A Bia colhe o caso, faz as perguntas já definidas e passa ao atendente. | "A qualificação tem que ser pegar o caso do cara, fazer as perguntas que a gente já mandou e passar para o atendente humano." |
| 7 | Quem zerou uma matéria (ou não fez o mínimo de uma disciplina) fora da nossa lista, e quem já passa da mínima sem ter errado nenhuma questão da lista: qualifica e passa ao atendente, mas a Bia manda a lista de questões antes de passar. | "Qualifica sim, porém a gente precisa mandar a nossa lista de questões para ele antes de passarmos para o atendente." |
| 8 | As frases de venda da Bia ficam ("centenas de posições", "a especialista fala com você agora" e as do mesmo tipo). | "Essas afirmações sem base, eu não quero tirar, quero mantê-las. No resto, eu concordo com as suas correções." |

Uma nona decisão do mesmo dia trata de quem confere o trabalho da Bia: a amostra de 100 a 200 conversas é conferida pela própria sessão do Claude, e não pela equipe. A fala: "Você pode fazer, pegar essa amostra de 100 a 200 conversas e conferir."

**Regra 1 e regra 2: o que entra e o que sai**

A conferência dos 180 diagnósticos mostrou onde o sistema vinha colocando condição a mais do que o dono quer:

- **Rótulo "reserva".** Quando o lead alcançava a mínima mas ficava abaixo da linha de corte das vagas, a Bia rotulava o caso como "reserva". Em dois casos da PMERJ 2024 (…1993 e …7009) a conta dava qualificado (62 e 64 pontos) e o rótulo saiu "reserva". O mesmo rótulo apareceu em mais cinco casos (…2403, …2595, …7465, …2235 e …3163) sem parar o atendimento.
- **Corte, cota ou barreira citados sem necessidade.** Em cinco casos (…4999, …9696, …4344, …5270 e …7575) a Bia citou corte, cota ou barreira, sem mudar o resultado.
- **Cota como motivo para mandar a uma pessoa.** Pelo estudo, a nota que fica entre a mínima das cotas e a mínima geral vira "depende" e vai para a SDR conferir a modalidade.

Pelo critério, nada disso segura o caso. A linha que decide é a mínima.

**Regra 3: o valor do ponto de cada concurso**

A conferência registrou oito casos com essa causa, o valor do ponto ou a unidade da nota (acertos ou pontos):

- **…9495 (PMERJ 2024):** o lead tinha 34 pontos. A Bia leu como 34 acertos, dobrou para 68 e qualificou. A conta certa era 34 + 16 = 50, com mínima 60: sem caso. Foi o único dos oito em que o engano mudou o resultado.
- **Outros quatro (…6270, …5186, …3036 e …3070):** a conta dava sem caso nas duas leituras, e a dúvida mandou o lead para uma pessoa sem necessidade. Na PC PR 2026, acerto e ponto são a mesma coisa.
- **PM MA 2026 (…5270, …0943 e …8902):** o resultado saiu certo, mas a conta dita ao lead saiu errada. A Bia somou 1 ponto por questão. Nessa prova de certo ou errado, a questão anulada que ele errou vale 2 e a deixada em branco vale 1.

Outros casos, registrados com outra causa, têm o mesmo problema por trás:

- **Polícia Penal RJ (…3769):** a conta foi feita a 2 pontos por questão, na régua da PMERJ 2024. O certo era 1,25 por questão: 48,75 + 9 × 1,25 = 60, qualificado.
- **PMERJ 2014 (…6821):** a prova foi contada a 2 pontos, na régua de 2024, e o lead saiu como sem caso. O certo era 16 + 4 de História = 20, qualificado. Uma pessoa da equipe reverteu. A conferência aponta este como o erro mais grave: a Bia dispensou quem tinha caso.
- **Polícia Penal RJ e RS (…4709, …7115, …8569, …9853 e …4131):** o valor de 1,25 por questão não estava cadastrado.
- **PM MA (…3151):** a régua estava sem valor de ponto.

No mesmo dia, em outra sessão de trabalho, que cuidava do Radar, o dono reforçou o ponto. O histórico do sistema registra as falas "cada questão que o lead errar da nossa lista devolve para ele 2 pontos", para a prova de certo ou errado, e "Tem que conferir no edital sempre e enviar essas informações pra bia". Essas duas falas estão no histórico de alterações do sistema, e não na tabela de decisões.

Onde mora no sistema: os campos da régua que decidem são `corte` (a mínima), `ponto` e `questoes`, em `radar_concurso.regua_json`; a conta é `_triagem_da_regua`, em `app/routes/sentinela_ops.py`. A regra da prova de certo ou errado entrou como o campo `errada_desconta` (PR #1647 do `silvapinto-comercial`, de 16/12/2026).

**Regra 4: tese fraca soma igual**

O estudo mostrou duas regras convivendo no sistema: uma que dizia "só forte ou média" e outra que mandava incluir "o máximo de questões, ainda que a tese seja fraca". Na conta, as fracas já somavam. Mas a conta que só fechava por causa delas virava "depende" e ia para uma pessoa. Na conferência, um caso da PMES (…1363) ficou parado porque a tese fraca não somou.

A decisão do dono encerra a dúvida: soma igual. Avaliar a força da tese é assunto do processo, não do diagnóstico. A decisão combina com quatro anteriores dele, todas no registro de dezembro:

- em 08/12/2026, no CBMERJ 2025 (curso de oficiais): "Inclua as fracas e crie o card com o atalho";
- em 10/12/2026, na PM MA: "Isso está incluindo as de tese fraca? Se não inclua, temos o máximo de questões.";
- em 15/12/2026, na PM SC 2026: lista de 13 questões aprovada com as fracas (3 médias e 10 fracas);
- em 16/12/2026, ao pedir a revisão de todos os concursos com as fracas incluídas.

**Regra 5: as questões erradas são obrigatórias**

Esta regra não muda quem é qualificado. Ela muda o que conta como diagnóstico completo.

- Decisões de 04/12/2026 continuam valendo: "Quem atinge a mínima é sempre qualificado" e "Na pmerj 2014, se ele tirou mais de 14 pontos é qualificado". Nesses casos a Bia qualifica pela nota.
- O que o dono acrescentou em 16/12/2026: mesmo qualificando pela nota, a Bia tem de pedir as questões erradas. O diagnóstico só está completo com elas.

Os números explicam por que ele fez questão disso:

- No estudo de 03 a 16/12/2026, de 114 leads qualificados (ou em "reserva") pelo formulário, 96 (84%) saíram sem a Bia saber quais questões o lead errou.
- Na conferência dos 180 casos, de 75 qualificados corretos, as questões erradas apareciam na conversa em 21, foram deduzidas em 6 (por exemplo, "zerei História") e não foram colhidas em 48. Desses 48, 35 são da PMERJ 2014. Essa separação é leitura de quem conferiu, feita sobre o campo de questões erradas.

**Regra 6: fora da prova objetiva, a decisão é humana**

Para TAF, psicotécnico, exame médico, investigação social, heteroidentificação, discursiva, títulos e nomeação, o dono não quer critério automático. A Bia colhe o caso, faz as perguntas já definidas para a fase e passa ao atendente, sem dar resultado.

O estudo mostra que o sistema já trabalha assim: fora da objetiva, a fase sempre qualifica e não existe "sem caso". A decisão confirma esse desenho: o dono não pede um critério automático de viabilidade para cada fase, que o estudo tinha apontado como inexistente para títulos, heteroidentificação, psicotécnico, discursiva e toxicológico.

O que precisa de correção, pela conferência, é a Bia reconhecer a fase pelo que o lead fala. No caso …8978 (TJRJ), ela tratou uma heteroidentificação como prova objetiva. Outros dois casos ficaram presos por fase lida errado (…9984 e …5560).

**Regra 7: os dois casos que o critério não cobria**

A conferência dos 180 casos terminou com duas perguntas ao dono, porque a regra 1 não respondia:

1. O lead que zerou uma matéria, ou não fez o mínimo de uma disciplina, fora da nossa lista (exemplos: …4316, …2447, …2255, …8536, …4131 e …6007).
2. O lead que já passa da mínima sem ter errado nenhuma questão da lista (exemplo: …0420).

Enquanto o dono não decidia, a Bia passava os dois casos para uma pessoa. A resposta veio no mesmo dia, em duas falas seguidas. A primeira foi "Nos dois casos qualifica e passa para o atendente". Logo depois ele corrigiu: "Vou fazer uma correção. Qualifica sim, porém a gente precisa mandar a nossa lista de questões para ele antes de passarmos para o atendente." Vale a segunda, que é a que está no registro de decisões: qualifica nos dois casos e passa ao atendente, mas a lista de questões vai ao lead antes da passagem.

Uma observação sobre a ordem das decisões. Em 04/12/2026 o dono tinha fixado que, na prova objetiva, quem não errou nenhuma questão da lista é sem caso. A decisão de 16/12/2026 trata do lead que já passa da mínima. Nesse ponto em que as duas se encontram, vale a de 16/12/2026, por ser a mais recente.

**Regra 8: as frases de venda ficam**

A reavaliação de 16/12/2026 contou "fato inventado" 51 vezes, em 31 conversas, e recomendou cortar as afirmações sem base. Parte dessa contagem vinha de frases fixas da Bia, como "Cada questão anulada pode te fazer subir centenas de posições" (em cinco conversas) e da promessa de especialista "agora" ou "em instantes". O dono recusou essa correção e aprovou as outras duas (item 4.3).

Sobre a frase da especialista, ele já tinha decidido na véspera, 15/12/2026: "pode manter, a especialista fala com você agora... foi um erro da equipe". Ou seja, para o dono a frase está certa. O erro é a equipe não cumprir o que ela promete.

**Como fica cada situação**

| Situação do lead | O que vale | Decisão |
|---|---|---|
| Abaixo da mínima, e a nota mais as questões da lista que errou alcança a mínima | Qualificado | 16/12/2026 |
| Já na mínima ou acima, e errou questões da lista | Qualificado. A Bia pede as questões erradas mesmo assim | 04/12/2026 e 16/12/2026 |
| PMERJ 2014 com mais de 14 pontos | Qualificado. A Bia pede as questões erradas mesmo assim | 04/12/2026 e 16/12/2026 |
| Já passa da mínima e não errou nenhuma questão da lista | Qualifica e passa ao atendente. A lista vai ao lead antes | 16/12/2026 |
| Zerou matéria ou não fez o mínimo de uma disciplina, fora da lista | Qualifica e passa ao atendente. A lista vai ao lead antes | 16/12/2026 |
| Abaixo da mínima mesmo com todas as questões da lista | Não se qualifica pelo critério. Hoje esse resultado não sai sozinho: fica como dispensa sugerida, para uma pessoa revisar | Regra em vigor |
| Fase fora da objetiva | A Bia colhe o caso, faz as perguntas da fase e passa ao atendente, sem resultado | 16/12/2026 |

**O que muda em relação ao que o sistema fazia**

| O sistema fazia | Pelo critério |
|---|---|
| Rotulava "reserva" quem alcançava a mínima e ficava abaixo da linha das vagas | A linha das vagas não segura o caso |
| Mandava para uma pessoa a nota entre a mínima das cotas e a mínima geral | A cota não segura o caso |
| Mandava para uma pessoa a conta que só fechava com tese fraca | Tese fraca soma igual |
| Presumia o valor do ponto quando ele não estava cadastrado, ou decidia a unidade da nota por aritmética | Vale o valor do ponto daquele concurso, conferido no edital |
| Qualificava pela nota sem pedir as questões erradas | Qualifica, e pede as questões erradas sempre |
| Mandava para uma pessoa quem zerou matéria fora da lista e quem passa da mínima sem errar questão da lista | Qualifica e passa ao atendente, com a lista enviada antes |
| Fora da objetiva: colhia e passava, sem resultado | Continua igual |

### 4.2 As demais decisões de dezembro, por tema

As tabelas abaixo trazem as decisões de dezembro de 2026 que tocam a Bia, o diagnóstico e o atendimento, agrupadas por tema e em ordem de data. Quando o registro não guarda uma fala, a coluna diz de onde a decisão veio.

**Modelos de IA da Bia**

| Data | Decisão | Fala do dono |
|---|---|---|
| 01/12/2026 | Testar o Fable 5.2 só na fase do diagnóstico (fala e leitura), por 15 dias, com auditoria em 17/12/2026. Sem melhora, reverte | "vamos fazer o teste do fable por 15 dias [...] caso nao tenha melhora revertemos" |
| 01/12/2026 | Dar ao Fable mais espaço na leitura da conversa. Todo "sem caso" passa por uma segunda opinião da IA, que só pode salvar o caso, nunca dispensar | "Dê ao fable 5.2 esse espaço" |
| 06/12/2026 | Fim do teste: a Bia volta ao Opus 5.5. O estudo mostrou 80% a mais de custo, sem benefício | "Pode voltar para o Opus. Volte a BIA para o Opus 5.5." |
| 06/12/2026 | A Bia troca o Sonnet 5 pelo Sonnet 5.5, pelo mesmo preço | "Use o Sonnet 5.5." |

Onde mora no sistema: chaves `BIA_MODELO_DIAGNOSTICO` e `BIA_SEGUNDA_OPINIAO`; PRs #1400, #1404, #1413, #1414, #1516 e #1518 do `silvapinto-comercial`.

**Regras do diagnóstico decididas antes de 16/12/2026**

| Data | Decisão | Fala do dono |
|---|---|---|
| 02/12/2026 | Apelido de ano do concurso (edital de um ano, prova no outro) e troca de edição: a Bia troca sozinha e confere com o lead | "Troca sozinha, confere se o lead vai reagir. Se ele disser que realmente é o concurso anterior, manda a correta. A ideia é que o diagnóstico seja feito com a bia ajudando o máximo possivel" |
| 04/12/2026 | PMERJ 2014: mais de 14 pontos é qualificado | "Na pmerj 2014, se ele tirou mais de 14 pontos é qualificado" |
| 04/12/2026 | Quem atinge a mínima é qualificado. Prova objetiva sem errar nenhuma questão da lista é sem caso. Lead que some vai à SDR em 30 minutos | "Quem atinge a mínima é sempre qualificado" |
| 04/12/2026 | Questão fora da lista ou outra versão do caderno: a Bia pergunta se o lead tem a fundamentação. A fase lida na conversa vale como a do formulário | "1. Sim 2. Sim" |
| 04/12/2026 | Resposta tardia que dá qualificado move o lead sozinho para Qualificado, e o resultado conta como da Bia. Nada vai ao lead. Não move quando o resultado é "depende" ou sem caso, quando a etapa foi posta pela equipe ou quando o dado está em disputa | "Fazer o sistema mover o lead sozinho para Qualificado quando a resposta tardia der qualificado: OK" |
| 04/12/2026 | Fala sobre o que falta ("preciso de 2 pontos", "faltam 2 pontos") não é mais lida como a nota do lead | Sem fala registrada: correção de um erro que o dono viu numa conversa da PMERJ 2014 |
| 06/12/2026 | Aprovadas as regras do dono que o sistema não aplicava: PMERJ 2014 acima de 14 e mínima atingida qualificam na hora; dúvida que não muda o resultado fecha; o limite de falas conta só a conversa atual; reconhecer a PC PR quando o formulário vem "OUTROS". Aprovada também a correção dos textos fixos | "Aprovo as suas correções. Pode implementar." |
| 06/12/2026 | Textos do diagnóstico publicados: passagem "confere o seu caso"; cartão-resposta pela via judicial quando já saiu do site; quem zerou não ouve "não cabe recurso"; "Recebi tudo" só quando chegou algo; assinatura de quem saiu; fala depois da passagem sem conta | "Pode publicar os textos" |
| 06/12/2026 | Régua que chega ao Radar refaz sozinha o diagnóstico dos leads parados por falta dela. Qualifica sem falar se o lead já atinge a mínima; manda a lista de sempre se ninguém da equipe falou e a janela de 24 horas do WhatsApp está aberta; senão, só aviso interno | "Sim" / "Não faça revisão. Só publique." / "Agende a revisão para terça feira as 18h01" |
| 08/12/2026 | Revisão do refazer automático feita e corrigida: quem está na mínima sem questão errada contada vai à SDR; concurso ou cargo divergente fica de fora; vale a nota dita depois da passagem; a Bia não fala se o lead escreveu e ninguém leu; no máximo 25 leads por rodada | Cumpre o pedido de 06/12/2026: "Agende a revisão para terça feira as 18h01" |
| 11/12/2026 | Nota colada do resultado oficial da banca (exemplo: "15,00 ELIMINADO MENOS 20") passa a ser lida como a nota, só quando a mensagem inteira é a linha do resultado | "2. Sim" |
| 11/12/2026 | Nota que chega depois de o caso já estar com a equipe fica no cartão e a SDR decide. A Bia não retoma o diagnóstico sozinha | "Número 3. Pode deixar com a equipe." |
| 12/12/2026 | Excluir contato apaga só a memória do lead. Questões erradas, renda e diagnóstico antigos ficam na ficha do número | "Número 3 está ok também." |
| 16/12/2026 | A amostra de conferência (100 a 200 conversas) é feita pela sessão do Claude, não pela equipe | "Você pode fazer, pegar essa amostra de 100 a 200 conversas e conferir." |

Onde mora no sistema: PRs #1497, #1499, #1500, #1516, #1518, #1519, #1522, #1531 e #1582 do `silvapinto-comercial`; chave `bia_regua_chegou` para o refazer automático. No registro, a primeira correção da revisão de 08/12/2026 aparece como `k=0 na mínima vai ao SDR`.

**Régua e lista: decisões do Radar que entram na conta**

| Data | Decisão | Fala do dono |
|---|---|---|
| 06/12/2026 | Réguas pedidas ao Radar: PCERJ 2021/2022, PCES 2026, PPRS 2026, CNU, CBMERJ 2023 (condutor), TJRJ 2026 (técnico) e PMES 2026. Concursos antigos não entram | "Peça essa régua ao radar [...] os antigos eu não quero" |
| 06/12/2026 | Questão que está na nossa lista entra na régua mesmo sem fonte externa que a aponte | "Se está na nossa lista, a gente inclui na régua mesmo que não tenha fonte externa." |
| 08/12/2026 | CBMERJ 2025, curso de oficiais: lista de 9 questões, com as fracas, e mínima 40 em 80 questões de 1 ponto | "Inclua as fracas e crie o card com o atalho" |
| 10/12/2026 | PM MA 2026: as teses fracas entram na lista, que passa a ter 11 itens | "Isso está incluindo as de tese fraca? Se não inclua, temos o máximo de questões." |
| 10/12/2026 | Regra permanente, para todos os concursos: o pedido de toda questão é a anulação, nunca a troca de gabarito | "Se você for atualizar no radar, sempre vamos pedir anulação de questão, nunca troca de gabarito, isso vale para todos os concursos." |
| 15/12/2026 | PM SC 2026 (Soldado) entra com lista de 13 questões, com as fracas. Mínima 30 em 60 questões de 1 ponto, sem zerar área | "excelente oportunidade" / "Sim" (à lista) |
| 16/12/2026 | Revisão de todos os concursos, com as teses fracas incluídas | Sem fala registrada: o registro diz "pedido do dono" |

Onde mora no sistema: PRs #1514, #1530, #1562, #1625, #1626, #1627, #1644 e #1645; a regra da anulação em `app/services/so_anulacao.py`.

**Formulário**

| Data | Decisão | Fala do dono |
|---|---|---|
| 02/12/2026 | Não mascarar nome e e-mail no registro do formulário respondido | "Deixa como está" |
| 11/12/2026 | Retomar a mudança do formulário, para ele sair pré-preenchido com o que o lead já contou à Bia | "Número 4. Sim, pode retomar para deixar o formulário já preenchido, caso o lead tenha dado alguma informação para a Bia." |
| 11/12/2026 | Formulário novo: sai pré-preenchido; a lista de concursos vem do Radar sozinha; campo livre para concurso fora da lista; e-mail, renda e profissão opcionais (o cartão diz 6 perguntas); reenvio de verdade; alerta interno "Travou no formulário". A condução nova da Bia foi ligada: conversa antes do cartão, no máximo 2 lembretes, resposta pelo chat vale, quem ignorou não recebe de novo. Desfaz as ordens de 24/08 e 27/08 ("sem o formulário não avança") | "aprova os textos e as alterações" (dita em 10/12/2026) |
| 12/12/2026 | Formulário ignorado: quem ignorou o cartão e volta depois de 3 dias recebe a lista de questões pela conversa, em vez da frase que prometia um cartão que não chegava | "A gente não tinha combinado que o formulário, quando o lead ignora o formulário, a gente tomaria outra medida" |
| 15/12/2026 | A lista de questões vai antes do formulário. O formulário vem depois, pré-preenchido | "aprovo mandar a lista antes do formulário" |

Onde mora no sistema: PR #1583 e chave `bia_form_conversa` (gravada como "nao", volta ao comportamento de antes); PR #1586 e chave `bia_memoria_lista_sem_form`.

**O que a Bia fala: preço, assinatura e textos**

| Data | Decisão | Fala do dono |
|---|---|---|
| 04/12/2026 | A Bia nunca passa preço. A pergunta do investimento mínimo segue só para renda abaixo de R$ 2.000 (a faixa 2 também ouve R$ 1.500). A mudança que falava de preço cedo foi revertida | "A Bia não vai passar preço" |
| 04/12/2026 | No atendimento da Bia, muda-se só o que for pedido. Toda mudança de texto ao lead é informada ao dono | "não pedi para mudar a nossa metodologia de atendimento" |
| 15/12/2026 | A Bia assina sempre como "Bia" | "1" |
| 15/12/2026 | Não criar um modo em que a Bia vai até a proposta (preço) | "Não quero não." |
| 15/12/2026 | Quando o lead fala de preço antes do diagnóstico, a Bia diz que o especialista já foi acionado e fala em breve sobre valores, e pede com urgência a conferência das questões. Para "pago antes ou só se ganhar": honorários antecipados na maioria dos casos, em até 12x no cartão. Mantida a frase "a especialista fala com você agora" | "pode manter, a especialista fala com você agora... foi um erro da equipe" |
| 15/12/2026 | Aprovados os três textos novos (abaixo) | "Aprovo os três textos" |
| 16/12/2026 | As frases de venda da Bia ficam | "Essas afirmações sem base, eu não quero tirar, quero mantê-las. No resto, eu concordo com as suas correções." |

Os três textos aprovados em 15/12/2026:

1. **Junto da lista:** "Confere no seu caderno: quais dessas você errou? E qual foi a sua nota na objetiva? Se o seu caso for de outra etapa (TAF, heteroidentificação, exames ou investigação social), me conta qual que eu sigo por ela."
2. **Preço antes do diagnóstico:** "{nome}, o especialista que vai cuidar do seu caso já foi acionado e fala com você em breve sobre os valores. Para ele já chegar com a resposta certa, me ajuda com urgência: confere no seu caderno quais dessas questões você errou e qual foi a sua nota." Quando não há lista, o final muda para: "...me conta em que fase você foi eliminado e qual foi a sua nota."
3. **Pago antes ou só se ganhar:** "Os honorários do escritório, na maioria dos casos, são pagos no início, porque o trabalho começa na hora: conferência das questões, prazos e o recurso ou a ação. Para caber no seu orçamento, dá para parcelar em até 12x no cartão de crédito. O valor certo para o seu caso o especialista te passa junto com a estratégia."

Onde mora no sistema: PR #1478 (preço), PR #1613 e chave `bia_assina_como_bia` (assinatura).

**Madrugada e memória do lead**

| Data | Decisão | Fala do dono |
|---|---|---|
| 11/12/2026 | Madrugada: ficam o aviso fixo e a retomada às 8h. Enquanto a retomada está pendente, follow-up e lembretes não agem nem arquivam o lead. A retomada responde mesmo quem foi arquivado. Nenhum texto ao lead mudou | "Faça isso" |
| 11/12/2026 | Quando a retomada das 8h não manda nada, porque uma pessoa já assumiu, a equipe não é chamada | "1. Não" |
| 12/12/2026 | Memória do lead antigo: quando ele volta depois de 48 horas de silêncio, ou quando a equipe religa a Bia, ela relê a conversa inteira. Não pergunta de novo concurso, ano, fase, nota nem questões erradas, e não pede formulário a quem já preencheu | "pode implementar agora isso aí" |

Onde mora no sistema: PRs #1577 e #1586.

**Atendimento da equipe: inbox, urgências, ligações e agenda**

Dois termos: "inbox" é a tela de conversas do WhatsApp usada pela equipe, e "cartão de urgências" é o quadro que mostra os leads esperando alguém.

| Data | Decisão | Fala do dono |
|---|---|---|
| 04/12/2026 | Agendamento só com dia e hora, presencial e online. Sai o modelo "a combinar" | "Eu quero apenas mensagens já com o dia e hora aprovados" |
| 04/12/2026 | O balão do inbox mostra também a transcrição dos áudios da equipe | "Parece que ele não está enxergando a transcrição" |
| 06/12/2026 | O pipeline (o quadro de etapas dos leads) ganha filtro por concurso, como no chat | "Sim" |
| 06/12/2026 | O pedido de ligação ou de visita do lead vira alerta próprio no cartão de urgências. Só sai com reunião marcada no sistema ou com o "Liguei" com data. Promessa da equipe sem hora vence no fim do dia (antes eram 2 horas úteis) | "O pedido de ligação ou visita do lead vira um alerta próprio" |
| 08/12/2026 | Anotações na ficha do lead no pipeline, as mesmas do painel à direita do chat, editáveis dos dois lados | "Preciso colocar o campo de anotações no card do lead no CRM, sincronizando com as notas que já existem no sistema, no menu à direita do chat, podendo editar por ambos" |
| 11/12/2026 | Cartão de urgências: o lead só conta como "esperando a especialista" quando ele escreveu por último. Os alarmes falsos abertos foram fechados uma vez | "o card de urgências está vermelho, indicando que alguns leads não receberam atendimento do especialista, porém ao clicar nesse card dá para ver que o lead realmente recebeu sim" / "Limpe o card de urgencia para tirar esses alarmes falsos" |
| 11/12/2026 | O lead que só reage ou manda "ok, obrigado" depois da resposta do atendente deixa de contar como esperando | "Número 2. Sim, quero que isso deixe de contar." |
| 12/12/2026 | O lembrete de "qualificado parado" continua no cartão de urgências | "Número 1, o qualificado parado pode permanecer no cartão." |
| 12/12/2026 | O "ok" do lead continua contando como espera depois de "já te retorno" ou "vai te chamar", e nas etapas de dinheiro (proposta, negociação, reunião, assinatura, pagamento) | "Número 2 está ok." |
| 12/12/2026 | Medir as ligações: seção "Ligações" nos Relatórios, com total, atendidas, por atendente e por etapa, e vendas depois de ligação, de reunião ou só de WhatsApp | "Eu preciso metrificar como estão sendo feitas as ligações" / "Sim" |
| 12/12/2026 | O registro de ligação ganha "quando", "por onde" e duração, opcionais, e o lembrete "marque se ele atendeu" | "Quero sim" |
| 14/12/2026 | Sai o cartão "aceitou ir ao escritório: acione o Dr. Casil" | "Tire" |
| 15/12/2026 | Sem plantão no sábado: lead qualificado na sexta à noite ou no fim de semana é chamado na segunda de manhã | "Fica pra segunda" |

Onde mora no sistema: PRs #1501, #1510, #1523, #1534, #1580, #1581, #1584, #1587, #1592, #1593 e #1602.

**Follow-up e reativação**

Três termos: "Central de Follow-ups" é a tela em que a equipe retoma leads parados; "reativação" é o envio de mensagem a leads antigos que pararam de responder; "modo copiloto" é a Bia fazendo só o diagnóstico, com o resto da conversa a cargo da equipe (no "modo SDR" a própria Bia faz também o papel da especialista na conversa, sem passar preço).

| Data | Decisão | Fala do dono |
|---|---|---|
| 04/12/2026 | "Central de retomadas" passa a se chamar "Central de Follow-ups" | "Renomeio de central de retomadas para central de follow-ups" |
| 12/12/2026 | Recuperação comercial: os limites de negociação (desconto, piso, forma de pagamento) são decididos caso a caso, à mão. Lead com proposta apresentada já é juridicamente viável. Não usar tabela da OAB. Em 12/12/2026 quem decidia era o Bruno, então head comercial; desde 15/12/2026 é o dono | "Os limites quem vai decidir é o Bruno caso a caso, manualmente" / "se o lead recebeu proposta é porque passou pelo diagnóstico e o caso é viável" |
| 14/12/2026 | Reativação dos parados até 14/12/2026: o modelo da retomada vai para todos do Comercial, menos desqualificados e clientes. A resposta volta à Bia no modo SDR (mudado em 15/12/2026: vai para o modo copiloto) | "Todos tirando os que já foram marcados como desqualificado e os clientes" / "Bia retoma fazendo o sdr, qualificação e diagnóstico" |
| 14/12/2026 | Reativação sem nenhum limite de volume | "Não quero nenhuma limitação para reativação. Se eu quiser fazer 10 mil por dia, eu quero poder fazer 10 mil por dia." |
| 14/12/2026 | A recuperação de propostas entra na Central de Follow-ups, em partes: "aceitou e não pagou" no topo; objeção e data combinada definem o retorno; registro da condição concedida e de quem autorizou; bloco de recuperadas nos Indicadores. Ficam para depois a cadência do dia 0 ao dia 7, o grupo de comparação e o pagamento bruto e taxa | "Pode seguir do jeito que você sugeriu" |
| 15/12/2026 | Quem vem da reativação vai para o modo copiloto. O modo SDR só será implantado quando estiver "redondinho". Antes, levam-se para ele as melhorias do copiloto e corrigem-se os erros vistos | "quem veio da reativação tem que ir também para o modo copiloto" |
| 16/12/2026 | O lead vai para a Nutrição, e sai da Central, quando passa mais de 30 dias sem mensagem dele, mesmo que a equipe tenha mandado follow-ups. Quem está no meio da reativação (até 28/12/2026) espera o fim dos toques | "não apenas quando não houver mensagem, mas quando não houver mensagem dele" |
| 16/12/2026 | As carteiras de quem saiu foram divididas meio a meio pelo sistema: os 455 leads do Bruno (Isabella 228, Alan 227) e os 248 do Guilherme (Isabella 124, Alan 124). Os leads em aberto e frios entram aos poucos na Central, 8 por SDR por dia útil | "faça pelo código" / "Dividir os do Guilherme" |

Onde mora no sistema: PRs #1601, #1603, #1604, #1618, #1636 e #1638.

**Nutrição**

"Nutrição" é o envio de posts e avisos de prazo, pelo WhatsApp, aos leads de um concurso.

| Data | Decisão | Fala do dono |
|---|---|---|
| 03/12/2026 | O post em rascunho também aparece na Nutrição | "Tentei enviar para a nutrição uma postagem que estava nos rascunhos e ela não apareceu" |
| 03/12/2026 | Só ficam de fora do envio quem já é cliente (ou está no Jurídico) e quem pediu para não receber. Saem todos os outros limites | "Não quero todos esses limites. Só os que já são clientes e os que não querem receber" |
| 03/12/2026 | Sem limite de número de concursos por envio | "Tire essa limitação de número de concursos" |
| 03/12/2026 | O envio sai na hora do toque, com o post publicado ou não | "Eu quero que o sistema envie na hora que eu clicar, independentemente de ter sido publicado ou não" |
| 07/12/2026 | Filtrar por etapa do funil quem recebe o post | "Preciso ter a opção de filtrar os leads que recebem os disparos (qualificados, desqualificados, proposta apresentada, etc)" |
| 09/12/2026 | Varredura da página aprovada inteira: cinco defeitos corrigidos, filtro por etapa também no aviso de prazo, busca de post e layout novo. O ritmo de 15 envios por minuto fica | "Pode fazer todas as correções e eu aprovo todas as suas sugestões. Implemente agora." |
| 09/12/2026 | Contato do departamento Pessoal fica fora da Nutrição em definitivo | "Tinha os contatos que estão no departamento pessoal da nutrição em definitivo." (lida como "Tire"; o dono não corrigiu a leitura) |
| 09/12/2026 | Marca "Heteroidentificação" no lead e envio por assunto, com modelo de mensagem curto | "Pode fazer a 1 e a 2 [...] prefiro que o texto seja muito curto" / "Sim" |
| 09/12/2026 | Resultados com Hoje, Ontem e "Escolher as datas" | "Nos resultados eu quero uma opção para hoje, uma opção ontem e quero também uma opção para eu escolher o período." |
| 12/12/2026 | Resultados ganham "Contratos fechados depois da nutrição": cliente, data, concurso, ação, valor e a mensagem que veio antes | "eu preciso que lá na aba resultados a gente tenha os dados de quais leads fecharam conosco depois de ter feita a nutrição. Quais os contratos fechados, concurso, valor do contrato." |
| 12/12/2026 | Cada mensagem mostra o percentual de quem recebeu, leu, clicou e respondeu. O envio cancelado sai da lista | "quero que mostre os percentuais desses números [...] o disparo de nutrição cancelado saia dessa lista" |
| 13/12/2026 | O limite de 2 mensagens por lead por mês continua desligado | "Não" |
| 14/12/2026 | Rumo da nutrição permanente: lotes pequenos todo dia, no ritmo da equipe, com teto de 2 mensagens por lead por semana. Na data, quem aprovava ou pausava era o Bruno | Respostas "1. B" às perguntas da análise |
| 14/12/2026 | Sem grupo de comparação: todos os leads elegíveis recebem | "2. B" |
| 14/12/2026 | O placar de contratos conta todo contrato fechado depois da mensagem, inclusive de quem já negociava | "3. A" |
| 14/12/2026 | O teto de 2 mensagens por lead em 7 dias vale por padrão, mas o dono pode passar por cima numa caixa do envio. Lote de 300 por dia no sinal verde, envio das 9h às 16h em dia útil, e um semáforo pela fila de retomadas atrasadas de cada vendedor (até 5, de 6 a 10, mais de 10) | "eu tenho que estar livre para enviar mais se for preciso" / "Concordo com os 3. Pode começar." |
| 15/12/2026 | Liberar a Nutrição para o Bruno usar (ver, enviar, agendar, cancelar). Não precisou de mudança no sistema. No mesmo dia ele saiu da equipe | "Libere pro Bruno usar a ferramenta" |
| 15/12/2026 | Posts agendados aparecem na lista de envio da Nutrição, como os publicados | "Os posts agendados também tem que ir lá para a opção de enviar, da nutrição." |

Uma regra permanente de 14/12/2026 vale para a Nutrição e para redes, criativos e copy: "Nunca fale de recurso administrativo." O foco é a via judicial e a análise do caso.

Onde mora no sistema: PRs #1452, #1454, #1455, #1457, #1525, #1537, #1538, #1539, #1588, #1607 e #1624; chave `SENTINELA_NUTRICAO_SO_O_MINIMO`.

**Checklist**

"Checklist" é a lista de etapas da conversa de venda que o sistema acompanha e cobra.

| Data | Decisão | Fala do dono |
|---|---|---|
| 15/12/2026 | O checklist segue o guia "Conectar sem travar a venda": o histórico vira opcional (ficam 5 etapas); dor e desejo aceitam a dor sobre o caso e a empatia afirmada; há atalho para o lead decidido; novos exemplos, com uma pergunta só; a supervisão olha "respondeu primeiro" e "preço no 2º pedido". O aviso "Antes do preço" foi removido | "aprovo todos" |

Onde mora no sistema: PRs #1620 e #1621, e o PR do checklist.

**Equipe, gerente virtual e plano do dia**

"Sentinela" é o sistema comercial do escritório. "Plano do dia" é a lista que cada vendedor recebe às 8h com o que atender primeiro. "Escalada" é o aviso que sobe para o gestor quando um lead fica sem atendimento.

| Data | Decisão | Fala do dono |
|---|---|---|
| 15/12/2026 | O Bruno saiu da equipe. Não há gerente comercial humano: a equipe é Casil, Isabella e Alan. O dono quer o Sentinela como gerente comercial virtual | "Bruno saiu da equipe, então pretendo fazer do sentinela nosso gerente" |
| 15/12/2026 | As decisões humanas que eram do Bruno (desconto, honorário mínimo, condição especial) passam ao dono | "quem toma as decisões humanas no lugar do bruno, como desconto etc, sou eu" |
| 15/12/2026 | No começo, o gerente virtual só informa o dono. Não cobra os vendedores sozinho | "no começo, me informe" |
| 15/12/2026 | O resumo diário do gerente sai dentro do sistema e por WhatsApp para o dono | "quero dentro do sistema e também por whatsapp" |
| 15/12/2026 | Fazer tudo o que foi sugerido: escaladas do Bruno passam ao dono; fila "Decisões do Casil", com aprovação de desconto em um toque; plano das 8h por vendedor, com até 10 negociações; fechamento das 18h no sistema e por WhatsApp; autonomia em degraus, começando em "informar"; botões "acertou" e "errou"; no máximo 10 alertas por vendedor por dia; campo "plano" na venda | "quero que você faça tudo o que sugeriu para aumentar a nota" |
| 15/12/2026 | A página Indicadores vira "Gerência": em cima, o dinheiro do dia, as Decisões do Casil, o plano do dia por vendedor, os alertas e a prévia do fechamento | "Aprovo" |
| 15/12/2026 | A página Gerência usa gráficos e o mesmo seletor de período dos Relatórios | "quero gráficos, quero itens visuais..." / "selecionar por período, como ... na página de relatório" |
| 16/12/2026 | O dono assume como head comercial. No sistema, as escaladas, o prazo vencido da passagem e as decisões já caem nele | "eu assumo como head comercial" |
| 16/12/2026 | O lead que ficou sem resposta de uma pessoa, ou esperando a especialista prometida, entra no topo do plano do dia seguinte | "Esses leads que estão sem resposta vão para a fila do dia amanhã. Caso não forem, me diga por que não vão e coloque-os lá." |

Onde mora no sistema: chave `gerente_escaladas_ao_dono`, ligada desde 15/12/2026; a regra do plano do dia entrou pelo PR #1646, de 16/12/2026.

**Regras de trabalho**

| Data | Decisão | Fala do dono |
|---|---|---|
| 04/12/2026 | Quando duas decisões conflitam, vale sempre a mais recente | "Mas prevalecendo o que decidimos por ultimo, sempre" |
| 04/12/2026 | Toda sessão do Claude lê as pendências e as decisões do mês ao começar, e registra o que o dono decidir | "Ordene que todas as sessões utilizem o segundo cérebro" |
| 14/12/2026 | Tutoriais em imagem (3 cartões curtos) passam a ser o formato para ensinar a equipe a usar o sistema | "A partir de hoje eu vou sempre estar te pedindo para gerar esse tipo de imagem" |
| 15/12/2026 | Publicar mudanças só fora do expediente (antes das 8h ou depois das 18h), salvo urgência, porque cada publicação reinicia o sistema por 1 a 2 minutos | Sem fala própria: aprovado junto com "faça tudo o que sugeriu" |

### 4.3 As soluções propostas para cada grupo de erro

Os estados deste item vêm do registro de decisões. Onde o estado só aparece na conversa de 16/12/2026 com o dono, isso está dito na linha.

**Grupo 1: erros de conversa (reavaliação de 16/12/2026)**

A reavaliação leu 64 conversas e contou 266 apontamentos de erro, cerca de 4 por conversa. Ela terminou com três correções recomendadas, em ordem de impacto.

| Correção proposta | O que previa | Resposta do dono |
|---|---|---|
| 1. Cortar as afirmações sem base | Tirar ou condicionar frases como "centenas de posições", "existe caminho concreto para buscar a sua vaga", "pesa a seu favor" e "cada dia de espera enfraquece o pedido". Proibir "tem chance", "dá para entrar normalmente" e citação de lei ou de TAC fora da base aprovada. Trocar "a especialista fala com você agora / em instantes" por um aviso sem prazo | **Recusado.** "Essas afirmações sem base, eu não quero tirar, quero mantê-las." |
| 2. Travar os envios automáticos pelo contexto | O lembrete "só preciso da sua nota" só sai se a nota foi pedida e o caso é de prova objetiva. Nenhum formulário ou lembrete depois que a Bia encerrou o caso ou viu que a pessoa não é lead. Formulário nunca colado em uma pergunta que ainda espera resposta | **Aprovado.** "No resto, eu concordo com as suas correções." |
| 3. Consultar o que o lead já disse antes de cada resposta, e fechar a regra da lista | Com concurso, ano, cargo, nota, questões e fase já ditos, a Bia não pergunta de novo. Com o concurso identificado, a lista vai na hora, na edição e no caderno certos. No mesmo ajuste, bloquear o vazamento de raciocínio interno | **Aprovado.** A mesma fala |

Como cada tipo de erro fica coberto:

| Erro apontado em 16/12/2026 | Vezes | Solução | Estado |
|---|---|---|---|
| Fato inventado | 51 (em 31 conversas) | Correção 1 | Recusado: as frases ficam |
| Pressão de urgência sem base ("cada dia de espera enfraquece o pedido", …9636) | Dentro de "outro" | Correção 1 | Recusado: as frases ficam |
| Reperguntou o que o lead já disse | 32 (em 18 conversas) | Correção 3 | Aprovado |
| Follow-up fora de contexto | 21 | Correção 2 | Aprovado |
| Repetiu mensagem | 15 (em 13 conversas) | Correções aprovadas: a resposta dada ao dono em 16/12/2026 põe "mensagem repetida" entre os erros que elas atacam | Aprovado |
| Segurou a lista | 11 | Correção 3 | Aprovado |
| Falou com quem não é lead | 7 | Correção 2 | Aprovado |
| Concurso errado (lista de outra edição) | 6 | Correção 3 | Aprovado |
| Formulário disparado logo depois de uma pergunta ou de um "não" (…8676) | Dentro de "outro" | Correção 2 | Aprovado |
| Raciocínio interno vazado para o lead (…7709, …5095, …5560) | 3 conversas | Correção 3 | Aprovado |
| Conta errada dita ao lead | 5 | Em parte, pelo ajuste do diagnóstico: o caso …8902 é da PM MA, em que o valor do ponto estava errado (regra 3 do critério) | Decidido pelo critério no que toca ao valor do ponto; sem proposta específica para o resto |
| Várias perguntas de uma vez | 26 | Nenhuma das três correções trata disso | Sem proposta específica em 16/12/2026 |
| Não respondeu primeiro à pergunta do lead | 17 | Nenhuma das três correções trata disso | Sem proposta específica em 16/12/2026 |
| Preço indevido | 3 | Nenhuma das três correções trata disso | Sem proposta específica em 16/12/2026 |

Sobre os três últimos: "várias perguntas" foi de cerca de 38 em 14/12/2026 para 26, o que a reavaliação chama de provável melhora, e "não respondeu primeiro" ficou igual (de cerca de 20 para 17). A proposta para eles é o método do item 4.4: medir de novo e corrigir o erro mais frequente de cada rodada.

Duas observações sobre a recusa da correção 1:

- **A frase da especialista depende da equipe.** A reavaliação registrou promessas de especialista "agora" ou "em instantes" que não se cumpriram (…5642 às 12h05 e …8152 às 10h33). Com a frase mantida, a solução passa a ser a equipe cumprir o prazo (item 4.4) e o plano do dia trazer no topo quem ficou sem resposta.
- **O registro não separa frase fixa de afirmação improvisada.** A decisão fala das frases de venda "e afins". Parte dos 51 apontamentos não era frase fixa: era a Bia afirmando chance sem a conta feita, como "Tem chance sim" sem saber a nota (…1560, caso que o Alan depois classificou como inviável) e título fora do prazo que "entra, sem problema" (…4591). Não há decisão registrada só para esses casos (item 4.5).

**Grupo 2: erros do diagnóstico (conferência de 180 casos)**

A conferência julgou 180 diagnósticos contra o critério do dono. Quando a Bia decidiu sozinha (95 casos), acertou 87 e errou 8, ou 92%. Quando não decidiu (85 casos), em 56 dava para decidir com o que já estava na conversa. O relatório listou dez mudanças, por impacto. A contagem de cada uma soma os casos que dava para fechar e os erros.

| Nº | Mudança proposta | Casos | Estado |
|---|---|---|---|
| 1 | A Bia fazer a conta mesmo quando a equipe já está na conversa, ou quando o lead voltou por mensagem automática | 15 | **Sem resposta registrada.** O relatório chama de "decisão de processo": hoje, quem chega primeiro é a pessoa. Na conversa de 16/12/2026, o item entrou no ajuste do diagnóstico com a conta entregue só à pessoa da equipe. O dono mandou retomar os dois trabalhos que tinham parado, as correções da conversa e o ajuste do diagnóstico ("Pode retomar os dois"), sem falar deste item em separado |
| 2 | Achar o concurso, o ano e o cargo pela conversa, e não pelo "OUTRO" do formulário ou pela etiqueta do anúncio. Inclui casar o cargo escrito pelo lead ("APJ", "Técnico") com a régua e tratar um concurso de cada vez | 13 (3 erros) | **Sem resposta específica registrada.** Segue a linha de decisões anteriores: 02/12/2026 ("Troca sozinha, confere se o lead vai reagir") e 06/12/2026 (reconhecer a PC PR com "OUTROS"). Em mais 9 casos a mudança não fecharia a conta na hora, mas mandaria a lista certa. Entrou no ajuste do diagnóstico apresentado em 16/12/2026 |
| 3 | Cadastrar a mínima e o valor do ponto dos concursos que já têm lista: Polícia Penal RJ, CBM MA, Polícia Penal RS e DEGASE | 7 | **Decidido pelo critério** (regras 1 e 3). É trabalho de cadastro no Radar |
| 4 | Dar o resultado quando a nota já decide, sem esperar as questões erradas. Aceitar "não lembro" como resposta. As erradas continuam sendo colhidas depois | 7 | **Decidido pelo critério** (regra 5): qualifica pela nota e pede as questões erradas sempre |
| 5 | Leitura da nota: a nota dita na conversa vale mais que o "não sei" do formulário; número solto não vira nota; refazer a conta quando a nota chega depois | 6 (1 erro) | **Sem resposta registrada.** Decisões de 04/12/2026 e 11/12/2026 já trataram de leituras de nota parecidas. A parte de refazer a conta quando a nota chega depois encosta na decisão de 11/12/2026: com o caso já na equipe, a nota fica no cartão e a SDR decide |
| 6 | Usar o valor do ponto daquele concurso, e não decidir com a pergunta "acertos ou pontos" sem resposta | 5 (1 erro), mais 3 contas da PM MA | **Decidido pelo critério** (regra 3) |
| 7 | Tirar "reserva" e a linha das vagas, e somar a tese fraca | 3 (2 erros), mais 5 rótulos | **Decidido pelo critério** (regras 2 e 4) |
| 8 | O limite de falas e a segunda opinião não segurarem uma conta já fechada | 3 | **Sem resposta registrada** |
| 9 | Fechar pela conversa sem depender do formulário (…5483 e …4344) | 2 | **Sem resposta registrada** |
| 10 | Reconhecer a etapa fora da objetiva pela fala e passar a uma pessoa sem cobrar nota | 1 erro, mais 2 casos presos | **Decidido pelo critério** (regra 6) |

Fora dos dez itens, a conferência deixou 2 casos avulsos: …5743 (conversa anterior a dezembro) e …5707 (fora da área do escritório).

Sobre o item 1, vale lembrar uma decisão de 11/12/2026: a nota que chega depois de o caso já estar com a equipe fica no cartão e a SDR decide ("Pode deixar com a equipe"). A proposta de 16/12/2026 não desfaz isso: a conta é feita e entregue à pessoa, sem nada ir ao lead.

A conferência deixou claro os próprios limites, que o dono deve ter em mente ao ler os 92%:

- Foi julgada pela sessão do Claude, e não por um advogado.
- O rótulo "reserva" não foi contado de forma uniforme. Se todo "reserva" for erro, o acerto cai para 87% (83 de 95). Se nenhum for, sobe para 94% (89 de 95).
- Não se sabe como os 180 casos foram escolhidos. Por isso o número não pode ser estendido a todos os leads.
- A equipe também errou depois da Bia, e isso não foi contado (…8206, …3747 e …6007).

**Grupo 3: o que falta na régua de cada concurso (estudo de 16/12/2026)**

O estudo listou cinco coisas que precisariam existir para a conta ser exata em todo concurso anunciado.

| O que foi apontado | Estado |
|---|---|
| Régua obrigatória antes de anunciar, por cargo e por cota: mínima confirmada no edital, peso das questões, total da prova, unidade da nota e lista numerada por tipo de caderno | **Recusado na forma completa.** A régua nunca estará completa com o concurso em andamento, e a cota não segura o caso. Ficam os três dados do critério: mínima, valor do ponto e lista |
| Uma lista só como fonte. Hoje há três cópias (no cartão do concurso, na régua e no texto enviado ao lead), acertadas à mão. Só a diferença de tamanho é percebida pelo sistema | **Sem resposta registrada** |
| Validação jurídica registrada por questão, com data | **Sem resposta específica registrada.** O que o registro tem é a regra 4: a tese fraca soma igual à forte ("Isso é um problema do juiz"), ou seja, a força da tese não muda a conta. A conferência que o dono mandou fazer é a da amostra de conversas, pela sessão do Claude |
| Data de conferência de cada dado, com bloqueio da dispensa quando vencida | **Sem resposta registrada** |
| Modalidade de cota e tipo de caderno colhidos do lead | Cota: **decidido pelo critério** (não segura o caso). Tipo de caderno: **sem resposta registrada** |

O estudo também apontou a falta da data de homologação de cada concurso, usada na conta da prescrição. O registro da decisão põe a homologação entre as coisas que não seguram o caso.

**Grupo 4: o que o sistema não grava e impede medir o acerto**

O estudo mostrou que não existe registro que diga se a Bia acertou cada diagnóstico. A proposta foi passar a gravar cinco dados:

1. o resultado final dado por uma pessoa em cada diagnóstico (resultado, nota, questões erradas, quem decidiu e, se contrariou a Bia, o motivo);
2. a régua usada em cada decisão (concurso, mínima, valor do ponto e versão da lista);
3. de onde veio a nota (formulário, fala, áudio ou foto) e se era em acertos ou em pontos;
4. a lista de questões enviada ao lead;
5. o desfecho (contrato, parecer do advogado e resultado do processo).

Estado: **sem resposta específica registrada.** Na conversa de 16/12/2026, a gravação de cada decisão entrou na lista do ajuste do diagnóstico apresentada ao dono, que depois mandou retomar o trabalho.

A outra proposta desse grupo era a "amostra-ouro": 100 a 200 conversas conferidas por um especialista, para servir de gabarito. Estado: **aprovado com mudança.** O dono mandou a própria sessão do Claude fazer a conferência. O resultado é a conferência dos 180 casos.

**Grupo 5: leads que terminam o dia sem resposta**

A reavaliação marcou 12 leads esperando resposta no fim de 16/12/2026, na maioria por pendência da equipe e não da Bia, e mais 2 para conferir (…2626, com a lista prometida e nunca enviada, e …7498, chamado duas vezes sem confirmação de atendimento). Entre eles: …0289 (PMERJ 2014, disse que zerou História às 11h01 e ninguém respondeu), …5642 (PMERJ 2014, conta fechada de 16 para 22 com mínima 20, especialista prometida às 12h05) e …8152 (PMES 2026, qualificado com 52 pontos, sem ninguém assumir desde as 10h33).

Estado: **decidido pelo dono em 16/12/2026.** Esses leads entram no topo do plano do dia seguinte. O dono tinha perguntado se eles iriam sozinhos para a fila do dia. Não iriam, por dois motivos: a Central de Follow-ups só começa a contar 24 horas depois da última fala do lead, e só pega leads da etapa Qualificado em diante. A regra nova foi juntada ao sistema no mesmo dia: o plano das 8h traz esses leads com o selo "Ficou sem resposta", de quem espera há mais tempo para o mais recente.

Onde mora no sistema: PR #1646 do `silvapinto-comercial`, de 16/12/2026.

**O que o dono recusou em dezembro, em uma lista**

- Tirar as frases de venda da Bia (16/12/2026).
- Exigir régua completa, cota, vagas ou homologação para qualificar (16/12/2026).
- Criar um modo em que a Bia vai até a proposta e o preço (15/12/2026).
- Plantão no sábado (15/12/2026).
- Qualquer limite de volume na reativação (14/12/2026).
- Grupo de comparação na Nutrição: todos os leads elegíveis recebem (14/12/2026).
- Limite de 2 mensagens de nutrição por lead por mês (13/12/2026).
- Tabela da OAB como referência de honorários mínimos (12/12/2026).
- A Bia retomar sozinha o diagnóstico quando a nota chega com o caso já na equipe (11/12/2026).
- Chamar a equipe quando a retomada das 8h não manda nada (11/12/2026).
- A Bia passar preço (04/12/2026).
- Mascarar nome e e-mail no registro do formulário (02/12/2026).

### 4.4 A estimativa de nota e o que falta para chegar perto de 10

**De onde a nota parte**

| Dia | Conversas | Nota média | Observação |
|---|---|---|---|
| 14/12/2026 | Mais de 64 (o número exato não está no relatório) | 5,3 | Avaliação anterior |
| 16/12/2026 | 64 | 5,4 | Metade das conversas ficou com nota até 5,25. Só leads reais (56 conversas): média 5,6 |

São dois dias diferentes, com leads diferentes. A comparação serve como indicação, não como prova.

A distribuição das 64 conversas de 16/12/2026:

| Faixa | Conversas |
|---|---|
| 9 a 10 (exemplar) | 0 |
| 7 a 8 (bom) | 17 |
| 5 a 6,5 (cumpriu com falhas) | 24 |
| 3 a 4,5 (atrapalhou) | 20 |
| 0 a 2,5 (erro grave) | 3 |

Em 16/12/2026, 23 das 64 conversas ficaram abaixo de 5. O alvo descrito mais abaixo pede que nenhuma fique.

**A estimativa: de 5,4 para algo entre 6,5 e 7**

A estimativa dada ao dono em 16/12/2026 é que, com as correções aprovadas, a nota sai de 5,4 para algo entre 6,5 e 7.

**É uma estimativa, não uma medição.** O raciocínio por trás dela:

- Pela conta apresentada ao dono, as correções aprovadas atacam cerca de 40% dos erros apontados no dia: lembrete fora de contexto, pergunta repetida, mensagem repetida, lista segurada ou errada, quem não é lead tratado como lead, e raciocínio vazado.
- Conferindo pela tabela da reavaliação: follow-up fora de contexto (21), reperguntou (32), repetiu mensagem (15), segurou a lista (11), concurso errado (6) e falou com quem não é lead (7) somam 92 dos 266 apontamentos, ou 35%. O raciocínio vazado e o formulário colado em pergunta estão dentro da categoria "outro" e não entram nessa soma.
- As frases que o dono mandou manter saem dos critérios da avaliação, para a nota refletir as regras dele. Isso também muda a nota, porque "fato inventado" foi a categoria que mais cresceu (51 apontamentos).

A nota só será conhecida depois de medir de novo, com dois dias de atendimento já corrigido.

**O alvo realista**

Média 10 em todas as conversas não foi prometida. O alvo proposto ao dono em 16/12/2026 é **média acima de 8 e nenhuma conversa abaixo de 5**. Para isso são precisas seis coisas.

**1. As correções aprovadas em 16/12/2026.** Envios automáticos pelo contexto, não perguntar de novo, lista na hora e certa, e fim do raciocínio vazado (item 4.3, grupo 1).

**2. O diagnóstico pelo critério do dono.** A conta só com mínima, valor do ponto e lista; o fim do rótulo "reserva"; as questões erradas sempre pedidas; concurso e ano pelo que o lead disse (item 4.1 e item 4.3, grupo 2). Na conferência, em 56 dos 85 casos que a Bia não decidiu, dava para decidir com o que estava na conversa.

**3. Mínima e valor do ponto cadastrados em todo concurso anunciado.** Sem esses dois dados, o critério não roda.

- No estudo de 03 a 16/12/2026, a falta de régua ou de lista no Radar foi o motivo em 32 dos 197 leads que a Bia não fechou sozinha (16%). Essa classificação é uma estimativa feita sobre o texto dos registros.
- Na conferência, sete casos pararam por mínima ou ponto não cadastrado em concursos que já tinham lista. A Polícia Penal RJ não fechou nenhum dos seis casos dela, por falta desses dados na data.
- O dono reforçou em 16/12/2026: "Tem que conferir no edital sempre e enviar essas informações pra bia".

**4. A equipe cumprir o "fala com você agora".** A frase fica, por decisão do dono. Mas ela só vale se alguém da equipe escrever logo depois.

- Em 16/12/2026, 12 leads terminaram o dia esperando, na maioria por pendência da equipe.
- No estudo de 03 a 16/12/2026, o tempo entre o caso ir para "manual" e a primeira decisão de uma pessoa foi medido em 45 dos 93 casos. Em metade deles passou de 2,1 horas, e em um quarto deles passou de 18,6 horas. São tempos estimados.
- Pelo que foi dito ao dono em 16/12/2026, a promessa não cumprida derruba a nota da conversa e a venda. A regra do plano do dia (16/12/2026) ajuda no dia seguinte, mas não substitui a resposta no mesmo dia.

**5. Filtrar quem não é lead.** Vendedor, quem não fez prova e quem procura outro assunto não devem receber cobrança de nota nem formulário.

- Os 8 contatos de 16/12/2026 que não eram leads tiveram média 4,0. Só com leads reais, a média do dia sobe de 5,4 para 5,6.
- Os três piores atendimentos do dia foram desse tipo: …3683 (nota 1,5; só queria saber de inscrição, disse que não fez prova e avisou que ia bloquear), …7664 (nota 2; vendedor de semijoias tratado como candidato) e …5095 (nota 2,5; estrangeiro sem concurso prestado).

**6. Medir a cada dois ou três dias.** A mesma avaliação, com os mesmos critérios, e a correção do erro mais frequente de cada rodada. É assim que entram os erros que as três correções não tratam, como "várias perguntas de uma vez" e "não respondeu primeiro".

Quem faz cada parte:

| O que falta | Quem faz |
|---|---|
| Correções da conversa e ajuste do diagnóstico | Sistema (a sessão do Claude) |
| Cadastro de mínima e valor do ponto | Radar, conferindo no edital |
| Cumprir o "fala com você agora" | Equipe (Alan e Isabella), com o dono como head comercial |
| Filtrar quem não é lead | Sistema |
| Medição a cada dois ou três dias | Sistema (a sessão do Claude) |

### 4.5 O que continua aguardando resposta do dono

A lista abaixo junta o que está na lista de pendências do escritório, o que o registro de decisões marca como "para o dono decidir" e o que os relatórios deixaram sem resposta. A lista de pendências traz no cabeçalho "Atualizado em 09/12/2026", mas tem itens até 16/12/2026.

**Textos e regras da Bia**

- **Os três textos do lembrete de 4 horas "no contexto".** O sistema já segura o lembrete, sem mandar nada, quando o lead espera a equipe prometida ou não é candidato. A outra parte, o lembrete que lê a conversa e pede só a informação que falta, está desligada à espera da aprovação destes três textos:
  - "Oi, {nome}! Ficou faltando só a sua nota na objetiva para eu fazer a conta do seu caso. Qual foi?"
  - "Oi, {nome}! Conseguiu conferir no caderno quais daquelas questões você errou? Com isso eu já te digo se o seu caso tem chance."
  - "Oi, {nome}! Para eu te ajudar com as informações certas, me diz qual concurso você fez e em que fase está."

  Onde mora no sistema: chave `bia_followup_no_contexto`, desligada; textos em `FU_CONTEXTO`, em `app/routes/sentinela_ops.py`. A parte que já segura o lembrete é a chave `bia_followup_segura`, ligada.
- **O modelo do PDF do diagnóstico.** Pendente de aprovação desde 03/12/2026. A documentação interna também registra, para aprovar, o texto do PDF de quem não tem o cartão-resposta.
- **As mensagens pagas do follow-up nos dias 2, 5 e 8.** A documentação interna marca como decisão pendente do dono. Elas seguem desligadas.

  Onde mora no sistema: chave `cadencia_completa` (ou `SENTINELA_CADENCIA_COMPLETA`), que só liga com "sim".
- **Afirmação improvisada pela Bia.** O dono mandou manter as frases de venda. Não há decisão separada para o caso em que a Bia, fora dos textos fixos, afirma chance sem a conta feita ("Tem chance sim", …1560) ou garante um ponto de direito (título fora do prazo que "entra, sem problema", …4591). Falta dizer se isso também fica.
- **"O recurso ou a ação" no texto aprovado.** O terceiro texto aprovado em 15/12/2026 diz "conferência das questões, prazos e o recurso ou a ação". A regra permanente de 14/12/2026 manda nunca falar de recurso administrativo em redes, criativos, copy e Nutrição. Vale o dono confirmar se a palavra "recurso" fica no texto da Bia.
- **Textos novos que o ajuste do diagnóstico pedir.** Pela regra de 04/12/2026, toda mudança de texto ao lead é informada ao dono. Frase nova fica desligada até ele aprovar. No ajuste que estava em construção na noite de 16/12/2026, duas frases ficaram prontas e desligadas à espera dele: a mensagem do qualificado sem a menção ao "cadastro de reserva" e a pergunta "quais você marcou errado e quais deixou em branco?", para a prova de certo ou errado. O texto de cada uma está na parte do documento sobre o que está em andamento.

  Onde mora no sistema: chaves `bia_balao_sem_reserva` e `bia_pergunta_branco`, que só ligam com "sim".
- **Documentação interna atrasada em dois pontos.** Ela ainda marca como pendentes do dono a aprovação dos textos da lista antes do formulário e a Bia retomar sozinha com a nota que chega tarde. O registro de decisões dá os dois como respondidos: os textos foram aprovados em 15/12/2026, e a nota tardia fica com a equipe desde 11/12/2026. Vale o registro de decisões. Não é pendência do dono: falta só atualizar a documentação.

  Onde mora no sistema: `docs/areas/bia-conversa.md` (item da lista antes do formulário) e `docs/areas/bia-diagnostico.md` (chave `bia_nota_colada`).

**Diagnóstico**

- **A Bia fazer a conta com a equipe já na conversa.** O relatório trata como decisão de processo (15 casos). Não há fala do dono registrada só sobre isso.
- **Três mudanças da conferência sem resposta registrada:** a leitura da nota (6 casos), o limite de falas e a segunda opinião não segurarem conta já fechada (3 casos), e fechar pela conversa sem depender do formulário (2 casos).
- **Três pontos do estudo sem resposta registrada:** ter uma lista só como fonte, em vez de três cópias; ter data de conferência em cada dado da régua; e perguntar ao lead o tipo de caderno.
- **A gravação dos cinco dados que permitem medir o acerto.** Proposta feita em 16/12/2026, sem resposta específica registrada.
- **Questões de concursos que o registro de 16/12/2026 deixou "para o dono decidir":** PM SP 2026 (as fracas Q38, Q40, Q42 e Q43 mexem no código da Bia); PM ES (Q21 e Q44); PP RN (Q33 e Q95); numeração duvidosa no TJRJ e na PMERJ 2024 (T2 Q34); o fundamento da Q48 da GCM SP; e a anulação do SUSP em Manaus, que veio de fonte não oficial.
- **CBMERJ 2025, Soldado Busca e Salvamento.** O dono precisa mandar a lista de questões que o escritório já tem. O sistema não tem nenhuma questão desse concurso cadastrada. Pendente desde 06/12/2026.
- **Réguas não achadas (desde 06/12/2026).** O corte do TAF do CBMERJ 2023; os cadernos dos cargos de ofício e de música; a PRF 2021 e a PCERJ 2021, que não estão no catálogo dos concursos (o formulário não etiqueta o lead dessas edições); e a regra de eliminação do CNU para Auditor-Fiscal do Trabalho. Sem fonte oficial, ficam de fora.
- **PPRS Técnico (cargo 25).** A Q22 é tese média não verificada, e as "3 questões que faltam" não foram achadas em nenhuma lista. Pendente desde 06/12/2026.
- **A data do TAC da PMERJ 2014.** Falta confirmar se foi assinado em 11/09/2025 no MPRJ. Pendente desde 02/12/2026.
- **As 35 sugestões de "Ano do edital" no Radar.** Aguardam aplicação desde 02/12/2026. Oito estão sem link oficial.
- **A auditoria do Fable no diagnóstico, agendada para 17/12/2026 às 10h13.** Ela continua na agenda, embora o dono tenha encerrado o teste em 06/12/2026. Vale confirmar se a auditoria ainda deve rodar.

**Equipe e gestão**

- **Cobrar da equipe a fila de "diagnóstico manual" e as escaladas por 3 horas sem resposta.** Pendente desde 04/12/2026, dia em que a equipe qualificou 0 leads até as 12h30. O dono assumiu como head comercial em 16/12/2026.
- **O que ficou sem dono com a saída do Bruno.** A lista de pendências pede conferir se o dono cobre tudo o que estava com ele: a fila diária da recuperação comercial, aprovar ou pausar a Nutrição, os limites de negociação e os honorários mínimos.

  Onde mora no sistema: falta conferir `HEAD_COMERCIAL` / `head_comercial`.
- **Lead na etapa do closer sem closer ativo.** O registro de 16/12/2026 deixa em aberto: com o Guilherme inativo, o lead que chega à etapa do closer (quem fecha a venda) fica sem responsável, porque essa cadeia nunca entrega lead ao dono.
- **Ratificar duas escolhas do alerta de ligação e visita (desde 06/12/2026):** "quero agendar com o advogado" conta como "Pediu visita"; e o pedido fecha sozinho quando a equipe confirma Perdido ou Desqualificado.
- **O que ficou para depois na recuperação de propostas (14/12/2026):** a cadência do dia 0 ao dia 7, o grupo de comparação e o registro de pagamento bruto e taxa.
- **Publicar o post 297 e depois mandá-lo pela Nutrição** (PCERJ, PMERJ e DEGASE). Pendente desde 02/12/2026.

---

## 5. O que já foi corrigido (dezembro de 2026)

Esta seção lista tudo o que foi publicado no sistema entre 01/12/2026 e 16/12/2026 e que toca a Bia, o diagnóstico, o formulário, as listas de questões, os follow-ups e lembretes, a reativação, a nutrição, a passagem para a equipe, o cartão de urgências, a Central de Follow-ups, o checklist, o gerente virtual, o inbox e os avisos de reunião. A fonte é o histórico de publicações do sistema, que guarda o título e a descrição de cada mudança. Em parte das publicações o histórico guarda só o título; nesses casos o detalhe (a frase do dono, o número, o exemplo) veio da documentação do sistema ou da anotação deixada no código, que são os arquivos citados nas linhas "Onde mora no sistema". São 123 publicações, organizadas em dez temas, com uma lista no fim só para as de 16/12/2026.

Quatro avisos de leitura:

- **Cada linha das tabelas é uma publicação.** O número na última coluna é o do "PR", o pacote de mudança publicado no sistema. Ele serve para achar a mudança no histórico. Quando uma publicação mexeu em mais de um assunto, ela aparece em mais de um tema, cada vez com a parte que interessa ali.
- **A data é a do dia em que a mudança entrou no ar, no horário de Brasília.** O registro de cada publicação já é gravado no horário de Brasília, e é dele que saem as datas e as horas desta seção. Várias publicações de 16/12/2026 saíram de madrugada, logo depois da meia-noite. As anotações de trabalho que ficam dentro de cada publicação usam o relógio do servidor, que anda 3 horas à frente: por isso uma publicação da noite de 01/12/2026 pode citar uma decisão do dono com a data de 02/12/2026. Quando isso acontece, a linha avisa.
- **"Ligada por padrão" quer dizer o que o sistema faz quando ninguém gravou o contrário.** Quase toda regra nova tem uma chave de liga e desliga. O que está aqui é o padrão escrito na publicação. O valor gravado hoje na configuração de produção não foi consultado para este documento.
- **Esta seção fala só do que foi publicado.** As decisões do dono que ainda não viraram mudança no sistema estão na seção 4. Quando uma publicação diz que um texto espera aprovação, isso está marcado na linha.

Alguns termos, explicados uma vez:

- **Lead:** a pessoa que chamou o escritório no WhatsApp. Aqui os leads aparecem só pelos quatro últimos dígitos do telefone.
- **SDR:** a pessoa do Comercial que recebe o lead depois da Bia. Ao lead, a Bia a chama de "a especialista".
- **Head comercial:** o gerente comercial, que chefiava a equipe de vendas até sair, em 15/12/2026.
- **Inbox:** a tela em que a equipe vê e responde as conversas do WhatsApp.
- **CRM (ou funil):** o quadro em que cada lead aparece na etapa em que está (novo, qualificado, proposta, venda).
- **Meta:** a empresa dona do WhatsApp, que aprova os modelos de mensagem e cobra pelo envio deles.
- **Radar:** o cadastro de concursos do escritório.
- **Régua:** os dados do concurso que a conta do diagnóstico usa (nota mínima, total de questões, quanto vale cada questão, quantas questões têm fundamento para anulação).
- **Lista (ou atalho):** o texto com as questões passíveis de anulação de um concurso, que a Bia manda ao lead.
- **Diagnóstico manual:** a etapa para onde o caso vai quando a Bia não fecha a conta e uma pessoa precisa decidir.
- **Janela de 24 horas:** o WhatsApp só aceita texto livre para quem escreveu nas últimas 24 horas. Depois disso só sai "modelo".
- **Modelo:** mensagem pré-aprovada pela Meta, a única que pode sair com a janela fechada.
- **Chamado:** o aviso que o sistema abre para uma pessoa da equipe assumir uma conversa.
- **Cartão de urgências:** o quadro do inbox que mostra à equipe, em ordem, quem precisa de resposta agora.
- **Cadência:** a sequência de toques automáticos que a Bia manda a quem parou de responder.
- **Copiloto e modo SDR:** os dois modos de trabalho da Bia. No copiloto ela faz o diagnóstico e passa o lead a uma pessoa. No modo SDR ela também conduz a conversa de venda até a reunião.
- **Central de Follow-ups:** a tela em que cada vendedor vê os leads que precisa retomar, com o motivo e a mensagem sugerida. Até 04/12/2026 chamava-se "central de retomadas".
- **Checklist:** as etapas que a venda deve cumprir antes do preço (histórico, dor e desejo, autoridade e as demais). O sistema lê a conversa e marca as cumpridas.
- **Nutrição:** o envio de posts e avisos de prazo aos leads que não fecharam, para manter o contato.
- **Reativação:** o envio de um modelo a leads parados, para a conversa recomeçar.

Onde mora no sistema: o histórico é o `git log` do repositório `silvapinto-comercial`; as regras de cada tema estão documentadas em `docs/areas/bia-conversa.md`, `docs/areas/bia-diagnostico.md`, `docs/areas/bia-diagnostico-motor.md`, `docs/areas/comercial.md`, `docs/areas/comercial-whatsapp-e-vendas.md`, `docs/areas/nutricao.md` e `docs/areas/pipeline-relatorios.md`.

### 5.1 Bia: conversa

O que mudou no jeito de a Bia conversar: o que ela responde, o que deixa de perguntar, quando passa a uma pessoa e quando fica calada.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 04/12/2026 | Entrou um teste de 30 dias chamado "o preço depois do caso": a Bia deixava de fazer a pergunta do investimento mínimo, não dizia valor sozinha, e quem perguntava o preço ouvia só o plano Básico com a parcela e que a especialista explicaria o caso. | Era um teste de método. Foi revertido na mesma manhã (linha seguinte). | #1477 |
| 04/12/2026 | O preço voltou ao que era. A regra do teste passou a nascer desligada e só liga se o dono gravar "sim". | O dono não autorizou mudar a metodologia: "A Bia não vai passar preço. Ela só fala o investimento mínimo na pergunta após o lead responder o formulário". | #1478 |
| 06/12/2026 | A pergunta de preço repetida em vários balões da mesma leva de mensagens deixou de contar como "segunda vez". Só conta de novo a pergunta feita depois de uma fala nossa. | O lead …0660 mandou a primeira mensagem em três balões, dois falando de honorários. A regra contou "segunda vez", pausou a Bia antes de ela dizer qualquer coisa e o lead esperou 18 horas num sábado. O caso está na anotação do código; o histórico guarda só o título desta publicação. | #1513 |
| 12/12/2026 | A memória do lead antigo: quando o lead volta depois de dias, ou quando a equipe religa a Bia pelo botão, ela relê a conversa inteira, não pergunta de novo o que ele já disse e não pede o formulário a quem já preencheu. O lead que ignorou o cartão do formulário segue atendido pela conversa. | A Bia repetia perguntas e cobrava de novo o formulário de quem já tinha conversado com o escritório. | #1586 |
| 15/12/2026 | Toda mensagem automática da Bia sai assinada "Bia". | Sem a voz de um atendente, a frase fixa da agenda saía com o nome da última pessoa da equipe que tinha falado na conversa. | #1613 |
| 15/12/2026 | Duas travas novas conferem a resposta antes de ela sair. Primeira: se o lead fez uma pergunta direta e a resposta não a responde (abre com outra pergunta ou não toca no assunto), a resposta é reescrita. Segunda: a Bia não pede para o lead confirmar um dado que ele acabou de dizer. A revisão do mesmo dia reduziu os alarmes falsos: o cumprimento e o "ok" do começo são pulados, e "Precisa sim." já conta como resposta. | O caso do …6618: a Bia pediu para ele confirmar os 19 pontos que tinha acabado de dizer e não respondeu "preciso entrar com uma ação judicial?". | #1617 |
| 15/12/2026 | Quatro regras para a hora das perguntas de conexão (histórico, dor, desejo). Quem já decidiu ("quero", "pode seguir", "o que eu preciso fazer") não recebe mais essas perguntas. Com o preço pendente, nenhuma pergunta de conexão sai; o histórico é perguntado uma vez e nunca depois do preço; no máximo uma pergunta emocional por mensagem, e nunca colada no formulário. No segundo pedido de preço, a Bia não responde mais "antes disso, me conta" e a equipe é chamada sem a Bia se calar. O pedido de preço com o checklist em aberto deixa de ouvir "já te passo, antes…". A revisão do mesmo dia cuidou para "quero entrar na PM" ou "quero seguir carreira" não serem lidos como decisão de contratar. | Pedido do dono em 15/12/2026: aplicar as alterações sugeridas pela releitura de 303 momentos do checklist, feita em 14/12/2026. Os números dessa releitura estão no tema 5.8 (#1628). | #1620 |
| 15/12/2026 | A Bia não responde mais à mensagem automática de empresa instalada no número do lead (a saudação que o WhatsApp de uma empresa manda sozinho), e essa mensagem não abre pedido de visita. A leitura é feita balão a balão: se junto vier uma fala de verdade do dono do número ("Sim, tenho interesse", "58"), a Bia responde normalmente. | A saudação automática era tratada como fala do lead. Na primeira versão, a fala real que vinha junto ficava sem resposta para sempre; a revisão do mesmo dia consertou. | #1629 |
| 15/12/2026 | "Seja bem-vindo ao escritório" deixou de ser lido como pedido de visita presencial. | A saudação abria, por engano, um pedido de reunião presencial. | #1629 |
| 15/12/2026 | O pedido financeiro de cliente (reembolso, estorno, devolução do dinheiro, cancelar o contrato, "paguei e nada") vai direto a uma pessoa, sem frase da Bia. A dúvida em hipótese ("se eu perder tem reembolso?") continua com a Bia. A revisão passou a exigir um pedido de verdade, para não pegar o lead comum que só usa a palavra ("Vocês garantem meu dinheiro de volta?"). A marca vence em 7 dias e some quando a pessoa devolve a conversa à Bia. | A Bia respondia assunto financeiro de quem já é cliente. | #1629 |
| 15/12/2026 | A pergunta "em qual fase você foi eliminado" sai uma vez só e nunca na janela da noite. | O lead ouvia a mesma pergunta duas vezes. A causa foi confirmada no código: uma rotina apagava a marca de "já perguntei" e a volta seguinte perguntava de novo. | #1629 |
| 15/12/2026 | Blindagem do modo SDR. A Bia não manda honorário sozinha em nenhum modo. A resposta que só repete a anterior é reescrita e, se repetir de novo, sai a frase pronta com o chamado, sem a Bia se calar. Com o lead da proposta em diante (proposta, reunião, negociação, contrato, aguardando, venda, Follow-up, Cliente), o modo SDR não conduz nem oferece horário, e o botão "Bia SDR" avisa quem clicou. O lead decidido passa a ser reconhecido também por "estou pronto para dar entrada", "quero assinar" e "pode mandar o link/contrato/pix". | Preparar o modo SDR antes de usá-lo. A publicação registra que ele segue desligado para todos, valendo só pelo botão em cada conversa. | #1629 |
| 16/12/2026 | A despedida de quem é desqualificado sai sem o pedido de 5 estrelas. | A auditoria dos anúncios do Maranhão mostrou a Bia pedindo avaliação a quem acabava de ser dispensado. | #1631 |
| 16/12/2026 | O preço dito em áudio, o menu dos três planos e o honorário com valor em reais passam a mover o lead para a etapa "Proposta apresentada". | A proposta feita por áudio ou pelo menu não era reconhecida, e o lead ficava na etapa errada. | #1631 |
| 16/12/2026 | A Bia reconhece o concurso escrito de jeitos soltos: "PM - MA", "Pc ma", "Polícia Militar do Maranhão". | Quando a sigla exata não aparecia, o concurso não era identificado. | #1631 |
| 16/12/2026 | Sem etiqueta de concurso, vale o concurso do anúncio pelo qual o lead chegou, salvo se ele disser outro. Uma trava nova reescreve a resposta que troca o estado ou a corporação. | Na auditoria do Maranhão, o concurso do anúncio foi trocado: PM MA virou PM MT. | #1632 |
| 16/12/2026 | Quem pergunta o preço antes do diagnóstico recebe uma resposta pronta (com a lista, quando há), e o sistema chama quem cuida do lead e abre o cartão "pediu valor antes do diagnóstico". Vale uma vez; depois, entra a regra do preço pedido duas vezes. Perguntas como "quanto é a nota de corte?" ou "quanto custa a inscrição do TAF" não contam como preço. | O preço perguntado antes do diagnóstico não acionava ninguém. | #1632 |
| 16/12/2026 | A pergunta "tem que pagar algo adiantado?" ganhou resposta pronta, que sai na frente da resposta da Bia, numa mensagem só. | Na auditoria do Maranhão a pergunta ficou sem resposta. | #1632 |
| 16/12/2026 | Trava do fato inventado: antes de sair, a resposta é conferida contra promessa de resultado, lei, artigo, súmula ou processo sem base, TAC fora da PMERJ 2014 e número de corte, vagas, convocados ou datas sem fonte. Se pegar, a Bia reescreve uma vez; persistindo, a frase é cortada. A revisão do mesmo dia tirou os alarmes falsos ("com certeza, vou te explicar", "já foram anuladas", "garantido pela Constituição" passam) e protegeu a lista aprovada do concurso, que estava sendo acusada por citar um processo no rodapé. | Impedir que a Bia afirme ao lead um fato que não está na base do escritório. | #1634 |

**Estado atual.** Pelo padrão publicado, a Bia responde primeiro a pergunta do lead, não reconfirma o que ele já disse, não insiste em perguntas de conexão com quem já decidiu ou já pediu o preço, não fala honorário sozinha e passa a uma pessoa o pedido financeiro de cliente. O teste do "preço depois do caso" está desligado: a Bia só fala o investimento mínimo na pergunta que vem depois do formulário. O modo SDR segue desligado para todos e só vale pelo botão em cada conversa; em 15/12/2026 o dono disse que ele só será implantado "quando ele estiver redondinho". Todas as regras de 15 e 16/12/2026 nasceram ligadas, cada uma com a sua chave.

Onde mora no sistema: chaves `bia_sem_preco_cedo` (desligada), `bia_assina_como_bia`, `bia_responde_primeiro`, `bia_sem_reconfirmar`, `bia_decidido_avanca`, `bia_conexao_no_tempo`, `bia_preco_duas_vezes`, `bia_checklist_nao_segura_preco`, `bia_ignora_resposta_automatica`, `bia_presencial_sem_boas_vindas`, `bia_financeiro_para_gente`, `bia_pergunta_fase_uma_vez`, `bia_proposta_nunca_sozinha`, `bia_sdr_repeticao_sem_calar`, `bia_sdr_respeita_etapa`, `bia_decidido_mais_frases`, `bia_sdr_quem_confere_reescreve`, `bia_sem_estrelas_ao_desqualificado`, `bia_proposta_pelo_audio`, `bia_proposta_valor_de_honorario`, `bia_sigla_solta_na_conversa`, `bia_concurso_pelo_anuncio`, `bia_preco_aciona_especialista`, `bia_responde_pago_antes`, `bia_sem_fato_inventado`; regras em `app/services/fato_inventado.py` e `app/services/lista_primeiro.py`; testes em `tests/test_bia_sdr_fase_0_1.py`, `tests/test_pos_auditoria_ma.py` e `tests/test_bia_lista_primeiro.py`.

### 5.2 Bia: diagnóstico e leitura

O que mudou na conta, na leitura do que o lead escreve (nota, questões erradas, ano, fase) e nos desfechos do diagnóstico.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 01/12/2026 | O contrato deixou de ser barrado pelo resultado do diagnóstico. Quando a conta da Bia tinha dado o caso como dispensado, reserva recusada ou desqualificado, o sistema exigia uma justificativa escrita antes de gerar o contrato. Agora o contrato sai, e fica só um registro interno. | O dono: "Ta dando contrato não gerado. Altere isso agora, independente de testes". Esta publicação é das 13h18 de 01/12/2026 e está no histórico do sistema, mas fora do arquivo de histórico usado nesta seção, que começa na noite de 01/12/2026; o histórico guarda só o título, e o detalhe é da documentação. | #1395 |
| 01/12/2026 | Três consertos na conta que dava "inviável". "Não zerei nenhuma matéria" deixou de ser lido como "zerei"; a negação e a dúvida ("não lembro se zerei") não afirmam nada. A edição do concurso sem lista levantada não recebe mais "sem caso": vai a uma pessoa, sem marca de dispensa. Quando o ano dito na conversa é diferente do ano do formulário e isso muda o resultado, uma pessoa confere, e nunca sai "sem caso". Junto entrou a possibilidade de testar outro modelo de IA (o Fable 5.2) na fase do diagnóstico por 15 dias, e uma medição dele contra o modelo em uso (o Opus 5.5). | Dos leads de novembro que a conta deu como inviáveis, 7 em 32 foram levados adiante pela equipe e 2 chegaram a contrato. Três leads saíram "sem caso" por dizerem que não zeraram; em um deles a conta fechava em 23 para a mínima de 20. Um lead escreveu "prova da PMERJ 2014" e marcou 2024: saiu sem caso (32 para a mínima 60) e ficou parado desde 24/11/2026; pela régua de 2014 chegaria a 22, com mínima 20. | #1400 |
| 01/12/2026 | Com o modelo em teste ligado, antes de qualquer desfecho ele passou a ler os fatos do lead (ano, nota, erradas, matéria zerada, cota, fase) apontando o trecho da conversa que prova cada um. O sistema conferia que o trecho existia numa fala do próprio lead e só então fazia a conta. Leituras que não batiam iam ao Diagnóstico manual, com as duas leituras lado a lado na nota interna. Essa leitura parou de rodar em 06/12/2026, quando o teste acabou (#1516). | Decisão do dono em 01/12/2026: a IA entende o que o lead disse, e o código aplica a régua. | #1404 |
| 01/12/2026 | Todo "sem caso" passa por uma segunda opinião da IA, que lê a conversa inteira e só pode salvar: se discordar, falhar ou responder torto, o caso vai ao Diagnóstico manual, sem marca de dispensa. E os "apelidos de ano" passaram a vir do Radar: o ano do edital e o ano da prova levam à mesma edição em todo concurso cadastrado. | Duas decisões do dono, que a publicação registra com a data de 02/12/2026 (o relógio do servidor, 3 horas à frente; em Brasília era a noite de 01/12/2026). A tabela de anos era escrita à mão e tinha quatro concursos. | #1413 |
| 02/12/2026 | Ajuste na medição da segunda opinião: um dos dez casos de teste estava mal montado (a matéria zerada com a conta errada) e foi corrigido. Nada mudou para o lead. | Na rodada de 02/12/2026 os dois modelos acertaram 9 de 10 e "erraram" o mesmo caso; o defeito era do caso de teste. | #1414 |
| 02/12/2026 | Limpeza feita uma vez: a marca antiga de "dispensado" saiu da ficha dos leads que a equipe levou adiante (atendimento, proposta ou venda). O histórico da dispensa foi mantido. Nada foi enviado ao lead. | Um contrato de 01/12/2026 ainda tinha na ficha a marca de uma dispensa de 02/09/2026, porque a equipe tinha tirado o lead de "Desqualificado · Sem caso" à mão. | #1422 |
| 02/12/2026 | Quatro fases ganharam perguntas próprias, num balão só e sem veredito: exame médico, toxicológico, heteroidentificação e prova discursiva. A resposta do lead (ou 30 minutos de silêncio) passa o caso à SDR com as respostas e a pista de tese. Quando o lead diz que já teve ação, a nota e o aviso levam "confira antes". | Essas quatro fases caíam no caminho genérico, sem as perguntas certas. TAF, psicotécnico e investigação social já tinham as suas desde 16/11/2026. | #1424 |
| 02/12/2026 | Troca de edição confirmada com o lead. Quando a conversa aponta outra edição do concurso, a Bia pergunta uma vez ("Pelo que você me escreveu, a sua prova foi a da PMERJ 2014, e não a de 2024. É isso mesmo?"). Se ele confirma, a edição troca e o diagnóstico recomeça com a lista certa. Se nega, vale a do formulário. Na dúvida ou em 30 minutos de silêncio, vai à SDR. | Antes, a divergência de ano ia direto à SDR. Decisão do dono em 02/12/2026: "Troca sozinha, confere se o lead vai reagir." | #1424 |
| 04/12/2026 | O lead que deu a nota, não sabe quais questões da lista errou e só com a lista inteira chega à mínima passou a ir à SDR na hora, com a conta pronta e a pergunta a fazer. A regra foi refinada no mesmo dia (#1485). | Esse lead recebia o caminho do cartão-resposta e ficava esperando. O dono: "Em vez da nomenclatura viável com condição, mantenha para o SDR qualificar." | #1477 |
| 04/12/2026 | "Diagnóstico pronto": no topo do painel do lead aparece um bloco só de leitura com o concurso e o cargo, a nota, a mínima, as questões, a conta, o veredito, o que a Bia já perguntou e o lead já respondeu, e o próximo passo. | Quem assumia o lead refazia o diagnóstico e repetia perguntas: 54 de 64 com pergunta repetida, 25 de 53 refeitos, 24 de 58 sem veredito claro. | #1477 |
| 04/12/2026 | Na PMERJ 2014, a nota acima de 14 pontos e abaixo da mínima de 20 passou a qualificar. | Decisão do dono em 04/12/2026: "Na pmerj 2014, se ele tirou mais de 14 pontos é qualificado." | #1481 |
| 04/12/2026 | Correção da regra anterior, 21 minutos depois: na PMERJ 2014, acima de 14 só qualifica quem não sabe quais errou. Quem já disse quais errou e não alcança a mínima, ou disse que não errou nenhuma da lista, é sem caso. | A primeira versão qualificava também quem tinha dito quais errou e não chegava a 20 (15 + 2 = 17). O dono: "Quem já deixou claro que não atinge a pontuação mínima mesmo com as nossas questões é um lead desqualificado, sem caso." | #1482 |
| 04/12/2026 | O resumo que a SDR lê e a instrução interna da Bia deixaram de dizer "qualificado, vender já" para quem foi qualificado sem saber quais errou e depois disse quais, sem chegar à mínima. Agora dizem "sem caso". | O resumo dizia "conta 17 (mínima 20): vai para a SDR vender já", contra o aviso do próprio sistema. | #1483 |
| 04/12/2026 | Sem saber quais errou, com régua cadastrada: a Bia orienta o lead a achar o cartão-resposta na área do candidato, no site da banca, e espera. O diagnóstico só fecha quando ele diz quais errou ou quando diz que a banca já tirou o cartão do site (nesse caso ele é qualificado "a conferir" e recebe a mensagem do cartão pela via judicial). O segundo "não sei" e o silêncio vão à SDR, como antes. A leitura da fala foi apertada: "a banca retirou a questão 12" e "não tenho cartão de crédito" não contam como cartão-resposta. | Regra do dono: "a gente só fecha o diagnóstico e passa para o SDR depois que ele diz quais questões errou, ou depois que ele diz que o cartão já foi retirado do site." A regra mudou dentro da própria publicação: a primeira versão qualificava na hora quem não sabia quais errou, sem esperar o cartão; a última, descrita aqui, voltou a esperar. Vale a última. | #1485 |
| 04/12/2026 | Concurso sem régua cadastrada vai à SDR na hora, pelo Diagnóstico manual, e o lead recebe o pedido de já salvar o cartão-resposta. Vale também para a conta feita pela mínima presumida de 50%. | O dono: "Concurso sem régua cadastrada, pode mandar para SDR. Mas a gente pede pro lead já salvar o cartão resposta, tendo em vista que a banca costuma retirá-lo do portal em 15 dias." | #1485 |
| 04/12/2026 | Na prova objetiva, quem diz com todas as letras que não errou nenhuma questão da lista é sem caso, mesmo citando um número de fora da lista ("não errei nenhuma, só a 3"). A Bia pergunta "é isso mesmo?" e, no "sim", dispensa. | Antes, o número de fora da lista jogava o caso para a SDR. O dono: "se o lead marcou que o caso dele é prova objetiva e ele não errou nenhuma das nossas questões, aí ele é sem caso." | #1486 |
| 04/12/2026 | Questão de fora da lista: quando ela decide se o lead alcança a mínima, a Bia pergunta uma vez se ele tem a fundamentação. Com o "sim", avisa que o escritório pode fazer um relatório técnico e soma a questão na conta. Com o "não", tira. Resposta ambígua ou silêncio: SDR em 30 minutos. "Não sei" e "não lembro" são tratados como dúvida, não como "não". | Antes, qualquer número de fora da lista mandava o caso a uma pessoa. O dono: "Quem atinge a mínima é sempre qualificado." | #1492 |
| 04/12/2026 | Com a fase em branco no formulário, a fase que a Bia lê na conversa passa a valer para as regras da prova objetiva. | O dono: "A Bia tem que identificar em qual fase ele foi eliminado pela conversa. Se ele ainda não tiver falado, tem que perguntar." | #1492 |
| 04/12/2026 | Com a versão do caderno de prova conhecida, o número que não está na lista da versão do lead é tratado como "de fora da lista", mesmo que esteja na lista de outra versão. E a fase lida na conversa ganha as perguntas próprias daquela fase, como se tivesse sido marcada no formulário. | Duas decisões do dono em 04/12/2026 ("Sim" às duas perguntas). Antes, a fase só lida na conversa ia à SDR sem as perguntas. | #1497 |
| 04/12/2026 | A resposta tardia que dá "qualificado" move o lead sozinho para a etapa Qualificado, quando ele ainda está no diagnóstico aberto e a etapa tinha sido posta pela Bia. Nada vai ao lead. | O dono, em 04/12/2026: "Fazer o sistema mover o lead sozinho para Qualificado quando a resposta tardia der 'qualificado'. OK". Um lead da PMERJ 2014 com "errou 3 da lista · qualificado" tinha ficado no Diagnóstico manual. | #1499 |
| 04/12/2026 | "Preciso de 2 pontos" passou a ser lido como o que falta, e não como a nota do lead. | A frase era lida como se a nota dele fosse 2. O exemplo registrado é de um lead da PMERJ 2014. | #1500 |
| 06/12/2026 | O diagnóstico fechado pela leitura da conversa ou pelo atendente não é mais desfeito pelo funil automático. | O …0767 (PMERJ 2014) foi fechado como qualificado às 16h45 e, às 18h06, o funil regravou "falta quais questões da lista ele errou": o cartão do Diagnóstico voltou a dizer que não dava para enviar. | #1513 |
| 06/12/2026 | Fim do teste do Fable 5.2: a fase do diagnóstico voltou ao Opus 5.5. Na conversa fora do diagnóstico, a Bia passou do Sonnet 5 ao Sonnet 5.5. | Decisão do dono em 06/12/2026: "Pode voltar para o Opus. Volte a BIA para o Opus 5.5." e "Use o Sonnet 5.5". | #1516 |
| 06/12/2026 | Sete regras do dono que o sistema ainda não aplicava. (1) Na PMERJ 2014, a nota acima de 14 e abaixo da mínima fecha já no formulário, sem esperar as erradas. (2) A nota que já atinge a mínima do edital fecha na hora. (3) A dúvida que não muda o resultado não segura o caso: a conta é feita com cada valor possível ("15 ou 17") e, se todas dão o mesmo resultado, a Bia fecha. (4) As leituras comparam a nota em pontos, pelo valor do ponto no Radar ("19 acertos" = 19). (5) O limite de seis falas da Bia no diagnóstico conta só a conversa atual, e não as falas de meses atrás. (6) Com "OUTROS" ou em branco no formulário, o concurso é achado pelo cargo e pelas falas do lead. (7) O "não sei a nota" com um número improvável no chat segue como quem não sabe, com a orientação de sempre. | O estudo de 06/12/2026 leu 100 diagnósticos manuais e achou 31 que a Bia fecharia sozinha; a equipe decidiu igual, só que com espera de até 25 horas. Quem voltou em novembro ia ao manual pelas falas de agosto. Nove leads da PC PR 2026 foram ao manual como "OUTROS 2026" com o concurso já cadastrado. | #1518 |
| 06/12/2026 | Textos fixos do diagnóstico corrigidos e aprovados pelo dono. A frase de passagem não promete mais "a estratégia e os próximos passos": a especialista "confere o seu caso com você". Onde a banca já tirou o cartão do site (PMERJ 2014), o "não sei a nota" não manda mais "procure no site da banca". Sobre zerar matéria, a Bia não diz que não cabe recurso nem promete tirar o zero. "Recebi tudo, obrigada!" só sai quando algo de fato chegou. A voz de um atendente com a conta desligada não assina mais. Depois da passagem, a Bia acolhe e não fala de conta, nota mínima ou viabilidade. | O mesmo estudo dos 100 diagnósticos manuais. Cada texto tem os leads que o motivaram, entre eles …7570, …7728, …7650 e …5933. | #1519 |
| 06/12/2026 | Quando o Radar ganha a régua ou a lista que faltava, o sistema refaz sozinho o diagnóstico dos leads que tinham ido ao manual por causa dela (passagem dos últimos 14 dias, até 5 leads a cada 10 minutos). Se a nota atinge a mínima, o lead vira Qualificado. Se falta saber quais errou e a janela de 24 horas está aberta, a Bia manda a lista. No resto, a SDR recebe a conta pronta. | O lead ficava parado no Diagnóstico manual mesmo depois de a equipe cadastrar o que faltava. | #1522 |
| 08/12/2026 | Correções da revisão da regra anterior. O título da publicação lista os pontos: nenhuma errada com a nota na mínima, concurso divergente, nota dita depois, o caso em que a Bia manda a lista com uma fala ainda não lida, os motivos, o cargo e o custo. | Achados da revisão da "régua que chega". O histórico guarda só o título desta publicação, sem a descrição. | #1531 |
| 10/12/2026 | No concurso prescrito, o "não" do lead à pergunta sobre seguir com o caso é gravado pelo sistema como "Desqualificado · Não quis seguir (prescrito)", sem passar pela SDR e sem a fila "Para revisar". O "sim", o "ok" e o silêncio não mudaram. Quem volta a escrever chama a equipe uma vez. | Decisão do dono em 10/12/2026: "Se ele tiver [interesse], passe para a equipe. Se não tiver, marque como desqualificado." | #1566 |
| 11/12/2026 | A linha do resultado oficial colada pelo lead (inscrição, nome, "15,00 ELIMINADO MENOS 20") é lida como a nota. O aviso à equipe deixa de dizer "falta a nota" com a nota no cartão. | O sistema seguia em "falta a nota", porque só lia o número sozinho ou com gatilho ("tirei", "nota"). | #1582 |
| 14/12/2026 | Na prova discursiva, o "não foi corrigida" só leva para a conta da objetiva quando a edição tem régua. Sem régua, a resposta segue as perguntas da discursiva e vai à SDR. | O …4676 (CFAP 1997) disse "não foi corrigida" e recebeu o "procure a nota no site da banca". | #1599 |
| 15/12/2026 | Quando o lead fala de nota, pontos, questões, anulação, ação, fase ou chance antes do formulário, a resposta passa a ser escrita por um modelo de IA mais forte (o Sonnet), e não pelo mais simples (o Haiku). | No caso do …6618, o modelo simples errou num assunto de diagnóstico. | #1617 |
| 16/12/2026 | A conta pela regra da banca. A Bia recebe o número pronto: na prova de certo ou errado do Cebraspe, mais 2 por questão que ele errou, mais 1 pela que deixou em branco e 0 pela que acertou; na de múltipla escolha, o peso da questão que está na régua. "Errei a 62 e deixei a 99 em branco" dá mais 3. Sem régua (CBM MA), a Bia é avisada de que não faz conta. | Na auditoria do Maranhão, a conta das anuladas saiu "mais 1" numa conversa e "mais 2" em outra. | #1632 |

**Estado atual.** A conta e o veredito são feitos pelo código, com a régua do Radar. A fase do diagnóstico usa o Opus 5.5 desde 06/12/2026; o teste do outro modelo acabou e a leitura dos fatos com trecho, que dependia dele, não roda. Continuam valendo: a segunda opinião que só pode salvar em todo "sem caso", a confirmação da troca de edição com o lead, as perguntas próprias de sete fases fora da objetiva, a regra da questão de fora da lista com fundamentação, o fechamento na hora de quem já atinge a mínima do edital e o refazer automático quando a régua chega. Quem não sabe quais errou é orientado a buscar o cartão no site da banca; o caso fecha quando ele diz quais errou ou quando a banca já tirou o cartão. Concurso sem régua vai à SDR na hora. O critério que o dono fixou em 16/12/2026 (seção 4.1) é posterior a parte destas regras; o que dele ainda não foi publicado não está nesta seção.

Onde mora no sistema: chaves `bia_edicao_confirma`, `bia_sem_quais_vai_a_sdr`, `bia_fase_lida_como_form`, `bia_tardia_qualifica`, `bia_diag_fechado_fica`, `bia_acima_de_14_na_hora`, `bia_minima_qualifica_na_hora`, `bia_duvida_que_nao_muda`, `bia_leitura_em_pontos`, `bia_limite_da_conversa_atual`, `bia_reconhece_pelo_cargo`, `bia_orienta_quem_nao_sabe`, `bia_regua_chegou`, `bia_prescrito_nao_desqualifica`, `bia_nota_colada`, `bia_sonnet_no_diagnostico`, `bia_conta_pela_regra_da_banca`, `bia_modelo_diagnostico`; conta em `app/services/motor_diagnostico.py`; leitura dos fatos em `app/services/leitura_fatos.py`; bloco "Diagnóstico pronto" em `app/services/diagnostico_pronto.py`.

### 5.3 Formulário e lista de questões

O que mudou no formulário que a Bia manda, na ordem entre a lista e o formulário, e nas listas e réguas dos concursos que alimentam a conta.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 06/12/2026 | Réguas novas ou completadas a pedido do dono: PCES (6 questões, prova de 01/02/2026), Polícia Penal RS com a linha do Técnico Administrativo e a questão 43, CNU 2024 com a linha do Auditor-Fiscal do Trabalho (sem corte, a SDR calcula) e um cartão novo para o CBMERJ 2023. Edições iguais passaram a valer uma pela outra (PCERJ 2022 = 2021, PCES 2026 = 2025). | A publicação as descreve como "as réguas que o dono pediu pela Bia". | #1514 |
| 06/12/2026 | A questão 52 do CBMERJ 2023 voltou à lista (a lista do atalho passou a "40, 51, 52") e a régua do Analista do TJRJ 2026 foi de 2 para 3 questões. | O dono: "Pode devolver a questão 52 à lista e ajuste a régua para 3 questões do analista TJRJ." A questão não foi anulada; a banca só trocou a letra. | #1517 |
| 06/12/2026 | CBMERJ 2023 com todos os 40 cargos, a lista do dono por cargo (CNH D e CNH E), o atalho e a entrada no catálogo de concursos do formulário. Na sequência, a ficha ganhou o ano do edital (2023). | O formulário só achava o CBMERJ 2025, e o lead do CBMERJ 2023 ia ao Diagnóstico manual. | #1520, #1521 |
| 08/12/2026 | Cartão do CBMERJ 2025, Curso de Formação de Oficiais: régua do edital (80 questões de 1 ponto, mínima 40), lista de 9 questões com as de tese fraca e atalho. | O dono: "Inclua as fracas e crie o card com o atalho." | #1530 |
| 10/12/2026 | A Meta passa a saber quem respondeu o formulário da Bia: o lead de anúncio que responde vira um evento de "formulário enviado", uma vez por lead. O de mais de 7 dias não vai, porque a Meta recusa. | Item 11 da pesquisa comercial de 10/12/2026, aprovado pelo dono. A fonte não descreve um defeito; é um dado a mais para os anúncios. | #1549 |
| 10/12/2026 | Cartão novo da SES-PE Residência Médica 2027, com a régua do edital: prova de acesso direto com 100 questões e de pré-requisito com 50, nota de 0 a 100 e mínima de 50%. Ainda sem lista de questões, porque o gabarito não tinha saído (prova em 20/12/2026). | O dono: "Faça isso". O concurso não tinha régua cadastrada. | #1557 |
| 10/12/2026 | Concursos do Maranhão cadastrados, com um cartão para cada: PC MA Investigador (6 questões), PC MA Delegado (6), CBM MA Soldado (12) e TCE-MA (13 teses, listadas por cargo), cada um com régua e atalho. Entraram no catálogo de concursos do formulário. | O dono: "Inclua todos no nosso sistema. Quero um card para cada um." | #1558 |
| 10/12/2026 | A lista da PM MA passou a sair no mesmo modelo das outras, com a linha em branco. | Ajuste de formato pedido pelo dono. | #1560 |
| 10/12/2026 | PM MA 2026 com as questões de tese fraca: entram 23, 19, 27, 39, 46, 62, 63, 64, 69 e 115. A questão 42 sai, porque a banca trocou o gabarito dela. A régua passa a contar 11 questões. | O dono: "Isso está incluindo as de tese fraca? Se não inclua, temos o máximo de questões". | #1562 |
| 10/12/2026 | Toda tese pede anulação, nunca troca de gabarito. O texto das questões foi reescrito uma vez no que já estava gravado (33 itens em 8 cartões) e a regra vale em toda gravação nova. | O dono: "sempre vamos pedir anulação de questão, nunca troca de gabarito, isso vale para todos os concursos." | #1568 |
| 11/12/2026 | O formulário depois da conversa. A Bia conversa três voltas antes de mandar o cartão do formulário, e o cartão chega pré-preenchido com o que o lead já contou. A lista de concursos vem do Radar e se atualiza sozinha. Há campo livre para o concurso que não está na lista. E-mail, renda e profissão ficaram opcionais. "Manda de novo" e "não chegou" reenviam o cartão de verdade. O formulário não trava mais a conversa: sem nada a perguntar, os lembretes param e a conta roda pelo que foi dito. Quem ignorou o cartão não o recebe de novo, salvo se pedir. A equipe recebe o alerta interno "Travou no formulário" quando o lead escreve depois do cartão e não preenche em 30 minutos. | Estudo de 15 dias (315 cartões, 66% preenchidos) e pedido do dono em 10/12/2026. O dono aprovou os nove pontos da condução em 10/12/2026 e mandou retomar em 11/12/2026. | #1583 |
| 14/12/2026 | Quem pede as questões recebe a lista, sem a pergunta da fase. "PC MA" e "Polícia Civil do Maranhão" passam a identificar o concurso, e o cargo do anúncio escolhe a lista quando o formulário ainda não disse. | O …8936 veio do anúncio da PC MA, pediu as questões e ouviu "em qual fase" duas vezes. | #1600 |
| 15/12/2026 | O cartão automático do formulário espera a equipe: se alguém da equipe escreveu ou mandou áudio há menos de 30 minutos, o cartão e o texto dele não saem. E o texto enviado pelo botão de uma pessoa sai com o nome dela, nunca como "Bia". | No caso do …6618, o texto do formulário saiu assinado "Bia" 5 segundos depois do áudio do vendedor. | #1617 |
| 15/12/2026 | PM SC Soldado 2026: régua pelo edital oficial (60 questões de 1 ponto, mínima 30, não zerar nenhuma das 3 áreas), lista de 13 questões aprovada pelo dono (3 médias e 10 fracas) e atalho. Como a ordem das questões muda entre cadernos, a lista traz a matéria de cada número. | Concurso com prova em 13/12/2026, ainda sem régua nem lista. | #1626, #1627 |
| 16/12/2026 | O "não sei" marcado no formulário não apaga mais a nota que o lead disse na conversa. E quem a conversa qualifica não é arquivado como "não preencheu o formulário". | Na auditoria do Maranhão, o formulário apagava o que a conversa já tinha, e lead qualificado era arquivado. | #1631 |
| 16/12/2026 | A lista antes do formulário. Com o concurso conhecido, lista cadastrada e sem sinal de outra etapa, a primeira resposta da Bia é a lista com a pergunta, sem passar pela IA. O cartão do formulário só sai depois de ele responder (quais errou ou a nota) ou de duas voltas. A lista pedida de novo sai na hora. Se ele fez uma pergunta que a lista não responde, a Bia responde primeiro e manda a lista logo depois, na mesma mensagem. | Na auditoria dos anúncios do Maranhão (PM MA, PC MA e CBM MA), o formulário travou 12 de 17 leads, e a lista prometida no anúncio era segurada para cobrar o formulário. | #1632 |
| 16/12/2026 | Listas do Maranhão com as questões de tese fraca. PC MA Investigador passa ao caderno e ao gabarito preliminar oficiais de 11/12/2026 e vai a 14 questões; Delegado a 9; CBM MA a 7 nos Gerais e 7 no Combatente; TCE-MA ganha o cargo 14 (8 questões) e o cargo 16 vai a 5. PM MA sem mudança. | O dono: "atualize os concursos do Maranhão primeiro [...] lembre-se de incluir todas as questões possíveis, inclusive as de tese fraca". | #1644 |
| 16/12/2026 | Listas dos outros concursos atualizadas. Saem as 8 questões do TJSC Técnico que a banca anulou no resultado definitivo. Entram questões novas, fracas incluídas: TJSC 2, Manaus 2, PMDF CFO 2, PCES 8, ALERJ 1, TJRJ 3, GCM SP 2. A PM SP 2026 ficou de fora desta rodada: a lista dela é a régua que está dentro do código da Bia, e as quatro questões fracas mudariam o diagnóstico em vários cenários. Foi para decisão do dono. | O dono: "depois atualize todos os outros [...] inclusive as de tese fraca". | #1645 |
| 16/12/2026 | A régua conferida no edital e o "+2" da prova de certo ou errado. A régua ganhou um campo que diz se a questão errada desconta; onde desconta, a conta da Bia soma 2 vezes o peso por questão errada. Marcados: PM MA, PCDF, SESAU AL, CBM AL, PM AL, PF e PRF. A PM MA ganhou o peso que faltava e a PRF voltou ao peso 1 do edital. Total de questões, nota máxima e peso foram conferidos nos editais e completaram réguas vazias (PMERJ 2024, TJRJ, PM SP, PMES, CBMMG, PM SC, PPRS). | O dono, em 16/12/2026: "cada questão que o lead errar da nossa lista devolve para ele 2 pontos" e "Tem que conferir no edital sempre e enviar essas informações pra bia". | #1647 |

**Estado atual.** Para o concurso com lista cadastrada, a lista vem antes do formulário e o cartão do formulário só sai depois de o lead responder. O cartão chega pré-preenchido e não sai por cima de uma pessoa da equipe que acabou de falar. As listas incluem as questões de tese fraca, pedem sempre anulação, e as do Maranhão e dos demais concursos foram atualizadas em 16/12/2026. A régua tem o campo que distingue a prova de certo ou errado, com o "+2" nos sete concursos marcados. Fica pendente de decisão do dono a lista da PM SP 2026 com as quatro questões fracas.

Onde mora no sistema: chaves `bia_form_conversa`, `bia_form_espera_gente`, `bia_lista_antes_do_form`, `bia_form_nao_apaga_conversa`, `bia_qualificado_nao_arquiva`; campo `errada_desconta` na régua; regra da anulação em `app/services/so_anulacao.py`; a régua da PM SP 2026 no código é `_CORTES`; documentação em `docs/areas/bia-conversa.md` (seções de 10/12/2026 e 15/12/2026) e `docs/areas/radar.md`.

### 5.4 Follow-ups, lembretes e madrugada

O que mudou nos toques automáticos que a Bia manda a quem parou de responder, nos lembretes do formulário e no atendimento de quem escreve de madrugada.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 10/12/2026 | A temperatura do lead na lista de follow-up passou a ser medida pelo que ele fez, e não pela etapa. Quente: escreveu nas últimas 72 horas, está com proposta apresentada ou adiante e está qualificado. Morno: escreveu nos últimos 7 dias, mas falta uma das outras condições. Frio: mais de 7 dias sem escrever. A nossa mensagem nunca esquenta o lead. Cada temperatura mostra o porquê. | A lista marcava "lead quente" pela etapa. Como a lista só tem quem está sem responder, o lead de proposta calado havia semanas ganhava o selo de quente. | #1567 |
| 11/12/2026 | Madrugada: enquanto a resposta prometida para as 8h está pendente, o follow-up, os lembretes do formulário e o lembrete da pergunta do diagnóstico não agem naquele lead nem o arquivam. A retomada das 8h acha e responde também o lead que tinha sido arquivado. Depois da resposta, o silêncio conta a partir dela. O registro deixou de dizer "a Bia respondeu" quando nada saiu. | Quem recebia o aviso fixo da madrugada ficava sem a resposta prometida: o toque genérico saía antes, o lead era arquivado e a retomada não achava mais a conversa. | #1577 |
| 16/12/2026 | O toque que vence durante o silêncio da noite sai às 8h, em vez de ser pulado como vencido. A noite não junta dois toques às 8h. | O toque da noite era descartado, e o lead ficava sem follow-up. | #1631 |
| 16/12/2026 | A cadência e o lembrete do formulário passaram a olhar também quem ficou além das 750 conversas mais recentes. | Em 15/12/2026 a reativação e a Nutrição mandaram cerca de 1.000 modelos em 4 horas. Isso empurrou leads para fora da lista que a cadência lia, e eles ficaram sem toque. | #1631 |
| 16/12/2026 | O "Olá" solto de uma pessoa da equipe, ou a atribuição do lead sem ninguém escrever, não cala mais a cadência. Fala com conteúdo ("Bom dia! Pensou?") continua calando, para a Bia não entrar numa negociação de gente. | Um cumprimento vazio da equipe desligava os toques automáticos, e ninguém mais falava com o lead. | #1631 |
| 16/12/2026 | O toque de 4 horas não sai mais para quem espera a pessoa da equipe prometida, para quem fez uma pergunta ainda sem resposta, nem para quem não é candidato. Essa parte nasceu ligada e não tem texto novo. | O toque genérico saía por cima de uma espera ou de uma pergunta em aberto. | #1634 |
| 16/12/2026 | O toque de 4 horas "no contexto": em vez do texto genérico, pedir só a próxima informação que falta (formulário, concurso, edição, quais errou, nota). **Publicado desligado**, até o dono aprovar os três textos. | O toque genérico não ajudava a conversa a andar. | #1634 |

**Estado atual.** A cadência respeita a noite (o toque sai às 8h), espera a retomada da madrugada, não é calada por um "Olá" vazio e enxerga os leads além da lista das conversas recentes. O toque de 4 horas é segurado para quem espera a equipe ou tem pergunta em aberto. A versão que pede só a informação que falta está pronta, mas desligada: depende de o dono aprovar os três textos.

Onde mora no sistema: chaves `bia_fu_noite_para_manha`, `bia_fu_alem_da_lista`, `bia_lembrete_form_alem_da_lista`, `bia_fu_gente_sem_conteudo`, `bia_followup_segura` (ligada), `bia_followup_no_contexto` (desligada); temperatura em `app/services/temperatura_do_lead.py`; a madrugada está documentada em `docs/areas/bia-conversa.md`, seção de 11/12/2026.

### 5.5 Reativação e nutrição

O que mudou nos envios a leads parados (reativação) e nos envios de posts e avisos de prazo (nutrição).

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 03/12/2026 | O post em rascunho também pode ser enviado à Nutrição; o envio nasce quando o post é publicado. | O dono tentou enviar um post que estava nos rascunhos e ele não aparecia: a lista só aceitava post já no Instagram. | #1452 |
| 03/12/2026 | Saíram os limites da Nutrição: só cliente e quem pediu para não receber ficam de fora. | O dono: "Não quero todos esses limites. Só os que já são clientes e os que não querem receber". | #1454 |
| 03/12/2026 | O rascunho pode ir a mais de um concurso. | O dono: "Tire essa limitação de número de concursos". | #1455 |
| 03/12/2026 | O rascunho sai na hora do toque, publicado ou não. | O dono: "Eu quero que o sistema envie na hora que eu clicar, independentemente de ter sido publicado ou não". | #1457 |
| 07/12/2026 | Filtro por etapa do funil em quem recebe o post (qualificados, desqualificados, proposta apresentada e as demais). No mesmo dia, o filtro passou a aparecer antes da escolha do tipo de envio. | O dono: "Preciso ter a opção de filtrar os leads que recebem os disparos". | #1525, #1526 |
| 09/12/2026 | Marca "Heteroidentificação" no lead: o sistema marca sozinho quem veio pela página da heteroidentificação, tem essa fase no atendimento ou foi reconhecido pela Bia na cota racial. Na Nutrição, a caixa "Assunto: Heteroidentificação" manda o post a esses leads de qualquer concurso. | Permitir o envio por assunto, a leads de qualquer concurso, e não só por concurso. | #1538 |
| 09/12/2026 | Varredura da tela da Nutrição: defeitos corrigidos, tela em abas e envio em três passos. O departamento Pessoal ficou fora da Nutrição em definitivo. | Depois da retirada dos limites em 03/12/2026, o departamento Pessoal tinha voltado a receber. | #1537 |
| 09/12/2026 | Os Resultados da Nutrição ganharam os períodos "hoje", "ontem" e datas escolhidas, pelo dia de Brasília. | Pedido do dono. | #1539 |
| 10/12/2026 | A nutrição antiga foi apagada: a trilha manual de toques, a fila "Nutrição" do inbox e as abas antigas. Ficam a nutrição nova e o "não receber" do painel do lead. A tela antiga virou "Modelos do WhatsApp". | O dono, em 10/12/2026: "Apague a nutrição antiga". | #1550 |
| 10/12/2026 | O disparo de reativação em massa vai só a lead qualificado. A tela mostra a conta ("N qualificados · M desqualificados fora"). A gestão pode marcar "Incluir desqualificados", e fica registrado quem incluiu. | Pedido do head comercial, aprovado pelo dono: "Nos últimos disparos veio muito lead desqualificado." Sem etapa escolhida, entrava toda conversa. | #1569 |
| 12/12/2026 | Na aba Resultados: os contratos fechados depois da nutrição (cliente, data, concurso, valor, a mensagem que veio antes e os dias entre as duas), o percentual ao lado de receberam, leram, clicaram e responderam, e o envio cancelado fora da lista. | Não dava para ver se a nutrição gerava contrato. | #1588 |
| 12/12/2026 | Os contratos passaram a uma tabela enxuta, com quatro números de relance (contratos, valor, ticket médio, tempo médio até fechar). | O dono: "Esses cards grandes estão muito feios. Preciso deixar mais fácil de compreender". | #1591 |
| 14/12/2026 | Reativação dos leads parados até 14/12/2026: todos os parados do Comercial, menos desqualificados e clientes, recebem o modelo da retomada uma vez, em dias úteis, das 9h às 18h. A resposta do lead volta para a Bia, que nesta primeira versão retomava no modo SDR (isso mudou em 15/12/2026, #1618). A regra nasceu com teto próprio de 100 envios por dia e até 20 por volta, limites retirados no mesmo dia (#1603 e #1604). A anotação do código registra o levantamento: 637 leads com conversa nos 30 dias anteriores e sem fala de ninguém havia 24 horas. | Pedido do dono: provocar a Bia a reativar os casos parados. | #1601 |
| 14/12/2026 | Saiu o teto próprio de 100 envios por dia da reativação. | O dono: "Retire esse teto de 100 envios por dia". | #1603 |
| 14/12/2026 | Reativação sem nenhum limite de volume. Fica só a trava da conta bloqueada por pagamento. | O dono: "Não quero nenhuma limitação para reativação. Se eu quiser fazer 10 mil por dia, eu quero poder fazer 10 mil por dia." | #1604 |
| 14/12/2026 | Nutrição com teto de 2 mensagens por lead em 7 dias. Na tela, a caixa "Enviar também a quem já recebeu 2 mensagens nos últimos 7 dias" deixa o dono passar do teto quando quiser. | Decisão do dono em 14/12/2026. | #1607 |
| 15/12/2026 | Três coisas. Reenvio, uma vez, do que a Meta recusou por falta de pagamento em 14/12/2026 (mensagens das atendentes, da Bia e os modelos da reativação): o texto livre só para quem ainda estava na janela de 24 horas, e o modelo a qualquer hora. Nutrição dos 30 dias: quem está na Central de Follow-ups sem mensagem de ninguém há mais de 30 dias vai sozinho para a Nutrição. E a reativação que falhou tenta de novo. | O dono, em 15/12/2026: "Corrija e reenvie agora" e "Mova esses leads com mais de 30 dias para nutrição agora, e coloque essa regra para quem daqui pra frente seja automaticamente assim". | #1610 |
| 15/12/2026 | Os Resultados em "Hoje" mostram o que saiu hoje. E a reativação deixou de consultar a Meta a cada lead: o modelo de cada toque é lido no máximo a cada 2 minutos. | O excesso de consultas parou o envio da Polícia Penal RS em 180 de 418. | #1611 |
| 15/12/2026 | A Meta sem responder não é mais tratada como "modelo reprovado": vale a última leitura boa (6 horas) e a tela diz que a Meta não respondeu. | A tela dizia ao dono que o modelo usado havia dias não estava aprovado, e o envio do dia parou. | #1614 |
| 15/12/2026 | Na reativação, a Bia retoma no modo copiloto. Os leads que a reativação tinha fixado no modo SDR voltaram ao modo da casa, de uma vez. | O dono: "quem veio da reativação tem que ir também para o modo copiloto. O modo SDR [...] a gente só vai implantá-lo quando ele estiver redondinho". | #1618 |
| 15/12/2026 | Contra a lentidão do sistema: a reativação passa de 1 em 1 minuto para de 5 em 5 minutos, sem reler quem já foi resolvido; a verificação da Nutrição dos 30 dias passa de 10 em 10 minutos para de hora em hora. | Cada volta da reativação relia cerca de 1.600 leads e a dos 30 dias cerca de 3.900, o que pesava no banco de dados. Os números são da anotação do código; o histórico guarda só o título desta publicação. | #1621 |
| 15/12/2026 | O post agendado aparece na lista de envio da Nutrição. | O dono não achava os posts agendados, só os publicados. | #1624 |
| 15/12/2026 | A reativação pula quem não é lead (engano, fornecedor, spam) e quem fez pedido financeiro de cliente. Quem respondeu o formulário ou escreveu palavra de concurso depois de marcado como não-lead volta a entrar. | A reativação mandava modelo pago a quem não era candidato. | #1629 |
| 16/12/2026 | Reativação: o nome do lead entra no modelo; nada vai a número bloqueado ou a não-lead; a ordem dos toques foi acertada; e quem parou depois de 14/12/2026 também entra, até 28/12/2026. A reativação contínua não manda o modelo pago a quem está com uma pessoa da equipe. | Achados da auditoria do Maranhão sobre a reativação. | #1631 |
| 16/12/2026 | A Nutrição dos 30 dias passa a contar pelo silêncio do lead: o relógio é a última fala dele. Os nossos follow-ups não seguram mais o lead na Central. Quem está no meio da reativação, até 28/12/2026, espera. | Decisão do dono em 16/12/2026. Antes a regra exigia 30 dias sem mensagem de ninguém, e cada follow-up nosso zerava a contagem. | #1635 |

**Estado atual.** A reativação dos parados roda sem limite de volume, de 5 em 5 minutos, em dias úteis das 9h às 18h, até 28/12/2026, a data final que as publicações registram. Ela pula desqualificado, cliente, não-lead, número bloqueado e quem está com uma pessoa, e a resposta do lead volta para a Bia no modo copiloto. A Nutrição envia a todo lead do concurso, menos cliente, quem pediu para sair e o departamento Pessoal, com teto de 2 mensagens por lead em 7 dias (o dono pode passar do teto na tela), filtros por etapa, por assunto e por motivo de não fechar. O lead da Central calado há mais de 30 dias vai sozinho para a Nutrição e só volta se escrever.

Onde mora no sistema: chaves `bia_reativacao_1412`, `bia_reativa_pula_nao_lead`, `bia_reativa_nome`, `bia_reativa_sem_bloqueado`, `bia_reativa_ordem`, `bia_reativa_continua`, `bia_nutricao_30_dias`, `bia_nutricao_30_dias_pelo_lead`, `SENTINELA_NUTRICAO_SO_O_MINIMO`; régua do disparo em `app/services/disparo_qualificado.py`; documentação em `docs/areas/nutricao.md`.

### 5.6 Passagem, cartão de urgências e espera

O que mudou no momento em que a Bia entrega o lead a uma pessoa, no que o cartão de urgências mostra e na forma de contar quem está esperando.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 02/12/2026 | Quando a Bia pede socorro para um lead parado, o pedido vai por sorteio a uma das SDRs ativas do rodízio. Sem SDR ativa, vai ao head, como antes. | O dono: "Quando a Bia pede socorro, vai para um dos 2 SDR, ou caso a gente tenha outro número de SDRs, vai por sorteio para um dos SDR." | #1444 |
| 03/12/2026 | A carteira do Bruno foi redistribuída entre a Isabella e o Alan, alternando. O lead quente (falou nas últimas 72 horas) entra na hora. O frio entra em conta-gotas, no máximo 8 por pessoa por dia útil. Nada é enviado ao lead. | Pedido do dono. Os leads estavam no nome de quem não ia mais atendê-los. | #1470 |
| 06/12/2026 | O pedido de ligação, vídeo, visita ou endereço vira alerta próprio no cartão de urgências ("Pediu ligação", "Pediu visita") e fica lá até haver reunião marcada no sistema ou o "Liguei" com a data. Responder por texto não apaga o alerta. Marcar Perdido ou Desqualificado com o pedido aberto pergunta antes. A promessa nossa sem hora passa a vencer no fim do dia (eram 2 horas úteis). | Pedido do dono em 06/12/2026. Os outros alertas se apagam quando alguém responde por texto; este só sai com a ligação ou a reunião. | #1523 |
| 10/12/2026 | Cada lead qualificado ganha prioridade A, B ou C, com o porquê ao lado ("caso forte + sinal de compra"). A prioridade só desempata a fila; não decide nada. A conta nunca lê saúde, deficiência ou raça. | Item 12 da pesquisa comercial de 10/12/2026, aprovado pelo dono. | #1556 |
| 10/12/2026 | O contrato assinado sem a venda lançada vira lembrete e fica no cartão de urgências ("Contrato assinado — lance a venda") até a venda ser lançada. A venda não é criada sozinha. | O dono, em 10/12/2026: lembrar o atendente de lançar a venda depois da assinatura e deixar o lead no cartão até ele lançar. | #1556 |
| 10/12/2026 | Menos pop-ups: só o contrato assinado abre sozinho na tela. Os outros avisos esperam no cartão e no sininho. O cartão de urgências não mudou. | Pedido do head comercial, aprovado pelo dono: os pop-ups (as janelas de aviso que saltam na tela) "atrapalham e derrubam o nosso SLA", isto é, o prazo de resposta ao lead. O head pediu para manter o cartão de urgências, e o dono manteve o pop-up do contrato assinado. | #1563 |
| 10/12/2026 | A promessa que se cumpre. A Bia só diz "agora" ou "em instantes" quando há alguém do Comercial on-line. Sem ninguém, diz "ainda hoje"; perto das 18h ou em feriado, "no próximo horário de atendimento". E o chamado sobe: se a pessoa prometida não escreve em 10 minutos de atendimento, o chamado vai a outra pessoa on-line; 10 minutos depois, ao head. O lead que espera a especialista vira urgência no cartão e vem primeiro. | Depois de "Vou te passar agora para a nossa especialista", a pessoa chegava em 17 minutos na mediana, e em 35 de 172 casos depois de 1 hora. O chamado urgente era visto em 42 minutos, sem subir a ninguém. | #1565 |
| 11/12/2026 | A espera da especialista só conta quando o lead foi o último a falar. Os chamados que tinham subido à toa foram fechados, uma vez. | 22 dos 43 leads escalados em 11/12/2026 subiram como promessa sem resposta com a especialista tendo sido a última a falar. | #1580 |
| 11/12/2026 | Ajustes da revisão da regra anterior: a espera que volta conta a partir da fala do lead, e não do aviso antigo. O modelo enviado pela tela conta como fala de gente. | Ajustes pedidos na revisão da publicação anterior. | #1581 |
| 11/12/2026 | O "ok", o "obrigado", o "valeu" e a reação positiva do lead depois da resposta de uma pessoa não contam mais como "esperando a nossa resposta". Continua contando o "ok" depois de uma pergunta ou oferta nossa, e depois de "já te retorno". | O dono, em 11/12/2026, sobre o "ok" e a reação depois da resposta do atendente: "Sim, quero que isso deixe de contar." | #1584 |
| 14/12/2026 | Saiu o cartão "aceitou ir ao escritório: acione o Dr. Casil". O pedido continua guardado, e marcar a reunião o encerra. | O dono, em 14/12/2026: "Tire". O Comercial marca a presencial no próprio sistema. | #1602 |
| 16/12/2026 | O lead que escreve por último numa conversa com gente vira cartão em 5 minutos úteis (eram 60). A varredura passou a olhar também quem aguarda além dos 200 mais recentes. | Na auditoria do Maranhão, lead esperando resposta de uma pessoa demorava a aparecer ou não aparecia. | #1631 |
| 16/12/2026 | Rótulos do cartão corrigidos: "qualificado parado" não aparece mais para quem nunca respondeu (a linha mostra "sem resposta do lead"), "perguntou o preço" não aparece para "quanto será o corte", e a contagem das mensagens da cadência foi acertada. | Os rótulos errados levavam a equipe a ler mal a situação do lead. | #1631 |
| 16/12/2026 | A segunda rodada da carteira do Bruno: o resto foi dividido meio a meio entre a Isabella e o Alan. | A conta dele foi desativada em 15/12/2026 e ainda havia 455 conversas no nome de uma conta inativa. | #1636 |
| 16/12/2026 | O chamado de ajuda da espera se fecha quando alguém da equipe responde ao lead depois dele, inclusive pelo celular. | O chamado ficava aberto mesmo com o lead já respondido. | #1639 |
| 16/12/2026 | A carteira do Guilherme foi dividida meio a meio entre a Isabella e o Alan, pelo mesmo caminho: o quente na hora, o frio em conta-gotas depois da fila do Bruno. | A conta dele está inativa, e 248 conversas seguiam no nome dele, 192 em aberto. | #1638 |

**Estado atual.** A promessa de tempo que a Bia faz depende de haver alguém on-line, e a espera sobe sozinha em dois degraus de 10 minutos. O cartão de urgências mostra na frente quem espera a especialista, mostra o pedido de ligação ou visita e o contrato assinado sem venda, e ordena pela prioridade A, B ou C. Só o contrato assinado abre pop-up. A espera só conta com o lead por último, e um "ok" de encerramento não acende o cartão. As conversas que estavam no nome das duas contas inativas foram redistribuídas. Com a saída do gerente comercial em 15/12/2026, o último degrau das escaladas passou ao dono (tema 5.9).

Onde mora no sistema: chaves `bia_promessa_que_se_cumpre`, `bia_escalar_espera`, `bia_espera_gente_por_ultimo`, `sentinela_ok_nao_e_espera`, `SENTINELA_PEDIDO_VOZ`, `bia_aviso_assinou_sem_venda`, `bia_espera_em_atendimento_5min`, `bia_esquecidos_alem_da_lista`, `bia_rotulos_do_cartao`, `avisos_que_abrem_sozinhos`; prioridade em `app/services/prioridade_do_lead.py`; documentação em `docs/areas/comercial.md` (seções de 06/12/2026, 10/12/2026 e 11/12/2026) e `docs/areas/comercial-whatsapp-e-vendas.md`.

### 5.7 Central de Follow-ups e plano do dia

O que mudou na tela em que o vendedor retoma os leads e no plano do dia que o sistema monta para cada vendedor.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 04/12/2026 | Nasceu a central de retomadas no computador, em cinco entregas. (1) As promessas e os planos que o lead diz passam a ficar gravados. (2) Cada lead da fila ganha um motivo: disse sim, a data combinada chegou ou passou, perguntou preço ou forma de pagamento e ninguém respondeu, promessa nossa vencida, resgate, ou a retomada do dia. (3) Tela nova com as abas Minha fila, Feitas e Indicadores, os leads agrupados pelo motivo, e um detalhe com o caso, onde parou, o que já foi feito e a mensagem sugerida em caixa editável. (4) Grupos novos liberados em conta-gotas, a data prometida que segura o lead em "Aguardando a data", o reagendar, e a leitura de "13º" e "quinto dia útil". (5) Registro de quem respondeu e indicadores por motivo e por pessoa. Nasceu ligada no mesmo dia, com os textos aprovados pelo dono. | Decisão do dono em 04/12/2026: "Eu quero que você faça tudo hoje". Antes, o vendedor tinha só a fila do dia, sem o motivo e sem a mensagem do caso. | #1480 |
| 04/12/2026 | Revisão com tudo ligado: a falha no texto do caso de um lead não derruba mais a central de todos. Quando a central falha, a tela oferece "Abrir a tela de sempre". | Um lead com erro deixava a tela nova sem fila para a equipe inteira. | #1481 |
| 04/12/2026 | A central no celular: filtros recolhidos atrás de um botão, e o lead tocado abre em tela cheia, com "Voltar à lista". No computador nada mudou. | Decisão do dono em 04/12/2026, para a tela caber no celular. | #1487 |
| 04/12/2026 | A central de retomadas passou a se chamar Central de Follow-ups. Mudou só o texto que a equipe vê; nenhuma mensagem ao lead mudou. | O dono: "Renomeie de central de retomadas para central de follow-ups." | #1489 |
| 10/12/2026 | Antes de marcar um lead como perdido por silêncio ("Sumiu depois da proposta" ou "Nunca respondeu") com menos de 3 tentativas nossas, a tela pergunta. Não trava. A ficha mostra "Voltou na Nª tentativa do follow-up". Os Indicadores ganharam a resposta de cada modelo do WhatsApp nos últimos 30 dias: enviados e quantos responderam em 72 horas. | Item 8 da pesquisa comercial de 10/12/2026, aprovado pelo dono: tratar a retomada como produto principal. | #1554 |
| 12/12/2026 | Recuperação, fase 1: o sistema classifica sozinho, pela conversa, o motivo de o lead com proposta não ter fechado (9 categorias e, quando é dinheiro, o detalhe). O motivo aparece em selo e serve de filtro na Nutrição. A pessoa pode marcar à mão, e a marca dela vence a da IA. Nada vai ao lead. | Não se sabia por que cada proposta não fechava. A documentação estima o estoque em cerca de 300 leads, classificados em 3 dias. | #1596 |
| 14/12/2026 | Filtro de período na Central: hoje, ontem, 7 dias, 30 dias ou personalizado, pela data da última conversa do lead. | A fonte não descreve um defeito; é um filtro novo, que vale só na tela. | #1598 |
| 14/12/2026 | Recuperação de propostas dentro da Central. O motivo "Aceitou e não pagou" entra no topo da fila, como urgente. A data dita na objeção segura o lead e o traz de volta no dia, com a fala dele. O vendedor registra a condição concedida, com quem autorizou. Os Indicadores ganharam o bloco "Recuperadas". O botão da Nutrição tira o lead da fila até ele escrever, e as voltas já marcadas foram canceladas. Entrou a ordenação "Fato mais recente". | Pedidos do dono em 14/12/2026, entre eles "Sim, pode cancelar" (as voltas já marcadas) e a ordem pelo fato mais recente. | #1609 |
| 15/12/2026 | O plano das 8h. Em cada dia de atendimento, às 8h de Brasília, cada vendedor ativo recebe o plano do dia: no máximo 10 negociações da Central, a mais perto de fechar e de mais dinheiro primeiro, com motivo, porquê, objeção e próxima ação. O plano aparece no topo de "Minha fila". | O gerente comercial saiu da equipe em 15/12/2026, e o sistema passou a fazer a rotina dele. | #1630 |
| 16/12/2026 | Prévia do plano do dia, visível na tela antes das 8h, sem gravar nada. | Poder ver o plano antes de ele ser distribuído. | #1633 |
| 16/12/2026 | O plano do dia em cartão compacto: selo, nome, motivo em etiqueta e a próxima ação numa linha, com os botões Abrir e polegares à direita. | Deixar o plano mais fácil de ler. A publicação não descreve um defeito. | #1634 |
| 16/12/2026 | Quem ficou sem resposta de gente entra na frente do plano. O lead que escreveu e não teve resposta de uma pessoa, ou que espera a especialista que a Bia prometeu, aparece no topo com o selo "Ficou sem resposta", de quem espera há mais tempo para o mais recente. Ficam vagas guardadas para os leads da Central. O botão Abrir leva ao inbox quando o lead não está na Central. | Esse lead não entrava na Central, que só começa 24 horas depois da última fala e da etapa Qualificado em diante. Ficava fora do plano. | #1646 |

**Estado atual.** A Central de Follow-ups está ligada, no computador e no celular, com os motivos, a mensagem do caso, a recuperação de propostas ("Aceitou e não pagou" no topo), o motivo de não fechar, o filtro de período e os indicadores. O rascunho de mensagem escrito por IA ficou desligado. O plano do dia sai às 8h para cada vendedor, com até 10 itens, e desde 16/12/2026 traz na frente quem ficou sem resposta de uma pessoa. O lead calado há mais de 30 dias sai da Central para a Nutrição (tema 5.5).

Onde mora no sistema: chaves `retomadas_central`, `retomadas_central_tela`, `retomadas_mensagem_caso`, `promessas_persistir`, `retomadas_central_segurar_data`, `retomadas_registro_v2`, `retomadas_indicadores`, `retomadas_rascunho_ia` (desligada), `retomada_min_tentativas`, `SENTINELA_OBJECAO_DA_PROPOSTA`, `gerente_plano_dia`; serviços `app/services/retomadas_central.py`, `app/services/retomada_do_caso.py`, `app/services/tentativas_de_retomada.py` e `app/services/objecao_da_proposta.py`; as rotas continuam com o nome antigo (`/sentinela/wa/retomadas`).

### 5.8 Checklist

O que mudou na leitura que o sistema faz das etapas da venda e na relação entre o checklist e o preço.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 01/12/2026 | A leitura do checklist foi corrigida; o que cada etapa exige não mudou. "Equipe técnica" solto e a frase de passagem da Bia deixaram de marcar a etapa Autoridade. A assinatura no começo do balão (o nome do atendente) deixou de ser lida como fala. A etapa Dor e Desejo passou a enxergar o desejo dito pelo lead. "Faz quantos anos que você tá nessa luta?" passou a contar como Histórico. E, por decisão do dono, a pergunta da dor feita pela atendente já fecha a etapa. | O dono perguntou se o checklist não cumprido era erro do sistema ou dos atendentes. As 113 primeiras propostas de novembro foram relidas à mão: 25 conversas marcadas com Autoridade sem ninguém apresentar o escritório viraram 5, e 14 com o desejo dito e a etapa aberta viraram 6. | #1406 |
| 02/12/2026 | Os áudios da equipe também viram texto, para o checklist e os relatórios enxergarem o que é dito por áudio. Custo estimado pela publicação: cerca de US$ 0,22 por mês. | Em novembro a equipe mandou 330 áudios nas conversas que chegaram a proposta, e nenhum tinha texto: quem conduz por áudio aparecia pulando etapas que podia ter cumprido. | #1412 |
| 15/12/2026 | No lado da Bia: o pedido de preço não espera mais o checklist, e as perguntas de conexão saem só na hora certa (detalhe no tema 5.1). | A releitura de 303 momentos do checklist, de 14/12/2026. | #1620 |
| 15/12/2026 | Saiu da tela dos atendentes o aviso "Antes do preço: você ainda não mostrou…". Só volta se o dono gravar "sim". | O dono: "Sim, tire". O aviso contradizia a regra do preço pedido duas vezes, que tem resposta na hora. | #1621 |
| 15/12/2026 | O checklist pelo guia, com cinco mudanças. (1) O Histórico virou "sugestão (opcional)": continua no cartão, mas não conta (o contador é X/5) e não segura o valor. (2) A Dor e Desejo fecha também pela empatia afirmada e pela pergunta aberta sobre o caso (banca, comissão, junta, recurso, laudo, lesão). (3) Com o lead decidido, as etapas de conexão em aberto saem dispensadas e o cartão diz "lead decidiu: vá aos valores"; a recusa dita ("achei caro", "não quero mais") desfaz o atalho. (4) Os exemplos do cartão foram trocados pelos aprovados. (5) Os Relatórios ganharam, por pessoa, "Respondeu primeiro" e "Preço no 2º pedido". | Pedido do dono em 15/12/2026 ("aprovo todos"), pela medição de 303 momentos do checklist: o histórico ajudou em 3 e atrapalhou em 19; a dor sobre o caso ajudou em 7 e atrapalhou em 1. | #1628 |

**Estado atual.** O checklist conta cinco etapas, com o Histórico como sugestão. A leitura enxerga os áudios da equipe, não marca Autoridade pela frase de passagem da Bia e fecha a Dor e Desejo pela pergunta da atendente ou pela empatia afirmada. Quem decidiu vai direto aos valores. O aviso "Antes do preço" está desligado, e a supervisão por pessoa aparece nos Relatórios, lendo as 40 conversas mais recentes de cada um.

Onde mora no sistema: chaves `checklist_historico_opcional`, `checklist_dor_afirmada`, `checklist_atalho_decidido`, `relatorios_supervisao`, `transcrever_audio_equipe`, `bia_preco_antes_da_prova` (desligada); relatório de novembro em `docs/relatorios/checklist-atendimento-novembro-2026.md`; testes em `tests/test_checklist_pelo_guia.py`.

### 5.9 Gerente virtual e supervisão da Bia

O que o sistema passou a fazer no lugar do gerente comercial, e a tela em que a gestão acompanha a Bia.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 10/12/2026 | O painel da Bia: uma tela da gestão que trata a Bia como uma vendedora supervisionada. Mostra formulário enviado contra concluído, respostas sem trava, leads passados e quantos a equipe confirmou ou desqualificou depois, as vendas, e a fila "Para revisar". Traz uma amostra de até 10 conversas dos últimos 7 dias para a revisão semanal, escolhidas por regra fixa, sem IA. | Item 13 da pesquisa comercial, aprovado pelo dono em 10/12/2026: "O 13 eu acho muito bom". | #1559 |
| 15/12/2026 | Escaladas ao dono. Sem head ativo, o prazo vencido da passagem, o segundo degrau da espera e o placar vão ao dono. O resumo diário que ia "à head" ficou suspenso. Nada vai ao lead. | O gerente comercial saiu da equipe em 15/12/2026; as decisões dele passaram ao dono. | #1630 |
| 15/12/2026 | As Decisões do Casil. O vendedor pede uma condição especial, com o motivo, na Central de Follow-ups. O dono recebe o aviso e aprova ou recusa em um toque, com observação. A aprovação grava quem autorizou e quando, e o vendedor recebe o retorno. Só o dono registra condição "autorizada pelo dono". | Com a saída do gerente, a autorização de condição especial passou ao dono, com registro de quem autorizou e quando. | #1630 |
| 15/12/2026 | O fechamento das 18h: contratos vendidos separados das parcelas recebidas, leads novos, propostas, sem resposta, plano feito por vendedor e decisões pendentes. Fica guardado por data, vai ao cartão do dono e ao WhatsApp dele dentro da janela de 24 horas. Com a janela fechada, só sai por modelo aprovado; a publicação não criou nem enviou modelo à Meta. | O dono precisava do retrato do dia sem o gerente. | #1630 |
| 15/12/2026 | A autonomia em degraus: informar (o padrão), cobrar (às 15h o item não feito vira aviso, até 10 por vendedor por dia) e redistribuir (o lead quente parado vira recomendação na fila do dono; nada é movido). Só o dono troca o degrau. | Deixar o dono decidir quanto o sistema pode agir sozinho. | #1630 |
| 15/12/2026 | "Acertou" e "Errou" em cada item do plano do dia e em cada alerta do gerente, com motivo opcional. A taxa de acerto da semana sai no fechamento das 18h. | Medir se o plano e os alertas estão certos. | #1630 |
| 15/12/2026 | Campo opcional "Plano vendido" (Básico, Blindado, Carreira, Outro) ao lançar a venda. Sem o campo, o plano é estimado pelo valor e marcado como estimado. | Não se sabia qual plano cada venda levou. | #1630 |
| 16/12/2026 | A prévia do plano do dia antes das 8h (descrita no tema 5.7). | Ver o plano antes de ele ser distribuído. | #1633 |

**Estado atual.** O gerente virtual está no degrau "informar": monta o plano das 8h, faz o fechamento das 18h, leva as escaladas e os pedidos de condição ao dono e recebe os votos de acertou e errou. Não manda nada ao lead, e o único WhatsApp que envia é o fechamento, ao número do dono. O texto proposto para o modelo do fechamento está na documentação, para o dono aprovar; sem modelo aprovado e com a janela fechada, o fechamento fica só no sistema. O painel da Bia está disponível para a gestão.

Onde mora no sistema: chaves `gerente_virtual`, `gerente_escaladas_ao_dono`, `gerente_decisoes`, `gerente_plano_dia`, `gerente_fechamento`, `gerente_fechamento_wa`, `gerente_autonomia`, `gerente_calibrar`, `plano_na_venda`; tabelas `sp_gerente_decisao`, `sp_gerente_plano`, `sp_gerente_fechamento`, `sp_gerente_alerta`, `sp_gerente_feedback`; painel da Bia em `/sentinela/wa/bia/painel`; documentação em `docs/areas/comercial.md` (seções de 15/12/2026 e 16/12/2026) e `docs/areas/pipeline-relatorios.md`.

### 5.10 Inbox e avisos

O que mudou na tela de conversas da equipe (o inbox), nas anotações e buscas, e nos avisos de reunião.

| Data | O que mudou | Que problema resolvia | PR |
|---|---|---|---|
| 01/12/2026 | Aviso ao dono de toda reunião marcada, por dois canais: cartão no sistema e WhatsApp dele. O aviso diz quem é o lead, o concurso, o resumo do diagnóstico, dia e hora, quem marcou e o link da conversa. Um aviso por lead e horário; remarcar avisa de novo. | Decisão do dono: "os dois canais (cartão no sistema + WhatsApp para ele) e TODAS as reuniões". | #1409 |
| 01/12/2026 | O cartão "Antes da reunião": numa tela só, o que quem faz a reunião precisa ler. São seis blocos: o caso com a conta, o que o lead quer nas palavras dele, o que ele já disse contra, o dinheiro já dito, o que prometemos e a próxima ação. Abre sozinho no dia da reunião. A ficha do caso passa a ser lida quando a reunião é marcada. | O que se lia antes da reunião morava em dois lugares, e nenhum guardava a fala do lead. | #1410 |
| 02/12/2026 | O número pessoal do dono saiu do código do resumo diário e passou a vir da configuração. Sem número configurado, nada sai em silêncio: o registro diz onde preencher. | O dono pediu, em 02/12/2026, para tirar o número dele do código. | #1411 |
| 02/12/2026 | O Assistente da equipe passou a dizer a fonte de cada dado de concurso (o cartão do Radar com a data, ou o link oficial), pesquisa só em fonte oficial e traz o termo jurídico com a explicação e a frase pronta ao lead, tirada de um glossário escrito, nunca da IA. | Pedido do dono. O assistente que o head comercial usava antes citava "card PMERJ 2024" sem data e misturava edições. A documentação registra que as frases do glossário ainda pedem a leitura do dono. O histórico guarda só os títulos desta publicação; o detalhe é da documentação. | #1420 |
| 02/12/2026 | Glossário do Assistente corrigido em dois termos. Mandado de segurança: os 120 dias contam de quando o cliente ficou sabendo do ato, e não da data do ato. Prescrição: passados os 5 anos, em regra perde-se o direito de pedir, com a ressalva das teses de exceção e sem prometer resultado. Junto, para os concursos cadastrados com um ano só, o sistema pesquisa uma vez o ano do edital de abertura, só em site oficial; o que acha vira sugestão numa fila, e nunca muda a ficha do concurso sozinho. | As duas frases antigas do glossário estavam erradas. A pesquisa do ano completa os "apelidos de ano" do tema 5.2 (#1413), que dependem de o cartão do concurso trazer o ano do edital e o da prova. | #1421 |
| 02/12/2026 | Inbox no tablet: o painel do caso abre à direita, sem cobrir a conversa. | O dono: "No tablet, o painel do caso pode abrir à direita, sem ocupar a tela toda." | #1444 |
| 02/12/2026 | Com o campo do WhatsApp do aviso de reunião em branco, o aviso vai ao número do resumo diário. | O aviso foi ao ar em 02/12/2026 com o campo em branco: toda reunião virava só o cartão, sem o WhatsApp. | #1445 |
| 03/12/2026 | O aviso ao dono da reunião online diz que é online e traz o link da sala. | Complemento do aviso de 01/12/2026. A fonte guarda só o título desta publicação. | #1461 |
| 04/12/2026 | O aviso de "reunião agendada" ao escritório só sai com dia e hora. | O dono: "por que as reuniões estão saindo sem hora e dia marcada". O número de marcação recebia "Dia: a combinar. Horário: a combinar", e o reenvio automático repetia o aviso sem data. | #1479 |
| 04/12/2026 | Agendar só com dia e hora: saiu o botão "pedir ao escritório que combine a data". Presencial e online exigem os dois campos. | O dono: "A gente só vai fazer agendamento quando já tem a data." | #1482 |
| 04/12/2026 | O áudio enviado pela equipe também mostra a transcrição no balão do inbox. | Só o áudio do lead mostrava o texto. | #1501 |
| 08/12/2026 | Anotações na ficha do lead no CRM, as mesmas do painel do chat, editáveis dos dois lados. A gestão edita todas; cada pessoa, as suas. A nota nova sai com o nome de quem está logado. | As notas do chat não apareciam na ficha do funil. | #1534 |
| 10/12/2026 | Os três relógios do lead: "Bia respondeu em X", "1º toque humano em X" ou "esperando a pessoa há X (prazo 15 min)", que fica vermelho depois de 15 minutos, e "sem resposta há X". E o selo que avisa quando a janela de 24 horas vai fechar, com menos de 6 horas. | Itens 6 e 9 da pesquisa comercial de 10/12/2026, aprovados pelo dono. | #1552 |
| 10/12/2026 | Histórico de etapas com "de onde para onde", data e hora e quem mudou. Notas com data no cartão do lead. | Pedido do head comercial, aprovado pelo dono: "Queria o CRM registrando cada mudança de etapa com data e hora". | #1571 |
| 10/12/2026 | Busca em todas as conversas, no inbox e no funil: por nome, telefone inteiro ou 4 últimos dígitos, concurso, e palavra das mensagens dos últimos 6 meses. | Pedido do head comercial, aprovado pelo dono: achar o lead com quem a equipe conversou um tempo atrás. | #1572 |
| 10/12/2026 | Conserto da publicação anterior: a busca nova estava sem efeito na tela e voltou a funcionar junto com o histórico. | A junção de duas mudanças do mesmo dia deixou a tela com duas versões, e a da busca era ignorada. | #1573 |
| 12/12/2026 | Ligações no painel do lead: quando, por onde (celular do escritório, celular pessoal, WhatsApp de outro número) e duração. E o lembrete depois do botão Ligar: "Você clicou em Ligar às HH:MM — marque se ele atendeu". | O dono, em 12/12/2026, sobre as ligações feitas fora do WhatsApp oficial: "Quero sim". | #1592 |
| 14/12/2026 | O evento da reunião na agenda diz quem a marcou ("Marcada por <nome>"). | O dono: "Quero que a mensagem de marcação da reunião mostre quem foi o atendente que marcou". | #1597 |
| 15/12/2026 | Contra a lentidão: a contagem de leads por concurso do inbox passa a valer por 2 minutos, em vez de ser refeita a cada atualização da tela. A verificação do contrato assinado sem venda passa de 5 em 5 para de 15 em 15 minutos. | A contagem lia a tabela inteira a cada poucos segundos, em cada aba aberta. A explicação é da anotação do código; o histórico guarda só o título. | #1622 |
| 16/12/2026 | Na agenda, o nome de quem marcou e o do especialista aparecem no evento, também nas reuniões por vir marcadas antes de 14/12/2026. Ninguém é avisado dessa correção. | Completa a mudança de 14/12/2026 (#1597): faltavam o nome do especialista e as reuniões marcadas antes. | #1635 |
| 16/12/2026 | Antes de responder um lead que outra pessoa da equipe respondeu nos últimos 15 minutos, o inbox pergunta: "Fulano respondeu este lead há X min. Enviar mesmo assim?". E o botão "PDF da conversa" deixou de cobrir a primeira anotação. | Duas pessoas respondiam o mesmo lead sem saber uma da outra. | #1639 |

**Estado atual.** O dono é avisado de toda reunião marcada, por cartão e por WhatsApp, com o link da sala quando é online. Nenhum aviso de reunião sai sem dia e hora, e a agenda diz quem marcou. Quem faz a reunião tem o cartão "Antes da reunião". No inbox, a equipe vê os relógios do lead, o aviso de janela fechando, a transcrição dos áudios dela mesma, a busca em todas as conversas, o histórico de etapas, as anotações e o aviso de que outra pessoa acabou de responder.

Onde mora no sistema: chaves `aviso_reuniao_dono` e `aviso_reuniao_dono_numero`; relógios em `app/services/relogios_do_lead.py`; busca em `app/services/busca_conversas.py`; fontes do Assistente em `app/services/assistente_fontes.py`; documentação em `docs/areas/comercial-whatsapp-e-vendas.md` (seções de 02/12/2026 a 04/12/2026) e `docs/areas/comercial.md`.

### 5.11 Correções de 16/12/2026

As publicações do dia que tocam os temas desta seção, em ordem de hora de Brasília. A hora é a do registro da publicação, que já é gravado no horário de Brasília (as anotações internas de cada publicação usam o relógio do servidor, 3 horas à frente, e não foram usadas aqui). As quatro primeiras saíram de madrugada. Duas delas, a #1631 e a #1632, corrigem o que a auditoria dos anúncios do Maranhão mostrou; o dono aprovou essas correções em 15/12/2026.

1. **00h34, #1631. Auditoria do Maranhão: as regras que deixaram lead sem contato.** Nove grupos de consertos, cada um com a sua chave, sem texto novo ao lead: o toque da noite sai às 8h e a cadência enxerga além da lista recente; o "Olá" vazio não cala a cadência; o lead com gente vira cartão em 5 minutos úteis; o formulário não apaga a conversa e o qualificado não é arquivado; a reativação ganha nome, pula bloqueado e segue até 28/12/2026; a despedida sai sem as 5 estrelas; o preço em áudio leva a "Proposta apresentada"; os rótulos do cartão foram corrigidos; a sigla solta é reconhecida.
2. **00h44, #1632. Bia: lista antes do formulário, concurso pelo anúncio, preço que aciona o especialista, pago antes e conta pela banca.** Cinco regras aprovadas pelo dono em 15/12/2026, cada uma com a sua chave. A publicação registra o que a auditoria achou: o formulário travou 12 de 17 leads, a lista prometida no anúncio foi segurada, PM MA virou PM MT, a conta saiu "mais 1" numa conversa e "mais 2" em outra, e duas perguntas sobre dinheiro ficaram sem resposta ou sem acionar ninguém.
3. **00h46, #1633. Gerente: prévia do plano do dia antes das 8h.** A prévia aparece só na tela e não grava nada.
4. **01h47, #1634. Bia: trava do fato inventado, toque de 4 horas no contexto e plano do dia em cartão compacto.** A trava nasceu ligada. O toque que não sai para quem espera a equipe nasceu ligado. O toque que pede só a informação que falta nasceu desligado, até o dono aprovar os três textos.
5. **08h57, #1635. Nutrição dos 30 dias pelo lead e nome de quem marcou na agenda.** O relógio dos 30 dias passa a ser a última fala do lead. Na agenda, entram o nome de quem marcou e o do especialista.
6. **11h04, #1636. Carteira do Bruno, segunda rodada.** As 455 conversas que seguiam no nome da conta inativa foram divididas meio a meio entre a Isabella e o Alan.
7. **11h51, #1639. Inbox: aviso de outra pessoa no lead e botão do PDF.** O inbox pergunta antes de enviar quando outra pessoa respondeu nos últimos 15 minutos, e o chamado da espera se fecha quando alguém responde, inclusive pelo celular.
8. **18h06, #1638. Carteira do Guilherme.** As 248 conversas no nome da conta inativa (192 em aberto) foram divididas meio a meio entre a Isabella e o Alan.
9. **18h29, #1644. Listas do Maranhão com as questões de tese fraca.** PC MA Investigador a 14 questões, pelo caderno e gabarito preliminar oficiais de 11/12/2026; Delegado a 9; CBM MA a 7 e 7; TCE-MA com o cargo 14.
10. **18h51, #1645. Listas dos outros concursos.** Saem as 8 anuladas do TJSC Técnico e entram questões novas em sete concursos. A PM SP 2026 fica de fora, para decisão do dono.
11. **19h23, #1646. Plano do dia: quem ficou sem resposta de gente entra na frente.** O lead que escreveu e não teve resposta de uma pessoa, ou que espera a especialista prometida, vai ao topo do plano das 8h com o selo "Ficou sem resposta".
12. **19h41, #1647. A régua conferida no edital e o "+2" da prova de certo ou errado.** A conta da Bia soma 2 vezes o peso por questão errada nos sete concursos marcados, e as réguas vazias foram completadas pelos editais.

Três observações sobre o que ficou de fora desta seção. Primeiro, as publicações só de teste e de documentação não foram listadas, porque não mudam nada para o lead nem para a equipe. Segundo, as publicações de blog, redes sociais, vídeo, tráfego pago, financeiro, Jurídico, páginas de anúncio e as rodadas do Radar que só atualizaram datas e fichas de concurso (sem mexer em régua nem em lista) não tocam a Bia e também não entram. Terceiro, ficaram de fora publicações do Comercial que não são de nenhum dos temas pedidos: as telas de Relatórios (#1469, #1570, #1593 e #1616), o filtro por concurso no funil (#1510), o acesso às telas da gestão e a sessão da conta desativada (#1545 e #1619), as correções das telas de vendas (#1543 e #1547) e as consultas de análise só de leitura (#1564 e #1587).

Uma observação sobre o período. O arquivo de histórico usado como fonte começa na noite de 01/12/2026 (a primeira publicação nele é das 20h20). As publicações de 01/12/2026 anteriores a essa hora foram conferidas direto no histórico do sistema: a única que toca os temas desta seção é a #1395, incluída no tema 5.2. As demais daquele dia tratam do aviso de pagamento da Meta (#1393 e #1396), de tráfego pago, de redes sociais e de documentação.

---

## 6. O que está em andamento e o que falta

Esta parte mostra o estado de 16/12/2026 à noite: o que está em construção, o que já foi publicado no dia, o que depende de decisão do dono, o que depende de cadastro e da equipe, e como o acerto vai ser medido daqui em diante.

Nada do que está "em construção" está no ar. Cada frente passa por implementação, três revisões independentes, correção dos achados e testes, e só então é publicada, fora do expediente.

### 6.1 Em construção: as correções de conversa da Bia (itens C1 a C7)

Origem: a reavaliação das 64 conversas de 16/12 (nota 5,4). O dono aprovou em 16/12 as correções dos envios automáticos e da repetição, e mandou manter as frases de venda ("No resto, eu concordo com as suas correções").

Estado: implementado e guardado no ambiente de trabalho, com 166 testes novos. Está na fase de revisão. Ainda não publicado.

| Item | O que muda para o lead | Causa encontrada no sistema | Chave |
|---|---|---|---|
| C1. Lembrete só no contexto | O lembrete "só preciso da sua nota" só sai se a Bia já pediu a nota e o caso é de prova objetiva. Nenhum lembrete sai para quem foi encerrado, não é lead ou disse que não quer. | O sistema escolhia o texto da nota sempre que a nota "faltava", sem olhar se ela tinha sido pedida nem a fase do caso. | `bia_lembrete_no_contexto` |
| C2. Formulário na hora certa | Nenhum formulário, nem lembrete dele, depois que a Bia encerrou o caso ou viu que não é lead. O formulário não sai colado numa pergunta que ainda espera resposta. | A conferência que segura o cartão do formulário não olhava encerramento nem não-lead. | `bia_form_no_contexto` |
| C3. Não perguntar de novo | Com concurso, ano, cargo, nota, fase ou questões já ditos, a Bia não pergunta de novo, nem em outra forma. | A trava antiga só pegava frases com "confirmar"; a pergunta direta ("é de qual ano, 2025 ou 2026?") passava. | `bia_sem_repergunta` |
| C4. Lista na hora e na edição certa | Lista prometida é lista enviada na mesma mensagem. O ano que o lead disse vence a etiqueta do anúncio. Sem lista daquela edição, a Bia não manda a de outra. | A frase "já vou te enviar" saía sem a lista; o formulário pendente segurava a lista; a etiqueta do anúncio vencia o ano dito. | `bia_lista_na_hora` |
| C5. Lista uma vez só | A mesma lista não é reenviada ao mesmo lead no mesmo dia, salvo se ele pedir. | A marca de "lista enviada" comparava o começo do texto letra por letra; a lista copiada pela IA não era reconhecida. | `bia_lista_uma_vez` |
| C6. Raciocínio interno não vaza | Frases em que a IA fala do próprio raciocínio ("Não: agora são 10h42, então é Bom dia") são cortadas antes de sair. | Nada conferia esse tipo de frase. | `bia_sem_autocorrecao` |
| C7. Não-lead fica em silêncio | Vendedor, robô e quem diz que não fez prova não recebem cobrança, lembrete nem formulário. | O vendedor não caía na regra de não-lead, e os envios automáticos não liam esse sinal. | `bia_nao_lead_cala` |

Pontos que a implementação acertou além do pedido, vistos nas conversas reais:

- **Dois anos ditos na mesma conversa (…8343).** Com "2025" e "2026" ditos, o sistema ficava sem edição, a lista não saía e a Bia perguntava o ano de novo. Agora vale o ano das duas últimas menções.
- **Número lido errado no que a IA recebe (…8152).** A nota "52" virava "a questão 52", e "Redação 36,75" virava a nota do lead. Os dois foram corrigidos.
- **Promessa com a lista já enviada (…1560).** A frase "Já te mando as questões" é cortada quando a lista já foi e ele não pediu de novo.
- **Lead que volta depois de dias.** Só a conversa de agora conta: quem escreve mais de 7 dias depois de um encerramento volta a ser atendido.
- **Uma regressão da primeira rodada foi corrigida antes de qualquer publicação:** o "não sei" marcado no formulário calava os lembretes da nota do funil. Agora só o "não lembro" dito na conversa cala.

Nenhuma frase fixa nova vai ao lead nessa frente. As frases de venda aprovadas passam por todas as regras novas sem serem tocadas, e há teste que confere isso.

### 6.2 Em construção: o motor do diagnóstico pelo critério do dono (itens D1 a D12)

Origem: o critério definido pelo dono em 16/12 e a conferência dos 180 diagnósticos.

Estado: o plano está pronto. A etapa 1 (a conta e o registro) está implementada e guardada no ambiente de trabalho. A etapa 2 (as entradas e o fluxo) está em implementação. Depois vêm as três revisões e a correção. Ainda não publicado.

**Etapa 1: a conta e o registro (implementada, em revisão)**

| Item | O que muda | Chave |
|---|---|---|
| D4. Só mínima, ponto e lista | A linha das vagas, o último classificado e a mínima das cotas deixam de entrar na decisão. Acabam o rótulo "reserva" e o "depende das cotas". A tese fraca soma igual à forte. O "sem caso" continua indo para a revisão de uma pessoa. | `bia_so_minima_ponto_lista` |
| D3. Valor do ponto do concurso | A prova de certo ou errado passa a contar pela regra da banca: a anulada que ele errou vale 2, a em branco vale 1. Sem o valor do ponto cadastrado, a Bia não presume: passa à pessoa com o aviso "falta o valor do ponto deste concurso no Radar". A foto do boletim com a nota em pontos vence a fala. A pergunta do lead que contém "acertei" não é mais lida como resposta a "acertos ou pontos?". | `bia_ponto_do_concurso` |
| D7. Conta fechada não para | O limite de seis falas e a objeção da segunda opinião que não muda a conta (unidade, nota, cota) deixam de segurar um diagnóstico que já fechou. | `bia_conta_fechada_segue` |
| D10. Gravar cada decisão | Cada decisão, da Bia e da pessoa, fica gravada: quem decidiu, resultado, concurso, cargo, nota, unidade, de onde veio a nota, questões erradas, valor do ponto, mínima, alcance, versão da lista, se está completo e o motivo. Quando a pessoa confirma, corrige ou desqualifica, isso também fica gravado. | `bia_grava_decisao` |

**Etapa 2: as entradas e o fluxo (em implementação)**

| Item | O que muda | Chave planejada |
|---|---|---|
| D1. A conta mesmo com a equipe na conversa | Quando uma pessoa já está na conversa, a Bia faz a conta assim que houver nota e questões e entrega o resultado só para a pessoa (nota interna e aviso "conta da Bia pronta"). Nada vai ao lead. Eram 15 dos 180 casos. | `bia_conta_com_gente` |
| D2. Concurso, ano e cargo pela conversa | O que o lead disse vence o "OUTRO" do formulário e a etiqueta do anúncio. A nota de um concurso não entra na conta de outro. Havendo conflito de edição, uma pergunta só. Eram 13 casos e 3 dos 8 erros. | `bia_concurso_pela_conversa` |
| D5. Questões erradas obrigatórias | A Bia continua qualificando quando a nota já decide, mas sempre pede as questões erradas. Aproveita as que o lead disse antes do formulário. Aceita "não lembro" uma vez, com o caminho do cartão-resposta. Sem elas, o diagnóstico fica marcado "faltam as erradas" para a pessoa colher. | a definir na implementação |
| D6. Leitura da nota | A nota dita na conversa vence o "não sei" do formulário. Número solto (idade, número de questão, ano) não vira nota. A conta é refeita quando a nota ou as questões chegam depois. | a definir |
| D8. Fechar pela conversa | O diagnóstico fecha pela conversa, sem depender do formulário. | a definir |
| D9. Fora da objetiva pela fala | A fase é reconhecida pela fala (heteroidentificação, TAF e as demais) e o caso vai à pessoa sem cobrar nota. | a definir |
| D11. O que falta no Radar | Lista dos concursos anunciados sem mínima ou sem valor do ponto, para cadastro. Nenhum número é inventado. | não se aplica |
| D12. Matéria zerada e acima da mínima | Decisão do dono de 16/12: quem zerou uma matéria (ou não fez o mínimo de uma disciplina) fora da nossa lista, e quem já passa da mínima sem errar nenhuma questão da lista, qualifica e vai ao atendente, com a nossa lista de questões enviada antes da passagem. | a definir |

**Duas frases novas ao lead ficaram prontas e desligadas, à espera da aprovação do dono:**

1. **Balão do qualificado sem "reserva"** (chave `bia_balao_sem_reserva`). Hoje o balão da análise preliminar ainda diz "na pior das hipóteses no cadastro de reserva". Proposta: "…a sua pontuação chega a X e alcança a nota mínima do edital (Y): são esses pontos que melhoram a sua posição na classificação."
2. **Pergunta de errada ou em branco** (chave `bia_pergunta_branco`), para as provas de certo ou errado, em que as duas valem pontos diferentes. Proposta: "Dessas questões da lista, quais você marcou errado e quais deixou em branco?"

Enquanto estiverem desligadas, a Bia usa as frases que já existem.

### 6.3 Publicado em 16/12/2026

| Hora | O que entrou | PR |
|---|---|---|
| Madrugada | Checklist com 5 etapas e atalho para o lead que já decidiu | #1628 |
| Madrugada | Correções do modo Bia SDR (resposta automática de empresa, reembolso, "bem-vindo", pergunta da fase) | #1629 |
| Madrugada | Gerente virtual: Decisões do Casil, plano das 8h, fechamento das 18h, botões acertou e errou | #1630 |
| Madrugada | Regras da auditoria do Maranhão: follow-up da madrugada às 8h, "Olá" não desliga o follow-up, cartão de urgência em 5 minutos, formulário não apaga a nota, reativação com nome e ordem, proposta move a etapa | #1631 |
| Madrugada | Lista de questões antes do formulário, concurso pelo anúncio, três textos aprovados, conta pela regra da banca | #1632 |
| Madrugada | Prévia do plano do dia para a gestão | #1633 |
| Manhã | Trava do fato inventado, follow-up de 4h mais seguro, plano do dia em cartão compacto | #1634 |
| 9h | Nutrição dos 30 dias pelo silêncio do lead; nome de quem marcou e do especialista no evento da agenda | #1635 |
| 9h20 | Renovação semanal da chave de análise | #1637 |
| 11h50 | Aviso antes de responder um lead que outra pessoa acabou de responder; chamado de ajuda fecha quando alguém responde; botão "PDF da conversa" não cobre a anotação | #1639 |
| 19h25 | Plano do dia: quem ficou sem resposta de uma pessoa entra na frente | #1646 |

### 6.4 O plano do dia de 17/12 e os leads sem resposta

Em 16/12, 14 leads terminaram o dia esperando resposta, quase todos da equipe. Eles não entrariam sozinhos na fila do dia seguinte, por dois motivos: a Central de Follow-ups só começa a contar 24 horas depois da última fala do lead, e só pega leads da etapa Qualificado em diante.

A regra publicada às 19h25 resolve isso para todos os dias: o plano de cada vendedor, que sai às 8h, traz no topo, com o selo "Ficou sem resposta", quem escreveu e não teve resposta de uma pessoa e quem espera a especialista que a Bia prometeu. Vêm de quem espera há mais tempo para o mais recente, e até quatro vagas do plano ficam guardadas para os itens da Central. Lead sem dono é dividido entre os vendedores.

A conferir em 17/12 depois das 8h: se os leads da lista de 16/12 entraram no plano do Alan e da Isabella.

### 6.5 O que aguarda decisão ou aprovação do dono

1. **As duas frases novas do diagnóstico** descritas em 6.2 (balão sem "reserva" e pergunta de errada ou em branco).
2. **Os três textos do follow-up de 4h no contexto**, prontos e desligados (chave `bia_followup_no_contexto`):
   - Falta a nota: "Oi, {nome}! Ficou faltando só a sua nota na objetiva para eu fazer a conta do seu caso. Qual foi?"
   - Recebeu a lista e falta dizer quais errou: "Oi, {nome}! Conseguiu conferir no caderno quais daquelas questões você errou? Com isso eu já te digo se o seu caso tem chance."
   - Falta o concurso: "Oi, {nome}! Para eu te ajudar com as informações certas, me diz qual concurso você fez e em que fase está."
3. **O modelo de WhatsApp do fechamento das 18h**, usado quando o dono não falou com o número do escritório nas últimas 24 horas.
4. **Os avisos de prazo vencido** (cerca de 130 por semana) que iam para o antigo gerente e agora chegam ao cartão do dono: manter ou não.
5. **O cartão das 8h para os vendedores**, apontando para o plano de cada um: manter ou não.
6. **A trava do fato inventado publicada em 16/12 de manhã** (que barra "você tem boas chances", "garanto" e citação de lei sem base) continua ligada. As frases de venda que o dono mandou manter não são tocadas por ela. Se o dono quiser desligar também essa trava, é uma chave.

### 6.6 O que depende de cadastro e da equipe

**Cadastro no Radar (sem isso a Bia não fecha a conta desses concursos):**

- A mínima e o valor do ponto dos concursos que já têm lista e ainda não têm esses dois dados. A conferência apontou Polícia Penal RJ, CBM MA, Polícia Penal RS e DEGASE. A lista completa sai com o item D11.
- A PM MA Soldado 2026 no seletor de concurso da conversa (código PMMA2026).
- A conferência da régua do CBM MA no Radar.

**Equipe (o sistema chama, quem responde é gente):**

- Responder o cartão de urgência e o popup em até 15 minutos. A frase "a especialista fala com você agora" foi mantida pelo dono, e hoje vários leads ouviram isso sem que ninguém escrevesse.
- Nunca mandar só "Olá": a primeira mensagem já leva a nota, a lista ou a resposta.
- Proposta sempre por escrito, com o parcelamento.
- Toda conversa termina com dia e hora marcados.
- Toda ligação registrada no painel do lead, e toda reunião marcada pelo botão do sistema (é o que dispara o aviso ao dono).
- Desconto só pelo botão "Pedir ao Casil".
- Antes de responder um lead que outra pessoa acabou de responder, ler o que foi dito: o sistema agora avisa.

**Do dono:**

- O WhatsApp do dono preenchido em Ajustes, no campo "WhatsApp do dono para o aviso de reunião", que também serve ao fechamento das 18h.

### 6.7 Como o acerto vai ser medido daqui em diante

1. **Nota do atendimento a cada dois ou três dias.** A mesma régua de 14/12 e 16/12, com uma mudança: as frases de venda que o dono mandou manter deixam de contar como erro, para a nota refletir as regras dele. Meta: média acima de 8 e nenhuma conversa abaixo de 5.
2. **Acerto do diagnóstico toda semana.** Com a gravação de cada decisão (item D10), a comparação entre o veredito da Bia e o da pessoa passa a sair do próprio sistema, por concurso e por motivo. Hoje esse número só existe por conferência manual: 92% em 180 casos.
3. **Quanto a Bia fecha sozinha.** Hoje 39% de todos os diagnósticos e 49% dos de prova objetiva. A conferência mostrou que dava para decidir em 56 dos 85 casos em que ela parou.
4. **Tempo até uma pessoa decidir o que vai para manual.** Hoje a mediana é de 2 horas, e em um quarto dos casos passa de 18 horas.
5. **Leads sem resposta no fim do dia.** Em 16/12 foram 14. O plano do dia seguinte passa a trazê-los no topo, e o fechamento das 18h mostra a contagem.

### 6.8 O que vem depois

- Publicar as duas frentes em construção, fora do expediente, depois da revisão e dos testes.
- Reavaliar as conversas da Bia dois dias depois da publicação e comparar com 5,4.
- Transformar a página Indicadores na página Gerência, no visual aprovado pelo dono em 15/12, com o seletor de período igual ao de Relatórios.
- Continuar o desenvolvimento do modo Bia SDR, que só entra no ar quando estiver pronto, por decisão do dono.
