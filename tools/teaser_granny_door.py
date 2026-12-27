"""Видео-история 27.12 (17:10): тизер r2 «Кто встретит бабушку 31-го? Весь семейный чат молчит…». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_granny_door.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_granny_door as rg
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Кто встретит бабушку 31-го? Весь семейный чат молчит…", "O"),
         (f"{VD}/t2.wav", "А бабушка уже придумала, что делать. Смотри в 20:10.", "L")]


def s0(t, T):
    c = rg.G_BLU.copy(); rg.title(c, ["ВЕСЬ ЧАТ", "МОЛЧИТ…"], t, RED, 290, 100)
    paste_c(c, rg.chat_phone(t, 0), W / 2, 1040, .82); paste_c(c, rg.SHK, 880, 1400, .32); return c


def s1(t, T):
    c = rg.G_WIN.copy()
    paste_c(c, pill(["Что придумала бабушка?", "Сегодня в 20:10"], F("Black", 66), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, rg.granny("wait", .7, phone=True), 330, 1100, 1)
    paste_c(c, LAP[("smug", talking(t) and t < T - .5)], 790, 1150, .5); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tgd_scenes", seed=829, frames=fr, tail=1.6)
