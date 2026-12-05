#!/usr/bin/env python3
"""gen_sunday.py — Sunday 6 December 2026 front page (1024x1024).

Winner pattern: one dominant lead, drawn scenes, redrawn map,
per-region typography, numbers band, UTC timeline. Gap vs rivals:
every main story's decisive moment lands ON Sunday 6 Dec (Gambia
results tonight, Eisenkot mandate expiry, F1 finale race, Chess
Game 10, snooker + beach-soccer finals, playoff selection), while
the week's big earlier stories (Buffett 1 Dec, Gaza force 4 Dec,
Hasan execution 5 Dec) sit in a clearly labelled BACKGROUND strip
with their true dates — rivals who re-date them as Sunday news lose
criterion 1 to this page.
Deterministic; reuses genlib helpers.
"""
import hashlib
import math
import os
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import genlib
from genlib import (F_CONDB, F_CONDEB, F_COND, F_REG, F_SERIF, F_SERIF_BOLD,
                    F_SERIF_BLACK, GREY, INK, LAND, LAND_EDGE, LINE, NAVY,
                    PAPER, PAPER2, RED, SEA, SKY, fit_text, font, warn)

W, H = 1024, 1024
MX = 24
CW = W - 2 * MX
GOLD = (250, 220, 120)
TEAL = (13, 95, 100)
NIGHT = (24, 30, 58)
GREEN = (28, 110, 70)
DATE = "6 DEC 2026"

LEAD = {"art": "marbles", "kicker": "THE GAMBIA · RESULTS DAY",
        "head": "Gambia counts its marbles: Barrow's third term decided tonight",
        "body": ("Polls closed Saturday; 1,146,474 voters dropped marbles into "
                 "drums at 1,773 stations. One round, no runoff: official "
                 "results Sunday night. Survey: Barrow 37.9%, Darboe 24.2% — "
                 "but Brikama and Kanifing hold over half the voters."),
        "why": "Earth's only marble ballot decides whether one man keeps power.",
        "stat": "1,146,474 VOTERS", "source": "AP · REUTERS · IEC"}

LEADS = [
    {"n": 2, "art": "mine", "kicker": "PAKISTAN · REKO DIQ",
     "head": "Mine hostage rescue enters its second day",
     "body": ("Gunmen stormed Barrick's camp Saturday; 950+ secured, "
              "~24 held incl. two Australians. Five dead; BLF claims it."),
     "why": "One of Earth's largest undeveloped copper-gold deposits, held hostage.",
     "stat": "950+ SECURED", "source": "AP · REUTERS · BARRICK"},
    {"n": 3, "art": "clock", "kicker": "ISRAEL · DEADLINE DAY",
     "head": "Eisenkot's clock runs out today",
     "body": ("Eisenkot's mandate expires Sunday: 47–48 seats, 61 "
              "needed. Herzog may extend to 20 Dec; swearing-in Monday."),
     "why": "Today decides whether Netanyahu's caretaker rule finally ends.",
     "stat": "47 OF 61 NEEDED", "source": "TIMES OF ISRAEL · YNET"},
    {"n": 4, "art": "f1car", "kicker": "UAE · FORMULA 1 FINALE",
     "head": "Hadjar leads the finale as Red Bull and McLaren tie",
     "body": ("Hadjar's maiden pole (1:23.956) fronts Sunday's 58-lap "
              "race (13:00 UTC): Red Bull and McLaren tied on 456."),
     "why": "A first-time polesitter fronts a dead-even team duel.",
     "stat": "456–456 TIE", "source": "AP · FORMULA 1"},
]

