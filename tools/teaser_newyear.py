"""Видео-история 05.12 (17:10), ~9 с: тизер главного рилса 20:10 «До Нового года 26 дней» (My Week).
Usage: teaser_newyear.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_newyear_plan import G_RED, snow, cal_card, NOTES, SH, RED, YEL
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
HAPPY = character("happy", "wave")
LINES = [(f"{VD}/t1.wav", "26 дней до Нового года. Угадай, что я забуду первым?!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Пиши свой вариант в директ!", "O")]

def s0(t, T):
    c = snow(G_RED.copy(), t)
    paste_c(c, pill(["Что я забуду", "первым?!"], F("Black", 96), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2, 380, pop(t / .28))
    paste_c(c, cal_card(), W / 2, 760, 0.6, min(1, t / .3))
    for i, (x, y) in enumerate([(220, 700), (860, 690)]):
        paste_c(c, NOTES[i], x, y + math.sin(t * 6 + i) * 8, 0.7)
    paste_c(c, SH, W / 2, 1220 + math.sin(t * 10) * 6, 0.58)
    return c

def s1(t, T):
    c = snow(BG2.copy(), t)
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = snow(BG.copy(), t)
    paste_c(c, pill(["Твой вариант?", "Пиши в директ"], F("Black", 88), (255, 236, 160), (0, 0, 0, 0)), W / 2, 400, pop(t / .35))
    paste_c(c, HAPPY, W / 2, 1120 + math.sin(t * 9) * 10, 0.85)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tny_scenes", seed=401, frames=fr, tail=2.8)
