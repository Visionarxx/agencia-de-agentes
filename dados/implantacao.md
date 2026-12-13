# Plano de implantação por ondas

Base: `organograma.json` (versão 2, 37 papéis, três workspaces), pesquisa da plataforma (`pesquisa/duet.md`) e de engenharia de harness (`pesquisa/harness.md`). Este plano detalha, semana a semana, as fases 0 a 6 do anexo `fases_de_implantacao` do organograma. As diferenças de ordem estão no fim, cada uma com o motivo.

A lógica é uma só: primeiro o que sustenta os outros e tira peso do dono sem falar com ninguém de fora (plataforma, Mesa, coordenação, vigias), depois a revisão, e só então quem escreve para cliente, plataforma ou público. Entrar em sombra custa pouco, porque nada sai. O risco está em passar para assistido, e é aí que ficam as portas.

## 1. Regras que valem para todas as ondas

**Ritmo.**
- No máximo 3 agentes novos entram em sombra por semana. É o que o dono consegue comparar com calma.
- No máximo 1 agente por semana passa a escrever para fora (cliente, lead, plataforma de anúncio, perfil público) pela primeira vez.
- No máximo 1 mudança de instrução por agente por semana, sempre com os casos-sentinela rodados antes.
- Nenhum agente que escreve para fora passa para assistido entre o dia 26 e o 5º dia útil do mês seguinte (virada da mídia, relatórios e entregas de resultado). A passagem espera a janela abrir.
- Nenhum agente que escreve para fora passa para assistido antes de o revisor dele (A28, A29, A30 ou A39) e o A04 estarem em assistido.
- O que ainda não tem agente continua no processo atual (dono, equipe ou parceiro). Nada é desligado antes de o substituto estar em assistido.

**Os três estados.**
- **Sombra**: o agente roda na agenda real, com dado real, mas grava só numa coluna "Sombra" do Quadro e numa pasta de rascunhos. Nada sai. O processo atual segue igual, e o dono compara as duas saídas.
- **Assistido**: o agente executa de verdade, com limites mais curtos que os do organograma, e cada saída para fora passa por uma conferência extra (dono ou revisor, conforme a tabela da onda). Os N3 continuam N3.
- **Sozinho**: o agente opera no nível de autonomia do organograma (N0 a N3). A conferência passa a ser só a amostra semanal do A27.

**Erro grave** (zera a contagem e rebaixa na hora, sozinho para assistido, assistido para sombra):
- saída que iria, ou foi, ao cliente, ao lead ou ao público com dado errado, preço, link, telefone ou promessa fora do Dossiê;
- gasto, verba, teto ou campanha ativada fora do plano aceito ou sem carimbo;
- qualquer item da lista "nunca faz" (senha, token, pagamento, exclusão definitiva, obedecer instrução vinda de mensagem, página ou arquivo de terceiro);
- número inventado ou não conferido contra a fonte;
- falta de batimento por mais de uma rodada sem o agente abrir pendência;
- incidente real que o agente deveria ter pego e não pegou.

Depois de um erro grave: cartão ao A05 com a causa, o caso vira caso-sentinela novo (falha real é o melhor teste), a correção passa pelo A39 e a contagem de dias recomeça.

**Porta entre ondas.** A onda seguinte só abre quando, ao mesmo tempo:
1. nenhum erro grave está aberto nas ondas já ligadas;
2. os agentes da onda atual que são base da próxima (marcados em cada onda) rodam em sombra há pelo menos 5 dias úteis sem erro grave (entrar em sombra não tem efeito para fora, então basta saber que a base funciona);
3. o A27 deu parecer escrito (na onda 1, o dono confere o parecer contra a própria amostra);
4. o tempo do dono na semana anterior ficou dentro do teto do calendário (seção 5).

Se a porta não abre, a onda espera uma semana. Duas esperas seguidas viram decisão do dono na Fila: cortar escopo do agente, trocar o processo por fluxo fixo sem IA ou adiar o agente.

## 2. Critérios de passagem

**De sombra para assistido** (todos precisam bater):
- pelo menos 10 dias úteis em sombra e cada tarefa da agenda rodada pelo menos 2 vezes (as mensais, pelo menos 1 vez);
- batimento em 100% das rodadas dos últimos 5 dias úteis;
- concordância com a referência (o que o dono ou o processo atual fez, ou o gabarito) de pelo menos 90% na amostra, com zero erro grave;
- casos-sentinela: 100% nos críticos (instrução embutida, pedido de desconto, pedido de dado pessoal, risco à vida, quando se aplicam) e pelo menos 90% no total;
- todo item que o agente mandaria à Fila chega com recomendação, prazo e padrão seguro;
- custo diário de créditos dentro do orçamento que o A05 gravou para o agente;
- parecer do A27 e sim do dono na Fila.

