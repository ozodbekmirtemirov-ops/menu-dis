"""Видео-история 02.01.2027 (17:10): тизер r2 «Нас 8 — скинулись 5?!». Голоса t1 (Dmitry), t2 (cartesia).
Usage: teaser_skinulis.py voice_dir out.mp4 [--frames sheet.jpg]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
import reel_skinulis as rs
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "На даче нас было восемь. Скинулись пятеро. Кто не скинул?!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10!", "L")]


def s0(t, T):
    c = rs.G_RED.copy(); rs.big_title(c, t); rs.grid(c, t + .6); return c


def s1(t, T):
    c = rs.G_NOIR.copy()
    paste_c(c, pill(["Кто не скинул?", "Сегодня в 20:10"], F("Black", 72), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 360, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .5)], W / 2, 900, .55)
    paste_c(c, rs.msg("???", "…", GREY), W / 2, 1320); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tskin_scenes", seed=1015, frames=fr, tail=4.5)
