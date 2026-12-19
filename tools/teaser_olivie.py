"""Видео-история 19.12 (17:10): тизер r2 «4 оливье — а хлеба нет?!». Usage: teaser_olivie.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_olivie import G_NGT, G_RED, table, bowl, KIDS, SHK
from reel_santa import snow
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Новый год у друзей — а на столе 4 оливье и ни одного хлеба?!", "O"),
         (f"{VD}/t2.wav", "Как этого избежать — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А что ты всегда приносишь на Новый год? Напиши в директ!", "O")]

def s0(t, T):
    c = snow(G_NGT.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["4 оливье —", "а хлеба нет?!"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 300, pop((t + .12) / .28))
    paste_c(c, SHK, W / 2, 860 + math.sin(t * 10) * 6, 0.6)
    paste_c(c, table(t), W / 2, 1290); return c

def s1(t, T):
    c = G_RED.copy()
    paste_c(c, pill(["Как не принести", "одно и то же?", "Сегодня в 20:10"], F("Black", 78), WHITE, BLU + (255,), colors=[WHITE, WHITE, YEL]), W / 2, 340, pop(t / .3))
    for i in range(4): paste_c(c, bowl(200), 170 + i * 245, 760, pop((t - i * .1) / .15))
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 1220, 0.55); return c

def s2(t, T):
    c = snow(G_NGT.copy(), t)
    paste_c(c, pill(["Что ты приносишь", "на Новый год?", "Пиши в директ"], F("Black", 72), WHITE, (0, 0, 0, 0), colors=[WHITE, WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tol_scenes", seed=661, frames=fr, tail=1.6)
