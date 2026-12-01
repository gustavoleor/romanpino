import sys, os, re, subprocess, json
sys.path.insert(0, os.path.dirname(__file__))
from lib import *
import c1, c2, c3, c4

OUT = os.path.join(os.path.dirname(__file__), '..')
DOCX = os.path.join(OUT, 'Apunte_Razonamiento_Argumentacion_Juridica.docx')

def cover(b):
    d = b.doc
    for _ in range(4):
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(24)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('APUNTE PRÁCTICO'); r.font.size = Pt(11); r.font.name = HEAD_FONT; r.font.color.rgb = GOLD; r.bold = True
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.space_after = Pt(4)
    r = p.add_run('Razonamiento, argumentación y razonamiento judicial'); r.font.size = Pt(34); r.font.name = HEAD_FONT; r.bold = True; r.font.color.rgb = NAVY
    pPr = p._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
    bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '24'); bt.set(qn('w:space'), '8'); bt.set(qn('w:color'), 'B8893B'); bd.append(bt); pPr.append(bd)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT; p.paragraph_format.space_before = Pt(14)
    r = p.add_run('Con ejemplos, casos resueltos y 23 filminas ilustrativas'); r.font.size = Pt(15); r.font.name = HEAD_FONT; r.font.color.rgb = GREY
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Derecho argentino, con foco en la Provincia de Córdoba'); r.font.size = Pt(12); r.font.name = HEAD_FONT; r.font.color.rgb = GREY
    for _ in range(7):
        p = d.add_paragraph(); p.paragraph_format.space_after = Pt(24)
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run('Normas y jurisprudencia consultadas en JurisprudenciaARG. Los casos prácticos son hipotéticos. Verifique la vigencia de las normas antes de utilizarlas en un caso real.')
    r.font.size = Pt(9.5); r.font.name = HEAD_FONT; r.font.color.rgb = GREY; r.italic = True

def toc(b, pages):
    d = b.doc
    p = d.add_paragraph(); p.add_run().add_break(WD_BREAK.PAGE)
    p.paragraph_format.space_after = Pt(0)
    h = d.add_paragraph(); h.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = h.add_run('Índice'); r.font.size = Pt(22); r.font.name = HEAD_FONT; r.bold = True; r.font.color.rgb = NAVY
    pPr = h._p.get_or_add_pPr(); bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
    bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '12'); bt.set(qn('w:space'), '4'); bt.set(qn('w:color'), 'B8893B'); bd.append(bt); pPr.append(bd)
    for lvl, text in b_headings_ref:
        para = d.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = para.paragraph_format
        pf.space_after = Pt(1 if lvl == 2 else 2); pf.space_before = Pt(7 if lvl == 1 else 0)
        pf.line_spacing = 1.0
        pf.left_indent = Cm(0 if lvl == 1 else 0.6)
        pf.tab_stops.add_tab_stop(Cm(16), alignment=2, leader=1)  # right, dots
        r = para.add_run(text); r.font.name = HEAD_FONT; r.font.size = Pt(10 if lvl == 1 else 9)
        r.bold = (lvl == 1); r.font.color.rgb = NAVY if lvl == 1 else GREY
        r2 = para.add_run('\t' + str(pages.get(text, '  '))); r2.font.name = HEAD_FONT; r2.font.size = Pt(10 if lvl == 1 else 9)
        r2.bold = (lvl == 1); r2.font.color.rgb = NAVY if lvl == 1 else GREY

def make(pages, headings_ref):
    global b_headings_ref
    b_headings_ref = headings_ref
    b = Book()
    cover(b)
    toc(b, pages)
    for m in (c1, c2, c3, c4):
        m.build(b)
    b.save(DOCX)
    return b

def to_pdf():
    subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', os.path.join(OUT, 'build'), DOCX],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return os.path.join(OUT, 'build', os.path.basename(DOCX).replace('.docx', '.pdf'))

def page_texts(pdf):
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
    out = []
    for i in range(1, n + 1):
        t = subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout
        out.append(re.sub(r'\s+', ' ', t))
    return out

def find_pages(headings, texts, first=3):
    pages = {}; cur = first
    for lvl, text in headings:
        key = re.sub(r'\s+', ' ', text)
        for i in range(cur - 1, len(texts)):
            if key in texts[i]:
                pages[text] = i + 1; cur = i + 1; break
    return pages

if __name__ == '__main__':
    b = make({}, [])  # pass 1 (with empty toc -> need headings): first pass gathers headings
    heads = b.headings
    # toc needs lines to occupy the same space: use placeholder pages
    b = make({t: '00' for _, t in heads}, heads)
    pdf = to_pdf(); texts = page_texts(pdf)
    pages = find_pages(heads, texts)
    b = make(pages, heads)
    pdf = to_pdf(); texts = page_texts(pdf)
    pages2 = find_pages(heads, texts)
    if pages2 != pages:
        b = make(pages2, heads); pdf = to_pdf(); texts = page_texts(pdf)
    print('PAGES', len(texts), 'slides', b.slide_count, 'missing', [t for _, t in heads if t not in pages2])
