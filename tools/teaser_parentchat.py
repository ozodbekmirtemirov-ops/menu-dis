"""Видео-история 18.12 (17:10): тизер r2 «Родительский чат: 312 сообщений». Usage: teaser_parentchat.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_parentchat import G_BLU, G_ORG, badge, chat_wall, MOMS, SHK
sys.argv = _a
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "В чате класса 312 сообщений — а про утренник никто не знает?!", "O"),
         (f"{VD}/t2.wav", "Как найти главное за секунду — покажем сегодня в 20:10.", "L"),
         (f"{VD}/t3.wav", "Сколько у вас непрочитанных в чате класса? Напиши в директ!", "O")]

def s0(t, T):
    c = G_BLU.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["312 сообщений —", "а когда утренник?!"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    paste_c(c, badge(int(60 + min(1, t / 2.5) * 252)), 880, 520, 1 + .06 * math.sin(t * 14))
    for i in range(4): paste_c(c, MOMS["wow"][i], 160 + i * 250, 1280 + math.sin(t * 6 + i) * 8, 0.95)
    paste_c(c, SHK, W / 2, 900 + math.sin(t * 10) * 6, 0.5); return c

def s1(t, T):
    c = G_ORG.copy()
    paste_c(c, pill(["Как найти главное?", "Сегодня в 20:10"], F("Black", 80), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 300, pop(t / .3))
    chat_wall(c, t, 560, 4)
    L = LAP[("smug", talking(t) and t < T - .3)]; paste_c(c, L, W / 2, 1300, 0.6); return c

def s2(t, T):
    c = G_BLU.copy()
    paste_c(c, pill(["Сколько у вас", "непрочитанных?", "Пиши в директ"], F("Black", 72), WHITE, (0, 0, 0, 0), colors=[WHITE, WHITE, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, character("happy", "phone"), W / 2, 1150, 0.6); return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1, s2], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tpc_scenes", seed=643, frames=fr, tail=1.6)
