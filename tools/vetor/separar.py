# -*- coding: utf-8 -*-
"""Vetoriza a ilustração do espelho do hero, etapa 1: separa a imagem original (PNG, que fica fora do repositório)
em regiões limpas e grava as máscaras em pasta_de_trabalho/masks.npz. Precisa de numpy, scipy e opencv.
uso: python tools/vetor/separar.py ref.png pasta_de_trabalho"""
import sys
import numpy as np, cv2
from scipy import ndimage as ndi

src, work = sys.argv[1], sys.argv[2]
S = 4                                                   # ampliação antes de separar as cores
im = cv2.cvtColor(cv2.imread(src, cv2.IMREAD_UNCHANGED)[:, :, :3], cv2.COLOR_BGR2RGB)
H1, W1 = im.shape[:2]
up = cv2.resize(im, (W1 * S, H1 * S), interpolation=cv2.INTER_CUBIC).astype(np.float32)
H, W = up.shape[:2]
hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], np.float32)
yy, xx = np.mgrid[0:H, 0:W]
box = lambda x0, y0, x1, y1: (xx >= x0 * S) & (xx < x1 * S) & (yy >= y0 * S) & (yy < y1 * S)
poly = lambda pts: cv2.fillPoly(np.zeros((H, W), np.uint8), [np.round(np.array(pts, np.float32) * S).astype(np.int32)], 1).astype(bool)
dil = lambda m, px: cv2.dilate(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * px * S) + 1,) * 2)).astype(bool)


def spread(lab):
    """Cada pixel sem rótulo (-1) recebe o do pixel rotulado mais próximo."""
    idx = ndi.distance_transform_edt(lab < 0, return_distances=False, return_indices=True)
    return lab[idx[0], idx[1]]


def near(refs, T):
    return np.minimum.reduce([np.linalg.norm(up - hx(r), axis=2) for r in refs]) <= T


BG, PAPER, SHEET, INK, HEART, OVER, FOLD, GLASS, PINKHEAD, LILACHEAD, FRAME, SPARKLE = range(12)
NAMES = "BG PAPER SHEET INK HEART OVER FOLD GLASS PINKHEAD LILACHEAD FRAME SPARKLE".split()
HEARTBOX = box(252, 424, 354, 522)
PAPERPOLY = poly([(36, 97), (81, 52), (358, 52), (358, 499), (36, 499)])
MIRRORPOLY = poly([(215, 80), (262, 84), (300, 118), (330, 180), (334, 270), (312, 335), (262, 372), (226, 392), (212, 470), (196, 548), (96, 548),
                   (84, 505), (94, 468), (122, 422), (126, 392), (116, 374), (86, 352), (80, 322), (78, 232), (102, 150), (166, 100)])

# ---------------------------------------------------------------- cores seguras (fora das transições)
C = np.full((H, W), -1, np.int16)
C[near(["f8d1e0", "ffcdde"], 12)] = BG
C[near(["b1c0df", "a1b0cf", "aab9d8"], 13)] = PAPER
C[near(["fdf4ec", "fff5ef", "f6e6e5", "faf1f0"], 12)] = SHEET          # todo creme; moldura e brilhos saem daqui depois
C[near(["e0e7f6"], 12) & box(30, 45, 115, 150)] = FOLD
C[near(["cbb5dd"], 12) & HEARTBOX] = HEART
light = C >= 0

# ---------------------------------------------------------------- traço: quanto de tinta escura há em cada pixel
idx = ndi.distance_transform_edt(~light, return_distances=False, return_indices=True)
B = up[idx[0], idx[1]]                                  # a cor clara mais próxima
K = hx("372230")
cov = np.clip(((B - up) * (B - K)).sum(2) / np.maximum(((B - K) ** 2).sum(2), 1), 0, 1)
ink = (cov > .5) & ~light
ink = ndi.binary_opening(ink, iterations=1)

# interior do espelho: o que o contorno de dentro da moldura fecha
comp, _ = ndi.label(~ink)
G = ndi.binary_fill_holes(comp == comp[225 * S, 200 * S])
print("interior do espelho: %.1f%% da imagem" % (100 * G.mean()))
assert .06 < G.mean() < .2, "o interior do espelho vazou ou não fechou"
ink &= ~G

# ---------------------------------------------------------------- dentro do espelho: vidro, as duas cabeças e a sobreposição
Cg = np.full((H, W), -1, np.int16)
lp = near(["f6e6e5", "faf1f0", "f8dde3", "ffcdde", "fad5e0", "f9e9e8", "fcd8e2"], 10) & G
cl, _ = ndi.label(lp)
size = np.bincount(cl.ravel())
head = cl == cl[247 * S, 167 * S]
Cg[lp & (size[cl] > 40)] = GLASS
Cg[head] = PINKHEAD
Cg[near(["d8bbe5"], 9) & G] = LILACHEAD
Cg[near(["c394de"], 11) & G] = OVER
for k in (GLASS, PINKHEAD, LILACHEAD, OVER):
    core = ndi.binary_opening(Cg == k, iterations=3)          # só o miolo conta; fiapos ao longo das linhas saem
    cl2, _ = ndi.label(core); sz = np.bincount(cl2.ravel())
    Cg[(Cg == k) & ~(core & (sz[cl2] > 500))] = -1
