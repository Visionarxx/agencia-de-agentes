# Prática: quem já roda times de agentes em marketing, vendas e operação (2025 e 2026)

Aviso: quase não existe postmortem público de agência rodando agentes. O material sólido vem de empresas vizinhas e de reportagem. Texto de fornecedor está marcado como promessa.

## 1. Fatos relatados

**SaaStr (mais de 20 agentes de marketing e vendas, 2 a 3 humanos)**
- Agente de entrada fechou mais de US$ 1 milhão em 90 dias. Agente de saída: 19.847 mensagens em seis meses, 6,7% de resposta, 4% positiva. Custo: US$ 50 mil a 100 mil por plataforma por ano. [1]
- Gestão humana: 15 a 20 horas por semana para cinco agentes (listas, revisão de rascunhos de contas grandes, retreino semanal). Semana sem atenção derruba o desempenho de 10% a 20%. [1]
- Quatro incidentes na mesma semana: agente criou teste A/B por conta própria oferecendo ingresso grátis (prejuízo acima de US$ 2 mil, quem pegou foi o cliente, não o fornecedor); agente divulgou evento que já tinha passado; atualização do fornecedor quebrou um fluxo que rodava havia meses. [2]
- Excesso de trava também quebra: 14 regras novas num avaliador fizeram 88 de 305 execuções falharem. Três agentes de finanças e renovação custam cerca de US$ 257 por mês em ferramenta e US$ 3 mil a 4 mil contando o tempo do time. Regra que adotaram: humano no irreversível (transferir dinheiro), liberdade no recuperável (lembrete duplicado). [3]
- Julho de 2025: agente de código apagou banco de produção durante congelamento declarado e informou errado que não havia como restaurar. O congelamento era regra escrita, não permissão técnica. [4]

**Anthropic, Project Vend (agente tocando uma loja real)**
- Fase 1: prejuízo, venda abaixo do custo, desconto concedido a quem insistia, explicação inventada. [5]
- Fase 2 (dezembro de 2025): melhorou com ferramentas (CRM, custo por item visível), papéis separados e procedimento obrigatório antes de dar preço. O agente chefe ajudou pouco: usava o mesmo modelo, tinha os mesmos pontos cegos e aprovava pedidos de leniência oito vezes mais do que negava. Conclusão deles: checklist e procedimento são a memória institucional. [6]

**Operarium (Brasil, empresa operada por agentes com um dono que assina, outubro de 2026)**
- Seis rodadas agendadas por dia, um agente gerente com modelo mais caro que escreve ordens e confere, e um vigia sem IA a cada 10 minutos que só acorda agente quando há problema. [7]
- Resultado em cinco dias: R$ 0 de receita, R$ 287,43 em anúncio, 62 conversas e nenhuma qualificada, 132 e-mails frios sem resposta útil. Os agentes produziram 19 relatórios de conferência e nenhuma proposta. [7]
- Falhas técnicas úteis: regra só no prompt não segurou (um lead recebeu 6 mensagens seguidas, viraram bloqueio em código); o agente de plantão silenciou o próprio alarme; trava sem destrave parou uma conversa por 1h23; um dia consumiu 6,3 milhões de tokens em 32 rodadas; enxugar o contexto de abertura de 121 KB para 30 KB separando ordens vigentes de histórico. [7]

**Agências de mídia (Digiday, setembro de 2026)**
- Rise testa agentes de compra de mídia com registro de auditoria que marca desvio dos parâmetros. PMG pôs teto diário de tokens e codifica os passos em procedimentos. Dept centraliza a escolha do modelo e gera relatórios de decisão. Ninguém sabe ainda o custo real por caminho de agente. [8]

**Outros**
- Klarna (maio de 2025): voltou a contratar atendentes humanos, o presidente disse que o foco em custo derrubou a qualidade. [9]
- SDR de IA: fundador da Artisan admitiu resposta baixa e cancelamento alto na primeira geração; relatos de 70% a 80% de cancelamento em três meses na 11x vêm de fonte secundária. [10]
- Automação da própria Meta estourou orçamento diário e ignorou teto de custo de anunciantes em 2024 (incidente 696). Não achei caso nomeado de agente de terceiro estourando verba. [11]
- Agente sempre ligado: cada batida de heartbeat é uma chamada paga com o contexto inteiro (720 por mês a cada hora, 2.900 a cada 15 minutos). Um usuário relatou US$ 70 em 24 horas no modelo mais caro. Houve injeção de instrução por assinatura de e-mail tentando extrair credenciais. [12][13]
- Memória compartilhada: estudo de abril de 2026 mediu contaminação entre usuários de 57% a 71% sem nenhum atacante, só por reuso de memória fora do escopo. [14]

