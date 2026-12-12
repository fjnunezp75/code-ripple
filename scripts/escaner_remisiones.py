"""Escáner de remisiones desfasadas en el Título 26 vigente (USLM XML de la OLRC).

Busca el patrón del §163(h)(3)(F)(ii)(I): una ley de 2025-2026 renumera, sustituye o suprime
un apartado y alguna disposición del Código sigue remitiendo a la designación antigua, que
ahora contiene otra regla o no existe.

Uso: python -I escaner_remisiones.py <usc26.xml> <salida.json>

1. Lee la estructura (sección > subsection > paragraph > subparagraph > clause > subclause > item).
2. De las notas de modificación, toma las entradas de leyes del 119.º Congreso (Pub. L. 119-x)
   que «redesignated», «struck out» o «added»: son las designaciones cuyo contenido cambió.
3. Extrae todas las remisiones del texto normativo (no de las notas): absolutas («section
   163(h)(3)») y relativas («clause (i)(III)», «paragraph (2) of subsection (b)»), y las resuelve
   con la regla de ámbito más próximo.
4. Candidato = remisión cuyo destino fue renumerado, sustituido o suprimido por una ley del 119.º
   Congreso, o que apunta a una designación inexistente. Se anota si la disposición que remite
   fue tocada por la misma ley (prioridad menor) y si lleva nota «So in original» (ya conocida).
"""
import re, sys, json
import xml.etree.ElementTree as ET

NS = "{http://xml.house.gov/schemas/uslm/1.0}"
NIVELES = ["subsection", "paragraph", "subparagraph", "clause", "subclause", "item", "subitem"]
ABREV = {"subsec": "subsection", "subsecs": "subsection", "par": "paragraph", "pars": "paragraph",
         "subpar": "subparagraph", "subpars": "subparagraph", "cl": "clause", "cls": "clause",
         "subcl": "subclause", "subcls": "subclause", "item": "item", "items": "item"}
PROF = {n: i + 1 for i, n in enumerate(NIVELES)}
ROM = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii", "xiii", "xiv", "xv",
       "xvi", "xvii", "xviii", "xix", "xx", "xxi", "xxii", "xxiii", "xxiv", "xxv"]


def tag(e):
    return e.tag.replace(NS, "")


def texto_normativo(e):
    """Texto propio del elemento (chapeau, content, continuation), sin hijos estructurales ni notas."""
    partes = []
    for ch in e:
        t = tag(ch)
        if t in ("chapeau", "content", "continuation", "proviso"):
            partes.append("".join(ch.itertext()))
    return re.sub(r"\s+", " ", " ".join(partes)).strip()


def sin_comillas(s):
    return re.sub(r"[“\"][^”\"]{0,600}[”\"]", " ", s)


# ---------- 1. estructura ----------
def cargar(xml):
    root = ET.parse(xml).getroot()
    elems, secciones = {}, {}
    for sec in root.iter(NS + "section"):
        ident = sec.get("identifier") or ""
        m = re.match(r"/us/usc/t26/s(\w+)$", ident)
        if not m:
            continue
        sid = m.group(1)
        secciones[sid] = sec

        def rec(e, ruta, tipo):
            elems[ruta] = dict(tipo=tipo, texto=texto_normativo(e),
                               heading=re.sub(r"\s+", " ", "".join(e.find(NS + "heading").itertext())).strip()
                               if e.find(NS + "heading") is not None else "",
                               hijos=[], footnote=bool(e.findall(".//" + NS + "note[@type='footnote']"))
                               or "So in original" in "".join(e.itertext()) if tipo != "section" else False)
            for ch in e:
                t = tag(ch)
                if t in NIVELES and ch.get("identifier"):
                    num = ch.find(NS + "num")
                    v = num.get("value") if num is not None else None
                    if v:
                        hijo = ruta + "/" + v
                        elems[ruta]["hijos"].append((t, v))
                        rec(ch, hijo, t)
        rec(sec, "s" + sid, "section")
    return root, elems, secciones