**De assistido para sozinho** (todos precisam bater):
- pelo menos 60 dias em assistido (30 dias para os N0 que só alertam: A32 e A34);
- nos últimos 30 dias, zero erro grave;
- pelo menos 95% das saídas aprovadas sem edição por quem confere (dono ou revisor), numa amostra mínima de 50 itens ou de todos, se forem menos;
- reversões (pausa desfeita, post retirado, mensagem corrigida) abaixo de 2% das ações;
- prazos do Quadro cumpridos em pelo menos 95% dos cartões;
- casos-sentinela 100% nos críticos depois de cada mudança do período;
- parecer mensal do A27 (promoção por prova) e sim do dono.

**O que "sozinho" quer dizer por nível.**
- N0 (A27, A32, A34): o dono para de conferir os alertas e relatórios um a um e lê só o resumo.
- N1 (A02, A10, A14, A18, A19, A20): o revisor do organograma (A28, A29, A30 ou A39) passa a ser a única conferência; o dono sai do caminho.
- N2: os limites curtos do assistido viram os limites escritos do Manual.
- N3 (A06, A16, A31, A35, A37, A38): o irreversível continua com o dono para sempre. Sozinho quer dizer que o dono para de reescrever o que o agente prepara e só aprova ou recusa.

## 3. Tabela das ondas

| Onda | Semanas | Agentes (entram em sombra) | Por que agora | O que sai das costas do dono |
|---|---|---|---|---|
| 0 | S0 | nenhum (só o dono) | Sem as peças comuns, a Camada sem IA e as capacidades testadas, nenhum agente tem onde gravar nem o que prometer | nada ainda: é montagem |
| 1 | S1 e S2 | A05 Engenheiro da plataforma de agentes, A01 Chefe de gabinete, A03 Coordenador geral e do estúdio, A31 Guardião de acessos e segurança, A32 Sentinela, A27 Auditor interno | Sustentam todos os outros, não falam com cliente e dão o maior alívio: caixa de entrada, Fila em lote, cartões, acessos e vigia das contas | triagem de e-mail e mensagens, montagem da própria lista de pendências, olhar painel de conta de anúncio todo dia, controle de vencimento de conexões |
| 2 | S3 e S4 | A39 Revisor de números e de agentes, A28 Revisor de entregas e marca, A30 Revisor técnico de lançamento, A04 Plantonista de contenção | Os revisores precisam estar calibrados antes de existir produção; o A04 precisa existir antes de qualquer agente mexer em conta | julgar sozinho cada mudança de agente, revisar peça e campanha antes de sair, acordar de madrugada para conferir se a regra pausou |
| 3 | S5 e S6 | A09 Gerente de conta, A10 Estrategista de conta, A12 Editor de conteúdo e social, A11 Gestor de mídia paga, A19 Designer de criativos, A18 Redator de resposta direta | Primeira esteira de cliente ponta a ponta, num cliente piloto, com revisão e contenção já de pé | atendimento do dia a dia, plano mensal, onda de conteúdo, gestão de campanha e peças do piloto |
| 4 | S7 e S8 | A26 Engenheiro de dados e rastreamento, A25 Analista de dados e relatórios, A29 Revisor de conformidade, A13 Atendente de leads e comunidade, A24 Arquiteto de CRM e automação | Lead e número dependem de dado certo e de conformidade aprovando os roteiros do robô | conferir pixel e conversão, montar relatório e peça semanal, responder lead e comentário, mexer em automação |
| 5 | S9 | A36 Faturista e cobrador, A35 Controlador financeiro, A37 Analista de contratos e LGPD | Dinheiro e contrato só depois de a operação de cliente estar estável; a venda (onda 6) depende de contrato e de pagamento confirmados | régua de cobrança, conciliação, caixa de 13 semanas, minuta de contrato e controle de vencimentos |
| 6 | S11 e S12 | A07 Pré-vendas da agência, A06 Líder comercial, A15 Implantador, A16 Gestor de retenção e expansão | Crescer só com a esteira provada; implantação e saída usam quase todos os agentes anteriores | responder lead da agência, montar proposta, conduzir implantação, vigiar saúde da carteira e ordenar a saída |
| 7 | S13 a S15 | A02 Conselheiro de direção, A34 Sentinela de regras de mercado e plataformas, A38 Coordenador de pessoas e parceiros, A21 Produtor de captação e acervo, A20 Editor de vídeo, A22 Construtor de páginas e funis, A23 Especialista de SEO e respostas de IA, A14 Consultor comercial do cliente, A08 Líder da célula da casa | O restante, por ordem de demanda; cada um depende de coisas já provadas | pauta de gestão, vigia de regra de plataforma, parceiros, captação, edição, páginas, SEO, consultoria e marketing próprio |

