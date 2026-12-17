"""Видео-история 17.12 (17:10): тизер r2 «Тайный Санта». Usage: teaser_santa.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_santa import snow, grid, person, cap, GH, SAD, G_RED, G_NGT
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "В классе Тайный Санта: 30 учеников, а подарков — 29?!", "O"),
         (f"{VD}/t2.wav", "Кто остался без подарка — узнаешь сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А вы играете в Тайного Санту? Напиши в директ!", "O")]

def s0(t, T):
    c = snow(G_RED.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["30 учеников —", "а подарков 29?!"], F("Black", 84), WHITE, (24, 24, 32, 255), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    grid(c, 29, 520, t + .5); person(c, SAD, W / 2, 1370 + math.sin(t * 10) * 6, 0.42); return c

def s1(t, T):
    c = snow(G_NGT.copy(), t)
    paste_c(c, pill(["Кто без подарка?", "Сегодня в 20:10"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 980, 0.7); paste_c(c, cap(360), W / 2 + 10, 980 - L.height * .35 - 50)
    paste_c(c, GH, W / 2, 1420, 1.3 + .1 * math.sin(t * 8)); return c

def s2(t, T):
    c = snow(G_RED.copy(), t)
    paste_c(c, pill(["Играете в Тайного Санту?", "Пиши в директ"], F("Black", 66), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1120, 0.62); return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tst_scenes", seed=619, frames=fr, tail=1.6)
