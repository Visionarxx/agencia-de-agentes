# Pesquisa: qual é o "Duet" e como se monta agente nele

Data da pesquisa: 12/12/2026. Confiança na identificação: média. Há dois candidatos fortes e não dá para cravar sem uma pergunta ao dono.

## 1. Quem é o "Duet"

Fatos (com fonte):

- **Duet (duet.so), hoje Bento.** O domínio duet.so redireciona (308) para heybento.ai. O guia oficial ainda traz a âncora "getting-started-with-duet" e o G2 registra "Bento (originally called Duet)". A troca de nome é de fim de outubro, começo de novembro de 2026. É um espaço de trabalho em nuvem com vários agentes numa máquina sempre ligada, com agenda, memória, arquivos e integrações.
- **Claude Duet (Anthropic).** Lançado em 21/10/2026. É um agente pessoal proativo que roda num computador em nuvem. A central de ajuda lista o Brasil entre os países atendidos, nos planos Pro, Max, Ultra e Team. Há divergência entre fontes sobre o número de países (5 ou 153); o Brasil aparece nas duas.
- **Descartados.** Duet AI do Google virou Gemini em 2024. Dust (dust.tt) é construtor de agentes para empresa, com gatilhos e agenda, mas o nome não bate. Open Duet (código aberto, auto-hospedado, experimental) e OpenDuet da CopilotKit (descontinuado) são nichos.

Opinião: para "montar vários agentes dentro, 24 horas", o encaixe melhor é o **Bento (ex-Duet)**, porque ele tem vários agentes nomeados na barra lateral. O Claude Duet é um agente só, com rotinas. Mas o dono pode muito bem estar falando do Claude Duet, que chegou ao Brasil agora. Estimativa minha: 55% Bento, 40% Claude Duet, 5% outro.

## 2. Bento (ex-Duet): como funciona

Fatos:

- **Estrutura.** Cada assinatura é um workspace: uma máquina Linux em nuvem sempre ligada, com os agentes, os arquivos, a memória compartilhada e os apps hospedados. "Um agente é um conjunto de arquivos numa pasta."
- **Tela.** Agentes na barra lateral, cada um com seus chats (sessões duráveis). Ao lado da sessão ficam as abas Files, Desktop e Train. Drive e Integrations são compartilhados pelo workspace.
- **Instruções.** Arquivos de instruções e playbooks no Drive, editáveis como qualquer arquivo. A aba Train guarda fatos duráveis, fontes conectadas e os Guardrails.
- **Guardrails.** Texto livre na aba Train, com o botão "Test a message". A plataforma checa cada mensagem antes de o agente ver. Donos e editores pulam a checagem por padrão.
- **Ferramentas.** "3.000+ apps" (citados: Gmail, Google Drive, Calendar, Slack, Notion, HubSpot, Salesforce, Attio, Trello, Asana, Linear). Conexão em Integrations, botão Connect, por autorização. Navegador próprio, pesquisa na web, execução de código, geração de imagem, vídeo e voz. CLI e servidor MCP para agentes externos (Claude Code, Codex) usarem o workspace.
- **Agenda.** Pede-se no chat: o agente cria um cron no servidor e grava o resultado na sessão e nos arquivos. Lista, altera e apaga pelo chat. Tarefas por webhook são citadas.
- **Memória e arquivos.** Drive persistente com busca, Train para fatos, backup exportável com destino no Google Drive.
- **Times.** O agente abre "side chats" para trabalho paralelo, visíveis em Lineage (Needs you, Running, Finished). Um workspace por cliente é o modelo sugerido para agências.
- **Canais do dono.** App web (desktop e celular), ditado por voz, app de Mac, bot no Discord por agente ("Connect to a messenger").
- **Preço.** Starter US$ 20, Pro US$ 50, Max US$ 200 por mês, por workspace, sem cobrança por pessoa. Créditos mensais que não acumulam. Limite de workspaces criados: 1, 3 e 10.
- **O que não vi documentado.** WhatsApp, Instagram e Meta Ads como integração nomeada, formulário de criação de agente campo a campo, fila de aprovação por ação, e conversa direta entre agentes diferentes. O próprio Bento diz que não oferece RBAC, política nem log de auditoria sobre servidores MCP de terceiros.

## 3. Claude Duet: como funciona

Fatos (central de ajuda da Anthropic):