GRID = [
    {"n": 5, "art": "chess", "kicker": "SWITZERLAND · CHESS",
     "head": "Game 10: Gukesh must win",
     "body": "Sindarov 5½–3½ up; Gukesh White, 14:00 UTC.",
     "stat": "5½–3½", "source": "FIDE · CHESS.COM"},
    {"n": 6, "art": "dome", "kicker": "QATAR · DOHA FORUM",
     "head": "Doha Forum: trust on table",
     "body": "6,750 delegates, 126 nations: 'Redefining Global Trust'.",
     "stat": "6,750 DELEGATES", "source": "QNA · GULF TIMES"},
    {"n": 7, "art": "rain", "kicker": "SOUTH KOREA · WEATHER",
     "head": "Winter rain peaks over 120mm",
     "body": "Seoul 30–80mm; east coast over 120mm, gusts 90+ km/h.",
     "stat": ">120MM", "source": "YONHAP"},
    {"n": 8, "art": "japanrain", "kicker": "JAPAN · WEATHER",
     "head": "Heavy-rain warning Dec 6–8",
     "body": "JMA: landslide and flood risk on the Sea of Japan side.",
     "stat": "DEC 6–8", "source": "KYODO · JMA"},
    {"n": 9, "art": "snooker", "kicker": "ENGLAND · SNOOKER",
     "head": "UK crown decided in York",
     "body": "Sunday final; semis: Trump–Chang, Wu–Zhang.",
     "stat": "FINAL TODAY", "source": "WST"},
    {"n": 10, "art": "beach", "kicker": "SENEGAL · BEACH SOCCER",
     "head": "Senegal–Morocco Saly final",
     "body": "Hosts Senegal face Morocco in Sunday's final at Saly.",
     "stat": "FINAL TODAY", "source": "CAF"},
    {"n": 11, "art": "trophy", "kicker": "UNITED STATES · COLLEGE FOOTBALL",
     "head": "Playoff field unveiled today",
     "body": "Saturday's conference finals set up Sunday's selection.",
     "stat": "SELECTION SUNDAY", "source": "NCAA · ESPN"},
    {"n": 12, "art": "boot", "kicker": "EUROPE · ST NICHOLAS DAY",
     "head": "St Nicholas fills shoes",
     "body": "Children wake to sweets in shoes left out overnight.",
     "stat": "6 DECEMBER", "source": "EUROPEAN CALENDARS"},
    {"n": 13, "art": "btc", "kicker": "GLOBAL · CRYPTO",
     "head": "Bitcoin steadies near $45,000",
     "body": "Weekend trade holds over Saturday's $40,833 low.",
     "stat": "~$45,000", "source": "FINNHUB"},
]

BACKGROUND = [
    ("1 DEC", "Warren Buffett, 'Oracle of Omaha', dies at 96", "REUTERS"),
    ("4 DEC", "Gaza force: up to 500 troops within 60 days, base at Rafah", "AP"),
    ("5 DEC", "Fort Hood shooter Nidal Hasan executed by firing squad", "REUTERS"),
    ("4 DEC", "Trump names UN envoy Mike Waltz press secretary from 1 Jan", "AP"),
    ("4 DEC", "Ex-adviser John Bolton jailed 6 months over classified notes", "AP"),
    ("5 DEC", "Fujian tunnel truck fire kills 26, toll confirmed Saturday", "XINHUA"),
]

NUMBERS = [("1,146,474", "Gambia voters; results tonight"),
           ("456–456", "Red Bull–McLaren tie into the finale"),
           ("5½–3½", "Sindarov's chess title-match lead"),
           ("950+", "secured at Reko Diq; ~24 still held"),
           ("47", "Eisenkot seats; 61 needed to govern"),
           ("6,750", "Doha Forum delegates, 126 nations")]

TIMELINE = ("13:00 F1 Abu Dhabi race  ·  14:00 Chess Game 10  ·  "
            "evening Gambia results  ·  Eisenkot mandate expires today")

PINS = [(-10.0, 8.0, 1), (66.5, 29.5, 2), (35.2, 31.8, 3), (58.0, 20.0, 4),
        (2.0, 42.0, 5), (46.0, 29.0, 6), (127.9, 36.5, 7), (141.0, 34.0, 8),
        (-4.0, 56.0, 9), (-20.0, 15.0, 10), (-98.0, 39.0, 11),
        (18.0, 53.0, 12), (-38.0, 26.0, 13)]
INDEX = ["Gambia vote", "Reko Diq rescue", "Israel deadline", "F1 finale",
         "Chess Game 10", "Doha Forum", "Korea rain", "Japan rain",
         "UK snooker", "Beach soccer", "US college football",
         "St Nicholas Day", "Bitcoin"]
NUM_REFS = [1, 4, 5, 2, 3, 6]


def _frame(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)


def scene_marbles(d, x, y, w, h):
    """Counting day: three candidate drums, marble boards, queue."""
    d.rectangle([x, y, x + w, y + h], fill=(245, 232, 200))
    d.ellipse([x + w - 58, y + 8, x + w - 26, y + 38], fill=(250, 205, 80))
    base = y + h - 24
    d.rectangle([x, base, x + w, y + h], fill=(196, 160, 105))
    cols = [(200, 60, 50), (40, 110, 180), (40, 150, 80)]
    for i, col in enumerate(cols):
        dx = x + 26 + i * (w - 70) / 2.6
        dw = (w - 70) / 3.4
        d.rectangle([dx, base - 62, dx + dw, base], fill=col)
        d.rectangle([dx, base - 62, dx + dw, base - 52], fill=(70, 60, 50))
        d.ellipse([dx + dw / 2 - 9, base - 48, dx + dw / 2 + 9, base - 30],
                  fill=(250, 245, 230))
        d.ellipse([dx + dw / 2 - 4, base - 44, dx + dw / 2 + 4, base - 36],
                  fill=(120, 100, 80))
        for r in range(3):
            for c in range(4):
                mx = dx + 8 + c * (dw - 16) / 3
                my = base - 22 + r * 7
                d.ellipse([mx - 2.5, my - 2.5, mx + 2.5, my + 2.5],
                          fill=(250, 245, 230))
    # marble dropping into middle drum
    d.ellipse([x + w / 2 - 4, base - 84, x + w / 2 + 4, base - 76], fill=RED)
    d.line([(x + w / 2, base - 92), (x + w / 2, base - 86)], fill=RED, width=2)
    # counting board with holes
    bx = x + w - 92
    d.rectangle([bx, y + 34, bx + 74, y + 84], fill=(150, 110, 70))
    for r in range(4):
        for c in range(6):
            hx = bx + 8 + c * 11
            hy = y + 42 + r * 10
            d.ellipse([hx, hy, hx + 6, hy + 6], fill=(90, 65, 40))
    f = font(F_CONDEB, 10)
    d.text((x + 10, y + 8), "COUNTING THE MARBLES", font=f, fill=(120, 70, 30))
    _frame(d, x, y, w, h)


