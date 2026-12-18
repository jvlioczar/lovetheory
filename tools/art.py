# -*- coding: utf-8 -*-
"""Ilustrações da home, desenhadas em SVG com a paleta do site: o espelho do hero e a polaroid do bloco da teoria.
O build grava cada uma em assets/art/. Os ícones das pastinhas não saem daqui: são os arquivos de assets/icons/."""
import math

INK, PD, MG, MGD = "#2a1d2c", "#d8408f", "#b8236f", "#9c1c5e"
PK, PK2, LI, LI2 = "#f3b4cc", "#f8d2e0", "#cdb9e6", "#e4d8f2"
BL, BL2, CR, MINT, W, TAPE = "#9fb0d4", "#c7d2e8", "#fff7ee", "#cfe6d4", "#fff", "#ecdcae"

HEART = "M12 20.5C5.5 16 2.5 12.6 2.5 8.9 2.5 6.1 4.7 4 7.4 4c1.8 0 3.5.9 4.6 2.5C13.1 4.9 14.8 4 16.6 4c2.7 0 4.9 2.1 4.9 4.9 0 3.7-3 7.1-9.5 11.6z"
A = 'xmlns="http://www.w3.org/2000/svg"'
S = f'fill="none" stroke="{INK}" stroke-linecap="round" stroke-linejoin="round"'


def heart(cx, cy, w, fill, sw=2.2, rot=0, stroke=INK):
    """Coração de largura w centrado em (cx, cy). sw é a espessura do traço já na escala final."""
    s = w / 19.0
    st = f'stroke="{stroke}" stroke-width="{sw / s:.3f}"' if sw else 'stroke="none"'
    return f'<path transform="translate({cx} {cy}) rotate({rot}) scale({s:.3f}) translate(-12 -12.25)" d="{HEART}" fill="{fill}" {st} stroke-linejoin="round"/>'


def spark(cx, cy, r, fill=W, sw=0, k=.16):
    """Brilho de quatro pontas."""
    q = r * k
    d = f"M{cx} {cy-r}Q{cx+q} {cy-q} {cx+r} {cy}Q{cx+q} {cy+q} {cx} {cy+r}Q{cx-q} {cy+q} {cx-r} {cy}Q{cx-q} {cy-q} {cx} {cy-r}Z"
    st = f' stroke="{INK}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ""
    return f'<path d="{d}" fill="{fill}"{st}/>'


def rays(cx, cy, r0, r1, n, color, sw, skip=()):
    out = ""
    for i in range(n):
        if i in skip: continue
        a = -math.pi / 2 + i * 2 * math.pi / n
        out += f'<line x1="{cx + r0*math.cos(a):.1f}" y1="{cy + r0*math.sin(a):.1f}" x2="{cx + r1*math.cos(a):.1f}" y2="{cy + r1*math.sin(a):.1f}"/>'
    return f'<g stroke="{color}" stroke-width="{sw}" stroke-linecap="round">{out}</g>'


def tube(d, color, w):
    """Vaso: o mesmo caminho duas vezes, contorno por baixo e cor por cima."""
    return (f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 5}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')


# ------------------------------------------------------------------ hero: espelho de mão com o coração
def hero_mirror():
    handle = "M-15 92C-13 128-12 166-13 204a13 13 0 0 0 26 0C12 166 13 128 15 92z"
    shape = lambda fill, st: (f'<path d="{handle}" fill="{fill}" {st}/><ellipse rx="82" ry="104" fill="{fill}" {st}/>')
    line = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round"'
    turn = 'transform="translate(150 148) rotate(18)"'
    return (f'<svg viewBox="0 0 276 374" {A}><defs><linearGradient id="lt-mir-g" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="#efe6fa"/><stop offset="1" stop-color="{LI}"/></linearGradient></defs>'
            f'<g transform="translate(7 7)"><g {turn}>{shape(INK, f'stroke="{INK}" stroke-width="3"')}</g></g>'
            f'<g {turn}>{shape(CR, line)}'
            f'<path d="M-12 118h24" {S} stroke-width="2.4"/>'
            f'<ellipse rx="64" ry="86" fill="url(#lt-mir-g)" stroke="{INK}" stroke-width="2.5"/>'
            + heart(0, 2, 74, "#efe6fa", 3.6, 0, MGD)
            + f'<g fill="none" stroke="{W}" stroke-width="4" stroke-linecap="round" opacity=".9"><path d="M-44-34c4-16 13-28 26-36"/><path d="M-50-8c0-4 0-7 1-10"/></g>'
            + spark(34, -52, 9, W, 0) + spark(-30, 54, 6, W, 0) + '</g>'
            f'<g {S} stroke-width="3"><path d="M52 62l-13-17"/><path d="M36 78L16 68"/><path d="M72 50l-5-19"/></g>'
            + spark(244, 96, 13, W, 1.8) + spark(34, 262, 15, W, 1.8) + spark(232, 250, 8, INK, 0)
            + f'<circle cx="20" cy="150" r="3" fill="{INK}"/><circle cx="252" cy="176" r="3.4" fill="{W}" stroke="{INK}" stroke-width="1.6"/>'
            + '</svg>')


