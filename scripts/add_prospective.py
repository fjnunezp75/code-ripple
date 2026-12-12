"""Append enacted-but-not-yet-effective amendments to the plain-text Code, at the end of each section they amend.

Without this, a model reading the current text flags "defects" that an already-enacted future amendment resolves
(we measured this: one Savant false positive on 26 USC 1400Z-2 came from exactly that).

Usage: python -I add_prospective.py <usc26.xml> <title26.txt> <out.txt>
"""
import re
import sys
import xml.etree.ElementTree as ET

NS = "{http://xml.house.gov/schemas/uslm/1.0}"
root = ET.parse(sys.argv[1]).getroot()
pros = {}
for sec in root.iter(NS + "section"):
    m = re.match(r"/us/usc/t26/s([\w]+(?:[-–][\w]+)?)$", sec.get("identifier") or "")
    if not m:
        continue
    sid = m.group(1).replace("–", "-")
    for n in sec.iter(NS + "note"):
        t = re.sub(r"\s+", " ", "".join(n.itertext())).strip()
        if n.get("topic") == "prospectiveAmendment" or re.match(r"Amendments? of (Section|Subsection|Paragraph)", t):
            pros.setdefault(sid, []).append(t[:12000])

txt = open(sys.argv[2], encoding="utf-8").read()
out, n = [], 0
for part in re.split(r"(?m)^(?=§)", txt):
    m = re.match(r"§\s*([\w]+(?:[-–][\w]+)?)\.", part)
    sid = m.group(1).replace("–", "-") if m else None
    out.append(part.rstrip("\n"))
    for t in pros.get(sid, []):
        out.append(f"[ENACTED AMENDMENT NOT YET IN EFFECT] {t}")
        n += 1
    out.append("")
open(sys.argv[3], "w", encoding="utf-8", newline="\n").write("\n".join(out))
print(f"{n} enacted future amendments inserted in {len(pros)} sections")
