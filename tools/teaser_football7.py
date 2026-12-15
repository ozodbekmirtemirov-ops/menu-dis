"""Видео-история 15.12 (17:10): тизер r2 «„Буду“ написали 10 — а пришли 7?!». Usage: teaser_football7.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_football7 import s1 as hook, PITCH, DARK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "«Буду» написали десять — а на футбол пришли семь?!", "O"),
         (f"{VD}/t2.wav", "Как собрать всю команду — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А кто у вас всегда не приходит? Напиши в директ!", "O")]

def s1(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Как собрать всех —", "сегодня в 20:10"], F("Black", 76), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1050, 0.8); paste_c(c, ball(80, t * 4), 180, 1400 - abs(math.sin(t * 5)) * 120)
    return c

def s2(t, T):
    c = PITCH.copy()
    paste_c(c, pill(["Кто у вас всегда", "не приходит? Пиши в директ"], F("Black", 62), WHITE, (0, 0, 0, 120), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1120, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [hook, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tfb_scenes", seed=593, frames=fr, tail=2.2)
