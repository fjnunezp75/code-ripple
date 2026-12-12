"""Descarga secciones del 26 CFR vigentes (eCFR, versioner API, XML) y guarda su texto limpio.
Uso: python -I fetch_regs_xml.py <selection.json> <dir_salida> <fecha AAAA-MM-DD>"""
import gzip, json, os, re, sys, time, urllib.request

sel = json.load(open(sys.argv[1]))
out, fecha = sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
n = err = 0
for code_sec in sel["code_sections"]:
    for ident in sel["regs"][code_sec]:
        fn = os.path.join(out, re.sub(r"[^A-Za-z0-9.()-]", "_", ident) + ".txt")
        if os.path.exists(fn) and os.path.getsize(fn) > 0:
            continue
        part = ident.split(".")[0]
        url = f"https://www.ecfr.gov/api/versioner/v1/full/{fecha}/title-26.xml?part={part}&section={ident}"
        for intento in range(3):
            try:
                req = urllib.request.Request(url, headers={"Accept-Encoding": "gzip"})
                with urllib.request.urlopen(req, timeout=90) as r:
                    raw = r.read()
                    if r.headers.get("Content-Encoding") == "gzip":
                        raw = gzip.decompress(raw)
                xml = raw.decode("utf-8", "replace")
                txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xml)).strip()
                open(fn, "w", encoding="utf-8").write(txt)
                n += 1
                print("OK", ident, len(txt), flush=True)
                break
            except Exception as e:
                print("ERR", ident, e, flush=True)
                time.sleep(3 * (intento + 1))
        else:
            err += 1
        time.sleep(0.3)
print("DONE", n, "errores", err, flush=True)
