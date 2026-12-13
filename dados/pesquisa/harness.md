# Engenharia de harness para agentes de longa duração e sistemas multiagente

Pesquisa de 12/12/2026. Em "Fatos", tudo tem fonte (número entre colchetes, lista no fim). Opinião minha fica em seção própria.

## 1. Fatos

**Comece simples.** A Anthropic separa fluxo (caminho fixo em código) de agente (o modelo decide os passos) e manda subir a complexidade só quando o ganho aparece [1]. A OpenAI concorda: esgotar um agente único antes de dividir, e dividir quando o prompt vira árvore de condições ou as ferramentas se confundem por semelhança [7].

**Padrões.** Encadeamento, roteamento, paralelização, orquestrador com trabalhadores (quando não dá para prever as subtarefas) e avaliador com otimizador (quando há critério claro e iterar melhora de forma mensurável) [1]. Duas formas de coordenar: gerente que chama os outros como ferramenta e mantém o controle, ou passagem entre pares, boa para triagem [7].

**Multiagente custa caro.** No sistema de pesquisa da Anthropic, superou o agente único em 90,2% na avaliação interna gastando cerca de 15 vezes os tokens de um chat (agente único: 4 vezes). Não serve para tarefa de baixo valor nem quando há muita dependência entre agentes [3].

**Contrato de delegação.** Cada subagente recebe objetivo, formato de saída, orientação de ferramentas e fontes, e limites. Instrução vaga gerou duplicidade e lacunas. Versões iniciais abriam 50 subagentes para pergunta simples; a correção foi escrever a regra de esforço por tipo de tarefa [3].

**Contraponto da Cognition.** Dois princípios: compartilhar o histórico completo, não mensagens soltas; e toda ação carrega decisões implícitas, que em conflito dão resultado ruim [8]. Em abril de 2026 a empresa relatou o que passou a funcionar: gerador com revisor de contexto limpo (média de 2 bugs por PR, 58% graves), modelo barato que consulta um mais forte, e gerente com filhos. Regra comum: a escrita fica em uma linha só, os outros agentes contribuem com inteligência, não com ações. Enxames sem estrutura seguem falhando, e gerentes supõem que os filhos enxergam o que eles enxergam [9].

**Quem faz não avalia.** Agentes elogiam o próprio trabalho mesmo quando é medíocre. Calibrar um avaliador separado é mais viável do que tornar o gerador autocrítico, mas o avaliador também é leniente: precisou de critérios escritos, exemplos com nota e revisão dos seus registros. Gerador e avaliador fechavam um contrato de pronto antes de cada etapa. Custo: 20 minutos e US$ 9 sem harness (recurso principal quebrado) contra 6 horas e US$ 200 com harness (funcionando) [5].

**Estado fora do contexto.** A primeira sessão cria lista de itens em JSON, arquivo de progresso e script de partida. Cada sessão seguinte lê o estado, testa o que já existe, entrega um item, testa como usuário e grava. A lista só aceita mudar o campo "passou". Isso corrigiu: fazer tudo de uma vez, herdar trabalho pela metade, declarar pronto cedo demais e marcar feito sem teste real [4].

**Contexto é finito.** A precisão cai conforme a janela enche. Técnicas: poucas ferramentas sem sobreposição, busca sob demanda, compactação, notas fora da janela e subagentes que devolvem resumo de 1.000 a 2.000 tokens [2].

**Ferramentas.** Poucas, pensadas para o fluxo e não como espelho da API: passos consolidados, retorno legível, filtro e paginação por padrão, erro que diz o que corrigir. Reescrever uma descrição cortou 40% do tempo de tarefa [3][6].

**Agente sempre ligado.** Toda fonte de evento escreve numa caixa de entrada durável e um trabalhador consome, um por caixa, sem evento duplicado. A memória guarda só o que não dá para consultar de novo, carrega um índice e puxa detalhe sob demanda. Credenciais ficam num proxy fora do agente. Ação que pede aprovação é adiada: salva a sessão, pergunta e retoma quando a resposta chega. O humano recebe o resultado, não os passos, e o agente começa quieto [10].

**Portão humano.** A OpenAI classifica cada ferramenta por risco (escrita, reversibilidade, permissão, impacto financeiro) e define dois gatilhos de intervenção: limite de tentativas estourado e ação de alto risco. O laço tem saída explícita, incluindo máximo de voltas [7].

**Avaliação.** Começar com 20 a 50 tarefas tiradas de falhas reais. Avaliar o estado final, não o que o agente afirma. Combinar avaliador em código, avaliador por modelo calibrado contra humano e revisão humana periódica. 75% de acerto por tentativa vira 42% em três seguidas. Testar também quando o agente não deve agir [11].