# ---------- 2. notas de modificación ----------
def lista_desig(s):
    """'(III) and (IV)' -> ['III','IV']; '(3) to (5)' -> ['3','4','5']."""
    items = re.findall(r"\(([^)]+)\)", s)
    if re.search(r"\)\s*(?:to|through)\s*\(", s) and len(items) == 2:
        a, b = items
        if a.isdigit() and b.isdigit():
            return [str(i) for i in range(int(a), int(b) + 1)]
        if a in ROM and b in ROM:
            return ROM[ROM.index(a):ROM.index(b) + 1]
        if a.upper() in [r.upper() for r in ROM] and a.isupper() and b.isupper():
            R = [r.upper() for r in ROM]
            return R[R.index(a):R.index(b) + 1]
        if len(a) == 1 and len(b) == 1 and a.isalpha():
            return [chr(c) for c in range(ord(a), ord(b) + 1)]
    return items


def cambios_119(secciones):
    """Devuelve {ruta_antigua: [cambio]} y {ruta_tocada: [ley]} para leyes Pub. L. 119-x."""
    movidos, tocados = {}, {}
    for sid, sec in secciones.items():
        for nota in sec.iter(NS + "note"):
            if nota.get("topic") != "amendments":
                continue
            t = re.sub(r"\s+", " ", "".join(nota.itertext()))
            t = t.replace("–", "-").replace("—", "-")
            # entradas: «Subsec. (h)(3)(F)(i)(III) to (V). Pub. L. 119-21, § ..., acciones.»
            for m in re.finditer(r"(?:^|\. |\d{4}-)((?:Subsecs?|Pars?|Subpars?|Cls?|Subcls?)\. [^.]*?)\. "
                                 r"(Pub\. L\. 119-\d+)(.*?)(?=\. (?:Subsecs?|Pars?|Subpars?|Cls?|Subcls?|Pub\. L\.)\.? |\. \d{4}-|$)", t):
                cab, ley, acc = m.group(1), m.group(2), m.group(3)
                comps = re.findall(r"\(([^)]+)\)", cab.split(" to ")[0].split(",")[0])
                base = "s" + sid
                for i in range(len(comps)):
                    tocados.setdefault(base + "/" + "/".join(comps[:i + 1]), set()).add(ley)
                for r in re.finditer(r"redesignated (?:former )?(subsecs?|pars?|subpars?|cls?|subcls?|items?)\.? "
                                     r"((?:\([^)]+\)(?:,? (?:and |to |through )?|\s)?)+)as ((?:\([^)]+\)(?:,? (?:and |to |through )?|\s)?)+)", acc):
                    nivel = ABREV[r.group(1)]
                    viejos, nuevos = lista_desig(r.group(2)), lista_desig(r.group(3))
                    padre = comps[:PROF[nivel] - 1]
                    pref = base + ("/" + "/".join(padre) if padre else "")
                    for i, v in enumerate(viejos):
                        movidos.setdefault(pref + "/" + v, []).append(dict(
                            ley=ley, tipo="renumerado", nuevo=pref + "/" + (nuevos[i] if i < len(nuevos) else "?"),
                            nota=(cab + ". " + ley + acc)[:600]))
                for r in re.finditer(r"struck out (?:former )?(subsecs?|pars?|subpars?|cls?|subcls?|items?)\.? "
                                     r"((?:\([^)]+\)(?:,? (?:and |to |through )?|\s)?)+)", acc):
                    nivel = ABREV[r.group(1)]
                    padre = comps[:PROF[nivel] - 1]
                    pref = base + ("/" + "/".join(padre) if padre else "")
                    for v in lista_desig(r.group(2)):
                        movidos.setdefault(pref + "/" + v, []).append(dict(
                            ley=ley, tipo="suprimido", nuevo=None, nota=(cab + ". " + ley + acc)[:600]))
    return movidos, tocados


# ---------- 3. remisiones ----------
PAT_ABS = re.compile(r"\bsections? (\d+[A-Z]*)((?:\([A-Za-z0-9]+\))*)")
PAT_REL = re.compile(r"\b(subsection|paragraph|subparagraph|clause|subclause|item)s? ((?:\([A-Za-z0-9]+\))+)"
                     r"(?: of (subsection|paragraph|subparagraph|clause) ((?:\([A-Za-z0-9]+\))+))?"
                     r"(?: of (?:section (\d+[A-Z]*)|this section))?")


