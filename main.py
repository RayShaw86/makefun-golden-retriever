"""Deny Everything: golden retriever sofa cushion cartoon (Pillow)."""

import os

from PIL import Image, ImageDraw, ImageFont


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def main():
    W = H = 1024
    img = Image.new("RGB", (W, H), (253, 251, 240))
    d = ImageDraw.Draw(img)
    ink = (35, 32, 28)
    # floor
    d.rectangle([0, 760, W, H], fill=(232, 214, 180))
    # sofa (teal) with exploded cushion
    d.rounded_rectangle([110, 430, 914, 780], radius=36, fill=(31, 122, 120), outline=ink, width=6)
    d.rounded_rectangle([110, 300, 914, 520], radius=36, fill=(38, 138, 135), outline=ink, width=6)
    # torn cushion cavity
    d.polygon([(330, 470), (520, 430), (700, 470), (660, 580), (380, 580)], fill=(250, 248, 235), outline=ink)
    # fluff explosion
    fluff = [(300, 380), (360, 320), (430, 360), (480, 290), (550, 340), (620, 300), (680, 360), (720, 400), (640, 420), (380, 420)]
    for x, y in fluff:
        d.ellipse([x - 42, y - 30, x + 42, y + 30], fill=(255, 255, 252), outline=ink, width=3)
    # golden retriever sitting proudly in front of sofa
    gold = (222, 164, 82)
    dark = (170, 116, 48)
    # tail
    d.polygon([(640, 720), (790, 640), (820, 700), (680, 780)], fill=gold, outline=ink)
    # body
    d.ellipse([430, 560, 700, 830], fill=gold, outline=ink, width=6)
    # chest
    d.ellipse([490, 620, 640, 810], fill=(240, 196, 120), outline=ink, width=3)
    # front legs / paws
    d.rounded_rectangle([500, 760, 545, 850], radius=18, fill=gold, outline=ink, width=5)
    d.rounded_rectangle([585, 760, 630, 850], radius=18, fill=gold, outline=ink, width=5)
    # head
    d.ellipse([465, 360, 665, 580], fill=gold, outline=ink, width=6)
    # ears
    d.ellipse([440, 380, 510, 540], fill=dark, outline=ink, width=5)
    d.ellipse([620, 380, 690, 540], fill=dark, outline=ink, width=5)
    # muzzle
    d.ellipse([515, 480, 615, 575], fill=(243, 205, 140), outline=ink, width=4)
    # nose + smug mouth
    d.ellipse([545, 495, 585, 525], fill=ink)
    d.arc([535, 515, 595, 565], start=15, end=165, fill=ink, width=5)
    # innocent wide eyes looking sideways
    for cx in (515, 600):
        d.ellipse([cx - 20, 435, cx + 20, 475], fill=(255, 255, 255), outline=ink, width=4)
        d.ellipse([cx - 4, 447, cx + 14, 465], fill=ink)
    # eyebrows raised innocently
    d.line([(492, 420), (538, 408)], fill=ink, width=6)
    d.line([(582, 408), (628, 420)], fill=ink, width=6)
    # a tuft of fluff stuck to head
    d.ellipse([540, 330, 600, 380], fill=(255, 255, 252), outline=ink, width=3)
    # speech bubble
    d.rounded_rectangle([600, 120, 980, 250], radius=28, fill=(255, 255, 255), outline=ink, width=6)
    d.polygon([(640, 245), (610, 310), (690, 250)], fill=(255, 255, 255), outline=ink)
    d.text((635, 155), "I deny\neverything.", fill=ink, font=font(52))
    # caption
    d.text((70, 60), "The cushion exploded.\nHe was framed.", fill=ink, font=font(44))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), optimize=True)


if __name__ == "__main__":
    main()
