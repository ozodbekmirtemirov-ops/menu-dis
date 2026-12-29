"""Видео-история 29.12 (17:10): тизер r2 «23:58. Батарея 1%». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_battery.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_battery as rb
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Без двух минут Новый год. Батарея — один процент. Кому звонить?", "O"),
         (f"{VD}/t2.wav", "Смотри сегодня в 20:10. И заряди телефон!", "L")]


def s0(t, T):
    c = rb.G_NIGHT.copy(); rb.title(c, ["23:58.", "БАТАРЕЯ 1%"], t, RED, 300, 96)
    paste_c(c, rb.battery(1, "panic", talk=t > T * .6 and talking(t)), W / 2 - 110, 960, .9); paste_c(c, rb.SHK, 870, 1260, .34); return c


def s1(t, T):
    c = rb.G_PUR.copy()
    paste_c(c, pill(["Кому позвонишь?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, rb.battery(1, "tired", talk=talking(t) and t < T - .5, s=.8), W / 2, 980, pop((t - .2) / .25)); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tbattery_scenes", seed=881, frames=fr, tail=3.9)
