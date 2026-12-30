"""Обложки 30.12: r1 «Робот Дед Мороз 2050», r2 «Мама: завтра уборка» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1230.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_robot_ded as rr
import reel_uborka as ru
OUT = sys.argv[1]


def c1():
    c = rr.G_NIGHT.copy(); rr.tx.city(c, 1.0)
    paste_c(c, pill(["Ташкент, 2050.", "ПОДАРКИ ПЕРЕПУТАНЫ"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rr.robot(1.0, .9), 360, 1100); paste_c(c, rr.granny_vr("happy", .55), 800, 1150)
    return c


def c2():
    c = ru.G_BLU.copy()
    paste_c(c, pill(["Мама: «Завтра уборка!»", "А В ЧАТЕ ТИШИНА"], F("Black", 68), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, ru.MOM_SLY, 360, 1150, .6); paste_c(c, ru.napoleon(.8), 800, 1000); paste_c(c, ru.SHK, 820, 1300, .34)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2026-12-30_robot_ded_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2026-12-30_uborka_cover.jpg", quality=92); print("ok")