**Por que falham.** Estudo com 1.642 execuções em sete frameworks: 14 modos de falha em desenho e especificação (cerca de 44%), desalinhamento entre agentes (32%) e verificação (24%). Os mais comuns: repetir passo (15,7%) e não saber quando parar (12,4%). Ajuste de prompt ajuda pouco; a correção é estrutural [12].

**Relatos de 24 horas (autorrelato, evidência fraca).** Batimento a cada 15 ou 30 minutos que lê caixa de entrada, metas e contexto e responde "nada a fazer"; trabalho pesado vai para agenda ou subagente; memória em camadas (estado atual, diário, lições curadas); gravar na hora, porque a compactação apaga [13][14]. Uma das fontes vende curso [14].

## 2. Antipadrões (com fonte)

- Agentes demais, criados antes de esgotar um agente único [1][7].
- Vários agentes escrevendo no mesmo artefato em paralelo [8][9].
- Contexto passado por resumo fraco [8][9].
- Autoaprovação, e avaliador que acha o problema e aprova mesmo assim [5].
- Laço sem critério de parada [7][12].
- "Pronto" sem teste de ponta a ponta [4].
- Ferramentas demais ou parecidas [2][6].
- Manter peça de harness que o modelo novo já dispensa [5].

## 3. Opinião minha

- De 20 a 40 agentes é viável porque a agência é uma coleção de processos separados, não uma tarefa única dividida. O aviso da Cognition vale dentro de cada entrega: uma campanha tem um único autor.
- Boa parte do que se chama de agente deveria ser fluxo fixo com um passo de modelo (cobrança, relatório mensal, primeira resposta a lead).
- O gargalo será a atenção do dono, não o modelo.
- Os números vêm de código e pesquisa. Levar para marketing é inferência minha: critério de pronto criativo é subjetivo e pede exemplos com nota do dono.

## O que isso muda no desenho

1. Classificar cada processo como fluxo fixo ou agente; agente só onde o caminho não é previsível.
2. Um único autor por artefato (campanha, peça, relatório, Dossiê). Os outros leem e opinam.
3. Criar agente novo só quando o prompt virar árvore de condições ou as ferramentas se confundirem. Começar mais perto de 20 que de 40.
4. Passagem de trabalho com objetivo, formato de saída, ferramentas e fontes, limites e critério de pronto combinado antes de produzir.
5. Revisor de contexto limpo: recebe o artefato e o critério, não a conversa de quem fez.
6. Calibrar cada revisor com exemplos aprovados e reprovados pelo dono e auditar suas aprovações toda semana.
7. No Quadro, o agente só muda o estado com evidência anexada e não edita o critério de pronto.
8. Toda execução começa lendo Quadro, Dossiê e Diário e termina gravando.
9. Uma caixa de entrada durável por agente, um trabalhador por caixa, evento com identificador para não agir duas vezes.
10. Batimento barato, separado do trabalho pesado, com "nada a fazer" permitido.
11. Classificar cada ferramenta por risco e ligar aos níveis N0 a N3. Credenciais em proxy, fora do agente.
12. Aprovação adiada: o agente deixa pronto, registra na Fila do dono e segue com outra coisa.
13. Limite de tentativas e de voltas em todo laço. Estourou, vira pendência com recomendação.
14. De 20 a 50 casos de teste por agente crítico, tirados de falhas reais, rodados a cada mudança de prompt.
15. Revisão trimestral do harness: tirar uma peça por vez e medir se faz falta.

## Fontes

1. Anthropic, Building effective agents: https://www.anthropic.com/engineering/building-effective-agents
2. Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
3. Anthropic, How we built our multi-agent research system: https://www.anthropic.com/engineering/multi-agent-research-system
4. Anthropic, Effective harnesses for long-running agents: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
5. Anthropic, Harness design for long-running application development: https://www.anthropic.com/engineering/harness-design-long-running-apps
6. Anthropic, Writing effective tools for agents: https://www.anthropic.com/engineering/writing-tools-for-agents
7. OpenAI, A practical guide to building agents: https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/
8. Cognition, Don't Build Multi-Agents: https://cognition.com/blog/dont-build-multi-agents
9. Cognition, Multi-Agents: What's Actually Working (22/04/2026): https://cognition.com/blog/multi-agents-working
10. Anthropic, Building always-on agents (13/11/2026): https://claude.com/blog/building-always-on-agents
11. Anthropic, Demystifying evals for AI agents: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
12. Cemri e outros, Why Do Multi-Agent LLM Systems Fail?: https://arxiv.org/abs/2503.13657
13. Relato de praticante: https://dev.to/linou518/autonomous-ai-agents-building-self-running-ai-with-heartbeat-cron-memory-14g9
14. Relato de praticante (vende curso): https://dev.to/talon8575/the-5-layer-memory-architecture-that-keeps-our-ai-agent-running-247-without-forgetting-3a44
