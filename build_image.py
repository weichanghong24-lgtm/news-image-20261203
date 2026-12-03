#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image for make.fun.

Layout (fresh design, 1024x1024):
  1. Dark navy masthead with title + date.
  2. Full-width headline banner with a red accent bar (top story).
  3. A 2x3 grid of story cards.
  4. A dark ticker strip with two lines of short news flashes.

Pure Pillow + system DejaVu fonts. Fully deterministic: no timestamps,
no randomness, no network. Running this script twice must produce
byte-identical PNG output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# Palette
PAPER = (247, 243, 234)      # warm off-white page
NAVY = (16, 38, 63)          # masthead / ticker
NAVY_SOFT = (28, 56, 88)
GOLD = (201, 162, 39)        # masthead rule
RED = (178, 34, 34)          # headline accent + kickers
INK = (24, 24, 24)           # body text
GREY = (96, 96, 96)          # secondary text
CARD = (255, 255, 255)       # story cards
CARD_LINE = (214, 206, 192)  # card border
WHITE = (255, 255, 255)
CREAM = (232, 222, 200)

MARGIN = 28


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill, max_lines,
                 line_spacing=6):
    """Draw wrapped text; truncate the last line with an ellipsis if needed."""
    lines = wrap(draw, text, fnt, max_width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=fnt) > max_width:
            last = last[:-1]
        lines[-1] = last + "…"
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + line_spacing
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ------------------------------------------------------------------
    # 1. Masthead: navy bar, title left, date right, gold rule below.
    # ------------------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=NAVY)
    title_f = font(F_BOLD, 36)
    d.text((MARGIN, 28), "THE WORLD IN ONE IMAGE", font=title_f, fill=WHITE)
    date_f = font(F_BOLD, 22)
    date_txt = "THURSDAY · 3 DECEMBER 2026"
    dw = d.textlength(date_txt, font=date_f)
    d.text((W - MARGIN - dw, 36), date_txt, font=date_f, fill=CREAM)
    d.rectangle([0, 96, W, 102], fill=GOLD)

    # ------------------------------------------------------------------
    # 2. Headline banner: white card, red accent bar, kicker, big
    #    headline, deck, source line.
    # ------------------------------------------------------------------
    hx0, hy0, hx1, hy1 = MARGIN, 118, W - MARGIN, 400
    d.rectangle([hx0, hy0, hx1, hy1], fill=CARD, outline=CARD_LINE, width=2)
    d.rectangle([hx0, hy0, hx0 + 14, hy1], fill=RED)

    tx = hx0 + 38
    tw = hx1 - tx - 24
    y = hy0 + 16
    kick_f = font(F_BOLD, 22)
    d.text((tx, y), "TOP STORY  —  STRAIT OF HORMUZ", font=kick_f, fill=RED)
    y += 36

    head_f = font(F_BOLD, 46)
    y = draw_wrapped(d, tx, y,
                     "Tanker hits mine, catches fire\nin the Strait of Hormuz",
                     head_f, tw, INK, max_lines=3, line_spacing=4)
    y += 10

    deck_f = font(F_REG, 24)
    y = draw_wrapped(
        d, tx, y,
        "Iran's Revolutionary Guard navy says the tanker struck a mine while "
        "leaving the strait on an “unauthorised” southern route, sailing in "
        "secret under cover of US military aircraft.",
        deck_f, tw, INK, max_lines=3, line_spacing=5)
    y += 6
    src_f = font(F_BOLD, 20)
    d.text((tx, y), "SOURCE: REUTERS", font=src_f, fill=GREY)

    # ------------------------------------------------------------------
    # 3. Section label + 2x3 story card grid.
    # ------------------------------------------------------------------
    lab_f = font(F_BOLD, 22)
    d.text((MARGIN, 414), "MORE FROM AROUND THE WORLD",
           font=lab_f, fill=NAVY)
    d.rectangle([MARGIN, 444, W - MARGIN, 447], fill=NAVY)

    stories = [
        ("NEPAL", (150, 90, 20),
         "Nepal declares flood missing dead",
         "3,915 missing since the August floods are declared dead, nearly "
         "doubling the toll to 5,366."),
        ("ISRAEL", (16, 38, 63),
         "Eisenkot tipped to replace Netanyahu",
         "Eisenkot is poised to succeed Netanyahu as allies defy the "
         "refusal to rely on Arab parties."),
        ("EUROPE", (34, 110, 70),
         "Denmark, France sign nuclear pact",
         "Frederiksen meets Macron and signs a nuclear-deterrence statement."),
        ("MARKETS", (178, 34, 34),
         "Bitcoin slides below $55,000",
         "Bitcoin fell to $50,900, down over 14% in a day — its first such "
         "drop since September 2024."),
        ("GAZA", (120, 70, 130),
         "Winter storm floods Gaza shelters",
         "More than 20,000 tents are damaged or flooded as a winter storm "
         "swamps shelters across Gaza."),
        ("BRITAIN", (90, 90, 90),
         "UK to ban ransom payments",
         "Hospitals, schools, councils, power and rail firms would be "
         "barred from paying hackers ransoms."),
    ]

    grid_x0, grid_y0 = MARGIN, 458
    gap_x, gap_y = 20, 12
    card_w = (W - 2 * MARGIN - gap_x) // 2
    card_h = 156
    kick2_f = font(F_BOLD, 19)
    title2_f = font(F_BOLD, 24)
    body2_f = font(F_REG, 18)

    for i, (kicker, colour, title, body) in enumerate(stories):
        col, row = i % 2, i // 2
        x0 = grid_x0 + col * (card_w + gap_x)
        y0 = grid_y0 + row * (card_h + gap_y)
        x1, y1 = x0 + card_w, y0 + card_h
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=CARD_LINE, width=1)
        d.rectangle([x0, y0, x1, y0 + 7], fill=colour)
        cx = x0 + 16
        cw = card_w - 32
        cy = y0 + 16
        d.text((cx, cy), kicker, font=kick2_f, fill=colour)
        cy += 28
        cy = draw_wrapped(d, cx, cy, title, title2_f, cw, INK,
                          max_lines=2, line_spacing=2)
        cy += 2
        draw_wrapped(d, cx, cy, body, body2_f, cw, (64, 64, 64),
                     max_lines=2, line_spacing=3)

    # ------------------------------------------------------------------
    # 4. Ticker: dark strip, two centred lines of short flashes.
    # ------------------------------------------------------------------
    ty0 = 960
    d.rectangle([0, ty0, W, H], fill=NAVY)
    d.rectangle([0, ty0, W, ty0 + 3], fill=GOLD)
    tick_f = font(F_BOLD, 19)
    tick_lines = [
        "CANADA EXPORT SYSTEM DOWN AFTER AI ATTACK  •  GOOGLE LAUNCHES GEMINI 4 LIVE",
        "POLAND TO EXPAND ARMY TO 500,000  •  UK, FRANCE DENY KALININGRAD CALL RECORD",
    ]
    ty = ty0 + 10
    for line in tick_lines:
        lw = d.textlength(line, font=tick_f)
        d.text(((W - lw) / 2, ty), line, font=tick_f, fill=WHITE)
        ty += 26

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
