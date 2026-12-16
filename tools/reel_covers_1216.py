"""Обложки 16.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Залог», r2 «Гап». Usage: reel_covers_1216.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_covers import bg
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_deposit import sofa
from reel_gap import ring, money
sys.argv = _argv

def dp():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Залог 3 000 000 —", "не отдают?!"], F("Black", 86), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 440)
    paste_c(c, character("shock", "up"), W / 2, 920, 0.64); paste_c(c, sofa(True, 720), W / 2, 1380)
    paste_c(c, pill(["Кто порвал диван?"], F("Black", 50), INK, WHITE + (255,)), W / 2, 1610)
    return c

def gp():
    c = bg((160, 44, 104))
    paste_c(c, pill(["Мамин гап: 10 млн —", "чья очередь?!"], F("Black", 80), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 440)
    ring(c, 9, "wow", cy=1060, ry=320); paste_c(c, money(340), W / 2, 1050)
    paste_c(c, pill(["Navbat kimniki?"], F("Black", 50), INK, WHITE + (255,)), W / 2, 1610)
    return c

if __name__ == "__main__":
    dp().convert("RGB").save(f"{OUT}/2026-12-16_deposit_cover.jpg", quality=92)
    gp().convert("RGB").save(f"{OUT}/2026-12-16_gap_cover.jpg", quality=92); print("ok")
