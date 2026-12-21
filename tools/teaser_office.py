"""Видео-история 21.12 (17:10): тизер r2 «9:00 — в офисе 6 из 20?!». Usage: teaser_office.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_office import G_OFF, G_RED, desks, clock, SHK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "9:00 — а в офисе 6 человек из 20?!", "O"),
         (f"{VD}/t2.wav", "Где все остальные — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А у вас в офисе все приходят вовремя? Напиши в директ!", "O")]


def s0(t, T):
    c = G_OFF.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["9:00 — в офисе", "6 из 20?!"], F("Black", 90), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    paste_c(c, desks(t), W / 2, 950, .9); paste_c(c, SHK, 820, 1450 + math.sin(t * 10) * 6, 0.4)
    return c


def s1(t, T):
    c = G_RED.copy()
    paste_c(c, pill(["Где все?", "Сегодня в 20:10"], F("Black", 84), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, clock(9, 0, 300), 330, 1000, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, 760, 1050, 0.5); return c


def s2(t, T):
    c = G_OFF.copy()
    paste_c(c, pill(["А у вас все", "приходят вовремя?", "Пиши в директ"], F("Black", 74), WHITE, (0, 0, 0, 0), colors=[WHITE, WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tof_scenes", seed=711, frames=fr, tail=1.6)
