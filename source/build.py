import re, math
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer,
    PageBreak, Table, TableStyle, KeepTogether, Flowable)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle, PolyLine, Polygon

from c1 import C1
from c2 import C2, FINAL_STORY, FINAL_ANS

G = "/usr/share/fonts/truetype/google-fonts/"
for n, f in [("Body", "ofl/crimsontext/CrimsonText-Regular.ttf"), ("Body-B", "ofl/crimsontext/CrimsonText-Bold.ttf"),
             ("Body-I", "ofl/crimsontext/CrimsonText-Italic.ttf"), ("Body-BI", "ofl/crimsontext/CrimsonText-BoldItalic.ttf"),
             ("Head", "Poppins-Bold.ttf"), ("HeadM", "Poppins-Medium.ttf"), ("HeadR", "Poppins-Regular.ttf")]:
    pdfmetrics.registerFont(TTFont(n, G + f))
pdfmetrics.registerFont(TTFont("DejaVu", "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"))
pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-B", italic="Body-I", boldItalic="Body-BI")

INK = colors.HexColor("#1d2329"); GREY = colors.HexColor("#6b737c")
ACC = {1: colors.HexColor("#b4532a"), 2: colors.HexColor("#1f6f5c"), 3: colors.HexColor("#2c4f8f"), 4: colors.HexColor("#8a6414")}
TINT = {1: colors.HexColor("#f9eee8"), 2: colors.HexColor("#e9f4f0"), 3: colors.HexColor("#eaf0f9"), 4: colors.HexColor("#f7f0df")}

W, H = A4
LM = RM = 17 * mm
CW = W - LM - RM

def S(name, **kw):
    base = dict(fontName="Body", fontSize=10.8, leading=13.4, textColor=INK)
    base.update(kw)
    return ParagraphStyle(name, **base)

body = S("body", spaceAfter=4.5)
small = S("small", fontSize=9.8, leading=11.8)
bul = S("bul", fontSize=9.8, leading=11.8, leftIndent=9, bulletIndent=0, spaceAfter=1.2)

def clean(s):
    s = re.sub(r"&(?!amp;|lt;|gt;)", "&amp;", s)
    return s.replace("<a href=", "<a color='#2c4f8f' href=")

def P(t, st=body, **kw):
    return Paragraph(clean(t), st, **kw)

def h2(t, acc):
    return P(t.upper(), S("h2", fontName="HeadM", fontSize=8.6, leading=11, textColor=acc, spaceBefore=6, spaceAfter=3))

def boxed(flows, tint, acc, bar=True):
    t = Table([[f] for f in flows], colWidths=[CW])
    st = [("BACKGROUND", (0, 0), (-1, -1), tint), ("LEFTPADDING", (0, 0), (-1, -1), 10),
          ("RIGHTPADDING", (0, 0), (-1, -1), 9), ("TOPPADDING", (0, 0), (-1, -1), 1.5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5), ("TOPPADDING", (0, 0), (-1, 0), 6),
          ("BOTTOMPADDING", (0, -1), (-1, -1), 7)]
    if bar:
        st.append(("LINEBEFORE", (0, 0), (0, -1), 3, acc))
    t.setStyle(TableStyle(st))
    return t

# ---------- drawings ----------
def T(d, x, y, s, size=8, font="HeadR", color=INK, anchor="middle"):
    d.add(String(x, y, s, fontName=font, fontSize=size, fillColor=color, textAnchor=anchor))

def box(d, x, y, w, h, fill=colors.white, stroke=INK, r=5, dash=None, sw=0.9):
    rc = Rect(x, y, w, h, rx=r, ry=r, fillColor=fill, strokeColor=stroke, strokeWidth=sw)
    if dash:
        rc.strokeDashArray = dash
    d.add(rc)

def arrow(d, x1, y1, x2, y2, color=INK, w=1, dash=None):
    l = Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=w)
    if dash:
        l.strokeDashArray = dash
    d.add(l)
    a = math.atan2(y2 - y1, x2 - x1)
    d.add(Polygon([x2, y2, x2 - 6 * math.cos(a - 0.4), y2 - 6 * math.sin(a - 0.4),
                   x2 - 6 * math.cos(a + 0.4), y2 - 6 * math.sin(a + 0.4)], fillColor=color, strokeColor=color))