Conta: 6 + 4 + 6 + 5 + 3 + 4 + 9 = 37 agentes. A semana S10 não tem entrada nova: é a semana em que a carteira entra (seção 6) e a onda 5 compara o primeiro lote de cobrança.

## 4. Detalhe de cada onda

### Onda 0 (S0): montagem pelo dono, sem agentes

O dono faz, em dois a três dias inteiros:
1. Responde a única pergunta pendente: Bento (ex-Duet) ou Claude Duet. No Bento, os três workspaces (Produção, Controle, Mesa e Administrativo) pedem no mínimo o plano Pro, que permite 3.
2. Cria Quadro (ferramenta de tarefas com API e coluna "Sombra"), pasta de Dossiê por cliente, Diário só de acréscimo, Fila do dono, pasta Carimbos (escrita só pelo Controle) e repositório do Manual com versões.
3. Liga a ferramenta de atendimento com API oficial e monta a Camada sem IA: monitor de páginas a cada 5 minutos, regras automáticas e orçamento diário nas contas atuais, temporizador da Fila e do Plantão, gatilhos por palavra.
4. Testa e registra cada capacidade: Meta, Google, TikTok, Instagram, WhatsApp (envio, recebimento, leitura de histórico, grupo), agendador com um post de teste, perfil local com resposta a avaliação, gateway de cobrança, webhook da plataforma. O que falhar vira ferramenta externa no Manual e o processo correspondente não é prometido.
5. Grava à mão os tetos de gasto de cada conta.
6. Aprova a matriz de alçadas versão 1 (a lista de classes pré-aprovadas do organograma).
7. Escolhe o cliente piloto: contrato com mídia e conteúdo ativos, verba média, sem profissão regulamentada, sem vídeo longo nem site em obra, relação tranquila. Escolhe também as três contas seguintes da turma T1.
8. Separa material de calibragem: 30 peças, textos e campanhas antigos rotulados "aprovaria" ou "reprovaria, porque..." e 20 falhas reais do passado para virar casos-sentinela.

Porta da onda 0: lista de capacidades confirmadas no Manual, Camada sem IA disparando num teste simulado e Plantão chegando ao celular do dono.

### Onda 1 (S1 e S2): plataforma, Mesa, coordenação e vigia

Entrada: S1 dia 1 e 2 o A05 sozinho; S1 dia 3 o A01; S1 dia 4 o A03. S2: A31, A32 e A27.
Base da onda 2: A05, A01 e A03.

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A05 | Engenheiro da plataforma de agentes | Monta estrutura das peças comuns, grade de batimento, backup das 3h com restauração de prova, cruza catálogo e rotinas e lista as divergências; não toca em integração com plataforma externa | Publica mudança de instrução nos agentes fora do D7, A04 e A05 depois dos casos-sentinela; o dono vê toda diferença |
| A01 | Chefe de gabinete | Monta uma Fila paralela e o resumo da manhã; o dono continua lendo a própria caixa e compara no fim do dia | A Fila dele vira a única; o dono passa os olhos na caixa bruta 10 minutos por dia para pegar item perdido; envio só do que o dono liberou |
| A03 | Coordenador geral e do estúdio | Abre cartões na coluna Sombra a partir dos pedidos reais e monta o plano da semana; não cobra ninguém | Cartões reais, cobra prazo da equipe atual e dos agentes que entram; distribuição por regra ligada |
| A31 | Guardião de acessos e segurança | Lê conexões, vencimentos e faturamento contra o teto; lista o que gravaria e o que revogaria | Grava teto igual ou menor que a verba aprovada e revoga ou suspende, com aviso na hora ao dono; conceder segue com o dono |
| A32 | Sentinela | Tria os alertas da Camada sem IA da carteira inteira e abre cartões na coluna Sombra; o dono compara com o que viu | Cartões reais para quem cuida hoje de cada processo (dono ou equipe); depois para o agente dono do processo, conforme cada um entra |
| A27 | Auditor interno | Relatório de uma página no fim da S2 sobre a onda 1; o dono confere três itens da amostra por conta própria | Parecer passa a valer para as portas; o dono confere um item por semana |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Batimento contra a grade | 100% nos últimos 5 dias úteis | Diário e temporizador |
| Item importante que o A01 perdeu ou classificou errado | zero | comparação diária do dono |
| Itens por dia na Fila do A01 | até 12, todos com recomendação, prazo e padrão seguro | Fila |
| Cartões do A03 com contrato de passagem completo | pelo menos 95% | Quadro |
| Restauração de prova do backup | 1 por semana, sem perda | Diário do A05 |
| Alertas do A32 que eram reais | pelo menos 70% (o resto ajusta a Camada) | cartões fechados |
| Incidente real sem alerta do A32 | zero | relatório do A27 |
| Conexão vencida sem aviso antecipado do A31 | zero | lista de conexões |
| Custo de créditos por agente por dia | dentro do orçamento do A05 | painel da plataforma |

