"""USLM XML (US Code title) -> plain statutory text, one block per section.
Drops editorial notes, source credits, tables of contents and metadata.
Usage: py -I usc_to_text.py <in.xml> <out.txt>
"""
import sys
import xml.etree.ElementTree as ET

NS = '{http://xml.house.gov/schemas/uslm/1.0}'
DROP = {'notes', 'note', 'sourceCredit', 'toc', 'meta', 'layout', 'tocItem'}
LEVELS = ['subsection', 'paragraph', 'subparagraph', 'clause', 'subclause', 'item', 'subitem', 'subsubitem']
HEAD = {'title', 'subtitle', 'chapter', 'subchapter', 'part', 'subpart'}


def local(tag):
    return tag.split('}', 1)[1] if '}' in tag else tag


def text_of(el):
    """Inline text of an element, skipping dropped children."""
    out = [el.text or '']
    for ch in el:
        if local(ch.tag) not in DROP and not (local(ch.tag) == "ref" and ch.get("class") == "footnoteRef"):
            out.append(text_of(ch))
        out.append(ch.tail or '')
    return ''.join(out)


def walk(el, out, depth=0):
    tag = local(el.tag)
    if tag in DROP:
        return
    if tag in HEAD:
        num = el.find(NS + 'num'); hd = el.find(NS + 'heading')
        out.append('\n' + ' '.join(x for x in [text_of(num).strip() if num is not None else '',
                                                 text_of(hd).strip() if hd is not None else ''] if x).upper() + '\n')
        for ch in el:
            if local(ch.tag) not in ('num', 'heading'):
                walk(ch, out, depth)
        return
    if tag == 'section':
        num = el.find(NS + 'num'); hd = el.find(NS + 'heading')
        out.append('\n' + ((text_of(num).strip() if num is not None else '') + ' ' +
                           (text_of(hd).strip() if hd is not None else '')).strip() + '\n')
        for ch in el:
            if local(ch.tag) not in ('num', 'heading'):
                walk(ch, out, 0)
        return
    if tag in LEVELS:
        num = el.find(NS + 'num'); hd = el.find(NS + 'heading')
        lead = ' '.join(x for x in [text_of(num).strip() if num is not None else '',
                                    text_of(hd).strip() if hd is not None else ''] if x)
        body_parts = []
        for ch in el:
            t = local(ch.tag)
            if t in ('num', 'heading') or t in DROP:
                continue
            if t in LEVELS:
                if body_parts:
                    out.append('  ' * depth + ' '.join([lead] + body_parts).strip()); body_parts = []; lead = ''
                elif lead:
                    out.append('  ' * depth + lead); lead = ''
                walk(ch, out, depth + 1)
            else:
                s = ' '.join(text_of(ch).split())
                if s:
                    body_parts.append(s)
        if lead or body_parts:
            out.append('  ' * depth + ' '.join([lead] + body_parts).strip())
        return
    if tag in ('content', 'chapeau', 'continuation', 'p'):
        s = ' '.join(text_of(el).split())
        if s:
            out.append('  ' * depth + s)
        return
    for ch in el:
        walk(ch, out, depth)


def main():
    root = ET.parse(sys.argv[1]).getroot()
    main_el = root.find(NS + 'main')
    out = []
    walk(main_el, out)
    txt = '\n'.join(out)
    with open(sys.argv[2], 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    secs = txt.count('\n§')
    print(f'chars={len(txt):,} est_tokens~{len(txt)/4.0:,.0f} sections={secs:,}')


if __name__ == '__main__':
    main()