def v_wason(a, t):
    d = Drawing(CW, 92)
    box(d, 40, 4, 340, 84, fill=t, stroke=a, r=20)
    T(d, 130, 72, "Real rule: any increasing numbers", 8.4, "HeadM", a)
    T(d, 130, 44, "1-2-50: yes", 8.4); T(d, 130, 28, "3-9-10: yes", 8.4)
    box(d, 225, 14, 140, 64, stroke=a, r=18)
    T(d, 295, 60, "Guess: “add 2”", 8.4, "HeadM")
    T(d, 295, 42, "8-10-12: yes", 8.4); T(d, 295, 27, "20-22-24: yes", 8.4)
    T(d, 434, 46, "6-4-2: no", 8.4); T(d, 434, 32, "(a useful test)", 7.5, color=GREY)
    return d

def v_twobytwo(a, t):
    c = S("c", fontName="HeadR", fontSize=8.2, leading=10, alignment=1)
    data = [["", P("<b>Got the result</b>", c), P("<b>Did not get it</b>", c)],
            [P("Did X", c), P("the story you heard", c), P("who tried and failed?", c)],
            [P("Did not do X", c), P("who got it anyway?", c), P("who did neither?", c)]]
    tb = Table(data, colWidths=[90, 150, 150])
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, a), ("BACKGROUND", (1, 1), (1, 1), t),
                            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 3),
                            ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return tb

def v_value(a, t):
    d = Drawing(CW, 124)
    cx, cy = CW / 2, 74
    d.add(Line(cx - 160, cy, cx + 160, cy, strokeColor=GREY, strokeWidth=0.7))
    d.add(Line(cx, 2, cx, 120, strokeColor=GREY, strokeWidth=0.7))
    gain = []; loss = []
    for i in range(0, 101):
        x = i / 100.0
        gain += [cx + x * 150, cy + (x ** 0.7) * 30]
        loss += [cx - x * 150, cy - (x ** 0.7) * 30 * 2.1]
    d.add(PolyLine(gain, strokeColor=a, strokeWidth=2)); d.add(PolyLine(loss, strokeColor=a, strokeWidth=2))
    for sx, sy in [(1, 30), (-1, -63)]:
        l = Line(cx + sx * 150, cy, cx + sx * 150, cy + sy, strokeColor=INK, strokeWidth=0.6); l.strokeDashArray = [2, 2]; d.add(l)
    T(d, cx + 150, cy - 11, "gain 10,000", 7.8); T(d, cx - 150, cy + 6, "lose 10,000", 7.8)
    T(d, cx + 195, cy + 25, "feels good", 7.8, "HeadM", a)
    T(d, cx - 196, cy - 60, "feels about twice as bad", 7.8, "HeadM", a)
    T(d, cx + 6, 115, "how it feels", 7.2, color=GREY, anchor="start")
    T(d, cx + 40, 8, "reference point = the centre", 7.2, color=GREY, anchor="start")
    return d

def v_dissonance(a, t):
    d = Drawing(CW, 104)
    box(d, 30, 72, 160, 28, fill=t, stroke=a); T(d, 110, 83, "“I care about my health”", 8.4)
    box(d, 300, 72, 160, 28, fill=t, stroke=a); T(d, 380, 83, "“I smoke”", 8.4)
    T(d, 245, 83, "CLASH", 9.5, "Head", a)
    d.add(Line(190, 86, 218, 86, strokeColor=a)); d.add(Line(272, 86, 300, 86, strokeColor=a))
    labels = [("Change behaviour", "“I’ll quit”"), ("Change belief", "“Not so harmful”"),
              ("Add an excuse", "“It calms me”"), ("Shrink it", "“Who cares?”")]
    for i, (h, s) in enumerate(labels):
        x = 6 + i * 123
        arrow(d, 245, 72, x + 55, 38, GREY, 0.7)
        box(d, x, 4, 111, 33, stroke=a)
        T(d, x + 55, 23, h, 8, "HeadM"); T(d, x + 55, 10, s, 7.8, color=GREY)
    return d

