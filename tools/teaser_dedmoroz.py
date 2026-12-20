"""Видео-история 20.12 (17:10): тизер r2 «1 Дед Мороз — а квартир 5?!». Usage: teaser_dedmoroz.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_dedmoroz import G_NGT, G_RED, house, LIT, ded, SHK
from reel_santa import snow
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Дед Мороз один — а квартир пять, и все ждут его в семь вечера?!", "O"),
         (f"{VD}/t2.wav", "Как он всё успеет — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А к вам Дед Мороз приходит? Напиши в директ!", "O")]


def s0(t, T):
    c = snow(G_NGT.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["1 Дед Мороз —", "а квартир 5?!"], F("Black", 90), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    paste_c(c, house(t, LIT), W / 2, 1150, 0.9)
    paste_c(c, SHK, 330, 960 + math.sin(t * 10) * 6, 0.45); paste_c(c, ded(260, "panic"), 790 + math.sin(t * 9) * 20, 1130)
    return c


def s1(t, T):
    c = G_RED.copy()
    paste_c(c, pill(["Как он всё успеет?", "Сегодня в 20:10"], F("Black", 80), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, ded(280), 300, 1000, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, 760, 1050, 0.5); return c


def s2(t, T):
    c = snow(G_NGT.copy(), t)
    paste_c(c, pill(["А к вам приходит", "Дед Мороз?", "Пиши в директ"], F("Black", 74), WHITE, (0, 0, 0, 0), colors=[WHITE, WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tdm_scenes", seed=687, frames=fr, tail=1.6)
