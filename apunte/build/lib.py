import re, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x2A, 0x44)
GOLD = RGBColor(0xB8, 0x89, 0x3B)
GREY = RGBColor(0x55, 0x5B, 0x6E)
BODY_FONT = 'Times New Roman'
HEAD_FONT = 'Arial'
SLIDES = os.path.join(os.path.dirname(__file__), '..', 'slides')

KINDS = {  # fill, border, label
    'ejemplo': ('EAF3F3', '2F6F73', 'Ejemplo'),
    'caso': ('FBF1DC', 'B8893B', 'Caso hipotético'),
    'norma': ('EEF0F6', '1F2A44', 'Norma'),
    'fallo': ('EEF0F6', '1F2A44', 'Jurisprudencia verificada'),
    'atencion': ('F8E9E7', 'A8433B', 'Atención'),
    'practico': ('EAF3F3', '2F6F73', 'En la práctica'),
    'doctrina': ('F4F1E8', '8A7A55', 'Doctrina'),
}


def set_cell_bg(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def set_cell_borders(cell, **kw):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement('w:tcBorders')
    for edge in ('top', 'left', 'bottom', 'right'):
        v = kw.get(edge)
        el = OxmlElement(f'w:{edge}')
        if v:
            el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(v[0])); el.set(qn('w:color'), v[1])
        else:
            el.set(qn('w:val'), 'nil')
        b.append(el)
    tcPr.append(b)


