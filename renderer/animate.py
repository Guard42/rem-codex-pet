"""Pose Rem, Little Helper and the pillow, then downsample the scene."""

import cv2
import numpy as np
from PIL import Image
from render import Scene, mesh, pitch, roll, rot, yaw

S = 4
K = 2.18


def blend(a, b, x):
    q = np.clip((x - a) / (b - a), 0, 1)
    return q * q * (3 - 2 * q)


def init():
    return Scene(192 * S, 208 * S)


def rem(
    s,
    X=85,
    Y=192,
    turn=0,
    look=0,
    nod=0,
    tilt=0,
    sway=0,
    blink=1,
    smile=0,
    ear=0,
    cap=0,
    arms=(-47, -47),
    reach=(0, 0),
    legs=(0, 0),
    lift=(0, 0),
    tail=0,
    bend=0,
    bob=0,
    lean=0,
    drop=0,
    elbow=(0, 0),
):
    for name in ("body", "full", "rem", "eyes"):
        orig, _, _, ix = mesh(name)
        p = orig.copy()
        x, y, z = orig.T
        if name in ("full", "body"):
            head = ix == 1 if name == "full" else np.zeros(len(ix), bool)
            if name == "body":
                t = (x < -10) & (z < 23) & (abs(y) < 5)
                a = np.maximum(0, -x[t] - 10) / 68
                side = -np.cos(np.deg2rad(turn))
                r = abs(np.sin(np.deg2rad(turn)))
                p[t, 0] = -10 - (18 + 3 * r) * a
                p[t, 1] += side * ((20 + tail) * a + 5 * np.sin(a * 3.4))
                p[t, 2] += (-9 + 11 * r) * np.sin(a * 3.5) + (
                    4 + tail * 1.6 + 14 * r
                ) * a * a
                for h, sg in enumerate([-1, 1]):
                    m = (sg * y > 0) & (z < 18) & ~t
                    w = blend(17, 9, z[m])
                    q = p[m]
                    rot(q, pitch, legs[h], (-2, 0, 13), w)
                    q[:, 2] += lift[h] * w
                    p[m] = q
            for h, sg in enumerate([-1, 1]):
                m = (
                    (sg * y > 5) & (z > 19) & (z < 39) & (ix == 0)
                    if name == "full"
                    else (ix == (1 if sg == 1 else 2))
                )
                q = p[m]
                w = (
                    blend(6, 12, sg * y[m]) * blend(20, 26, z[m])
                    if name == "full"
                    else np.ones(len(q))
                )
                rot(
                    q,
                    roll,
                    sg * elbow[h],
                    (0, sg * 16, 27.8),
                    blend(13, 19, sg * y[m]) * w,
                )
                rot(q, roll, sg * arms[h], (0, sg * 7.4, 31.3), w)
                rot(q, pitch, reach[h], (0, sg * 7.4, 31.3), w)
                p[m] = q
            if name == "full":
                coat = (ix == 0) & (x > 0) & (z < 33) & (abs(y) < 12)
                w = (
                    blend(32, 15, z[coat])
                    * blend(0, 3, x[coat])
                    * blend(12, 8, abs(y[coat]))
                )
                p[coat, 1] *= 1 - 0.30 * w
                p[coat, 0] += 3.1 * w
                p[coat, 2] -= 1.75 * w
            p[~head, 2] *= 0.90
            p[~head, 2] += bob * blend(2, 22, z[~head])
            if name == "full":
                w = blend(4, 9, y) * head * blend(48, 52, z)
                rot(p, roll, cap, (3, 5, 60), w)
        else:
            head = np.ones(len(p), bool)
            if name == "eyes":
                p[:, 2] = (
                    45.1
                    + (z - 45.1) * blink
                    + smile * ((abs(y) - 4.6) ** 2 * 0.22 - 0.63)
                )
                p[:, 0] += (1 - blink) * 0.95
            else:
                w = blend(47, 59, z) * blend(5.5, 10, abs(y))
                rot(p, roll, -np.sign(y) * ear, (0, 0, 43), w)
        if head.any():
            q = p[head]
            q = (q - [0, 0, 45]) * [1.48, 1.57, 1.44]
            rot(q, yaw, look)
            rot(q, pitch, nod)
            rot(q, roll, tilt)
            q += [0, sway, 45.7 + bob]
            p[head] = q
        rot(p, pitch, -bend, (0, 0, 13), blend(9, 23, z))
        rot(p, roll, lean, (0, 0, 9), blend(4, 20, z))
        rot(p, yaw, turn)
        rot(p, pitch, -4, (0, 0, 34))
        s.obj(name, p, K * S, X * S, (Y + drop) * S)


def helper(
    s,
    X=151,
    Y=192,
    size=3.82,
    turn=-12,
    nod=0,
    tilt=0,
    blink=1,
    feet=0,
    hop=0,
    depth=36,
):
    for n in ("helper", "heyes"):
        q, _, _, ix = mesh(n)
        p = q.copy()
        if n == "heyes":
            p[:, 2] = 7.2 + (p[:, 2] - 7.2) * blink
            p[:, 0] += 0.22 * (1 - blink)
        else:
            p[:, 1] *= 1 + blend(3.5, 1, p[:, 2]) * 0.34
            p[ix == 2, 0] += feet
            p[ix == 3, 0] -= feet
            p[ix == 2, 2] += max(0, feet) * 0.7
            p[ix == 3, 2] += max(0, -feet) * 0.7
        rot(p, pitch, nod, (0, 0, 7), blend(1, 5, p[:, 2]))
        rot(p, yaw, turn)
        rot(p, roll, tilt, (0, 0, 7), blend(0, 5, p[:, 2]))
        s.obj(n, p, size * S, X * S, (Y - hop) * S, depth * S)


def pillow(s, X=83, Y=151, scale=1.55, turn=0, nod=0, tilt=0, depth=48):
    p = mesh("pillow")[0].copy()
    rot(p, pitch, 90 + nod)
    rot(p, yaw, turn)
    rot(p, roll, tilt)
    s.obj("pillow", p, scale * S, X * S, Y * S, depth * S)


def finish(s, scale=1):
    im = s.img
    mask = im[:, :, 3]
    fg = mask > 0
    eye = (im[:, :, 1] == 255) & (im[:, :, 2] >= 250) & (im[:, :, 0] >= 126)
    rgb = im[:, :, :3].astype(np.float32)
    bloom = cv2.GaussianBlur(eye.astype("float32"), (0, 0), S * 2.2)
    rgb += bloom[:, :, None] * np.float32([24, 77, 98])
    rim = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    rgb[~fg] = [38, 49, 80]
    inner = cv2.erode(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    edge = (mask - inner).astype(np.float32) / 255.0
    rgb += edge[:, :, None] * np.float32([46, 70, 96])
    soft = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11)))
    rgb[(soft > 0) & (rim == 0)] = [156, 193, 246]
    rim = np.maximum(rim, np.uint8(soft * 0.32))
    col = np.dstack((rgb.clip(0, 255).astype("uint8"), rim))
    image = Image.fromarray(col).resize(
        (192 * scale, 208 * scale), Image.Resampling.LANCZOS
    )
    # Sharpen interior details only. Keep the alpha edge soft at desktop size.
    rgba = np.array(image)
    color = rgba[:, :, :3]
    smooth = cv2.GaussianBlur(color, (0, 0), 0.76 * scale)
    interior = cv2.erode(rgba[:, :, 3], np.ones((3, 3), np.uint8)) == 255
    color[interior] = cv2.addWeighted(color, 1.38, smooth, -0.38, 0)[interior]
    return Image.fromarray(rgba)
