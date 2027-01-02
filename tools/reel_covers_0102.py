"""Обложки 02.01.2027: r1 «Ташкент 2050: робот и плов», r2 «Нас 8 — скинулись 5?!» (JPEG 1080x1920). Usage: reel_covers_0102.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_robot_plov as rp
import reel_skinulis as rs
from reel_granny_call import granny
OUT = sys.argv[1]


def c1():
    c = rp.G_NIGHT.copy(); rp.tx.city(c, 0.5)
    paste_c(c, pill(["Ташкент, 2050.", "РОБОТ СВАРИЛ ПЛОВ"], F("Black", 70), WHITE, (60, 40, 150, 255), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rp.chef(0.5), 360, 1060, .85); paste_c(c, granny("squint", .6, phone=False), 790, 1100); paste_c(c, rp.plov(.8), 560, 1380)
    return c


def c2():
    c = rs.G_RED.copy()
    paste_c(c, pill(["НАС 8 —", "СКИНУЛИСЬ 5?!"], F("Black", 96), WHITE, (140, 20, 40, 255), colors=[WHITE, YEL]), W / 2, 520)
    rs.grid(c, 2.0, y0=930)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2027-01-02_robot_plov_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2027-01-02_skinulis_cover.jpg", quality=92); print("ok")