# ------------------------------------------------------------------ polaroid com o coração anatômico (bloco da teoria)
def anatomical_heart():
    body = "M-2 64C-34 52-58 24-54-6c2-18 16-30 32-24 9-11 30-13 43-2 20 0 34 18 32 42-2 26-26 46-55 54z"
    return ("<g>"
            + tube("M-34-18C-36-38-35-56-33-72", BL2, 13)                       # veia cava
            + tube("M8-26C6-62 30-72 42-54c5 8 6 18 5 30", PK, 17)             # aorta
            + tube("M14-63l-3-15", PK, 6) + tube("M27-67l1-16", PK, 6) + tube("M38-61l6-13", PK, 6)
            + tube("M-2-24c-10-20-30-24-50-19", LI, 15)                         # artéria pulmonar
            + f'<path d="{body}" fill="{PD}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>'
            + f'<path d="M-54-6c2-18 16-30 32-24-7 13-9 27-7 41-13-1-23-7-25-17z" fill="{MG}" stroke="{INK}" stroke-width="2.4" stroke-linejoin="round"/>'
            + f'<g {S} stroke-width="2.2"><path d="M-22-30c7 20 13 44 17 70"/><path d="M-9 14c-8 5-14 12-17 21"/></g>'
            + f'<path d="M36-8c8 9 10 20 6 30" fill="none" stroke="{W}" stroke-width="3" stroke-linecap="round" opacity=".7"/>'
            + spark(14, 6, 13, W, 1.6) + "</g>")


def polaroid():
    cx, cy = 151, 154
    cols = [MINT, LI2, PK2, CR, BL2, PK, LI2, CR, MINT, PK2, LI, CR, BL2, PK2]
    wedges = ""
    for i, c in enumerate(cols):
        a0, a1 = i * 2 * math.pi / len(cols) + .2, (i + 1) * 2 * math.pi / len(cols) + .2
        wedges += f'<path d="M{cx} {cy}L{cx + 300*math.cos(a0):.1f} {cy + 300*math.sin(a0):.1f}L{cx + 300*math.cos(a1):.1f} {cy + 300*math.sin(a1):.1f}Z" fill="{c}"/>'
    orbit = f'transform="translate({cx} {cy + 6}) rotate(-16)"'
    return (f'<svg viewBox="0 0 330 352" {A}><defs><clipPath id="lt-pol-c"><rect x="34" y="50" width="234" height="210" rx="3"/></clipPath></defs>'
            f'<rect x="23" y="39" width="270" height="302" rx="7" fill="{INK}"/>'
            f'<rect x="16" y="32" width="270" height="302" rx="7" fill="{W}" stroke="{INK}" stroke-width="3"/>'
            f'<g clip-path="url(#lt-pol-c)">{wedges}'
            f'<ellipse {orbit} rx="104" ry="26" fill="none" stroke="{INK}" stroke-width="2.4"/>'
            f'<g transform="translate({cx} {cy + 14}) scale(1.2)">{anatomical_heart()}</g>'
            f'<path {orbit} d="M-104 0A104 26 0 0 0 104 0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>'
            f'<circle {orbit} cx="-80" cy="16.6" r="6" fill="{W}" stroke="{INK}" stroke-width="2.2"/>'
            + spark(64, 84, 9, W, 1.4) + spark(240, 226, 7, W, 1.4) + '</g>'
            f'<rect x="34" y="50" width="234" height="210" rx="3" fill="none" stroke="{INK}" stroke-width="2.6"/>'
            f'<path d="M44 300q7-12 14 0t14 0 14 0 14 0 14 0 14 0" {S} stroke-width="2.6"/>'
            + heart(248, 298, 22, LI, 2.2, 8)
            + f'<rect x="112" y="14" width="78" height="32" rx="2" transform="rotate(-4 151 30)" fill="{TAPE}" stroke="{INK}" stroke-width="2"/>'
            f'<g {S} stroke-width="2.6"><path d="M296 24l8-16"/><path d="M304 36l16-9"/><path d="M308 50l14 1"/></g></svg>')


FILES = {"hero-mirror.svg": hero_mirror, "polaroid.svg": polaroid}
