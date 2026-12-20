"""Обложки 20.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Масло старое», r2 «Дед Мороз один». Usage: reel_covers_1220.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_oil import G_GAR, car, drop, OIL_OLD, SHK
from reel_dedmoroz import G_NGT, house, LIT, ded
from reel_santa import snow
sys.argv = _argv


def oil():
    c = G_GAR.copy()
    paste_c(c, pill(["Заплатил за масло —", "а оно старое?!"], F("Black", 84), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, SHK, 420, 960, 0.5); paste_c(c, drop(OIL_OLD, 200), 800, 920)
    paste_c(c, car(), W / 2, 1390)
    return c


def dm():
    c = snow(G_NGT.copy(), 1.7)
    paste_c(c, pill(["1 Дед Мороз —", "а квартир 5?!"], F("Black", 96), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, house(0.3, LIT), W / 2, 1180, 0.9)
    paste_c(c, SHK, 330, 1000, 0.45); paste_c(c, ded(280, "panic"), 790, 1150)
    return c


if __name__ == "__main__":
    oil().convert("RGB").save(f"{OUT}/2026-12-20_oil_cover.jpg", quality=92)
    dm().convert("RGB").save(f"{OUT}/2026-12-20_dedmoroz_cover.jpg", quality=92); print("ok")
