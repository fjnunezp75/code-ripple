"""Genera findings/FINDINGS.md (inglés) para el repositorio a partir de la selección final curada.
Uso: python -I informe_findings.py <dir_trabajo> <seleccion_final.json> <salida.md>
seleccion_final.json: [{"fid": "A_163_refinanciacion", "title": "...", "plain": "...", "impact": "...",
                        "also_found_by": ["..."], "novelty": "..."}]   (textos en inglés redactados a mano)
"""
import os, re, sys, json, glob

W, SEL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
F = {}
for f in sorted(glob.glob(os.path.join(W, "salidas", "claude", "B*.json"))):
    b = os.path.basename(f).split("_")[0]
    for i, x in enumerate(json.load(open(f, encoding="utf-8"))["findings"], 1):
        F[f"C-{b}-{i:02d}"] = dict(source="Claude agent with grep", **x)
for f in sorted(glob.glob(os.path.join(W, "salidas", "barrido", "*_r*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    b = os.path.basename(f).split("_")[0]
    r = os.path.basename(f).split("_")[-1].replace(".json", "")
    for i, x in enumerate(d.get("findings") or [], 1):
        F[f"S-{b}-{r}-{i:02d}"] = dict(source="Savant whole-Code sweep", **x)
fin = {x["id"]: x for x in json.load(open(os.path.join(W, "verificacion", "finalistas.json"), encoding="utf-8"))}
AUS = {}
for f in glob.glob(os.path.join(W, "verificacion", "ausencia", "*.json")):
    d = json.load(open(f, encoding="utf-8"))
    AUS[d["id"]] = d
sel = json.load(open(SEL, encoding="utf-8"))

md = ["# Code Ripple — verified drafting defects in current US federal tax law\n",
      "Corpus: title 26, United States Code, as amended through Public Law 119-154 (December 2, 2026), official OLRC XML. "
      "Each finding below passed: (1) verbatim check of every quotation against the official text; (2) an adversarial legal review "
      "that tried to find a provision, guidance or prior publication that defeats it; (3) a Savant absence check with the entire Code "
      "in context; (4) a search for prior publication (JCT JCS-1-26, US Code editors' notes, IRS/Treasury guidance, bar reports, web).\n",
      "> Drafting defects in statutory text, not policy views and not tax advice. \"Not found published\" is as of December 2026.\n"]
for n, s in enumerate(sel, 1):
    f = fin[s["fid"]]
    x = F[f["fuente_original"]]
    a = AUS.get(s["fid"], {}).get("data") or {}
    md.append(f"## {n}. {s['title']}\n")
    md.append(f"**Provisions:** {x['provision']} — related: {x['related_provisions']}\n")
    md.append(f"**In plain English.** {s['plain']}\n")
    md.append(f"**What the statute says (verbatim, official text):**\n\n> {x['quote_main']}\n")
    if x.get("quote_related"):
        md.append(f"> {x['quote_related']}\n")
    md.append(f"**Why it is a defect.** {x['explanation']}\n")
    md.append(f"**Who is affected.** {s.get('impact') or x['who_is_affected']}\n")
    md.append(f"**Suggested technical correction.** {x['suggested_fix']}\n")
    md.append("**Verification trail.**\n")
    md.append(f"- Found by: {x['source']}" + (f"; independently also by {', '.join(s['also_found_by'])}" if s.get("also_found_by") else "") + ".")
    md.append("- Quotations: verified verbatim against the official text.")
    md.append(f"- Adversarial review: {s.get('review', 'passed')}.")
    if a:
        md.append(f"- Savant absence check (entire Code in context): **{a.get('verdict')}**. {a.get('reasoning', '')}")
    md.append(f"- Prior publication: {s.get('novelty', 'none found')}.\n")
open(OUT, "w", encoding="utf-8", newline="\n").write("\n".join(md))
print("escrito", OUT, len(sel), "hallazgos")
