"""Обложки 11.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Лифт опять сломался?!», r2 «Скинулись учителю — а кто сдал?!». Usage: reel_covers_1211.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_lift import lift
from reel_class_collect import gift
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def liftc():
    c = bg((170, 40, 50))
    paste_c(c, pill(["9-й этаж —", "а лифт сломался?!"], F("Black", 88), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, lift(k=0), 380, 1010, 0.62)
    paste_c(c, character("shock", "up"), 790, 1160, 0.4)
    paste_c(c, pill(["Приложение для дома · заявка в 1 клик"], F("Black", 42), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

def collect():
    c = bg((40, 40, 140))
    paste_c(c, pill(["Скинулись учителю —", "а кто сдал?!"], F("Black", 80), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, gift(), 360, 960, 1)
    paste_c(c, character("shock", "up"), 780, 1150, 0.42)
    paste_c(c, pill(["Сбор в чате класса · 28 из 30"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    liftc().convert("RGB").save(f"{OUT}/2026-12-11_lift_cover.jpg", quality=92)
    collect().convert("RGB").save(f"{OUT}/2026-12-11_class_collect_cover.jpg", quality=92)
    print("ok")
