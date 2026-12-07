"""Видео-история 07.12 (17:10), ~8 с: тизер r2 20:10 «Мама: „Купи лепёшку!“ — а я опять забыл?!» (My Week).
Usage: teaser_lepeshka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_lepeshka import G_ORG, SH, YEL, RED, msg
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "Что я опять забыл купить? Угадай!", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Пиши свою версию в директ!", "O")]

def s0(t, T):
    c = G_ORG.copy()
    paste_c(c, pill(["Что я опять", "забыл купить?"], F("Black", 92), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2, 340, pop(t / .28))
    paste_c(c, msg("Не забудь ??? !"), W / 2, 640, 1, min(1, t / .3))
    paste_c(c, SH, W / 2, 1180 + math.sin(t * 10) * 6, 0.62)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = G_ORG.copy()
    paste_c(c, pill(["Пиши версию", "в директ"], F("Black", 92), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.62)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tlep_scenes", seed=437, frames=fr, tail=3.0)
