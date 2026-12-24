"""Видео-история 24.12 (17:10): тизер r2 «Ёлка в садике: детей 25 — а подарков 19?!». Usage: teaser_sadik.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_sadik import G_NY, G_GRN, snow, scene, SHK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Ёлка в садике: детей 25 — а подарков 19?!", "O"),
         (f"{VD}/t2.wav", "Кому не хватило — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А в вашем садике так было? Напиши в директ!", "O")]


def s0(t, T):
    c = G_NY.copy(); c.alpha_composite(snow(t)); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Детей 25 —", "подарков 19?!"], F("Black", 88), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 330, pop((t + .12) / .28))
    paste_c(c, scene(t, 19), W / 2, 1080, .9); paste_c(c, SHK, 820, 1500 + math.sin(t * 10) * 6, 0.34)
    return c


def s1(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Кому не хватило?", "Сегодня в 20:10"], F("Black", 80), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 380, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 1050, 0.6); return c


def s2(t, T):
    c = G_NY.copy(); c.alpha_composite(snow(t))
    paste_c(c, pill(["А у вас так было?", "Пиши в директ"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ts_scenes", seed=759, frames=fr, tail=1.6)
