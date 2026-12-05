"""Обложки 05.12 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1205.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_tiny_fix import bubble, clock
from reel_newyear_plan import cal_card, snow
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def tiny_fix():
    c = bg((150, 30, 50))
    paste_c(c, pill(["«Одна маленькая", "правка» — в 23:59?!"], F("Black", 84), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, bubble("Одна маленькая правка :)"), W / 2, 760, 0.95)
    paste_c(c, character("shock", "up"), W / 2, 1200, 0.55)
    paste_c(c, pill(["Правка или новая функция?"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def newyear():
    c = snow(bg((160, 30, 50)), 0.7)
    paste_c(c, pill(["До Нового года 26 дней —", "а ничего не готово?!"], F("Black", 70), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, cal_card(), W / 2, 820, 0.7)
    paste_c(c, character("shock", "up"), W / 2, 1240, 0.5)
    paste_c(c, pill(["План за 1 минуту · My Week"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("tiny_fix", tiny_fix), ("newyear", newyear)]:
        fn().convert("RGB").save(f"{OUT}/2026-12-05_{name}_cover.jpg", quality=92)
    print("ok")
