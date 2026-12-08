"""Видео-история 08.12 (17:10), ~9 с: тизер r2 20:10 «Повторение перед четвертной — а класс НЕ спит?!» (My School).
Usage: teaser_quarter.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_school_quarter import CLASS, SH, YEL, RED, board, class_row
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Как учитель разбудил весь класс перед четвертной? Угадай!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Пиши свою версию в директ!", "O")]

def s0(t, T):
    c = CLASS.copy(); board(c)
    paste_c(c, pill(["Как разбудить", "весь класс?"], F("Black", 92), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2, 540, pop(t / .28))
    paste_c(c, SH, W / 2, 1060 + math.sin(t * 10) * 6, 0.5)
    paste_c(c, class_row(t / T), W / 2, 1380, 0.85)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = CLASS.copy()
    paste_c(c, pill(["Пиши версию", "в директ"], F("Black", 92), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tquarter_scenes", seed=451, frames=fr, tail=3.0)