- **Estrutura.** Um agente só, numa conversa principal contínua. Dá para abrir canais por assunto, todos com a mesma memória. Abas Tasks (lista compartilhada) e Make (arquivos prontos).
- **Instruções.** Settings, Rules (ou "Rules and instructions"), ou dizendo no chat. Memória, skills, plugins e conectores vêm da conta Claude.
- **Ferramentas.** Conectores do Claude (Gmail, Calendar, Drive, Slack, HubSpot, QuickBooks, Docusign, Calendly, conectores MCP personalizados) e navegador em nuvem para o que não tem conector.
- **Agenda.** Resumo da manhã, checagens a cada poucas horas e rotinas pedidas no chat ("toda sexta às 15h..."). Não reage em tempo real.
- **Aprovações.** Cartão com recomendação e "Allow once", mais regras permanentes. Sempre pede antes de pagar.
- **Canais.** Apps de iPhone, Android, Mac e web (claude.ai/duet), texto e voz.
- **Preço e limites.** Incluído no plano, consome os limites semanais. No limite, resumo e checagens param. Não liga, não manda SMS, não cita WhatsApp, não negocia ativos, não move dinheiro entre contas. Sem construtor de vários agentes.

## Ficha de montagem

**Bento (ex-Duet), por agente.** Opinião minha sobre a ordem; os campos vêm das telas documentadas, e a tela exata de criação não está pública.

1. Workspace (da agência ou do cliente)
2. Nome do agente (aparece na barra lateral)
3. Arquivo de instruções (o prompt do agente, na pasta dele)
4. Playbooks (arquivos do Manual que ele segue)
5. Train: fatos duráveis
6. Train: fontes conectadas
7. Train: Guardrails, testados em "Test a message"
8. Integrations: apps conectados
9. Nível de qualidade (Max, Standard, Economy)
10. Tarefas agendadas (uma frase por tarefa, com horário e destino do resultado)
11. Messenger (Discord) e quem pode usar
12. Quem pode abrir os chats

**Claude Duet, por papel** (não há agente separado): nome da rotina, texto da rotina com horário, regras em Settings/Rules, conectores ligados, skill ou plugin com o playbook, canal do assunto, o que pode fazer sem perguntar.

## O que isso muda no desenho

1. Perguntar ao dono uma coisa só: é o Bento (duet.so) ou o Claude Duet. Até lá, desenhar para servir nos dois.
2. Cada ficha precisa de dois blocos colados em lugares diferentes: instruções (prompt) e guardrails (o que recusa).
3. A agenda de cada agente vira uma lista de frases, uma por tarefa, com horário, o que ler, o que gravar e onde.
4. Gatilho em tempo real não é garantido. Resposta rápida a lead no WhatsApp precisa de uma ferramenta de atendimento fora da plataforma, e o agente trabalha sobre o registro dela.
5. WhatsApp, Instagram e Meta Ads devem entrar como "capacidade a confirmar": testar a conexão antes de prometer o processo.
6. O estado (Quadro, Dossiê, Diário, Manual) deve ser arquivo ou planilha em pasta compartilhada, que é o que os dois produtos leem bem.
7. Passagem de trabalho entre agentes se faz por arquivo ou cartão no Quadro, não por conversa direta entre agentes.
8. No Claude Duet, os "agentes" viram rotinas, skills e canais de um agente só: o organograma precisa de uma versão compacta com poucos papéis.
9. No Bento, um workspace por cliente isola dados, mas o plano limita workspaces (10 no Max): agentes por cliente devem ser poucos.
10. A Fila do dono precisa existir como arquivo ou app próprio, porque só o Claude Duet tem cartão de aprovação nativo.
11. Custo é por crédito ou por limite semanal: rotina de hora em hora é cara. Preferir poucas rodadas por dia e nível Economy para sentinelas.
12. O canal do dono é o app no celular. O Plantão precisa de um caminho que avise mesmo com o agente parado (e-mail ou notificação do app).
13. Primeiro teste de cada agente deve rodar em "Test a message" ou em rotina manual antes de ligar a agenda.

## Fontes

- https://duet.so/ (redireciona para https://heybento.ai/)
- https://heybento.ai/llms.txt
- https://heybento.ai/guides/how-to-build-your-ai-command-center.md
- https://heybento.ai/changelog/2026-12-11.md
- https://heybento.ai/changelog/2026-11-05.md
- https://heybento.ai/use-cases/agencies.md
- https://heybento.ai/pricing.md
- https://heybento.ai/about.md
- https://heybento.ai/blog/claude-duet-alternatives.md
- https://www.g2.com/sellers/bento-2026-11-01
- https://support.claude.com/en/articles/17631495-get-started-with-claude-duet
- https://9to5mac.com/2026/10/21/anthropic-takes-on-chatgpt-dots-and-meta-muse-with-claude-duet/
- https://felloai.com/claude-duet/
- https://docs.dust.tt/docs/user-documentation/agents/triggers/schedules.md
- https://www.everydev.ai/tools/open-duet
- https://workspace.google.com/blog/product-announcements/duet-ai-in-workspace-now-available