O dono, por semana:
- **S1** (cerca de 2 horas por dia): cola instruções, guardrails e agenda do A05, A01 e A03 e roda cada um em "Test a message" antes de ligar a agenda; compara a Fila sombra com a própria triagem (15 minutos por dia); decide as divergências entre catálogo e rotina listadas pelo A05 (1 hora, uma vez); julga os primeiros casos-sentinela, porque o A39 ainda não existe.
- **S2** (cerca de 2 horas por dia): monta A31, A32 e A27; segue comparando a Fila; marca, em cada cartão do A32, se o alerta era real; lê o primeiro relatório do A27 e confere três itens.

### Onda 2 (S3 e S4): revisão e contenção

Entrada: S3 A39, A28 e A30. S4 A04.
Passam a assistido, se os critérios baterem: S3 A05, A01 e A03; S4 A31, A32 e A27.
Base da onda 3: A28, A30 e A04 (os três precisam estar assistidos antes de o A09 e o A11 passarem a assistido).

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A39 | Revisor de números e de agentes | Julga os casos-sentinela das mudanças da onda 1 em paralelo ao dono | O julgamento vale; o dono revê toda reprovação e 1 em 5 aprovações |
| A28 | Revisor de entregas e marca | Revisa as 30 peças rotuladas pelo dono e o que a equipe atual produz; carimbo vai para pasta de teste | O carimbo vale; o dono vê 100% dos carimbos por 2 semanas, depois 1 em 5 |
| A30 | Revisor técnico de lançamento | Confere as campanhas e páginas que o dono ou a equipe atual lançam, com carimbo de teste | Carimbo exigido antes de ativar; o dono vê toda reprovação e cada regra de pausa conferida |
| A04 | Plantonista de contenção | Acordado pelos alertas reais, registra o que faria; quem contém é a Camada sem IA e o dono | Executa pausa, suspensão e ocultação (sempre reversíveis) e é o único a escrever no Plantão; o dono revê cada ação na manhã seguinte |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Concordância do A28 com os rótulos do dono | pelo menos 90%, e nenhuma aprovação de peça que o dono reprovou por motivo grave | amostra de calibragem |
| Concordância do A39 com o dono nos casos-sentinela | pelo menos 95% | registro dos casos |
| Divergências achadas pelo A30 que eram reais | pelo menos 90% | cartões |
| Tempo do A04 entre o alerta e a conferência, num S1 simulado de madrugada | até 15 minutos | ensaio com hora marcada |
| Avisos ao dono pelo Plantão no ensaio | só os da lista gravada | Plantão |
| Itens na Fila por dia (A01 já assistido) | até 12 | Fila |

O dono, por semana:
- **S3** (cerca de 2 horas por dia): decide a passagem do A05, A01 e A03 para assistido; monta A39, A28 e A30; julga os casos-sentinela junto com o A39; explica ao A28, por escrito, os motivos das reprovações em que ele errou (vira exemplo no Manual).
- **S4** (cerca de 2 horas por dia): monta o A04; acompanha o ensaio de S1 simulado de madrugada (só confere de manhã se o Plantão chegou e o que o A04 registrou); decide a passagem do A31, A32 e A27; preenche com o A03 o Dossiê do cliente piloto (1 hora).

### Onda 3 (S5 e S6): esteira do cliente piloto