print("cabeça rosa: %.2f%%, vidro: %.2f%%" % (100 * head.mean(), 100 * (Cg == GLASS).mean()))
inG = spread(Cg)

# ---------------------------------------------------------------- mapa com traço (M) e mapa por baixo do traço (U)
M = spread(C)
M[G] = inG[G]
M[ink] = INK
# o creme: moldura (dentro do espelho), brilhos (pequenos, sobre o papel azul) ou folha de trás
cc, n = ndi.label(M == SHEET)
tot = np.bincount(cc.ravel(), minlength=n + 1).astype(float)
in_mirror = np.bincount(cc.ravel(), weights=MIRRORPOLY.ravel().astype(float), minlength=n + 1) / np.maximum(tot, 1)
in_paper = np.bincount(cc.ravel(), weights=PAPERPOLY.ravel().astype(float), minlength=n + 1) / np.maximum(tot, 1)
kind = np.full(n + 1, SHEET, np.int16)
kind[in_mirror > .97] = FRAME
kind[(in_mirror <= .97) & (in_paper > .97) & (tot < 1500 * S * S)] = SPARKLE
kind[0] = -1
M[cc > 0] = kind[cc][cc > 0]
# o coração é remontado a partir do miolo lilás: nada de traço nem de creme solto na caixa dele (só o brilho de dentro)
hc, _ = ndi.label(M == HEART); hs = np.bincount(hc.ravel())
heart = hc == (1 + hs[1:].argmax())
heartF = ndi.binary_fill_holes(heart)
heartS = heartF & ~heart                                   # o brilho dentro do coração
M[HEARTBOX] = PAPER                                        # nada do coração entra no traçado geral


def clean(M, labels, min_px, sigma=1.5):
    """Tira manchinhas soltas e alisa as bordas (maioria numa vizinhança pequena)."""
    M = M.copy()
    for k in labels:
        comp, n = ndi.label(M == k)
        if n:
            size = np.bincount(comp.ravel())
            small = size[comp] < min_px
            M[small & (comp > 0)] = -1
    M = spread(M)
    score = np.stack([cv2.GaussianBlur((M == k).astype(np.float32), (0, 0), sigma) for k in labels])
    return np.array(labels, np.int16)[score.argmax(0)]


ALL = list(range(12))
M = clean(M, ALL, 60)
U = M.copy(); U[M == INK] = -1
U = clean(spread(U), [k for k in ALL if k != INK], 60)

# silhueta do espelho (moldura + interior), para saber que traço é dele
MS = ndi.binary_fill_holes(dil(np.isin(M, (FRAME, GLASS, PINKHEAD, LILACHEAD, OVER)), 3))
ZONE = dil(MS, 9) | box(298, 18, 352, 142) | box(82.6, 92, 132, 162)
inkM = (M == INK) & ZONE
comp, n = ndi.label(inkM)
size = np.bincount(comp.ravel())
inkM &= size[comp] > 80

VIS = dict(zip(ALL, "f8d1e0 aab9d8 fff0c8 372230 cbb5dd c394de e0e7f6 f6e6e5 ffb0c8 d8bbe5 fdf4ec ffffff".split()))
pal = np.array([hx(VIS[k]) for k in ALL], np.uint8)
show = pal[U]; show[inkM] = hx("372230")
half = lambda a: cv2.cvtColor(cv2.resize(a, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2BGR)
cv2.imwrite(work + "/labels.png", half(pal[M]))
cv2.imwrite(work + "/final.png", half(show))
smooth = lambda m: cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.5) > .5
np.savez_compressed(work + "/masks.npz", U=U, ink=inkM, G=G, heartF=smooth(heartF), heartS=smooth(heartS))
show[smooth(heartF)] = hx("cbb5dd"); show[smooth(heartS)] = 255
cv2.imwrite(work + "/final.png", half(show))
print("áreas:", {NAMES[k]: int((M == k).sum() // (S * S)) for k in ALL})

# ---------------------------------------------------------------- estampa do papel: período e fase dos losangos
lum1 = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32)
band = lum1[57:86, 95:300]; band = band - band.mean(1, keepdims=True)
spec = np.abs(np.fft.rfft(band, 2048, axis=1)).mean(0)
f = np.fft.rfftfreq(2048)
k = 20 + spec[20:400].argmax()
print("estampa: periodo ~ %.2f px" % (1 / f[k]))
