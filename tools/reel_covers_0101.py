"""Обложки 01.01.2027: r1 «Последний выживший», r2 «Кто потратил все деньги?!» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_0101.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_survivor as rs
import reel_papa_money as pm
OUT = sys.argv[1]


def c1():
    c = rs.G_DAWN.copy()
    paste_c(c, pill(["1 января. Все спят.", "Я — ПОСЛЕДНИЙ ВЫЖИВШИЙ"], F("Black", 60), WHITE, (40, 60, 120, 255), colors=[WHITE, YEL]), W / 2, 500)
    paste_c(c, rs.family_sofa(.3), W / 2, 1020); paste_c(c, rs.SHK, 860, 1420, .32)
    return c


def c2():
    c = pm.G_RED.copy()
    paste_c(c, pill(["Папа: «Кто потратил", "ВСЕ ДЕНЬГИ?!»"], F("Black", 70), WHITE, (130, 20, 30, 255), colors=[WHITE, YEL]), W / 2, 500)
    paste_c(c, pm.papa("angry"), 380, 1020, .9); paste_c(c, pm.SHK, 840, 1240, .4)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2027-01-01_survivor_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2027-01-01_papa_money_cover.jpg", quality=92); print("ok")