def v_dk(a, t):
    d = Drawing(CW, 128)
    x0, y0, pw, ph = 90, 22, 280, 96
    d.add(Line(x0, y0, x0 + pw, y0, strokeColor=GREY)); d.add(Line(x0, y0, x0, y0 + ph, strokeColor=GREY))
    xs = [x0 + 30 + i * 73 for i in range(4)]
    actual = [12, 37, 62, 87]; felt = [62, 62, 70, 76]
    pts = lambda v: [c for x, val in zip(xs, v) for c in (x, y0 + val / 100 * ph)]
    l = PolyLine(pts(actual), strokeColor=INK, strokeWidth=1.4); l.strokeDashArray = [4, 3]; d.add(l)
    d.add(PolyLine(pts(felt), strokeColor=a, strokeWidth=2.2))
    for i, x in enumerate(xs):
        T(d, x, 10, ["lowest quarter", "2nd", "3rd", "top quarter"][i], 7.4)
        d.add(Circle(x, y0 + actual[i] / 100 * ph, 2.2, fillColor=INK, strokeColor=INK))
        d.add(Circle(x, y0 + felt[i] / 100 * ph, 2.6, fillColor=a, strokeColor=a))
    T(d, x0 - 4, y0 + ph - 4, "percentile", 7.4, anchor="end", color=GREY)
    T(d, x0 + pw + 8, y0 + 76 / 100 * ph - 8, "what they thought", 7.8, "HeadM", a, "start")
    T(d, x0 + pw + 8, y0 + 87 / 100 * ph + 4, "what they scored", 7.8, "HeadM", INK, "start")
    T(d, x0 + pw + 8, 34, "Schematic shape. Only the", 6.8, color=GREY, anchor="start")
    T(d, x0 + pw + 8, 25, "lowest quarter’s 12 vs 62", 6.8, color=GREY, anchor="start")
    T(d, x0 + pw + 8, 16, "is quoted from the study.", 6.8, color=GREY, anchor="start")
    return d

def chain(a, t, items, loop_label, h=66, shade=()):
    d = Drawing(CW, h)
    n = len(items); gap = 16; bw = (CW - gap * (n - 1)) / n
    for i, s in enumerate(items):
        x = i * (bw + gap)
        box(d, x, h - 34, bw, 30, fill=t if (not shade or i in shade) else colors.white, stroke=a)
        T(d, x + bw / 2, h - 23, s, 8.2, "HeadM")
        if i < n - 1:
            arrow(d, x + bw + 1, h - 19, x + bw + gap - 1, h - 19, a)
    x_last = (n - 1) * (bw + gap) + bw / 2
    d.add(PolyLine([x_last, h - 34, x_last, 16, bw / 2, 16], strokeColor=GREY, strokeWidth=0.8))
    arrow(d, bw / 2, 16, bw / 2, h - 35, GREY, 0.8)
    T(d, CW / 2, 5, loop_label, 7.6, color=GREY)
    return d

def v_metaloop(a, t):
    return chain(a, t, ["PLAN: goal and method?", "MONITOR: do I get it?", "EVALUATE: what worked?"], "feed the lesson into the next plan")

def v_kuhn(a, t):
    return chain(a, t, ["Normal science", "Anomalies", "Crisis", "Revolution"], "the new framework becomes the next “normal science”")

def v_liminal(a, t):
    d = Drawing(CW, 52)
    for i, (h, s) in enumerate([("1. SEPARATION", "leave the old role"), ("2. LIMINAL", "betwixt and between"), ("3. INCORPORATION", "arrive in the new role")]):
        x = i * 168
        box(d, x, 6, 146, 40, fill=t if i == 1 else colors.white, stroke=a, dash=[4, 3] if i == 1 else None, sw=1.6 if i == 1 else 0.9)
        T(d, x + 73, 30, h, 8.4, "Head", a); T(d, x + 73, 16, s, 8)
        if i < 2:
            arrow(d, x + 148, 26, x + 166, 26, a)
    return d

