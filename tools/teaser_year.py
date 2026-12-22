"""Видео-история 22.12 (17:10): тизер r2 «2026 заканчивается — богаче или беднее?!». Usage: teaser_year.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_year_capital import G_NY, G_PUR, cal31, snow, SHK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "2026-й заканчивается — я богаче или беднее?!", "O"),
         (f"{VD}/t2.wav", "Ответ покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А ты за этот год стал богаче? Напиши в директ!", "O")]


def s0(t, T):
    c = G_NY.copy(); snow(c, t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["2026: богаче", "или беднее?!"], F("Black", 90), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    paste_c(c, cal31(), W / 2, 760, pop(t / .3)); paste_c(c, SHK, W / 2, 1300 + math.sin(t * 10) * 6, 0.45)
    return c


def s1(t, T):
    c = G_PUR.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 84), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 1000, 0.6); return c


def s2(t, T):
    c = G_NY.copy(); snow(c, t)
    paste_c(c, pill(["А ты за год", "стал богаче?", "Пиши в директ"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tyr_scenes", seed=731, frames=fr, tail=1.6)
