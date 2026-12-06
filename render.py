#!/usr/bin/env python3
"""Render THE WORLD TODAY front page for Monday 7 December 2026.

Builds at 2048x2048 and downscales to the shipped 1024x1024 entry.png.
Every story names its source and date; unfinished counts and Monday
diary items are labelled as pending or preview, never as results.
"""
from PIL import Image, ImageDraw, ImageFont
import os

S = 2048
M = 54
PAPER = (247, 243, 232)
CARD = (255, 253, 247)
INK = (22, 20, 18)
MUTED = (96, 90, 78)
LINE = (201, 192, 169)
RED = (179, 32, 44)
NAVY = (27, 58, 92)
TEAL = (13, 105, 108)
GOLD = (146, 102, 18)
PLUM = (96, 44, 92)
GREEN = (31, 110, 60)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS_SB = "/usr/share/fonts/truetype/noto/NotoSans-SemiBold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (S, S), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def card_height(w, headline, body, hsize=31, bsize=30, extra_h=0):
    hl = wrap(headline, F(SERIF_BOLD, hsize), w - 40)
    bl = wrap(body, F(SANS, bsize), w - 40)
    return 8 + 24 + len(hl) * (hsize + 4) + 3 + len(bl) * (bsize + 3) + extra_h + 28 + 6, hl, bl


def card(x, y, w, kicker, headline, body, source, accent, hsize=31, bsize=30, extra_h=0):
    h, hl, bl = card_height(w, headline, body, hsize, bsize, extra_h)
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=CARD, outline=LINE, width=2)
    d.rectangle([x, y + 14, x + 10, y + h - 14], fill=accent)
    cx = x + 26
    cy = y + 10
    d.text((cx, cy), kicker, font=F(SANS_B, 22), fill=accent)
    cy += 26
    cy = draw_lines(cx, cy, hl, F(SERIF_BOLD, hsize), INK, hsize + 4)
    cy += 2
    cy = draw_lines(cx, cy, bl, F(SANS, bsize), (45, 42, 38), bsize + 3)
    d.text((cx, y + h - 32), source, font=F(SANS_SB, 23), fill=MUTED)
    return h


def brief(y, label, text, source, accent):
    """One-line sourced brief strip: breadth without a full card."""
    h = 52
    d.rounded_rectangle([M, y, S - M, y + h], 12, fill=CARD, outline=LINE, width=2)
    d.rectangle([M, y + 10, M + 10, y + h - 10], fill=accent)
    d.text((M + 26, y + 14), label, font=F(SANS_B, 23), fill=accent)
    lx = M + 26 + d.textlength(label, font=F(SANS_B, 23)) + 18
    d.text((lx, y + 13), text, font=F(SANS_SB, 26), fill=INK)
    sw = d.textlength(source, font=F(SANS_SB, 23))
    d.text((S - M - 22 - sw, y + 14), source, font=F(SANS_SB, 23), fill=MUTED)
    return y + h + 12


def section(y, title, accent):
    d.rectangle([M, y + 5, M + 16, y + 32], fill=accent)
    d.text((M + 28, y), title, font=F(SANS_B, 32), fill=INK)
    tw = d.textlength(title, font=F(SANS_B, 32))
    d.line([M + 42 + tw, y + 19, S - M, y + 19], fill=accent, width=3)
    return y + 33


def row2(y, left, right, accent, hsize=36, bsize=30):
    w = (S - 2 * M - 24) // 2
    h1 = card(M, y, w, *left, accent, hsize, bsize)
    h2 = card(M + w + 24, y, w, *right, accent, hsize, bsize)
    return y + max(h1, h2) + 11


def row3(y, cards, accent, hsize=31, bsize=30):
    w = (S - 2 * M - 40) // 3
    mh = 0
    for i, c in enumerate(cards):
        h = card(M + i * (w + 20), y, w, *c, accent, hsize, bsize)
        mh = max(mh, h)
    return y + mh + 11


