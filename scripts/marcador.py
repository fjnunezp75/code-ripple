"""Marcador: cada hallazgo con su fuente, el veredicto adversarial de Codex, quién lo había documentado ya y el
resultado de la verificación de ausencia de Savant. Uso: python -I marcador.py <dir_trabajo>
Salidas: verificacion/marcador.json, verificacion/marcador.md"""
import os, re, sys, json, glob, collections

W = sys.argv[1]
F = {}
for f in sorted(glob.glob(os.path.join(W, "salidas", "claude", "B*.json"))):
    b = os.path.basename(f).split("_")[0]
    for i, x in enumerate(json.load(open(f, encoding="utf-8"))["findings"], 1):
        F[f"C-{b}-{i:02d}"] = dict(fuente="Claude agent (grep)", **x)
for f in sorted(glob.glob(os.path.join(W, "salidas", "barrido", "B*_r*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    b = os.path.basename(f).split("_")[0]
    r = os.path.basename(f).split("_")[-1].replace(".json", "")
    for i, x in enumerate(d.get("findings") or [], 1):
        F[f"S-{b}-{r}-{i:02d}"] = dict(fuente="Savant (whole Code)", **x)

VER = {}
for f in sorted(glob.glob(os.path.join(W, "revision", "respuesta_*.md"))):
    t = open(f, encoding="utf-8").read()
    for m in re.finditer(r"###\s*([CS]-B\d-[\w-]+?)\s*\n(.*?)(?=\n###|\Z)", t, re.S):
        body = m.group(2)
        g = lambda k: (re.search(k + r":\s*(.*)", body) or [None, ""])[1]
        v = re.search(r"veredicto:\s*\**([A-ZÁÉÍÓÚ ]+?)\**\s*(?:\n|$)", body)
        VER[m.group(1)] = dict(veredicto=v.group(1).strip() if v else "?", motivo=g("motivo"), efecto=g("efecto_real"),
                               novedad=g("novedad"), lote=os.path.basename(f))


def documentado_por(nov):
    n = nov.lower()
    if "no me consta" in n and not re.search(r"ya (publicado|señalado|identificado)|identifica exactamente|ya se[ñn]al", n):
        return ""
    fuentes = []
    for k, lab in [("jct", "JCT"), ("jcs-1-26", "JCT"), ("us code", "OLRC (US Code editors)"), ("so in original", "OLRC (US Code editors)"),
                   ("editores", "OLRC (US Code editors)"), ("nysba", "NYSBA"), ("gibson", "Gibson Dunn"), ("notice", "IRS guidance"),
                   ("irb", "IRS guidance"), ("reglament", "Treasury regulations"), ("instrucciones", "IRS forms/instructions"),
                   ("td 10044", "Treasury regulations"), ("arxo", "Arxo")]:
        if k in n and lab not in fuentes:
            fuentes.append(lab)
    return ", ".join(fuentes) or "otra fuente"


AUS = {}
for f in glob.glob(os.path.join(W, "verificacion", "ausencia", "*.json")):
    d = json.load(open(f, encoding="utf-8"))
    if d.get("data"):
        AUS[d["id"]] = d
fin = json.load(open(os.path.join(W, "verificacion", "finalistas.json"), encoding="utf-8"))
fin_por_src = {x["fuente_original"]: x["id"] for x in fin}

filas = []
for id_, x in F.items():
    v = VER.get(id_, {})
    doc = documentado_por(v.get("novedad", "")) if v else ""
    fid = fin_por_src.get(id_)
    aus = AUS.get(fid, {}).get("data", {}) if fid else {}
    filas.append(dict(id=id_, fuente=x["fuente"], provision=x["provision"], tipo=x["defect_type"], confianza_modelo=x["confidence"],
                      veredicto_codex=v.get("veredicto", "sin revisar"), documentado_por=doc, finalista=fid or "",
                      ausencia_savant=aus.get("verdict", ""), efecto=v.get("efecto", "")[:300], novedad=v.get("novedad", "")[:300]))
json.dump(filas, open(os.path.join(W, "verificacion", "marcador.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

c = collections.Counter()
for r in filas:
    pub = r["veredicto_codex"].startswith("PUBLICABLE")
    c[(r["fuente"], "total")] += 1
    c[(r["fuente"], "publicable")] += pub
    c[(r["fuente"], "publicable_ya_documentado")] += pub and bool(r["documentado_por"])
    c[(r["fuente"], "publicable_inedito")] += pub and not r["documentado_por"]
md = ["# Marcador de Code Ripple\n", "| Fuente | Hallazgos | Publicables (Codex) | …ya documentados por expertos | …inéditos |", "|---|---:|---:|---:|---:|"]
for s in sorted({r["fuente"] for r in filas}):
    md.append(f"| {s} | {c[(s, 'total')]} | {c[(s, 'publicable')]} | {c[(s, 'publicable_ya_documentado')]} | {c[(s, 'publicable_inedito')]} |")
md += ["", "| Id | Fuente | Disposición | Codex | Documentado por | Finalista | Ausencia (Savant) |", "|---|---|---|---|---|---|---|"]
for r in sorted(filas, key=lambda r: (not r["veredicto_codex"].startswith("PUBLICABLE"), bool(r["documentado_por"]), r["id"])):
    md.append(f"| {r['id']} | {r['fuente']} | {r['provision'][:60]} | {r['veredicto_codex']} | {r['documentado_por']} | {r['finalista']} | {r['ausencia_savant']} |")
open(os.path.join(W, "verificacion", "marcador.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md))
print("\n".join(md[:8]))
