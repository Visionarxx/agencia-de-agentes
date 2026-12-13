#!/usr/bin/env python3
"""Valida os dados da agência de agentes (pasta ../dados).

  validar.py catalogo <AREA>   um arquivo de área do catálogo
  validar.py desenho <N>       um desenho do painel
  validar.py org               o organograma (inclui cobertura do catálogo)
  validar.py ficha <CODIGO>    a ficha e o prompt de um agente
  validar.py tudo              tudo, mais a simetria das passagens entre fichas

Imprime OK e sai com 0, ou lista os erros e sai com 1.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

DADOS = Path(__file__).resolve().parent.parent / "dados"
AREAS = "DIR MKT VEN ONB EST CON CRI MID WEB CRM DAD ATE OPS FIN JUR PES TEC DON".split()
CADENCIAS = {"continuo", "diario", "semanal", "quinzenal", "mensal", "trimestral", "anual", "por_evento"}
TIPOS = {"orquestrador", "especialista", "revisor", "sentinela", "apoio"}
# travessão, meia-risca ou hífen solto entre palavras (marcador de lista no começo da linha passa)
PROIBIDO = re.compile(r"—|–|(?<=\S) - (?=\S)")
ERROS = []


def erro(msg):
    ERROS.append(msg)


def ler(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception as ex:
        erro(f"{Path(p).name}: não abriu como JSON ({ex})")


def escrita(texto, onde):
    m = PROIBIDO.search(texto)
    if m:
        erro(f"{onde}: travessão ou hífen com espaços em '{texto[max(0, m.start() - 40):m.end() + 40]}'")


def exige(d, campos, onde):
    for k, tipo in campos.items():
        if not isinstance(d.get(k), tipo) or not d[k]:
            erro(f"{onde}: campo '{k}' ausente, vazio ou de tipo errado")


def um_de(d, k, validos, onde):
    if d.get(k) not in validos:
        erro(f"{onde}: '{k}' deve ser um de {sorted(map(str, validos))}")


def catalogo(area):
    p = DADOS / "catalogo" / f"{area}.json"
    d = ler(p)
    if d is None:
        return
    if area not in AREAS or d.get("area") != area:
        erro(f"{p.name}: 'area' deve ser {area}, uma das 18 áreas")
    procs = d.get("processos")
    if not isinstance(procs, list) or not procs:
        return erro(f"{p.name}: lista 'processos' vazia")
    vistos = set()
    for x in procs:
        pid = str(x.get("id"))
        onde = f"{p.name} {pid}"
        if not re.fullmatch(re.escape(area) + r"-\d\d", pid) or pid in vistos:
            erro(f"{onde}: id inválido ou repetido (use {area}-01, {area}-02...)")
        vistos.add(pid)
        exige(x, {"nome": str, "descricao": str, "gatilho": str, "decisao_humana": str,
                  "entradas": list, "saidas": list, "capacidades": list}, onde)
        um_de(x, "cadencia", CADENCIAS, onde)
        um_de(x, "risco", {"baixo", "medio", "alto"}, onde)
    escrita(json.dumps(d, ensure_ascii=False), p.name)


def processos():
    r = {}
    for f in sorted((DADOS / "catalogo").glob("*.json")):
        for x in (ler(f) or {}).get("processos", []):
            r[x.get("id")] = x.get("nome")
    return r


def desenho(n):
    p = DADOS / "painel" / f"desenho-{n}.json"
    d = ler(p)
    if d is None:
        return
    exige(d, {"filosofia": str, "resumo": str, "departamentos": list, "agentes": list,
              "coordenacao": str, "portoes_humanos": list}, p.name)
    for ag in d.get("agentes", []):
        exige(ag, {"codigo": str, "nome": str, "missao": str, "areas": list, "reporta_a": str},
              f"{p.name} {ag.get('codigo')}")
    cobertas = {a for ag in d.get("agentes", []) for a in ag.get("areas") or []}
    falta = [a for a in AREAS if a not in cobertas]
    if falta:
        erro(f"{p.name}: áreas sem agente: {falta}")
    escrita(json.dumps(d, ensure_ascii=False), p.name)


def agentes():
    d = ler(DADOS / "organograma.json") or {}
    return d, {a.get("codigo"): a for a in d.get("agentes", [])}


def org():
    d, ags = agentes()
    if not d:
        return {}
    exige(d, {"resumo": str, "departamentos": list, "agentes": list, "portoes_humanos": list,
              "fluxos_principais": list}, "organograma")
    if len(ags) != len(d.get("agentes", [])):
        erro("organograma: código de agente repetido")
    deps = {x.get("id") for x in d.get("departamentos", [])}
    validos = set(ags) | {"DONO"}
    dono = Counter()
    for c, a in ags.items():
        onde = f"organograma {c}"
        if not re.fullmatch(r"A\d\d", str(c)):
            erro(f"{onde}: código deve ser A01, A02...")
        exige(a, {"nome": str, "missao": str, "rotina_resumida": str, "processos": list, "ferramentas": list}, onde)
        um_de(a, "departamento", deps, onde)
        um_de(a, "tipo", TIPOS, onde)
        um_de(a, "escopo", {"agencia", "por_cliente"}, onde)
        um_de(a, "autonomia", {"N0", "N1", "N2", "N3"}, onde)
        if a.get("reporta_a") not in validos - {c}:
            erro(f"{onde}: 'reporta_a' deve ser DONO ou o código de outro agente")
        for lado, volta in (("entrega_para", "recebe_de"), ("recebe_de", "entrega_para")):
            for alvo in a.get(lado) or []:
                if alvo not in validos:
                    erro(f"{onde}: {lado} cita {alvo}, que não existe")
                elif alvo != "DONO" and c not in (ags[alvo].get(volta) or []):
                    erro(f"{onde}: {lado} {alvo}, mas {alvo} não lista {c} em {volta}")
        dono.update(a.get("processos") or [])
        chefe, passos = a.get("reporta_a"), 0
        while chefe in ags and passos < 30:
            chefe, passos = ags[chefe].get("reporta_a"), passos + 1
        if chefe != "DONO":
            erro(f"{onde}: a linha de comando não chega ao DONO")
    cat = processos()
    sem = [i for i in cat if not dono[i]]
    dup = [i for i in cat if dono[i] > 1]
    fora = [i for i in dono if i not in cat]
    if sem:
        erro(f"organograma: {len(sem)} processos sem dono: {sem}")
    if dup:
        erro(f"organograma: processos com mais de um dono: {dup}")
    if fora:
        erro(f"organograma: processos que não existem no catálogo: {fora}")
    escrita(json.dumps(d, ensure_ascii=False), "organograma")
    return ags


def ficha(cod, ags):
    p = DADOS / "fichas" / f"{cod}.json"
    pm = DADOS / "fichas" / f"{cod}.prompt.md"
    d = ler(p)
    if d is None:
        return {}
    exige(d, {"codigo": str, "nome": str, "missao": str, "responsabilidades": list, "rotina": list,
              "gatilhos": list, "entradas": list, "saidas": list, "ferramentas": list, "handoffs": dict,
              "autonomia": dict, "kpis": list, "checklist_qualidade": list, "memoria": list,
              "falhas_e_resposta": list, "primeiro_teste": dict, "processos": list}, p.name)
    a = ags.get(cod)
    if not a or d.get("codigo") != cod:
        erro(f"{p.name}: código não bate com o organograma")
    else:
        meus, deles = set(d.get("processos") or []), set(a.get("processos") or [])
        if meus != deles:
            erro(f"{p.name}: processos diferentes do organograma "
                 f"(faltam {sorted(deles - meus)}, sobram {sorted(meus - deles)})")
        for lado, chave in (("recebe_de", "de"), ("entrega_para", "para")):
            citados = {x.get(chave) for x in (d.get("handoffs") or {}).get(lado) or []}
            for alvo in citados - set(ags) - {"DONO"}:
                erro(f"{p.name}: handoffs.{lado} cita {alvo}, que não existe")
            for alvo in set(a.get(lado) or []) - citados:
                erro(f"{p.name}: o organograma prevê {lado} {alvo} e a ficha não descreve")
    for k in ("faz_sozinho", "pede_aprovacao", "nunca_faz"):
        if not (d.get("autonomia") or {}).get(k):
            erro(f"{p.name}: autonomia.{k} vazio")
    escrita(json.dumps(d, ensure_ascii=False), p.name)
    if not pm.exists():
        erro(f"{pm.name}: o arquivo do prompt não existe")
    else:
        t = pm.read_text(encoding="utf-8")
        if len(t) < 3000:
            erro(f"{pm.name}: prompt curto demais ({len(t)} caracteres, mínimo 3000)")
        escrita(t, pm.name)
    return d


def main():
    cmd, arg = (sys.argv[1:] + ["", ""])[:2]
    if cmd == "catalogo":
        catalogo(arg)
    elif cmd == "desenho":
        desenho(arg)
    elif cmd == "org":
        org()
    elif cmd == "ficha":
        ficha(arg, agentes()[1])
    elif cmd == "tudo":
        for a in AREAS:
            catalogo(a)
        ags = org()
        fichas = {c: ficha(c, ags) for c in ags}
        pares = (("entrega_para", "para", "recebe_de", "de"), ("recebe_de", "de", "entrega_para", "para"))
        for c, d in fichas.items():
            for lado, chave, volta, chave_volta in pares:
                for x in (d.get("handoffs") or {}).get(lado) or []:
                    b = x.get(chave)
                    la = {y.get(chave_volta) for y in (fichas.get(b, {}).get("handoffs") or {}).get(volta) or []}
                    if b in fichas and c not in la:
                        erro(f"fichas: {c} tem {lado} {b}, mas a ficha {b} não descreve {volta} {c}")
        print(f"{len(processos())} processos, {len(ags)} agentes, {sum(1 for d in fichas.values() if d)} fichas")
    else:
        sys.exit(__doc__)
    if ERROS:
        print("\n".join("ERRO: " + e for e in ERROS))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