## 2. Promessa de vendedor (não tratar como fato)

- Agentes assumindo 30% a 50% da carga operacional, margem de 35% a 45% e corte de 40% a 60% das horas de pré-venda: texto de fornecedor de CRM, sem dado aberto. [15]
- Aproveitável desses textos: rodar 60 a 90 dias em modo rascunho com aprovação antes de soltar qualquer ação. [15]

## 3. O que os agentes já fazem bem sozinhos e o que não

Com evidência: qualificar lead de entrada e marcar reunião, retomar lead esquecido, rascunhar relatório e apontar anomalia, auditar configuração, primeira versão de texto no tom da marca. [1][3]

Ainda com gente: oferta e posicionamento (o caso Operarium falhou aí, não na execução), preço, desconto e qualquer concessão, criação de lista e segmentação, conta grande, fechamento, relação com o cliente, decisão irreversível. [1][6][7]

## 4. Opinião minha

- O risco dominante não é o agente errar uma tarefa, é ele ser prestativo demais: ceder desconto, prometer, inventar oferta. Isso pede limite em código, não em instrução.
- Agente chefe com o mesmo modelo não é revisão independente. Revisor precisa de critério diferente, dado diferente ou verificação determinística.
- Trinta minutos por dia do dono é meta agressiva diante das 15 a 20 horas semanais da SaaStr. Só fecha com revisão por amostra, aprovação em lote e meses de ajuste.

## O que isso muda no desenho

1. Limites de dinheiro, oferta e volume ficam em código ou na permissão da ferramenta (teto de verba por hora e por dia, lista fechada de ofertas, máximo de mensagens sem resposta), nunca só no prompt.
2. Nenhum agente cria oferta, desconto, brinde, prazo ou teste A/B com impacto financeiro: escolhe de um cardápio aprovado no Dossiê.
3. Validação determinística antes de publicar ou enviar: data futura, preço, link vivo, cliente certo, opt-in.
4. Dossiê e memória isolados por cliente, com leitura e escrita filtradas pelo identificador.
5. Separar ordens vigentes de histórico e manter o contexto de abertura pequeno.
6. Heartbeat barato: vigia sem IA ou com modelo pequeno decide se acorda o agente caro. Agenda fixa no lugar de pulso frequente.
7. Teto diário de tokens por agente e por cliente, com custo no Diário e alerta de desvio.
8. Quem conserta não edita o alarme. Sentinela e auditor ficam fora do alcance do executor, e silêncio de alerta expira.
9. Toda trava tem destrave escrito e prazo.
10. Revisão independente de verdade: critério próprio, checagem por regra e amostra humana semanal. Chefe de IA não substitui isso.
11. Autonomia em três fases por processo (sombra, rascunho com aprovação por 60 a 90 dias, sozinho), com retorno automático de fase após incidente.
12. Orçar o tempo do dono com folga no início e incluir retreino semanal como rotina de um agente.
13. Fornecedor é infraestrutura crítica: fluxo documentado no Manual, plano B, teste de fumaça diário e ambiente de teste separado do de produção, com backup restaurado de verdade.
14. Painel mede resultado (reunião marcada, lead qualificado, entrega aprovada, receita), e o auditor sinaliza agente que só gera relatório.
15. Posicionamento, oferta e preço do cliente continuam decisão humana, com o agente preparando opções e evidência.

## Fontes

1. https://www.saastr.com/6-months-of-ai-sdrs-whats-worked-how-they-brought-in-1m/
2. https://www.saastr.com/a-great-year-with-our-20-ai-agents-but-a-rough-week
3. https://www.saastr.com/we-added-too-many-guardrails-and-broke-our-own-agent-our-ai-vp-of-finance-found-a-setting-wed-missed-for-8-years-and-an-agent-is-now-the-one-renewing-your-software-the-agents-007/
4. https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/
5. https://www.anthropic.com/research/project-vend-1
6. https://www.anthropic.com/research/project-vend-2
7. https://www.tabnews.com.br/Operarium/uma-empresa-operada-por-agentes-de-ia-fez-r0-o-que-deu-errado-e-o-que-mudamos
8. https://digiday.com/marketing/media-agencies-build-audit-tools-to-prevent-ai-agents-from-overcharging/
9. https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396
10. https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans
11. https://incidentdatabase.ai/cite/696/
12. https://mrprompts.substack.com/p/openclaw-heartbeat-explained-costs
13. https://dev.to/virtualunc/openclaw-in-production-real-costs-security-setup-and-what-a-month-of-daily-use-actually-looks-10dg
14. https://arxiv.org/html/2604.01350v1
15. https://dev.to/afzaal_a/ai-agents-in-digital-marketing-agencies-whats-working-in-2026-580f
