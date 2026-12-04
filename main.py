"""December 4, 2026 world news, one page.

A single-file infographic renderer. Standard library only. It draws a
1024 by 1024 RGB picture: a navy nameplate, a markets strip, one lead
story and seven cards, then a sources line and a coverage bar. The
picture is a pure function of the stories listed below, so running it
twice gives the same bytes.
"""

import base64, hashlib, math, os, struct, zlib

FONT_BOLD_B64 = (
    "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"
)

FONT_REG_B64 = (
    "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"
)


# Palette as one mapping, looked up by name.
PAL = {
    "ink": (26, 26, 26), "paper": (246, 241, 231), "navy": (15, 43, 70),
    "gold": (201, 162, 39), "white": (255, 255, 255),
    "edge": (198, 190, 168), "hair": (208, 200, 180), "muted": (72, 72, 72),
    "red": (180, 35, 24), "green": (30, 122, 52), "purple": (109, 40, 217),
    "teal": (14, 116, 144), "blue": (36, 86, 166),
    "up": (88, 200, 110), "down": (240, 100, 80),
}
W = H = 1024

# Stories, all verified Dec 4, 2026 from the sources named.
LEAD = {"tag": "GEOPOLITICS", "colour": "red",
        "head": "WOMEN'S QUOTA PASSES IN INDIA",
        "body": "Parliament passes three bills on women's reservation; Rajya Sabha clears the 132nd Amendment 177-65.",
        "src": "JAGRAN JOSH", "icon": "globe", "metric": "177-65 VOTE"}
CARDS = [
    {"tag": "GEOPOLITICS", "colour": "red",
     "head": "HOUTHI MISSILE DOWN OVER RIYADH",
     "body": "Saudi intercepts a Houthi cruise missile over Riyadh; debris hits a tower, 4 injured.",
     "src": "ARAB NEWS", "icon": "alert", "metric": "4 INJURED"},
    {"tag": "GEOPOLITICS", "colour": "red",
     "head": "NOBEL PANEL CHIEF OUSTED",
     "body": "Norway's Labour Party denies Frydnes a second term, a first in 125 years; Trump says it proves the prize is political.",
     "src": "REUTERS", "icon": "doc", "metric": "FIRST IN 125 YEARS"},
    {"tag": "AI & TECH", "colour": "purple",
     "head": "EU VS META ON SCAM ADS",
     "body": "Brussels says Meta failed to stop scam ads; a fine of up to 6% looms.",
     "src": "REUTERS", "icon": "chip", "metric": "UP TO 6% FINE"},
    {"tag": "CLIMATE", "colour": "teal",
     "head": "EL NINO SETS NEW RECORD",
     "body": "UN warns the strongest El Nino since 1950 will persist into 2027.",
     "src": "UN NEWS", "icon": "waves", "metric": "SINCE 1950"},
    {"tag": "AFRICA", "colour": "teal",
     "head": "AFRICA NEEDS $2.8B",
     "body": "Guterres appeals for $2.8B to tackle famine in the Horn of Africa.",
     "src": "JAGRAN JOSH", "icon": "cross", "metric": "$2.8B APPEAL"},
    {"tag": "GEOPOLITICS", "colour": "red",
     "head": "GONZALEZ RETURNS TO VENEZUELA",
     "body": "Opposition leader Edmundo Gonzalez flies home from exile in Spain after 2 years; Machado calls a rally Saturday.",
     "src": "REUTERS", "icon": "globe", "metric": "AFTER 2 YEARS"},
    {"tag": "CLIMATE", "colour": "teal",
     "head": "LA QUAKE RATTLES SOUTHERN CALIFORNIA",
     "body": "A magnitude 4.0 quake strikes off Manhattan Beach, days after a 5.0 offshore tremor.",
     "src": "USGS VIA FOX WEATHER", "icon": "alert", "metric": "MAGNITUDE 4.0"},
]

# Ticker: latest levels as of Dec 4, 01:00 UTC.
TICKER = [
    {"label": "BRENT", "val": "92.94", "chg": "-2.5%", "up": False},
    {"label": "GOLD", "val": "3744", "chg": "+2.5%", "up": True},
    {"label": "S&P", "val": "7406", "chg": "+0.06%", "up": True},
    {"label": "NIKKEI", "val": "61609", "chg": "+1.61%", "up": True},
    {"label": "SENSEX", "val": "83367", "chg": "-0.31%", "up": False},
]

