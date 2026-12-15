"""Make the README triptych from the shipped V3 atlas using only Pillow."""

import itertools
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parents[1]
im = Image.open(root / "rem-little-helper/spritesheet.webp").convert("RGBA")


def crop(im, r, i):
    return im.crop((192 * i, 208 * r, 192 * (i + 1), 208 * (r + 1)))


def poster(t, labels, font):
    out = Image.new("RGB", (696, 254), "#e6ecfa")
    d = ImageDraw.Draw(out)
    for j, (r, label, durs) in enumerate(
        [
            (3, labels[0], [140, 140, 140, 280]),
            (7, labels[1], [180, 180, 180, 280]),
            (6, labels[2], [225, 225, 225, 335]),
        ]
    ):
        x = 12 + j * 228
        d.rounded_rectangle(
            (x, 10, x + 215, 243), 22, fill=["#f9f8ff", "#1c2542", "#f9f8ff"][j]
        )
        dt = t % sum(durs)
        i = 0
        while dt >= durs[i]:
            dt -= durs[i]
            i += 1
        pic = crop(im, r, i)
        out.paste(pic, (x + 12, 7), pic)
        d.text(
            (x + 108, 220),
            label,
            anchor="mm",
            fill="#d4e2ff" if j == 1 else "#3a4973",
            font=font,
        )
    return out


times = [
    0,
    140,
    180,
    230,
    280,
    360,
    420,
    450,
    540,
    680,
    700,
    820,
    840,
    980,
    1000,
    1060,
    1120,
    1180,
    1280,
    1360,
    1400,
    1510,
    1540,
    1640,
    1680,
    1740,
    1820,
    1840,
    1960,
    2000,
    2100,
]

if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("zh", "en"):
        raise SystemExit("Usage: python renderer/preview.py zh|en FONT_PATH")
    cn = sys.argv[1] == "zh"
    labels = (
        ["挥手打招呼", "小帮手接枕头", "一起打瞌睡"]
        if cn
        else ["Hello there", "Pillow toss", "Nap time"]
    )
    font = ImageFont.truetype(sys.argv[2], 15)
    frames = [poster(t, labels, font) for t in times[:-1]]
    output = Path("build")
    output.mkdir(exist_ok=True)
    name = "Rem-preview.gif" if cn else "Rem-preview-en.gif"
    frames[0].save(
        output / name,
        save_all=True,
        append_images=frames[1:],
        loop=0,
        duration=[b - a for a, b in itertools.pairwise(times)],
        disposal=1,
        optimize=True,
    )
