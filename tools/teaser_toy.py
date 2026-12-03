"""Видео-история 03.12 (17:10), ~10 с: тизер главного рилса 20:10 «Мне 13, а мама уже копит на мой той?!» (My Capital).
Usage: teaser_toy.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_toy_capital import PINK, jar, SH, MAG, YEL, UP
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Мама копит на мой той. А мне 13!", "O"),
         (f"{VD}/t2.wav", "Сколько уже накоплено — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Напиши в директ: на что копит твоя мама?", "O")]

def s0(t, T):
    c = PINK.copy()
    paste_c(c, pill(["Мама копит", "на мой той?!"], F("Black", 96), (255, 255, 255), MAG + (255,), colors=[YEL, (255, 255, 255)]), W / 2, 340, pop(t / .28))
    paste_c(c, jar(.3 + t / T * .5), 800, 1020, 0.8)
    paste_c(c, SH, 300, 1220 + math.sin(t * 10) * 6, 0.6)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Сколько накоплено —", "сегодня в 20:10"], F("Black", 82), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = BG.copy()
    paste_c(c, pill(["На что копит", "твоя мама?", "Пиши в директ"], F("Black", 80), (255, 236, 160), (0, 0, 0, 0)), W / 2, 400, pop(t / .35))
    paste_c(c, UP, W / 2, 1120 + math.sin(t * 9) * 10, 0.85)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ttoy_scenes", seed=367, frames=fr, tail=1.4)
