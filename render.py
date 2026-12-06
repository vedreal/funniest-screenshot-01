#!/usr/bin/env python3
"""Render a WhatsApp-style chat screenshot (720x1024) for the
funniest-screenshot bounty. Deterministic, offline, PIL only.

The joke: someone sends "we need to talk", types for ages, and three
days later is still typing, so the other person gives up waiting with
"take your time".
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

# WhatsApp palette
TEAL = (7, 94, 84)
TEAL_DARK = (6, 74, 66)
CHAT_BG = (236, 229, 221)
BUBBLE_IN = (255, 255, 255)
BUBBLE_OUT = (220, 248, 198)
CHIP_BG = (210, 226, 240)
CHIP_TEXT = (70, 90, 110)
GREY_TEXT = (120, 120, 120)
DARK_TEXT = (30, 30, 30)
TICKS = (83, 163, 223)
INPUT_BG = (255, 255, 255)
MIC_GREEN = (0, 166, 130)
STATUS_BG = (255, 255, 255)
DOT = (150, 150, 150)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_STATUS = font("DejaVuSans-Bold.ttf", 26)
F_NAME = font("DejaVuSans-Bold.ttf", 30)
F_ONLINE = font("DejaVuSans.ttf", 24)
F_MSG = font("DejaVuSans.ttf", 32)
F_TIME = font("DejaVuSans.ttf", 20)
F_CHIP = font("DejaVuSans-Bold.ttf", 22)
F_INPUT = font("DejaVuSans.ttf", 28)
F_AVATAR = font("DejaVuSans-Bold.ttf", 40)


def draw_chat_pattern(draw):
    """Faint WhatsApp-style doodle pattern on the chat background."""
    import math
    ink = (222, 214, 203)
    for gy in range(160, H - 110, 96):
        for gx in range(20, W - 20, 118):
            ox = (gy // 96) % 2 * 59
            cx, cy = gx + ox, gy
            if cx > W - 40:
                continue
            kind = ((gx // 118) + (gy // 96)) % 4
            if kind == 0:
                draw.ellipse([cx, cy, cx + 10, cy + 10], outline=ink, width=2)
            elif kind == 1:
                draw.line([(cx, cy + 8), (cx + 12, cy)], fill=ink, width=2)
                draw.line([(cx, cy), (cx + 12, cy + 8)], fill=ink, width=2)
            elif kind == 2:
                draw.arc([cx, cy, cx + 14, cy + 14], start=0, end=270,
                         fill=ink, width=2)
            else:
                draw.polygon([(cx + 6, cy), (cx + 12, cy + 12), (cx, cy + 12)],
                             outline=ink, width=2)


def draw_status_bar(draw):
    draw.rectangle([0, 0, W, 44], fill=STATUS_BG)
    draw.text((28, 8), "23:47", font=F_STATUS, fill=(0, 0, 0))
    # signal bars
    x = 560
    for i, h in enumerate((8, 13, 18, 23)):
        draw.rectangle([x + i * 9, 36 - h, x + i * 9 + 6, 36], fill=(0, 0, 0))
    # wifi arcs (simple fan)
    draw.arc([600, 8, 632, 40], start=200, end=340, fill=(0, 0, 0), width=3)
    draw.arc([606, 14, 626, 34], start=200, end=340, fill=(0, 0, 0), width=3)
    draw.ellipse([612, 28, 620, 36], fill=(0, 0, 0))
    # battery outline + fill
    draw.rectangle([646, 12, 692, 32], outline=(0, 0, 0), width=2)
    draw.rectangle([648, 14, 682, 30], fill=(0, 0, 0))
    draw.rectangle([694, 18, 698, 26], fill=(0, 0, 0))


def draw_header(draw):
    draw.rectangle([0, 44, W, 132], fill=TEAL)
    # back arrow
    draw.line([(34, 88), (56, 66)], fill=(255, 255, 255), width=4)
    draw.line([(34, 88), (56, 110)], fill=(255, 255, 255), width=4)
    # avatar
    draw.ellipse([72, 58, 122, 108], fill=(180, 190, 195))
    bw = draw.textlength("B", font=F_AVATAR)
    draw.text((97 - bw / 2, 64), "B", font=F_AVATAR, fill=(255, 255, 255))
    # name + status
    draw.text((138, 60), "Budi", font=F_NAME, fill=(255, 255, 255))
    draw.text((138, 96), "typing...", font=F_ONLINE, fill=(200, 230, 225))
    # video camera icon (simple)
    draw.rectangle([566, 74, 596, 102], outline=(255, 255, 255), width=3)
    draw.polygon([(598, 80), (614, 88), (598, 96)], fill=(255, 255, 255))
    # phone icon (telephone glyph)
    draw.text((632, 66), "\u260e", font=font("DejaVuSans.ttf", 36),
              fill=(255, 255, 255))
    # menu dots
    for cy in (70, 88, 106):
        draw.ellipse([694, cy - 3, 702, cy + 5], fill=(255, 255, 255))


def draw_chip(draw, text, y):
    tw = draw.textlength(text, font=F_CHIP)
    w = int(tw) + 36
    x0 = (W - w) // 2
    draw.rounded_rectangle([x0, y, x0 + w, y + 40], radius=20, fill=CHIP_BG)
    draw.text((x0 + 18, y + 7), text, font=F_CHIP, fill=CHIP_TEXT)
    return y + 40


def wrap(draw, text, max_w, fnt):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_incoming(draw, text, y, time_str):
    max_w = 460
    lines = wrap(draw, text, max_w, F_MSG)
    line_h = 42
    pad = 20
    text_w = max(draw.textlength(l, font=F_MSG) for l in lines)
    bw = int(text_w) + pad * 2 + 60  # room for the time stamp
    bh = len(lines) * line_h + pad * 2 + 8
    x0, y0 = 24, y
    draw.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=18, fill=BUBBLE_IN)
    # little tail
    draw.polygon([(x0 + 6, y0 + 8), (x0 - 8, y0 + 2), (x0 + 6, y0 + 26)],
                 fill=BUBBLE_IN)
    ty = y0 + pad
    for line in lines:
        draw.text((x0 + pad, ty), line, font=F_MSG, fill=DARK_TEXT)
        ty += line_h
    draw.text((x0 + bw - 62, y0 + bh - 28), time_str, font=F_TIME,
              fill=GREY_TEXT)
    return y0 + bh


def draw_typing(draw, y):
    x0, y0 = 24, y
    bw, bh = 128, 62
    draw.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=18, fill=BUBBLE_IN)
    draw.polygon([(x0 + 6, y0 + 8), (x0 - 8, y0 + 2), (x0 + 6, y0 + 26)],
                 fill=BUBBLE_IN)
    for i, cx in enumerate((x0 + 32, x0 + 58, x0 + 84)):
        r = 9 if i == 1 else 8
        draw.ellipse([cx - r, y0 + 31 - r, cx + r, y0 + 31 + r], fill=DOT)
    return y0 + bh


def draw_outgoing(draw, text, y, time_str):
    max_w = 460
    lines = wrap(draw, text, max_w, F_MSG)
    line_h = 42
    pad = 20
    text_w = max(draw.textlength(l, font=F_MSG) for l in lines)
    bw = int(text_w) + pad * 2 + 96  # room for time + ticks
    bh = len(lines) * line_h + pad * 2 + 8
    x0 = W - 24 - bw
    y0 = y
    draw.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=18, fill=BUBBLE_OUT)
    draw.polygon([(x0 + bw - 6, y0 + 8), (x0 + bw + 8, y0 + 2),
                  (x0 + bw - 6, y0 + 26)], fill=BUBBLE_OUT)
    ty = y0 + pad
    for line in lines:
        draw.text((x0 + pad, ty), line, font=F_MSG, fill=DARK_TEXT)
        ty += line_h
    tx = x0 + bw - 92
    draw.text((tx, y0 + bh - 28), time_str, font=F_TIME, fill=GREY_TEXT)
    # double blue ticks
    txx = tx + 58
    tyy = y0 + bh - 24
    for off in (0, 10):
        draw.line([(txx + off, tyy + 8), (txx + off + 5, tyy + 13),
                   (txx + off + 12, tyy + 1)], fill=TICKS, width=3)
    return y0 + bh


def draw_input_bar(draw):
    y0 = H - 96
    draw.rectangle([0, y0, W, H], fill=(245, 245, 245))
    draw.rounded_rectangle([16, y0 + 14, 600, y0 + 82], radius=34,
                           fill=INPUT_BG)
    draw.text((44, y0 + 34), "Message", font=F_INPUT, fill=(160, 160, 160))
    # smiley
    draw.ellipse([556, y0 + 34, 586, y0 + 64], outline=(150, 150, 150), width=3)
    draw.ellipse([565, y0 + 43, 570, y0 + 48], fill=(150, 150, 150))
    draw.ellipse([577, y0 + 43, 582, y0 + 48], fill=(150, 150, 150))
    draw.arc([563, y0 + 44, 580, y0 + 60], start=10, end=170,
             fill=(150, 150, 150), width=3)
    # mic button
    draw.ellipse([624, y0 + 12, 700, y0 + 88], fill=MIC_GREEN)
    draw.rounded_rectangle([652, y0 + 26, 672, y0 + 58], radius=10,
                           fill=(255, 255, 255))
    draw.arc([646, y0 + 42, 678, y0 + 72], start=0, end=180,
             fill=(255, 255, 255), width=4)
    draw.line([(662, y0 + 66), (662, y0 + 76)], fill=(255, 255, 255), width=4)


def main():
    img = Image.new("RGB", (W, H), CHAT_BG)
    draw = ImageDraw.Draw(img)

    draw_status_bar(draw)
    draw_header(draw)
    draw_chat_pattern(draw)

    y = 156
    y = draw_chip(draw, "TODAY", y) + 22
    y = draw_incoming(draw, "we need to talk", y, "23:41") + 18
    y = draw_typing(draw, y) + 26
    y = draw_chip(draw, "3 days later", y) + 26
    y = draw_typing(draw, y) + 26
    y = draw_outgoing(draw, "take your time", y, "23:47") + 18

    draw_input_bar(draw)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