# Regional coverage bar: story counts per region, sums to the 8 stories.
COVERAGE = [
    {"region": "N. AMERICA", "n": 1, "colour": "blue"},
    {"region": "EUROPE", "n": 2, "colour": "red"},
    {"region": "S. ASIA", "n": 1, "colour": "gold"},
    {"region": "M. EAST", "n": 1, "colour": "green"},
    {"region": "AFRICA", "n": 1, "colour": "teal"},
    {"region": "LATAM", "n": 1, "colour": "purple"},
    {"region": "GLOBAL", "n": 1, "colour": "navy"},
]


# --- bitmap face: glyphs sampled on the fly, no resampled copies -------
class Face:
    """A 1-bit typeface decoded from an embedded MF1 blob.

    Blob: b"MF1", cap height, descender, then per code (32..126):
    code, advance, width, height, x-offset, y-offset (signed), then the
    bitmap bits packed MSB-first, ceil(w*h/8) bytes.
    """

    def __init__(self, encoded):
        raw = zlib.decompress(base64.b64decode(encoded))
        assert raw[:3] == b"MF1", "bad font magic"
        self.cap = raw[3]
        self.glyphs = {}
        i = 5
        while i < len(raw):
            code, adv, gw, gh, dx, dy = struct.unpack_from("BBBBbb", raw, i)
            i += 6
            nbytes = (gw * gh + 7) // 8
            self.glyphs[code] = (adv, gw, gh, dx, dy, raw[i:i + nbytes])
            i += nbytes

    def _on(self, glyph, col, row):
        _, gw, _, _, _, bits = glyph
        k = row * gw + col
        return (bits[k >> 3] >> (7 - (k & 7))) & 1

    def _ink(self, glyph, col, row, num, den):
        """Whether output pixel (col, row) of the scaled glyph is set."""
        _, gw, gh, _, _, _ = glyph
        if num >= den:
            return self._on(glyph, min(gw - 1, col * den // num),
                            min(gh - 1, row * den // num))
        c0, c1 = col * den // num, (col + 1) * den // num
        r0, r1 = row * den // num, (row + 1) * den // num
        hits = tot = 0
        for sr in range(r0, min(gh, r1)):
            for sc in range(c0, min(gw, c1)):
                tot += 1
                hits += self._on(glyph, sc, sr)
        return tot and hits * 2 >= tot

    def measure(self, text, num, den, gap=0):
        """Pixel width of text at scale num/den, with `gap` tracking."""
        total = 0
        for ch in text:
            g = self.glyphs.get(ord(ch))
            if g is not None:
                total += max(1, g[0] * num // den) + gap
        return total - gap if text else 0

    def wrap(self, text, num, den, max_w, gap=0):
        """Greedy wrap; returns a list of lines, never empty."""
        space = max(1, self.glyphs[32][0] * num // den) + gap
        lines, cur, cur_w = [], "", 0
        for word in text.split(" "):
            ww = self.measure(word, num, den, gap)
            need = ww if not cur else cur_w + space + ww
            if cur and need > max_w:
                lines.append(cur)
                cur, cur_w = word, ww
            else:
                cur = word if not cur else cur + " " + word
                cur_w = need
        if cur:
            lines.append(cur)
        return lines or [""]

    def draw(self, sheet, x, y_top, text, num, den, rgb, gap=0):
        """Draw text with its line-box top at y_top; returns its width."""
        base = y_top + self.cap * num // den
        pen = x
        for ch in text:
            g = self.glyphs.get(ord(ch))
            if g is None:
                continue
            adv, gw, gh, dx, dy, _ = g
            sadv = max(1, adv * num // den)
            sw = max(1, gw * num // den)
            sh = max(1, gh * num // den)
            ox, oy = pen + dx * num // den, base + dy * num // den
            if gw and gh:
                for r in range(sh):
                    for c in range(sw):
                        if self._ink(g, c, r, num, den):
                            sheet.px(ox + c, oy + r, rgb)
            pen += sadv + gap
        return pen - x - (gap if text else 0)


BOLD = Face(FONT_BOLD_B64)
REG = Face(FONT_REG_B64)


# --- canvas: one flat RGB bytearray -------------------------------------
class Sheet:
    """A 1024x1024 RGB canvas backed by one flat bytearray."""

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.buf = bytearray(w * h * 3)
        self.box(0, 0, w, h, bg)

    def px(self, x, y, rgb):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.buf[i:i + 3] = bytes(rgb)

    def _span(self, x, y, w, h):
        """Clip a rect to the canvas; returns (x0, y0, x1, y1) or None."""
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        return (x0, y0, x1, y1) if x0 < x1 and y0 < y1 else None

    def box(self, x, y, w, h, rgb):
        span = self._span(x, y, w, h)
        if span is None:
            return
        x0, y0, x1, y1 = span
        row = bytes(rgb) * (x1 - x0)
        stride = self.w * 3
        for yy in range(y0, y1):
            at = yy * stride + x0 * 3
            self.buf[at:at + len(row)] = row

    def frame(self, x, y, w, h, rgb):
        self.box(x, y, w, 1, rgb)
        self.box(x, y + h - 1, w, 1, rgb)
        self.box(x, y, 1, h, rgb)
        self.box(x + w - 1, y, 1, h, rgb)

    def seg(self, x0, y0, x1, y1, rgb, thick=1):
        """A straight line, stamped with a square brush of side `thick`."""
        dx, dy = x1 - x0, y1 - y0
        n = max(abs(dx), abs(dy), 1)
        r = thick // 2
        for s in range(n + 1):
            cx = x0 + dx * s // n
            cy = y0 + dy * s // n
            self.box(cx - r, cy - r, thick, thick, rgb)

    def spot(self, cx, cy, r, rgb):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.px(xx, yy, rgb)

    def ring(self, cx, cy, r, rgb, thick=2):
        n = max(32, int(6.28318 * r))
        prev = None
        for s in range(n + 1):
            a = 6.28318 * s / n
            pt = (int(round(cx + r * math.cos(a))),
                  int(round(cy + r * math.sin(a))))
            if prev is not None:
                self.seg(prev[0], prev[1], pt[0], pt[1], rgb, thick)
            prev = pt

    def oval(self, cx, cy, rx, ry, rgb, thick=2):
        n = max(32, int(6.28318 * max(rx, ry)))
        prev = None
        for s in range(n + 1):
            a = 6.28318 * s / n
            pt = (int(round(cx + rx * math.cos(a))),
                  int(round(cy + ry * math.sin(a))))
            if prev is not None:
                self.seg(prev[0], prev[1], pt[0], pt[1], rgb, thick)
            prev = pt


def triangle(sheet, cx, y, w, h, rgb, point_up):
    """Filled triangle, w wide and h tall, top edge at y."""
    for j in range(h):
        if point_up:
            half = (j * (w // 2)) // max(1, h - 1)
        else:
            half = ((h - 1 - j) * (w // 2)) // max(1, h - 1)
        sheet.box(cx - half, y + j, 2 * half + 1, 1, rgb)


def capsule(sheet, x, y, w, h, rgb):
    """Rounded capsule, top-left (x, y)."""
    r = h // 2
    sheet.spot(x + r, y + r, r, rgb)
    sheet.spot(x + w - r, y + r, r, rgb)
    sheet.box(x + r, y, w - 2 * r, h, rgb)


def png_bytes(sheet):
    """Encode a Sheet as a truecolour (type 2, bit depth 8) PNG."""
    raw = bytearray()
    step = sheet.w * 3
    for row in range(sheet.h):
        raw.append(0)
        raw += sheet.buf[row * step:(row + 1) * step]
    idat = zlib.compress(bytes(raw), 9)
    ihdr = struct.pack(">IIBBBBB", sheet.w, sheet.h, 8, 2, 0, 0, 0)
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    for tag, data in ((b"IHDR", ihdr), (b"IDAT", idat), (b"IEND", b"")):
        body = tag + data
        out += struct.pack(">I", len(data)) + body
        out += struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    return bytes(out)


# --- icons: small vector marks, drawn with the Sheet primitives --------
def _globe(s, cx, cy, r, rgb):
    s.ring(cx, cy, r, rgb)
    s.oval(cx, cy, r // 3, r, rgb)
    s.seg(cx - r, cy, cx + r, cy, rgb, 2)
    s.oval(cx, cy, r, r // 3, rgb)


def _alert(s, cx, cy, h, rgb):
    s.seg(cx, cy - h, cx - h, cy + h, rgb, 2)
    s.seg(cx - h, cy + h, cx + h, cy + h, rgb, 2)
    s.seg(cx + h, cy + h, cx, cy - h, rgb, 2)
    s.box(cx - 1, cy - h // 2, 2, h, rgb)
    s.box(cx - 1, cy + h // 2 + 2, 2, 2, rgb)


def _doc(s, cx, cy, h, rgb):
    x0, y0, x1, y1 = cx - h, cy - h, cx + h, cy + h
    s.seg(x0, y0, x1, y0, rgb, 2)
    s.seg(x1, y0, x1, y1, rgb, 2)
    s.seg(x1, y1, x0, y1, rgb, 2)
    s.seg(x0, y1, x0, y0, rgb, 2)
    for yy in (cy - h // 2, cy, cy + h // 2):
        s.seg(cx - h + 4, yy, cx + h - 4, yy, rgb, 2)


def _chart(s, cx, cy, h, rgb):
    s.seg(cx - h, cy + h, cx + h, cy + h, rgb, 2)
    s.seg(cx - h, cy + h, cx - h, cy - h, rgb, 2)
    pts = [(cx - h, cy + h // 3), (cx - h // 3, cy),
           (cx + h // 3, cy - h // 3), (cx + h, cy - 2 * h // 3)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        s.seg(ax, ay, bx, by, rgb, 2)
    s.box(cx + h - 2, cy - 2 * h // 3 - 2, 4, 4, rgb)


def _chip(s, cx, cy, h, rgb):
    x0, y0, x1, y1 = cx - h, cy - h, cx + h, cy + h
    for (ax, ay, bx, by) in ((x0, y0, x1, y0), (x1, y0, x1, y1),
                             (x1, y1, x0, y1), (x0, y1, x0, y0)):
        s.seg(ax, ay, bx, by, rgb, 2)
    m = h // 2
    for (ax, ay, bx, by) in ((cx - m, cy - m, cx + m, cy - m),
                             (cx + m, cy - m, cx + m, cy + m),
                             (cx + m, cy + m, cx - m, cy + m),
                             (cx - m, cy + m, cx - m, cy - m)):
        s.seg(ax, ay, bx, by, rgb, 2)
    for off in (-h // 2, 0, h // 2):
        s.seg(cx + off, y0 - 4, cx + off, y0, rgb, 2)
        s.seg(cx + off, y1, cx + off, y1 + 4, rgb, 2)
        s.seg(x0 - 4, cy + off, x0, cy + off, rgb, 2)
        s.seg(x1, cy + off, x1 + 4, cy + off, rgb, 2)


def _waves(s, cx, cy, h, rgb):
    for yy in (cy - h // 2, cy, cy + h // 2):
        pts = [(cx - h, yy), (cx - h // 2, yy - 3), (cx, yy),
               (cx + h // 2, yy - 3), (cx + h, yy)]
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            s.seg(ax, ay, bx, by, rgb, 2)


def _bars(s, cx, cy, h, rgb):
    bw = h // 2
    hs = (h // 2, h, 3 * h // 2)
    xs = (cx - h, cx - h // 3, cx + h // 3)
    for x, hh in zip(xs, hs):
        s.box(x, cy + h - hh, bw, hh, rgb)
    s.seg(cx - h, cy + h, cx + h + bw, cy + h, rgb, 2)


def _cross(s, cx, cy, h, rgb):
    t = h // 3
    s.box(cx - t, cy - h, 2 * t, 2 * h, rgb)
    s.box(cx - h, cy - t, 2 * h, 2 * t, rgb)


ICONS = {"globe": _globe, "alert": _alert, "doc": _doc, "linechart": _chart,
         "chip": _chip, "waves": _waves, "barchart": _bars, "cross": _cross}


# --- layout ------------------------------------------------------------
def nameplate(s):
    """Navy banner with the paper name, date and edition."""
    s.box(24, 24, 976, 108, PAL["navy"])
    BOLD.draw(s, 48, 36, "THE DAILY GLOBAL BRIEFING", 3, 2, PAL["gold"])
    BOLD.draw(s, 48, 90, "FRIDAY, DECEMBER 4, 2026", 1, 1, PAL["gold"])
    ed = "WORLD EDITION"
    BOLD.draw(s, 1000 - 24 - BOLD.measure(ed, 1, 2), 90, ed, 1, 2, PAL["gold"])
    s.box(24, 132, 976, 4, PAL["gold"])


def markets(s):
    """Dark markets strip: label, value and a coloured change capsule."""
    s.box(24, 140, 976, 44, PAL["ink"])
    s.box(24, 140, 108, 44, PAL["gold"])
    BOLD.draw(s, 38, 154, "MARKETS", 1, 2, PAL["navy"])
    widths = []
    for t in TICKER:
        shown = t["label"] + " " + t["val"] + " "
        widths.append(BOLD.measure(shown, 3, 8) + 4 + 15
                      + BOLD.measure(t["chg"], 3, 8))
    total = sum(widths)
    gap = max(6, (860 - total) // (len(TICKER) - 1))
    x = 140
    for t in TICKER:
        shown = t["label"] + " " + t["val"] + " "
        BOLD.draw(s, x, 154, shown, 3, 8, PAL["white"])
        x += BOLD.measure(shown, 3, 8) + 4
        cw = 15 + BOLD.measure(t["chg"], 3, 8)
        capsule(s, x, 151, cw, 22, PAL["up"] if t["up"] else PAL["down"])
        triangle(s, x + 6, 157, 7, 9, PAL["ink"], t["up"])
        BOLD.draw(s, x + 12, 156, t["chg"], 3, 8, PAL["ink"])
        x += cw + gap


def lead_story(s):
    """The wide lead story with globe medallion and metric pill."""
    st = LEAD
    col = PAL[st["colour"]]
    x, y, w, h = 24, 192, 976, 176
    s.box(x, y, w, h, PAL["white"])
    s.frame(x, y, w, h, PAL["edge"])
    s.box(x, y, w, 6, col)
    BOLD.draw(s, x + 18, y + 16, st["tag"] + "  |  " + st["src"], 1, 2, col)
    s.spot(905, 280, 55, PAL["navy"])
    ICONS[st["icon"]](s, 905, 280, 46, PAL["gold"])
    BOLD.draw(s, x + 18, y + 44, st["head"], 5, 4, PAL["ink"])
    pill_w = REG.measure(st["metric"], 11, 20) + 16
    px = x + w - 18 - pill_w
    capsule(s, px, y + 152, pill_w, 16, col)
    REG.draw(s, px + 8, y + 155, st["metric"], 11, 20, PAL["white"])
    by = y + 100
    for ln in REG.wrap(st["body"], 1, 1, 760)[:3]:
        REG.draw(s, x + 18, by, ln, 1, 1, PAL["ink"])
        by += 23


def card(s, x, y, w, st):
    """One of the seven grid cards: tag line, icon, headline, pill, body."""
    col = PAL[st["colour"]]
    h = 190
    s.box(x, y, w, h, PAL["white"])
    s.frame(x, y, w, h, PAL["edge"])
    s.box(x, y, w, 6, col)
    BOLD.draw(s, x + 18, y + 14, st["tag"] + "  |  " + st["src"], 1, 2, col)
    ICONS[st["icon"]](s, x + w - 30, y + 26, 13, col)
    ly = y + 36
    for ln in BOLD.wrap(st["head"], 1, 1, w - 36)[:2]:
        BOLD.draw(s, x + 18, ly, ln, 1, 1, PAL["ink"])
        ly += 36
    s.box(x + 18, y + 116, w - 36, 1, PAL["hair"])
    pill_w = REG.measure(st["metric"], 11, 20) + 16
    px = x + w - 18 - pill_w
    capsule(s, px, y + 106, pill_w, 16, col)
    REG.draw(s, px + 8, y + 108, st["metric"], 11, 20, PAL["white"])
    by = y + 122
    for ln in REG.wrap(st["body"], 1, 1, w - 36)[:3]:
        REG.draw(s, x + 18, by, ln, 1, 1, PAL["ink"])
        by += 21


def foot(s):
    """Centred sources line plus the regional coverage bar."""
    text = ("Sources: Jagran Josh | Reuters | CNN | UN News | Al Jazeera | "
            "Arab News | USGS. Markets as of Dec 4, 01:00 UTC. All stories "
            "verified Dec 4, 2026.")
    fw = REG.measure(text, 11, 20)
    REG.draw(s, (W - fw) // 2, 982, text, 11, 20, PAL["muted"])
    bx, by, bw, bh = 24, 998, 976, 18
    cx = bx
    for seg in COVERAGE:
        span = bw * seg["n"] // 8
        s.box(cx, by, span, bh, PAL[seg["colour"]])
        lab = seg["region"] + " " + str(seg["n"])
        lw = REG.measure(lab, 11, 20)
        ink = PAL["navy"] if seg["colour"] == "gold" else PAL["white"]
        REG.draw(s, cx + (span - lw) // 2, by + 3, lab, 11, 20, ink)
        cx += span


def paint():
    s = Sheet(W, H, PAL["paper"])
    nameplate(s)
    markets(s)
    lead_story(s)
    # Cards: Row A (2 wide), Row B (3), Row C (2 wide).
    slots = [
        (24, 380, 480), (520, 380, 480),
        (24, 582, 315), (354, 582, 315), (685, 582, 315),
        (24, 784, 480), (520, 784, 480),
    ]
    for (x, y, w), st in zip(slots, CARDS):
        card(s, x, y, w, st)
    foot(s)
    return s


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(paint())
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {path}: {len(data)} bytes, sha256 {digest}", flush=True)


if __name__ == "__main__":
    main()