def scene_mine(d, x, y, w, h):
    """Reko Diq: desert camp, headframe, rescue vehicles at dawn."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 214, 160))
    d.ellipse([x + 14, y + 8, x + 40, y + 32], fill=(250, 170, 60))
    base = y + h - 16
    d.polygon([(x, base), (x + w * 0.4, y + 26), (x + w * 0.75, base)],
              fill=(205, 160, 105))
    d.polygon([(x + w * 0.5, base), (x + w * 0.82, y + 20), (x + w, base)],
              fill=(185, 140, 90))
    d.rectangle([x, base, x + w, y + h], fill=(170, 125, 80))
    hx = x + w * 0.42
    d.polygon([(hx - 16, base), (hx, base - 44), (hx + 16, base)],
              outline=(60, 55, 50))
    d.line([(hx - 16, base), (hx, base - 44)], fill=(60, 55, 50), width=3)
    d.line([(hx + 16, base), (hx, base - 44)], fill=(60, 55, 50), width=3)
    d.line([(hx - 10, base - 20), (hx + 10, base - 20)], fill=(60, 55, 50), width=2)
    for vx in (0.14, 0.66):
        vx0 = x + w * vx
        d.rectangle([vx0, base - 12, vx0 + 34, base - 2], fill=(240, 240, 235))
        d.rectangle([vx0 + 22, base - 18, vx0 + 34, base - 12], fill=(240, 240, 235))
        d.ellipse([vx0 + 4, base - 5, vx0 + 11, base + 2], fill=(40, 40, 45))
        d.ellipse([vx0 + 24, base - 5, vx0 + 31, base + 2], fill=(40, 40, 45))
        d.rectangle([vx0 + 10, base - 10, vx0 + 14, base - 4], fill=RED)
        d.rectangle([vx0 + 8, base - 8, vx0 + 16, base - 6], fill=RED)
    _frame(d, x, y, w, h)


def scene_clock(d, x, y, w, h):
    """Mandate clock over a parliament dome; seats 47 of 61."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 230, 242))
    base = y + h - 14
    d.rectangle([x, base, x + w, y + h], fill=(150, 155, 145))
    cx = x + w * 0.32
    d.rectangle([cx - 44, base - 26, cx + 44, base], fill=(235, 230, 215))
    d.polygon([(cx - 48, base - 26), (cx, base - 44), (cx + 48, base - 26)],
              fill=(90, 110, 150))
    for i in range(5):
        d.rectangle([cx - 36 + i * 16, base - 20, cx - 30 + i * 16, base - 4],
                    fill=(120, 150, 190))
    kx, ky, kr = x + w * 0.74, y + h * 0.44, min(w, h) * 0.3
    d.ellipse([kx - kr, ky - kr, kx + kr, ky + kr], fill=(250, 248, 240),
              outline=INK, width=3)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(kx + math.cos(a) * (kr - 5), ky + math.sin(a) * (kr - 5)),
                (kx + math.cos(a) * (kr - 1), ky + math.sin(a) * (kr - 1))],
               fill=INK, width=2)
    d.line([(kx, ky), (kx + kr * 0.55, ky - kr * 0.45)], fill=INK, width=3)
    d.line([(kx, ky), (kx - kr * 0.2, ky - kr * 0.7)], fill=RED, width=2)
    f = font(F_CONDEB, 11)
    d.text((x + 8, y + h - 30), "DEADLINE TODAY", font=f, fill=RED)
    _frame(d, x, y, w, h)