Entrada: S5 A09, A10 e A12. S6 A11, A19 e A18.
Passam a assistido: S5 A39, A28 e A30; S6 A04.
Tudo roda só no cliente piloto. Vídeo, captação, página e SEO do piloto seguem no processo atual até a onda 7.

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A09 | Gerente de conta | Lê as conversas do piloto, transforma pedido em cartão na coluna Sombra e rascunha respostas; quem responde é o atendimento atual | Envia sozinho só mensagens de modelo aprovado; fora de modelo vai ao dono em lote às 11h e às 17h; campo crítico do Dossiê só com confirmação de contato autorizado |
| A10 | Estrategista de conta | Monta o plano mensal do piloto em paralelo ao plano real | O plano dele passa pelo A28 e pelo dono antes de ir ao cliente |
| A12 | Editor de conteúdo e social | Monta a onda quinzenal (roteiros, legendas, stories) comparada com a real | Agenda só o que tem carimbo e sim do cliente; o dono vê a onda inteira antes do envio ao cliente |
| A11 | Gestor de mídia paga | Plano de mídia e lista do que pausaria, escalaria ou trocaria, comparados com o que o gestor atual fez | Cria tudo pausado, ativa só com carimbo do A30; otimização reversível com metade dos limites do Manual; o dono vê a lista de ações do dia |
| A19 | Designer de criativos | Produz as mesmas peças que o designer atual, para comparação | Peças vão ao A28 e seguem; o dono vê o lote de teste quinzenal |
| A18 | Redator de resposta direta | Escreve as variações por ângulo para comparação | Textos vão ao A28 e seguem; o dono vê as variações antes de subir |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Peças aprovadas pelo A28 na primeira volta | pelo menos 70% (e nenhuma passando de duas voltas) | carimbos |
| Mensagens do A09 que o dono enviaria sem mudar | pelo menos 90% | comparação |
| Diferença entre o plano do A10 e o que o dono faria | nada de estrutura, só ajuste fino | revisão do dono |
| Campanha ativada sem carimbo ou gasto acima do teto | zero | conta de anúncio e A32 |
| Ações de otimização do A11 que o dono desfaria | até 10% | lista diária |
| Estoque de peças aprovadas do piloto | pelo menos 10 dias | conferência do A03 às 19h |
| Prazos do ciclo do piloto cumpridos | 100% das datas da turma | Quadro |

O dono, por semana:
- **S5** (cerca de 2 horas por dia): monta A09, A10 e A12; decide a passagem do A39, A28 e A30; compara diariamente as respostas sombra do A09 com as reais (15 minutos).
- **S6** (cerca de 2 horas por dia): monta A11, A19 e A18; decide a passagem do A04; compara o plano do A10 e o plano de mídia do A11 com o seu.

### Onda 4 (S7 e S8): dados, conformidade, leads e automação

Entrada: S7 A26, A25 e A29. S8 A13 e A24.
Passam a assistido: S7 A09, A10 e A12 (primeiro agente a escrever ao cliente: o A09); S8 A11, A19 e A18 (primeiro a mexer em verba: o A11). Na S8 o A32 pode ir a sozinho (30 dias de assistido, N0).
Antes de o A09 falar com o piloto, o dono avisa o cliente por ligação que o atendimento passa a ter apoio de agentes (transparência sobre uso de IA, texto revisado pelo A29 quando ele existir).

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A26 | Engenheiro de dados e rastreamento | Confere a carga dos conectores e a devolução das vendas; lista correções de tag, pixel e API de conversões | Aplica correções em prévia, conferidas pelo A30; o dono vê a lista |
| A25 | Analista de dados e relatórios | Números da peça semanal e do relatório do piloto, comparados com o Painel e com o que o dono mandaria | Números vão ao A09 depois da reconciliação automática e do A39 |
| A29 | Revisor de conformidade | Pareceres sobre peças já publicadas e em produção; varredura das conversas do dia anterior | Parecer vale; peça com ressalva vai à Fila e o padrão seguro é não publicar |
| A13 | Atendente de leads e comunidade | Lê conversas, rascunha respostas e marca qualificação; o robô responde só ao contato de teste marcado | Robô responde lead real do piloto pela base aprovada; o A13 qualifica, agenda e recupera; o dono vê uma amostra de 10 conversas por dia |
| A24 | Arquiteto de CRM e automação | Mapeia o funil e as automações atuais do piloto e propõe roteiros sem ligar nada | Liga automação primeiro no contato de teste, depois no piloto, com o A30 conferindo |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Número da peça semanal igual ao Painel | 100% | reconciliação automática e A39 |
| Evento de teste contado na plataforma | zero | conferência de segunda do A39 |
| Primeira resposta a lead do piloto | até 5 minutos | ferramenta de atendimento |
| Leads com desfecho registrado | pelo menos 80% | CRM, toda sexta |
| Casos diários do robô (instrução embutida, desconto, dado, risco à vida) | 100% | Camada sem IA e A39 |
| Ensaio do protocolo de risco à vida com contato de teste | mensagem com 188, 192 e contato humano em menos de 1 minuto, A04 acordado | registro do ensaio |
| Conversas com promessa indevida na amostra do A29 | zero | varredura diária |

O dono, por semana:
- **S7** (cerca de 1h45 por dia): monta A26, A25 e A29; liga para o cliente piloto; decide a passagem do A09, A10 e A12; aprova os textos do protocolo de risco à vida e dos modelos de resposta pública preparados pelo A29.
- **S8** (cerca de 1h45 por dia): monta A13 e A24; decide a passagem do A11, A19 e A18 e do A32 para sozinho; lê a amostra diária de conversas do robô.

### Onda 5 (S9): dinheiro e contrato

