"""Обложки 01.12 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1201.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c
from character_v2 import character
from reel_covers import bg, big, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']
from reel_tz_to_app import tz_doc
from school_game_ui import qr
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def tz():
    c = bg((90, 40, 160))
    paste_c(c, pill(["Из этого ТЗ —", "приложение?!"], F("Black", 100), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, tz_doc(5), 650, 1030, 0.75)
    paste_c(c, character("shock", "phone"), 250, 1200, 0.55)
    paste_c(c, pill(["Репетитор · Юнусабад"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

def phones():
    c = bg((20, 110, 70))
    paste_c(c, pill(["Учитель:", "«Достаньте телефоны!»"], F("Black", 70), (255, 255, 255), RED, colors=[YEL, (255, 255, 255)]), W / 2, 480)
    paste_c(c, qr(380, seed=41), 720, 1040, 0.8)
    paste_c(c, character("shock", "up"), 300, 1120, 0.55)
    paste_c(c, pill(["My School · урок-игра по QR"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("tz_to_app", tz), ("school_phones", phones)]:
        fn().convert("RGB").save(f"{OUT}/2026-12-01_{name}_cover.jpg", quality=92)
    print("ok")
