"""Orthographic CPU rasterizer. Read private inputs only from REM_INPUTS."""

import os
from functools import lru_cache
from pathlib import Path

import numpy as np
from numba import njit
from PIL import Image


def inputs():
    if not os.environ.get("REM_INPUTS"):
        raise SystemExit(
            "Set REM_INPUTS to a directory of prepared meshes and textures. See renderer/README.md."
        )
    return Path(os.environ["REM_INPUTS"])


@lru_cache(None)
def tex(k):
    if k == 4:
        return np.array([[[232, 255, 255]]], np.uint8)
    if k == 6:
        return np.array([[[128, 255, 251]]], np.uint8)
    return np.asarray(
        Image.open(
            inputs()
            / (
                ["3fa70cfb", "cab783ee", "795e520b", "885e204", "", "35da16bb"][k]
                + ".png"
            )
        )
    )


@lru_cache(None)
def mesh(name):
    d = np.load(inputs() / (name + ".npz"))
    return (
        d["p"].astype(float),
        d["f"],
        d["attrib"][:, 12:16].view("<i2").astype(float) / 32767,
        np.load(inputs() / (name + "_ix.npy")),
    )


@njit(cache=True)
def draw(p, f, uv, t, m, buf, img, norm):
    for a, b, c in f:
        ax, ay, az = p[a]
        bx, by, bz = p[b]
        cx, cy, cz = p[c]
        dx = bx - ax
        dy = by - ay
        ex = cx - ax
        ey = cy - ay
        det = dx * ey - dy * ex
        if abs(det) < 1e-7:
            continue
        for y in range(
            max(0, int(min(ay, by, cy))), min(img.shape[0], int(max(ay, by, cy)) + 1)
        ):
            for x in range(
                max(0, int(min(ax, bx, cx))),
                min(img.shape[1], int(max(ax, bx, cx)) + 1),
            ):
                j = ((x - ax) * ey - (y - ay) * ex) / det
                k = ((y - ay) * dx - (x - ax) * dy) / det
                i = 1 - j - k
                if i < 0 or j < 0 or k < 0:
                    continue
                z = i * az + j * bz + k * cz
                if z <= buf[y, x]:
                    continue
                buf[y, x] = z
                u = (
                    int((i * uv[a, 0] + j * uv[b, 0] + k * uv[c, 0]) * t.shape[1])
                    % t.shape[1]
                )
                v = (
                    int((i * uv[a, 1] + j * uv[b, 1] + k * uv[c, 1]) * t.shape[0])
                    % t.shape[0]
                )
                nx = i * norm[a, 0] + j * norm[b, 0] + k * norm[c, 0]
                ny = i * norm[a, 1] + j * norm[b, 1] + k * norm[c, 1]
                nz = i * norm[a, 2] + j * norm[b, 2] + k * norm[c, 2]
                if nz < 0:
                    nx = -nx
                    ny = -ny
                    nz = -nz
                light = max(0.0, -0.43 * nx - 0.79 * ny + 0.44 * nz)
                rim = (1 - min(1.0, nz)) ** 2 * max(0.0, -ny * 0.66 + abs(nx) * 0.8)
                for l in range(3):
                    col = (
                        t[v, u, l] * (0.77 + 0.72 * light)
                        + rim * (99, 164, 221)[l]
                        + (2, 4, 10)[l]
                    )
                    if m in (4, 6):
                        col = t[v, u, l]
                    img[y, x, l] = min(255, col)
                img[y, x, 3] = 255


@njit(cache=True)
def normals(p, f):
    norm = np.zeros_like(p)
    for a, b, c in f:
        x, y, z = p[b] - p[a]
        u, v, w = p[c] - p[a]
        for j in (a, b, c):
            norm[j, 0] += y * w - z * v
            norm[j, 1] += z * u - x * w
            norm[j, 2] += x * v - y * u
    for i in range(len(norm)):
        norm[i] /= max(1e-10, np.sqrt((norm[i] ** 2).sum()))
    return norm


def rot(p, ax, deg, center=(0, 0, 0), w=None):
    if np.isscalar(deg) and deg == 0:
        return p
    i, j = ax
    theta = np.deg2rad(deg)
    a = np.cos(theta)
    b = np.sin(theta)
    x = p[:, i] - center[i]
    y = p[:, j] - center[j]
    if w is not None:
        a = 1 + (a - 1) * w
        b = b * w
    p[:, i] = a * x - b * y + center[i]
    p[:, j] = a * y + b * x + center[j]
    return p


yaw = (0, 1)
pitch = (0, 2)
roll = (1, 2)


class Scene:
    def __init__(self, w=576, h=624):
        self.img = np.zeros((h, w, 4), np.uint8)
        self.buf = np.full((h, w), -1e5)

    def obj(self, name, p, scale, x, y, z=0):
        _, f, uv, _ = mesh(name)
        p = p[:, [1, 2, 0]].copy() * [scale, -scale, scale] + [x, y, z]
        if name == "rem":
            # Only the final material group contributes to the face.
            f = f[49872:]
            k = 3
        else:
            if name == "helper":
                f = f[:2928]
            k = {"full": 0, "body": 2, "eyes": 4, "helper": 5, "heyes": 6, "pillow": 1}[
                name
            ]
        draw(p, f, uv, tex(k), k, self.buf, self.img, normals(p, f))
