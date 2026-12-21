# -*- coding: utf-8 -*-
"""Vetoriza a ilustração do espelho do hero, etapa 2: traça as máscaras em curvas (vtracer) e monta o SVG.
As duas folhas, a estampa, os brilhos e o coração são redesenhados pelas medidas da imagem; o resto é traçado.
uso: python tools/vetor/montar.py pasta_de_trabalho assets/art/hero-mirror.svg"""
import sys, re, math
import numpy as np, cv2, vtracer
from scipy import ndimage as ndi

work, out = sys.argv[1], sys.argv[2]
d = np.load(work + "/masks.npz")
U, INKM, HEARTF, HEARTS = d["U"], d["ink"], d["heartF"], d["heartS"]
H, W = U.shape
S = 4
BG, PAPER, SHEET, INK, HEART, OVER, FOLD, GLASS, PINKHEAD, LILACHEAD, FRAME, SPARKLE = range(12)

C_INK, C_LINE, C_CREAM, C_LILAC, C_MAUVE = "#382331", "#4a3f5c", "#fef5ed", "#cbb5dd", "#a07fbc"
C_PAPER, C_PAPER2, C_FOLD = "#b1c0df", "#a1b0cf", "#e0e7f6"
C_GLASS, C_PINK, C_HEAD, C_OVER = "#f6e6e5", "#ffcdde", "#d8bbe5", "#c394de"


def trace(mask, speckle=10):
    """Máscara -> um atributo d, em unidades da imagem ampliada."""
    rgba = np.full((H, W, 4), 255, np.uint8); rgba[mask, :3] = 0
    cfg = vtracer.Config(clustering="binary", mode="spline", filter_speckle=speckle, corner_threshold=60,
                         length_threshold=5.0, splice_threshold=45, path_precision=0)
    svg = vtracer.convert_pixels(rgba.tobytes(), W, H, cfg)
    assert "transform=" not in svg
    ds = re.findall(r'<path d="([^"]+)"', svg)
    return "".join(ds)


def rounded(pts, r):
    """Polígono com os cantos arredondados."""
    n, d = len(pts), ""
    for i, p in enumerate(pts):
        a, b = pts[i - 1], pts[(i + 1) % n]
        va = (a[0] - p[0], a[1] - p[1]); vb = (b[0] - p[0], b[1] - p[1])
        la, lb = math.hypot(*va), math.hypot(*vb)
        p1 = (p[0] + va[0] / la * r, p[1] + va[1] / la * r); p2 = (p[0] + vb[0] / lb * r, p[1] + vb[1] / lb * r)
        d += f'{"M" if i == 0 else "L"}{p1[0]:.1f} {p1[1]:.1f}Q{p[0]:.1f} {p[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return d + "Z"


def star(cx, cy, rx, ry, k=.2):
    qx, qy = rx * k, ry * k
    return (f"M{cx:.1f} {cy - ry:.1f}Q{cx + qx:.1f} {cy - qy:.1f} {cx + rx:.1f} {cy:.1f}Q{cx + qx:.1f} {cy + qy:.1f} {cx:.1f} {cy + ry:.1f}"
            f"Q{cx - qx:.1f} {cy + qy:.1f} {cx - rx:.1f} {cy:.1f}Q{cx - qx:.1f} {cy - qy:.1f} {cx:.1f} {cy - ry:.1f}Z")


# ------------------------------------------------------------ folhas, desenhadas pelas medidas da imagem (unidades da imagem original)
sheet = rounded([(100.0, 56.7), (381.7, 93.3), (324.0, 536.6), (7.8, 495.5), (56.6, 120.0)], 6)
paper = ("M35.3 99V495.5Q35.3 499 38.8 499H355Q358.5 499 358.5 495.5V58.2Q358.5 51.2 351.5 51.2H82Q80.6 51.2 79.6 52.2L36.3 96Q35.3 97 35.3 99Z")
flap = "M36.4 97.9L80.8 52.6V93.9Q80.8 97.9 76.8 97.9Z"
P = 12.26                                               # período da estampa de losangos
pattern = (f'<pattern id="lz" width="{P}" height="{P}" patternUnits="userSpaceOnUse" patternTransform="translate(8.5 2)">'
           f'<rect width="{P}" height="{P}" fill="{C_PAPER}"/><path d="M{P / 2} 0L{P} {P / 2}L{P / 2} {P}L0 {P / 2}Z" fill="{C_PAPER2}"/></pattern>')

