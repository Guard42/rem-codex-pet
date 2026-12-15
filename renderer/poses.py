"""Choreograph the two characters and assemble the V2 rows."""

from math import cos, pi, sin

from animate import finish, helper, init, pillow, rem
from PIL import Image

N = [6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8]


def frame(r, i):
    s = init()
    t = i * 2 * pi / N[r]
    a = sin(t)
    b = cos(t)

    def v(*values):
        return values[i]

    if r == 0:
        rem(
            s,
            look=6 + 3 * a,
            tilt=2 * b,
            bob=1.1 * a,
            blink=v(1, 0.8, 0.09, 0.74, 1, 1),
            ear=v(0, 3, 7, 2, -3, -2),
            cap=10 * b,
            tail=2 * a,
            arms=(-45 + 3 * a, -45 - 3 * a),
        )
        helper(
            s,
            X=151 + 2 * a,
            turn=-15 - 13 * b,
            nod=8 + 7 * b,
            blink=v(1, 1, 1, 1, 0.12, 1),
            tilt=7 * a,
            hop=max(0, -6 * b),
        )
    elif r in (1, 2):
        side = 1 if r == 1 else -1
        # Keep the asymmetric cap, watch, key light and patch on the same anatomical side.
        stride = sin(t + 0.38)
        flight = sin(t * 2 - 0.5)
        rem(
            s,
            X=96 + side * 16,
            Y=191,
            turn=side * 65,
            look=-side * 14,
            nod=12 + 3 * flight,
            bend=14 + 3 * a,
            tilt=3 * a,
            legs=(43 * stride, -43 * stride),
            lift=(max(0, -a) * 4, max(0, a) * 4),
            reach=(-56 * stride, 56 * stride),
            arms=(-39, -39),
            elbow=(15, 15),
            drop=-3 - 4 * flight,
            tail=3 * b,
            ear=4 + 5 * flight,
            cap=16 * a,
        )
        helper(
            s,
            X=96 - side * (62 - 4 * b),
            Y=192,
            turn=side * 47,
            tilt=-side * (8 + 6 * b),
            feet=2.2 * a,
            hop=3 + 14 * max(0, sin(t * 2 - 1.4)),
            size=3.45,
        )
    elif r == 3:
        rem(
            s,
            X=86,
            tilt=v(-3, -9, -5, -7),
            look=-6,
            arms=(v(27, 34, 31, 33), -43),
            elbow=(v(34, 79, 33, 70), 0),
            bob=v(0, 2, 1, 1),
            ear=4 * b,
            cap=14 * a,
            tail=2 * a,
            blink=v(1, 0.18, 1, 1),
            smile=-1,
        )
        helper(s, turn=-9, tilt=12 * b, hop=v(0, 6, 21, 0), feet=a * 1.6)
    elif r == 4:
        up = v(0, 14, 26, 16, 0)
        rem(
            s,
            Y=192 - up,
            bob=v(-4, 0, 0, 0, -2),
            arms=(v(-50, 14, 46, 7, -48),) * 2,
            legs=(v(0, 19, 31, 16, 0), v(0, -17, -31, -18, 0)),
            ear=v(10, 9, 10, 1, 8),
            cap=v(22, 18, 0, -26, -12),
            tail=v(1, -1, -4, 0, 3),
            nod=v(-9, 6, 10, 4, -5),
            blink=v(0.46, 1, 1, 1, 0.75),
        )
        helper(s, tilt=v(0, -6, 6, 12, -4), hop=v(0, 2, 18, 29, 0), feet=2 * a, nod=10)
    elif r == 5:
        k = v(0, 0.25, 0.78, 1, 1, 0.8, 0.46, 0.1)
        rem(
            s,
            nod=-k * 23,
            tilt=-k * 14,
            blink=v(1, 1, 0.55, 0.18, 0.14, 0.3, 0.75, 1),
            smile=1.6 * k,
            look=v(0, 0, 0, 0, 3, 14, 19, 9),
            bob=-5 * k,
            ear=22 * k,
            cap=30 * k,
            arms=(-45 - 5 * k,) * 2,
            tail=-4 * k,
        )
        helper(
            s,
            X=v(152, 151, 146, 143, 138, 136, 141, 150),
            turn=-35,
            nod=12,
            hop=v(0, 0, 3, 14, 31, 11, 0, 3),
            tilt=10 * b,
            feet=1.4 * a,
        )
    elif r == 6:
        rem(
            s,
            X=85,
            blink=0.075,
            smile=1.25,
            tilt=-11 + 2 * b,
            nod=-13 + a * 3,
            look=9,
            bob=-2 + 1.2 * a,
            ear=10 + 3 * a,
            cap=7 * b,
            arms=(-50, -50),
            reach=(59, 59),
            tail=1.4 * b,
        )
        pillow(s, X=88, Y=150 - 2 * a, scale=1.87, tilt=-9 + 2 * b, depth=26)
        helper(
            s,
            X=145,
            turn=-23,
            nod=-6,
            tilt=10,
            blink=v(1, 0.7, 0.18, 0.09, 0.12, 0.5),
            hop=1 + b,
        )
    elif r == 7:
        # A short toss, then a head-bump back to Rem.
        m = v(0, 0.5, 1, 0.86, 0.6, 0.22)
        rem(
            s,
            X=78,
            look=10 + m * 34,
            nod=v(-20, -6, 0, -9, -16, -13),
            tilt=-4 * m,
            ear=5 * a,
            bob=1.7 * a,
            tail=2 * b,
            arms=(-43, v(-29, 4, 15, 0, -16, -28)),
            reach=(0, v(55, 35, 12, 12, 28, 45)),
        )
        helper(
            s,
            X=150,
            turn=-29,
            nod=v(10, 16, 20, 24, 19, 14),
            hop=v(0, 1, 3, 12, 7, 0),
            feet=a,
        )
        pillow(
            s,
            X=v(102, 119, 143, 151, 142, 120),
            Y=v(141, 109, 92, 115, 90, 107),
            scale=1.04,
            tilt=v(0, -32, -66, -90, -61, -30),
        )
    elif r == 8:
        rem(
            s,
            X=81,
            look=v(7, 17, 33, 38, 21, 10),
            nod=v(-17, -24, -25, -20, -19, -17),
            tilt=v(0, -6, -14, -12, 3, 5),
            bob=1.2 * a,
            ear=5 * b,
            cap=8 * a,
            arms=(-43, -34),
            reach=(0, 40),
            tail=2 * b,
        )
        helper(
            s,
            X=150,
            turn=-36,
            nod=v(9, 1, -8, -10, -4, 9),
            tilt=-12 * a,
            hop=4 * max(0, a),
            feet=1.2 * a,
        )
        pillow(s, X=107, Y=160 + 2 * b, scale=1.32, tilt=10 * a, nod=-24)
    else:
        u = (i + 8 * (r - 9)) * pi / 8
        dx = sin(u)
        dy = cos(u)
        rem(
            s,
            look=46 * dx,
            nod=30 * dy,
            tilt=-6 * dx,
            sway=2 * dx,
            ear=-3 * dy,
            cap=8 * dx,
            tail=1.25 * dx,
        )
        helper(s, X=151, turn=36 * dx, nod=21 * dy, tilt=-4 * dx)
    return finish(s)


def make():
    sheet = Image.new("RGBA", (1536, 2288))
    for r, n in enumerate(N):
        for i in range(n):
            sheet.paste(frame(r, i), (192 * i, 208 * r))
    neutral = init()
    rem(neutral)
    helper(neutral, turn=0)
    sheet.paste(finish(neutral), (1152, 0))
    return sheet
