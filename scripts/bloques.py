"""Genera el foco de cada bloque: lista de secciones (con su rúbrica) y las notas de modificación
de 2025-2026 de cada una. Uso: python -I bloques.py <usc26.xml> <dir_focos>"""
import os, re, sys
import xml.etree.ElementTree as ET

NS = "{http://xml.house.gov/schemas/uslm/1.0}"
BLOQUES = {
    "B1_individuos": "1 21 23 24 25 25A 25B 25E 25F 35 36B 62 63 67 68 108 128 132 139J 139K 139L 139M 151 163 164 165 170 199A 217 223 224 225 274 529 529A 530A 2010 3134 4973 5000A 6434 6659",
    "B2_empresas": "41 45B 45F 45S 56 59 162 168 172 174 174A 179 181 195 263 263A 280C 460 461 543 707 856 1016 1062 1202 1245 1371 7704 1400Z-1 1400Z-2 6039K 6039L 6726",
    "B3_internacional": "59A 78 250 864 898 904 951 951A 951B 954 958 960",
    "B4_energia": "25C 25D 30C 30D 40A 45 45L 45Q 45U 45V 45W 45X 45Y 45Z 48 48C 48D 48E 50 179D 4101 6417 6418 6426 6435 6695B 7701",
    "B5_vivienda_bonos_exentas_especiales": "42 45D 129 142 144 149 4182 4475 4960 4968 4980D 5811 5821 6033 9503 9504 9508 9826 9831",
    "B6_informacion_procedimiento": "55 56A 57 3406 6011 6041 6041A 6050W 6050AA 6051 6206 6213 6303 6430 6501 6662 6675 6676 6693 6695B 6696 6724 7508A 7652 7803",
}

root = ET.parse(sys.argv[1]).getroot()
secs = {}
for sec in root.iter(NS + "section"):
    m = re.match(r"/us/usc/t26/s([\w]+(?:[-–][\w]+)?)$", sec.get("identifier") or "")
    if not m:
        continue
    sid = m.group(1).replace("–", "-")
    h = sec.find(NS + "heading")
    head = re.sub(r"\s+", " ", "".join(h.itertext())).strip() if h is not None else ""
    nota = " ".join(re.sub(r"\s+", " ", "".join(n.itertext())) for n in sec.iter(NS + "note") if n.get("topic") == "amendments")
    nota = nota.replace("–", "-").replace("—", "-")
    # solo el tramo de 2025-2026 (las notas empiezan por el año más reciente)
    tramo = ""
    mm = re.search(r"(20(?:25|26)-.*?)(?=\b20(?:0\d|1\d|2[0-4])-[A-Z]|$)", nota)
    if mm:
        tramo = mm.group(1)[:3500]
    sc = sec.find(NS + "sourceCredit")
    src = re.sub(r"\s+", " ", "".join(sc.itertext())).replace("–", "-") if sc is not None else ""
    nueva = bool(re.match(r"\s*\(?Added Pub\. L\. 119-", src)) or src.strip().startswith("(Added Pub. L. 119-")
    secs[sid] = dict(head=head, tramo=tramo, nueva=nueva)

os.makedirs(sys.argv[2], exist_ok=True)
for b, lista in BLOQUES.items():
    out = [f"FOCUS BLOCK {b}: the following sections of title 26 were added or amended by public laws enacted in 2025-2026 "
           f"(mainly Public Law 119-21 of July 4, 2025). Their current text is in the Code above. For each one, the 2025-2026 "
           f"amendment history recorded by the Office of the Law Revision Counsel is given so you know exactly what changed.\n"]
    for s in lista.split():
        if s not in secs:
            out.append(f"- Section {s}: (not found)")
            continue
        d = secs[s]
        out.append(f"- Section {s} — {d['head']}" + (" [NEW SECTION added in 2025-2026]" if d["nueva"] else "")
                   + (f"\n  2025-2026 amendments: {d['tramo']}" if d["tramo"] else ""))
    open(os.path.join(sys.argv[2], f"{b}.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
    print(b, len(lista.split()), "secciones,", sum(len(x) for x in out), "caracteres")
