#!/usr/bin/env python3
"""Render a realistic WhatsApp-style phone screenshot and write it to
/output/entry.png (720x1024 PNG, deterministic, no network, stdlib + Pillow).

The joke (candidate E, scored 24/25): "we need to talk" ... typing ...
3 days later ... still typing ... "take your time". The humour is the
situation and the timing, visible in one glance, on a screen that reads
as a captured chat rather than a composed picture.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 720, 1024
OUT = "/output/entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

TEAL_DARK = (5, 76, 68)       # status bar
TEAL = (7, 94, 84)            # WhatsApp header
TEAL_LIGHT = (178, 223, 219)  # header subtitle
CHAT_BG = (236, 229, 221)     # chat background
BUBBLE_IN = (255, 255, 255)
BUBBLE_OUT = (220, 248, 198)
INK = (17, 27, 33)
GREY = (134, 150, 160)
BLUE_TICK = (83, 189, 235)
CHIP_BG = (213, 234, 245)     # date chip
NOTICE_BG = (252, 243, 198)   # encryption notice
INPUT_BG = (240, 242, 245)
MIC_GREEN = (0, 168, 132)
WHITE = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def draw_bubble(draw, x, y, lines, fnt, time_text, bg, max_w, ticks=False):
    """Draw a chat bubble; returns (bubble_height, bubble_width)."""
    pad_x, pad_y = 20, 14
    line_h = fnt.size + 8
    text_w = max(draw.textlength(line, font=fnt) for line in lines)
    time_w = draw.textlength(time_text, font=font(F_REG, 20)) + (34 if ticks else 6)
    inner_w = max(text_w, time_w)
    bw = inner_w + 2 * pad_x
    bh = len(lines) * line_h + 2 * pad_y + 8
    # tail
    tail = [(x + (14 if bg == BUBBLE_IN else bw - 14), y + 8)]
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=18, fill=bg)
    if bg == BUBBLE_IN:
        draw.polygon([(x + 2, y + 6), (x + 16, y + 6), (x + 2, y + 26)], fill=bg)
    else:
        draw.polygon([(x + bw - 2, y + 6), (x + bw - 16, y + 6), (x + bw - 2, y + 26)], fill=bg)
    ty = y + pad_y
    for line in lines:
        draw.text((x + pad_x, ty), line, font=fnt, fill=INK)
        ty += line_h
    # time (+ blue double tick for outgoing) bottom-right inside bubble
    tf = font(F_REG, 20)
    tw = draw.textlength(time_text, font=tf)
    tx = x + bw - pad_x - tw - (30 if ticks else 0)
    draw.text((tx, y + bh - 28), time_text, font=tf, fill=GREY)
    if ticks:
        tick_x = x + bw - pad_x - 26
        tick_y = y + bh - 24
        for off in (0, 9):
            draw.line([(tick_x + off, tick_y + 5), (tick_x + off + 4, tick_y + 9),
                       (tick_x + off + 10, tick_y - 1)], fill=BLUE_TICK, width=2)
    return bh, bw


def draw_typing_bubble(draw, x, y):
    """Incoming bubble holding three typing dots."""
    bw, bh = 96, 56
    draw.rounded_rectangle([x, y, x + bw, y + bh], radius=18, fill=BUBBLE_IN)
    draw.polygon([(x + 2, y + 6), (x + 16, y + 6), (x + 2, y + 26)], fill=BUBBLE_IN)
    for i, r in enumerate((7, 9, 7)):
        cx = x + 24 + i * 24
        cy = y + bh // 2 + (2 if i == 1 else 0)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 130, 138))
    return bh


def draw_status_bar(draw):
    draw.rectangle([0, 0, W, 34], fill=TEAL_DARK)
    draw.text((24, 6), "9:41", font=font(F_BOLD, 22), fill=WHITE)
    # signal bars
    bx = 588
    for i, h in enumerate((6, 10, 14, 18)):
        draw.rectangle([bx + i * 7, 26 - h, bx + i * 7 + 4, 26], fill=WHITE)
    # battery outline + fill + nub
    draw.rounded_rectangle([636, 10, 682, 24], radius=3, outline=WHITE, width=2)
    draw.rectangle([640, 13, 668, 21], fill=WHITE)
    draw.rectangle([684, 14, 688, 20], fill=WHITE)


def draw_header(draw):
    draw.rectangle([0, 34, W, 110], fill=TEAL)
    # back chevron "<"
    draw.line([(40, 58), (26, 72)], fill=WHITE, width=4)
    draw.line([(26, 72), (40, 86)], fill=WHITE, width=4)
    # avatar circle with initial
    draw.ellipse([56, 48, 104, 96], fill=(165, 214, 167))
    draw.text((74, 56), "S", font=font(F_BOLD, 32), fill=TEAL_DARK)
    # name + typing subtitle
    draw.text((118, 50), "Sarah", font=font(F_BOLD, 30), fill=WHITE)
    draw.text((118, 84), "typing...", font=font(F_REG, 22), fill=TEAL_LIGHT)
    # video icon: rect + triangle
    draw.rounded_rectangle([556, 62, 588, 84], radius=4, outline=WHITE, width=3)
    draw.polygon([(590, 66), (606, 73), (590, 80)], fill=WHITE)
    # call icon: simple handset drawn from a thick arc + ear/mouth pieces
    draw.arc([622, 58, 652, 88], start=200, end=340, fill=WHITE, width=5)
    draw.ellipse([622, 74, 630, 84], fill=WHITE)
    draw.ellipse([644, 58, 652, 68], fill=WHITE)
    # overflow dots
    for i in range(3):
        cy = 62 + i * 11
        draw.ellipse([692 - 3, cy - 3, 692 + 3, cy + 3], fill=WHITE)


def draw_input_bar(draw):
    draw.rectangle([0, 946, W, H], fill=INPUT_BG)
    draw.rounded_rectangle([12, 958, 636, 1010], radius=26, fill=WHITE)
    # smiley: circle + eyes + smile
    draw.ellipse([28, 972, 56, 1000], outline=GREY, width=2)
    draw.ellipse([36, 980, 40, 984], fill=GREY)
    draw.ellipse([46, 980, 50, 984], fill=GREY)
    draw.arc([36, 980, 50, 996], start=15, end=165, fill=GREY, width=2)
    draw.text((66, 972), "Message", font=font(F_REG, 26), fill=(150, 160, 168))
    # attach "+" and camera inside the bar
    draw.text((556, 968), "+", font=font(F_BOLD, 34), fill=GREY)
    draw.rounded_rectangle([592, 972, 622, 998], radius=4, outline=GREY, width=2)
    draw.ellipse([600, 980, 614, 994], outline=GREY, width=2)
    # green mic circle
    draw.ellipse([652, 958, 706, 1010], fill=MIC_GREEN)
    draw.rounded_rectangle([674, 968, 684, 988], radius=5, fill=WHITE)
    draw.arc([668, 980, 690, 1000], start=0, end=180, fill=WHITE, width=2)
    draw.line([(679, 1000), (679, 1006)], fill=WHITE, width=2)


def main():
    img = Image.new("RGB", (W, H), CHAT_BG)
    draw = ImageDraw.Draw(img)

    draw_status_bar(draw)
    draw_header(draw)

    f_msg = font(F_REG, 30)
    f_small = font(F_REG, 22)

    y = 128
    # end-to-end encryption notice chip
    notice = "Messages are end-to-end encrypted."
    nw = draw.textlength(notice, font=f_small) + 36
    nx = (W - nw) // 2
    draw.rounded_rectangle([nx, y, nx + nw, y + 40], radius=8, fill=NOTICE_BG)
    draw.text((nx + 18, y + 8), notice, font=f_small, fill=(90, 80, 40))
    y += 62

    # 1. "we need to talk" (incoming, 21:14)
    bh, _ = draw_bubble(draw, 16, y, ["we need to talk"], f_msg, "21:14",
                        BUBBLE_IN, 480)
    y += bh + 22

    # 2. typing bubble (incoming)
    bh = draw_typing_bubble(draw, 16, y)
    y += bh + 26

    # 3. date chip: "3 days later"
    chip = "3 days later"
    cw = draw.textlength(chip, font=f_small) + 36
    cx = (W - cw) // 2
    draw.rounded_rectangle([cx, y, cx + cw, y + 40], radius=8, fill=CHIP_BG)
    draw.text((cx + 18, y + 8), chip, font=f_small, fill=(60, 80, 95))
    y += 40 + 26

    # 4. typing bubble again (incoming) — still typing, three days on
    bh = draw_typing_bubble(draw, 16, y)
    y += bh + 26

    # 5. "take your time" (outgoing, 09:02, read)
    lines = ["take your time"]
    text_w = draw.textlength(lines[0], font=f_msg)
    bw = text_w + 40
    bx = W - 16 - bw
    bh, _ = draw_bubble(draw, bx, y, lines, f_msg, "09:02", BUBBLE_OUT, 480,
                        ticks=True)

    draw_input_bar(draw)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
