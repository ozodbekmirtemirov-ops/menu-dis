"""Видео-история 16.12 (17:10): тизер r2 «Мамин гап». Usage: teaser_gap.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_gap import s1 as hook, DARK, G_PNK, money
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "В мамином гапе 10 подруг — и спор: чья очередь забирать деньги?!", "O"),
         (f"{VD}/t2.wav", "Кто заберёт 10 миллионов — узнаешь сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "А у вас в гапе спорят? Напиши в директ!", "O")]

def s1(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Кто заберёт 10 млн?", "Сегодня в 20:10"], F("Black", 76), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1000, 0.8); paste_c(c, money(260), W / 2, 1420 + math.sin(t * 6) * 8)
    return c

def s2(t, T):
    c = G_PNK.copy()
    paste_c(c, pill(["У вас в гапе спорят?", "Пиши в директ"], F("Black", 72), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1120, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [hook, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tgp_scenes", seed=607, frames=fr, tail=1.6)
