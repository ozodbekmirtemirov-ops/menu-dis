"""Обложки 30.11 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1130.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c, radial, vgrad
from character_v2 import character
from reel_covers import bg, big, PUR
OUT = sys.argv[1]
_argv = sys.argv; sys.argv = [_argv[0], '', '']  # модули рилсов читают voice_dir/out из argv
from reel_weird_orders import NO, DM1
from reel_iphone_capital import PH15
sys.argv = _argv
RED = (220, 50, 50, 255); YEL = (255, 236, 160)

def weird():
    c = bg((120, 30, 110))
    big(c, ["Нам прислали", "ЭТО в директ"], 430, 104)
    paste_c(c, DM1, W / 2, 790, 0.85)
    paste_c(c, NO, W / 2, 790, 0.85)
    paste_c(c, character("shock", "phone"), W / 2, 1330, 0.6)
    paste_c(c, pill(["Странные заказы приложений"], F("Black", 48), (255, 255, 255), PUR + (255,)), W / 2, 1640)
    return c

def iphone():
    c = bg((20, 110, 60))
    paste_c(c, pill(["iPhone за 15 млн.", "Через год — ?!"], F("Black", 100), (255, 255, 255), RED, colors=[(255, 255, 255), YEL]), W / 2, 480)
    paste_c(c, PH15, 760, 1080, 0.85)
    paste_c(c, character("shock", "phone"), 320, 1180, 0.62)
    paste_c(c, pill(["А) 12   Б) 10   В) 8 млн"], F("Black", 54), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1560)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("weird_orders", weird), ("iphone_capital", iphone)]:
        fn().convert("RGB").save(f"{OUT}/2026-11-30_{name}_cover.jpg", quality=92)
    print("ok")
