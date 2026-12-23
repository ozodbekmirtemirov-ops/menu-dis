"""Видео-история 23.12 (17:10): тизер r2 «Корпоратив: скинулись 20 — пришли 35?!». Usage: teaser_korp.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_korporativ import G_HALL, G_GRN, garland, hall, SHK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Скинулись на корпоратив 20 — а пришли 35?!", "O"),
         (f"{VD}/t2.wav", "Кто эти 15 — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А у вас на корпоративе так было? Напиши в директ!", "O")]


def s0(t, T):
    c = G_HALL.copy(); c.alpha_composite(garland(t), (0, 90)); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Скинулись 20 —", "пришли 35?!"], F("Black", 88), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 330, pop((t + .12) / .28))
    paste_c(c, hall(t, 35), W / 2, 1050, .9); paste_c(c, SHK, 820, 1500 + math.sin(t * 10) * 6, 0.36)
    return c


def s1(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Кто эти 15?", "Сегодня в 20:10"], F("Black", 84), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 380, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 1050, 0.6); return c


def s2(t, T):
    c = G_HALL.copy(); c.alpha_composite(garland(t), (0, 90))
    paste_c(c, pill(["А у вас так было?", "Пиши в директ"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tk_scenes", seed=745, frames=fr, tail=1.6)