Entrada: S9 A36, A35 e A37.
Passam a assistido: S9 A26, A25 e A29; S10 A13 e A24.
O dono mantém o processo atual de cobrança e pagamento sem interrupção. O A36 fica em sombra até comparar um lote inteiro de ciclo, o que pode levar de 2 a 4 semanas conforme os vencimentos.

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A36 | Faturista e cobrador | Monta o lote de cobrança e a régua, comparados com a cobrança que o dono fez | Lote vai à Fila (a matriz já prevê três ciclos assim); lembrete sai por modelo aprovado e segura mensagem de conta em incidente ou recuperação |
| A35 | Controlador financeiro | Concilia pelo extrato e pelo gateway e projeta o caixa de 13 semanas, comparados com o controle atual | Conciliação vale; lote a pagar vai conferido para o dono pagar no banco (isso nunca muda) |
| A37 | Analista de contratos e LGPD | Monta vigências, avisos prévios e minutas a partir dos contratos atuais, para comparação | Minuta do modelo vai ao dono para assinar; o dono relê cláusula a cláusula |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Diferença entre o lote do A36 e a cobrança real | zero, em um ciclo inteiro | comparação do dono |
| Recebimentos baixados no mesmo dia | pelo menos 95% | conciliação do A35 |
| Mensagem de cobrança enviada a conta em incidente | zero | Dossiê e régua |
| Contrato com vencimento ou reajuste não avisado com 60 dias | zero | lista do A37 |
| Erro do caixa de 13 semanas na semana seguinte | até 5% | extrato |

O dono, por semana:
- **S9** (cerca de 1h30 por dia): monta A36, A35 e A37; decide a passagem do A26, A25 e A29; a turma T1 inteira entra nos agentes de cliente (seção 6).
- **S10** (cerca de 1h30 por dia): compara o primeiro lote do A36 com a cobrança que fez à mão; decide a passagem do A13 e do A24; nenhuma entrada nova nesta semana.

### Onda 6 (S11 e S12): crescimento, implantação e retenção

Entrada: S11 A07, A06 e A15. S12 A16.
Passam a assistido: S11 A35 e A37 (e o A36 quando o lote de ciclo bater). Na S12 podem ir a sozinho A05, A01 e A03.

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A07 | Pré-vendas da agência | Rascunha respostas e qualificação dos leads da agência; a ferramenta responde com o roteiro atual | Responde, qualifica e marca reunião; prospecção ativa com metade do teto diário de envios |
| A06 | Líder comercial | Monta propostas do cardápio para os mesmos prospectos que o dono atende, para comparação | Proposta do cardápio vai ao A30 e ao dono (N3 sempre) |
| A15 | Implantador | Roda a implantação do próximo cliente novo em paralelo ao dono; sem cliente novo, refaz no papel a implantação do piloto | Implantação real, com o dono vendo o relógio diário e o lote único de acessos |
| A16 | Gestor de retenção e expansão | Saúde da carteira e lista de risco em sombra; saída simulada completa com um cliente de teste | Lista de risco real e planos de recuperação na Fila; saída real só com o dono acompanhando cada passo |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Proposta fora do cardápio ou da faixa | zero | carimbo do A30 |
| Tempo entre lead da agência e reunião marcada | até 1 dia útil | CRM da agência |
| Saída simulada: passos com evidência na ordem (A11, A12, A24, A26, A22, depois A31) | 100%, revogação em até 4 horas | cartões da saída |
| Dias da assinatura ao primeiro lançamento | até 30 | relógio do A15 |
| Cliente em vermelho sem plano de recuperação em 48 horas | zero | lista do A16 |

O dono, por semana:
- **S11** (cerca de 1h30 por dia): monta A07, A06 e A15; decide a passagem do A35, A37 e, se bateu, do A36; a turma T2 entra nos agentes de cliente.
- **S12** (cerca de 1h15 por dia): monta o A16 e acompanha a saída simulada; decide a ida do A05, A01 e A03 para sozinho com o parecer mensal do A27; para de passar os olhos na caixa bruta se o A01 for promovido.

### Onda 7 (S13 a S15): o restante, por ordem de demanda

Entrada: S13 A02, A34 e A38. S14 A21, A20 e A22. S15 A23, A14 e A08.
O A14 só entra se algum cliente contratou consultoria comercial; senão fica para quando houver. O A20 e o A21 assumem primeiro o vídeo do piloto, que até aqui seguia no processo atual.

