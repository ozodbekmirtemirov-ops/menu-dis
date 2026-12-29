"""Обложки 29.12: r1 «Дедушка сам вызвал такси», r2 «Батарея 1%» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1229.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_grandpa_taxi as rg
import reel_battery as rb
OUT = sys.argv[1]


def c1():
    c = rg.G_BLU.copy()
    paste_c(c, pill(["Дедушке 70.", "САМ ВЫЗВАЛ ТАКСИ"], F("Black", 72), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rg.grandpa("happy", .85), 400, 1080); paste_c(c, rg.ded_wink(300), 820, 1100)
    paste_c(c, rg.taxi(.55), 820, 800)
    return c


def c2():
    c = rb.G_NIGHT.copy()
    paste_c(c, pill(["23:58. Батарея 1%", "И ОНА ЗАГОВОРИЛА"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rb.battery(1, "panic", talk=True, s=.85), 420, 1100); paste_c(c, rb.SHK, 840, 1200, .4)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2026-12-29_grandpa_taxi_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2026-12-29_battery_cover.jpg", quality=92); print("ok")