def bajar(elems, ruta, comps):
    for c in comps:
        hijos = [v for (_, v) in elems.get(ruta, {}).get("hijos", [])]
        if c not in hijos:
            return ruta + "/" + "/".join(comps[comps.index(c):]), False
        ruta = ruta + "/" + c
    return ruta, True


def resolver_rel(elems, desde, tipo, comps):
    """Ámbito más próximo: sube por los ancestros de 'desde' hasta encontrar uno con un hijo
    de ese tipo y número; si no lo encuentra, usa la regla de nivel (ancestro de nivel superior)."""
    partes = desde.split("/")
    for k in range(len(partes), 0, -1):
        anc = "/".join(partes[:k])
        if (tipo, comps[0]) in elems.get(anc, {}).get("hijos", []):
            return bajar(elems, anc, comps)
    prof = PROF[tipo]
    anc = "/".join(partes[:prof]) if len(partes) >= prof else partes[0]
    return anc + "/" + "/".join(comps), False


def remisiones(elems, ruta, texto):
    sid = ruta.split("/")[0]
    out = []
    t = sin_comillas(texto)
    for m in PAT_ABS.finditer(t):
        comps = re.findall(r"\(([^)]+)\)", m.group(2))
        if not comps:
            continue
        destino, existe = bajar(elems, "s" + m.group(1), comps) if ("s" + m.group(1)) in elems else ("s" + m.group(1) + "/" + "/".join(comps), False)
        out.append((m.group(0), destino, existe, "absoluta"))
    for m in PAT_REL.finditer(t):
        tipo, comps = m.group(1), re.findall(r"\(([^)]+)\)", m.group(2))
        if m.group(5) or m.group(3):
            base = "s" + m.group(5) if m.group(5) else sid
            if m.group(3):
                cq = re.findall(r"\(([^)]+)\)", m.group(4))
                if m.group(5):
                    base, ok = bajar(elems, base, cq)
                else:
                    base, ok = resolver_rel(elems, ruta, m.group(3), cq)
            if base not in elems:
                out.append((m.group(0), base + "/" + "/".join(comps), False, "relativa-calificada"))
                continue
            destino, existe = bajar(elems, base, comps) if (tipo, comps[0]) in elems[base]["hijos"] else (base + "/" + "/".join(comps), False)
        else:
            destino, existe = resolver_rel(elems, ruta, tipo, comps)
        out.append((m.group(0), destino, existe, "relativa"))
    return out


def main():
    root, elems, secciones = cargar(sys.argv[1])
    movidos, tocados = cambios_119(secciones)
    cand = []
    n_rem = 0
    for ruta, e in elems.items():
        if not e["texto"]:
            continue
        for frag, destino, existe, clase in remisiones(elems, ruta, e["texto"]):
            n_rem += 1
            motivo = None
            if destino in movidos:
                motivo = "destino_cambiado_119"
            elif not existe and clase != "absoluta" or (not existe and destino.split("/")[0] in elems):
                motivo = "destino_inexistente"
            if not motivo:
                continue
            leyes = {c["ley"] for c in movidos.get(destino, [])}
            tocado = any(l in tocados.get(ruta, set()) for l in leyes) if leyes else bool(tocados.get(ruta))
            cand.append(dict(ruta=ruta, heading=e["heading"], fragmento=frag, destino=destino, clase=clase,
                             motivo=motivo, cambios=movidos.get(destino, []),
                             destino_actual=(elems.get(destino, {}).get("heading", "") + " | " +
                                             elems.get(destino, {}).get("texto", "")[:300]) if destino in elems else None,
                             remitente_tocado_por_misma_ley=tocado, nota_so_in_original=e["footnote"],
                             texto=e["texto"][:700]))
    res = dict(elementos=len(elems), remisiones=n_rem, designaciones_cambiadas_119=len(movidos),
               candidatos=len(cand), candidatos_destino_cambiado=sum(c["motivo"] == "destino_cambiado_119" for c in cand),
               lista=cand)
    json.dump(res, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print({k: v for k, v in res.items() if k != "lista"})


if __name__ == "__main__":
    main()
