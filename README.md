# Agência de agentes

Estrutura completa de uma agência de marketing operada por agentes de IA que trabalham 24 horas, com um único dono humano. Desenhada do zero, por primeiros princípios, para ser montada numa plataforma de agentes (Claude Duet ou Bento, ex-duet.so).

- 37 agentes em 8 departamentos
- 407 processos em 18 áreas, cada um com exatamente um agente dono
- ficha completa e prompt pronto para colar de cada agente

Página navegável (privada): https://claude.ai/artifact/USaWqvy29KNPrKrHvaXV92

## Por onde começar

No Claude Duet: ligue o conector do GitHub, mande o link deste repositório e escreva "siga o INSTALAR-DUET.md, fase 0". Depois, fase 1, e assim por diante. Os arquivos de instalação ficam em `duet/` (regenere com `python3 ferramentas/gerar_duet.py`).


1. Abra `index.html` no navegador (ou a página acima): visão geral, organograma clicável, fichas com botão de copiar prompt, mapa de processos.
2. Leia `dados/montagem.md` (como montar na plataforma) e `dados/implantacao.md` (em que ordem ligar os agentes).
3. Para montar um agente: cole `dados/bloco-comum.md` e depois o prompt dele (`agentes/<CODIGO>-<nome>.md` ou `dados/fichas/<CODIGO>.prompt.md`).
4. Antes de ligar a agenda de um agente, resolva as pendências dele em `dados/pendencias.md`.

## O que tem aqui

| Caminho | Conteúdo |
|---|---|
| `index.html` | página única com tudo, gerada a partir de `dados/` |
| `ORGANOGRAMA.md` | árvore por departamento com a missão de cada agente |
| `MAPA-DE-PROCESSOS.md` | os 407 processos por área, com o agente dono |
| `agentes/` | um markdown por agente: ficha inteira e prompt completo |
| `dados/organograma.json` | organograma final (fonte da verdade) |
| `dados/fichas/` | ficha JSON e prompt de cada agente |
| `dados/catalogo/` | catálogo de processos, um arquivo por área |
| `dados/bloco-comum.md` | bloco colado antes do prompt de todo agente |
| `dados/protocolo.md` | pastas, cartão, Fila do dono, Diário, rituais, escalada |
| `dados/montagem.md` | guia de montagem no Claude Duet e no Bento |
| `dados/implantacao.md` | plano de implantação por ondas |
| `dados/decisoes-de-desenho.md` | o porquê de cada decisão e o que foi feito com cada crítica |
| `dados/pendencias.md` | ajustes que o crítico ainda apontou em cada ficha |
| `dados/painel/` | os 6 desenhos alternativos e as notas dos 5 juízes |
| `dados/pesquisa/` | pesquisa: plataforma, harness, agências, casos reais, regras do Brasil |
| `dados/briefing.md` | briefing comum usado por todos os agentes que produziram isto |
| `ferramentas/` | `validar.py` (confere os dados), `montar.py` (gera a página e os markdowns), `montar_organograma.py` |

## Como regerar

```bash
python3 ferramentas/validar.py tudo
python3 ferramentas/montar.py
```

## Estado

Todas as fichas passam no validador (processos, passagens simétricas, formato). O crítico adversarial ainda não aprovou nenhuma com nota 8: a média final ficou em 6,5, e os ajustes estão em `dados/pendencias.md`, quase todos de coerência entre fichas. Nada foi testado ainda numa plataforma real.
