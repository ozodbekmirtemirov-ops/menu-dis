"""Видео-история 26.12 (17:10): тизер r2 «Подарок учителю: 30 учеников — а сдали 18?!» (без импорта reel_teacher_gift — тот читает свои wav при импорте).
Usage: teaser_teacher_gift.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
VD, OUT = sys.argv[1], sys.argv[2]
LINES = [(f"{VD}/t1.wav", "30 учеников скинулись учителю на подарок… а денег — как от 18.", "O"),
         (f"{VD}/t2.wav", "И я знаю, у кого остальные деньги. Ответ — в 20:10.", "L")]
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_BLU = radial((8, 12, 26), (50, 90, 210), cy=0.42, r=1050).convert("RGBA")
SHK = character("shock", "up")


def s0(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Подарок учителю"], F("Black", 76), INK, YEL + (255,)), W / 2, 300)
    paste_c(c, pill(["30"], F("Black", 220), WHITE, (0, 0, 0, 0)), 210, 560)
    paste_c(c, pill(["→"], F("Black", 120), WHITE, (0, 0, 0, 0)), 420, 560)
    paste_c(c, pill(["18?!"], F("Black", 210), YEL, (0, 0, 0, 0)), 740 + sh, 560, 1 + .06 * abs(math.sin(t * 6)))
    paste_c(c, SHK, W / 2, 1180 + math.sin(t * 12) * 6, .55); return c


def s1(t, T):
    c = G_BLU.copy()
    paste_c(c, pill(["У кого деньги?", "Сегодня в 20:10"], F("Black", 80), WHITE, PINK + (255,), colors=[WHITE, YEL]), W / 2, 380, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .5)], W / 2, 1050, .6); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s0, s1], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tg_scenes", seed=799, frames=fr, tail=1.6)