def v_nested(a, t):
    d = Drawing(CW, 112)
    levels = [("Artificial intelligence", colors.white), ("Machine learning: learns from data", t),
              ("Deep learning: many-layer networks", colors.white), ("Large language models", t)]
    for i, (s, f) in enumerate(levels):
        box(d, 70 + i * 24, 4 + i * 3, 360 - i * 48, 106 - i * 27, fill=f, stroke=a, r=8)
        T(d, 250, 98 - i * 24 - (2 if i == 3 else 0), s, 8.4, "HeadM")
    return d

def v_neuron(a, t):
    d = Drawing(CW, 108)
    ins = [("contains “free”: 1", "× 2.0", 88), ("unknown sender: 1", "× 1.5", 54), ("bias (always added)", "− 2.5", 20)]
    for s, w, y in ins:
        box(d, 20, y - 11, 115, 22, stroke=a); T(d, 77, y - 3, s, 8)
        arrow(d, 136, y, 260, 54, GREY, 0.8)
        T(d, 180, y + (54 - y) * 0.35 + 4, w, 8.6, "Head", a)
    d.add(Circle(284, 54, 24, fillColor=t, strokeColor=a)); T(d, 284, 57, "sum", 8, "HeadM"); T(d, 284, 45, "= 1.0", 8)
    arrow(d, 309, 54, 362, 54, a, 1.2)
    box(d, 363, 39, 112, 30, fill=t, stroke=a); T(d, 419, 56, "above 0?", 8); T(d, 419, 44, "yes: SPAM", 8.6, "Head", a)
    return d

def v_retry(a, t):
    d = Drawing(CW, 132)
    cx, sx = 110, 380
    for x, s in [(cx, "Your phone"), (sx, "Server")]:
        box(d, x - 45, 114, 90, 17, fill=t, stroke=a); T(d, x, 119.5, s, 8.4, "HeadM")
        d.add(Line(x, 114, x, 2, strokeColor=GREY, strokeWidth=0.7))
    arrow(d, cx, 100, sx, 100, INK); T(d, 245, 103, "1. Pay 10,000 (key K7)", 8)
    T(d, sx + 8, 94, "charge, save K7", 7.6, anchor="start", color=a)
    arrow(d, sx, 76, 250, 76, a, 1, [3, 3]); T(d, 300, 80, "2. reply: paid", 8)
    T(d, 238, 72, "X  lost", 9, "Head", a, "end")
    arrow(d, cx, 48, sx, 48, INK); T(d, 245, 51, "3. retry: Pay 10,000 (same key K7)", 8)
    T(d, sx + 8, 42, "K7 seen: no charge", 7.6, anchor="start", color=a)
    arrow(d, sx, 18, cx, 18, INK); T(d, 245, 22, "4. same saved reply: paid (charged once)", 8)
    return d

def v_dune(a, t):
    d = Drawing(CW, 176)
    nodes = {"E": (250, 156, "Emperor"), "L": (80, 40, "Landsraad (Great Houses)"), "G": (420, 40, "Spacing Guild")}
    for p, q in [("E", "L"), ("L", "G"), ("G", "E")]:
        d.add(Line(nodes[p][0], nodes[p][1], nodes[q][0], nodes[q][1], strokeColor=GREY, strokeWidth=1.2))
    for k in nodes:
        arrow(d, 250, 84, nodes[k][0] + (0 if k == "E" else (38 if k == "L" else -38)), nodes[k][1] + (-12 if k == "E" else 8), a, 1, [4, 3])
    for k, (x, y, s) in nodes.items():
        box(d, x - 67, y - 11, 134, 23, stroke=INK); T(d, x, y - 3, s, 8.2, "HeadM")
    box(d, 190, 68, 120, 30, fill=t, stroke=a, sw=1.8); T(d, 250, 79, "BENE GESSERIT", 8.8, "Head", a)
    T(d, 262, 120, "Truthsayer", 7.6, anchor="start", color=a)
    T(d, 118, 72, "wives, concubines, teachers", 7.6, color=a)
    T(d, 390, 72, "watching, bargaining", 7.6, color=a)
    box(d, 180, 4, 140, 22, fill=t, stroke=a); T(d, 250, 11, "Fremen: planted legends", 8)
    arrow(d, 250, 68, 250, 28, a, 1, [4, 3])
    T(d, 8, 168, "solid = official balance of power", 7.2, color=GREY, anchor="start")
    T(d, 8, 158, "dashed = the Sisterhood’s reach", 7.2, color=a, anchor="start")
    return d

