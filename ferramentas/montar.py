#!/usr/bin/env python3
"""Monta a entrega da agência de agentes a partir dos dados (pasta ../dados).

  montar.py [--dados DIR] [--saida DIR]    padrões: ../dados e a raiz do projeto
  montar.py --autoteste                    confere as funções de texto e sai

Gera na saída: index.html (um arquivo só, sem pedido externo), agentes/<CODIGO>-<nome>.md,
ORGANOGRAMA.md e MAPA-DE-PROCESSOS.md. Dado incompleto não interrompe: a página mostra o que
existe e o terminal lista no fim o que faltou.
"""
import argparse
import html
import json
import re
import unicodedata
from datetime import datetime
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
TITULO = "Estrutura da agência de agentes"
AREAS = "DIR MKT VEN ONB EST CON CRI MID WEB CRM DAD ATE OPS FIN JUR PES TEC DON".split()
CADENCIAS = "continuo diario semanal quinzenal mensal trimestral anual por_evento".split()
NIVEIS = {"N0": "Observa", "N1": "Rascunha", "N2": "Executa o reversível", "N3": "Prepara e pede o sim"}
ROTULOS = {"continuo": "contínuo", "diario": "diário", "por_evento": "por evento", "medio": "médio",
           "agencia": "agência", "por_cliente": "por cliente"}
CAMPOS = ("missao responsabilidades rotina gatilhos entradas saidas ferramentas handoffs autonomia kpis "
          "checklist_qualidade memoria falhas_e_resposta primeiro_teste processos").split()
DOCS = [("protocolo", "Protocolo", "protocolo.md"), ("bloco-comum", "Bloco comum", "bloco-comum.md"),
        ("montagem", "Montagem", "montagem.md"), ("implantacao", "Implantação", "implantacao.md"),
        ("decisoes", "Decisões de desenho", "decisoes-de-desenho.md"), ("pendencias", "Pendências", "pendencias.md")]
AG, PROC, DEPS, FILHOS, FALTAS = {}, {}, {}, {}, {}


# ---------- texto e leitura ----------

def txt(x):
    """Qualquer valor vira texto: o dado pode chegar com o tipo errado e a página não pode quebrar."""
    if x is None:
        return ""
    if isinstance(x, dict):
        return "; ".join(f"{k}: {txt(v)}" for k, v in x.items())
    if isinstance(x, (list, tuple)):
        return ", ".join(txt(v) for v in x)
    return str(x).strip()


def lista(x):
    return x if isinstance(x, list) else ([] if x in (None, "") else [x])


def e(x):
    return html.escape(txt(x), quote=True)


def rot(v):
    return ROTULOS.get(txt(v), txt(v))