# brilhos de quatro pontas: centro e alcance medidos na imagem
stars = star(61.8, 172.9, 15.5, 15.5, .3) + star(287.4, 387.8, 21.5, 21.5, .3)
hstar = star(276.9, 457.9, 10, 10, .3)

# dentro do espelho: alisa as fronteiras entre vidro, cabeças e sobreposição (sem mexer no contorno da moldura)
inner = [GLASS, PINKHEAD, LILACHEAD, OVER]
R = np.isin(U, inner)
score = np.stack([cv2.GaussianBlur((U == k).astype(np.float32), (0, 0), 2.6) for k in inner])
U = U.copy(); U[R] = np.array(inner, U.dtype)[score.argmax(0)][R]

T = {k: trace(U == k) for k in (FRAME, GLASS, PINKHEAD, LILACHEAD, OVER)}
ink = trace(INKM, 12)
heart = trace(HEARTF)
print({k: len(v) for k, v in T.items()}, "traço", len(ink), "coração", len(heart))

mv = f'stroke="{C_MAUVE}" stroke-width="{1.8 * S}" stroke-linejoin="round"'
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="5 23 384 523">
<defs>{pattern}
<linearGradient id="gv" gradientUnits="userSpaceOnUse" x1="1000" y1="600" x2="540" y2="1200"><stop offset="0" stop-color="#f6efe6"/><stop offset=".5" stop-color="#f6e6e6"/><stop offset="1" stop-color="#f8d4e0"/></linearGradient>
<clipPath id="cg"><path d="{T[GLASS]}"/></clipPath>
<path id="hf" d="{heart}"/></defs>
<path d="{sheet}" transform="translate(3.8 5.5)" fill="{C_INK}"/>
<path d="{paper}" transform="translate(4.8 4.3)" fill="{C_INK}"/>
<path d="{sheet}" fill="{C_CREAM}" stroke="{C_LINE}" stroke-width="1.3"/>
<path d="{paper}" fill="url(#lz)" stroke="{C_LINE}" stroke-width="1.3" stroke-linejoin="round"/>
<path d="{flap}" transform="translate(1.8 1.8)" fill="#7f8db4" opacity=".45"/>
<path d="{flap}" fill="{C_FOLD}" stroke="{C_LINE}" stroke-width="1.3" stroke-linejoin="round"/>
<path d="{stars}" fill="{C_CREAM}"/>
<g transform="scale({1 / S})">
<g stroke-linejoin="round"><use href="#hf" transform="translate(15 15)" fill="{C_INK}" stroke="{C_INK}" stroke-width="{8.2 * S}"/>
<use href="#hf" fill="{C_CREAM}" stroke="{C_CREAM}" stroke-width="{8.2 * S}"/>
<use href="#hf" fill="{C_LILAC}" stroke="{C_INK}" stroke-width="{5 * S}" paint-order="stroke"/></g>
<path d="{T[FRAME]}" fill="{C_CREAM}"/>
<path d="{T[GLASS]}" fill="url(#gv)"/>
<g clip-path="url(#cg)" fill="#fff" opacity=".34"><path d="M1456 0H1544L0 1544V1456ZM2160 0H2232L0 2232V2160Z"/></g>
<path d="{T[PINKHEAD]}" fill="{C_PINK}" {mv}/>
<path d="{T[LILACHEAD]}" fill="{C_HEAD}" {mv}/>
<path d="{T[OVER]}" fill="{C_OVER}" {mv}/>
<path d="{ink}" fill="{C_INK}"/>
</g>
<path d="{hstar}" fill="{C_CREAM}"/>
</svg>
'''
open(out, "w", encoding="utf-8", newline="\n").write(svg)
print("svg:", len(svg), "bytes")
