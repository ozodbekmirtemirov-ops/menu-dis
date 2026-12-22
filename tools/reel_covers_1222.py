"""Обложки 22.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Ремонт: 3-й месяц?!», r2 «2026: богаче или беднее?!». Usage: reel_covers_1222.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_remont import G_REM, room, calendar
from reel_year_capital import G_NY, cal31, snow
sys.argv = _argv
SHK = character("shock", "up")


def remont():
    c = G_REM.copy()
    paste_c(c, pill(["Обещали 2 недели —", "а уже 3-й месяц?!"], F("Black", 76), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, room(0), W / 2, 1000, .85); paste_c(c, calendar(11), 820, 1400, .8); paste_c(c, SHK, 260, 1420, .45)
    return c


def year():
    c = G_NY.copy(); snow(c, 1.0)
    paste_c(c, pill(["2026 заканчивается —", "ты богаче или беднее?!"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 470)
    paste_c(c, cal31(), 300, 900, .9)
    paste_c(c, pill(["▲ богаче?"], F("Black", 60), WHITE, GRN + (255,)), 790, 820); paste_c(c, pill(["▼ беднее?"], F("Black", 60), WHITE, RED + (255,)), 790, 1000)
    paste_c(c, SHK, W / 2, 1380, .5)
    return c


if __name__ == "__main__":
    remont().convert("RGB").save(f"{OUT}/2026-12-22_remont_cover.jpg", quality=92)
    year().convert("RGB").save(f"{OUT}/2026-12-22_year_cover.jpg", quality=92); print("ok")
