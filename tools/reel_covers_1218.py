"""Обложки 18.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Барбер», r2 «Родительский чат». Usage: reel_covers_1218.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_barber import G_SHOP, chair, pole, booking, SHK
from reel_parentchat import G_BLU, badge, MOMS
sys.argv = _argv

def bb():
    c = G_SHOP.copy()
    paste_c(c, pill(["5 клиентов не пришли.", "Сколько потерял?"], F("Black", 76), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 430)
    for i in range(3): paste_c(c, booking(i, 1), 620, 700 + i * 108)
    paste_c(c, pole(0.3), 140, 880, 0.8); paste_c(c, chair(.7), 300, 1250); paste_c(c, SHK, 760, 1300, 0.4)
    paste_c(c, pill(["А / Б / В ?"], F("Black", 64), INK, YEL + (255,)), 760, 1560)
    return c

def pc():
    c = G_BLU.copy()
    paste_c(c, pill(["312 сообщений —", "а когда утренник?!"], F("Black", 90), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 430)
    paste_c(c, badge(312), W / 2, 680)
    paste_c(c, SHK, W / 2, 1060, 0.5)
    for i in range(4): paste_c(c, MOMS["wow"][i], 170 + i * 247, 1420, 0.9)
    return c

if __name__ == "__main__":
    bb().convert("RGB").save(f"{OUT}/2026-12-18_barber_cover.jpg", quality=92)
    pc().convert("RGB").save(f"{OUT}/2026-12-18_parentchat_cover.jpg", quality=92); print("ok")
