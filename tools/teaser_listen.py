"""Видео-история 14.12 (17:10), ~10 с: тизер r2 20:10 «Из 30 учеников слушают только 3?!» (My School).
Usage: teaser_listen.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_school_listen import CLASS, DARK, SH, SLEEPY, YEL, RED, board, big_ratio, zzz
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/q1.wav", "Из 30 учеников слушают только трое?!", "O"),
         (f"{VD}/q2.wav", "Как учитель разбудил весь класс — сегодня в 20:10.", "L"),
         (f"{VD}/q3.wav", "А у вас сколько слушают? Напиши в директ!", "O")]

def s0(t, T):
    c = CLASS.copy(); board(c, body="x² + 5x + 6 = 0"); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Слушают только 3?!"], F("Black", 84), (255, 255, 255), RED + (255,), colors=[YEL]), W / 2 + sh, 690, pop(t / .28))
    paste_c(c, big_ratio(), W / 2, 950, pop(t / .3))
    paste_c(c, SH, 780, 1330 + math.sin(t * 10) * 6, 0.42); paste_c(c, SLEEPY, 300, 1400, 0.34); zzz(c, 390, 1300, t)
    return c

def s1(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Как разбудить класс —", "сегодня в 20:10"], F("Black", 72), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = CLASS.copy()
    paste_c(c, pill(["А у вас сколько", "слушают? Пиши в директ"], F("Black", 66), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tls_scenes", seed=571, frames=fr, tail=3.0)
