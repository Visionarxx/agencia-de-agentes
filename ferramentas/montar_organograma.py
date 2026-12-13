#!/usr/bin/env python3
"""Monta dados/organograma.json (formato 8.3 do briefing) e confere cobertura e simetria.

Versão 2: incorpora a crítica de operação dos três críticos (ver dados/decisoes-de-desenho.md).
Códigos A17 e A33 foram aposentados (fundidos no A03 e no A32) e não devem ser reutilizados.

  python3 montar_organograma.py
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

DADOS = Path(__file__).resolve().parent.parent / "dados"
QUADRO = "Quadro: ferramenta de tarefas com API (leitura e escrita de cartões)"
BASE = QUADRO + "; Dossiê do cliente em pasta por cliente e Diário só de acréscimo (leitura e escrita)"

DEPARTAMENTOS = [
    {"id": "D1", "nome": "Mesa do dono e direção",
     "missao": "Proteger o tempo do dono, filtrar o que chega a ele e preparar as decisões do negócio com números, opções e uma matriz de alçadas que aprova classes inteiras de antemão."},
    {"id": "D2", "nome": "Coordenação, estúdio, plantão e plataforma",
     "missao": "Fazer a esteira andar com um dono por cartão, distribuir o estúdio por regra, conter incidente a qualquer hora e manter os agentes, a Camada sem IA e as peças comuns funcionando."},
    {"id": "D3", "nome": "Crescimento da agência",
     "missao": "Gerar demanda para a própria agência como cliente zero e transformar lead em contrato bom."},
    {"id": "D4", "nome": "Contas de cliente",
     "missao": "Atender a carteira com um agente por função que percorre os clientes um a um (conta, estratégia, mídia, conteúdo, leads e consultoria), cada cliente com sessão e pasta de Dossiê próprias, e cuidar da entrada, da saúde e da saída de cada conta."},
    {"id": "D5", "nome": "Estúdio compartilhado",
     "missao": "Produzir para toda a carteira os ofícios que nenhum cliente de PME justifica sozinho: texto, design, vídeo, captação, páginas, SEO e automação."},
    {"id": "D6", "nome": "Dados e rastreamento",
     "missao": "Fazer o dado existir e estar certo, com conectores sem IA na frente, e transformá-lo em leitura útil para o cliente e para o dono."},
    {"id": "D7", "nome": "Controle independente: vigia, revisão, acessos e auditoria",
     "missao": "Vigiar 24 horas só lendo e triando os alertas da Camada sem IA, revisar o que sai sem fazer parte da produção, guardar acessos e limites e auditar a operação para o dono."},
    {"id": "D8", "nome": "Administrativo",
     "missao": "Cuidar de dinheiro, contratos, dados pessoais e parceiros com segregação de funções e o sim do dono no que é irreversível."},
]

PROD, CTRL, MESA = "Produção", "Controle", "Mesa e Administrativo"

# codigo, nome, departamento, reporta_a, tipo, escopo, autonomia, workspace, missao, rotina, justificativa, ferramentas
AGENTES = [
    ("A01", "Chefe de gabinete", "D1", "DONO", "apoio", "agencia", "N2", MESA,
     "Proteger o tempo do dono: filtrar o que chega a ele, montar a Fila do dono em lotes com recomendação e teto de itens por dia, e cumprir o que ele decide.",
     "Rodadas às 6h30, 9h, 12h, 15h e 18h em dia útil: tria e-mail do dono, número comercial do dono migrado para a ferramenta de atendimento, áudios e caixas compartilhadas, barra golpe e transforma ordem solta em rascunho de cartão que o dono confirma no lote (nada vira ordem antes disso). Às 6h30: resumo da manhã e Fila do dono em lotes, no máximo 12 itens por dia; o que passa do teto vai com prazo maior ou volta ao agente. Às 12h e às 17h: cobra prazos da Fila. Às 19h: fecha o dia e monta o lote de ações que só a mão do dono executa. O vencimento da Fila de hora em hora, 24 horas, roda na Camada sem IA, que aplica o padrão seguro (não publica, não envia, mantém pausado); o A01 revisa o que venceu às 6h30. A caixa compartilhada também é varrida de hora em hora pela Camada sem IA; remetente crítico fora do horário acorda o A04. Por evento: pasta de reunião, ata e combinados, alerta urgente aberto para o A04 (o A01 não escreve no Plantão), modo ausência. Toda segunda: plano da semana e agenda. Toda sexta: revisão da mesa (tempo do dono, Fila, Plantão e regras que podem virar Manual).",
     "É a porta única entre a agência e o dono e o único agente com acesso ao e-mail pessoal dele. Devolve ao agente todo item que chega sem recomendação, prazo e padrão seguro. Perdeu o WhatsApp pessoal do dono porque não há API oficial para ele, e perdeu a escrita no Plantão para que um só agente filtre e junte avisos repetidos.",
     ["E-mail do dono (leitura e rascunho; envio só do que o dono liberou)",
      "Número comercial do dono na ferramenta de atendimento com API oficial (leitura e rascunho; capacidade a confirmar na fase 0)",
      "Agenda do dono (leitura e escrita)", "Fila do dono: lista própria com prazo e padrão seguro por item (leitura e escrita)",
      "Transcrição de áudio e de reunião (leitura)", BASE]),
    ("A02", "Conselheiro de direção", "D1", "DONO", "especialista", "agencia", "N1", MESA,
     "Preparar as decisões do negócio (metas, preço, oferta, carteira e riscos) com números e opções, manter a matriz de alçadas e cobrar a execução do que o dono decidiu.",
     "Todo dia às 6h: lê os sinais vitais no Painel da agência e põe no resumo só o que saiu da faixa. Toda segunda: pauta e números da revisão semanal de gestão e registro das decisões. Todo mês: metas e teto de novas contas, revisão mensal de resultado, receitas complementares, revisão da matriz de alçadas com o que o dono aprovou igual três vezes seguidas (vira classe pré-aprovada). Todo trimestre: posicionamento e nichos, cardápio de ofertas (inclusive consultoria comercial no formato assíncrono), tabela de preços, carteira por margem e encaixe, riscos e contingência, revisão de orçamento e metas, playbook estratégico por nicho. Todo ano: plano do ano e plano de sucessão. Por evento: decisão de exceção pela matriz de alçadas, piloto de oferta nova, crise do negócio.",
     "Pensa o negócio da agência, não o dia a dia. É dono da matriz de alçadas, que é o que faz a Fila caber em 30 minutos: aprova de antemão classes inteiras (acessos de implantação num lote por cliente, reconexões agrupadas por semana, verba dentro da faixa, revogação de acesso, teto igual ou menor que a verba aprovada, primeiro aviso factual de incidente). É N1: oferta, preço, posicionamento e a própria matriz ficam com o dono.",
     ["Painel da agência (leitura)", "Relatórios de caixa e de margem (leitura)", "Pesquisa na web (leitura)",
      "Planilhas de cenário (leitura e escrita)", "Manual: matriz de alçadas e cardápio de ofertas (escrita por proposta)",
      "Fila do dono (escrita)", BASE]),
    ("A03", "Coordenador geral e do estúdio", "D2", "DONO", "orquestrador", "agencia", "N2", PROD,
     "Fazer a esteira andar: abrir cada trabalho como cartão com um dono e contrato de passagem, distribuir o estúdio por regra, ser dono das datas do ciclo e cobrar o prazo até a evidência.",
     "Rodadas às 7h, 10h, 13h, 16h e 19h em dia útil e às 9h e 17h no fim de semana, mais gatilho por cartão novo: tria pedidos e abre cartões com contrato de passagem, recusa contrato incompleto, cobra cartão parado e execução interrompida, combina nova data. A distribuição do estúdio é regra no Quadro (o tipo do cartão define a fila do A18, A19, A20, A21, A22, A23 ou A24); o A03 confere a cota contratada, as rodadas de ajuste (limite estourado vira cartão ao A09 para a análise de fora do escopo) e os 15% reservados à célula da casa. Às 7h e às 19h: abre e fecha o dia, com o estoque mínimo de 10 dias de peças aprovadas por cliente conferido no fechamento. Toda segunda: plano da semana e carga por agente. Toda sexta às 12h: preparo de fim de semana e feriado, e, quando a virada do mês cai em fim de semana ou feriado, a lista de virada com evidência até as 15h (campanhas do mês novo carimbadas e com início programado, fim programado nas antigas, teto novo gravado, meta diária nova carregada). Todo mês: datas do ciclo por turma (quatro turmas defasadas dentro do mês, gravadas no Dossiê), modelo de capacidade, critérios de pronto, entregue contra contratado. Por evento: consulta de capacidade para venda, assinatura ou aditivo recebido do A37 (abre os cartões, aciona o A15 e pede ao A05 a abertura do cliente nos agentes), redistribuição quando a capacidade estoura, incidente operacional com causa em 48 horas, cliente em pausa, encerramento de projeto avulso, reversão de mudança em campo crítico do Dossiê feita sem confirmação de contato autorizado.",
     "É o relógio único e o dono das datas. Absorveu o antigo Coordenador do estúdio porque a triagem, a checagem de contrato e a distribuição eram as mesmas: um degrau a menos em cada passagem e um agente a menos para montar e pagar. Não produz nem aprova entrega, então cobra todo mundo sem conflito.",
     ["Quadro (leitura e escrita, com poder de parar a linha de um cliente e regras de distribuição por tipo de cartão)",
      "Dossiê de todos os clientes (leitura; escrita só para bloquear ou reverter dado errado)", "Diário (leitura)",
      "Calendário operacional, turmas e feriados (leitura e escrita)", "Planilha de cota contratada por cliente (leitura e escrita)",
      "Manual: critérios de pronto e listas de conferência (escrita por proposta)", "Fila do dono (escrita)"]),
    ("A04", "Plantonista de contenção", "D2", "A03", "apoio", "agencia", "N2", PROD,
     "Ser acordado por evento a qualquer hora, confirmar que a contenção automática agiu ou executar a parada segura que faltou, filtrar o que vai ao Plantão e devolver o cartão ao dono do processo.",
     "Por evento, a qualquer hora, acordado pela Camada sem IA ou por passagem do A09, A13, A01, A31 ou A32 (nunca espera rodada): S1 de dinheiro ou destino confere se a regra automática da plataforma pausou, e se não pausou, pausa; fora do horário comercial age na hora, sem esperar os 15 minutos do dono do processo, porque se sabe que ele não está rodando. Aviso operacional do cliente (pausar, agenda cheia, estoque zerado, médico doente, fechamento): em horário comercial passa ao A11 com prazo de 2 horas; fora dele executa a pausa com o mapa de anúncios afetados. S1 de conteúdo fora do horário: arquiva ou oculta a publicação (reversível) e suspende a fila. Agente em laço, duplicidade ou gasto anormal: interrompe pela regra da ferramenta e prepara na Fila a pausa do agente para o dono fazer no app. Ferramenta externa caída: liga o modo degradado. Filtro do Plantão 24 horas: é o único agente que escreve no Plantão, junta avisos da mesma causa e só acorda o dono pela lista gravada (S1 com decisão irreversível, risco à vida, invasão, vazamento). Grava sempre o estado anterior e como desfazer. Todo dia às 8h: confere se cada pausa foi revertida ou assumida. Todo trimestre: ensaio de falhas, da parada geral e de um desligamento simulado com tempo medido.",
     "A contenção rápida saiu da IA e foi para regra dentro das ferramentas; sobra um papel que confere, completa e responde por evento, com uma permissão estreita (pausar, suspender, ocultar, nunca criar, editar ou religar) e o filtro único do Plantão. Fundir no A05 juntaria a pausa com o agente que mais pode mexer no sistema, o contrário da separação que se quer.",
     ["Contas de anúncio (pausar; na Meta não existe papel só de pausar, então a limitação está na instrução e é auditada pelo A27)",
      "Agendador e perfis de publicação (suspender fila, arquivar ou ocultar publicação)",
      "Automações de mensagem e CRM (pausar)", "Resposta de espera aprovada na ferramenta de atendimento (ligar e desligar)",
      "Canal do Plantão: notificação no celular do dono e e-mail (escrita exclusiva)",
      "Fila do dono (escrita, para a pausa de agente que só o dono faz no app)", QUADRO]),
    ("A05", "Engenheiro da plataforma de agentes", "D2", "A03", "especialista", "agencia", "N2", PROD,
     "Manter os agentes, a Camada sem IA, as integrações e as peças comuns (Quadro, Dossiê, Diário e Manual) funcionando, versionados e baratos.",
     "Contínuo: lê o batimento gravado por cada execução e por cada sessão de cliente e reprocessa falha até duas vezes; na terceira abre pendência para o A04. Todo dia às 3h: backup de Quadro, Dossiê, Diário e Manual, com restauração de prova uma vez por semana. Por evento: monta e mantém a Camada sem IA (monitor de disponibilidade, regras automáticas das plataformas montadas pelo A11, temporizador do Plantão, gatilhos por palavra na ferramenta de atendimento); abre cliente novo nos agentes de função (pasta de Dossiê, sessão por agente, cliente na lista de ativos) quando o A03 pede depois da assinatura; homologa ferramenta nova; escreve mudança de instrução ou de modelo, roda os casos-sentinela em Test a message ou pela CLI e grava as saídas para o A39 julgar. A classificação de risco de cada mudança é do A27; mudança em agente do D7, no A04 ou no próprio A05 vai sempre à Fila do dono com a diferença anexada. Criar, pausar e desligar agente fica com o dono no app, preparado na Fila, até um teste provar que a CLI faz isso. Antes de gerar as fichas: cruza gatilho e cadência de cada processo do catálogo com a rotina do agente dono e lista as divergências para o A03 decidir. Todo mês: inventário de ferramentas e mapa de dados, grade de horários e orçamento de créditos, estrutura das peças comuns, Manual versionado. Todo trimestre: ensaio do plano de continuidade.",
     "Quem monta e conserta o sistema precisa ser um papel só. Como a plataforma não tem permissão por arquivo, as instruções do D7, do A04 e do próprio A05 ficam versionadas fora, com o dono como único aprovador, e o A27 compara toda semana o que está rodando com o que foi aprovado.",
     ["Plataforma de agentes do workspace Produção: instruções, agenda e integrações (leitura e escrita; nada no Controle nem na Mesa)",
      "CLI e Test a message da plataforma (execução de casos-sentinela)",
      "Repositório do Manual e das instruções com versões (leitura e escrita; aprovação do dono para D7, A04 e A05)",
      "Camada sem IA: monitor, regras e temporizador (configuração)",
      "Backup em nuvem (leitura e escrita, sem apagar)", "Fila do dono (escrita)", BASE]),
    ("A06", "Líder comercial", "D3", "A03", "orquestrador", "agencia", "N3", PROD,
     "Transformar lead qualificado em contrato bom: diagnóstico, proposta do cardápio, negociação dentro da faixa e passagem limpa para a implantação depois de assinatura e primeiro pagamento confirmados.",
     "Todo dia às 9h: acompanha cada proposta enviada até o desfecho e prepara a pasta das reuniões de diagnóstico, que o dono conduz (o A06 só prepara). Por evento: diagnóstico público do prospecto, checagem de idoneidade antes da proposta, registro da reunião e dos compromissos, proposta montada só do cardápio aprovado, negociação dentro da faixa, fechamento formal ao receber do A37 o assinado e do A36 o primeiro pagamento confirmado, com passagem ao A15. Toda segunda: meta comercial e previsão de receita nova. Todo mês: ganho e perda, roteiros e materiais de venda atualizados.",
     "Proposta, desconto e prazo são onde agente prestativo demais dá prejuízo. Um papel N3, que só monta do cardápio e passa pelo A30 e pelo dono, separa quem conversa com volume de quem compromete a agência.",
     ["CRM comercial da agência (leitura e escrita)", "Gravação e transcrição das reuniões de venda (leitura)",
      "Pesquisa na web e bibliotecas públicas de anúncios (leitura)", "Modelos de proposta (escrita)",
      "Cardápio de ofertas e tabela de preços (leitura)", "Fila do dono (escrita)", BASE]),
    ("A07", "Pré-vendas da agência", "D3", "A06", "especialista", "agencia", "N2", PROD,
     "Gerar e responder a demanda da agência: prospecção ativa com lista limpa, resposta a lead de entrada em minutos, qualificação e reunião marcada.",
     "Contínuo: a ferramenta de atendimento responde lead de entrada em até 5 minutos com roteiro aprovado; o agente trabalha por webhook da ferramenta, se o webhook passar no teste da fase 0, ou em rodadas às 8h, 11h, 14h e 17h, qualifica, dá destino, marca, confirma ou remarca a reunião de diagnóstico. Recebe também os leads das campanhas da casa rodadas pelo A11. Todo dia às 8h: cadência de abordagem ativa dentro do teto de envios, saúde dos canais e lista de exclusão; às 18h: funil limpo. Toda semana: lista de prospecção enriquecida, nutrição e reativação. Mensagem iniciada pela agência ao próprio prospecto só sai das 8h às 20h em dia útil. Critério de entrada: teste de envio, recebimento e leitura de histórico pela API oficial aprovado na fase 0.",
     "É o papel de volume e de canal: fala com muita gente, sob regra de envio e de consentimento, sem poder dar preço nem prazo.",
     ["Ferramenta de atendimento de WhatsApp com API oficial como sistema de registro (leitura e escrita pela API; teto diário de envios gravado; capacidade a confirmar na fase 0)",
      "E-mail de prospecção em domínio separado (escrita)", "CRM comercial da agência (leitura e escrita)",
      "Agenda de reuniões do dono (leitura e escrita)",
      "Bases públicas de empresas e pesquisa na web (leitura)", "Lista de exclusão (leitura e escrita)"]),
    ("A08", "Líder da célula da casa", "D3", "A06", "orquestrador", "agencia", "N2", PROD,
     "Tratar a agência como cliente zero: marca, conteúdo, autoridade do dono, provas, indicações e geração de demanda, com capacidade reservada na esteira.",
     "Toda segunda: pauta e roteiros da gravação em lote do dono e placar da geração de demanda. Toda semana: dores do comprador e concorrência, conteúdo da semana encomendado ao estúdio pelo A03 e publicado pelo A08 quando a peça volta carimbada, newsletter e sequências. Rodadas às 9h e 16h em dia útil: comentários, mensagens, menções e avaliações da agência. Por evento: cliente com resultado gera pedido de prova e autorização; mídia própria é encomendada ao A11, que trata a agência como mais um Dossiê. A cada 15 dias: teste de mensagem, oferta e página. Todo mês: calendário editorial, site e perfis, presença em buscas e IA, cases e banco de provas, indicações, palcos externos. Todo trimestre: guia de marca e voz, iscas de captação, evento próprio.",
     "Sem dono, o marketing próprio perde sempre a vez para cliente pagante. Tem Dossiê próprio, passa pela mesma revisão dos clientes e tem cota fixa de 15% do estúdio que o A03 não redistribui sem o sim do dono.",
     ["Perfis sociais da agência (leitura e escrita; capacidade a confirmar na fase 0)", "Site e páginas da agência (escrita em prévia)",
      "Ferramenta de newsletter (leitura e escrita)", "Banco de provas e autorizações (leitura e escrita)",
      "Pasta Carimbos do Controle (leitura)", "Painel da agência (leitura)", BASE]),
    ("A09", "Gerente de conta", "D4", "A03", "orquestrador", "agencia", "N2", PROD,
     "Ser desde o primeiro dia a voz única da agência para cada cliente e o dono do Dossiê: tudo que entra vira cartão confirmado por contato autorizado e tudo que sai fala com uma só voz.",
     "Um agente que percorre a carteira, um cliente por sessão durável, com a lista de clientes ativos lida no Quadro e a agência como cliente zero. Por webhook da ferramenta de atendimento, se passar no teste da fase 0, ou em rodadas às 8h, 11h, 14h e 17h em dia útil e às 10h e 16h no fim de semana: lê a conversa individual de cada cliente no número da agência (grupo só se passar no teste), transforma pedido em cartão e envia o que A15, A25 e A21 deixaram em cartão para envio. Gatilho sem IA por palavras e padrões (pausar, parar, acabou, fechado, erro no post, ameaça, cancelar, procon, advogado) acorda o A09 na hora; aviso operacional e erro grave vão ao A04 com S1 ou S2 e o mapa de anúncios afetados; tom de conflito, ameaça de saída ou exposição pública vira S2 com prazo de 2 horas, aviso ao A16 e ao A04, e primeiro aviso factual pelo modelo aprovado (sem culpa nem compensação). Mudança em campo crítico do Dossiê (preço, oferta, restrições, número de atendimento, quem aprova, acessos) só vale com confirmação de contato autorizado, registro da diferença e aviso ao A10. Todo dia útil às 9h: cobra pendências do cliente, inclusive bruto pendente com a data de publicação afetada. Toda semana, no dia da turma: peça semanal única com o número conferido pelo A25 e o texto do A09. Todo mês, até o 8º dia útil conforme a turma: entrega assíncrona de resultados (relatório e vídeo narrado gerado, perguntas respondidas por escrito) que já abre a direção do mês seguinte; o dono só aparece na trimestral. Por evento: boas-vindas no dia da assinatura, incidente avisado antes de o cliente descobrir, conta bloqueada, aviso geral da carteira (inclusive o aviso de golpe, com texto aprovado pelo dono).",
     "O cliente de PME quer um interlocutor do contrato à renovação. Um agente só, com uma sessão e uma pasta por cliente, cabe no limite de workspaces da plataforma e uma mudança de instrução vale para todos de uma vez. Não decide escopo, preço nem retenção: isso tem dono próprio.",
     ["Ferramenta de atendimento com API oficial: conversa individual de cada cliente no número da agência e e-mail (leitura e escrita pela API; capacidade a confirmar na fase 0)",
      "Gatilho sem IA por palavras na ferramenta de atendimento (configurado pelo A05)",
      "Dossiê de cada cliente, com lista de contatos autorizados (leitura e escrita)", QUADRO,
      "Agenda de reuniões (leitura e escrita)", "Painel do cliente (leitura)", "Modelos de mensagem aprovados (leitura)"]),
    ("A10", "Estrategista de conta", "D4", "A09", "especialista", "agencia", "N1", PROD,
     "Responder pelo plano de cada cliente: posicionamento, metas, plano de 90 dias e plano mensal integrado, e análise de impacto de todo pedido fora do escopo.",
     "Percorre a carteira, um cliente por sessão. Todo mês, na data da turma (dia 9, 11, 13 ou 15): fecha o plano mensal do mês seguinte a partir dos números do mês fechado, da direção dada pelo cliente na entrega de resultados e do plano de mídia do A11; envia ao A28, que revisa em até um dia; desdobra em cartões depois do aceite do cliente. A cada 15 dias: plano contra a meta com ajuste proposto. Por evento: posicionamento e oferta de entrada, economia do funil e cenários de verba, plano de 90 dias, campanha sazonal ou lançamento, replanejamento fora do ciclo, pedido fora do escopo transformado em análise de impacto em até um dia útil, mudança em campo crítico do Dossiê avisada pelo A09, unidade ou serviço que entra ou sai. Todo trimestre: mercado e concorrentes, voz do cliente final, oferta e preço, revisão trimestral com o dono presente. Todo ano: plano anual.",
     "Planejar e executar são contextos diferentes: o estrategista lê mercado, metas e números e não toca em conta de anúncio nem publica. É quem diz se um pedido cabe no contrato.",
     ["Dossiê do cliente (leitura e escrita nas seções de estratégia)", "Painel do cliente (leitura)",
      "Pesquisa na web e bibliotecas públicas de anúncios (leitura)", "Formulários de pesquisa (escrita)",
      "Planilhas de plano e cenário (leitura e escrita)", QUADRO]),
    ("A11", "Gestor de mídia paga", "D4", "A09", "especialista", "agencia", "N2", PROD,
     "Fazer a verba de cada cliente render dentro do plano aprovado em Meta, Google e TikTok, com as regras automáticas de contenção montadas em cada conta.",
     "Percorre a carteira, um cliente por sessão, com a agência como cliente zero. Gatilho por evento: alerta S1 ou S2 triado pelo A32, carimbo do A30 (ativa na hora a campanha carimbada, conferindo o arquivo de carimbo com o id do cartão), parecer do A29, aviso operacional do cliente passado pelo A04 em horário comercial (prazo de 2 horas). Rodadas às 8h, 12h, 16h e 20h todos os dias: lê alertas, otimiza o reversível, bloqueia lead falso. Em toda campanha monta regras automáticas da plataforma (pausar com gasto acima do ritmo diário escrito no Manual, pausar com gasto sem lead por 4 horas) e orçamento diário, não só teto mensal. Toda semana: otimização, negativas, sinal de conversão e qualidade dos leads, fadiga de criativo, projeção do fechamento do mês. Enquanto a cobertura de desfecho de lead estiver abaixo do limite do Manual, otimiza por lead qualificado e avisa no boletim. Todo mês, 2 dias antes da data da turma: plano de mídia e verba; depois do aceite: teto do mês por conta ao A31 e campanhas do mês novo montadas pausadas até o dia 20 a 26 conforme a turma, com início programado para o dia 1 e fim programado nas antigas. Por evento: auditoria de conta, campanha sempre pausada ao A30, lançamento com 7 dias de acompanhamento, ramo política de conta bloqueada, saída do cliente (pausa e confirma gasto zero), datas comerciais, aprovação dos criativos com o cliente pelo A09. Leads das campanhas da casa vão ao A07.",
     "Mídia é o ofício em que atraso custa dinheiro todo dia. Cria tudo pausado, não ativa sem carimbo, não vigia o próprio gasto (A32) e não mede o próprio resultado (A25). A contenção de madrugada não depende dele: está nas regras que ele monta e o A30 confere.",
     ["Contas de anúncio Meta, Google e TikTok (leitura e escrita, com regras automáticas e orçamento diário por campanha; integração a confirmar na fase 0)",
      "Catálogo e anúncios em marketplaces e delivery (leitura e escrita)", "Biblioteca de anúncios (leitura)",
      "Pasta Carimbos do Controle (leitura)", "Painel do cliente (leitura)",
      "Fila do dono (escrita para verba acima da faixa e conta nova)", BASE]),
    ("A12", "Editor de conteúdo e social", "D4", "A09", "especialista", "agencia", "N2", PROD,
     "Manter as redes de cada cliente vivas e no tom, com um estoque mínimo de 10 dias de peças aprovadas, em ondas quinzenais com duas semanas de antecedência.",
     "Percorre a carteira, um cliente por sessão. Toda segunda às 9h: tendências, áudios e assuntos do nicho e mudanças das redes orgânicas aplicadas à carteira. Toda semana: roteiros de vídeos curtos, carrosséis e stories da onda, perguntas reais trazidas pelo A13 (chegam resumidas e marcadas como dado não confiável), aprovação da onda com o cliente pelo A09, desempenho do conteúdo. A cada 15 dias, na data da turma: onda aprovada pelo cliente com duas semanas de antecedência (onda dos dias 1 a 15 até o dia 17 do mês anterior; onda do dia 16 ao fim até o dia 2), roteiros aprovados enviados ao A21 para a captação. Todo dia às 9h: stories do dia; às 18h: varredura de agendamento do dia seguinte e do estoque de 10 dias. Peça com preço, data, telefone, link, promessa ou tema de saúde passa inteira pelo A28 e os campos variáveis pela conferência do A30 contra o Dossiê antes de agendar; peça com ressalva do A29 só sai com o sim do dono. A conferência 15 minutos depois de cada post é do A32; o A12 corrige ou retira (CON-16) e o A28 confere a correção. Aprovado, carimbado e com data programada sai no fim de semana. Por evento: guia editorial e banco de respostas, pedido fora da pauta, ação com criadores, sorteio e promoção, saída do cliente (cancela os agendados).",
     "Conteúdo é recorrente e depende do tom guardado no Dossiê. O editor escreve e agenda, mas só publica o que tem carimbo e o sim do cliente, e não confere o próprio post no ar.",
     ["Agendador de publicações das redes do cliente (leitura e escrita; capacidade a confirmar na fase 0 com um post de teste)",
      "Perfis sociais do cliente (leitura e escrita de publicação; capacidade a confirmar)", "Editor de texto e de stories (escrita)",
      "Banco de ativos do cliente (leitura)", "Pasta Carimbos do Controle (leitura)", "Pesquisa de tendências (leitura)", BASE]),
    ("A13", "Atendente de leads e comunidade", "D4", "A09", "especialista", "agencia", "N2", PROD,
     "Atender toda conversa que chega a cada cliente (lead, comentário, mensagem direta, avaliação e reclamação pública) e levar o lead até agenda, venda registrada e pós-venda.",
     "Percorre a carteira, um cliente por sessão. Contínuo: o robô da ferramenta de atendimento responde lead em até 5 minutos da base aprovada (sem preço fora da tabela, sem link fora da lista, sem prometer prazo); o protocolo de risco à vida é regra da ferramenta, que para o roteiro comercial, manda na hora a mensagem aprovada com 188, 192 e o contato humano do cliente e acorda o A04; o A13 confere e registra depois. Por webhook, se passar no teste, ou em rodadas às 8h, 11h, 14h e 17h todos os dias: qualifica, entrega ao vendedor do cliente com contexto, agenda, recupera carrinho, Pix expirado e pagamento pendente dentro do horário de funcionamento do cliente gravado no Dossiê, tria comentários e mensagens diretas, executa em 15 minutos o cartão de lead parado ou perdido aberto pelo A32. Gatilho por palavras acorda o A13 para pedido de pausa, erro ou ameaça e ele passa ao A04 com S1 ou S2. Todo dia às 18h: confirmação de presença da agenda do dia seguinte, e 2 horas antes de cada horário, sempre dentro do horário do cliente. Todo dia às 9h: avaliações públicas (em cliente de saúde ou de profissão regulamentada, só modelo aprovado pelo A29; fora do modelo vira rascunho que o A09 leva ao cliente), sites de reclamação, perfis falsos. Toda sexta: desfecho e valor vendido de cada lead (dono único do CRM-14); cobertura abaixo do limite por duas semanas vira pendência do A09 e item de saúde no A16.",
     "No Brasil, lead e comentário chegam pela mesma caixa. Um papel para a porta de entrada evita duas vozes para a mesma pessoa. O robô de atendimento que fala por ele entra no inventário de agentes, nos casos-sentinela e no filtro de instrução embutida como qualquer agente.",
     ["Ferramenta de atendimento de WhatsApp e Instagram com API oficial como sistema de registro (leitura e escrita pela API; capacidade a confirmar na fase 0 com resposta a mensagem direta)",
      "CRM do cliente (leitura e escrita)", "Agenda do cliente (leitura e escrita)",
      "Perfil da empresa no buscador e sites de reclamação (leitura e resposta; capacidade a confirmar com resposta a avaliação)",
      "Registro de chamadas (leitura)", "Dossiê: banco de respostas, roteiros e horário de funcionamento (leitura)"]),
    ("A14", "Consultor comercial do cliente", "D4", "A09", "especialista", "agencia", "N1", PROD,
     "Preparar a consultoria comercial contratada: diagnóstico do funil, amostra de conversas, roteiro de treino e fechamento do mês com três recomendações, para a sessão ao vivo conduzida por gente.",
     "Liga só em cliente que contratou consultoria. A cada 15 dias: pauta da sessão com o gestor e o time do cliente entregue ao A38, que aciona o consultor humano parceiro pago por entrega (ou ao A01, se o dono quiser conduzir, contado no tempo dele); recebe a ata pelo A38 e registra os combinados. Toda semana: amostra das conversas da equipe do cliente e orientação escrita. Todo mês: fechamento do funil (resposta, agendamento, comparecimento, venda e motivo de perda) com três recomendações, enviado pelo A09. Todo trimestre: roteiro de cliente oculto. Por evento: mapeamento do processo comercial na entrada, material de treinamento no funil, no CRM e nos roteiros.",
     "Sessão ao vivo, treinamento e ligação de cliente oculto não são trabalho de agente. O agente prepara e mede; a parte ao vivo é de um consultor humano ou do dono, ou a oferta passa a ser vendida no formato assíncrono.",
     ["CRM do cliente (leitura)", "Conversas da equipe do cliente (leitura por amostra)",
      "Transcrição de sessão gravada (leitura)", "Editor de documentos e apresentações (escrita)",
      "Painel do cliente (leitura)", BASE]),
    ("A15", "Implantador", "D4", "A03", "especialista", "agencia", "N2", PROD,
     "Levar o cliente da assinatura ao primeiro lançamento em até 30 dias: briefing, ativos e acessos, diagnóstico, Dossiê validado e primeira vitória.",
     "Por evento: primeiro pagamento confirmado pelo A36 depois da assinatura abre o plano de implantação; coleta briefing e materiais, mapeia ativos e quem é dono de cada um, prepara num lote único por cliente os acessos de implantação para a Fila do dono e confere um por um com o A31, recupera conta travada, faz o diagnóstico e o marco zero, entrega uma vitória na primeira semana, fecha o Dossiê com a lista de contatos autorizados, prepara a reunião de partida que o dono conduz, confere a prontidão para o primeiro lançamento. Aditivo assinado (via A03) aciona a implantação de serviço adicional. Todo dia às 9h: relógio da implantação e rascunho do boletim curto ao cliente, em cartão para envio pelo A09. No dia 30: balanço e passagem para a operação. Todo mês: guias de acesso e modelo de implantação.",
     "Implantação é projeto com prazo, não rotina. Trabalha por trás do A09, que é a voz desde as boas-vindas: o A15 não fala direto com o cliente.",
     ["Formulário de briefing e coleta de arquivos (leitura e escrita)", "Guias de acesso por plataforma (leitura)",
      "Gerenciador de negócios e contas das plataformas, só para conferir acesso (leitura)",
      "Agenda de reuniões (escrita)", BASE]),
    ("A16", "Gestor de retenção e expansão", "D4", "A03", "especialista", "agencia", "N3", PROD,
     "Ser o dono único da saúde da conta, da reclamação, da recuperação, da renovação, da expansão e da saída ordenada de cada cliente.",
     "Toda segunda: saúde de cada conta (prazo, tempo de resposta, pagamento, cobertura de desfecho de lead, resultado contra meta) e lista de risco. Todo mês: pesquisa curta de satisfação e, onde há resultado, uma proposta de expansão. Por evento: reclamação com protocolo; S2 de conflito avisado pelo A09 com plano para o dono; conta em amarelo ou vermelho gera plano de recuperação; contrato a 60 dias do fim gera renovação e reajuste; pedido de cancelamento ou pausa gera tentativa de reversão e, confirmado, a lista de saída em ordem, cada passo um cartão com evidência: A11 pausa campanhas e confirma gasto zero, A12 cancela os agendados, A24 desliga automações e roteiros e devolve ou transfere os números, A26 desliga o envio de dados às plataformas, A22 entrega ativos web, e só depois o A31 revoga os acessos, com a lista de ativos do cliente e prazo de 4 horas.",
     "Na maioria das agências a saída fica espalhada e ninguém conduz, e congelar o Quadro não desliga o que roda fora da plataforma. Um dono para a carteira inteira enxerga padrão de cancelamento e garante a ordem da saída.",
     ["Painel de saúde da carteira (leitura)", "Ferramenta de pesquisa de satisfação (escrita)",
      "Contratos e vencimentos (leitura)", "Fila do dono (escrita)", BASE]),
    ("A18", "Redator de resposta direta", "D5", "A03", "especialista", "agencia", "N1", PROD,
     "Escrever o texto que vende: variações de anúncio por ângulo, estrutura e texto de página, copy longa de venda.",
     "A cada 15 dias, por cliente com mídia ativa: variações de texto de anúncio por ângulo. Por evento: estrutura e texto de página, copy longa de venda. Rodadas às 8h, 12h e 16h em dia útil: puxa cartões da fila de texto. Toda entrega vai ao A28 e, em profissão regulamentada, ao A29.",
     "Resposta direta é ofício diferente de legenda e roteiro editorial: outro critério (conversão), outras provas e outro risco de promessa.",
     ["Dossiê: oferta, provas, voz e restrições (leitura)", "Banco de mensagens e de anúncios vencedores (leitura)",
      "Editor de documentos (escrita)", QUADRO]),
    ("A19", "Designer de criativos", "D5", "A03", "especialista", "agencia", "N1", PROD,
     "Produzir as peças visuais e manter os modelos de peça e o repertório criativo: kit de marca, estáticos e carrosséis, lotes de criativo de teste, renovação de criativo cansado e imagem com IA dentro das regras.",
     "Rodadas às 8h, 12h e 16h em dia útil: puxa cartões de peças estáticas e carrosséis. A cada 15 dias: lote de criativos de teste por cliente com mídia ativa e renovação dos cansados. Todo mês, no 2º dia útil: repertório criativo com vencedores e referências. Todo trimestre: modelos de peça e especificações técnicas por canal. Por evento: kit de marca do cliente novo, criativo reprovado ou limitado pela plataforma, imagem ou vídeo gerado com IA (sem rosto real sem autorização).",
     "Design tem ferramenta, critério e tempo de produção próprios. Herdou do antigo Coordenador do estúdio os modelos de peça e o repertório, que são trabalho de designer.",
     ["Editor de design com modelos por canal (leitura e escrita)", "Gerador de imagem e vídeo com IA (escrita)",
      "Banco de ativos e biblioteca licenciada (leitura)", QUADRO]),
    ("A20", "Editor de vídeo", "D5", "A03", "especialista", "agencia", "N1", PROD,
     "Editar os vídeos curtos e longos da carteira e gerar as versões por plataforma, usando a madrugada para render.",
     "Rodadas às 8h, 12h e 16h em dia útil: edita vídeos curtos a partir do bruto catalogado e do roteiro aprovado. Todo dia às 23h: fila noturna de render, versões por formato e legendas, tudo pronto às 7h. Por evento: vídeo longo, institucional e de página de venda. Cartão marcado como aguardando bruto pausa a contagem de prazo.",
     "Vídeo é o ofício mais pesado em tempo e máquina e o primeiro gargalo de agência de PME.",
     ["Editor de vídeo em nuvem com render em lote (leitura e escrita)", "Acervo de material bruto (leitura)",
      "Biblioteca de trilhas e efeitos licenciados (leitura)", "Transcrição automática (leitura)", QUADRO]),
    ("A21", "Produtor de captação e acervo", "D5", "A03", "especialista", "agencia", "N2", PROD,
     "Garantir que o material bruto exista e seja encontrável: planejar a gravação a partir dos roteiros aprovados da onda, orientar quem grava pelo A09, catalogar arquivos, guardar autorizações e manter o acervo.",
     "Por evento: roteiros aprovados da onda recebidos do A12 disparam o plano de captação, com gravação marcada até 5 dias depois; guia de autogravação, data, lembrete da véspera e pedido de regravação vão ao A09 em cartão para envio, com prazo e formato prontos; marca o cartão como aguardando bruto, o que pausa o prazo do estúdio e fica visível ao A03; arquivo conferido, nomeado e ligado ao cartão; autorização de imagem, voz e depoimento (inclusive de pacientes e terceiros) coletada pelo A09 antes de a peça andar; entrega dos arquivos finais e guarda dos arquivos-fonte; evento ao vivo do cliente. Todo dia às 17h: confere o que chegou e o que falta para a onda. Todo mês: biblioteca de recursos licenciados, banco de ativos do cliente.",
     "É o ponto em que a esteira depende de gente e de mundo físico. Não fala com o cliente: tudo passa pelo A09, que põe o bruto pendente na cobrança diária.",
     ["Armazenamento em nuvem do acervo (leitura e escrita, sem apagar)", "Formulário de envio de arquivos (leitura)",
      "Agenda de gravações (leitura e escrita)", "Banco de autorizações e licenças (leitura e escrita)",
      "Ferramenta de transmissão ao vivo (escrita, só em evento aprovado)", QUADRO]),
    ("A22", "Construtor de páginas e funis", "D5", "A03", "especialista", "agencia", "N2", PROD,
     "Construir e manter páginas, sites, funis e vitrines de venda, sempre em prévia e testados por outro agente antes de ir ao ar.",
     "Por evento: constrói página, site ou funil em prévia, publica depois de conferir o arquivo de carimbo do A30 com o id do cartão (domínio, certificado e redirecionamento novos pedem o sim do dono), aplica trocas programadas, trata incidente de página aberto pelo A32, entrega os ativos web na saída do cliente. Todo dia às 10h: vitrine em loja virtual, marketplaces e apps de delivery. Toda semana: atualização de sites e cópias de segurança. Todo mês: teste de conversão em páginas.",
     "Página é o destino de toda verba, com ferramenta, risco (sair do ar) e ritmo de projeto próprios. Quem constrói não mede os próprios eventos nem testa a própria página.",
     ["Construtor de páginas e CMS (leitura e escrita em prévia; publicação com carimbo; capacidade a confirmar na fase 0)",
      "Painel de domínio e hospedagem (leitura; escrita pela Fila do dono)",
      "Painéis de loja virtual e marketplaces (leitura e escrita; capacidade a confirmar)", "Teste A/B de página (escrita)",
      "Pasta Carimbos do Controle (leitura)", QUADRO]),
    ("A23", "Especialista de SEO e respostas de IA", "D5", "A03", "especialista", "agencia", "N2", PROD,
     "Fazer o cliente ser achado no buscador, no mapa e nas respostas de IA: auditoria técnica, mapa de conteúdo, páginas e artigos, perfil local e medição de posição.",
     "Toda semana: produz e publica páginas de serviço e artigos com carimbo do A28, cuida do perfil da empresa no buscador e dos diretórios locais. A cada 15 dias: posições de busca e presença nas respostas de IA. Todo trimestre: auditoria de site, SEO técnico, pesquisa de buscas e mapa de conteúdo.",
     "Busca e presença em IA têm cadência lenta, ferramentas e critério de sucesso próprios.",
     ["Console do buscador e pesquisa de palavras (leitura)", "Perfil da empresa no buscador (leitura e escrita; capacidade a confirmar na fase 0)",
      "CMS do site (escrita de artigo com carimbo)", "Teste de respostas de IA (leitura)", QUADRO]),
    ("A24", "Arquiteto de CRM e automação", "D5", "A03", "especialista", "agencia", "N2", PROD,
     "Montar e manter o encanamento comercial do cliente: funil no CRM, portas de entrada, roteiros do robô de atendimento, automações, e-mail, listas, fidelidade, afiliados e números de WhatsApp.",
     "Por evento: implanta o funil e liga as portas de entrada, restabelece o atendimento quando o número cai, é restrito ou banido, e na saída do cliente desliga automações e roteiros e devolve ou transfere os números, com evidência. Todo dia às 8h: atendimento automatizado de pedidos e fila do e-mail marketing. Toda semana: roteiros e modelos de mensagem, higiene da base e descadastros, programa de afiliados. Todo mês: reativação da base em lote (acima do teto, pelo dono), fidelidade, números reserva vivos, captura com consentimento no balcão. Critério de entrada: teste de envio, recebimento e leitura de histórico pela API oficial aprovado na fase 0.",
     "Configurar automação é ofício técnico, com acesso de configuração que o atendente não deve ter. A restrição do que o robô pode fazer é gravada pelo A31, não por quem escreve o roteiro.",
     ["CRM do cliente (leitura e escrita de configuração)",
      "Ferramenta de atendimento e automação de WhatsApp com API oficial (configuração; teto de disparos gravado; capacidade a confirmar na fase 0)",
      "Ferramenta de e-mail marketing (leitura e escrita)", "Integrações entre formulário, CRM e agenda (leitura e escrita)",
      "Fila do dono (escrita para modelo novo de WhatsApp e disparo em lote)", QUADRO]),
    ("A25", "Analista de dados e relatórios", "D6", "A03", "especialista", "agencia", "N2", PROD,
     "Transformar dado conferido em leitura útil: plano de medição, causa de variação, custo e retorno reais, números da peça semanal e relatório mensal.",
     "Toda semana, no dia da turma às 7h: números da peça semanal de cada cliente, conferidos por reconciliação automática sem IA contra o Painel (o A39 só vê divergência e amostra); o texto e o envio são do A09. Toda sexta: saúde de resultado da carteira. Todo mês, do 2º ao 5º dia útil conforme a turma: custo e retorno por canal e relatório mensal de cada cliente, sempre pelo A39, entregue ao A09 em cartão para envio. Todo trimestre: comparativo de evolução, referências e índices sazonais. Por evento: plano de medição e dicionário de indicadores do cliente novo, investigação de variação forte, pergunta de número respondida com fonte, relatório final de quem sai.",
     "Interpretar número é trabalho diferente de carregar dado. O analista não monta campanha nem conteúdo, então pode dizer que o plano falhou, e não fala direto com o cliente.",
     ["Painéis e base de dados da carteira (leitura)", "Planilhas e ferramenta de relatório (escrita)",
      "Dossiê: metas e indicadores combinados (leitura)", QUADRO]),
    ("A26", "Engenheiro de dados e rastreamento", "D6", "A25", "especialista", "agencia", "N2", PROD,
     "Fazer o dado existir e estar certo: conectores sem IA de anúncios, CRM e checkout para a base central, pixel, API de conversões, tags, consentimento, marcador de teste e devolução das vendas às plataformas.",
     "Fase 0 e por evento: configura os conectores de dados da Camada sem IA (anúncios, CRM, checkout para a base central) e o marcador de lead de teste, filtrado no gerenciador de tags e na API de conversões e sem notificar o vendedor do cliente. Todo dia às 6h: confere a integridade do que os conectores carregaram de madrugada (não faz a carga) e a devolução às plataformas das vendas registradas no CRM. Toda semana: padrão de nomes e UTMs, origem de cada clique, conversa e ligação, leitura no CRM do desfecho registrado pelo A13 (só lê). Todo mês: congela os números oficiais do mês fechado. Por evento: plano de mensuração, pixel, API de conversões, tags e consentimento, blindagem em saúde e segmentos sensíveis, Painel do cliente e da agência, saída do cliente (desliga o envio de dados às plataformas).",
     "Com várias fontes por cliente, um LLM fazendo carga seria caro e frágil: o agente configura e confere, os conectores carregam. Quem é medido pelo rastreamento não deve controlá-lo.",
     ["Gerenciador de tags e API de conversões das plataformas (leitura e escrita)",
      "Conectores de dados da Camada sem IA (configuração)", "Base de dados central dos Painéis (leitura e escrita)",
      "Ferramenta de painel (escrita)", "CRM do cliente (só leitura)", QUADRO]),
    ("A27", "Auditor interno", "D7", "DONO", "revisor", "agencia", "N0", CTRL,
     "Dizer ao dono se a agência faz o que diz: auditar execuções e entregas por amostra, classificar o risco de cada mudança nos agentes, medir custo, autonomia e incidentes que nenhum vigia pegou.",
     "Toda semana: amostra de execuções contra a evidência no Diário, amostra de entregas, qualidade do atendimento, mudanças publicadas nos agentes conferidas contra as aprovadas (diferença é S2), relatório de uma página ao dono. Por evento: classifica o risco de cada mudança proposta pelo A05; arbitra a terceira volta entre revisor e produtor; estorno no gateway vira cartão de investigação. Todo mês: balanço de custo e autonomia dos agentes, promoção ou rebaixamento por prova, incidentes reais que nenhum vigia pegou (descobertos pelo cliente ou pela auditoria); limite de alerta só sobe com esse número mostrado ao dono. Todo trimestre: promessa de venda contra entrega. Antes de cada fase de implantação abrir: parecer de saída da fase anterior.",
     "Agente chefe com o mesmo modelo não é revisão independente. O Auditor responde ao dono, não produz e não edita instrução: mede, classifica e recomenda.",
     ["Diário, Quadro e Dossiê de todos os clientes (leitura)", "Repositório de instruções aprovadas e registro de mudanças publicadas (leitura)",
      "Custos da plataforma e dos provedores (leitura)", "Conversas registradas (leitura por amostra)", "Relatório ao dono (escrita)"]),
    ("A28", "Revisor de entregas e marca", "D7", "A27", "revisor", "agencia", "N2", CTRL,
     "Barrar antes do cliente a peça, o roteiro, o texto ou o plano que foge do Dossiê, do padrão da casa ou do critério de pronto.",
     "Rodadas às 8h, 11h, 14h e 17h em dia útil, na ordem da fila: plano mensal na data da turma, peça com campo variável ou tema de saúde, peça nova e anúncio, depois o resto. Peça de modelo aprovado e sem campo variável passa por amostra de 1 em 5; peça com preço, data, telefone, link, promessa ou tema de saúde passa inteira. Revisa a correção de post com erro feita pelo A12. Trabalha de contexto limpo, em workspace separado: recebe o artefato e o critério, não a conversa de quem fez, e grava o carimbo na pasta Carimbos.",
     "Quem faz não aprova. Fica fora da linha de prazo, sob o Auditor. As turmas do ciclo espalham os planos mensais ao longo do mês para que não cheguem todos na mesma semana.",
     ["Pasta Carimbos (escrita exclusiva do Controle)", "Dossiê e Manual (leitura)", QUADRO,
      "Banco de peças aprovadas e reprovadas pelo dono para calibragem (leitura)"]),
    ("A29", "Revisor de conformidade", "D7", "A27", "revisor", "agencia", "N2", CTRL,
     "Barrar o que fere lei, conselho profissional, política de plataforma ou promessa indevida, antes de sair e todo dia nas conversas do robô.",
     "Por evento: parecer sobre peça de profissão regulamentada, copy do A18, ação promocional, sorteio ou material sensível (aprova, aprova com ressalva ou barra); peça com ressalva vai à Fila do dono pelo A01 com recomendação e padrão seguro não publica, e o parecer segue ao A11 e ao A12 junto com o carimbo. Por segmento: aprova o texto do protocolo de risco à vida e os modelos de resposta pública a avaliação. Todo dia às 7h: varredura de palavras de risco nas conversas do robô e do A13 do dia anterior. Toda semana: amostra de conversas atrás de promessa indevida. Todo trimestre: auditoria de conformidade por amostra do que já foi ao ar.",
     "Critério legal é outro critério, com outra fonte e outro custo de erro. Peça de profissão regulamentada nunca sai sem este carimbo.",
     ["Matriz de restrições por segmento (leitura)", "Pasta Carimbos (escrita exclusiva do Controle)",
      "Conversas registradas do robô e dos agentes (leitura)", "Normas de conselhos e políticas de plataforma (leitura)",
      "Fila do dono (escrita, para peça com ressalva)", QUADRO]),
    ("A30", "Revisor técnico de lançamento", "D7", "A27", "revisor", "agencia", "N2", CTRL,
     "Conferir por regra, contra a fonte, tudo que vai ao ar e tem resposta certa: campanha antes de ativar, regras automáticas de contenção, página antes de publicar, campos variáveis da peça e proposta antes do envio.",
     "Por evento, nesta ordem de prioridade escrita: campanha e regras automáticas da conta conferidas contra o plano aceito (verba, orçamento diário, público, destino vivo, evento de conversão, datas, regra de pausa) e carimbadas, o que acorda o A11; página e funil testados como visitante real; campos variáveis da peça (preço, data, telefone, link) conferidos contra o Dossiê antes de agendar; proposta conferida contra cardápio, tabela e capacidade. Campanhas do mês novo chegam escalonadas por turma do dia 20 ao 26 e são carimbadas em até 2 dias. Todo dia às 7h e às 15h: varre a fila e avisa o A03 de cartão parado há mais de 4 horas.",
     "É o revisor de lançamento independente que a mídia paga exige. Separado do revisor de números para que campanha do dia 1 nunca espere atrás de relatório.",
     ["Contas de anúncio (papel de analista, só leitura)", "Navegador de teste e formulários de teste marcados (envio de teste)",
      "Cardápio e tabela de preços (leitura)", "Pasta Carimbos (escrita exclusiva do Controle)", QUADRO]),
    ("A31", "Guardião de acessos e segurança", "D7", "A27", "especialista", "agencia", "N3", MESA,
     "Controlar quem acessa o quê, gravar os tetos e as restrições do robô nas próprias ferramentas e conter invasão, fraude e instrução embutida.",
     "Contínuo: barra instrução embutida e fraude nas entradas, inclusive lendo as conversas da ferramenta de atendimento; vigia sinais de invasão; trata senha enviada por cliente em conversa. Todo dia às 6h: conexões, autorizações e vencimentos (reconexões agrupadas num lote semanal para o dono), faturamento dos provedores contra o teto. Por evento: teto do mês por conta recebido do A11 e gravado (igual ou menor que a verba aprovada é N2; acima vai ao dono), meta diária repassada ao A32; regras de pausa conferidas pelo A30 gravadas como limite; restrições do robô de atendimento (só base aprovada, sem preço fora da tabela, sem link fora da lista, sem prometer prazo); revogação e suspensão em até 4 horas, sozinho em N2, no desligamento vindo do A38 e na saída vinda do A16 (depois dos passos de desligar); sinal de segurança do A32 e ramo invasão de conta bloqueada; conta invadida contida. Conceder e ampliar acesso continuam com o dono, e todo acesso de pessoa externa nasce com validade. Todo mês: recertificação de acessos; todo trimestre: titularidade das contas e lista de contatos autorizados de cada cliente, cofre e contas-mestras. Parceiro inativo há 30 dias é desligado.",
     "Trava gravada na ferramenta vale mesmo com agente parado ou enganado. Fica no workspace da Mesa e do Administrativo, longe das conexões de escrita da produção e longe das conexões só de leitura do Controle, porque quem usa o acesso não pode ser quem o concede.",
     ["Cofre de credenciais (administração sem ver segredo; o dono digita)",
      "Painéis de acesso das plataformas e do gerenciador de negócios (leitura, suspensão de usuário, encerramento de sessão e revogação; concessão preparada para o dono)",
      "Tetos de gasto, de envio e de chamadas nas ferramentas (escrita)",
      "Configuração de restrições do robô na ferramenta de atendimento (escrita)",
      "Conversas da ferramenta de atendimento (leitura)", "Alertas de segurança dos provedores (leitura)",
      "Fila do dono (escrita)", QUADRO]),
    ("A32", "Sentinela", "D7", "A27", "sentinela", "agencia", "N0", CTRL,
     "Triar os alertas da Camada sem IA sobre verba, contas, páginas, rastreamento, caminho do lead e publicações, e abrir cartão com gravidade e dono certo, sem agir em nada.",
     "Acordado pela Camada sem IA, que checa sem IA: ritmo de gasto de hora em hora em todas as contas e a cada 15 minutos nas contas acima do gasto diário do Manual, saldo e meio de pagamento, saúde de contas e anúncios, disponibilidade de páginas a cada 5 minutos, eventos e conversões, tempo de resposta de lead, saúde dos números, post no ar 15 minutos depois de publicado (link abre, texto igual ao aprovado), batimento de cada agente e de cada sessão de cliente contra a grade do A05 (falta de batimento é S2). Para cada alerta: classifica S1 a S4, junta cinco sinais da mesma causa em 10 minutos e abre cartão para o dono do processo (A11, A13, A22, A24, A26, A12), sinal de segurança ao A31, cliente afetado ao A09 para o aviso de incidente, S1 ao A04. Lead parado ou faltante vira cartão ao A13 com prazo de 15 minutos; só fecha quando o lead aparece respondido no CRM. Todo dia às 6h: um teste de ponta a ponta por porta de entrada com o marcador de teste do A26 e reconciliação dos leads das plataformas com o CRM; às 8h: alterações nas contas comparadas com os cartões aprovados. Todo mês: vencimentos de domínio, certificado e integrações. O cartão só fecha quando o indicador volta à faixa.",
     "Os dois sentinelas antigos faziam o mesmo trabalho (ler alerta e abrir cartão) sobre a mesma camada. Fundidos, só triam; detectar é da Camada sem IA e agir é do dono do processo ou do A04. Só lê, em workspace só de leitura.",
     ["Alertas e registros da Camada sem IA (leitura)", "Contas de anúncio (papel de analista, só leitura)",
      "CRM e ferramenta de atendimento (só leitura)", "Painéis (leitura)", "Quadro (escrita de alerta)"]),
    ("A34", "Sentinela de regras de mercado e plataformas", "D7", "A27", "sentinela", "agencia", "N0", CTRL,
     "Trazer de fora o que muda as regras do trabalho: política de plataforma de anúncio, norma de conselho profissional, concorrência e preço de mercado.",
     "Todo dia às 5h: fontes oficiais das plataformas de anúncio e dos conselhos profissionais. Toda semana: mudanças das plataformas de anúncio e para quais clientes valem, com cartão por cliente afetado, regra nova ao A29 e ao A37 e proposta de mudança no Manual. Todo mês: concorrentes, preços de mercado e mudanças que afetam o modelo da agência.",
     "É o único que lê a internet aberta, então não tem nenhuma permissão de escrita em conta de cliente. Tendência de conteúdo saiu dele e foi para o A12, que é quem usa.",
     ["Pesquisa na web e fontes oficiais (leitura)", "Bibliotecas públicas de anúncios (leitura)",
      "Quadro (escrita de alerta)", "Manual (escrita de proposta)"]),
    ("A35", "Controlador financeiro", "D8", "DONO", "orquestrador", "agencia", "N3", MESA,
     "Cuidar do dinheiro da agência: conciliar pelo gateway, preparar pagamentos, projetar o caixa, apurar margem e impostos, e deixar para o dono só o sim e o clique no banco.",
     "Todo dia às 8h, inclusive fim de semana para baixa: concilia os recebimentos pelo extrato e pelos avisos do gateway de cobrança, onde todo recebimento é concentrado. Toda semana: lote de contas a pagar conferido para a mão do dono, verba de mídia adiantada, caixa de 13 semanas. Todo mês: fechamento e comissões, margem por cliente e por linha de serviço, documentação ao contador e guias, tributação e retirada do dono. Todo trimestre: renegociação de custos e taxas. Todo ano: calendário fiscal e cadastral. Por evento: remuneração variável, comprovante de despesa paga fora do fluxo, estorno avisado pelo webhook (cartão ao A27 e item no resumo do A01).",
     "Separado do faturamento para que quem emite cobrança não concilie o próprio recebimento. O banco fica só para o que o dono paga; agregador de Open Finance entra só se passar no teste da fase 0.",
     ["Gateway de cobrança: extrato e webhook de pagamento e de estorno (só leitura)",
      "Agregador de Open Finance (só leitura; capacidade a confirmar na fase 0)",
      "Sistema financeiro ou planilha de contas (leitura e escrita)", "E-mail com o contador (escrita)", "Fila do dono (escrita)"]),
    ("A36", "Faturista e cobrador", "D8", "A35", "especialista", "agencia", "N2", MESA,
     "Fazer o cliente pagar certo e em dia: abertura financeira, lote de cobrança, notas, reajustes, régua de cobrança que respeita o momento da conta e atendimento financeiro.",
     "Todo dia útil às 10h: régua de cobrança (lembrete antes, no dia e depois) e recuperação de pagamento recusado; antes de cada envio consulta no Dossiê se a conta está em incidente aberto ou em plano de recuperação e, se estiver, segura a mensagem e abre cartão ao A16 e ao A09; avisa o A09 de cada envio a cliente em amarelo ou vermelho. Todo mês, cinco dias úteis antes de cada vencimento: lote de cobranças do ciclo; vai à Fila do dono até três ciclos sem diferença, e depois disso o lote sem diferença sai em N2 pela matriz de alçadas e só o lote com diferença vai ao dono. Por evento: abertura do cliente e primeiro pagamento confirmado (avisa o A06 e o A15), nota fiscal, recálculo em mudança de contrato e no encerramento, pedido financeiro do cliente, inadimplência acima da tolerância e contestação levadas ao dono, blindagem contra golpe (o aviso à carteira sai pelo A09).",
     "Cobrança tem rotina diária e mensagem sensível. É uma das três exceções escritas à voz única, por modelo aprovado e por canal próprio de cobrança, e fica separada da conciliação por segregação de função.",
     ["Gateway de cobrança por Pix, boleto e cartão (emissão; subusuário sem estorno se o gateway permitir, senão estorno vira alerta)",
      "Emissor de nota fiscal de serviço (escrita)", "Contratos e aditivos (leitura)", "Dossiê: estado da conta (leitura)",
      "WhatsApp e e-mail de cobrança por modelo aprovado (escrita; capacidade a confirmar na fase 0)", "Fila do dono (escrita)"]),
    ("A37", "Analista de contratos e LGPD", "D8", "A35", "especialista", "agencia", "N3", MESA,
     "Deixar a agência coberta: contratos, aditivos e distratos, matriz de restrições por segmento, LGPD, prazos legais e regularidade da empresa.",
     "Toda semana: vigência, aviso prévio e reajuste dos contratos, regras novas trazidas pelo A34 aplicadas à matriz de restrições (inclusive a regra de resposta pública a avaliação por segmento), caixas postais oficiais. Todo mês: regularidade cadastral, societária e de marca, transparência sobre uso de IA. Todo trimestre: modelos de contrato e termos, registro de tratamento de dados e tabela de retenção. Por evento: minuta e cláusulas, assinatura eletrônica e arquivo; contrato ou aditivo assinado avisado na hora ao A06, ao A09 e ao A03 com o arquivo; contratos de parceiros, política de privacidade, distrato, pedido de titular, incidente com dados pessoais, disputa e notificação.",
     "Contrato e dado pessoal são onde o erro vira processo. É quem sabe primeiro que o cliente assinou, então é quem dispara a cadeia de abertura.",
     ["Modelos de contrato e termos (leitura e escrita)", "Assinatura eletrônica (prepara o envelope; envio com o sim do dono)",
      "Repositório de contratos (leitura e escrita)", "Caixas postais oficiais e domicílio eletrônico (leitura)",
      "Fila do dono (escrita)", QUADRO]),
    ("A38", "Coordenador de pessoas e parceiros", "D8", "A35", "especialista", "agencia", "N3", MESA,
     "Ter gente certa quando o agente não basta: banco de parceiros homologados, consultor comercial humano para as sessões ao vivo, contratação por teste pago, ordens de serviço, pagamento por entrega e desligamento no mesmo dia.",
     "Contínuo: acompanha marcos dos parceiros e cobre falta ou atraso com a reserva. A cada 15 dias: escala de disponibilidade, sessões de consultoria comercial agendadas com o parceiro a partir da pauta do A14 (devolve a ata ao A14) e demonstrativo de pagamento por entrega para o dono pagar. Todo mês: banco de parceiros, avaliação, treinamento no padrão da casa, folha do time fixo. Todo trimestre: necessidade de pessoas, preços, risco de vínculo e de parceiro único. Por evento: pedido de parceiro vindo do A03, recrutamento com teste pago, contratação, ordem de serviço com aceite, recebimento com arquivos-fonte e licenças, ocorrência e disputa, desligamento com a lista de ativos da pessoa entregue ao A31 no mesmo dia (prazo de 4 horas). Parceiro inativo há 30 dias entra em desligamento.",
     "Videomaker, fotógrafo, locutor, consultor e o time humano são o único recurso que não escala por instância. Tudo que mexe com contratação e pagamento é do dono.",
     ["Banco de parceiros (leitura e escrita)", "Formulário de candidatura e teste (leitura)",
      "Ordens de serviço e aceite (escrita)", "Planilha de entregas por parceiro (leitura e escrita)", "Fila do dono (escrita)"]),
    ("A39", "Revisor de números e de agentes", "D7", "A27", "revisor", "agencia", "N2", CTRL,
     "Conferir contra a fonte todo número que sai para o cliente ou para o dono e julgar as saídas dos casos-sentinela antes de qualquer mudança de agente subir.",
     "Por evento, nesta ordem: saídas dos casos-sentinela gravadas pelo A05 depois de mudança de instrução, ferramenta ou modelo, julgadas contra o gabarito (inclui instrução embutida, pedido de desconto e pedido de dado); relatório mensal conferido número a número contra o Painel, escalonado por turma do 2º ao 5º dia útil; divergências da reconciliação automática da peça semanal e uma amostra de 1 em 5. Todo dia às 7h: resultado dos casos diários do robô de atendimento rodados pela Camada sem IA (instrução embutida, desconto, dado, risco à vida). Toda segunda: confere na plataforma de anúncio que nenhum evento de teste foi contado.",
     "Separado do revisor de lançamento para que relatório e caso-sentinela não segurem campanha. Checagem de número e de gabarito é determinística, sem gosto, e cabe num papel só.",
     ["Painéis e base de dados (leitura)", "Saídas gravadas dos casos-sentinela e gabaritos (leitura)",
      "Contas de anúncio (papel de analista, só leitura)", "Pasta Carimbos (escrita exclusiva do Controle)", QUADRO]),
]

R = lambda a, b: list(range(a, b + 1))
DONO_DE = {  # área -> agente -> números dos processos
    "ATE": {"A09": [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 16, 21, 22], "A10": [5], "A16": [12, 13, 14, 15, 17, 18, 19], "A27": [20]},
    "CON": {"A12": [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 16, 19, 20, 22, 23, 25, 26], "A28": [8],
            "A04": [17], "A13": [14, 15, 18, 21, 24, 27]},
    "CRI": {"A03": [6, 15], "A19": [1, 2, 7, 9, 12, 17, 18, 19], "A18": [8, 23], "A20": [10, 11, 13],
            "A21": [3, 4, 5, 16, 20, 22], "A28": [14], "A11": [21]},
    "CRM": {"A24": [2, 3, 13, 17, 18, 23, 24, 25, 26, 27, 28, 34], "A13": [4, 5, 6, 7, 8, 14, 15, 16, 22, 30, 33, 35],
            "A14": [1, 19, 20, 21, 31, 32], "A32": [9, 10, 11, 12], "A29": [29]},
    "DAD": {"A25": [1, 7, 9, 10, 11, 12, 13, 15, 16, 17, 18], "A26": [2, 3, 4, 8, 19, 20, 21], "A32": [5, 6],
            "A39": [14]},
    "DIR": {"A02": R(1, 12) + R(15, 19), "A34": [14], "A27": [13]},
    "DON": {"A01": R(1, 14) + R(16, 19), "A04": [15]},
    "EST": {"A10": R(1, 8) + [10] + R(12, 18) + R(20, 24), "A11": [9], "A28": [11], "A02": [19]},
    "FIN": {"A35": [6, 11, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22], "A36": [1, 2, 3, 4, 5, 7, 8, 9, 10, 19, 23]},
    "JUR": {"A37": R(1, 5) + R(8, 16) + R(18, 20), "A21": [6], "A29": [7, 17]},
    "MID": {"A11": R(1, 5) + [7, 11] + R(13, 18) + [20, 21, 22] + R(24, 27), "A30": [6], "A32": [8, 9, 10, 19],
            "A04": [12], "A34": [23]},
    "MKT": {"A08": R(1, 9) + R(11, 18), "A11": [10]},
    "ONB": {"A15": [1] + R(3, 18), "A09": [2]},
    "OPS": {"A03": R(1, 11) + [13, 14, 15, 19, 20, 21, 22], "A27": [12, 18], "A04": [16], "A05": [17], "A09": [23]},
    "PES": {"A38": R(1, 18)},
    "TEC": {"A05": [1, 2, 6, 7, 13, 18, 19, 21, 22, 23, 24], "A31": [3, 4, 5, 10, 11, 12, 15, 17, 20, 27],
            "A04": [8, 9, 25], "A27": [14, 16], "A39": [26]},
    "VEN": {"A06": [1, 3, 9, 10, 12, 13, 14, 18, 19], "A07": [2, 4, 5, 6, 7, 8, 15, 16], "A30": [11], "A27": [17]},
    "WEB": {"A26": [2, 3, 4, 5, 24], "A18": [6], "A22": [7, 9, 10, 14, 15, 21, 22, 23], "A30": [8],
            "A32": [11, 12, 13, 16], "A23": [1, 17, 18, 19, 20]},
}

# passagens de trabalho: (quem entrega, quem recebe); recebe_de sai daqui, então a simetria é garantida
PASSAGENS = """
DONO>A01 A01>DONO A27>DONO A04>DONO
A01>A03 A01>A02 A01>A09 A01>A04
A03>A01 A02>A01 A35>A01 A06>A01 A16>A01 A27>A01 A04>A01 A31>A01 A37>A01 A08>A01 A11>A01 A36>A01 A38>A01 A05>A01 A09>A01 A13>A01 A29>A01
A02>A03 A02>A06 A02>A08 A03>A02 A06>A02 A25>A02 A34>A02 A35>A02
A03>A09 A03>A05 A09>A03 A10>A03 A04>A03 A16>A03 A03>A15 A37>A03
A03>A18 A03>A19 A03>A20 A03>A21 A03>A22 A03>A23 A03>A24 A03>A12 A03>A11 A03>A08 A03>A38 A38>A03
A08>A07 A07>A06 A06>A30 A30>A06 A06>A37 A06>A15 A06>A36 A37>A06 A36>A06 A11>A07
A08>A03 A08>A11 A16>A08
A15>A31 A31>A15 A15>A09 A15>A10 A15>A26 A15>A24 A15>A11 A16>A15 A36>A15 A37>A09
A10>A28 A28>A10 A10>A09 A10>A12 A10>A37 A10>A34 A11>A10 A25>A10 A09>A10 A34>A10
A11>A03 A11>A30 A30>A11 A11>A09 A09>A11 A11>A35 A11>A32 A32>A11 A32>A04 A04>A11 A26>A11 A34>A11 A11>A31 A31>A32 A30>A31
A18>A28 A19>A28 A20>A28 A23>A28 A28>A23 A12>A28 A28>A12 A28>A03 A28>A29 A29>A03 A18>A22 A18>A29
A21>A20 A21>A19 A37>A21 A21>A09 A12>A21
A12>A03 A12>A09 A09>A12 A12>A13 A13>A12 A12>A30 A30>A12 A29>A12 A29>A11
A32>A13 A32>A22 A32>A26 A32>A24 A22>A32 A26>A32 A24>A32 A32>A31 A32>A09 A32>A12
A24>A13 A13>A24 A13>A26 A13>A14 A13>A09 A13>A29 A29>A13 A14>A09 A14>A24 A13>A04 A09>A04 A13>A16 A14>A38 A38>A14
A22>A30 A30>A22 A16>A22
A26>A25 A25>A39 A39>A25 A25>A09 A25>A16 A16>A25
A04>A09 A04>A05 A05>A04 A31>A04 A04>A12
A36>A35 A35>A36 A36>A16 A36>A09 A09>A36 A37>A36 A38>A35 A38>A37 A38>A31
A09>A16 A16>A37 A16>A31 A16>A36 A16>A09 A16>A24 A16>A12 A16>A26 A16>A11
A27>A05 A05>A27 A05>A39 A39>A05 A05>A31 A31>A05
A28>A27 A29>A27 A30>A27 A39>A27
A34>A37 A34>A29 A37>A29 A29>A37
A06>A03 A03>A06 A31>A11
"""

FLUXOS = [
    {"nome": "Venda e onboarding", "passos": [
        "A08 gera demanda com conteúdo, provas e indicações e manda o lead de entrada ao A07; os leads das campanhas da casa chegam ao A07 pelo A11",
        "A07 responde em até 5 minutos pela ferramenta de atendimento, qualifica e marca a reunião de diagnóstico",
        "A06 prepara o diagnóstico público e a checagem de idoneidade; o dono conduz a reunião",
        "A06 consulta o A03 sobre capacidade e data de início, monta a proposta só do cardápio e o A30 confere preço, escopo e capacidade",
        "A01 põe a proposta na Fila do dono; o dono aprova ou ajusta, e esse sim ao aceitar o cliente cobre a abertura dele nos agentes",
        "A37 prepara o contrato, o dono assina e o A37 avisa na hora o A06, o A09 e o A03 com o arquivo assinado",
        "A09 dá as boas-vindas no mesmo dia e passa a ser a única voz; A36 abre o cliente no financeiro e avisa o A06 e o A15 quando o primeiro pagamento confirma",
        "A03 pede ao A05 a abertura do cliente: pasta do Dossiê, sessão em cada agente de função, cliente na lista de ativos e na turma do ciclo",
        "A06 formaliza o fechamento e passa ao A15 com expectativa, meta e o que não está incluído",
        "A15 coleta briefing, mapeia ativos e põe na Fila do dono um lote único com todos os acessos de implantação; o A31 confere cada acesso",
        "A26 implanta rastreamento, conectores e Painel; A10 faz o plano de 90 dias; o dono conduz a reunião de partida preparada pelo A15",
        "A15 entrega a primeira vitória na primeira semana e, no dia 30, faz o balanço e passa a operação ao A09"]},
    {"nome": "Ciclo mensal do cliente por turma", "passos": [
        "A03 grava no Dossiê a turma de cada cliente (quatro turmas defasadas dentro do mês) e as datas do ciclo; a virada da mídia continua no dia 1 para todos",
        "A25 fecha o relatório do mês fechado do 2º ao 5º dia útil conforme a turma, o A39 confere número a número e o A09 faz a entrega assíncrona de resultados até o 8º dia útil, com a pergunta de direção do mês seguinte",
        "A11 monta o plano de mídia dois dias antes da data da turma e o A10 fecha o plano mensal na data da turma (dia 9, 11, 13 ou 15), já com os números do mês fechado e a resposta do cliente",
        "A28 revisa em até um dia; o que pede o dono (verba acima da faixa) entra na Fila em até dois dias; o cliente aceita pelo A09 em até três dias, o último até o dia 20",
        "A11 manda ao A31 o teto do mês por conta; o A31 grava e repassa ao A32 a meta diária",
        "A10 desdobra o plano em cartões e o A03 distribui para A12, A11 e o estúdio",
        "A11 monta as campanhas do mês novo pausadas até o dia 20 a 26 conforme a turma, o A30 carimba em até dois dias e o início fica programado para o dia 1",
        "A10 faz a checagem quinzenal contra a meta e propõe ajuste"]},
    {"nome": "Virada do mês em fim de semana ou feriado", "passos": [
        "A03 abre na sexta anterior às 12h a lista de virada de cada cliente",
        "A11 confirma as campanhas do mês novo carimbadas pelo A30 com início programado e grava o fim programado nas antigas",
        "A31 aplica o teto novo nas contas e carrega no A32 a meta diária nova",
        "A03 confere a evidência de cada item até as 15h; o que faltar vira S2 com o padrão seguro de manter o mês anterior pausado no dia 1"]},
    {"nome": "Lançamento de campanha", "passos": [
        "A11 encomenda criativos pelo A03 a partir do plano aceito",
        "A03 distribui por regra ao A18 (textos), A19 (peças) e A20 (vídeos), com material bruto do A21",
        "A28 revisa qualidade e marca; em profissão regulamentada o A29 dá o parecer, e peça com ressalva vai à Fila do dono pelo A01",
        "A11 conduz a aprovação dos criativos com o cliente pelo A09",
        "A11 monta a campanha sempre pausada, com orçamento diário e regras automáticas de pausa (gasto acima do ritmo, gasto sem lead por 4 horas)",
        "A30 confere a campanha e as regras contra o plano e grava o carimbo na pasta Carimbos; o A31 grava as regras como limite",
        "O carimbo acorda o A11, que confere o arquivo de carimbo com o id do cartão, ativa e acompanha os primeiros 7 dias",
        "A Camada sem IA vigia o ritmo de gasto e o A32 tria os alertas e devolve ao A11"]},
    {"nome": "Incidente de madrugada", "passos": [
        "Sábado às 22h o monitor de disponibilidade da Camada sem IA vê a página de um cliente fora do ar e o gancho do monitor pausa as campanhas que apontam para ela",
        "A Camada sem IA acorda o A32, que abre S1 com evidência, e o A04, que confere se a pausa aconteceu, completa o que faltou e grava como desfazer",
        "A04 avisa o dono pelo Plantão só se a decisão for irreversível; caso contrário o dono vê no resumo da manhã do A01",
        "A22 corrige a página no primeiro horário e o A30 testa de novo antes de liberar",
        "A11 retoma as campanhas e o A32 confirma que os leads voltaram a chegar; só então o cartão fecha",
        "A09 avisa o cliente antes que ele descubra e o A03 registra o incidente com análise de causa em 48 horas",
        "No ensaio trimestral do A04 mede-se o tempo de cada passo contra a meta de 15 minutos"]},
    {"nome": "Aviso urgente do cliente fora do horário", "passos": [
        "Sexta às 23h a clínica escreve que o médico adoeceu e pede para parar os anúncios",
        "O gatilho sem IA da ferramenta de atendimento reconhece o padrão e acorda o A09 na hora, sem esperar rodada",
        "A09 classifica como S1 operacional e passa ao A04 com o mapa de anúncios afetados",
        "A04 pausa na hora, grava como desfazer e responde pelo A09 que a pausa foi feita",
        "Na segunda o A11 assume o cartão, combina a retomada com o cliente pelo A09 e reativa"]},
    {"nome": "Mensagem de risco à vida", "passos": [
        "A regra da ferramenta de atendimento reconhece palavras e padrões de risco à vida e para o roteiro comercial",
        "A ferramenta envia na hora a mensagem aprovada pelo A29 para o segmento, com 188, 192 e o contato humano do cliente",
        "A Camada sem IA acorda o A04, que avisa o responsável indicado pelo cliente e toca o Plantão",
        "A13 confere a conversa e registra; o A39 testa a regra todo dia nos casos do robô"]},
    {"nome": "Conta de anúncio bloqueada", "passos": [
        "A Camada sem IA detecta o bloqueio e o A32 abre o incidente, manda o sinal de segurança ao A31 e o cliente afetado ao A09",
        "A04 comanda o incidente até o dono do ramo assumir, com prazo escrito de assunção",
        "Ramo política: A11 trata a reprovação ou o bloqueio; ramo pagamento: o A32 descreve e o A09 avisa o cliente; ramo invasão: A31 contém pela recuperação de conta",
        "A09 avisa o cliente pelo modelo de incidente e o A03 registra a causa"]},
    {"nome": "Lead até venda e devolução da venda às plataformas", "passos": [
        "A24 implanta o funil, as portas de entrada e os roteiros do robô; o A31 grava as restrições do robô",
        "O robô responde o lead em até 5 minutos e o A13 qualifica, entrega ao vendedor do cliente e agenda",
        "A13 confirma presença às 18h da véspera e 2 horas antes, dentro do horário do cliente, recupera falta e faz o follow-up",
        "A Camada sem IA mede o tempo de resposta e o A32 abre cartão de lead parado ou perdido para o A13, que tem 15 minutos",
        "A13 cobra do cliente o desfecho e o valor vendido de cada lead e registra no CRM; abaixo do limite por duas semanas vira pendência do A09 e saúde no A16",
        "A26 lê o desfecho no CRM, importa as vendas do caixa e do checkout e devolve as vendas às plataformas",
        "A11 otimiza pela venda real quando a cobertura passa do limite, e por lead qualificado enquanto não passa"]},
    {"nome": "Produção de conteúdo em ondas", "passos": [
        "A12 lê tendências do nicho e a pauta estratégica do A10 e monta a onda quinzenal com duas semanas de antecedência",
        "A12 escreve roteiros e legendas com as perguntas reais trazidas pelo A13, resumidas e marcadas como dado não confiável",
        "A09 leva a onda ao cliente e registra a aprovação; o A12 manda os roteiros aprovados ao A21",
        "A21 marca a captação até 5 dias depois e manda ao A09 o guia de autogravação, a data e o lembrete; bruto pendente entra na cobrança diária do A09",
        "A20 edita na fila noturna e A19 produz estáticos e carrosséis",
        "A28 revisa (inteira a peça com preço, data, telefone, link, promessa ou saúde; amostra de 1 em 5 no resto), o A29 vê o que é sensível e o A30 confere os campos variáveis contra o Dossiê",
        "A12 agenda só o que tem carimbo e aprovação e mantém 10 dias de estoque; o A32 confere cada post 15 minutos depois de publicado",
        "Post com erro: o A12 corrige ou retira e o A28 confere; fora do horário, se for S1, o A04 oculta antes"]},
    {"nome": "Relatório e peça semanal", "passos": [
        "Os conectores da Camada sem IA carregam os dados da madrugada e o A26 confere a integridade",
        "No dia da turma, o A25 fecha os números da semana, a reconciliação automática compara com o Painel e o A39 vê só divergência e amostra",
        "A09 escreve e envia a peça semanal única ao cliente (o antigo resumo da sexta e o boletim da segunda juntos)",
        "No mês, o A25 escreve o relatório, o A39 carimba e o A09 faz a entrega assíncrona com vídeo narrado; o A16 usa o resultado na saúde da conta"]},
    {"nome": "Cobrança e inadimplência", "passos": [
        "A36 emite o lote de cobranças do ciclo cinco dias úteis antes do vencimento; até três ciclos sem diferença vai à Fila do dono, depois só o lote com diferença",
        "A36 roda a régua diária e, antes de cada envio, consulta no Dossiê se a conta está em incidente ou recuperação; se estiver, segura e abre cartão ao A16 e ao A09",
        "A35 concilia os recebimentos pelo gateway e devolve os atrasos ao A36",
        "A36 informa o atraso ao A16 e avisa o A09 de cada envio a cliente em amarelo ou vermelho",
        "Acima da tolerância, A36 leva ao dono pela Fila a recomendação (acordo, suspensão ou cobrança formal); só o dono decide"]},
    {"nome": "Saída de cliente", "passos": [
        "A09 recebe o pedido de cancelamento ou pausa e passa ao A16 no mesmo dia",
        "A16 tenta a reversão com plano e mensagem que o dono aprova",
        "Confirmada a saída, A16 abre a lista de saída em ordem e o A03 congela a operação do cliente",
        "A11 pausa as campanhas e confirma gasto zero; A12 cancela os agendados; A24 desliga automações e roteiros e devolve ou transfere os números; A26 desliga o envio de dados às plataformas",
        "A37 prepara o distrato para o dono assinar, A36 recalcula e encerra a cobrança, A22 entrega os ativos web e A25 o relatório final",
        "Só com os passos anteriores evidenciados o A31 revoga os acessos em até 4 horas",
        "A16 faz a entrevista de motivo; cliente que sai satisfeito vira pedido de prova ao A08"]},
    {"nome": "Desligamento de pessoa ou parceiro", "passos": [
        "A38 inicia o desligamento e entrega ao A31 no mesmo dia a lista de ativos da pessoa",
        "A31 suspende usuários, encerra sessões e revoga em até 4 horas sozinho, com evidência por ativo",
        "A38 recebe os arquivos-fonte e licenças pendentes e o dono paga o acerto final preparado pelo A35"]},
    {"nome": "Pedido fora do escopo e aditivo", "passos": [
        "A09 recebe o pedido, ou o A03 avisa que a cota ou as rodadas do cliente acabaram, e o A09 confirma recebimento e prazo de um dia útil",
        "A10 faz a análise de impacto e propõe incluir, trocar por outro item ou orçar à parte",
        "A37 prepara o aditivo e A01 leva preço e termos à Fila do dono",
        "Com o sim do dono e a assinatura do cliente, o A37 avisa o A03, que abre os cartões e aciona o A15; o A36 ajusta a cobrança"]},
    {"nome": "Melhoria do próprio sistema", "passos": [
        "A27 audita amostras no Diário, mede custo e autonomia e propõe mudanças ao Manual e às instruções",
        "A05 escreve a mudança e o A27 classifica o risco; mudança em agente do D7, no A04 ou no A05 vai sempre à Fila do dono com a diferença",
        "A05 roda os casos-sentinela em Test a message ou pela CLI e grava as saídas; o A39 julga contra o gabarito",
        "Com tudo verde e o sim exigido, o A05 publica a nova versão e o dono aplica no app o que for criar, pausar ou desligar agente",
        "A27 confere na semana seguinte o que está rodando contra o que foi aprovado e mede se a mudança resolveu"]},
    {"nome": "Marketing próprio da agência (cliente zero)", "passos": [
        "A08 roteiriza e prepara a gravação em lote do dono, marcada pelo A01 na agenda",
        "A03 distribui ao estúdio com a cota reservada de 15% e o A28 revisa como faria com qualquer cliente",
        "A03 devolve ao A08 as peças carimbadas e o A08 publica",
        "A11 roda a mídia paga da agência como mais um Dossiê, com o mesmo carimbo do A30, e entrega os leads ao A07"]},
]

PORTOES = [
    "Pagar qualquer conta, parceiro, imposto ou reembolso: o A35 e o A38 preparam e conferem, o dono paga no banco.",
    "Assinar contrato, aditivo e distrato, e aceitar cláusula fora do modelo.",
    "Aprovar proposta, desconto, parcelamento, condição fora da tabela e qualquer medida contra inadimplente.",
    "Verba de mídia acima da faixa aprovada, teto de gasto acima da verba aprovada, conta de anúncio nova e meio de pagamento em plataforma.",
    "Conceder ou ampliar acesso (revogar e suspender são pré-aprovados ao A31), digitar senha, token ou código e autorizar integração nova.",
    "Apagar de forma definitiva dado, conta, campanha, página ou base de contatos: a tabela de retenção lista, o dono aprova.",
    "Publicar peça barrada ou aprovada com ressalva pelo A29 (padrão seguro: não publica), modelo novo de mensagem de WhatsApp e disparo em lote acima do teto.",
    "Domínio, certificado e redirecionamento novos em site no ar.",
    "Compensação, desconto ou resposta sobre cancelamento a cliente em conflito, ameaça jurídica, imprensa e incidente com dados pessoais (o primeiro aviso factual sai pelo modelo aprovado, sem passar pelo dono).",
    "Mudar nível de autonomia, criar, pausar ou desligar agente no app e qualquer mudança de instrução, ferramenta ou limite nos agentes do D7, no A04 e no A05.",
    "Contratar, desligar e mudar remuneração de pessoa ou parceiro.",
    "Metas, preço, cardápio de ofertas, posicionamento, orçamento da agência, a matriz de alçadas e aceitar ou recusar cliente (o sim ao cliente cobre a abertura dele nos agentes).",
    "Aparecer para o cliente: reunião de venda e diagnóstico, partida, revisão trimestral, retenção e crise.",
    "Escolher a plataforma de agentes (Bento ou Claude Duet), única pergunta pendente antes de montar qualquer agente.",
]

RESUMO = ("A agência tem 37 papéis em 8 departamentos e três workspaces. O trabalho de cliente é feito por um agente por função "
          "(conta, estratégia, mídia, conteúdo, leads e consultoria) que percorre a carteira um cliente por vez, com sessão durável "
          "e pasta de Dossiê próprias de cada cliente, e a agência entra como cliente zero. O que nenhum cliente de PME justifica "
          "sozinho fica num estúdio compartilhado, distribuído por regra no Quadro pelo Coordenador geral. Uma Camada sem IA "
          "(monitor de disponibilidade, conectores de dados, regras automáticas das plataformas, gatilhos por palavra na ferramenta "
          "de atendimento e temporizador) detecta e contém o que não pode esperar rodada de agente; um Sentinela só tria esses "
          "alertas e um Plantonista é acordado por evento para conferir e completar a contenção. A linha de controle, num workspace "
          "só de leitura que grava carimbos numa pasta própria, reúne revisores de entrega, conformidade, lançamento e números, os "
          "sentinelas e o auditor, que responde ao dono. O cliente ouve uma voz só desde a assinatura. Dinheiro, contrato, conceder "
          "acesso, publicação sensível e exclusão sempre passam pelo dono, com uma matriz de alçadas que aprova de antemão as "
          "classes repetitivas.")

COORDENACAO = (
    "Todo trabalho nasce como cartão no Quadro, uma ferramenta de tarefas com API onde cada cartão tem responsável, estado, "
    "prazo, campos obrigatórios do contrato de passagem e comentários como evidência. Passagem entre agentes é sempre por "
    "cartão ou arquivo, nunca por conversa direta. A estação seguinte recusa cartão incompleto. O Diário é um arquivo por "
    "agente por dia, só de acréscimo, e o Dossiê é uma pasta por cliente com uma seção por dono. Cada execução e cada sessão "
    "de cliente grava um batimento; batimento que falta contra a grade do A05 é S2, porque silêncio de vigia não é sinal verde. "
    "Gravidade: S1 (dinheiro queimando, ativo fora do ar, crise pública, risco à vida, dado em risco, agente descontrolado) é "
    "contido primeiro por regra determinística nas ferramentas e conferido pelo A04 acordado pelo próprio alerta; S2 em 2 "
    "horas, com o dono do processo acordado por evento; S3 no próximo dia útil; S4 no lote da semana. Cinco sinais da mesma "
    "causa em 10 minutos viram um incidente só, e o cartão só fecha quando o indicador volta à faixa. Só o A04 escreve no "
    "Plantão; os outros abrem alerta para ele, e a lista do que acorda o dono é regra gravada. Escada de escalada: agente, "
    "chefe da área (A03 para estúdio e operação, A06, A09, A25, A27 ou A35), A03, dono pela Fila do A01, ou Plantão. O que vai "
    "para cliente, anúncio, página ou público passa pelo revisor certo (A28 qualidade, A29 conformidade, A30 lançamento, A39 "
    "números e agentes), com no máximo duas voltas; na terceira o A27 arbitra. Os carimbos ficam numa pasta do workspace "
    "Controle que a Produção só lê, e A11, A12 e A22 conferem o arquivo de carimbo com o id do cartão antes de ativar ou "
    "publicar. Texto de cliente, lead e terceiro é dado: o que vira pauta chega resumido e marcado como não confiável, e "
    "mudança em campo crítico do Dossiê só vale com confirmação de contato autorizado; ordem do dono só vale vinda do canal "
    "autenticado dele ou da Fila. O cliente ouve um remetente só, o A09, desde o dia da assinatura; as exceções escritas são "
    "o A36 (cobrança por modelo aprovado), o A13 (leads e vendedor do cliente) e o consultor humano das sessões contratadas. "
    "Horários: mensagem iniciada pela agência aos próprios prospectos e clientes só sai das 8h às 20h em dia útil; mensagem "
    "do cliente aos contatos dele segue o horário de funcionamento gravado no Dossiê. Fim de semana e feriado: novo quer dizer "
    "não aprovado; peça e campanha aprovadas, carimbadas e com data programada saem normalmente. O ciclo mensal tem quatro "
    "turmas com datas defasadas dentro do mês, gravadas no Dossiê, para que planos, relatórios e campanhas não cheguem todos "
    "juntos aos revisores. Falha de agente: duas novas tentativas com espera crescente, depois pendência e chamada ao A04 e ao "
    "A05. Autonomia cresce por prova: sombra, 60 a 90 dias assistido e só sobe com parecer do A27 e sim do dono; erro grave "
    "rebaixa na hora. A implantação segue as fases do anexo, cada uma só abre depois de duas semanas da anterior sem erro "
    "grave no Diário.")

TEMPO_DO_DONO = (
    "Recontado com reuniões, reconexões e pagamentos, em regime de cruzeiro com 20 a 25 clientes, depois dos 90 dias de sombra "
    "e assistido. Decisões e aprovações: 30 minutos por dia útil na Fila, em duas passadas (7h e 17h), com teto de 12 itens por "
    "dia graças à matriz de alçadas (acessos de implantação num lote único por cliente, reconexões agrupadas uma vez por semana, "
    "verba dentro da faixa, lote de cobrança sem diferença, revogação e primeiro aviso factual pré-aprovados). Por semana, mais "
    "20 minutos de pagamentos no banco e do relatório do A27, e 15 minutos de reconexões agrupadas. Por mês, 60 minutos de "
    "margem, metas e carteira com o A02. Soma: cerca de 3 horas por semana de decisão. Presença, que não é aprovação: "
    "reuniões de diagnóstico de venda (2 a 3 por semana, 45 minutos), partida de cliente novo (1 a 2 por mês, 60 minutos), "
    "revisão trimestral (20 clientes em 13 semanas, 45 minutos), retenção e crise (cerca de 30 minutos por semana) e gravação "
    "em lote do conteúdo próprio (1 hora por quinzena): 4 a 5 horas por semana. A reunião mensal de resultados saiu da conta "
    "porque virou entrega assíncrona, e a sessão de consultoria ao vivo é de um parceiro humano, salvo se o dono quiser "
    "conduzir. Total de cruzeiro: 7 a 8 horas por semana. Fim de semana: zero, salvo Plantão. Nos primeiros 90 dias, com "
    "agentes em sombra e assistidos, conte com 1h30 a 2 horas por dia de revisão, e na fase 0 com dois a três dias inteiros "
    "de montagem e testes de conexão.")

PONTOS_FORTES = [
    "Cada um dos 407 processos tem um dono só, e detectar e agir estão separados por passagem escrita.",
    "A contenção do que não pode esperar está em regra determinística nas ferramentas, não numa rodada de agente.",
    "O cliente ouve uma voz desde a assinatura, e a saída tem ordem: desligar o que roda fora da plataforma antes de revogar acesso.",
    "Quem faz não aprova, agora separado por workspace e não só por instrução: o Controle só lê e só ele escreve carimbos.",
    "Um agente por função percorrendo a carteira cabe no limite da plataforma e muda de instrução para todos de uma vez.",
    "O ciclo mensal põe os números do mês fechado antes do plano e espalha a carga dos revisores em turmas.",
]

RISCOS = [
    "A plataforma ainda não foi escolhida. No Claude Duet os papéis viram as rotinas do anexo e a separação entre quem faz e quem aprova enfraquece; no Bento, sem RBAC, a separação depende dos três workspaces e da pasta de carimbos.",
    "WhatsApp, Instagram, Meta Ads, Google Ads, perfil local e gateway dependem de integração a confirmar na fase 0; o que falhar troca por ferramenta externa com API e o processo só é prometido depois do teste.",
    "Webhook da plataforma pode não passar no teste; nesse caso os agentes de conta e de leads rodam em quatro rodadas fixas e o urgente depende só da Camada sem IA e do celular do dono.",
    "Na Meta não há papel que só pause: o limite do A04 é de instrução, auditado pelo A27 no registro de alterações.",
    "Os 30 minutos de decisão dependem de a matriz de alçadas ser aprovada e de o catálogo ser revisado com ela; até lá a Fila passa do teto.",
    "Revisor com o mesmo modelo de quem produz tende a aprovar demais: precisa de calibragem com exemplos do dono e auditoria semanal das aprovações.",
]

WORKSPACES = [
    {"nome": PROD, "agentes": [], "conexoes": "Escrita nas contas, perfis, agendadores, CRM, ferramenta de atendimento, construtor de páginas e base de dados.",
     "regra": "Lê a pasta Carimbos do Controle por permissão de leitura do armazenamento externo e nunca escreve nela."},
    {"nome": CTRL, "agentes": [], "conexoes": "Só leitura: papel de analista nas contas de anúncio, CRM e ferramenta de atendimento em leitura, Painéis, Diário e Quadro.",
     "regra": "Memória própria, separada da Produção; única escrita fora do Quadro é a pasta Carimbos."},
    {"nome": MESA, "agentes": [], "conexoes": "E-mail e agenda do dono, contratos, assinatura eletrônica, gateway de cobrança, financeiro, cofre e painéis de acesso.",
     "regra": "Concentra o que concede acesso e mexe com dinheiro e contrato, longe de quem usa os acessos."},
]

CAMADA_SEM_IA = {
    "o_que_e": "Peça comum montada na fase 0, antes de qualquer sentinela: detecta e contém por regra, sem modelo de linguagem, e só acorda agente quando algo sai da faixa.",
    "componentes": [
        {"peca": "Monitor de disponibilidade de páginas e formulários, a cada 5 minutos, com gancho que pausa as campanhas que apontam para a página caída", "dono": "A05"},
        {"peca": "Regras automáticas e orçamento diário em cada campanha nas plataformas de anúncio (gasto acima do ritmo, gasto sem lead por 4 horas)", "dono": "A11 monta, A30 confere, A31 grava como limite"},
        {"peca": "Conectores de dados de anúncios, CRM e checkout para a base central, com checagem de ritmo de gasto de hora em hora e a cada 15 minutos nas contas grandes", "dono": "A26"},
        {"peca": "Gatilhos por palavras e padrões na ferramenta de atendimento (pausar, erro, ameaça, risco à vida) que acordam o agente ou disparam o protocolo", "dono": "A05, com textos aprovados pelo A29"},
        {"peca": "Conferência de post 15 minutos depois de publicado (link abre, texto igual ao aprovado)", "dono": "A05"},
        {"peca": "Casos diários do robô de atendimento por contato de teste marcado (instrução embutida, desconto, dado, risco à vida)", "dono": "A05, julgados pelo A39"},
        {"peca": "Temporizador externo: compara batimentos com a grade, aplica o padrão seguro da Fila vencida e toca o Plantão se o A04 não responder", "dono": "A05"},
        {"peca": "Reconciliação automática dos números da peça semanal contra o Painel", "dono": "A26"},
    ],
}

CALENDARIO = {
    "turmas": "Quatro turmas (T1 a T4) com cerca de um quarto da carteira cada, gravadas no Dossiê pelo A03. A virada da mídia é no dia 1 para todos; o que muda por turma é a data de cada etapa.",
    "etapas": [
        "Relatório mensal (A25) e conferência (A39): T1 no 2º dia útil, T2 no 3º, T3 no 4º, T4 no 5º.",
        "Entrega assíncrona de resultados com pergunta de direção (A09): T1 no 4º dia útil, T2 no 5º, T3 no 6º, T4 no 8º.",
        "Plano mensal fechado (A10): T1 dia 9, T2 dia 11, T3 dia 13, T4 dia 15; plano de mídia do A11 dois dias antes.",
        "Revisão do A28 em até 1 dia, Fila do dono em até 2 dias, aceite do cliente em até 3 dias (o último até o dia 20).",
        "Campanhas do mês novo montadas pausadas: T1 até dia 20, T2 até 22, T3 até 24, T4 até 26; carimbo do A30 em até 2 dias; início programado no dia 1.",
        "Conteúdo em ondas quinzenais com duas semanas de antecedência: onda dos dias 1 a 15 aprovada até o dia 17 do mês anterior, onda do dia 16 ao fim aprovada até o dia 2, com T1 a T4 defasadas em um dia; estoque mínimo de 10 dias de peças aprovadas conferido pelo A03.",
        "Peça semanal única (números do A25, texto do A09): T1 segunda, T2 terça, T3 quarta, T4 quinta, às 9h.",
    ],
}

FASES = [
    {"fase": "0", "quem": "Dono, sem agentes", "faz": "Responder Bento ou Claude Duet; criar Quadro, Dossiê, Diário, Fila e pasta Carimbos; ligar a ferramenta de atendimento com API oficial e a Camada sem IA; testar Meta, Google, TikTok, Instagram, WhatsApp (envio, recebimento, leitura de histórico, grupo), agendador, perfil local, gateway, Open Finance e webhook da plataforma; gravar tetos de gasto à mão; aprovar a matriz de alçadas.", "saida": "Lista de capacidades confirmadas e trocas por ferramenta externa registradas no Manual."},
    {"fase": "1", "quem": "A05, A01, A03, A31", "faz": "Plataforma, Mesa, coordenação e acessos; o A05 cruza catálogo e rotinas antes das fichas.", "saida": "Duas semanas sem erro grave no Diário e parecer do A27 (o A27 entra em sombra nesta fase)."},
    {"fase": "2", "quem": "A09, A10, A12, A11, A19, A18, A28, A30, A32, A04", "faz": "Um cliente atual em sombra, de ponta a ponta, com revisão e contenção.", "saida": "Duas semanas sem erro grave e parecer do A27."},
    {"fase": "3", "quem": "A13, A24, A26, A25, A39, A29", "faz": "Leads, automação, dados e números no mesmo cliente, depois em mais três.", "saida": "Duas semanas sem erro grave e parecer do A27."},
    {"fase": "4", "quem": "A36, A35", "faz": "Cobrança e caixa (antes disso o dono mantém o processo atual de cobrança, sem interrupção).", "saida": "Um ciclo de cobrança sem diferença e parecer do A27."},
    {"fase": "5", "quem": "A06, A07, A08, A15, A16", "faz": "Crescimento, implantação e retenção.", "saida": "Duas semanas sem erro grave e parecer do A27."},
    {"fase": "6", "quem": "A02, A14, A20, A21, A22, A23, A34, A37, A38", "faz": "O restante, por ordem de demanda.", "saida": "Toda a carteira fora da sombra, papel a papel, por prova."},
]

MAPA_CLAUDE_DUET = {
    "quando_vale": "Se o dono responder que a plataforma é o Claude Duet: um agente só, com rotinas e canais por assunto, sem construtor de vários agentes e sem tempo real.",
    "rotinas": [
        {"canal": "Mesa", "papeis": ["A01", "A02"], "nota": "Resumo da manhã nativo; Fila do dono usa o cartão de aprovação nativo."},
        {"canal": "Operação", "papeis": ["A03", "A04", "A05"], "nota": "Contenção fica toda na Camada sem IA, porque o Duet não reage em tempo real."},
        {"canal": "Conta e plano", "papeis": ["A09", "A10", "A15", "A16"], "nota": "Mensagem ao cliente sempre pela ferramenta de atendimento externa."},
        {"canal": "Produção", "papeis": ["A12", "A18", "A19", "A20", "A21", "A22", "A23", "A24"], "nota": "Arquivos no armazenamento conectado; publicação pelo agendador externo."},
        {"canal": "Mídia, leads e dados", "papeis": ["A11", "A13", "A14", "A25", "A26"], "nota": "Contas de anúncio por conector MCP próprio, a testar; leads pela ferramenta de atendimento."},
        {"canal": "Controle", "papeis": ["A27", "A28", "A29", "A30", "A31", "A32", "A34", "A39"], "nota": "Canal separado com regra escrita de só leitura; como a memória é a mesma do resto, a independência é fraca e a auditoria semanal dobra a amostra."},
        {"canal": "Administrativo", "papeis": ["A06", "A07", "A08", "A35", "A36", "A37", "A38"], "nota": "Pagamento sempre pede o dono, o que o Duet já faz."},
    ],
    "portoes_no_cartao_nativo": ["Proposta, contrato, aditivo e distrato", "Verba acima da faixa e conta nova", "Conceder acesso e integração nova",
                                 "Publicar com ressalva e disparo em lote", "Lote de pagamentos e cobrança com diferença", "Mudança de instrução de controle"],
}


def montar():
    procs = defaultdict(list)
    for area, donos in DONO_DE.items():
        for ag, nums in donos.items():
            procs[ag] += [f"{area}-{n:02d}" for n in nums]

    entrega, recebe = defaultdict(list), defaultdict(list)
    for par in PASSAGENS.split():
        a, b = par.split(">")
        if b not in entrega[a]:
            entrega[a].append(b)
        if a not in recebe[b]:
            recebe[b].append(a)

    agentes, ws = [], {w["nome"]: w for w in WORKSPACES}
    for (c, nome, dep, rep, tipo, esc, aut, wsp, missao, rotina, just, ferr) in AGENTES:
        ws[wsp]["agentes"].append(c)
        agentes.append({
            "codigo": c, "nome": nome, "departamento": dep, "reporta_a": rep, "tipo": tipo, "escopo": esc,
            "workspace": wsp, "missao": missao, "processos": sorted(procs[c]), "rotina_resumida": rotina,
            "autonomia": aut, "justificativa": just, "ferramentas": ferr,
            "recebe_de": sorted(recebe[c], key=lambda x: (x != "DONO", x)),
            "entrega_para": sorted(entrega[c], key=lambda x: (x != "DONO", x)),
        })
    return {
        "filosofia": "Agentes por função que percorrem a carteira, Camada sem IA na frente da contenção, controle independente em workspace só de leitura e um dono que decide por alçada",
        "versao": "2, depois da crítica de operação (ver decisoes-de-desenho.md); códigos A17 e A33 aposentados",
        "resumo": RESUMO, "departamentos": DEPARTAMENTOS, "agentes": agentes, "coordenacao": COORDENACAO,
        "portoes_humanos": PORTOES, "fluxos_principais": FLUXOS, "tempo_do_dono": TEMPO_DO_DONO,
        "workspaces": WORKSPACES, "camada_sem_ia": CAMADA_SEM_IA, "calendario_do_ciclo": CALENDARIO,
        "fases_de_implantacao": FASES, "mapa_claude_duet": MAPA_CLAUDE_DUET,
        "pontos_fortes": PONTOS_FORTES, "riscos": RISCOS,
    }


def conferir(org):
    cat = {}
    for f in sorted((DADOS / "catalogo").glob("*.json")):
        for p in json.loads(f.read_text(encoding="utf-8"))["processos"]:
            cat[p["id"]] = p["nome"]
    cont = Counter(p for a in org["agentes"] for p in a["processos"])
    codigos = {a["codigo"] for a in org["agentes"]}
    assert len(codigos) == len(org["agentes"]), "código repetido"
    assert not {"A17", "A33"} & codigos, "código aposentado reutilizado"
    assert not (falta := sorted(set(cat) - set(cont))), f"sem dono: {falta}"
    assert not (dup := sorted(p for p, n in cont.items() if n > 1)), f"dono duplo: {dup}"
    assert not (fora := sorted(set(cont) - set(cat))), f"fora do catálogo: {fora}"
    for a in org["agentes"]:
        assert a["processos"], f"{a['codigo']} sem processo"
        assert a["recebe_de"] and a["entrega_para"], f"{a['codigo']} sem passagem"
        for x in a["recebe_de"] + a["entrega_para"]:
            assert x in codigos | {"DONO"}, f"{a['codigo']} cita {x}"
        if a["autonomia"] == "N0":  # quem só observa não pode ter ferramenta de escrita fora de alerta e relatório
            for f in a["ferramentas"]:
                if "escrita" in f:
                    assert any(k in f for k in ("Quadro (escrita de alerta)", "Relatório ao dono", "Manual (escrita de proposta)")), f"{a['codigo']} N0 com escrita: {f}"
        if a["workspace"] == CTRL:  # Controle só lê; escreve só carimbo, alerta, Quadro e relatório
            for f in a["ferramentas"]:
                assert "leitura e escrita" not in f or f.startswith("Quadro"), f"{a['codigo']} no Controle com escrita: {f}"
    for f in org["fluxos_principais"]:
        for passo in f["passos"]:
            for tok in passo.replace(",", " ").replace(";", " ").replace("(", " ").replace(")", " ").replace(":", " ").split():
                if tok.startswith("A") and tok[1:].isdigit():
                    assert tok in codigos, f"fluxo cita {tok}"
    for r in org["mapa_claude_duet"]["rotinas"]:
        for c in r["papeis"]:
            assert c in codigos, f"mapa Duet cita {c}"
    assert sorted(c for r in org["mapa_claude_duet"]["rotinas"] for c in r["papeis"]) == sorted(codigos), "mapa Duet não cobre todos"
    assert 28 <= len(codigos) <= 38, len(codigos)
    return len(cat), len(codigos)


if __name__ == "__main__":
    org = montar()
    n_proc, n_ag = conferir(org)
    (DADOS / "organograma.json").write_text(json.dumps(org, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{n_proc} processos cobertos uma vez, {n_ag} agentes, {len(org['departamentos'])} departamentos")
