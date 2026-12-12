"""Expediente de verificación por hallazgo: texto OFICIAL vigente de cada disposición citada (del XML de la
OLRC, no de la cita del modelo), notas de modificación 2025-2026, modificaciones aprobadas con entrada en
vigor futura y notas editoriales («So in original», «probable intent») de esas secciones.
Uso: python -I expedientes.py <dir_trabajo>
Salida: verificacion/expedientes/<id>.md y verificacion/indice.json
"""
import os, re, sys, json, glob
import xml.etree.ElementTree as ET

W = sys.argv[1]
NS = "{http://xml.house.gov/schemas/uslm/1.0}"
root = ET.parse(os.path.join(W, "raw", "usc26.xml")).getroot()
por_id = {}
for e in root.iter():
    i = e.get("identifier")
    if i and i.startswith("/us/usc/t26/s"):
        por_id[i] = e


def texto(e):
    out = []

    def rec(x, d):
        t = x.tag.replace(NS, "")
        if t in ("notes", "sourceCredit", "note", "toc"):
            return
        if t == "num":
            out.append("\n" + "  " * d + "".join(x.itertext()).strip() + " ")
            return
        if t == "heading":
            out.append("".join(x.itertext()).strip() + ". ")
            return
        if t in ("chapeau", "content", "continuation", "proviso"):
            out.append(re.sub(r"\s+", " ", "".join(x.itertext())).strip() + " ")
            return
        for ch in x:
            rec(ch, d + 1)
    rec(e, 0)
    return "".join(out).strip()


def notas_seccion(sid):
    sec = por_id.get(f"/us/usc/t26/s{sid}")
    if sec is None:
        return "", [], ""
    am, edit, fut = "", [], ""
    for n in sec.iter(NS + "note"):
        t = re.sub(r"\s+", " ", "".join(n.itertext())).replace("–", "-").strip()
        if n.get("topic") == "amendments":
            m = re.search(r"(20(?:25|26)-.*?)(?=\b20(?:0\d|1\d|2[0-4])-[A-Z]|$)", t)
            am = m.group(1)[:4000] if m else ""
        elif n.get("type") == "footnote" or "So in original" in t[:60] or "probable intent" in t:
            edit.append(t[:300])
        if re.search(r"(effective|take effect|apply).{0,120}(after|beginning).{0,40}(2026|2027|2028)", t) and n.get("topic") in ("effectiveDateOfAmendment", "effectiveDate", "prospectiveAmendment", None):
            fut += t[:800] + "\n"
        if n.get("topic") == "prospectiveAmendment" or "Amendment of " in t[:30]:
            fut += t[:1500] + "\n"
    return am, edit, fut


def citas_a_ids(s):
    """'26 USC 163(h)(3)(F)(ii)(I); 26 USC 6693(a)' -> identificadores USLM (el más profundo que exista)."""
    out = []
    for m in re.finditer(r"(?:26 U\.?S\.?C\.?|§|[Ss]ection|[Ss]ec\.)\s*(\d+[A-Z]*(?:-\d+)?)((?:\([A-Za-z0-9]+\))*)", s or ""):
        sid, comps = m.group(1), re.findall(r"\(([A-Za-z0-9]+)\)", m.group(2))
        ident = f"/us/usc/t26/s{sid}"
        best = ident if ident in por_id else None
        for c in comps:
            ident += "/" + c
            if ident in por_id:
                best = ident
            else:
                break
        if best:
            out.append((sid, best))
    return list(dict.fromkeys(out))


hall = []
for f in sorted(glob.glob(os.path.join(W, "salidas", "claude", "B*.json"))):
    b = os.path.basename(f).split("_")[0]
    for i, x in enumerate(json.load(open(f, encoding="utf-8"))["findings"], 1):
        hall.append((f"C-{b}-{i:02d}", "Claude", x))
for f in sorted(glob.glob(os.path.join(W, "salidas", "barrido", "*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    tag = os.path.basename(f).replace(".json", "").replace("_individuos", "").replace("_empresas", "").replace("_internacional", "") \
        .replace("_energia", "").replace("_vivienda_bonos_exentas_especiales", "").replace("_informacion_procedimiento", "")
    for i, x in enumerate(d.get("findings") or [], 1):
        hall.append((f"S-{tag}-{i:02d}", "Savant", x))

os.makedirs(os.path.join(W, "verificacion", "expedientes"), exist_ok=True)
indice = []
for id_, fuente, x in hall:
    refs = citas_a_ids((x.get("provision") or "") + "; " + (x.get("related_provisions") or ""))
    md = [f"# {id_} ({fuente})\n", f"**Afirmación:** {x.get('provision')} — {x.get('defect_type')} — confianza {x.get('confidence')}\n",
          f"{x.get('explanation')}\n", f"**Afectados (según el modelo):** {x.get('who_is_affected')}\n",
          f"**Corrección propuesta:** {x.get('suggested_fix')}\n", "## Texto oficial vigente (XML OLRC, P.L. 119-154)\n"]
    vistos = set()
    for sid, ident in refs:
        if ident in vistos:
            continue
        vistos.add(ident)
        md.append(f"### {ident.replace('/us/usc/t26/s', '§').replace('/', '(', 1)}\n```\n{texto(por_id[ident])[:6000]}\n```\n")
    for sid in dict.fromkeys(s for s, _ in refs):
        am, edit, fut = notas_seccion(sid)
        if am or edit or fut:
            md.append(f"## Notas de §{sid}\n")
            if am:
                md.append(f"- **Modificaciones 2025-2026:** {am}\n")
            for e in edit[:6]:
                md.append(f"- **Nota editorial:** {e}\n")
            if fut:
                md.append(f"- **Posibles modificaciones con entrada en vigor futura / fechas de efecto:**\n```\n{fut[:3000]}\n```\n")
    open(os.path.join(W, "verificacion", "expedientes", f"{id_}.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md))
    indice.append(dict(id=id_, fuente=fuente, provision=x.get("provision"), tipo=x.get("defect_type"),
                       confianza=x.get("confidence"), refs=[i for _, i in refs]))
json.dump(indice, open(os.path.join(W, "verificacion", "indice.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(indice), "expedientes;", sum(1 for i in indice if not i["refs"]), "sin referencias resolubles")
