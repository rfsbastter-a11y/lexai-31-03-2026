#!/usr/bin/env bash
# Sobe o compilado do dia para o ramo público ms-midia (whatsapp/AAAA-MM-DD/), para o PC do Ronald montar o briefing em áudio
# sem depender desta sessão: scrap.md (compilado) e scrap.json (raw com "texto" completo quando textos.py conseguiu baixar).
# Uso: publica_scrap.sh AAAA-MM-DD   (1ª vez logo após scrap.py + textos.py, só o scrap.json; 2ª vez após monta_md.py, com o scrap.md)
set -euo pipefail
DIA="${1:?data}"; AQUI="$(cd "$(dirname "$0")" && pwd)"
REPO=rfsbastter-a11y/lexai-31-03-2026; DIR="${MIDIA_DIR:-$HOME/ms-midia}"
if [ ! -d "$DIR/.git" ]; then
  git clone -q --depth 1 --branch ms-midia "https://github.com/$REPO" "$DIR"
fi
cd "$DIR"; git pull -q --no-rebase origin ms-midia
D="whatsapp/$DIA"; mkdir -p "$D"
[ -f "$AQUI/$DIA.md" ] && cp "$AQUI/$DIA.md" "$D/scrap.md"
python3 -I - "$AQUI" "$DIA" "$D/scrap.json" <<'PY'
import json, os, sys
aqui, dia, saida = sys.argv[1:]
raw = json.load(open(os.path.join(aqui, "raw", dia + ".json")))
tp = os.path.join(aqui, "textos", dia + ".json")
tx = json.load(open(tp)) if os.path.exists(tp) else {}
for m in raw["materias"]:
    if m["link"] in tx: m["texto"] = tx[m["link"]]
sp = os.path.join(aqui, "sel", dia + ".json")
if os.path.exists(sp):
    sel = json.load(open(sp)); raw["selecao"] = sel
    # Matérias em inglês saem em português (Ronald, 22/12/2026): usa sel["traducoes"][indice] e, na falta, o título/resumo do item da seleção.
    import re
    EN = {"the","to","for","of","and","in","on","with","says","after","over","by","as","its","from","new","set","seeks","until","since","at","into","amid","will","more","than","up","launches","bid"}
    PT = {"de","da","do","das","dos","em","para","com","que","e","o","a","os","as","no","na","por","ao","se"}
    def parece_ingles(t):
        w = re.findall(r"[a-zà-ú']+", t.lower()); return bool(EN & set(w)) and not (PT - {"a","as","o"}) & set(w)
    tr = sel.get("traducoes", {}); grupo = {}
    for it in sel.get("itens", []):
        for i in it.get("ids", []): grupo.setdefault(i, it)
    for i, m in enumerate(raw["materias"]):
        if m.get("idioma") != "en" and not parece_ingles(m["titulo"]): continue
        t = tr.get(str(i)) or tr.get(m["link"]); g = grupo.get(i) or grupo.get(m["link"])
        if not t and not g: continue
        res = (t or {}).get("resumo") or (g or {}).get("resumo", "")
        if res.startswith("Só a manchete"): res = ""
        m["titulo_original"], m["resumo_en"] = m["titulo"], m.get("resumo_original", "")
        m["titulo"] = (t or g)["titulo"]; m["resumo_original"] = res
        if m.get("texto"): m["texto_en"] = m.pop("texto")
        m["idioma_original"], m["idioma"] = "en", "pt"
json.dump(raw, open(saida, "w"), ensure_ascii=False, indent=1)
PY
git add "$D"/scrap.*
git diff --cached --quiet || git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -qm "Scrap de $DIA para o briefing em áudio"
for i in 1 2 3 4; do git push -q origin ms-midia && break; sleep $((2**i)); git pull -q --no-rebase origin ms-midia; done
for f in scrap.md scrap.json; do
  url="https://raw.githubusercontent.com/$REPO/ms-midia/$D/$f"
  echo "$(curl -s -o /dev/null -w "%{http_code}" "$url") $url"
done
