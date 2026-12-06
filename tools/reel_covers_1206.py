"""Обложка 06.12 r1 (JPEG 1080x1920, главное в центре 3:4); r2 «той» — обложка уже есть (reel_covers_1203.py). Usage: reel_covers_1206.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_debt_book import notebook
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def debt():
    c = bg((160, 80, 20))
    paste_c(c, pill(["Магазин у дома —", "а долги в тетрадке?!"], F("Black", 80), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, notebook(1, .3), 740, 900, 0.7)
    paste_c(c, character("shock", "up"), 300, 1150, 0.55)
    paste_c(c, pill(["Приложение вместо тетрадки"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    debt().convert("RGB").save(f"{OUT}/2026-12-06_debt_cover.jpg", quality=92)
    print("ok")
