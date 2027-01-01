"""Видео-история 01.01.2027 (17:10): тизер r2 «Папа: кто потратил все деньги в декабре?!». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_money.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_papa_money as pm
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Папа ищет, кто потратил все деньги в декабре. И смотрит на меня!", "O"),
         (f"{VD}/t2.wav", "Кто виноват — сегодня в 20:10!", "L")]


def s0(t, T):
    c = pm.G_RED.copy(); pm.title(c, ["КТО ПОТРАТИЛ", "ВСЕ ДЕНЬГИ?!"], t, (130, 20, 30), 300, 88)
    paste_c(c, pm.papa("angry"), 360, 900, .95); paste_c(c, pm.wallet(.7), 330, 1320); paste_c(c, pm.SHK, 840, 1180, .4); return c


def s1(t, T):
    c = pm.G_CAP.copy()
    paste_c(c, pill(["Кто виноват?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .5)], W / 2, 900, .55)
    paste_c(c, pm.ringbox(False), W / 2, 1320, .5); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tmoney_scenes", seed=1005, frames=fr, tail=4.5)
