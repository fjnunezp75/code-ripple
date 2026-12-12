"""Build the regulations corpus for the Code + 26 CFR Savant call, trimmed to fit the 4,194,304-token window.
Usage: python -I build_regs_corpus.py <regs_selection.json> <dir_with_section_txt> <code_text_file> <out.txt>
Assumes ~4.7 characters per Savant token (measured on title 26) and keeps 260K tokens for output.
"""
import json, os, re, sys

sel = json.load(open(sys.argv[1]))
parts = []
for cs in sel["code_sections"]:
    for ident in sel["regs"][cs]:
        fn = os.path.join(sys.argv[2], re.sub(r"[^A-Za-z0-9.()-]", "_", ident) + ".txt")
        if os.path.exists(fn):
            t = open(fn, encoding="utf-8").read().strip()
            if len(t) > 80:
                parts.append(f'<regulation section="26 CFR {ident}" implements="26 USC {cs}">\n{t}\n</regulation>')
code_chars = len(open(sys.argv[3], encoding="utf-8").read())
limit = int((4194304 - 260000) * 4.7) - code_chars - 200000
if sum(map(len, parts)) > limit:          # keep as many sections as fit, shortest first
    parts.sort(key=len)
    kept, n = [], 0
    for p in parts:
        if n + len(p) <= limit:
            kept.append(p)
            n += len(p)
    parts = kept
txt = "\n".join(parts)
open(sys.argv[4], "w", encoding="utf-8", newline="\n").write(txt)
print(f"{len(parts)} regulation sections, {len(txt):,} chars, ~{(len(txt) + code_chars) / 4.7 / 1e6:.2f}M tokens with the Code")
