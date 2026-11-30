"""Видео-история 30.11 (17:10), ~10 с: тизер главного рилса 20:10 «iPhone за 15 млн — сколько через год?» (сериала больше нет,
вместо тизера серии — тизер r2). Usage: teaser_iphone.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk
from reel_iphone_capital import PH15, SH, YEL, RED

VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "iPhone за 15 миллионов. Сколько он будет стоить через год?", "O"),
         (f"{VD}/t2.wav", "Ответ — сегодня в 20:10. Ты удивишься.", "L"),
         (f"{VD}/t3.wav", "Пиши свою цифру в директ!", "O")]
UP = character("happy", "up")

def s0(t, T):
    c = rk.DARK.copy()
    paste_c(c, pill(["iPhone за 15 млн", "через год = ?"], F("Black", 90), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2, 330, pop(t / .3))
    paste_c(c, PH15, 780, 1020 + math.sin(t * 3) * 8, 0.85)
    paste_c(c, SH, 300, 1150, 0.6)
    return c

def s1(t, T):
    c = BG2.copy()
    paste_c(c, pill(["Ответ —", "сегодня в 20:10"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1120, 0.8)
    return c

def s2(t, T):
    c = BG.copy()
    paste_c(c, pill(["Твоя цифра?", "Пиши в директ"], F("Black", 80), (255, 236, 160), (0, 0, 0, 0)), W / 2, 360, pop(t / .35))
    paste_c(c, UP, W / 2, 1100 + math.sin(t * 9) * 10, 0.9)
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tzi_scenes", seed=297, frames=fr, tail=1.0)