def ident(x):
    """Texto em minúsculas, sem acento, só letras, números e hífen: serve de id na página e de nome de arquivo."""
    s = "".join(ch for ch in unicodedata.normalize("NFD", txt(x)) if unicodedata.category(ch) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def numero(n):
    return f"{n:,}".replace(",", ".")


def plural(n, um, varios):
    return f"{numero(n)} {um if n == 1 else varios}"


def falta(categoria, item):
    FALTAS.setdefault(categoria, []).append(item)


def ler_json(p):
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except (OSError, ValueError) as ex:
        return falta("arquivos que não abriram como JSON", f"{p.name} ({ex})")
    return d if isinstance(d, dict) else falta("arquivos que não abriram como JSON", f"{p.name} (não é um objeto)")


def ler_texto(p):
    try:
        return p.read_text(encoding="utf-8").strip()
    except (OSError, ValueError):
        return ""


def carregar(dados):
    areas = []
    extras = sorted(p.stem for p in (dados / "catalogo").glob("*.json") if p.stem not in AREAS)
    for cod in AREAS + extras:
        p = dados / "catalogo" / f"{cod}.json"
        d = ler_json(p)
        if d is None:
            if not p.exists():
                falta("áreas sem arquivo no catálogo", cod)
            continue
        procs = [x for x in lista(d.get("processos")) if isinstance(x, dict) and x.get("id")]
        areas.append({"area": cod, "nome": txt(d.get("nome")) or cod, "processos": procs})
        for x in procs:
            x["dono"] = ""
            PROC[txt(x["id"])] = x

    org = ler_json(dados / "organograma.json")
    if org is None and not (dados / "organograma.json").exists():
        falta("arquivos principais ausentes", "organograma.json")
    org = org or {}
    for d in lista(org.get("departamentos")):
        if isinstance(d, dict) and d.get("id"):
            DEPS[txt(d["id"])] = {"nome": txt(d.get("nome")) or txt(d["id"]), "missao": txt(d.get("missao"))}
    for a in lista(org.get("agentes")):
        if isinstance(a, dict) and a.get("codigo"):
            AG[txt(a["codigo"])] = dict(a)
    for p in sorted((dados / "fichas").glob("*.json")):
        f = ler_json(p)
        if f is None:
            continue
        if p.stem not in AG:
            falta("fichas de agente que não está no organograma", p.stem)
            AG[p.stem] = {}
        AG[p.stem]["ficha"] = f
        vazios = [k for k in CAMPOS if not f.get(k)]
        if vazios:
            falta("fichas com campo ausente ou vazio", f"{p.stem} ({', '.join(vazios)})")

    em_ordem = {c: AG[c] for c in sorted(AG, key=lambda c: (len(c), c))}
    AG.clear()
    AG.update(em_ordem)
    for c, a in AG.items():
        f = a.setdefault("ficha", None) or {}
        for k in ("nome", "departamento", "reporta_a", "tipo", "escopo", "missao"):
            a[k] = txt(a.get(k)) or txt(f.get(k))
        a["nome"] = a["nome"] or c
        au = a.get("autonomia") or f.get("autonomia")
        a["nivel"] = txt(au.get("nivel") if isinstance(au, dict) else au)
        a["processos"] = [txt(x) for x in lista(a.get("processos")) or lista(f.get("processos"))]
        a["prompt"] = ler_texto(dados / "fichas" / f"{c}.prompt.md")
        if not a["ficha"]:
            falta("agentes sem ficha", c)
        elif not a["prompt"]:
            falta("agentes sem prompt (.prompt.md)", c)
        if a["departamento"] not in DEPS:
            falta("agentes com departamento que não está no organograma", f"{c} ({a['departamento'] or 'vazio'})")
            a["departamento"] = a["departamento"] or "sem"
            DEPS.setdefault(a["departamento"], {"nome": txt(f.get("departamento")) or "Sem departamento", "missao": ""})
        for pid in a["processos"]:
            if pid not in PROC:
                falta("processos citados que não existem no catálogo", f"{pid} (em {c})")
            elif PROC[pid]["dono"]:
                falta("processos com mais de um dono", f"{pid} ({PROC[pid]['dono']} e {c})")
            else:
                PROC[pid]["dono"] = c
        FILHOS.setdefault(a["reporta_a"], []).append(c)

    deps = list(DEPS)
    for filhos in FILHOS.values():
        filhos.sort(key=lambda c: (deps.index(AG[c]["departamento"]), len(c), c))
    alcanca, pilha = set(), ["DONO"]
    while pilha:
        for c in FILHOS.get(pilha.pop(), []):
            if c not in alcanca:
                alcanca.add(c)
                pilha.append(c)
    for c in AG:
        if c not in alcanca:
            falta("agentes fora da linha de comando (reporta_a não chega ao DONO)", c)
    sem_dono = [i for i, p in PROC.items() if not p["dono"]]
    if sem_dono and AG:
        falta("processos sem dono", ", ".join(sem_dono))

    docs = {arq: ler_texto(dados / arq) for _, _, arq in DOCS}
    pesquisa = [(p.name, ler_texto(p)) for p in sorted((dados / "pesquisa").glob("*.md"))]
    return {"org": org, "areas": areas, "docs": docs, "pesquisa": [x for x in pesquisa if x[1]]}


# ---------- pedaços comuns ao HTML e ao markdown ----------

def nome_ag(c):
    c = txt(c)
    return f"{c} {AG[c]['nome']}" if c in AG else c


def nome_proc(i):
    return f"{i} {txt(PROC[i].get('nome'))}" if i in PROC else i


def nivel_txt(a):
    return f"{a['nivel']} ({NIVEIS[a['nivel']]})" if a["nivel"] in NIVEIS else a["nivel"]


def cor(dep):
    return "c%d" % (list(DEPS).index(dep) % 10 + 1)


def linhas(itens, chaves):
    out = []
    for x in lista(itens):
        r = [x.get(k) for k in chaves] if isinstance(x, dict) else []
        out.append(r if any(r) else [x] + [""] * (len(chaves) - 1))
    return out


def ficha_de(a):
    """Sem ficha, monta uma ficha mínima com o que o organograma traz, para o agente não ficar em branco."""
    if a["ficha"]:
        return a["ficha"]
    resumo = a.get("rotina_resumida")
    return {"rotina": [{"quando": "resumo", "faz": resumo}] if resumo else [], "ferramentas": a.get("ferramentas"),
            "handoffs": {"recebe_de": [{"de": c} for c in lista(a.get("recebe_de"))],
                         "entrega_para": [{"para": c} for c in lista(a.get("entrega_para"))]}}


def secoes(a):
    """A ficha numa forma neutra, que o HTML e o markdown percorrem: (título, tipo, dados)."""
    f = ficha_de(a)
    h = f.get("handoffs") if isinstance(f.get("handoffs"), dict) else {}
    au = f.get("autonomia") if isinstance(f.get("autonomia"), dict) else {}

    def passagem(lado, chave):
        return [[nome_ag(r[0])] + r[1:] for r in linhas(h.get(lado), [chave, "o_que", "formato"])]

    tudo = [
        ("Responsabilidades", "lista", lista(f.get("responsabilidades"))),
        ("Rotina", "tabela", (["Quando", "O que faz"], linhas(f.get("rotina"), ["quando", "faz"]))),
        ("Gatilhos", "tabela", (["Evento", "O que faz"], linhas(f.get("gatilhos"), ["evento", "faz"]))),
        ("Entradas", "lista", lista(f.get("entradas"))),
        ("Saídas", "tabela", (["Entrega", "Destino", "Pronto quando"],
                              linhas(f.get("saidas"), ["entrega", "destino", "pronto_quando"]))),
        ("Ferramentas", "tabela", (["Capacidade", "Acesso", "Para quê"],
                                   linhas(f.get("ferramentas"), ["capacidade", "acesso", "para_que"]))),
        ("Passagens de trabalho: recebe de", "tabela", (["De", "O quê", "Formato"], passagem("recebe_de", "de"))),
        ("Passagens de trabalho: entrega para", "tabela", (["Para", "O quê", "Formato"], passagem("entrega_para", "para"))),
        ("Autonomia: " + nivel_txt(a), "colunas", [("Faz sozinho", lista(au.get("faz_sozinho"))),
                                                   ("Pede aprovação", lista(au.get("pede_aprovacao"))),
                                                   ("Nunca faz", lista(au.get("nunca_faz")))]),
        ("Indicadores", "tabela", (["Indicador", "Meta", "Como medir"],
                                   linhas(f.get("kpis"), ["indicador", "meta", "como_medir"]))),
        ("Checklist de qualidade", "lista", lista(f.get("checklist_qualidade"))),
        ("Memória", "lista", lista(f.get("memoria"))),
        ("Falhas e resposta", "tabela", (["Falha", "Resposta"], linhas(f.get("falhas_e_resposta"), ["falha", "resposta"]))),
        ("Primeiro teste", "tabela", (["Tarefa", "Resultado esperado"],
                                      linhas(f.get("primeiro_teste"), ["tarefa", "resultado_esperado"]))),
        ("Processos", "lista", [nome_proc(i) for i in a["processos"]]),
    ]
    return [s for s in tudo if (s[2][1] if s[1] == "tabela" else any(x[1] for x in s[2]) if s[1] == "colunas" else s[2])]


# ---------- HTML ----------

REF = re.compile(r"\b(A\d{2,3}|[A-Z]{3}-\d\d)\b")


def ligar(t):
    """Escapa o texto e liga à ficha ou ao mapa todo código de agente e id de processo que existe."""
    def troca(m):
        c = m.group(1)
        if c in AG:
            return f'<a href="#agente-{ident(c)}" title="{e(AG[c]["nome"])}">{c}</a>'
        if c in PROC:
            return f'<a href="#proc-{ident(c)}" title="{e(PROC[c].get("nome"))}">{c}</a>'
        return c
    return REF.sub(troca, e(t))


INLINE = re.compile(r"`([^`\n]+)`|\[([^\]\n]+)\]\(([^)\s]+)\)|(https?://[^\s<>\"]*[^\s<>\".,;:!?)\]])"
                    r"|\*\*(.+?)\*\*|(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])")


def inline(t):
    out, i = [], 0
    for m in INLINE.finditer(t):
        out.append(ligar(t[i:m.start()]))
        i = m.end()
        cod, rotulo, url, solta, forte, ital = m.groups()
        if cod:
            out.append(f"<code>{e(cod)}</code>")
        elif rotulo:
            ok = url.startswith(("http://", "https://", "#"))
            out.append(f'<a href="{e(url)}" rel="noopener noreferrer">{inline(rotulo)}</a>' if ok else inline(rotulo))
        elif solta:
            out.append(f'<a href="{e(solta)}" rel="noopener noreferrer">{e(solta)}</a>')
        else:
            out.append(f"<strong>{inline(forte)}</strong>" if forte else f"<em>{inline(ital)}</em>")
    out.append(ligar(t[i:]))
    return "".join(out)


ITEM = re.compile(r"(\s*)([-*+]|\d+[.)])\s+(.*)")
BLOCO = re.compile(r"\s*(#{1,6}\s|```|>|\||[-*+]\s|\d+[.)]\s)")


def md_html(texto):
    """Markdown do dia a dia (títulos, listas, tabelas, citação, código, negrito, itálico, link) em HTML."""
    ls, out, i = texto.replace("\r\n", "\n").split("\n"), [], 0
    while i < len(ls):
        l = ls[i]
        if not l.strip():
            i += 1
        elif l.lstrip().startswith("```"):
            j = i + 1
            while j < len(ls) and not ls[j].lstrip().startswith("```"):
                j += 1
            out.append("<pre>" + e("\n".join(ls[i + 1:j])) + "</pre>")
            i = j + 1
        elif re.match(r"#{1,6}\s", l):
            n = min(6, max(3, len(l) - len(l.lstrip("#")) + 1))  # o título da seção já é h2
            out.append(f"<h{n}>{inline(l.strip('# '))}</h{n}>")
            i += 1
        elif re.fullmatch(r"\s*([-*_])(\s*\1){2,}\s*", l):
            out.append("<hr>")
            i += 1
        elif l.lstrip().startswith("|") and i + 1 < len(ls) and re.fullmatch(r"[\s|:-]*-[\s|:-]*", ls[i + 1]):
            j = i + 2
            while j < len(ls) and ls[j].lstrip().startswith("|"):
                j += 1
            cel = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", x.strip().strip("|"))]
                   for x in [l] + ls[i + 2:j]]
            out.append(tabela_html(cel[0], cel[1:], inline))
            i = j
        elif l.lstrip().startswith(">"):
            j = i
            while j < len(ls) and ls[j].lstrip().startswith(">"):
                j += 1
            out.append("<blockquote>" + md_html("\n".join(x.lstrip()[1:].lstrip() for x in ls[i:j])) + "</blockquote>")
            i = j
        elif ITEM.match(l):
            itens = []
            while i < len(ls):
                m = ITEM.match(ls[i])
                if m:
                    itens.append([len(m.group(1).expandtabs(4)), m.group(2), m.group(3)])
                elif ls[i].strip() and ls[i][0] in " \t":
                    itens[-1][2] += " " + ls[i].strip()
                elif not ls[i].strip() and i + 1 < len(ls) and (ITEM.match(ls[i + 1]) or ls[i + 1][:1] in (" ", "\t")):
                    pass  # linha em branco no meio da lista não quebra a numeração
                else:
                    break
                i += 1
            pilha = []
            for rec, marca, t in itens:
                while pilha and rec < pilha[-1][0]:
                    out.append(f"</li></{pilha.pop()[1]}>")
                if pilha and rec == pilha[-1][0]:
                    out.append("</li>")
                else:
                    tag = "ol" if marca[0].isdigit() else "ul"
                    inicio = f' start="{marca[:-1]}"' if tag == "ol" and marca[:-1] != "1" else ""
                    out.append(f"<{tag}{inicio}>")
                    pilha.append((rec, tag))
                out.append("<li>" + inline(t))
            while pilha:
                out.append(f"</li></{pilha.pop()[1]}>")
        else:
            j = i + 1
            while j < len(ls) and ls[j].strip() and not BLOCO.match(ls[j]):
                j += 1
            out.append("<p>" + inline(" ".join(x.strip() for x in ls[i:j])) + "</p>")
            i = j
    return "".join(out)


