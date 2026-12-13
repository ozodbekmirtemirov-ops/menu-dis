"""Видео-история 13.12 (17:10), ~10 с: тизер r2 20:10 «Воскресенье вечер — а на неделе 5 контрольных?!».
Usage: teaser_week5.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_week5 import NIGHT, G_RED, SH, YEL, RED, TESTS, test_card
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/q1.wav", "Пять контрольных за одну неделю?!", "O"),
         (f"{VD}/q2.wav", "Как всё успеть — сегодня в 20:10.", "L"),
         (f"{VD}/q3.wav", "А сколько у тебя? Напиши в директ!", "O")]

def s0(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["5 контрольных?!"], F("Black", 96), (255, 255, 255), RED + (255,), colors=[YEL]), W / 2 + sh, 300, pop(t / .28))
    for i in range(min(5, int(t / T * 6) + 1)): paste_c(c, test_card(*TESTS[i]), W / 2, 500 + i * 150, 0.9)
    paste_c(c, SH, W / 2, 1360 + math.sin(t * 10) * 6, 0.36)
    return c

def s1(t, T):
    c = NIGHT.copy()
    paste_c(c, pill(["Как всё успеть —", "сегодня в 20:10"], F("Black", 88), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = G_RED.copy()
    paste_c(c, pill(["А у тебя сколько?", "Напиши в директ"], F("Black", 88), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tw5_scenes", seed=557, frames=fr, tail=4.0)
