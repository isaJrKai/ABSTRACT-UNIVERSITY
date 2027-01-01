"""Rebuild the university: python3 tools/build.py  (needs reportlab, python-pptx, fonttools)."""
import re, csv, json, math, glob, sys, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT); sys.path.insert(0, 'source')

def inline(s):
    s = re.sub(r'&(?!amp;|lt;|gt;|nbsp;)', '&amp;', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<!\*)\*([^*]+)\*', r'<i>\1</i>', s)
    return re.sub(r'`([^`]+)`', r'\1', s)

def blocks(text):
    out = []
    for para in re.split(r'\n\s*\n', text.strip()):
        lines = para.split('\n')
        if all(re.match(r'\d+\. ', l) for l in lines):
            out.append(('ol', [inline(re.sub(r'^\d+\. ', '', l)) for l in lines]))
        elif all(l.startswith('- ') for l in lines):
            out.append(('ul', [inline(l[2:]) for l in lines]))
        else:
            out.append(('p', inline(' '.join(lines))))
    return out

def parse(path):
    text = open(path, encoding='utf-8').read()
    course = dict(title=text.split('\n')[0].lstrip('# ').strip(), file=os.path.basename(path), lessons=[])
    for chunk in re.split(r'^## ', text, flags=re.M)[1:]:
        L = dict(title=chunk.split('\n')[0].strip(), tag='', visual=None, sections=[], problems=[], key=[], cards=[])
        L['tag'] = inline(re.search(r'^> (.*)$', chunk, re.M).group(1))
        v = re.search(r'<!-- visual: (\w+) -->', chunk)
        L['visual'] = v.group(1) if v else None
        for sec in re.split(r'^### ', chunk, flags=re.M)[1:]:
            name, body = sec.split('\n', 1)
            name, body = name.strip(), body.strip()
            if name == 'Problems':
                L['problems'] = [(inline(q.strip()), inline(a.strip())) for q, a in
                    re.findall(r'\*\*Q\d+\.\*\*(.*?)\n\*\*A\d+\.\*\*(.*?)(?=\n\*\*Q|\Z)', body, re.S)]
            elif name == 'Key points':
                L['key'] = [inline(l[2:]) for l in body.split('\n') if l.startswith('- ')]
            elif name == 'Flashcards':
                L['cards'] = [tuple(inline(x) for x in l[2:].split(' :: ', 1)) for l in body.split('\n') if ' :: ' in l]
            else:
                L['sections'].append((name, blocks(body)))
        course['lessons'].append(L)
    return course

def thinking_course():
    from c1 import C1
    from c2 import C2
    fix = lambda s: re.sub(r'</?font[^>]*>', '', s).replace('super>', 'sup>').replace("href='", 'href="').replace("'>", '">')
    lessons = []
    for c in C1 + C2:
        sec = [('The idea', [('p', fix(p)) for p in c['idea']]),
               ('Examples', [('ol', [fix(f'<b>{h}.</b> {x}') for h, x in c['examples']])])]
        if c.get('importance'):
            sec.append(('Why they matter', [('p', fix(p)) for p in c['importance']]))
        sec += [('Where people go wrong', [('p', fix(c['trap']))]), ('Your task', [('p', fix(c['task']))]),
                ('Further study', [('ul', [fix(x) for x in c['books'] + c['papers'] + c['videos']])])]
        lessons.append(dict(title=c['title'], tag=fix(c['tag']), visual=None, sections=sec,
            problems=[(fix(q), fix(a)) for q, a in c['recall']], key=[fix(a) for _, a in c['recall']],
            cards=[(fix(q), fix(a)) for q, a in c['recall']]))
    return dict(title='Thinking tools', file='thinking', lessons=lessons)

files = sorted(glob.glob('courses/*.md'))
courses = [parse(f) for f in files]
everything = courses[:1] + [thinking_course()] + courses[1:]

# ---------- offline app ----------
data = json.dumps(everything, ensure_ascii=False).replace('</', '<\\/')
app = open('tools/app.html', encoding='utf-8').read().replace('__DATA__', data)
open('index.html', 'w', encoding='utf-8').write(app)