# ---------------- masthead ----------------
y = 26
d.line([M, y, S - M, y], fill=INK, width=4)
y += 10
title = "THE WORLD TODAY"
tf = F(SERIF_BLACK, 76)
tw = d.textlength(title, font=tf)
d.text(((S - tw) / 2, y), title, font=tf, fill=INK)
y += 88
sub = "MONDAY 7 DECEMBER 2026  ·  MORNING EDITION  ·  18 SOURCED STORIES + SCORES"
sf = F(SANS_B, 30)
sw = d.textlength(sub, font=sf)
d.text(((S - sw) / 2, y), sub, font=sf, fill=RED)
y += 40
note = "Early Monday: Sunday-night results, live counts still open, and today's diary — each labelled honestly."
nf = F(SANS, 24)
nw = d.textlength(note, font=nf)
d.text(((S - nw) / 2, y), note, font=nf, fill=MUTED)
y += 34
d.line([M, y, S - M, y], fill=INK, width=4)
y += 14

# ---------------- lead story ----------------
lead_h = 224
d.rounded_rectangle([M, y, S - M, y + lead_h], 16, fill=(30, 32, 44), outline=INK, width=3)
lx = M + 32
ly = y + 18
d.text((lx, ly), "LEAD STORY · GAZA", font=F(SANS_B, 25), fill=(255, 196, 110))
ly += 34
lead_head = wrap("Israel: strike kills Hamas's Gaza military chief", F(SERIF_BLACK, 48), 1260)
ly = draw_lines(lx, ly, lead_head, F(SERIF_BLACK, 48), (255, 252, 244), 56)
ly += 6
lead_body = (
    "Israeli forces killed Nafiz Subaih, Hamas's Gaza military chief, in a "
    "pre-dawn strike. Six Palestinians died, including two children, "
    "Gaza's Health Ministry said."
)
ly = draw_lines(lx, ly, wrap(lead_body, F(SANS, 29), 1260), F(SANS, 29), (232, 228, 216), 37)
d.text((lx, ly + 8), "NPR · 6 Dec 2026", font=F(SANS_B, 24), fill=(255, 196, 110))
# dawn skyline illustration, right side of the lead block
ix0, ix1 = S - M - 540, S - M - 30
iy0, iy1 = y + 28, y + lead_h - 28
d.rounded_rectangle([ix0, iy0, ix1, iy1], 12, fill=(58, 66, 96))
d.ellipse([ix0 + 330, iy0 + 30, ix0 + 430, iy0 + 130], fill=(255, 205, 120))
buildings = [(20, 120, 80), (105, 80, 62), (172, 150, 74), (252, 96, 58),
             (316, 132, 84), (406, 88, 60), (472, 116, 54)]
for bx, bh, bw in buildings:
    d.rectangle([ix0 + bx, iy1 - bh, ix0 + bx + bw, iy1 - 8], fill=(24, 26, 40))
    for wy in range(iy1 - bh + 16, iy1 - 24, 26):
        for wx in range(ix0 + bx + 10, ix0 + bx + bw - 12, 22):
            d.rectangle([wx, wy, wx + 9, wy + 12], fill=(255, 214, 130))
d.rectangle([ix0, iy1 - 8, ix1, iy1], fill=(18, 19, 30))
cap = "Gaza City at dawn — illustration"
cf = F(SANS, 22)
capw = d.textlength(cap, font=cf)
capx = ix0 + (ix1 - ix0 - capw) / 2
d.rectangle([capx - 8, iy1 - 36, capx + capw + 8, iy1 - 6], fill=(18, 19, 30))
d.text((capx, iy1 - 33), cap, font=cf, fill=(240, 236, 224))
y += lead_h + 24

# ---------------- world ----------------
y = section(y, "WORLD", RED)
w3 = (S - 2 * M - 40) // 3
h_a = card(M, y, w3, "UKRAINE", "Strikes kill 5 in Zaporizhzhia",
           "724 strikes, 57 settlements; drone hit Christmas-tree crowd.",
           "Euronews · 6 Dec 2026", RED)
