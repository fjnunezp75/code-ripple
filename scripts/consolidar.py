"""Une los hallazgos de Savant (salidas/barrido/*.json) y de los agentes Claude (salidas/claude/*.json),
verifica las citas contra el Código vigente, agrupa duplicados y marca posibles conocidos.
Uso: python -I consolidar.py <dir_trabajo>
Salidas: salidas/consolidado.json y salidas/consolidado.md
"""
import os, re, sys, json, glob, unicodedata

W = sys.argv[1]
code = open(os.path.join(W, "salidas", "titulo26_vigente_119-154.txt"), encoding="utf-8").read()


def strip(s):
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "", s.lower())


HAY = strip(code)


def cobertura(q, W_=30):
    """Regla de la guía de SubQ: fracción de ventanas de 30 caracteres (cada 10) presentes en el texto."""
    if not strip(q) or re.fullmatch(r"\s*[(\[].*[)\]]\s*", q or "", re.S):
        return None
    frags = [strip(f) for f in re.split(r"\.\.\.|…|\[[^\]]*\]", q)]
    frags = [f for f in frags if len(f) >= W_]
    if not frags:
        return 1.0 if strip(q) in HAY else 0.0
    hit = tot = 0
    for f in frags:
        for i in range(0, len(f) - W_ + 1, 10):
            tot += 1
            hit += f[i:i + W_] in HAY
    return hit / tot


def secciones(s):
    out = []
    for m in re.finditer(r"(?:26 U\.?S\.?C\.?|§|[Ss]ection|[Ss]ec\.)\s*(\d+[A-Z]*(?:-\d+)?)", s or ""):
        out.append(m.group(1))
    return out


conocidos = json.load(open(os.path.join(W, "conocidos", "conocidos.json"), encoding="utf-8"))
olrc_secs = {}
for k in conocidos:
    if k["fuente"].startswith("OLRC"):
        olrc_secs.setdefault(k["seccion"], []).append(k["texto"][:200])
texto_conocido = " ".join(k["texto"] for k in conocidos if not k["fuente"].startswith("OLRC"))

hall = []
for f in sorted(glob.glob(os.path.join(W, "salidas", "barrido", "*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    for i, x in enumerate(d.get("findings") or []):
        hall.append(dict(fuente="Savant", run=os.path.basename(f).replace(".json", ""), **x))
for f in sorted(glob.glob(os.path.join(W, "salidas", "claude", "*.json"))):
    try:
        d = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        print("JSON inválido", f, e)
        continue
    for i, x in enumerate(d.get("findings") or []):
        hall.append(dict(fuente="Claude", run="claude_" + os.path.basename(f).replace(".json", ""), **x))

for h in hall:
    h["cob_main"] = cobertura(h.get("quote_main"))
    h["cob_related"] = cobertura(h.get("quote_related"))
    covs = [c for c in (h["cob_main"], h["cob_related"]) if c is not None]
    h["citas_ok"] = bool(covs) and all(c >= 0.9 for c in covs)
    h["secs"] = list(dict.fromkeys(secciones(h.get("provision")) + secciones(h.get("related_provisions"))))
    main = (secciones(h.get("provision")) or ["?"])[0]
    h["sec_main"] = main
    h["olrc_en_seccion"] = olrc_secs.get(main, [])[:3]
    h["mencionado_antes"] = bool(main != "?" and re.search(r"(?<![\dA-Z])" + re.escape(main) + r"(?![\dA-Z])", texto_conocido))

# agrupación: misma sección principal y al menos otra sección en común (o ambos sin relacionadas)
grupos = []
for h in hall:
    for g in grupos:
        r = g[0]
        if h["sec_main"] == r["sec_main"] and (set(h["secs"]) & set(r["secs"]) - {h["sec_main"]} or len(h["secs"]) == 1 or len(r["secs"]) == 1):
            g.append(h)
            break
    else:
        grupos.append([h])

conf = {"high": 3, "medium": 2, "low": 1}
res = []
for g in grupos:
    fuentes = sorted({h["fuente"] for h in g})
    runs = sorted({h["run"] for h in g})
    mejor = max(g, key=lambda h: (h["citas_ok"], conf.get(h.get("confidence"), 0)))
    res.append(dict(seccion=mejor["sec_main"], fuentes=fuentes, n_runs=len(runs), runs=runs,
                    citas_ok_alguno=any(h["citas_ok"] for h in g), confianza_max=max(conf.get(h.get("confidence"), 0) for h in g),
                    posible_conocido=bool(mejor["olrc_en_seccion"]) or mejor["mencionado_antes"],
                    olrc=mejor["olrc_en_seccion"], mencionado_antes=mejor["mencionado_antes"],
                    hallazgos=g))
res.sort(key=lambda r: (-r["citas_ok_alguno"], -len(r["fuentes"]), -r["n_runs"], -r["confianza_max"]))
json.dump(res, open(os.path.join(W, "salidas", "consolidado.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

md = [f"# Candidatos consolidados ({len(hall)} hallazgos, {len(res)} grupos)\n"]
for i, r in enumerate(res, 1):
    h = max(r["hallazgos"], key=lambda h: (h["citas_ok"], conf.get(h.get("confidence"), 0)))
    md.append(f"## G{i}. §{r['seccion']} — {h.get('defect_type')} — fuentes: {', '.join(r['fuentes'])} ({r['n_runs']} ejecuciones) — "
              f"citas {'OK' if r['citas_ok_alguno'] else 'NO VERIFICADAS'} — confianza máx {r['confianza_max']}"
              f"{' — POSIBLE CONOCIDO' if r['posible_conocido'] else ''}\n")
    md.append(f"- **{h.get('provision')}** / {h.get('related_provisions')}\n- {h.get('explanation')}\n- Afectados: {h.get('who_is_affected')}\n"
              f"- Corrección: {h.get('suggested_fix')}\n- Ejecuciones: {', '.join(r['runs'])}\n")
open(os.path.join(W, "salidas", "consolidado.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md))
print(f"{len(hall)} hallazgos -> {len(res)} grupos; con citas OK: {sum(r['citas_ok_alguno'] for r in res)}; "
      f"multi-fuente: {sum(len(r['fuentes']) > 1 for r in res)}; posibles conocidos: {sum(r['posible_conocido'] for r in res)}")
