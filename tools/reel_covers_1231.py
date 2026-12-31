"""Обложки 31.12: r1 «Соседка: стол на 8», r2 «23:55. Где пульт?!» (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1231.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_neighbor as rn
import reel_pult as rp
OUT = sys.argv[1]


def c1():
    c = rn.G_NIGHT.copy()
    paste_c(c, pill(["Стол на восьмерых.", "А БАБУШКА ОДНА"], F("Black", 70), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rn.GR["wait"], W / 2, 960, .55); paste_c(c, rn.table(0, .95), W / 2, 1240); paste_c(c, rn.plov(.7), 860, 760)
    return c


def c2():
    c = rp.G_RED.copy()
    paste_c(c, pill(["23:55. До курантов 5 минут.", "А ПУЛЬТ ПРОПАЛ!"], F("Black", 62), WHITE, (130, 20, 30, 255), colors=[WHITE, YEL]), W / 2, 520)
    paste_c(c, rp.clock("23:55", YEL, .7), W / 2, 720); paste_c(c, rp.tv(False), 380, 1100, .75); paste_c(c, rp.SHK, 860, 1250, .4)
    return c


if __name__ == "__main__":
    c1().convert("RGB").save(f"{OUT}/2026-12-31_neighbor_cover.jpg", quality=92)
    c2().convert("RGB").save(f"{OUT}/2026-12-31_pult_cover.jpg", quality=92); print("ok")
