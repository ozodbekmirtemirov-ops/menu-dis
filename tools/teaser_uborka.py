"""Видео-история 30.12 (17:10): тизер r2 «Мама: завтра уборка». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_uborka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_uborka as ru
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Мама написала: «Завтра уборка». А в чате — тишина. Что она придумала?", "O"),
         (f"{VD}/t2.wav", "Смотри сегодня в 20:10!", "L")]


def s0(t, T):
    c = ru.G_BLU.copy(); ru.title(c, ["«ЗАВТРА УБОРКА!»", "…и тишина"], t, RED, 300, 84)
    paste_c(c, ru.chat(t, [("Мама", "Завтра генеральная уборка!", PINK)], typing=t > T * .5), W / 2, 960, .8)
    paste_c(c, ru.SHK, 880, 1390, .32); return c


def s1(t, T):
    c = ru.G_PUR.copy()
    paste_c(c, pill(["Что написала мама?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, ru.MOM_SLY, 340, 1080, .6); paste_c(c, LAP[("smug", talking(t) and t < T - .5)], 820, 1250, .4); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tuborka_scenes", seed=907, frames=fr, tail=4.2)