h_b = card(M + w3 + 20, y, w3, "PAKISTAN", "8 hostages killed at Reko Diq",
           "One Australian, two South Africans, five Pakistanis died; attackers dead.",
           "NYT · 6 Dec 2026", RED)
h_c = card(M + 2 * (w3 + 20), y, w3, "GAMBIA · COUNT OPEN", "Barrow leads Gambia count",
           "46 of 53 in; no winner declared.",
           "Afrikeye / IEC · 6 Dec 2026", RED, extra_h=62)
gx = M + 2 * (w3 + 20) + 26
bar_y = y + h_c - 82
for i, (name, votes, col) in enumerate([("Barrow", 269956, RED), ("Darboe", 244506, NAVY)]):
    by = bar_y + i * 28
    d.text((gx, by), name, font=F(SANS_B, 21), fill=INK)
    bw2 = int(270 * votes / 269956)
    d.rectangle([gx + 118, by + 2, gx + 118 + bw2, by + 20], fill=col)
    d.text((gx + 128 + bw2, by), f"{votes:,}", font=F(SANS, 21), fill=INK)
y += max(h_a, h_b, h_c) + 12
y = row3(y, [
    ("ISRAEL · PENDING", "Eisenkot at midnight deadline",
     "On 47 of 120 seats, short of 61: announce a government or seek 14 days.",
     "Reuters · 6 Dec 2026"),
    ("UKRAINE TALKS", "Peace-talk frame agreed",
     "US and European envoys finalised a structure; Moscow shows no interest.",
     "Politico Europe · 6 Dec 2026"),
    ("UNITED STATES", "Fort Hood shooter executed",
     "Ex-Maj. Nidal Hasan died by firing squad — first since 1961.",
     "AP · 6 Dec 2026"),
], RED)

# ---------------- asia-pacific ----------------
y = section(y, "ASIA-PACIFIC", TEAL)
y = row3(y, [
    ("INDONESIA", "Papua toll 62; towns reopen",
     "Police: 62 dead, 69 hurt, 11,000+ displaced; Manokwari recovering.",
     "Police / Antara · 6 Dec 2026"),
    ("INDONESIA", "Market collapse kills 3",
     "Singosari Market, Malang, fell before dawn; rescuers searched rubble.",
     "The Hindu · 6 Dec 2026"),
    ("MALAYSIA", "MH370 search resumes",
     "Families say the hunt restarted; no official confirmation. Sri Lanka held 120 in a scam crackdown.",
     "Straits Times · 6 Dec 2026"),
], TEAL)

# ---------------- money ----------------
y = section(y, "MONEY", GOLD)
mw2 = (S - 2 * M - 24) // 2
fh = card(M, y, mw2, "FED WEEK · PREVIEW", "Weak jobs, hike still expected",
          "Payrolls fell 6,000 in November; jobless rate 4.0%. Markets expect +0.25pt to 4.00–4.25% on Wednesday.",
          "Reuters / BLS · 6 Dec 2026", GOLD, hsize=36)
chart_h = 224
cx0 = M + mw2 + 24
d.rounded_rectangle([cx0, y, cx0 + mw2, y + chart_h], 14, fill=CARD, outline=LINE, width=2)
d.rectangle([cx0, y + 14, cx0 + 10, y + chart_h - 14], fill=GOLD)
d.text((cx0 + 26, y + 12), "FRIDAY CLOSE", font=F(SANS_B, 22), fill=GOLD)
d.text((cx0 + 26, y + 38), "Stocks slip; gold rebounds", font=F(SERIF_BOLD, 31), fill=INK)
moves = [("S&P 500 7,297.07", -1.47), ("Nasdaq", -2.37), ("Nikkei 225", -2.70),
         ("Brent $91.63", -1.41), ("Gold $3,795", 1.65)]