VIS = dict(wason=v_wason, twobytwo=v_twobytwo, value=v_value, dissonance=v_dissonance, dk=v_dk,
           metaloop=v_metaloop, kuhn=v_kuhn, liminal=v_liminal, nested=v_nested, neuron=v_neuron,
           retry=v_retry, dune=v_dune)

# ---------- document ----------
class Mark(Flowable):
    def __init__(self, key, store, title=None, part=""):
        super().__init__(); self.key = key; self.store = store; self.title = title; self.part = part
    def wrap(self, *a):
        return (0, 0)
    def draw(self):
        self.store[self.key] = self.canv.getPageNumber()
        self.canv.bookmarkPage(self.key)
        if self.title:
            self.canv.addOutlineEntry(self.title, self.key, 0)

def footer(c, doc):
    c.saveState()
    if doc.page > 1:
        c.setFont("HeadR", 7.5); c.setFillColor(GREY)
        c.drawString(LM, 9 * mm, "Thinking Tools · study notes")
        c.drawRightString(W - RM, 9 * mm, str(doc.page))
    c.restoreState()

ALL = C1 + C2
ORDER = {c["key"]: i + 1 for i, c in enumerate(ALL)}

def partno(c):
    return int(c["part"].split()[1])

def cover(pages):
    s = []
    s.append(P("Thinking Tools", S("t", fontName="Head", fontSize=30, leading=38)))
    s.append(P("16 ideas, explained, applied and tested. Each in two pages or fewer.", S("st", fontName="Body-I", fontSize=13.5, leading=17, textColor=GREY, spaceAfter=10)))
    s.append(boxed([P("<b>How to use this pack (about 30 minutes per idea)</b>"),
                    P("1. Read the idea and examples once. 2. Close the page and explain it aloud in your own words. 3. Do the task in writing. 4. Answer the recall questions from memory, then check the back. 5. Come back to it two days later.", small),
                    P("The order is rearranged so the ideas build on each other. I read “Epismetic” as <i>epistemic</i> and “Weights” as the weights inside AI models.", small)],
                   colors.HexColor("#f1f2f4"), INK))
    part = None
    row = S("row", fontSize=11.3, leading=15.2)
    num = S("num", fontSize=11.3, leading=15.2, alignment=2)
    for c in ALL:
        if c["part"] != part:
            part = c["part"]
            s.append(h2(part, ACC[partno(c)]))
        t = Table([[P(f"<a href='#{c['key']}'>{ORDER[c['key']]}. {c['title']}</a>".replace("<a ", "<a "), row), P(str(pages.get(c["key"], "")), num)]], colWidths=[CW - 40, 40])
        t.setStyle(TableStyle([("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
        s.append(t)
    s.append(Spacer(1, 6))
    s.append(P(f"Final challenge: page {pages.get('final', '')} · Answers: page {pages.get('answers', '')}", S("f", fontName="HeadM", fontSize=9)))
    return s

def concept(c, pages):
    n = partno(c); a = ACC[n]; t = TINT[n]
    s = [PageBreak(), Mark(c["key"], pages, f"{ORDER[c['key']]}. {c['title']}")]
    s.append(P(f"{c['part'].upper()}  ·  {ORDER[c['key']]} OF {len(ALL)}", S("k", fontName="HeadM", fontSize=7.8, leading=10, textColor=a)))
    s.append(P(c["title"], S("h1", fontName="Head", fontSize=20, leading=25, spaceAfter=1)))
    s.append(P(c["tag"], S("tag", fontName="Body-I", fontSize=12.6, leading=15.4, textColor=a, spaceAfter=3)))
    s.append(h2("The idea", a))
    for p in c["idea"]:
        s.append(P(p))
    if c.get("visual"):
        s += [Spacer(1, 2), VIS[c["visual"]](a, t), Spacer(1, 2)]
    s.append(h2("Three examples", a))
    for i, (h, x) in enumerate(c["examples"], 1):
        s.append(P(f"<b>{i}. {h}.</b> ".replace("”.</b>", ".”</b>").replace(".”.</b>", ".”</b>") + x))
    if c.get("importance"):
        s.append(h2("Their effect on Dune politics", a))
        for p in c["importance"]:
            s.append(P(p))
    s += [Spacer(1, 3), P(f"<font name='HeadM' size='8.6' color='#{a.hexval()[2:]}'>WATCH OUT  </font>{c['trap']}")]
    s += [Spacer(1, 2), boxed([h2("Your task: apply it", a), P(c["task"], body)], t, a)]
    qs = [h2("Quick recall (answers at the back)", a)] + [P(f"{i}. {q}", bul) for i, (q, _) in enumerate(c["recall"], 1)]
    s.append(KeepTogether(qs))
    res = [h2("Go further", a)]
    for label, key in [("Books", "books"), ("Papers", "papers"), ("Watch / read", "videos")]:
        items = [P(f"<font name='HeadM' size='8'>{label}</font>", small)] + [P(x, bul, bulletText="•") for x in c[key]]
        res += [KeepTogether(items[:2])] + items[2:]
    s += res
    return s

def final(pages):
    s = [PageBreak(), Mark("final", pages, "Final challenge")]
    s.append(P("Final challenge: spot the ideas", S("h1", fontName="Head", fontSize=19, leading=25, spaceAfter=6)))
    s.append(P("Read the story. Underline every place where an idea from this pack is at work, name it, and quote the words that gave it away. Aim for at least five. Then write what Amina could have done differently on day one."))
    for p in FINAL_STORY:
        s.append(boxed([P(p, S("story", fontSize=12, leading=16.5))], colors.HexColor("#f1f2f4"), INK))
    for _ in range(14):
        s += [Spacer(1, 25), Table([[""]], colWidths=[CW], rowHeights=[1], style=TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9cdd2"))]))]
    return s

def answers(pages):
    s = [PageBreak(), Mark("answers", pages, "Answers")]
    s.append(P("Answers and task guides", S("h1", fontName="Head", fontSize=19, leading=25, spaceAfter=4)))
    s.append(P("Try first. Looking early feels like learning and isn’t (see Metacognition).", S("i", fontName="Body-I", textColor=GREY, spaceAfter=6)))
    for c in ALL:
        a = ACC[partno(c)]
        items = [P(f"{ORDER[c['key']]}. {c['title']}", S("ah", fontName="HeadM", fontSize=9, leading=12, textColor=a, spaceBefore=6, spaceAfter=1))]
        items.append(P(" &nbsp; ".join(f"<b>{i}.</b> {ans}" for i, (_, ans) in enumerate(c["recall"], 1)), small))
        items.append(P(f"<i>Task check:</i> {c['guide']}", small))
        s.append(KeepTogether(items))
    s.append(KeepTogether([P("Final challenge", S("ah2", fontName="HeadM", fontSize=9, leading=12, spaceBefore=8)), P(FINAL_ANS, small)]))
    return s

def build(path, known):
    pages = {}
    doc = BaseDocTemplate(path, pagesize=A4, title="Thinking Tools: 16 ideas, explained and applied", author="Study notes")
    frame = Frame(LM, 14 * mm, CW, H - 14 * mm - 13 * mm, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate("p", [frame], onPage=footer)])
    story = cover(known)
    for c in ALL:
        story += concept(c, pages)
    story += final(pages) + answers(pages)
    doc.build(story)
    pages["_total"] = doc.page
    return pages

first = build("/tmp/pass1.pdf", {})
out = "/mnt/user-data/outputs/Thinking_Tools_Study_Notes.pdf"
second = build(out, first)
keys = [c["key"] for c in ALL] + ["final", "answers"]
print("total pages", second["_total"])
for i, k in enumerate(keys[:-2]):
    print(k, second[k], "len", second[keys[i + 1]] - second[k])
print("final", second["final"], "answers", second["answers"])
