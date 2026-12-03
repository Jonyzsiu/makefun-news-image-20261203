#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news poster (1024x1024 PNG).

Headlines are the day's verified world news, read from AP/Reuters
summaries on 3 December 2026. Deterministic: fixed text, fixed fonts,
fixed layout, no clock, no network, no randomness.
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GREY = (110, 110, 105)
RULE = (200, 192, 175)
GOLD = (242, 193, 78)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


STORIES = [
    (
        "KIM IN BEIJING",
        "Kim Jong Un makes his first state visit to China in 15 years, "
        "and Xi and Kim agree to tighten ties.",
    ),
    (
        "BUFFETT DIES AT 96",
        "Berkshire Hathaway's Warren Buffett dies at 96, and tributes "
        "pour in from world leaders and markets.",
    ),
    (
        "TRUMP CLEARS SYRIA AID",
        "Trump authorizes US military aid to Syria, in a step toward "
        "normalizing ties with Damascus.",
    ),
    (
        "EPSTEIN FILES BILL",
        "The US Senate passes a bill letting states and victims sue for "
        "the Epstein files; it now goes to Trump.",
    ),
]

ALSO = (
    "Michael Caine dies at 93  |  Germany plans a \u20ac6.7bn space "
    "defence package  |  California floods and mudslides"
)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title = font(SANS_B, 62)
    d.text((W // 2, 30), "THE WORLD IN ONE IMAGE", font=title,
           fill=(255, 255, 255), anchor="ma")
    date = font(SANS_B, 34)
    d.text((W // 2, 102), "THURSDAY, 3 DECEMBER 2026", font=date,
           fill=GOLD, anchor="ma")
    d.rectangle([0, 148, W, 156], fill=RED)

    # Stories
    y = 182
    head_f = font(SANS_B, 36)
    body_f = font(SANS, 25)
    for i, (head, body) in enumerate(STORIES, 1):
        # Number badge
        d.rectangle([48, y, 102, y + 54], fill=RED)
        num_f = font(SANS_B, 32)
        d.text((75, y + 27), str(i), font=num_f, fill=(255, 255, 255),
               anchor="mm")
        d.text((122, y + 2), head, font=head_f, fill=INK)
        wrapped = textwrap.wrap(body, width=58)
        by = y + 52
        for line in wrapped[:2]:
            d.text((122, by), line, font=body_f, fill=(60, 60, 60))
            by += 32
        y = by + 26
        if i < len(STORIES):
            d.line([48, y - 12, W - 48, y - 12], fill=RULE, width=2)

    # Also strip
    d.rectangle([48, y + 2, W - 48, y + 104], outline=NAVY, width=3)
    also_h = font(SANS_B, 22)
    d.text((W // 2, y + 14), "ALSO ON 3 DECEMBER 2026", font=also_h,
           fill=NAVY, anchor="ma")
    also_f = font(SANS, 22)
    for j, line in enumerate(textwrap.wrap(ALSO, width=64)):
        d.text((W // 2, y + 48 + j * 26), line, font=also_f,
               fill=(60, 60, 60), anchor="ma")

    # Footer
    foot = font(SANS, 18)
    d.text((W // 2, H - 34), "Drawn from 3 December 2026 world news  \u00b7  make.fun",
           font=foot, fill=GREY, anchor="ma")

    img.save("news.png", optimize=True)
    print("saved news.png", img.size)


if __name__ == "__main__":
    draw()