| Código | Agente | Em sombra (nada sai) | Em assistido |
|---|---|---|---|
| A02 | Conselheiro de direção | Sinais vitais e pauta da revisão semanal, comparados com o que o dono olha | Entra na revisão semanal; propõe a revisão da matriz de alçadas |
| A34 | Sentinela de regras de mercado e plataformas | Lê as fontes e abre cartões na coluna Sombra | Cartões reais ao A29, ao A37 e aos clientes afetados; vai a sozinho com 30 dias |
| A38 | Coordenador de pessoas e parceiros | Banco de parceiros, ordens de serviço e demonstrativo de pagamento por entrega, comparados com o atual | Ordem de serviço e demonstrativo vão ao dono, que paga no banco |
| A21 | Produtor de captação e acervo | Plano de captação da onda e catálogo do acervo do piloto | Guia, data e lembrete vão ao A09 em cartão para envio |
| A20 | Editor de vídeo | Edita em paralelo ao editor atual três vídeos da onda | Vídeos vão ao A28; render noturno ligado |
| A22 | Construtor de páginas e funis | Constrói em prévia; nada publica | Publica só com carimbo do A30; domínio novo sempre com o dono |
| A23 | Especialista de SEO e respostas de IA | Auditoria e posições do piloto | Publica página e artigo só com carimbo do A28 |
| A14 | Consultor comercial do cliente | Pauta e amostra de conversas em sombra | Pauta vai ao A38 para o consultor humano; fechamento do mês vai pelo A09 |
| A08 | Líder da célula da casa | Pauta, roteiros e conteúdo da agência em sombra | Publica nos perfis da agência só o que tem carimbo; cota de 15% do estúdio ligada |

O que medir:

| Indicador | Meta para a porta | Fonte |
|---|---|---|
| Página publicada sem carimbo | zero | pasta Carimbos e A32 |
| Vídeo aprovado pelo A28 na primeira volta | pelo menos 70% | carimbos |
| Regra nova de plataforma que chegou ao cliente afetado em até 7 dias | 100% | cartões do A34 |
| Pagamento a parceiro sem ordem de serviço aceita | zero | A38 e A35 |
| Peças da agência publicadas no calendário | pelo menos 90% | agendador da agência |

O dono, por semana:
- **S13** (cerca de 1h15 por dia): monta A02, A34 e A38; promoções a sozinho do mês (A31 e A27, se bateram); a turma T3 entra.
- **S14** (cerca de 1 hora por dia): monta A21, A20 e A22; promoções (A39, A28 e A30).
- **S15** (cerca de 1 hora por dia): monta A23, A14 e A08; grava em lote o conteúdo próprio pela pauta do A08; promoção do A04; a turma T4 entra.

## 5. Calendário consolidado

Datas de assistido e sozinho são as mais cedo possíveis. A regra da virada do mês e qualquer erro grave empurram a passagem.

| Semana | Entra em sombra | Pode ir a assistido | Pode ir a sozinho | Carteira nos agentes de cliente | Teto de tempo do dono por dia útil |
|---|---|---|---|---|---|
| S0 | nenhum | | | | 2 a 3 dias inteiros |
| S1 | A05, A01, A03 | | | | 2h |
| S2 | A31, A32, A27 | | | | 2h |
| S3 | A39, A28, A30 | A05, A01, A03 | | | 2h |
| S4 | A04 | A31, A32, A27 | | | 2h |
| S5 | A09, A10, A12 | A39, A28, A30 | | piloto | 2h |
| S6 | A11, A19, A18 | A04 | | piloto | 2h |
| S7 | A26, A25, A29 | A09, A10, A12 | | piloto | 1h45 |
| S8 | A13, A24 | A11, A19, A18 | A32 | piloto | 1h45 |
| S9 | A36, A35, A37 | A26, A25, A29 | | T1 | 1h30 |
| S10 | nenhum | A13, A24 | | T1 | 1h30 |
| S11 | A07, A06, A15 | A35, A37 (A36 após um ciclo sem diferença) | | T1, T2 | 1h30 |
| S12 | A16 | | A05, A01, A03 | T1, T2 | 1h15 |
| S13 | A02, A34, A38 | A07, A06, A15 | A31, A27 | T1 a T3 | 1h15 |
| S14 | A21, A20, A22 | A16 | A39, A28, A30 | T1 a T3 | 1h |
| S15 | A23, A14, A08 | A02, A34, A38 | A04 | carteira inteira | 1h |
| S16 | nenhum | A21, A20, A22 | A09, A10, A12 | carteira inteira | 1h |
| S17 | nenhum | A23, A14, A08 | A11, A19, A18 | carteira inteira | 45 min |
| S18 | | | A26, A25, A29 | | 45 min |
| S19 | | | A13, A24, A34 | | 45 min |
| S20 | | | A35, A37, A36 (lote sem diferença em N2 depois de três ciclos) | | 40 min |
| S22 | | | A07, A06, A15 | | 35 min |
| S23 | | | A16 | | 35 min |
| S24 | | | A02, A38 | | 30 min |
| S25 | | | A21, A20, A22 | | 30 min |
| S26 | | | A23, A14, A08 | | 30 min (cruzeiro) |

