"""Build both WebP sheets in build/ without changing the installed packages."""

from math import cos, pi, sin
from pathlib import Path

import numpy as np
from animate import finish, helper, init, rem
from PIL import Image
from poses import make

# Clockwise from screen up. V3 keeps only four phases of each cardinal/diagonal run.
HEADINGS = {11: 0, 13: 4, 1: 8, 15: 12, 12: 16, 16: 20, 2: 24, 14: 28}


def gait(heading, phase, effort=1, scale=1):
    s = init()
    theta = (16 - heading) * pi / 16
    turn = 180 - heading * 11.25
    side = sin(theta)
    t = phase * 2 * pi
    stride = sin(t + 0.18) * effort
    tuck = cos(t) * effort
    rise = 5.5 * sin(t) ** 2 * effort
    swing = sin(t - 0.44) * effort
    # Keep both centers continuous, including while crossing the 0/360 seam.
    rem(
        s,
        X=84 - effort * 3 * side,
        Y=192 - 2 * effort,
        turn=turn,
        look=-9 * side * effort,
        nod=9 * effort + rise * 0.72,
        bend=10 * effort + rise * 0.42,
        tilt=2.4 * tuck,
        legs=(42 * stride, -42 * stride),
        lift=(max(0, tuck) * 6, max(0, -tuck) * 6),
        reach=(-52 * stride, 52 * stride),
        arms=(-47 + 10 * effort,) * 2,
        elbow=(14 * effort,) * 2,
        drop=-rise,
        tail=3 * swing,
        ear=effort * (4 - 4 * cos(2 * t - 0.7)),
        cap=14 * swing,
    )
    helper(
        s,
        X=151 + effort * (1 - 2 * side) + 1.3 * swing,
        Y=192 + 2 * effort,
        turn=turn - 12 * side,
        nod=4 * swing,
        tilt=-side * 5 * effort + 4 * tuck,
        feet=2 * stride,
        hop=(10 + 2 * cos(t)) * cos(t - 0.26) ** 2 * effort,
        size=3.65,
    )
    return finish(s, scale)


def walk(r, i):
    return gait(HEADINGS[r], i / 4)


def crop(im, r, i):
    return im.crop((i * 192, r * 208, (i + 1) * 192, (r + 1) * 208))


def build(a):
    sheet = Image.new("RGBA", (1536, 3536))
    order = [
        [0, 1, 3, 5],
        [],
        [],
        [0, 1, 2, 3],
        [0, 1, 2, 4],
        [0, 2, 4, 6],
        [0, 2, 3, 5],
        [0, 1, 3, 5],
        [0, 1, 3, 4],
    ]
    for r in range(17):
        for i in range(8 if r in (9, 10) else 4):
            if r in (1, 2) or r >= 11:
                im = walk(r, i)
            elif r in (9, 10):
                im = crop(a, r, i)
            elif r == 0 and i == 1:
                s = init()
                rem(
                    s,
                    blink=0.33,
                    smile=1.1,
                    bob=-1.2,
                    ear=7,
                    cap=8,
                    tilt=-4,
                    nod=-5,
                    look=7,
                    tail=2,
                )
                helper(s, nod=12, turn=-30, tilt=-10)
                im = finish(s)
            else:
                im = crop(a, r, order[r][i])
            sheet.paste(im, (i * 192, r * 208))
            b = im.getchannel("A").getbbox()
            if min(b[0], b[1], 192 - b[2], 208 - b[3]) < 1:
                raise ValueError(f"Frame touches the edge at row {r}, column {i}: {b}")
    sheet.paste(crop(a, 0, 6), (1152, 0))
    return sheet


def save(sheet, path):
    pixels = np.array(sheet)
    pixels[pixels[:, :, 3] == 0] = 0
    Image.fromarray(pixels).save(path, lossless=True, method=6, exact=True)


if __name__ == "__main__":
    output = Path("build")
    output.mkdir(exist_ok=True)
    v2 = make()
    save(v2, output / "v2.webp")
    save(build(v2), output / "v3.webp")
