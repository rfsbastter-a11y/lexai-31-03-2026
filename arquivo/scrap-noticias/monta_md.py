#!/usr/bin/env python3
"""Monta AAAA-MM-DD.md a partir de raw/AAAA-MM-DD.json + sel/AAAA-MM-DD.json.

sel/AAAA-MM-DD.json = {"cabecalho": "texto", "destaque": {"ids": [...], "titulo": "PT", "texto": "parágrafo de 4-6 linhas"},
                       "itens": [{"ids": [n, ...], "titulo": "PT", "resumo": "PT", "setor": "opcional, corrige o setor"}],
                       "notas": {"Setor": "linha no fim da seção"}}
Todo item precisa de resumo (1-2 linhas); o destaque é a matéria mais relevante do dia para o escritório.
Cada id é o link da matéria no raw (estável entre rodadas). O primeiro define o setor e o link; os demais só somam fontes.
"""
import json, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
dia = sys.argv[1]
raw = json.load(open(os.path.join(AQUI, "raw", dia + ".json")))["materias"]
porlink = {m["link"]: m for m in raw}
pega = lambda i: porlink[i] if isinstance(i, str) else raw[i]
sel = json.load(open(os.path.join(AQUI, "sel", dia + ".json")))
SETORES = ["Concorrencial", "Setor Elétrico", "Petróleo & Gás", "Mineração"]
a, m, d = dia.split("-")
out = [f"# Scrap de notícias, {d}/{m}/{a}", "", sel.get("cabecalho", ""), ""]
def fontes_de(ids):
    fs = []
    for i in ids:
        r = pega(i); f = r["fonte"] + (", traduzido" if r["idioma"] == "en" else "")
        if f not in fs: fs.append(f)
    return " / ".join(fs)
import re
EN = {"the","to","for","of","and","in","on","with","says","after","over","by","as","its","from","new","set","seeks","until","since","at","into","amid","will","more","than","up","launches","bid"}
PT = {"de","da","do","das","dos","em","para","com","que","e","o","a","os","as","no","na","por","ao","se"}
def ingles(i):
    r = pega(i)
    if r["idioma"] == "en": return True
    w = re.findall(r"[a-zà-ú']+", r["titulo"].lower()); return bool(EN & set(w)) and not (PT - {"a","as","o"}) & set(w)
def trad(i, it):
    k = str(i) if not isinstance(i, str) else i
    t = sel.get("traducoes", {}).get(k)
    return t["titulo"] if t else (it["titulo"] if it else "")
if sel.get("destaque"):
    de = sel["destaque"]
    out += ["## Destaque do dia", "", f"**{de['titulo']}** ({fontes_de(de['ids'])})", "", de["texto"], "", f"[Link]({pega(de['ids'][0])['link']})", ""]
for s in SETORES:
    out += [f"## {s}", ""]
    for it in sel["itens"]:
        base = pega(it["ids"][0])
        if it.get("setor", base["setor"]) != s: continue
        ing = [i for i in it["ids"] if ingles(i)]
        if len(it["ids"]) == 1 and ing:
            # matéria em inglês: manchete original e tradução logo abaixo (Ronald, 22/12/2026)
            out.append(f"- **{base['titulo']}** ({fontes_de(it['ids'])}) [Link]({base['link']})")
            out.append(f"  _Tradução: {trad(it['ids'][0], it)}_ {it.get('resumo', '')}".rstrip())
            continue
        out.append(f"- **{it['titulo']}** ({fontes_de(it['ids'])}). {it.get('resumo', '')} [Link]({base['link']})".replace(" . ", " "))
        for i in ing:
            r = pega(i); out.append(f"  - {r['titulo']} ({r['fonte']}) [Link]({r['link']})"); out.append(f"    _Tradução: {trad(i, None)}_")
    if sel.get("notas", {}).get(s): out += ["", sel["notas"][s]]
    out.append("")
open(os.path.join(AQUI, dia + ".md"), "w").write("\n".join(out))
print(os.path.join(AQUI, dia + ".md"))