def cell_margins(cell, top=80, bottom=80, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    m = OxmlElement('w:tcMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        e = OxmlElement(f'w:{k}'); e.set(qn('w:w'), str(v)); e.set(qn('w:type'), 'dxa'); m.append(e)
    tcPr.append(m)


def keep_with_next(p, on=True):
    p.paragraph_format.keep_with_next = on


def add_runs(p, text, size=None, color=None, font=None, base_italic=False, base_bold=False):
    """Inline markup: **bold**, *italic*."""
    parts = re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text)
    for part in parts:
        if not part:
            continue
        bold, ital = base_bold, base_italic
        if part.startswith('**') and part.endswith('**'):
            part = part[2:-2]; bold = True
        elif part.startswith('*') and part.endswith('*'):
            part = part[1:-1]; ital = True
        r = p.add_run(part)
        r.bold = bold; r.italic = ital
        if size: r.font.size = Pt(size)
        if color is not None: r.font.color.rgb = color
        if font:
            r.font.name = font
            r._element.rPr.rFonts.set(qn('w:eastAsia'), font)
    return p


class Book:
    def __init__(self):
        self.doc = Document()
        self.headings = []  # (level, text)
        self.slide_count = 0
        self._setup()

    def _setup(self):
        d = self.doc
        s = d.sections[0]
        s.page_width = Cm(21.0); s.page_height = Cm(29.7)
        s.left_margin = s.right_margin = Cm(2.5)
        s.top_margin = Cm(2.3); s.bottom_margin = Cm(2.2)
        st = d.styles['Normal']
        st.font.name = BODY_FONT; st.font.size = Pt(11)
        st.element.rPr.rFonts.set(qn('w:eastAsia'), BODY_FONT)
        pf = st.paragraph_format
        pf.space_after = Pt(6); pf.line_spacing = 1.12
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.widow_control = True
        for name, size, before, after, color in (('Heading 1', 22, 0, 14, NAVY), ('Heading 2', 14.5, 16, 6, NAVY), ('Heading 3', 12, 10, 4, GOLD)):
            h = d.styles[name]
            h.font.name = HEAD_FONT; h.font.size = Pt(size); h.font.bold = True; h.font.color.rgb = color
            h.element.rPr.rFonts.set(qn('w:eastAsia'), HEAD_FONT)
            h.element.rPr.rFonts.set(qn('w:ascii'), HEAD_FONT); h.element.rPr.rFonts.set(qn('w:hAnsi'), HEAD_FONT)
            h.paragraph_format.space_before = Pt(before); h.paragraph_format.space_after = Pt(after)
            h.paragraph_format.keep_with_next = True
            h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        # footer: page number
        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        self._field(fp, 'PAGE', 9)
        hp = s.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r = hp.add_run('Razonamiento, argumentación y razonamiento judicial')
        r.font.size = Pt(8.5); r.font.color.rgb = GREY; r.font.name = HEAD_FONT; r.italic = True
        s.different_first_page_header_footer = True
        s.first_page_footer.paragraphs[0].text = ''
        s.first_page_header.paragraphs[0].text = ''

    def _field(self, p, code, size):
        r = p.add_run()
        r.font.size = Pt(size); r.font.name = HEAD_FONT; r.font.color.rgb = GREY
        for t, txt in (('begin', None), (None, code), ('end', None)):
            if t:
                e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r._r.append(e)
            else:
                e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r._r.append(e)

    # ---------------- blocks
    def pb(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def h1(self, text, kicker=None, new_page=True):
        if new_page:
            p = self.doc.add_paragraph(); p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.page_break_before = False
            p.add_run().add_break(WD_BREAK.PAGE)
            p.paragraph_format.line_spacing = 0.1
        if kicker:
            k = self.doc.add_paragraph()
            k.alignment = WD_ALIGN_PARAGRAPH.LEFT
            r = k.add_run(kicker.upper()); r.font.size = Pt(10); r.font.name = HEAD_FONT; r.font.color.rgb = GOLD; r.bold = True
            keep_with_next(k)
        h = self.doc.add_heading(text, level=1)
        # gold rule below
        pPr = h._p.get_or_add_pPr()
        bd = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
        bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '12'); bt.set(qn('w:space'), '4'); bt.set(qn('w:color'), 'B8893B')
        bd.append(bt); pPr.append(bd)
        self.headings.append((1, text))

    def h2(self, text):
        self.doc.add_heading(text, level=2); self.headings.append((2, text))

    def h3(self, text):
        self.doc.add_heading(text, level=3)

    def p(self, text, align=None, size=None, italic=False, after=None, keep=False):
        para = self.doc.add_paragraph()
        add_runs(para, text, size=size, base_italic=italic)
        if align == 'c': para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if align == 'l': para.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if after is not None: para.paragraph_format.space_after = Pt(after)
        if keep: keep_with_next(para)
        return para

    def ul(self, items, numbered=False):
        for i, it in enumerate(items, 1):
            para = self.doc.add_paragraph()
            para.paragraph_format.left_indent = Cm(0.9)
            para.paragraph_format.first_line_indent = Cm(-0.5)
            para.paragraph_format.space_after = Pt(3)
            para.alignment = WD_ALIGN_PARAGRAPH.LEFT
            lead = f'{i}.  ' if numbered else '•  '
            r = para.add_run(lead); r.bold = True; r.font.color.rgb = GOLD
            add_runs(para, it)
        self.doc.paragraphs[-1].paragraph_format.space_after = Pt(8)

    def ol(self, items):
        self.ul(items, numbered=True)

    def quote(self, text, src=None):
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]
        set_cell_bg(c, 'F3ECDA'); set_cell_borders(c, left=(24, 'B8893B')); cell_margins(c, 90, 90, 220, 180)
        para = c.paragraphs[0]; para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        para.paragraph_format.space_after = Pt(2)
        add_runs(para, text, size=10.5, base_italic=True)
        if src:
            sp = c.add_paragraph(); sp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            sp.paragraph_format.space_after = Pt(0)
            add_runs(sp, '— ' + src, size=9, color=GREY)
        self._gap()

    def box(self, kind, title, body):
        fill, border, label = KINDS[kind]
        t = self.doc.add_table(rows=1, cols=1)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]
        set_cell_bg(c, fill)
        set_cell_borders(c, left=(24, border), top=(4, border), bottom=(4, border), right=(4, border))
        cell_margins(c, 100, 100, 200, 180)
        hp = c.paragraphs[0]; hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        hp.paragraph_format.space_after = Pt(3); keep_with_next(hp)
        r = hp.add_run(label.upper() + (' · ' if title else '')); r.bold = True; r.font.size = Pt(8.5); r.font.name = HEAD_FONT
        r.font.color.rgb = RGBColor.from_string(border)
        if title:
            r2 = hp.add_run(title); r2.bold = True; r2.font.size = Pt(10); r2.font.name = HEAD_FONT; r2.font.color.rgb = NAVY
        items = body if isinstance(body, list) else [body]
        for it in items:
            para = c.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            para.paragraph_format.space_after = Pt(3)
            if it.startswith('- '):
                para.paragraph_format.left_indent = Cm(0.6); para.paragraph_format.first_line_indent = Cm(-0.4)
                para.alignment = WD_ALIGN_PARAGRAPH.LEFT
                add_runs(para, '•  ' + it[2:], size=10.5)
            else:
                add_runs(para, it, size=10.5)
        # prevent splitting across pages
        if sum(len(x) for x in items) < 900:
            trPr = t.rows[0]._tr.get_or_add_trPr(); cs = OxmlElement('w:cantSplit'); trPr.append(cs)
        self._gap()

    def table(self, header, rows, widths, size=9.5):
        t = self.doc.add_table(rows=1, cols=len(header))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = False
        for i, h in enumerate(header):
            c = t.rows[0].cells[i]; set_cell_bg(c, '1F2A44'); cell_margins(c, 60, 60, 100, 100)
            set_cell_borders(c, top=(4, '1F2A44'), bottom=(4, '1F2A44'), left=(4, '1F2A44'), right=(4, '1F2A44'))
            para = c.paragraphs[0]; para.alignment = WD_ALIGN_PARAGRAPH.LEFT; para.paragraph_format.space_after = Pt(0)
            add_runs(para, h, size=size, color=RGBColor(255, 255, 255), font=HEAD_FONT, base_bold=True)
            c.width = Cm(widths[i])
        # header repeat
        trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement('w:tblHeader'); trPr.append(th)
        for ri, row in enumerate(rows):
            cells = t.add_row().cells
            for i, txt in enumerate(row):
                c = cells[i]; c.width = Cm(widths[i]); cell_margins(c, 55, 55, 100, 100)
                set_cell_bg(c, 'FFFFFF' if ri % 2 == 0 else 'F7F3E9')
                set_cell_borders(c, top=(4, 'D9D2BF'), bottom=(4, 'D9D2BF'), left=(4, 'D9D2BF'), right=(4, 'D9D2BF'))
                para = c.paragraphs[0]; para.alignment = WD_ALIGN_PARAGRAPH.LEFT; para.paragraph_format.space_after = Pt(0)
                para.paragraph_format.line_spacing = 1.05
                add_runs(para, txt, size=size)
            trPr = t.rows[-1]._tr.get_or_add_trPr(); trPr.append(OxmlElement('w:cantSplit'))
        self._gap()

    def _gap(self, pts=6):
        g = self.doc.add_paragraph(); g.paragraph_format.space_after = Pt(0)
        g.paragraph_format.line_spacing = Pt(pts)
        for r in g.runs: r.font.size = Pt(2)
        pPr = g._p.get_or_add_pPr()
        rpr = OxmlElement('w:rPr'); sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '4'); rpr.append(sz); pPr.append(rpr)

    def slide(self, n, caption=None):
        path = os.path.join(SLIDES, f'f{n:02d}.png')
        para = self.doc.add_paragraph(); para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_before = Pt(6); para.paragraph_format.space_after = Pt(2)
        para.paragraph_format.keep_with_next = True
        para.add_run().add_picture(path, width=Cm(15.6))
        cp = self.doc.add_paragraph(); cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_after = Pt(10)
        add_runs(cp, f'Filmina {n}' + (f'. {caption}' if caption else ''), size=8.5, color=GREY, base_italic=True)
        self.slide_count += 1

    def save(self, path):
        self.doc.save(path)
