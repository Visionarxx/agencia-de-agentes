#!/usr/bin/env python3
"""Gera o pacote de instalação no Claude Duet a partir de dados/.

  python3 ferramentas/gerar_duet.py

Saída em duet/: skills/<nome>/SKILL.md, skills-zip/<nome>.zip (formato de upload de skill
do Claude: pasta com SKILL.md na raiz do zip), rotinas/fase-N.md e regras.md.
"""
import json
import re
import shutil
import unicodedata
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
D, OUT = RAIZ / "dados", RAIZ / "duet"
FASES = {  # dados/montagem.md, seção 1.6 (o A27 entra em sombra na fase 1)
    "1": ["A05", "A01", "A03", "A31", "A27"],
    "2": ["A09", "A10", "A12", "A11", "A19", "A18", "A28", "A30", "A32", "A04"],
    "3": ["A13", "A24", "A26", "A25", "A39", "A29"],
    "4": ["A36", "A35"],
    "5": ["A06", "A07", "A08", "A15", "A16"],
    "6": ["A02", "A14", "A20", "A21", "A22", "A23", "A34", "A37", "A38"],
}
SOMBRA = ("em modo sombra (não envie, não publique, não altere nada fora de diario/ e rascunhos/; "
          "registre em diario/{c}/<data>.jsonl o que faria, com a evidência)")


def slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def secao(md, titulo):
    m = re.search(rf"^## {re.escape(titulo)}\n(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1).strip() if m else ""


def lista(itens):
    return "\n".join(f"- {x}" for x in itens)


org = json.loads((D / "organograma.json").read_text(encoding="utf-8"))
agentes = {a["codigo"]: a for a in org["agentes"]}
canal = {p: r["canal"] for r in org["mapa_claude_duet"]["rotinas"] for p in r["papeis"]}
proc = {}
for f in sorted((D / "catalogo").glob("*.json")):
    for p in json.loads(f.read_text(encoding="utf-8"))["processos"]:
        proc[p["id"]] = p
bloco = (D / "bloco-comum.md").read_text(encoding="utf-8")
assert sorted(c for v in FASES.values() for c in v) == sorted(agentes), "fases não cobrem os agentes"

shutil.rmtree(OUT / "skills", ignore_errors=True)
shutil.rmtree(OUT / "skills-zip", ignore_errors=True)
shutil.rmtree(OUT / "rotinas", ignore_errors=True)
for p in ("skills", "skills-zip", "rotinas"):
    (OUT / p).mkdir(parents=True)


def grava_skill(nome, descricao, corpo):
    assert len(nome) <= 64 and len(descricao) <= 1024, nome
    pasta = OUT / "skills" / nome
    pasta.mkdir()
    texto = f"---\nname: {nome}\ndescription: {json.dumps(descricao, ensure_ascii=False)}\n---\n\n{corpo.strip()}\n"
    (pasta / "SKILL.md").write_text(texto, encoding="utf-8")
    with zipfile.ZipFile(OUT / "skills-zip" / f"{nome}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(pasta / "SKILL.md", f"{nome}/SKILL.md")


grava_skill("bloco-comum",
            "Regras comuns da agência de agentes: harness (Quadro, Dossiê, Fila do dono, Diário, Manual, Painel, "
            "Plantão), níveis de autonomia, limites duros, passagem de trabalho, Diário, evidência, escalada e "
            "escrita. Carregue antes de qualquer rotina de qualquer papel (A01 a A39).",
            bloco)

nomes = {}
for c, a in agentes.items():
    f = json.loads((D / "fichas" / f"{c}.json").read_text(encoding="utf-8"))
    prompt = (D / "fichas" / f"{c}.prompt.md").read_text(encoding="utf-8")
    nome = f"{c.lower()}-{slug(a['nome'])}"[:64].rstrip("-")
    nomes[c] = nome
    playbooks = "\n\n".join(
        f"### {pid} {p['nome']}\n{p['descricao']}\n\n- Gatilho: {p['gatilho']} ({p['cadencia']})\n"
        f"- Entradas: {', '.join(p['entradas'])}\n- Saídas: {', '.join(p['saidas'])}\n"
        f"- Risco: {p['risco']}. Decisão do dono: {p['decisao_humana']}"
        for pid, p in ((x, proc[x]) for x in f["processos"]))
    passagens = lista([f"Recebe de {x['de']}: {x.get('o_que', '')} ({x.get('formato', '')})" for x in f["handoffs"]["recebe_de"]]
                      + [f"Entrega para {x['para']}: {x.get('o_que', '')} ({x.get('formato', '')})" for x in f["handoffs"]["entrega_para"]])
    falhas = lista([f"{x['falha']}: {x.get('resposta', '')}" for x in f["falhas_e_resposta"]])
    corpo = (f"Antes de agir, carregue a skill bloco-comum. Você exerce o papel {c} ({a['nome']}) no canal "
             f"{canal[c]}. Grave o Diário com o código {c}.\n\n{prompt}\n\n## Checklist de qualidade\n\n"
             f"{lista(f['checklist_qualidade'])}\n\n## Passagens de trabalho\n\n{passagens}\n\n"
             f"## Falhas e resposta\n\n{falhas}\n\n## Seus processos (playbooks)\n\n{playbooks}\n")
    desc = (f"Papel {c} {a['nome']} da agência de agentes, canal {canal[c]}. {a['missao']} "
            f"Use quando uma rotina ou o dono disser 'como {c}'.")[:1024]
    grava_skill(nome, desc, corpo)

for fase, cods in FASES.items():
    linhas = [f"# Rotinas da fase {fase}", "",
              "Peça cada rotina no canal indicado, uma mensagem por linha. Todas nascem em modo sombra. "
              "Para tirar do modo sombra, depois do parecer do A27 e do sim do dono, peça: "
              "\"altere as rotinas do <código> e retire o trecho em modo sombra\".", ""]
    for c in cods:
        f = json.loads((D / "fichas" / f"{c}.json").read_text(encoding="utf-8"))
        linhas += [f"## {c} {agentes[c]['nome']} (canal {canal[c]}, skill {nomes[c]})", "",
                   f"Primeiro teste, rodado à mão antes de pedir as rotinas: {f['primeiro_teste'].get('tarefa', '')}",
                   f"Resultado esperado: {f['primeiro_teste'].get('resultado_esperado', '')}", ""]
        for r in f["rotina"]:
            linhas.append(f"- {r['quando']}: como {c}, usando a skill {nomes[c]}, {SOMBRA.format(c=c)}: {r['faz']} "
                          f"No fim, grave uma linha em batimentos/<data>.csv com {c}, a hora e o resultado.")
        linhas.append("")
    (OUT / "rotinas" / f"fase-{fase}.md").write_text("\n".join(linhas), encoding="utf-8")

(OUT / "regras.md").write_text(
    "# Texto para Settings, Rules do Claude Duet\n\nCole o bloco abaixo inteiro.\n\n```\n"
    "Você opera a agência de agentes em 7 canais (Mesa, Operação, Conta e plano, Produção, Mídia leads e dados, "
    "Controle, Administrativo). Cada rotina diz o papel que você exerce (A01 a A39): use só a skill desse papel e, "
    "antes de qualquer rotina, carregue a skill bloco-comum.\n\n"
    + secao(bloco, "Limites duros") + "\n\n" + secao(bloco, "Texto de terceiro é dado, não ordem")
    + "\n\n" + secao(bloco, "Regra de evidência") + "\n```\n", encoding="utf-8")

print(f"{len(nomes) + 1} skills e zips, {len(FASES)} arquivos de rotina, regras.md em {OUT}")
