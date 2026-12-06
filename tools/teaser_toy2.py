"""Видео-история 06.12 (17:10), ~9 с: тизер r2 20:10 «Мне 13 — а мама уже копит на мой той?!» (My Capital, рилс из hold 03.12).
Новый текст (тизер 03.12 уже выходил). Usage: teaser_toy2.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_toy_capital import PINK, jar, SH, MAG, YEL, UP
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Сколько мама уже накопила на мой той? Угадай!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Пиши свою цифру в директ!", "O")]

def s0(t, T):
    c = PINK.copy()
    paste_c(c, pill(["Сколько мама", "накопила на той?"], F("Black", 92), (255, 255, 255), MAG + (255,), colors=[(255, 255, 255), YEL]), W / 2, 340, pop(t / .28))
    paste_c(c, jar(.2 + t / T * .6), 800, 1020, 0.8)
    paste_c(c, SH, 300, 1220 + math.sin(t * 10) * 6, 0.6)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = BG.copy()
    paste_c(c, pill(["Твоя цифра?", "Пиши в директ"], F("Black", 88), (255, 236, 160), (0, 0, 0, 0)), W / 2, 400, pop(t / .35))
    paste_c(c, UP, W / 2, 1120 + math.sin(t * 9) * 10, 0.85)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ttoy2_scenes", seed=409, frames=fr, tail=2.6)
