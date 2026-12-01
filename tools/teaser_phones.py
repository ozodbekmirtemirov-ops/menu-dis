"""Видео-история 01.12 (17:10), ~10 с: тизер главного рилса 20:10 «Учитель: „Достаньте телефоны!“» (My School).
Usage: teaser_phones.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_school_phones import CLASS, board, SH, RED, YEL, class_row, MP
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Учитель сам сказал: «Достаньте телефоны!» Зачем?!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10. Учителям понравится.", "L"),
         (f"{VD}/t3.wav", "Напиши в директ: у вас на уроках отбирают телефоны?", "O")]
UP = character("happy", "up")

def s0(t, T):
    c = CLASS.copy(); board(c, body="Телефоны — на стол!")
    paste_c(c, pill(["Учитель:", "«Достаньте телефоны!»"], F("Black", 74), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2, 730, pop(t / .3))
    paste_c(c, SH, W / 2, 1090 + math.sin(t * 9) * 6, 0.5)
    paste_c(c, class_row(0), W / 2, 1370, 0.85)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = BG.copy()
    paste_c(c, pill(["У вас отбирают", "телефоны?", "Пиши в директ"], F("Black", 78), (255, 236, 160), (0, 0, 0, 0)), W / 2, 400, pop(t / .35))
    paste_c(c, UP, W / 2, 1120 + math.sin(t * 9) * 10, 0.85)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tph_scenes", seed=313, frames=fr, tail=1.0)
