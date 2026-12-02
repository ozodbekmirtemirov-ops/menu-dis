"""Видео-история 02.12 (17:10), ~10 с: тизер главного рилса 20:10 «4 дедлайна в одну пятницу?!» (My Week, студенты).
Usage: teaser_deadlines.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_deadlines import PANIC, fri_card, NOTES, NPOS, SH, RED, YEL, UP
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Четыре дедлайна в одну пятницу. Знакомо?", "O"),
         (f"{VD}/t2.wav", "Как всё успеть — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Напиши в директ: сколько у тебя дедлайнов на этой неделе?", "O")]

def s0(t, T):
    c = PANIC.copy()
    paste_c(c, pill(["4 дедлайна", "в одну пятницу?!"], F("Black", 90), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2, 320, pop(t / .28))
    paste_c(c, fri_card(), W / 2, 760, 0.7)
    for i, (x, y) in enumerate(NPOS): paste_c(c, NOTES[i], x, y + math.sin(t * 6 + i) * 8, 0.8)
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.62)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Как всё успеть —", "сегодня в 20:10"], F("Black", 86), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = BG.copy()
    paste_c(c, pill(["Сколько у тебя", "дедлайнов?", "Пиши в директ"], F("Black", 78), (255, 236, 160), (0, 0, 0, 0)), W / 2, 400, pop(t / .35))
    paste_c(c, UP, W / 2, 1120 + math.sin(t * 9) * 10, 0.85)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tdl_scenes", seed=347, frames=fr, tail=1.0)