my = y + 74
for name, pct in moves:
    d.text((cx0 + 26, my), name, font=F(SANS, 23), fill=INK)
    zero = cx0 + 420
    bw3 = int(abs(pct) * 40)
    col = GREEN if pct > 0 else RED
    if pct < 0:
        d.rectangle([zero - bw3, my + 3, zero, my + 21], fill=col)
    else:
        d.rectangle([zero, my + 3, zero + bw3, my + 21], fill=col)
    d.text((zero + 12, my), f"{pct:+.2f}%", font=F(SANS_B, 23), fill=col)
    my += 22
d.line([cx0 + 420, y + 70, cx0 + 420, my - 4], fill=MUTED, width=2)
d.text((cx0 + 26, y + chart_h - 32), "TalkMarkets / Horizon · 6 Dec 2026", font=F(SANS_SB, 23), fill=MUTED)
y += chart_h + 12
y = brief(y, "TODAY", "Due Monday: eurozone final Q3 GDP, China's November reserves, PM Lecornu's Paris budget briefing.",
          "Dow Jones / Horizon · 7 Dec 2026", GOLD)

# ---------------- science & tech ----------------
y = section(y, "SCIENCE & TECH", PLUM)
y = row3(y, [
    ("CYBERSECURITY", "AI labs find encryption flaws",
     "OpenAI, Anthropic found crypto flaws; upgrades speed up. MI6 warns AI is a catastrophic cyber risk.",
     "Joint stmt 5 Dec · ABC News 6 Dec"),
    ("MEDICINE", "One weakness, 1 in 5 cancers",
     "A BAF mechanism spans ~20% of cancers; CTCF removal reversed harm in animals.",
     "ScienceDaily · 6 Dec 2026"),
    ("ARCHAEOLOGY", "40,000-year-old bird carvings",
     "Two 2 cm mammoth-ivory birds from a German cave: find of the year.",
     "ScienceDaily · 6 Dec 2026"),
], PLUM)

# ---------------- sport ----------------
y = section(y, "SPORT · SUNDAY SCORES", GREEN)
sport_h = 246
d.rounded_rectangle([M, y, S - M, y + sport_h], 14, fill=CARD, outline=LINE, width=2)
d.rectangle([M, y + 14, M + 10, y + sport_h - 14], fill=GREEN)
d.text((M + 26, y + 12), "FOOTBALL", font=F(SANS_B, 23), fill=GREEN)
d.text((M + 26, y + 38), "Chelsea rout Liverpool; Sunderland win derby", font=F(SERIF_BOLD, 33), fill=INK)
scores_left = [
    "Chelsea 3–0 Liverpool",
    "Newcastle 0–1 Sunderland",
    "Man United 3–1 Coventry",
    "Brentford 1–1 Man City",
    "Everton 2–2 Fulham",
]
scores_right = [
    "Barcelona 4–1 Celta Vigo",
    "Frosinone 4–4 Inter · Napoli 0–1 Lecce",
    "Canada W 3–1 Jamaica — 3rd title",
    "England W 3–0 Ukraine",
    "Persebaya 1–3 Persib Bandung",
]
sy = y + 80
for i in range(5):
    d.text((M + 26, sy), scores_left[i], font=F(SANS_SB, 25), fill=INK)
    d.text((M + 1010, sy), scores_right[i], font=F(SANS_SB, 25), fill=INK)
    sy += 26
d.text((M + 26, y + sport_h - 34), "LiveScore · 6 Dec 2026 · Daily Jagran · 7 Dec 2026",
       font=F(SANS_SB, 23), fill=MUTED)
y += sport_h + 14

# ---------------- footer ----------------
d.line([M, y, S - M, y], fill=INK, width=3)
y += 12
foot = ("Compiled early Monday 7 Dec 2026 from the sources named on each story. "
        "“Pending” = count or decision still open at press time; “Preview” = scheduled, not yet decided.")
fy = draw_lines(M, y, wrap(foot, F(SANS, 22), S - 2 * M), F(SANS, 22), MUTED, 27)
print("content ends at", fy, "of", S)

out = img.resize((1024, 1024), Image.LANCZOS)
here = os.path.dirname(os.path.abspath(__file__))
out.save(os.path.join(here, "entry.png"), optimize=True)
print("wrote entry.png", out.size)
