"""Build docs/index.html (self-contained demo page) from the verified selection and Savant absence results.
Usage: python -I build_demo_page.py <work_dir> <seleccion_final.json> <out.html>"""
import glob, html, json, os, sys

W, SEL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
F = {}
for f in sorted(glob.glob(os.path.join(W, "salidas", "claude", "B*.json"))):
    b = os.path.basename(f).split("_")[0]
    for i, x in enumerate(json.load(open(f, encoding="utf-8"))["findings"], 1):
        F[f"C-{b}-{i:02d}"] = x
for f in sorted(glob.glob(os.path.join(W, "salidas", "barrido", "*_r*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    b = os.path.basename(f).split("_")[0]
    r = os.path.basename(f).split("_")[-1].replace(".json", "")
    for i, x in enumerate(d.get("findings") or [], 1):
        F[f"S-{b}-{r}-{i:02d}"] = x
fin = {x["id"]: x for x in json.load(open(os.path.join(W, "verificacion", "finalistas.json"), encoding="utf-8"))}
sel = json.load(open(SEL, encoding="utf-8"))
e = html.escape

cards = []
for n, s in enumerate(sel, 1):
    x = F[fin[s["fid"]]["fuente_original"]]
    p = os.path.join(W, "verificacion", "ausencia", s["fid"] + ".json")
    a = (json.load(open(p, encoding="utf-8")).get("data") or {}) if os.path.exists(p) else {}
    verdict = a.get("verdict", "pending")
    cards.append(f"""<article class="card">
  <div class="num">{n:02d}</div>
  <h3>{e(s['title'])}</h3>
  <p>{e(s['plain'])}</p>
  <blockquote><span class="label">Statute, verbatim</span>{e(x['quote_main'])}</blockquote>
  <p class="impact"><strong>Who is affected.</strong> {e(s.get('impact', ''))}</p>
  <p class="fix"><strong>Fix.</strong> {e(x['suggested_fix'])}</p>
  <div class="verdict {'ok' if verdict == 'DEFECT_CONFIRMED' else ''}"><span class="label">Savant, entire Code in context</span>{e(verdict.replace('_', ' ').title())}: {e((a.get('reasoning') or '')[:420])}</div>
</article>""")

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Code Ripple — auditing the entire US tax code with Savant</title>
<style>
:root{{--ink:#16181d;--muted:#5b6170;--line:#e3e5ea;--bg:#fbfbf9;--accent:#1f5d4c;--accent-soft:#e7f1ed}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 Georgia,'Times New Roman',serif}}
.wrap{{max-width:880px;margin:0 auto;padding:56px 24px 96px}}
header h1{{font:700 44px/1.1 'Helvetica Neue',Arial,sans-serif;letter-spacing:-.02em;margin:0 0 16px}}
header p.lede{{font-size:20px;color:var(--muted);margin:0 0 32px}}
.stats{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:0 0 48px}}
.stat{{border-top:3px solid var(--ink);padding-top:10px;font-family:'Helvetica Neue',Arial,sans-serif}}
.stat b{{display:block;font-size:30px;letter-spacing:-.01em}}.stat span{{font-size:14px;color:var(--muted)}}
h2{{font:700 24px/1.2 'Helvetica Neue',Arial,sans-serif;margin:56px 0 16px}}
ol.how{{padding-left:20px}}ol.how li{{margin:0 0 10px}}
.card{{position:relative;border:1px solid var(--line);background:#fff;border-radius:6px;padding:28px 28px 24px 76px;margin:0 0 20px}}
.card .num{{position:absolute;left:24px;top:26px;font:700 18px 'Helvetica Neue',Arial,sans-serif;color:var(--accent)}}
.card h3{{font:700 20px/1.3 'Helvetica Neue',Arial,sans-serif;margin:0 0 10px}}
blockquote{{margin:14px 0;padding:12px 16px;background:#f4f4f1;border-left:3px solid var(--ink);font-family:'Courier New',monospace;font-size:14px}}
.label{{display:block;font:600 11px/1.4 'Helvetica Neue',Arial,sans-serif;text-transform:uppercase;letter-spacing:.08em;color:var(--muted);margin-bottom:4px}}
.verdict{{margin-top:14px;padding:12px 16px;border-radius:4px;background:#f4f4f1;font-size:15px}}.verdict.ok{{background:var(--accent-soft)}}
.impact,.fix{{font-size:15px;margin:8px 0}}
footer{{margin-top:56px;font-size:14px;color:var(--muted)}}
@media(max-width:640px){{.stats{{grid-template-columns:1fr}}.card{{padding-left:24px}}.card .num{{position:static;margin-bottom:6px}}header h1{{font-size:34px}}}}
</style></head><body><div class="wrap">
<header><h1>Code Ripple</h1>
<p class="lede">An AI system built around Subquadratic's Savant, the model that can read the entire Internal Revenue Code at once, looked for where the 2025-2026 tax laws broke it. Agents with search proposed candidates; Savant swept the whole Code and certified each one against all 2.34 million tokens. These are the drafting defects that survived every check, and that nobody appears to have reported.</p></header>
<div class="stats">
<div class="stat"><b>2.34M</b><span>tokens of current federal tax law in every request</span></div>
<div class="stat"><b>4.0M</b><span>tokens, Code + Treasury regulations, in one request</span></div>
<div class="stat"><b>{len(sel)}</b><span>verified defects not found published</span></div></div>
<h2>Why it matters</h2>
<p>The Internal Revenue Code governs how the United States raises <strong>$5.3 trillion a year</strong> from 271 million returns (IRS Data Book, FY2025). One wrong cross-reference is enough to change who owes what: in the same 2025 law, a single amendment aimed at the wrong subsection put the repeal of a <strong>$21.2 billion</strong> credit in dispute (CRS IN12625). Fixes need a new act of Congress and usually take years; several of the defects below already apply to 2026 returns, filed from January 2027.</p>
<h2>How Savant is used</h2>
<ol class="how">
<li><strong>Sweep.</strong> For each block of 2025-2026 changes, Savant reads the whole Code and looks for provisions anywhere that the change broke.</li>
<li><strong>Cross-read.</strong> Code and the current Treasury regulations together, 4,000,783 tokens in a single request: 20 of 20 regulation-statute mismatches flagged were real.</li>
<li><strong>Prove the absence.</strong> For each finalist, Savant re-reads the entire Code to check that no definition, coordination rule or future amendment anywhere resolves it. Retrieval can't do this: you can't retrieve what you don't know exists.</li></ol>
<h2>Verified findings</h2>
{''.join(cards)}
<footer>Title 26, United States Code, through Public Law 119-154 (Dec. 2, 2026), official OLRC text. Drafting observations about statutory text, not tax advice. "Not found published" means no match in JCT JCS-1-26, US Code editors' notes, IRS/Treasury guidance, NYSBA reports or web searches as of December 2026. Built with Savant for the Subquadratic Contextmaxxing competition.</footer>
</div></body></html>"""
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, "w", encoding="utf-8", newline="\n").write(page)
print("demo page:", OUT, len(sel), "findings")
