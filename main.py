#!/usr/bin/env python3
"""Draw the Cutest Puppy — a deterministic pure-stdlib PNG painter.

A golden puppy with oversized glossy eyes, floppy ears and a pink bow,
rasterised by hand (ellipses, rotated ellipses, polygons, thick arcs)
and written out with a hand-rolled PNG encoder (zlib + struct).
No Pillow, no numpy, no randomness: every run is byte-identical.

Output: /output/entry.png (1024x1024, well under 1 MiB).
"""
import math
import os
import struct
import zlib

W = H = 1024

# palette
CREAM = (252, 243, 224)
CREAM_DEEP = (247, 228, 196)
FLOOR = (243, 214, 170)
FUR = (224, 166, 92)
FUR_LIGHT = (247, 227, 188)
FUR_SHADE = (203, 141, 70)
EAR = (156, 107, 48)
EAR_INNER = (232, 168, 128)
DARK = (58, 36, 21)
NOSE = (91, 58, 41)
WHITE = (255, 255, 255)
TONGUE = (242, 139, 168)
BOW = (255, 111, 165)
BOW_DARK = (224, 76, 130)
BLUSH = (248, 168, 160)


def new_canvas(color):
    return bytearray(color * (W * H))


def put(px, x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(color)


def blend(px, x, y, color, alpha):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        for k in range(3):
            px[i + k] = int(px[i + k] * (1 - alpha) + color[k] * alpha)


def ellipse(px, cx, cy, rx, ry, color):
    x0, x1 = max(0, int(cx - rx)), min(W - 1, int(cx + rx))
    y0, y1 = max(0, int(cy - ry)), min(H - 1, int(cy + ry))
    for y in range(y0, y1 + 1):
        dy = (y - cy) / ry
        for x in range(x0, x1 + 1):
            dx = (x - cx) / rx
            if dx * dx + dy * dy <= 1.0:
                put(px, x, y, color)


def blend_ellipse(px, cx, cy, rx, ry, color, alpha):
    x0, x1 = max(0, int(cx - rx)), min(W - 1, int(cx + rx))
    y0, y1 = max(0, int(cy - ry)), min(H - 1, int(cy + ry))
    for y in range(y0, y1 + 1):
        dy = (y - cy) / ry
        for x in range(x0, x1 + 1):
            dx = (x - cx) / rx
            if dx * dx + dy * dy <= 1.0:
                blend(px, x, y, color, alpha)


def rot_ellipse(px, cx, cy, rx, ry, degrees, color):
    a = math.radians(degrees)
    ca, sa = math.cos(a), math.sin(a)
    ext = max(rx, ry)
    x0, x1 = max(0, int(cx - ext)), min(W - 1, int(cx + ext))
    y0, y1 = max(0, int(cy - ext)), min(H - 1, int(cy + ext))
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            dx, dy = x - cx, y - cy
            u = dx * ca + dy * sa
            v = -dx * sa + dy * ca
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                put(px, x, y, color)


def polygon(px, pts, color):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    x0, x1 = max(0, min(xs)), min(W - 1, max(xs))
    y0, y1 = max(0, min(ys)), min(H - 1, max(ys))
    n = len(pts)
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            inside = False
            j = n - 1
            for i in range(n):
                xi, yi = pts[i]
                xj, yj = pts[j]
                if (yi > y) != (yj > y):
                    xint = (xj - xi) * (y - yi) / (yj - yi) + xi
                    if x < xint:
                        inside = not inside
                j = i
            if inside:
                put(px, x, y, color)


def thick_arc(px, cx, cy, r, a0, a1, width, color):
    steps = 220
    for s in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * s / steps)
        x = cx + r * math.cos(a)
        y = cy + r * math.sin(a)
        ellipse(px, x, y, width, width, color)


def background(px):
    for y in range(H):
        for x in range(W):
            put(px, x, y, CREAM)
    blend_ellipse(px, 512, 430, 470, 430, CREAM_DEEP, 0.55)
    ellipse(px, 512, 1080, 760, 190, FLOOR)
    # soft ground shadow under the puppy
    blend_ellipse(px, 512, 905, 330, 62, FUR_SHADE, 0.35)


def body(px):
    # tail, wagging up on the right
    thick_arc(px, 700, 800, 150, -95, 15, 30, FUR)
    ellipse(px, 838, 720, 34, 34, FUR_LIGHT)
    # body and chest
    ellipse(px, 512, 815, 265, 195, FUR)
    ellipse(px, 512, 845, 165, 140, FUR_LIGHT)


def head(px):
    # floppy ears first, head over their tops
    rot_ellipse(px, 292, 385, 88, 205, 22, EAR)
    rot_ellipse(px, 732, 385, 88, 205, -22, EAR)
    rot_ellipse(px, 300, 400, 48, 140, 22, EAR_INNER)
    rot_ellipse(px, 724, 400, 48, 140, -22, EAR_INNER)
    # head
    ellipse(px, 512, 440, 238, 225, FUR)
    ellipse(px, 512, 300, 150, 90, FUR)
    # little fur tufts on top
    polygon(px, [(452, 235), (478, 168), (502, 232)], FUR)
    polygon(px, [(505, 228), (540, 158), (560, 230)], FUR)
    polygon(px, [(552, 232), (592, 172), (600, 240)], FUR)


def draw_details(px):
    # muzzle
    ellipse(px, 512, 545, 138, 100, FUR_LIGHT)
    # nose with a glossy highlight
    ellipse(px, 512, 492, 46, 32, NOSE)
    ellipse(px, 496, 480, 15, 9, (150, 116, 92))
    # mouth: two small arcs meeting under the nose
    thick_arc(px, 478, 520, 36, 20, 130, 5, DARK)
    thick_arc(px, 546, 520, 36, 50, 160, 5, DARK)
    # happy tongue poking out
    ellipse(px, 512, 580, 36, 46, TONGUE)
    ellipse(px, 512, 560, 30, 20, TONGUE)
    for y in range(556, 612):
        put(px, 511, y, BOW_DARK)
        put(px, 512, y, BOW_DARK)
    # oversized glossy eyes
    for cx in (408, 616):
        ellipse(px, cx, 405, 50, 56, DARK)
        ellipse(px, cx - 16, 384, 16, 20, WHITE)
        ellipse(px, cx + 14, 428, 8, 10, WHITE)
        ellipse(px, cx, 462, 30, 7, FUR)
    # blush cheeks
    blend_ellipse(px, 322, 512, 40, 22, BLUSH, 0.65)
    blend_ellipse(px, 702, 512, 40, 22, BLUSH, 0.65)
    # pink bow on the top-right of the head
    polygon(px, [(668, 232), (600, 178), (606, 268)], BOW_DARK)
    polygon(px, [(668, 232), (600, 186), (612, 262)], BOW)
    polygon(px, [(676, 232), (744, 178), (738, 268)], BOW_DARK)
    polygon(px, [(676, 232), (744, 186), (732, 262)], BOW)
    ellipse(px, 672, 232, 26, 24, BOW)
    ellipse(px, 672, 232, 13, 12, BOW_DARK)
    # front paws with toe lines
    for cx in (398, 626):
        ellipse(px, cx, 918, 74, 42, FUR_LIGHT)
        for dx in (-26, 0, 26):
            thick_arc(px, cx + dx, 900, 16, 200, 320, 3, FUR_SHADE)


def build():
    px = new_canvas(CREAM)
    background(px)
    body(px)
    head(px)
    draw_details(px)
    return px


def save_png(px, path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw += px[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    size = save_png(build(), path)
    print(f"wrote {path} {size} bytes")


if __name__ == "__main__":
    main()
