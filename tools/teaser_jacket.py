"""Видео-история 09.12 (17:10), ~9 с: тизер r2 20:10 «Нашёл $100 в старой куртке?!» (My Capital).
Usage: teaser_jacket.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_jacket_money import G_GRN, SH, YEL, RED, bill, jacket
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "100 долларов в старой куртке! Чьи они?!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Пиши свою версию в директ!", "O")]

def s0(t, T):
    c = G_GRN.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["$100 в куртке.", "Чьи они?!"], F("Black", 92), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 420, pop(t / .28))
    paste_c(c, jacket(), 780, 1000, 0.8)
    paste_c(c, bill(), 760, 820 - 120 * min(1, t / T), 0.9)
    paste_c(c, SH, 300, 1250 + math.sin(t * 10) * 6, 0.52)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Пиши версию", "в директ"], F("Black", 92), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tjacket_scenes", seed=471, frames=fr, tail=3.0)
