"""Обложки 14.12 (JPEG 1080x1920, главное в центре 3:4): r1 «Телефон в ремонте — 5-й день?!», r2 «Из 30 слушают 3?!». Usage: reel_covers_1214.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_repair import day_card, DAYS
from reel_school_listen import big_ratio
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def repair():
    c = bg((170, 40, 50))
    paste_c(c, pill(["Телефон в ремонте —", "«завтра» уже 5-й день?!"], F("Black", 64), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    for i in range(5): paste_c(c, day_card(DAYS[i], i + 1), 150 + i * 195, 780, 0.95)
    paste_c(c, character("shock", "up"), W / 2, 1220, 0.4)
    paste_c(c, pill(["Приложение для сервиса"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

def listen():
    c = bg((30, 110, 70))
    paste_c(c, pill(["Из 30 учеников", "слушают только 3?!"], F("Black", 70), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 470)
    paste_c(c, big_ratio(), W / 2, 780, 0.9)
    paste_c(c, character("shock", "up"), W / 2, 1220, 0.4)
    paste_c(c, pill(["My School · урок-игра по QR"], F("Black", 46), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1580)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    repair().convert("RGB").save(f"{OUT}/2026-12-14_repair_cover.jpg", quality=92)
    listen().convert("RGB").save(f"{OUT}/2026-12-14_listen_cover.jpg", quality=92)
    print("ok")
