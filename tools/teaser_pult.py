"""Видео-история 31.12 (17:10): тизер r2 «23:55. Пульт пропал». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_pult.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_pult as rp
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "До курантов пять минут — а пульт пропал. Кто его взял?", "O"),
         (f"{VD}/t2.wav", "Расследование — сегодня в 20:10!", "L")]


def s0(t, T):
    c = rp.G_RED.copy(); rp.title(c, ["23:55.", "ПУЛЬТ ПРОПАЛ!"], t, (130, 20, 30), 300, 84)
    paste_c(c, rp.clock("23:55", RED if int(t * 3) % 2 else YEL, .8), W / 2, 560)
    paste_c(c, rp.tv(False), 380, 1000, .75); paste_c(c, rp.SHK, 860, 1200, .4); return c


def s1(t, T):
    c = rp.G_NOIR.copy()
    paste_c(c, pill(["Кто взял пульт?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    rp.rm.detective(c, W / 2, 1000, .55, talking(t) and t < T - .5, "smug")
    paste_c(c, rp.cat(True, .7), 300, 1350); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tpult_scenes", seed=923, frames=fr, tail=4.5)