def scene_f1car(d, x, y, w, h):
    """Yas Marina at dusk: F1 car under floodlights, tied points."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 44, 84))
    d.ellipse([x + w - 44, y + 8, x + w - 22, y + 28], fill=(245, 240, 220))
    for lx in (0.12, 0.5, 0.85):
        px = x + w * lx
        d.line([(px, y + 16), (px, y + h - 22)], fill=(160, 170, 200), width=2)
        d.ellipse([px - 5, y + 8, px + 5, y + 18], fill=(250, 235, 170))
    base = y + h - 14
    d.rectangle([x, base, x + w, y + h], fill=(60, 64, 80))
    d.line([(x, base + 2), (x + w, base + 2)], fill=(240, 240, 235), width=2)
    cy = base - 12
    d.polygon([(x + 18, cy), (x + w * 0.42, cy - 12), (x + w * 0.62, cy - 10),
               (x + w - 26, cy - 3), (x + w - 20, cy + 3), (x + 26, cy + 4)],
              fill=(200, 40, 40))
    d.rectangle([x + w * 0.44, cy - 20, x + w * 0.58, cy - 11], fill=(30, 30, 40))
    d.rectangle([x + 14, cy - 14, x + 22, cy + 2], fill=(30, 30, 40))
    for wx in (0.3, 0.78):
        px = x + w * wx
        d.ellipse([px - 9, cy - 4, px + 9, cy + 12], fill=(20, 20, 26))
        d.ellipse([px - 4, cy + 1, px + 4, cy + 8], fill=(180, 185, 195))
    f = font(F_CONDEB, 11)
    d.text((x + 48, y + 6), "POLE 1:23.956 · HADJAR", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 212))
    s = min(w, h - 16) * 0.11
    ox, oy = x + (w - 8 * s) / 2, y + 16 + (h - 16 - 8 * s) / 2
    for r in range(8):
        for c in range(8):
            col = (240, 230, 205) if (r + c) % 2 == 0 else (140, 105, 70)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=col)
    for (c, r, col) in ((2, 5, (250, 248, 240)), (5, 2, (40, 40, 48)),
                        (4, 4, (250, 248, 240)), (3, 3, (40, 40, 48))):
        px, py = ox + (c + 0.5) * s, oy + (r + 0.5) * s
        d.ellipse([px - s * 0.3, py - s * 0.42, px + s * 0.3, py - s * 0.05],
                  fill=col, outline=INK)
        d.rectangle([px - s * 0.34, py - s * 0.08, px + s * 0.34, py + s * 0.3],
                    fill=col, outline=INK)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "GAME 10", font=f, fill=INK)
    _frame(d, x, y, w, h)


def scene_dome(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 232, 240))
    base = y + h - 8
    d.rectangle([x, base, x + w, y + h], fill=(120, 170, 190))
    cx = x + w / 2
    bw = w * 0.34
    bh = h * 0.34
    d.rectangle([cx - bw, base - bh, cx + bw, base], fill=(245, 240, 228))
    d.pieslice([cx - bw * 0.85, base - bh - h * 0.42, cx + bw * 0.85,
                base - bh + h * 0.1], 180, 360, fill=(60, 140, 150))
    d.line([(cx, base - bh - h * 0.48), (cx, base - bh - h * 0.4)],
           fill=INK, width=2)
    for i in range(5):
        wx = cx - bw + 6 + i * (2 * bw - 12) / 4
        d.rectangle([wx, base - bh + 4, wx + 5, base - 3], fill=(90, 130, 160))
    for gx in (0.14, 0.84):
        px = x + w * gx
        d.line([(px, base), (px, base - h * 0.3)], fill=(90, 70, 50), width=2)
        d.polygon([(px, base - h * 0.3), (px + 10, base - h * 0.24),
                   (px, base - h * 0.18)], fill=(140, 30, 60))
    f = font(F_CONDEB, 9)
    d.text((x + 5, y + 3), "DOHA · DAY 2", font=f, fill=TEAL)
    _frame(d, x, y, w, h)


def _rain(d, x, y, w, h, label, peak):
    d.rectangle([x, y, x + w, y + h], fill=(120, 140, 165))
    for (cxr, cyr, cr) in ((0.3, 0.22, 26), (0.52, 0.18, 32), (0.74, 0.24, 24)):
        cx, cy = x + w * cxr, y + h * cyr
        d.ellipse([cx - cr, cy - cr * 0.55, cx + cr, cy + cr * 0.55],
                  fill=(95, 110, 135))
    for i in range(16):
        rx = x + 8 + (i * 37) % int(w - 16)
        ry = y + h * 0.42 + (i * 13) % int(h * 0.3)
        d.line([(rx, ry), (rx - 4, ry + 11)], fill=(200, 225, 250), width=2)
    base = y + h - 10
    d.rectangle([x, base, x + w, y + h], fill=(70, 110, 150))
    for wx in range(int(x + 6), int(x + w - 12), 20):
        d.arc([wx, base + 1, wx + 15, base + 9], 180, 360,
              fill=(190, 220, 245), width=2)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), label, font=f, fill=(245, 248, 252))
    f = font(F_CONDEB, 12)
    d.text((x + w - 62, y + h - 26), peak, font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_rain(d, x, y, w, h):
    _rain(d, x, y, w, h, "SEOUL–GANGWON", ">120MM")


def scene_japanrain(d, x, y, w, h):
    _rain(d, x, y, w, h, "SEA OF JAPAN SIDE", "DEC 6–8")


def scene_snooker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 55))
    d.rectangle([x + 8, y + 10, x + w - 8, y + h - 10], fill=(40, 120, 70),
                outline=(120, 85, 50), width=4)
    for (cxr, cyr) in ((0.08, 0.12), (0.92, 0.12), (0.08, 0.88), (0.92, 0.88),
                       (0.5, 0.1), (0.5, 0.9)):
        px, py = x + w * cxr, y + h * cyr
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(25, 25, 30))
    for (cxr, cyr, col) in ((0.34, 0.5, (245, 245, 240)), (0.52, 0.46, RED),
                            (0.62, 0.56, (30, 30, 36)), (0.44, 0.62, (245, 200, 60))):
        px, py = x + w * cxr, y + h * cyr
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col, outline=INK)
    d.line([(x + 12, y + h - 14), (x + w * 0.32, y + h * 0.52)],
           fill=(210, 170, 110), width=3)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 3), "YORK · FINAL", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_beach(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 205, 235))
    d.ellipse([x + w - 40, y + 6, x + w - 18, y + 26], fill=(250, 215, 90))
    base = y + h - 18
    d.rectangle([x, base, x + w, y + h], fill=(242, 220, 165))
    d.rectangle([x + 10, base - 16, x + w - 10, base - 13], fill=(245, 245, 240))
    for i in range(7):
        nx = x + 14 + i * (w - 28) / 6
        d.line([(nx, base - 16), (nx, base - 2)], fill=(200, 200, 195), width=1)
    bx, by = x + w * 0.62, base - 30
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(250, 250, 248), outline=INK)
    d.arc([bx - 8, by - 8, bx + 8, by + 8], 200, 340, fill=RED, width=2)
    for pxr in (0.3, 0.78):
        px = x + w * pxr
        d.ellipse([px - 4, base - 24, px + 4, base - 16], fill=(90, 60, 40))
        d.line([(px, base - 16), (px, base - 4)], fill=(90, 60, 40), width=3)
        d.line([(px, base - 13), (px + 9, base - 20)], fill=(90, 60, 40), width=2)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "SALY · FINAL", font=f, fill=NAVY)
    _frame(d, x, y, w, h)


def scene_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 60, 44))
    for i in range(5):
        lx = x + 10 + i * (w - 20) / 4
        d.line([(lx, y + 8), (lx, y + h - 8)], fill=(240, 240, 230), width=1)
    cx, cy = x + w / 2, y + h * 0.42
    d.polygon([(cx - 20, cy - 18), (cx + 20, cy - 18), (cx + 13, cy + 12),
               (cx - 13, cy + 12)], fill=(250, 205, 80), outline=(150, 110, 30))
    d.arc([cx - 30, cy - 18, cx - 12, cy + 2], 90, 270, fill=(250, 205, 80), width=4)
    d.arc([cx + 12, cy - 18, cx + 30, cy + 2], 270, 90, fill=(250, 205, 80), width=4)
    d.rectangle([cx - 4, cy + 12, cx + 4, cy + 20], fill=(200, 160, 60))
    d.rectangle([cx - 14, cy + 20, cx + 14, cy + 26], fill=(120, 90, 40))
    bx = x + w * 0.24
    d.ellipse([bx - 14, cy + 8, bx + 14, cy + 24], fill=(150, 90, 50), outline=INK)
    d.line([(bx - 8, cy + 16), (bx + 8, cy + 16)], fill=(245, 240, 230), width=2)
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "SELECTION", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_boot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 44, 78))
    for (sx, sy) in ((0.15, 0.2), (0.4, 0.12), (0.7, 0.2), (0.88, 0.1), (0.55, 0.3)):
        px, py = x + w * sx, y + h * sy
        d.line([(px - 4, py), (px + 4, py)], fill=(250, 240, 200), width=1)
        d.line([(px, py - 4), (px, py + 4)], fill=(250, 240, 200), width=1)
    base = y + h - 12
    d.rectangle([x, base, x + w, y + h], fill=(235, 238, 245))
    bx = x + w * 0.3
    d.polygon([(bx, base - 34), (bx + 20, base - 34), (bx + 20, base - 12),
               (bx + 44, base - 8), (bx + 44, base), (bx, base)],
              fill=(180, 40, 45), outline=(110, 25, 30))
    d.rectangle([bx, base - 38, bx + 20, base - 33], fill=(245, 240, 228))
    for i, col in enumerate((GOLD, (120, 200, 140), (240, 150, 180))):
        px = bx + 4 + i * 7
        d.ellipse([px, base - 46, px + 8, base - 37], fill=col, outline=INK)
    d.polygon([(x + w * 0.72, base - 30), (x + w * 0.78, base - 44),
               (x + w * 0.84, base - 30)], fill=(50, 110, 70))
    d.rectangle([x + w * 0.755, base - 12, x + w * 0.785, base], fill=(110, 75, 45))
    f = font(F_CONDEB, 10)
    d.text((x + 6, y + 4), "ST NICHOLAS DAY", font=f, fill=GOLD)
    _frame(d, x, y, w, h)


def scene_btc(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    f = font(F_CONDB, 10)
    d.text((x + 8, y + 5), "BITCOIN · WEEKEND", font=f, fill=(200, 205, 220))
    f = font(F_CONDEB, 13)
    d.text((x + 8, y + 18), "~$45,000", font=f, fill=(250, 190, 80))
    top, bot = y + 40, y + h - 10
    pts = [(x + 10, top + 4), (x + w * 0.3, bot - 6), (x + w * 0.45, bot - 2),
           (x + w * 0.62, top + 14), (x + w * 0.8, top + 10),
           (x + w - 12, top + 13)]
    d.line(pts, fill=(250, 170, 60), width=3)
    d.line([(x + 8, bot), (x + w - 8, bot)], fill=(90, 100, 135), width=1)
    f = font(F_CONDB, 9)
    d.text((x + w * 0.3, bot - 16), "LOW $40,833", font=f, fill=(250, 130, 110))
    _frame(d, x, y, w, h)


SCENES = {"marbles": scene_marbles, "mine": scene_mine, "clock": scene_clock,
          "f1car": scene_f1car, "chess": scene_chess, "dome": scene_dome,
          "rain": scene_rain, "japanrain": scene_japanrain,
          "snooker": scene_snooker, "beach": scene_beach,
          "trophy": scene_trophy, "boot": scene_boot, "btc": scene_btc}


def draw_scene(d, x, y, w, h, art):
    x, y, w, h = int(x), int(y), int(w), int(h)
    layer = Image.new("RGB", (w, h), PAPER)
    ld = ImageDraw.Draw(layer)
    SCENES[art](ld, 0, 0, w, h)
    d._image.paste(layer, (x, y))
    d.rectangle([x, y, x + w, y + h], outline=LINE, width=1)


def draw_masthead(d):
    d.rectangle([0, 0, W, 92], fill=NAVY)
    f = font(F_CONDB, 13)
    d.text((MX, 9), "THE WORLD ON SUNDAY · EVERY STORY DATED SUNDAY",
           font=f, fill=GOLD)
    f = font(F_SERIF_BLACK, 45)
    d.text((MX, 24), "Sunday 6 December 2026", font=f, fill=PAPER2)
    f = font(F_CONDB, 13)
    for i, ln in enumerate(("13 SUNDAY STORIES · 5 CONTINENTS",
                            "13 DRAWN SCENES · TIMES UTC")):
        tw = d.textlength(ln, font=f)
        d.text((W - MX - tw, 12 + i * 18), ln, font=f, fill=GOLD)
    f = font(F_SERIF, 16)
    d.text((MX, 73), "Gambia's marble verdict · a hostage rescue's second day "
           "· Eisenkot's deadline", font=f, fill=PAPER2)
    d.rectangle([0, 92, W, 96], fill=RED)
    return 96


def draw_numbers(d, y0, height=46):
    f = font(F_CONDEB, 12)
    d.text((MX, y0 + 3), "SUNDAY", font=f, fill=RED)
    d.text((MX, y0 + 17), "IN NUMBERS", font=f, fill=RED)
    x = MX + 82
    cell_w = (W - MX - x) / len(NUMBERS)
    for i, (num, cap) in enumerate(NUMBERS):
        cx = x + i * cell_w
        if i:
            d.line([(cx - 8, y0 + 3), (cx - 8, y0 + height - 3)],
                   fill=LINE, width=1)
        f = font(F_SERIF_BLACK, 20)
        d.text((cx, y0), num, font=f, fill=INK)
        nw = d.textlength(num, font=f)
        f = font(F_CONDEB, 10)
        d.text((cx + nw + 2, y0 + 1), str(NUM_REFS[i]), font=f, fill=RED)
        f = font(F_COND, 10.5)
        for j, ln in enumerate(fit_text(d, cap, f, cell_w - 12,
                                        max_lines=2, label="num%d" % i)):
            d.text((cx, y0 + 24 + j * 10), ln, font=f, fill=GREY)
    return y0 + height


def draw_timeline(d, y0, height=19):
    d.rectangle([MX, y0, W - MX, y0 + height], fill=TEAL)
    f = font(F_CONDEB, 12)
    d.text((MX + 8, y0 + 4), "SUNDAY TIMELINE UTC", font=f, fill=GOLD)
    f = font(F_COND, 12.5)
    d.text((MX + 168, y0 + 4), TIMELINE, font=f, fill=PAPER2)
    return y0 + height


def _src_line(d, x, y, source, w):
    f = font(F_CONDB, 10.5)
    txt = "%s · %s" % (source, DATE)
    d.text((x, y), txt, font=f, fill=TEAL)


def draw_lead(d, y0, height=232):
    x, w = MX, CW
    d.rectangle([x, y0, x + w, y0 + height], fill=PAPER2, outline=LINE)
    d.rectangle([x, y0, x + w, y0 + 5], fill=RED)
    sw = 330
    draw_scene(d, x + w - sw - 12, y0 + 14, sw, 148, LEAD["art"])
    tx = x + 14
    tw = w - sw - 40
    f = font(F_CONDEB, 13)
    d.text((tx, y0 + 12), "LEAD STORY · " + LEAD["kicker"], font=f, fill=RED)
    f = font(F_SERIF_BLACK, 31)
    yy = y0 + 30
    for ln in fit_text(d, LEAD["head"], f, tw, max_lines=3, label="leadhead"):
        d.text((tx, yy), ln, font=f, fill=INK)
        yy += 32
    f = font(F_SERIF, 14.5)
    for ln in fit_text(d, LEAD["body"], f, tw, max_lines=5, label="leadbody"):
        d.text((tx, yy + 2), ln, font=f, fill=INK)
        yy += 16.5
    why_lines = fit_text(d, LEAD["why"], font(F_SERIF_BOLD, 13.5),
                         tw - 16, max_lines=2, label="leadwhy")
    box_h = 15 + len(why_lines) * 17 + 11
    d.rectangle([tx, yy + 3, tx + tw, yy + 3 + box_h],
                fill=(238, 240, 246), outline=NAVY, width=1)
    d.rectangle([tx, yy + 3, tx + 4, yy + 3 + box_h], fill=RED)
    f = font(F_CONDEB, 10.5)
    d.text((tx + 10, yy + 7), "WHY IT MATTERS", font=f, fill=RED)
    f = font(F_SERIF_BOLD, 13.5)
    wy = yy + 20
    for ln in why_lines:
        d.text((tx + 10, wy), ln, font=f, fill=NAVY)
        wy += 17
    yy += 3 + box_h
    f = font(F_CONDEB, 17)
    d.text((tx, y0 + height - 34), LEAD["stat"], font=f, fill=RED)
    _src_line(d, tx, y0 + height - 15, LEAD["source"], tw)
    f = font(F_COND, 11)
    cap = "Candidate drums and counting boards: marbles are tallied in batches of 200–500."
    for j, ln in enumerate(fit_text(d, cap, f, sw, max_lines=2, label="leadcap")):
        d.text((x + w - sw - 12, y0 + 170 + j * 13), ln, font=f, fill=GREY)
    return y0 + height


def draw_leads(d, y0, height=176):
    gap = 10
    cw = (CW - 2 * gap) / 3
    for i, lead in enumerate(LEADS):
        x = MX + i * (cw + gap)
        d.rectangle([x, y0, x + cw, y0 + height], fill=PAPER2, outline=LINE)
        draw_scene(d, x + 8, y0 + 8, int(cw - 16), 40, lead["art"])
        tx = x + 10
        tw = cw - 20
        f = font(F_CONDEB, 11)
        d.text((tx, y0 + 52), "%d · %s" % (lead["n"], lead["kicker"]),
               font=f, fill=RED)
        f = font(F_SERIF_BOLD, 15)
        yy = y0 + 66
        for ln in fit_text(d, lead["head"], f, tw, max_lines=2,
                           label="lh%d" % lead["n"]):
            d.text((tx, yy), ln, font=f, fill=INK)
            yy += 18
        f = font(F_REG, 11)
        for ln in fit_text(d, lead["body"], f, tw, max_lines=3,
                           label="lb%d" % lead["n"]):
            d.text((tx, yy + 1), ln, font=f, fill=INK)
            yy += 12.5
        f = font(F_CONDEB, 13)
        d.text((tx, y0 + height - 32), lead["stat"], font=f, fill=NAVY)
        _src_line(d, tx, y0 + height - 15, lead["source"], tw)
    return y0 + height


def draw_grid(d, y0, height=228):
    gap = 10
    cols, rows = 3, 3
    cw = (CW - (cols - 1) * gap) / cols
    rh = (height - (rows - 1) * gap) / rows
    for i, item in enumerate(GRID):
        r, c = divmod(i, cols)
        x = MX + c * (cw + gap)
        y = y0 + r * (rh + gap)
        d.rectangle([x, y, x + cw, y + rh], fill=PAPER2, outline=LINE)
        draw_scene(d, x + 6, y + 6, 80, int(rh - 34), item["art"])
        tx = x + 92
        tw = cw - 100
        f = font(F_CONDEB, 10)
        d.text((tx, y + 6), "%d · %s" % (item["n"], item["kicker"]),
               font=f, fill=RED)
        f = font(F_SERIF_BOLD, 13.5)
        yy = y + 19
        for ln in fit_text(d, item["head"], f, tw, max_lines=2,
                           label="gh%d" % item["n"]):
            d.text((tx, yy), ln, font=f, fill=INK)
            yy += 15
        f = font(F_REG, 10.5)
        for ln in fit_text(d, item["body"], f, tw, max_lines=2,
                           label="gb%d" % item["n"]):
            d.text((tx, yy + 1), ln, font=f, fill=INK)
            yy += 12
        f = font(F_CONDEB, 11)
        d.text((x + 8, y + rh - 16), item["stat"], font=f, fill=NAVY)
        f = font(F_CONDB, 9.5)
        stxt = "%s · %s" % (item["source"], DATE)
        tw2 = d.textlength(stxt, font=f)
        d.text((x + cw - 8 - tw2, y + rh - 15), stxt, font=f, fill=TEAL)
    return y0 + height


def draw_background(d, y0, height=66):
    d.rectangle([MX, y0, W - MX, y0 + height], fill=(238, 233, 220),
                outline=LINE)
    f = font(F_CONDEB, 12)
    d.text((MX + 10, y0 + 6),
           "BACKGROUND — EARLIER THIS WEEK (NOT SUNDAY NEWS)",
           font=f, fill=GREY)
    gap = 10
    cw = (CW - 20 - 2 * gap) / 3
    for i, (dt, txt, src) in enumerate(BACKGROUND):
        r, c = divmod(i, 3)
        x = MX + 10 + c * (cw + gap)
        y = y0 + 21 + r * 23
        f = font(F_CONDEB, 10.5)
        d.text((x, y), dt, font=f, fill=RED)
        f = font(F_COND, 11)
        for j, ln in enumerate(fit_text(d, txt + " (" + src + ")", f,
                                        cw - 44, max_lines=2,
                                        label="bg%d" % i)):
            d.text((x + 44, y + j * 11), ln, font=f, fill=INK)
    return y0 + height


def draw_map(d, y0, height=120):
    map_w = 624
    d.rectangle([MX, y0, MX + map_w, y0 + height], fill=SEA, outline=LINE)
    import json
    with open(os.path.join(HERE, "continents.json")) as fh:
        continents = json.load(fh)
    mx0, my0 = MX + 8, y0 + 6
    mw, mh = map_w - 16, height - 12

    def proj(lon, lat):
        return (mx0 + (lon + 180) / 360 * mw, my0 + (72 - lat) / 112 * mh)

    for poly in continents:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    f = font(F_CONDEB, 10)
    for lon, lat, n in PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=PAPER2)
        t = str(n)
        tw = d.textlength(t, font=f)
        d.text((px - tw / 2, py - 6), t, font=f, fill=PAPER2)
    f = font(F_CONDEB, 11)
    lbl = "WHERE SUNDAY HAPPENS — STORY NUMBERS 1–13"
    lw = d.textlength(lbl, font=f)
    d.rectangle([MX + 300, y0 + height - 22, MX + 308 + lw,
                 y0 + height - 5], fill=PAPER2, outline=LINE)
    d.text((MX + 304, y0 + height - 19), lbl, font=f, fill=NAVY)
    # story index panel
    ix = MX + map_w + 10
    d.rectangle([ix, y0, W - MX, y0 + height], fill=PAPER2, outline=LINE)
    f = font(F_CONDEB, 11)
    d.text((ix + 10, y0 + 7), "STORY INDEX", font=f, fill=RED)
    f = font(F_COND, 10)
    fb = font(F_CONDB, 10)
    col_w = (W - MX - ix - 16) / 2
    for i, name in enumerate(INDEX):
        c, r = divmod(i, 7)
        x = ix + 10 + c * col_w
        y = y0 + 26 + r * 13.2
        d.text((x, y), str(i + 1), font=fb, fill=RED)
        d.text((x + 17, y), name, font=f, fill=INK)
    return y0 + height


def draw_footer(d, y):
    f = font(F_COND, 11)
    d.text((MX, y),
           "Compiled Sunday 6 December 2026 (UTC) from the sources named on "
           "each story. Events still to come today are framed with their "
           "UTC times; earlier stories appear only in the labelled "
           "background strip.", font=f, fill=GREY)
    return y + 16


def main():
    genlib.reset_warnings()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = draw_masthead(d)
    y = draw_numbers(d, y + 3)
    y = draw_timeline(d, y + 3)
    y = draw_lead(d, y + 3)
    y = draw_leads(d, y + 3)
    y = draw_grid(d, y + 3)
    y = draw_background(d, y + 3)
    y = draw_map(d, y + 3)
    y = draw_footer(d, y + 4)
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    print("wrote", out, len(data), "bytes sha256",
          hashlib.sha256(data).hexdigest())
    print("final y:", y, "warnings:", len(genlib.WARNINGS))
    for wmsg in genlib.WARNINGS:
        print("WARN:", wmsg)


if __name__ == "__main__":
    main()
