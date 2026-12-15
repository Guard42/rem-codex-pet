"""Build both WebP sheets in build/ without changing the installed packages."""

from pathlib import Path

import numpy as np
from animate import finish, helper, init, rem
from PIL import Image
from poses import make


def walk(r, i):
    s = init()
    turn = [72, -72, 180, 0, 137, -137, 40, -40][
        [1, 2, 11, 12, 13, 14, 15, 16].index(r)
    ]
    side = np.sign(turn)
    rear = abs(turn) > 90
    front = turn in (180, 0)
    stride = [0.09, 1, -0.09, -1][i]
    rise = [0, 5, 0, 5][i]
    tuck = [1, 0, -1, 0][i]
    X = 83 if front else (96 + side * (24 if rear else (18 if abs(turn) > 60 else 14)))
    rem(
        s,
        X=X,
        Y=190,
        turn=turn,
        look=(0 if front else -side * 6),
        nod=10 + rise * 0.85,
        bend=12 + rise * 0.5,
        tilt=3 * tuck,
        legs=(47 * stride, -47 * stride),
        lift=(max(0, tuck) * 6, max(0, -tuck) * 6),
        reach=(-62 * stride, 62 * stride),
        arms=(-36, -36),
        elbow=(12, 12),
        drop=-rise,
        tail=2 * tuck,
        ear=2 + rise,
        cap=16 * stride,
    )
    helper(
        s,
        X=(152 if front else 96 - side * (65 - 2 * stride)),
        Y=195,
        turn=turn if front else turn - side * 10,
        tilt=-side * 6 + 5 * tuck,
        feet=2 * stride,
        hop=[9, 1, 13, 0][i],
        size=3.57,
    )
    return finish(s)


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
