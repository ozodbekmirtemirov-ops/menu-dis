"""Обложки 28.12: r1 «Такси 2050», r2 «Пять банок майонеза» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1228.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_taxi2050 as rt
import reel_mayo as rm
OUT = sys.argv[1]


def c1():
    c = rt.G_NIGHT.copy(); rt.city(c, 0.3)
    paste_c(c, pill(["2050 год.", "ТАКСИ 31-го — 40 МИН"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 500)
    paste_c(c, rt.damas(0.2, fly=1, s=.9), 420, 900); paste_c(c, rt.SHK, 820, 1250, .5)
    return c


def c2():
    c = rm.G_YEL.copy()
    paste_c(c, pill(["Мама: «купите майонез»", "И ВСЕ КУПИЛИ"], F("Black", 64), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 500)
    rm.table(c, 1100, 4, True); paste_c(c, rm.SHK, W / 2, 1380, .38)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2026-12-28_taxi2050_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2026-12-28_mayo_cover.jpg", quality=92); print("ok")
