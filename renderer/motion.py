"""Render independent HD frames for Motion.html from the same rig as V3."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
from PIL import Image
from v3 import gait


def pose(h, i):
    if i < 24:
        return gait(h, i / 24, 1, 2)
    # Ease in and out of phase zero. The legs keep moving forward during braking.
    t = (i - 24) / 8 if i < 32 else (39 - i) / 8
    weight = t * t * (3 - 2 * t)
    phase = (t * t - 1) / 6
    return gait(h, phase if i < 32 else -phase, weight, 2)


def render(h):
    cv2.setNumThreads(1)
    sheet = Image.new("RGBA", (8 * 384, 5 * 416))
    edge = 384
    for i in range(40):
        frame = pose(h, i)
        x, y, r, b = frame.getbbox()
        margin = min(x, y, 384 - r, 416 - b)
        if margin < 2:
            print("edge", h, i, x, y, r, b, flush=True)
        edge = min(edge, margin)
        sheet.paste(frame, (i % 8 * 384, i // 8 * 416))
    out = Path("build/motion") / f"{h:02}.webp"
    sheet.save(out, quality=94, method=4)
    print(h, edge, out.stat().st_size, flush=True)


def showcase():
    """Start, orbit once, then stop. Use the same time step as the player."""
    frames = []
    for h in range(32):
        with Image.open(Path("build/motion") / f"{(h + 16) % 32:02}.webp") as sheet:
            indices = [(3 * h + j) % 24 for j in range(3)]
            if h == 0:
                indices = list(range(24, 32)) + indices
            for i in indices:
                x, y = i % 8 * 384, i // 8 * 416
                frames.append(sheet.crop((x, y, x + 384, y + 416)))
    with Image.open("build/motion/16.webp") as sheet:
        for i in (0, *range(32, 40)):
            x, y = i % 8 * 384, i // 8 * 416
            frames.append(sheet.crop((x, y, x + 384, y + 416)))
    frames[0].save(
        "build/turn.webp",
        save_all=True,
        append_images=frames[1:],
        duration=[25] * (len(frames) - 1) + [600],
        quality=90,
        loop=0,
    )


if __name__ == "__main__":
    Path("build/motion").mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=6) as pool:
        list(pool.map(render, range(32)))
    showcase()
