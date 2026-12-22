"""Local PDF renderer. No network resources, executable content or markup."""
from io import BytesIO
from pathlib import Path

import reportlab
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from reading import count, facts, peaks, scale_for

INK, PAPER, GREEN, ORANGE = "#142C39", "#FCFAF4", "#007966", "#A63C14"
PALE, WARM, LINE = "#E2EDE7", "#FCE8D9", "#CCD5CE"
COLORS = ["#BB9AFF", "#80B8FF", "#59D8B3", "#FFA369", "#FF8297"]


class Report:
    def __init__(self, books):
        self.books = books
        self.scale = scale_for(books)
        self.buffer = BytesIO()
        self.c = Canvas(self.buffer, pagesize=(612, 792))
        self.c.setTitle("Cognitive Nutrition | Reading comparison")
        self.c.setAuthor("Food for Thought")
        self.page = 0
        fonts = Path(reportlab.__file__).parent / "fonts"
        for name, file in [("Body", "Vera.ttf"), ("Bold", "VeraBd.ttf")]:
            pdfmetrics.registerFont(TTFont(name, str(fonts / file)))

    def box(self, x, y, w, h, color, radius=0):
        self.c.setFillColor(HexColor(color))
        self.c.roundRect(x, 792-y-h, w, h, radius, fill=1, stroke=0)

    def text(self, x, y, value, size=10, color=INK, bold=False, right=False, width=524):
        face = "Bold" if bold else "Body"
        value = str(value).replace("‑", "-")
        if pdfmetrics.stringWidth(value, face, size) > width:
            while value and pdfmetrics.stringWidth(value+"…", face, size) > width:
                value = value[:-1]
            value += "…"
        if any(ord(ch) not in pdfmetrics.getFont(face).face.charWidths for ch in value):
            raise ValueError("Unsupported glyph in PDF. Use a transliterated short label or a local font with suitable coverage.")
        self.c.setFillColor(HexColor(color))
        self.c.setFont(face, size)
        (self.c.drawRightString if right else self.c.drawString)(x, 792-y, value)

    def start(self, section):
        if self.page:
            self.c.showPage()
        self.page += 1
        self.box(0, 0, 612, 792, PAPER)
        for i in range(4):
            self.box(40+10*i, 31, 8, 8, ORANGE if i == 3 else GREEN, 1)
        self.text(90, 39, "FOOD FOR THOUGHT    /    COGNITIVE NUTRITION", 8, bold=True)
        self.text(572, 39, section, 8, bold=True, right=True, width=220)
        self.box(40, 51, 532, 1, INK)
        self.box(40, 748, 532, 1, LINE)
        self.text(40, 767, "HEALTHY ARTIFACTS    /    EXPERIMENTAL ESTIMATES", 8, bold=True)
        self.text(572, 767, f"READING STUDY     {self.page:02}", 8, bold=True, right=True)

    def banner(self, b, y):
        s, l = b["serving"], b["label"]
        self.box(40, y, 532, 115, INK, 8)
        self.text(55, y+28, b["title"], 13, PAPER, True, width=234)
        self.text(55, y+47, b["author"], 10, PAPER, width=234)
        for x, value, unit in [(304, s["headline"], "CAL / 30 MIN"), (431, l["headline"], "CAL / PORTION" if b["coverage"]=="Partial" else "CAL / WHOLE BOOK")]:
            self.text(x, y+28, count(value), 19, PAPER, True, width=123)
            self.text(x, y+47, unit, 9, "#83E0CA", True)
        self.text(55, y+60, f'{l["rate_text"]} cal/min · {l["intensity"]} intensity · {b["coverage"]}', 9, PAPER, True)
        strip = s["strip"]
        marks = "".join(strip["rows"]).replace(" ", "")
        pitch = min(9.3, 501 / max(1, len(marks)))
        for i, mark in enumerate(marks):
            self.box(55+i*pitch, y+66, pitch*.81, 12, COLORS[5-len(strip["marks"])+strip["marks"].index(mark)], 1)
        extra = strip["extra_calories"]
        key = "30-minute serving    /    10 calories per square"
        self.text(55, y+98, key + (f"    /    +{extra:,} calories" if extra else ""), 9, PAPER)

    def overview(self, items):
        if len({len(b["label"]["breakdown"]) for b in items}) != 1:
            raise ValueError("Reassess legacy books with phases before comparing.")
        self.start("READING COMPARISON")
        self.text(40, 92, "Two books, one half hour" if len(items) == 2 else "A half hour of reading", 25, bold=True)
        self.text(40, 117, "Cognitive calories estimate the effort of understanding what you read.", 11)
        for i, b in enumerate(items):
            self.banner(b, 142+i*129)
        y = 142+len(items)*129+31
        self.text(40, y, "Where the effort goes", 16, bold=True)
        self.box(40, y+17, 532, 25, PALE)
        self.text(49, y+34, "Assessed scope", 10, GREEN, True)
        for i, b in enumerate(items):
            x = 395+165*i
            self.text(x, y+34, f"Book {i+1} · cal / share", 9, GREEN, True, True, 155)
            for j, row in enumerate(b["label"]["breakdown"]):
                yy = y+62+26*j
                if i == 0:
                    self.box(49, yy-8, 9, 9, COLORS[5-len(b["label"]["breakdown"])+j], 1)
                    self.text(66, yy, row["display"], 10)
                    self.box(40, yy+8, 532, .6, LINE)
                val = lambda n: "<1" if not n and row["present"] else count(n)
                self.text(x, yy, f'{val(row["calories"])}   /   {val(row["percent"])}%', 10, right=True)
        self.text(40, y+205, "Understanding follows an idea. Connecting the dots relates it to earlier ideas.", 10)
        self.text(40, y+223, "Each minute counts once. Zero means no separate step for that activity.", 10)
        self.text(40, y+265, "Estimates describe a reading task. They cannot measure literary merit or a reader’s capacity.", 9)

    def book(self, b):
        self.start("COGNITIVE NUTRITION FACTS")
        self.banner(b, 69)
        y = 210
        def again():
            self.start("CONTINUED")
            self.text(40, 84, b["title"], 16, bold=True)
            return 112
        for key, value in b["details"] + facts(b) + [("Scope", b["scope"])]:
            lines = simpleSplit(value, "Body", 10, 404)
            if y+14*(len(lines)-1) > 727:
                y = again()
            self.text(40, y, "What drives effort?" if key == "What drives the effort?" else key, 9.4, GREEN, True, width=120)
            for line in lines:
                if y > 727:
                    y = again()
                self.text(165, y, line, 10, width=407)
                y += 14
            y += 6
        for title, rows in [("Parts", b["parts"]), ("Chapters", b["rows"])]:
            if not rows:
                continue
            highlighted = peaks(rows)
            peak_rate = max(r["rate"] for r in rows)
            peak_cost = max(r["cost"] for r in rows)
            offset = 0
            pitch = 17 if len(rows) >= 31 else 18
            while offset < len(rows):
                if y+75+min(5, len(rows)-offset)*18 > 734 or (
                        y > 112 and y+75+len(rows)*18 > 734 and len(rows) <= 32):
                    y = again()
                self.text(40, y+13, title, 15, bold=True)
                self.text(572, y+12, f"Bar scale  0–{self.scale} cal/min", 9, GREEN, right=True)
                y += 39
                self.box(40, y-14, 532, 20, PALE)
                self.text(46, y, "Section", 9, GREEN, True)
                for x, key in zip([314,400,495,565], ["Words", "Minutes", "Cal/min", "Calories"]):
                    self.text(x, y, key, 9, GREEN, True, True)
                y += 21
                while offset < len(rows) and y <= 705:
                    row = rows[offset]
                    hot = offset in highlighted
                    color = ORANGE if hot else GREEN
                    if hot:
                        self.box(40, y-12, 532, 17, WARM)
                    self.text(46, y, row["title"], 9, INK, hot, width=211)
                    self.box(412, y-6, 45, 4, LINE, 2)
                    bar = 45*row["rate"]/self.scale
                    self.box(412, y-6, bar, 4, color, min(2,bar/2))
                    for x, v, w in [(314, count(row["words"]), 54), (400, row["minutes"], 82),
                                    (495, f'{row["rate"]:.1f}', 35), (565, count(row["calories"]), 65)]:
                        self.text(x, y, v, 9, color if x==495 else INK, (x == 495 and row["rate"] == peak_rate) or (x == 565 and row["cost"] == peak_cost), True, w)
                    self.box(40, y+5, 532, .4, LINE)
                    y += pitch
                    offset += 1
                self.text(40, y+3, "Bold numbers mark the highest rate and largest total. Sections round separately and include tagged setup.", 8.4)
                y += 28

    def finish(self):
        for i in range(0, len(self.books), 2):
            self.overview(self.books[i:i+2])
        for b in self.books:
            self.book(b)
        self.c.save()
        return self.buffer.getvalue()


def render(books, path):
    content = Report(books).finish()
    with Path(path).open("xb") as stream:
        stream.write(content)