# ---------- flashcards ----------
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s))
os.makedirs('cards', exist_ok=True)
with open('cards/flashcards.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    for c in everything:
        for L in c['lessons']:
            for q, a in L['cards']:
                w.writerow([strip(q), strip(a), strip(c['title']).replace(' ', '_')])

# ---------- PDFs ----------
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.graphics.shapes import Drawing, PolyLine, Line, String
from fontTools.ttLib import TTFont as FT

def find(name):
    hits = glob.glob('/usr/share/fonts/**/' + name, recursive=True)
    return hits[0] if hits else None

BODY, B, I, H, FALL = 'Times-Roman', 'Times-Bold', 'Times-Italic', 'Helvetica-Bold', None
cover = None
if find('CrimsonText-Regular.ttf'):
    for n, f in [('Body', 'CrimsonText-Regular.ttf'), ('Body-B', 'CrimsonText-Bold.ttf'), ('Body-I', 'CrimsonText-Italic.ttf'),
                 ('Body-BI', 'CrimsonText-BoldItalic.ttf'), ('Head', 'Poppins-Bold.ttf'), ('Fall', 'DejaVuSerif.ttf')]:
        pdfmetrics.registerFont(TTFont(n, find(f)))
    pdfmetrics.registerFontFamily('Body', normal='Body', bold='Body-B', italic='Body-I', boldItalic='Body-BI')
    BODY, H, FALL = 'Body', 'Head', 'Fall'
    cover = set(FT(find('CrimsonText-Regular.ttf')).getBestCmap())

def S(**k):
    d = dict(fontName=BODY, fontSize=11, leading=14, spaceAfter=5); d.update(k)
    return ParagraphStyle('s%d' % id(k), **d)
body, li = S(), S(leftIndent=14, spaceAfter=2.5)
ACC = colors.HexColor('#254f87')

def P(t, st=body, **k):
    t = t.replace('<sup>', '<super>').replace('</sup>', '</super>').replace('<a href=', '<a color="#2c4f8f" href=')
    if cover:
        parts = re.split(r'(<[^>]*>)', t)
        t = ''.join(p if p.startswith('<') else ''.join(ch if ord(ch) in cover else f'<font name="Fall">{ch}</font>' for ch in p) for p in parts)
    return Paragraph(t, st, **k)

def plot(series, labels, xmax, ymax, ymin=0):
    d = Drawing(480, 150)
    d.add(Line(30, 20, 470, 20, strokeColor=colors.grey)); d.add(Line(30, 20, 30, 145, strokeColor=colors.grey))
    for i, (pts, lab) in enumerate(zip(series, labels)):
        col = [ACC, colors.HexColor('#b4532a')][i % 2]
        d.add(PolyLine([v for x, y in pts for v in (30 + x / xmax * 430, 20 + (y - ymin) / (ymax - ymin) * 120)], strokeColor=col, strokeWidth=1.8))
        d.add(String(200, 138 - 12 * i, lab, fontName='Helvetica', fontSize=8, fillColor=col))
    return d

def visual(name):
    if name == 'lorentz':
        return plot([[(i / 100, 1 / math.sqrt(1 - (i / 100) ** 2)) for i in range(0, 100)]], ['gamma against v/c (0 to 0.99)'], 1, 7.5, 1)
    if name == 'brach':
        cyc = [(t - math.sin(t), 2 - (1 - math.cos(t))) for t in [math.pi * i / 60 for i in range(61)]]
        return plot([cyc, [(0, 2), (math.pi, 0)]], ['cycloid: 1.00 s', 'straight line: 1.19 s'], math.pi, 2)
    if name == 'collatz':
        n, seq = 27, [27]
        while n > 1:
            n = n // 2 if n % 2 == 0 else 3 * n + 1; seq.append(n)
        return plot([list(enumerate(seq))], ['the path of 27: 111 steps, peak 9,232'], 111, 9400)

def lesson_flow(L, n):
    s = [P(f'{n}. {L["title"]}', S(fontName=H, fontSize=16, leading=21)), P(f'<i>{L["tag"]}</i>', S(textColor=ACC, fontSize=12))]
    v = visual(L['visual'])
    for i, (name, bl) in enumerate(L['sections']):
        s.append(P(name.upper(), S(fontName=H, fontSize=9, leading=12, textColor=ACC, spaceBefore=6)))
        for kind, val in bl:
            if kind == 'p':
                s.append(P(val))
            else:
                s += [P(x, li, bulletText=f'{j}.' if kind == 'ol' else '•') for j, x in enumerate(val, 1)]
        if i == 0 and v:
            s.append(v)
    if L['problems']:
        s.append(P('PROBLEMS (answers at the back)', S(fontName=H, fontSize=9, textColor=ACC, spaceBefore=6)))
        s += [P(q, li, bulletText=f'{j}.') for j, (q, _) in enumerate(L['problems'], 1)]
    s.append(P('SUMMARY', S(fontName=H, fontSize=9, textColor=ACC, spaceBefore=6)))
    s += [P(x, li, bulletText='•') for x in L['key']]
    return s + [PageBreak()]

def pdf(path, title, chosen):
    s = [Spacer(1, 30 * mm), P(title, S(fontName=H, fontSize=26, leading=34)),
         P('Study method: read, close the page, explain it aloud, solve the problems, then check. Revisit after 1, 3 and 7 days.'), Spacer(1, 8)]
    lessons = [L for c in chosen for L in c['lessons']]
    s += [P(f'{n}. {L["title"]}', li) for n, L in enumerate(lessons, 1)] + [PageBreak()]
    for n, L in enumerate(lessons, 1):
        s += lesson_flow(L, n)
    s.append(P('Answers', S(fontName=H, fontSize=18, leading=24)))
    for n, L in enumerate(lessons, 1):
        if L['problems']:
            s.append(P(f'<b>{n}. {L["title"]}</b>'))
            s += [P(a, li, bulletText=f'{j}.') for j, (_, a) in enumerate(L['problems'], 1)]
    s += [PageBreak(), P('Cut-out flashcards (fold down the middle)', S(fontName=H, fontSize=15, leading=20))]
    cell = S(fontSize=9.5, leading=11.5, spaceAfter=0)
    rows = [[P(q, cell), P(a, cell)] for L in lessons for q, a in L['cards']]
    t = Table(rows, colWidths=[85 * mm, 85 * mm])
    t.setStyle(TableStyle([('GRID', (0, 0), (-1, -1), 0.5, colors.grey), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]))
    s.append(t)
    num = lambda c, d: (c.setFont('Helvetica', 8), c.drawRightString(A4[0] - 18 * mm, 10 * mm, str(d.page)))
    SimpleDocTemplate(path, pagesize=A4, title=title, leftMargin=18 * mm, rightMargin=18 * mm,
                      topMargin=15 * mm, bottomMargin=17 * mm).build(s, onFirstPage=num, onLaterPages=num)

# ---------- slides ----------
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def slides(path, chosen):
    pr = Presentation(); pr.slide_width, pr.slide_height = Inches(13.333), Inches(7.5)
    for c in chosen:
        for L in c['lessons']:
            sl = pr.slides.add_slide(pr.slide_layouts[6])
            def box(y, h, texts, size, bold=False, color=(29, 35, 41)):
                tf = sl.shapes.add_textbox(Inches(.8), Inches(y), Inches(11.7), Inches(h)).text_frame
                tf.word_wrap = True
                for i, t in enumerate(texts):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.text = strip(t); p.font.size = Pt(size); p.font.bold = bold; p.space_after = Pt(10)
                    p.font.color.rgb = RGBColor(*color)
            box(.5, 1, [L['title']], 32, True)
            box(1.6, .9, [L['tag']], 18, False, (37, 79, 135))
            box(2.8, 4.2, ['•  ' + k for k in L['key']], 22)
    pr.save(path)

os.makedirs('pdf', exist_ok=True); os.makedirs('slides', exist_ok=True)
by = lambda test: [c for c in courses if test(c['file'])]
for name, title, chosen in [
        ('1_Mudaala_and_Warrantline', 'Mudaala and Warrantline', by(lambda f: f.startswith('00'))),
        ('2_Central_Topics', 'The Central Topics', by(lambda f: f[:2] in ('01', '02', '03', '04', '05'))),
        ('3_The_Bookshelf', 'The Bookshelf', by(lambda f: f.startswith('06')))]:
    if chosen:
        pdf(f'pdf/{name}.pdf', title, chosen)
        slides(f'slides/{name}.pptx', chosen)

# The requested thinking-tools volume is built from the structured C1/C2 source,
# separately from the five foundational courses above.
thinking = thinking_course()
pdf('pdf/4_Thinking_Tools.pdf', 'Thinking Tools: Mind, Knowledge and Machines', [thinking])
slides('slides/4_Thinking_Tools.pptx', [thinking])

# Advanced comparative religion and spiritual-studies programme:
# each semester receives a complete printable volume and a lecture-deck set.
for name, title, prefix in [
        ('5_Foundations_of_Evil_and_Evidence', 'Foundations of Evil, the Unseen and Evidence', '07-'),
        ('6_African_Religions_and_East_Africa', 'African Religions and East African Cases', '08-'),
        ('7_Global_Occult_Texts_and_Religious_Worlds', 'Global Occult Texts and Comparative Religious Worlds', '09-'),
        ('8_Deception_Discernment_and_Human_Purpose', 'Deception, Discernment and Human Purpose', '10-')]:
    chosen = by(lambda f, prefix=prefix: f.startswith(prefix))
    if chosen:
        pdf(f'pdf/{name}.pdf', title, chosen)
        slides(f'slides/{name}.pptx', chosen)

print({c['file']: len(c['lessons']) for c in everything})
