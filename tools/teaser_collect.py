"""Видео-история 11.12 (17:10), ~10 с: тизер r2 20:10 «Скидываемся учителю — а кто сдал?!».
Usage: teaser_collect.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_class_collect import G_RED, G_BLU, SH, YEL, RED, gift
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/q1.wav", "Скинулись учителю — а кто не сдал?!", "O"),
         (f"{VD}/q2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/q3.wav", "Угадай и напиши в директ!", "O")]

def s0(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Кто не сдал?!"], F("Black", 100), (255, 255, 255), RED + (255,), colors=[YEL]), W / 2 + sh, 360, pop(t / .28))
    paste_c(c, gift(), W / 2, 720, 1)
    paste_c(c, SH, W / 2, 1270 + math.sin(t * 10) * 6, 0.46)
    return c

def s1(t, T):
    c = G_BLU.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = G_RED.copy()
    paste_c(c, pill(["Угадай —", "напиши в директ"], F("Black", 92), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tcol_scenes", seed=511, frames=fr, tail=4.0)
