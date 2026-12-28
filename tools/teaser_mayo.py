"""Видео-история 28.12 (17:10): тизер r2 «Мама попросила купить майонез». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_mayo.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_mayo as rm
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Мама попросила купить майонез. То, что было дальше… не поверите.", "O"),
         (f"{VD}/t2.wav", "Смотри сегодня в 20:10. И проверь свой семейный чат!", "L")]


def s0(t, T):
    c = rm.G_BLU.copy(); rm.title(c, ["МАМА: «КУПИТЕ", "МАЙОНЕЗ»"], t, RED, 290, 96)
    paste_c(c, rm.chat(t, 0), W / 2, 960, .82); paste_c(c, rm.PHN, 880, 1380, .34); return c


def s1(t, T):
    c = rm.G_YEL.copy()
    paste_c(c, pill(["Что было дальше?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, rm.jar(1.2), 330, 1000, pop((t - .2) / .2)); paste_c(c, rm.bucket(), 640, 960, pop((t - .5) / .2))
    paste_c(c, LAP[("smug", talking(t) and t < T - .5)], 800, 1380, .42); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tmayo_scenes", seed=859, frames=fr, tail=1.6)
