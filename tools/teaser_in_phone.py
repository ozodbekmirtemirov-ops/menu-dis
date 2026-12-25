"""Видео-история 25.12 (17:10): тизер r2 «Я ВНУТРИ своего телефона». Usage: teaser_in_phone.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_in_phone import G_IN, room, app_char, phone_rim, OZ_SHK
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Сегодня в 20:10 я окажусь внутри своего телефона.", "O"),
         (f"{VD}/t2.wav", "А там все приложения живут в одной квартире… и одно из них плачет.", "L")]


def s0(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t)); sh = math.sin(t * 40) * 8 if t < .8 else 0
    paste_c(c, pill(["Сегодня в 20:10 —", "внутри телефона"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 360, pop((t + .12) / .28))
    paste_c(c, OZ_SHK, W / 2, 1180, .6); phone_rim(c); return c


def s1(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t))
    paste_c(c, pill(["Кто из них плачет?", "Сегодня в 20:10"], F("Black", 78), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, app_char(ORG, "?", "sleep", s=200), 230, 1180, 1)
    paste_c(c, app_char((255, 200, 40), "?", "cry", tears=True, s=240), W / 2, 1150, 1)
    paste_c(c, app_char((140, 140, 150), "?", s=200), 850, 1180, 1)
    phone_rim(c); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tip_scenes", seed=773, frames=fr, tail=3.2)