def tabela_html(cab, lin, fmt=ligar):
    def cel(r, j):
        return r[j] if j < len(r) else ""
    cols = [j for j in range(len(cab)) if any(txt(cel(r, j)) for r in lin)]
    th = "".join(f'<th scope="col">{e(cab[j])}</th>' for j in cols)
    tr = "".join("<tr>" + "".join(f'<td data-r="{e(cab[j])}">{fmt(txt(cel(r, j)))}</td>' for j in cols) + "</tr>"
                 for r in lin)
    return f'<table class="tabela"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


def ul(itens, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{ligar(x)}</li>" for x in itens) + "</ul>"


def paragrafos(t):
    return "".join(f"<p>{ligar(p)}</p>" for p in re.split(r"\n\s*\n", txt(t)) if p.strip())


def chips(a, com_dep=False):
    n = a["nivel"]
    h = f'<span class="chip"><i></i>{e(DEPS[a["departamento"]]["nome"])}</span>' if com_dep else ""
    h += "".join(f'<span class="chip">{e(rot(a[k]))}</span>' for k in ("tipo", "escopo") if a[k])
    if n:
        h += f'<span class="chip nv {n.lower() if n in NIVEIS else ""}" title="{e(NIVEIS.get(n, ""))}">{e(n)}</span>'
    if not a["ficha"]:
        h += '<span class="chip pend">sem ficha</span>'
    return f'<span class="chips">{h}</span>'


def bloco_copia(titulo, alvo, texto, botoes):
    return (f'<div class="prompt-bloco"><div class="prompt-topo"><h4>{e(titulo)} '
            f'<span class="sec">({plural(len(texto.split()), "palavra", "palavras")})</span></h4>{botoes}</div>'
            f'<pre class="prompt" id="{alvo}" tabindex="0" role="region" aria-label="{e(titulo)}">{e(texto)}</pre></div>')


def agente_html(c):
    a = AG[c]
    meta = [("Departamento", e(DEPS[a["departamento"]]["nome"])), ("Reporta a", ligar(nome_ag(a["reporta_a"]))),
            ("Tipo", e(a["tipo"])), ("Escopo", e(rot(a["escopo"]))), ("Autonomia", e(nivel_txt(a)))]
    corpo = '<dl class="meta">' + "".join(f"<div><dt>{r}</dt> <dd>{v}</dd></div>" for r, v in meta if v) + "</dl>"
    if a.get("justificativa"):
        corpo += f'<p class="texto"><span class="sec">Por que existe separado:</span> {ligar(a["justificativa"])}</p>'
    if not a["ficha"]:
        corpo += '<p class="aviso">Ficha ainda não escrita. Abaixo, o que consta no organograma.</p>'
    if a["prompt"]:
        alvo = "prompt-" + ident(c)
        corpo += bloco_copia(f"Prompt de {c}", alvo, a["prompt"],
                             f'<button type="button" class="primario" data-copia="{alvo}" data-com-comum '
                             'title="Bloco comum mais o prompt deste agente">Copiar prompt completo</button>'
                             f'<button type="button" data-copia="{alvo}">Copiar só o prompt do agente</button>')
    elif a["ficha"]:
        corpo += '<p class="aviso">Prompt ainda não escrito.</p>'
    for tit, tipo, dados in secoes(a):
        if tipo == "lista":
            h = ul(dados, "cols")
        elif tipo == "tabela":
            h = tabela_html(*dados)
        else:
            h = '<div class="tres">' + "".join(f'<div class="s{i}"><h5>{e(t)}</h5>{ul(itens)}</div>'
                                              for i, (t, itens) in enumerate(dados)) + "</div>"
        corpo += f'<section class="bloco"><h4>{e(tit)}</h4>{h}</section>'
    return (f'<details class="agente {cor(a["departamento"])}" id="agente-{ident(c)}" data-item '
            f'data-dep="{e(a["departamento"])}"><summary><span class="cod">{e(c)}</span><h3>{e(a["nome"])}</h3>'
            f'{chips(a, True)}<p>{e(a["missao"])}</p></summary><div class="corpo">{corpo}</div></details>')


def arvore_html(codigos, dep_pai, vistos):
    itens = []
    for c in codigos:
        if c in vistos:
            continue
        vistos.add(c)
        a = AG[c]
        dep = a["departamento"]
        rotulo = f'<span class="dep-rot"><i></i>{e(DEPS[dep]["nome"])}</span>' if dep != dep_pai else ""
        itens.append(f'<li class="{cor(dep)}">{rotulo}<a class="no" href="#agente-{ident(c)}"><span class="cod">{e(c)}</span> '
                     f'<b>{e(a["nome"])}</b>{chips(a)}</a>{arvore_html(FILHOS.get(c, []), dep, vistos)}</li>')
    # só a lista mais larga da árvore corre em colunas: colunas aninhadas espremem os níveis de baixo
    n = min(len(itens), 5) if codigos is max(FILHOS.values(), key=len, default=None) else 1
    return f'<ul class="n{n}">' + "".join(itens) + "</ul>" if itens else ""


def opcoes(pares):
    return "".join(f'<option value="{e(v)}">{e(r)}</option>' for v, r in pares)


def filtros(sufixo, o_que, dica, selects, total, rotulo):
    campos = "".join(f'<label for="s-{n}">{e(r)}<select id="s-{n}" name="{n}"><option value="">{todas}</option>'
                     f'{opcoes(pares)}</select></label>' for n, r, todas, pares in selects)
    return (f'<form class="filtros"><label class="busca" for="q-{sufixo}">Buscar {o_que}<input type="search" '
            f'id="q-{sufixo}" name="q" placeholder="{dica}" autocomplete="off"></label>{campos}'
            f'<button type="reset">Limpar</button><output id="n-{sufixo}" data-rotulo="{rotulo}">'
            f'{total} de {total} {rotulo}</output></form>')


def pagina(d, agora):
    org, areas, comum = d["org"], d["areas"], d["docs"]["bloco-comum.md"]
    ordem = list(AG)  # carregar() deixou em ordem de código
    secs = []  # (id, rótulo na navegação, html)

    nums = [("Agentes", len(AG)), ("Departamentos", len(DEPS)), ("Processos", len(PROC)), ("Áreas", len(areas))]
    h = (f'<h1>{e(TITULO)}</h1><p class="sec">Agência de marketing operada por agentes de IA, com um único dono '
         f'humano. Gerado em {agora}.</p><dl class="numeros">'
         + "".join(f"<div><dt>{r}</dt><dd>{numero(n)}</dd></div>" for r, n in nums) + "</dl>")
    esq = f'<h3>Como a agência funciona</h3>{paragrafos(org.get("resumo"))}' if org.get("resumo") else ""
    if org.get("coordenacao"):
        esq += f'<h3>Coordenação</h3>{paragrafos(org["coordenacao"])}'
    dir_ = f'<h3>Tempo do dono</h3>{paragrafos(org["tempo_do_dono"])}' if org.get("tempo_do_dono") else ""
    if lista(org.get("portoes_humanos")):
        dir_ += "<h3>Portões humanos: o que só o dono decide</h3>" + ul(lista(org["portoes_humanos"]))
    h += '<div class="duas">' + "".join(f'<div class="texto">{x}</div>' for x in (esq, dir_) if x) + "</div>"
    if FALTAS:
        h += ('<div class="aviso"><h3>Pendências nos dados</h3><ul>'
              + "".join(f"<li><b>{e(k)}:</b> {e(', '.join(v))}</li>" for k, v in FALTAS.items()) + "</ul></div>")
    secs.append(("visao", "Visão geral", h))

    if AG:
        vistos = set()
        arvore = arvore_html(FILHOS.get("DONO", []), None, vistos)
        soltos = arvore_html([c for c in ordem if c not in vistos], None, vistos)
        leg = "".join(f'<li class="{cor(k)}"><i></i><b>{e(v["nome"])}</b> ({sum(1 for c in ordem if AG[c]["departamento"] == k)})'
                      f' <span>{e(v["missao"])}</span></li>' for k, v in DEPS.items())
        niveis = " ".join(f'<span class="chip nv {k.lower()}">{k}</span> {v}' for k, v in NIVEIS.items())
        h = (f'<ul class="leg">{leg}</ul><p class="sec">Em cada agente: tipo, escopo (a agência toda ou uma instância '
             f'por cliente) e nível de autonomia. {niveis}</p><figure class="org"><div class="dono">DONO '
             f'<small>único humano da operação</small></div>{arvore}')
        if soltos:
            h += f'<p class="aviso">Sem linha de comando até o dono (confira o campo reporta_a):</p>{soltos}'
        h += ('<figcaption class="sec">Cada agente fica abaixo de quem ele responde. A cor da borda e o rótulo '
              'indicam o departamento. Clique num agente para abrir a ficha.</figcaption></figure>')
        secs.append(("organograma", "Organograma", h))

        deps = [(k, f'{v["nome"]} ({sum(1 for c in ordem if AG[c]["departamento"] == k)})') for k, v in DEPS.items()]
        h = ('<p class="texto">Abra um agente para ver a ficha e o prompt. <b>Copiar prompt completo</b> '
             + ("junta o bloco comum e o prompt do agente, na ordem em que vão colados na plataforma."
                if comum else "copia o prompt do agente (ainda não há bloco comum gravado).") + "</p>"
             + filtros("ag", "agente", "nome, código ou texto", [("dep", "Departamento", "Todos", deps)], len(AG), "agentes")
             + '<div class="lista-ag">' + "".join(agente_html(c) for c in ordem) + "</div>")
        secs.append(("agentes", "Agentes", h))

    if PROC:
        corpo = ""
        for ar in areas:
            lin = ""
            for p in ar["processos"]:
                pid, cad, risco = txt(p["id"]), txt(p.get("cadencia")), txt(p.get("risco"))
                dono = ligar(nome_ag(p["dono"])) if p["dono"] else '<span class="chip pend">sem dono</span>'
                lin += (f'<tr id="proc-{ident(pid)}" data-item data-area="{e(ar["area"])}" data-cadencia="{e(cad)}" '
                        f'data-risco="{e(risco)}"><th scope="row"><span class="cod">{e(pid)}</span> '
                        f'<b>{e(p.get("nome"))}</b><br><span class="sec">{ligar(p.get("descricao"))}</span></th>'
                        f'<td data-r="Gatilho">{ligar(p.get("gatilho"))}</td>'
                        f'<td data-r="Cadência"><span class="chip">{e(rot(cad))}</span></td>'
                        f'<td data-r="Risco"><span class="chip risco-{ident(risco)}">{e(rot(risco))}</span></td>'
                        f'<td data-r="Decisão humana">{ligar(p.get("decisao_humana"))}</td>'
                        f'<td data-r="Dono">{dono}</td></tr>')
            corpo += (f'<tbody class="grupo"><tr class="grupo-tit"><th colspan="6" scope="rowgroup"><span class="cod">'
                      f'{e(ar["area"])}</span> {e(ar["nome"])} <span class="sec">('
                      f'{plural(len(ar["processos"]), "processo", "processos")})</span></th></tr>{lin}</tbody>')
        usados = lambda k: {txt(p.get(k)) for p in PROC.values()}
        sel = [("area", "Área", "Todas", [(ar["area"], f'{ar["area"]}: {ar["nome"]}') for ar in areas]),
               ("cadencia", "Cadência", "Todas", [(c, rot(c)) for c in CADENCIAS if c in usados("cadencia")]),
               ("risco", "Risco", "Todos", [(r, rot(r)) for r in ("baixo", "medio", "alto") if r in usados("risco")])]
        cab = "".join(f'<th scope="col">{x}</th>' for x in ("Processo", "Gatilho", "Cadência", "Risco", "Decisão humana", "Dono"))
        cols = "".join(f'<col class="w{i}">' for i in range(6))
        h = (filtros("proc", "processo", "id, nome ou texto", sel, len(PROC), "processos")
             + f'<table class="tabela mapa"><colgroup>{cols}</colgroup><thead><tr>{cab}</tr></thead>{corpo}</table>')
        secs.append(("processos", "Processos", h))

    fluxos = ""
    for fl in lista(org.get("fluxos_principais")):
        nome, passos = (fl.get("nome"), lista(fl.get("passos"))) if isinstance(fl, dict) else (fl, [])
        fluxos += f'<article class="fluxo"><h3>{e(nome)}</h3><ol>' + "".join(f"<li>{ligar(p)}</li>" for p in passos) + "</ol></article>"
    if fluxos:
        secs.append(("fluxos", "Fluxos", f'<div class="fluxos">{fluxos}</div>'))

    for sid, rotulo, arq in DOCS:
        t = d["docs"][arq]
        if not t:
            continue
        if sid == "bloco-comum":
            h = ('<p class="texto">Vai colado antes do prompt de todo agente. O botão <b>Copiar prompt completo</b> '
                 "de cada ficha já junta os dois.</p>"
                 + bloco_copia("Bloco comum", "bloco-comum-texto", t, '<button type="button" class="primario" '
                               'data-copia="bloco-comum-texto">Copiar bloco comum</button>'))
        else:
            h = f'<div class="doc">{md_html(re.sub(r"^#[^#].*", "", t, count=1))}</div>'  # o h1 do arquivo vira o título
            m = re.match(r"#\s+(.+)", t)
            rotulo = (rotulo, m.group(1).strip() if m else rotulo)
        secs.append((sid, rotulo, h))

    if d["pesquisa"]:
        h = '<p class="sec">Material de pesquisa que embasou o desenho. Abra o que quiser ler.</p>'
        for nome, t in d["pesquisa"]:
            m = re.match(r"#\s+(.+)", t)
            h += (f'<details class="ap"><summary>{e(m.group(1).strip() if m else nome)} <span class="sec">({e(nome)})'
                  f'</span></summary><div class="doc">{md_html(re.sub(r"^#[^#].*", "", t, count=1))}</div></details>')
        secs.append(("pesquisa", ("Pesquisa", "Apêndice: pesquisa"), h))

    def nomes(r):  # (rótulo curto da navegação, título da seção)
        return r if isinstance(r, tuple) else (r, r)
    nav = "".join(f'<li><a href="#{i}">{e(nomes(r)[0])}</a></li>' for i, r, _ in secs)
    corpo = "".join(f'<section id="{i}">' + (f"<h2>{e(nomes(r)[1])}</h2>" if i != "visao" else "") + f"{h}</section>"
                    for i, r, h in secs)
    busca = ("Estrutura de uma agência de marketing operada por agentes de IA: organograma, ficha de cada agente com "
             "o prompt pronto para copiar e mapa de processos por área. A pessoa navega pelo organograma, busca e "
             "filtra agentes e processos e copia um prompt por vez para montar na plataforma de agentes. Documento de "
             "trabalho denso, em tema claro ou escuro, também chamado de manual de operação, organograma de agentes "
             "ou catálogo de prompts.")
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITULO)}</title>
<meta name="claude:search" content="{e(busca)}">
<style>{CSS}</style>
</head>
<body>
<a class="pular" href="#visao">Pular para o conteúdo</a>
<nav class="topo" aria-label="Seções"><ul class="pagina">{nav}</ul></nav>
<main class="pagina">{corpo}</main>
<footer class="pagina sec">Gerado em {agora} por ferramentas/montar.py.</footer>
<div id="aviso" class="sr" role="status" aria-live="polite"></div>
<script>{JS}</script>
</body>
</html>
"""


CLARO = ("--fundo:#f4f5f7;--painel:#fff;--painel-2:#e9edf1;--texto:#18202b;--texto-2:#525d6c;--linha:#cfd6de;"
         "--acento:#0b5e73;--sobre-acento:#fff;--realce:#fff1b8;"
         "--ok:#1c7447;--ok-fundo:#e2f3e9;--atencao:#8a5a00;--atencao-fundo:#fbefd3;--critico:#b02a22;--critico-fundo:#fbe5e3;"
         "--d1:#2f6fb7;--d2:#b4541a;--d3:#2a8a57;--d4:#8a4fb5;--d5:#b23a48;--d6:#0f7f8c;--d7:#8a6d00;--d8:#5a5fc7;"
         "--d9:#a2447f;--d10:#5f6b2e;color-scheme:light;")
ESCURO = ("--fundo:#11151b;--painel:#191f28;--painel-2:#232b36;--texto:#e4e9ef;--texto-2:#9ba7b7;--linha:#333e4c;"
          "--acento:#62c4d8;--sobre-acento:#06222a;--realce:#3d3510;"
          "--ok:#6fcf9b;--ok-fundo:#143021;--atencao:#e3b453;--atencao-fundo:#3a2d0e;--critico:#f2928a;--critico-fundo:#401c19;"
          "--d1:#6ea8e6;--d2:#e58a4f;--d3:#5fc08b;--d4:#b98be0;--d5:#e67684;--d6:#4fbac7;--d7:#cdae3a;--d8:#9297f2;"
          "--d9:#d67fb5;--d10:#a3b061;color-scheme:dark;")
CSS = """
:root{
/* plano: barra de seções fixa no topo e coluna única; organograma em árvore indentada que se abre em colunas quando há largura; fichas, mapa e apêndices em linhas densas que abrem no lugar */
@CLARO@
--f-titulo:"Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,serif;
--f-corpo:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
--f-codigo:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,"Liberation Mono",monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){@ESCURO@}}
:root[data-theme="dark"]{@ESCURO@}
*,*::before,*::after{box-sizing:border-box}
html{scroll-padding-top:3.6rem;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--fundo);color:var(--texto);font:.9375rem/1.5 var(--f-corpo)}
[hidden]{display:none!important}
a{color:var(--acento);text-underline-offset:.15em}
:focus-visible{outline:2px solid var(--acento);outline-offset:2px}
h1,h2,h3,h4,h5,p,ul,ol,dl,figure{margin:0}
h1,h2,h3,h4,h5{text-wrap:balance;line-height:1.25}
h1{font:600 1.75rem/1.2 var(--f-titulo)}
h2{font:600 1.4rem/1.25 var(--f-titulo);padding-bottom:.3rem;margin-bottom:.9rem;border-bottom:1px solid var(--linha)}
h3{font-size:1rem}
h4,.dep-rot,.tabela thead th{font:600 .75rem/1.3 var(--f-corpo);letter-spacing:.05em;text-transform:uppercase;color:var(--texto-2)}
.pagina{max-width:76rem;margin:0 auto;padding:0 1rem}
main>section{padding-top:2.2rem}
footer{padding-top:2rem;padding-bottom:2rem;font-size:.8125rem}
.sec{color:var(--texto-2);font-weight:400}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.cod{font:600 .8125rem var(--f-codigo)}
.texto{max-width:68ch}
.texto p+p,.doc p{margin-top:.5rem}
.texto h3{margin:1rem 0 .4rem}
.texto h3:first-child{margin-top:0}
.texto ul,.bloco ul,.aviso ul{padding-left:1.1rem}
.pular{position:absolute;left:-99rem}
.pular:focus{left:1rem;top:.5rem;z-index:9;padding:.4rem .7rem;background:var(--painel)}
.topo{position:sticky;top:0;z-index:5;background:var(--painel);border-bottom:1px solid var(--linha)}
.topo ul{display:flex;gap:.1rem;padding-top:.3rem;padding-bottom:.3rem;list-style:none;overflow-x:auto;white-space:nowrap;scrollbar-width:thin;-webkit-mask-image:linear-gradient(to right,#000 calc(100% - 2rem),transparent);mask-image:linear-gradient(to right,#000 calc(100% - 2rem),transparent)}
.topo li:last-child{padding-right:2rem}
.topo a{display:block;padding:.4rem .6rem;border-radius:4px;color:var(--texto);text-decoration:none;font-size:.875rem;outline-offset:-2px}
.topo a:hover{background:var(--painel-2)}
.numeros{display:grid;grid-template-columns:repeat(auto-fit,minmax(8rem,1fr));gap:.6rem;margin:1rem 0 1.4rem}
.numeros div{padding:.55rem .8rem;background:var(--painel);border:1px solid var(--linha);border-radius:4px}
.numeros dt{font-size:.8125rem;color:var(--texto-2)}
.numeros dd{margin:0;font:600 1.6rem/1.2 var(--f-titulo);font-variant-numeric:tabular-nums}
.duas{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:1.2rem 2.5rem}
.aviso{margin-top:1rem;padding:.5rem .8rem;border-left:3px solid var(--atencao);background:var(--atencao-fundo);font-size:.875rem;overflow-wrap:anywhere}
.chips{display:inline-flex;flex-wrap:wrap;gap:.25rem;vertical-align:middle}
.chip{padding:0 .4rem;border:1px solid var(--linha);border-radius:3px;background:var(--painel-2);font-size:.75rem;line-height:1.5;white-space:nowrap}
.chip i,.dep-rot i,.leg i{display:inline-block;width:.6rem;height:.6rem;margin-right:.35rem;border-radius:2px;background:var(--dep)}
.nv{font-family:var(--f-codigo);font-weight:600}
.nv.n0{background:transparent}
.nv.n1{background:color-mix(in srgb,var(--acento) 14%,var(--painel))}
.nv.n2{background:color-mix(in srgb,var(--acento) 34%,var(--painel))}
.nv.n3{background:var(--acento);border-color:var(--acento);color:var(--sobre-acento)}
.pend,.risco-medio{background:var(--atencao-fundo);border-color:currentColor;color:var(--atencao)}
.risco-baixo{background:var(--ok-fundo);border-color:currentColor;color:var(--ok)}
.risco-alto{background:var(--critico-fundo);border-color:currentColor;color:var(--critico)}
.c1{--dep:var(--d1)}.c2{--dep:var(--d2)}.c3{--dep:var(--d3)}.c4{--dep:var(--d4)}.c5{--dep:var(--d5)}
.c6{--dep:var(--d6)}.c7{--dep:var(--d7)}.c8{--dep:var(--d8)}.c9{--dep:var(--d9)}.c10{--dep:var(--d10)}
.leg{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:.4rem 1.5rem;padding:0;margin-bottom:.8rem;list-style:none;font-size:.875rem}
.leg span{color:var(--texto-2)}
.org{margin-top:1rem;overflow-wrap:anywhere}
.org figcaption{margin-top:.8rem;font-size:.8125rem}
.dono{display:inline-block;padding:.35rem .8rem;border:2px solid var(--texto);border-radius:4px;background:var(--painel);font-weight:700}
.dono small{font-weight:400;color:var(--texto-2)}
/* cada lista de subordinados corre em colunas enquanto couber: no celular vira uma coluna só, indentada */
.org ul{margin:.3rem 0 0 .9rem;padding:0 0 0 .8rem;border-left:1px solid var(--linha);list-style:none;column-width:14rem;column-count:var(--n);column-gap:1.6rem;column-rule:1px solid var(--linha)}
.n1{--n:1}.n2{--n:2}.n3{--n:3}.n4{--n:4}.n5{--n:5}
.org li{padding:.2rem 0;break-inside:avoid}
.no{display:block;max-width:24rem;padding:.3rem .5rem;border:1px solid var(--linha);border-left:4px solid var(--dep);border-radius:4px;background:var(--painel);color:var(--texto);line-height:1.3;text-decoration:none}
.no:hover{border-color:var(--acento) var(--acento) var(--acento) var(--dep)}
.no b{font-weight:600}
.no .chips{display:flex;margin-top:.25rem}
.dep-rot{display:block;margin:.2rem 0}
.filtros{display:flex;flex-wrap:wrap;align-items:end;gap:.5rem .8rem;margin:.8rem 0}
.filtros label{display:grid;gap:.15rem;font-size:.75rem;color:var(--texto-2)}
.filtros .busca{flex:1 1 14rem;max-width:24rem}
.filtros output{padding-bottom:.45rem;font-size:.8125rem;color:var(--texto-2);font-variant-numeric:tabular-nums}
input,select,button{min-height:2.1rem;padding:.3rem .55rem;border:1px solid var(--texto-2);border-radius:4px;background:var(--painel);color:var(--texto);font:inherit;font-size:.875rem}
input,select{width:100%}
button{cursor:pointer}
button:hover{border-color:var(--acento)}
.primario{background:var(--acento);border-color:var(--acento);color:var(--sobre-acento);font-weight:600}
.lista-ag{display:grid;gap:.35rem}
.agente,.ap{border:1px solid var(--linha);border-radius:4px;background:var(--painel);min-width:0;max-width:100%;overflow-wrap:anywhere}
.agente{border-left:4px solid var(--dep)}
summary{display:flex;flex-wrap:wrap;align-items:baseline;gap:.15rem .6rem;padding:.45rem .7rem;cursor:pointer;list-style:none}
summary::-webkit-details-marker{display:none}
summary::before{content:"▸";content:"▸" / "";color:var(--texto-2)}
[open]>summary::before{content:"▾";content:"▾" / ""}
[open]>summary{border-bottom:1px solid var(--linha)}
summary:hover{background:var(--painel-2)}
summary h3{flex:1 1 12rem;min-width:0}
summary p{flex:1 0 100%;color:var(--texto-2);font-size:.875rem}
.agente:target>summary,tr:target{background:var(--realce)}
.ap{margin-top:.4rem}
.ap summary{font-weight:600}
.ap .doc{padding:.2rem .9rem .9rem}
.corpo{display:grid;gap:1rem;padding:.8rem .9rem 1rem;min-width:0}
.meta{display:flex;flex-wrap:wrap;gap:.15rem 1.4rem;font-size:.875rem}
.meta dt{display:inline;color:var(--texto-2)}
.meta dd{display:inline;margin:0}
.bloco{min-width:0}
.bloco h4,.tres h5{margin-bottom:.35rem}
.cols{columns:2 22rem;column-gap:2.2rem}
.cols li,.tres li{break-inside:avoid;padding:.1rem 0}
.tres{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:.6rem}
.tres>div{padding:.5rem .7rem;border:1px solid var(--linha);border-top:3px solid var(--tom);border-radius:4px;background:var(--tom-fundo)}
.tres h5{font-size:.8125rem;color:var(--tom)}
.s0{--tom:var(--ok);--tom-fundo:var(--ok-fundo)}
.s1{--tom:var(--atencao);--tom-fundo:var(--atencao-fundo)}
.s2{--tom:var(--critico);--tom-fundo:var(--critico-fundo)}
.prompt-bloco{min-width:0;border:1px solid var(--linha);border-radius:4px;background:var(--painel-2)}
.prompt-topo{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .6rem;padding:.5rem .6rem;border-bottom:1px solid var(--linha)}
.prompt-topo h4{margin-right:auto}
pre{margin:0;font:.8125rem/1.5 var(--f-codigo);white-space:pre-wrap;overflow-wrap:anywhere;tab-size:2}
.prompt{max-height:22rem;padding:.7rem .8rem;overflow:auto}
.tabela{width:100%;border-collapse:collapse;font-size:.875rem;line-height:1.4}
.tabela th,.tabela td{padding:.35rem .5rem;border-bottom:1px solid var(--linha);text-align:left;vertical-align:top;overflow-wrap:anywhere}
.tabela thead th{border-bottom-color:var(--texto-2)}
.tabela tbody th{font-weight:400}
.tabela .chip{white-space:normal}
.mapa{table-layout:fixed;border:1px solid var(--linha);background:var(--painel)}
.mapa .grupo-tit th{padding:.5rem;background:var(--painel-2);font-size:.9375rem;font-weight:700}
.w0{width:32%}.w1{width:19%}.w2{width:11%}.w3{width:8%}.w4{width:17%}.w5{width:13%}
.fluxos{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,24rem),1fr));gap:.8rem}
.fluxo{padding:.7rem .9rem;border:1px solid var(--linha);border-radius:4px;background:var(--painel)}
.fluxo ol{margin-top:.4rem;padding-left:1.3rem}
.doc{overflow-wrap:anywhere}
.doc>p,.doc>ul,.doc>ol,.doc>blockquote{max-width:72ch}
.doc h3{margin-top:1.3rem;font-size:1.0625rem}
.doc h4,.doc h5,.doc h6{margin-top:1rem}
.doc ul,.doc ol{margin-top:.5rem;padding-left:1.3rem}
.doc li ul,.doc li ol{margin-top:.15rem}
.doc li{margin:.15rem 0}
.doc table,.doc pre,.doc blockquote{margin-top:.7rem}
.doc blockquote{padding-left:.8rem;border-left:3px solid var(--linha);color:var(--texto-2)}
.doc code{padding:0 .25em;border-radius:3px;background:var(--painel-2);font:.85em var(--f-codigo)}
.doc pre{padding:.6rem .8rem;border-radius:4px;background:var(--painel-2);overflow:auto}
@media (max-width:50rem){
.tabela thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.tabela,.tabela tbody,.tabela tr,.tabela th,.tabela td{display:block;width:auto}
.tabela tr{padding:.35rem 0;border-bottom:1px solid var(--linha)}
.tabela th,.tabela td{padding:.1rem .5rem;border:0}
.tabela [data-r]::before{content:attr(data-r) ": ";font-size:.75rem;font-weight:600;color:var(--texto-2)}
.mapa .grupo-tit{padding:0}
}
@media print{
:root,:root[data-theme="dark"],:root:not([data-theme="light"]){@CLARO@}
@page{margin:14mm}
body{background:var(--painel);font-size:10pt}
.topo,.pular,.filtros,button{display:none!important}
.prompt{max-height:none;overflow:visible}
h2,h3,h4,h5,summary{break-after:avoid}
tr,.no,.fluxo,.tres>div{break-inside:avoid}
}
""".replace("@CLARO@", CLARO).replace("@ESCURO@", ESCURO)

JS = r"""
(function () {
  "use strict";
  var d = document;
  function todos(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function doHash() { try { return decodeURIComponent(location.hash.slice(1)); } catch (x) { return ""; } }

  // Cada form.filtros filtra os [data-item] da sua seção: texto livre e selects (name igual ao data-atributo).
  todos("form.filtros").forEach(function (f) {
    var sec = f.closest("section"), itens = todos("[data-item]", sec), saida = f.querySelector("output"), textos;
    f.aplicar = function () {
      textos = textos || itens.map(function (el) { return norm(el.textContent); });
      var termos = norm(f.elements.q.value).split(/\s+/).filter(Boolean), sels = todos("select", f), n = 0;
      itens.forEach(function (el, i) {
        var ok = termos.every(function (t) { return textos[i].indexOf(t) > -1; }) &&
          sels.every(function (s) { return !s.value || el.getAttribute("data-" + s.name) === s.value; });
        el.hidden = !ok;
        if (ok) n++;
      });
      todos("tbody.grupo", sec).forEach(function (g) { g.hidden = !g.querySelector("[data-item]:not([hidden])"); });
      saida.textContent = n + " de " + itens.length + " " + saida.getAttribute("data-rotulo");
    };
    f.addEventListener("input", f.aplicar);
    f.addEventListener("change", f.aplicar);
    f.addEventListener("reset", function () { setTimeout(f.aplicar); });
    f.addEventListener("submit", function (ev) { ev.preventDefault(); });
  });

  // Ir para um id: se o filtro escondeu o alvo, limpa o filtro; se for ficha ou apêndice, abre.
  function ir(id) {
    var el = id ? d.getElementById(id) : null, f;
    if (!el) return;
    if (el.hidden && (f = el.closest("section").querySelector("form.filtros"))) { f.reset(); f.aplicar(); }
    if (el.tagName === "DETAILS") el.open = true;
    el.scrollIntoView();
    if (el.tagName === "DETAILS") el.querySelector("summary").focus({ preventScroll: true });
  }
  d.addEventListener("click", function (ev) {
    var a = ev.target.closest('a[href^="#"]'), id = a && a.getAttribute("href").slice(1);
    if (!id || !d.getElementById(id)) return;
    ev.preventDefault();
    ir(id);
    if (doHash() !== id) { try { location.hash = id; } catch (x) {} }
  });
  window.addEventListener("hashchange", function () { ir(doHash()); });
  ir(doHash());

  var aviso = d.getElementById("aviso"), comum = d.getElementById("bloco-comum-texto");
  function copiar(texto, b) {
    var rotulo = b.getAttribute("data-rotulo") || b.textContent;
    b.setAttribute("data-rotulo", rotulo);
    function fim(ok) {
      b.textContent = ok ? "Copiado" : "Não copiou: selecione o texto e copie";
      aviso.textContent = ok ? rotulo.replace("Copiar", "Copiado:") : "Não foi possível copiar.";
      clearTimeout(b.relogio);
      b.relogio = setTimeout(function () { b.textContent = rotulo; aviso.textContent = ""; }, ok ? 1800 : 5000);
    }
    // Fora de HTTPS, ou com a área de transferência negada, sobra o caminho antigo: textarea e execCommand.
    function reserva() {
      var t = d.createElement("textarea"), ok = false;
      t.value = texto;
      t.setAttribute("readonly", "");
      t.style.cssText = "position:fixed;top:0;left:0;opacity:0";
      d.body.appendChild(t);
      t.select();
      t.setSelectionRange(0, texto.length);
      try { ok = d.execCommand("copy"); } catch (x) {}
      d.body.removeChild(t);
      b.focus({ preventScroll: true });
      fim(ok);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(texto).then(function () { fim(true); }, reserva);
    else reserva();
  }
  d.addEventListener("click", function (ev) {
    var b = ev.target.closest("button[data-copia]"), alvo = b && d.getElementById(b.getAttribute("data-copia"));
    if (!alvo) return;
    copiar((b.hasAttribute("data-com-comum") && comum ? comum.textContent + "\n\n" : "") + alvo.textContent, b);
  });

  // Impressão: abre o que está fechado e devolve ao estado anterior depois.
  window.addEventListener("beforeprint", function () {
    todos("details:not([open])").forEach(function (x) { x.open = true; x.setAttribute("data-impressao", ""); });
  });
  window.addEventListener("afterprint", function () {
    todos("details[data-impressao]").forEach(function (x) { x.open = false; x.removeAttribute("data-impressao"); });
  });
})();
"""


# ---------- markdown ----------

def tabela_md(cab, lin):
    def cel(v):
        return txt(v).replace("|", "\\|").replace("\n", " ") or " "
    cols = [j for j in range(len(cab)) if any(txt(r[j]) for r in lin)]
    return "\n".join(["| " + " | ".join(cab[j] for j in cols) + " |", "|" + "---|" * len(cols)]
                     + ["| " + " | ".join(cel(r[j]) for j in cols) + " |" for r in lin])


def agente_md(c, comum):
    a = AG[c]
    out = [f"# {c}: {a['nome']}", "",
           f"- Departamento: {DEPS[a['departamento']]['nome']}",
           f"- Reporta a: {nome_ag(a['reporta_a'])}",
           f"- Tipo: {a['tipo']} | Escopo: {rot(a['escopo'])} | Autonomia: {nivel_txt(a)}", ""]
    if a.get("justificativa"):
        out += [f"Por que existe separado: {txt(a['justificativa'])}", ""]
    if not a["ficha"]:
        out += ["Ficha ainda não escrita. Abaixo, o que consta no organograma.", ""]
    out += ["## Missão", "", a["missao"], ""]
    for tit, tipo, dados in secoes(a):
        out += [f"## {tit}", ""]
        if tipo == "lista":
            out += [f"- {txt(x)}" for x in dados]
        elif tipo == "tabela":
            out.append(tabela_md(*dados))
        else:
            for t, itens in dados:
                out += [f"### {t}", ""] + [f"- {txt(x)}" for x in itens] + [""]
        out.append("")
    if a["prompt"]:
        texto = (comum + "\n\n" if comum else "") + a["prompt"]
        cerca = "`" * (max([len(x) for x in re.findall(r"`+", texto)] + [3]) + 1)  # o prompt pode ter cerca própria
        out += ["## Prompt completo" + (" (bloco comum e prompt do agente)" if comum else ""), "",
                cerca + "markdown", texto, cerca]
    else:
        out += ["## Prompt", "", "Prompt ainda não escrito."]
    return "\n".join(out).rstrip() + "\n"


def organograma_md():
    def galho(codigos, membros, nivel, vistos):
        out = []
        for c in codigos:
            if c in vistos:
                continue
            vistos.add(c)
            a = AG[c]
            chefe = "" if a["reporta_a"] in membros else f", reporta a {nome_ag(a['reporta_a']) or 'ninguém'}"
            out.append("  " * nivel + f"- {c} {a['nome']} ({a['tipo']}, {rot(a['escopo'])}, {a['nivel']}{chefe}): {a['missao']}")
            out += galho([x for x in FILHOS.get(c, []) if x in membros], membros, nivel + 1, vistos)
        return out

    out = ["# Organograma", "",
           f"{plural(len(AG), 'agente', 'agentes')} em {plural(len(DEPS), 'departamento', 'departamentos')}. Entre parênteses: "
           "tipo, escopo, nível de autonomia e, quando o chefe é de fora do departamento, a quem o agente reporta.",
           "Níveis: " + ", ".join(f"{k} {v}" for k, v in NIVEIS.items()) + ".", ""]
    for dep, v in DEPS.items():
        membros = [c for c in AG if AG[c]["departamento"] == dep]
        if not membros:
            continue
        out += [f"## {v['nome']}", ""] + ([v["missao"], ""] if v["missao"] else [])
        vistos = set()
        out += galho([c for c in membros if AG[c]["reporta_a"] not in membros], membros, 0, vistos)
        out += galho(membros, membros, 0, vistos) + [""]  # o que sobrou só aparece se houver ciclo no reporta_a
    return "\n".join(out).rstrip() + "\n"


def mapa_md(areas):
    out = ["# Mapa de processos", "",
           f"{plural(len(PROC), 'processo', 'processos')} em {plural(len(areas), 'área', 'áreas')}. O dono de cada processo vem do organograma.", ""]
    for ar in areas:
        lin = [[p["id"], f"**{txt(p.get('nome'))}.** {txt(p.get('descricao'))}", p.get("gatilho"), rot(p.get("cadencia")),
                rot(p.get("risco")), p.get("decisao_humana"), nome_ag(p["dono"]) or "sem dono"] for p in ar["processos"]]
        out += [f"## {ar['area']}: {ar['nome']}", "",
                tabela_md(["Id", "Processo", "Gatilho", "Cadência", "Risco", "Decisão humana", "Dono"], lin), ""]
    return "\n".join(out).rstrip() + "\n"


# ---------- execução ----------

def autoteste():
    AG["A01"] = {"nome": "Teste"}
    assert ident("Gestor de Mídia Paga") == "gestor-de-midia-paga"
    assert ligar("A01 passa <x> para A99") == '<a href="#agente-a01" title="Teste">A01</a> passa &lt;x&gt; para A99'
    assert linhas(["solto", {"quando": "dia", "faz": "x"}], ["quando", "faz"]) == [["solto", ""], ["dia", "x"]]
    h = md_html("# T\n\ntexto **forte**, `cod` e https://x.io/a.\n\n1. um\n\n2. dois\n   - sub\n\n| x | y |\n|---|---|\n| 1 | 2 |")
    assert "<h3>T</h3>" in h and "<strong>forte</strong>" in h and "<code>cod</code>" in h, h
    assert '<a href="https://x.io/a" rel="noopener noreferrer">https://x.io/a</a>.' in h, h
    assert "<ol><li>um</li><li>dois<ul><li>sub</li></ul></li></ol>" in h and '<td data-r="y">2</td>' in h, h
    assert tabela_md(["a", "b"], [["x|y", ""]]) == "| a |\n|---|\n| x\\|y |"
    print("autoteste OK")


def main():
    ap = argparse.ArgumentParser(description="Monta index.html, agentes/*.md, ORGANOGRAMA.md e MAPA-DE-PROCESSOS.md.")
    ap.add_argument("--dados", type=Path, default=RAIZ / "dados")
    ap.add_argument("--saida", type=Path, default=RAIZ)
    ap.add_argument("--autoteste", action="store_true")
    arg = ap.parse_args()
    if arg.autoteste:
        return autoteste()
    d = carregar(arg.dados)
    comum = d["docs"]["bloco-comum.md"]
    (arg.saida / "agentes").mkdir(parents=True, exist_ok=True)
    pag = pagina(d, datetime.now().strftime("%d/%m/%Y às %H:%M"))
    (arg.saida / "index.html").write_text(pag, encoding="utf-8")
    (arg.saida / "ORGANOGRAMA.md").write_text(organograma_md(), encoding="utf-8")
    (arg.saida / "MAPA-DE-PROCESSOS.md").write_text(mapa_md(d["areas"]), encoding="utf-8")
    escritos = set()
    for c in AG:
        nome = f"{c}-{ident(AG[c]['nome'])}.md"
        (arg.saida / "agentes" / nome).write_text(agente_md(c, comum), encoding="utf-8")
        escritos.add(nome)
    sobras = sorted(p.name for p in (arg.saida / "agentes").glob("*.md") if p.name not in escritos)

    fichas = sum(1 for a in AG.values() if a["ficha"])
    prompts = sum(1 for a in AG.values() if a["prompt"])
    print(f"Gerado em {arg.saida}:")
    print(f"  index.html ({len(pag.encode('utf-8')) // 1024} KB), ORGANOGRAMA.md, MAPA-DE-PROCESSOS.md, "
          f"agentes/ ({plural(len(escritos), 'arquivo', 'arquivos')})")
    print(f"  {plural(len(AG), 'agente', 'agentes')} ({fichas} com ficha, {prompts} com prompt), "
          f"{plural(len(DEPS), 'departamento', 'departamentos')}, {plural(len(PROC), 'processo', 'processos')} "
          f"em {plural(len(d['areas']), 'área', 'áreas')}")
    omitidas = [arq for _, _, arq in DOCS if not d["docs"][arq]] + ([] if d["pesquisa"] else ["pesquisa/*.md"])
    if omitidas:
        print("Seções omitidas (arquivo opcional ausente ou vazio): " + ", ".join(omitidas))
    if sobras:
        print("Sobras em agentes/ de uma geração anterior (apague se não servirem): " + ", ".join(sobras))
    if FALTAS:
        print("Faltou:")
        for k, v in FALTAS.items():
            print(f"  {k}: {', '.join(v)}")
    else:
        print("Nada faltou nos dados obrigatórios.")


if __name__ == "__main__":
    main()