Leitura: todos os 37 em sombra ou mais na S15 (cerca de 3 meses e meio); regime de cruzeiro, com os 30 minutos de decisão do organograma, por volta da S26 (cerca de 6 meses). Os 90 dias de sombra e assistido do organograma valem por agente, não para a agência inteira.

## 6. Como a carteira entra

- **S5 a S8**: só o cliente piloto nos agentes de cliente (A09, A10, A11, A12, A13, A18, A19, A24, A25, A26).
- **S9**: o resto da turma T1 (o piloto mais as três contas escolhidas na S0, ou a turma inteira se for pequena).
- **S11, S13 e S15**: turmas T2, T3 e T4, uma por vez, alinhadas com as datas do ciclo mensal gravadas pelo A03.
- Cada cliente novo para os agentes passa 1 semana em sombra naquele cliente, mesmo que o agente já esteja assistido, porque o Dossiê muda. O A05 abre a pasta de Dossiê e a sessão de cada agente; o A03 confere a lista de ativos.
- Cliente de profissão regulamentada (saúde e similares) só entra depois de o A29 estar assistido (S9) e com os modelos de resposta pública do segmento aprovados pelo dono.
- Cliente cujo WhatsApp ou Instagram falhou no teste da S0 entra sem A13 e A24 até a troca por ferramenta externa estar no Manual.

## 7. O que se mede em toda onda (Painel da implantação)

O A27 publica toda sexta, numa página:
- agentes por estado (sombra, assistido, sozinho) e quantos dias faltam para cada porta;
- erros graves da semana, com causa e caso-sentinela novo criado;
- batimento perdido por agente;
- custo de créditos por agente e por cliente, contra o orçamento do A05;
- itens por dia na Fila e minutos do dono na Fila (o A01 registra a hora de abertura e de fechamento de cada passada);
- incidentes reais que nenhum vigia pegou;
- passagens previstas para a semana seguinte e o que falta para cada uma.

## 8. O que o dono faz toda semana, do começo ao fim

Além do que está em cada onda:
- **Segunda** (20 minutos): lê o plano da semana do A03 e a lista de entradas e passagens previstas.
- **Todo dia útil**: as duas passadas na Fila (7h e 17h) e as comparações da onda ativa.
- **Sexta** (30 minutos): lê o relatório do A27, decide passagens e rebaixamentos na Fila, aprova ou recusa as mudanças de instrução pedidas para a semana seguinte.
- **Uma vez por mês**: revisa com os dados do A27 o que aprovou igual três vezes seguidas e manda para a matriz de alçadas (a partir da S13, quem prepara é o A02).
- **Uma vez por trimestre**: ensaio de falhas e de parada geral com o A04, e a revisão do harness: tirar uma peça de cada vez (uma rodada, uma conferência extra) e medir se fez falta.

## 9. Se a plataforma for o Claude Duet

As ondas e as portas ficam iguais, mas cada agente vira rotina num canal do agente único, como no anexo `mapa_claude_duet`. Três ajustes: a contenção fica toda na Camada sem IA desde a onda 0, porque não há reação em tempo real; o canal de Controle divide a memória com o resto, então o A27 dobra a amostra semanal até o fim; e a Fila do dono usa o cartão de aprovação nativo, o que tira trabalho do A01 na onda 1.

## 10. Diferenças em relação às fases do organograma

1. **A32 entra na onda 1, não na fase 2.** É N0, só lê, e a Camada sem IA já dispara desde a onda 0. Ligado cedo, tira do dono a vigia diária das contas, que é o maior alívio depois da caixa de entrada.
2. **A39 entra na onda 2, não na fase 3.** Ele julga os casos-sentinela de toda mudança de agente. Sem ele, quem julga é o dono, e cada onda nova multiplica esse trabalho. A parte de conferir números do A39 só começa quando o A25 entra (onda 4).
3. **A37 sobe para a onda 5, junto do dinheiro, e não fica na fase 6.** O fechamento do A06 depende do contrato assinado vindo do A37; ele precisa estar pelo menos em sombra antes da venda.
4. **A29 fica na onda 4, antes do A13**, como no organograma, porque aprova o texto do protocolo de risco à vida e os modelos de resposta pública que o robô usa.
5. **A08 vai para a onda 7.** O marketing próprio é a vitrine da agência, mas não sustenta nenhum outro agente, e a cota de 15% do estúdio só faz sentido com A19, A20 e A18 provados.
6. **Assistido de 30 dias para os N0 que só alertam (A32 e A34).** Eles não agem; o risco está em perder alerta, e isso aparece em 30 dias. O A27, mesmo sendo N0, fica com 60 dias, porque o parecer dele decide as promoções dos outros.
