"""Обложки 29.11 (JPEG 1080x1920, главное в центре 3:4). Usage: reel_covers_1129.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, pill, paste_c, radial, vgrad
from character_v2 import character
from reel_covers import bg, big, PUR

OUT = sys.argv[1]

def ep10():
    c = bg((150, 90, 30))
    paste_c(c, pill(["ФИНАЛ · СЕРИЯ 10"], F("Black", 54), (255, 255, 255), PUR + (255,), pad=(40, 20)), W / 2, 360)
    big(c, ["Что в", "конверте?!"], 600, 120)
    paste_c(c, pill(["Все загадки недели — разгаданы"], F("Black", 44), (255, 255, 255), (220, 50, 50, 255)), W / 2, 870)
    paste_c(c, character("happy", "up"), W / 2, 1260, 0.72)
    paste_c(c, pill(["Озодбек и My Week"], F("Bold", 48), (255, 236, 160), (0, 0, 0, 0)), W / 2, 1620)
    return c

def sunday():
    c = vgrad((10, 12, 34), (34, 26, 74)).convert("RGBA")
    paste_c(c, pill(["ВС · 21:00"], F("Black", 100), (255, 236, 160), (0, 0, 0, 0)), W / 2, 380)
    paste_c(c, pill(["Завтра понедельник.", "А что сдавать?!"], F("Black", 84), (255, 255, 255), (220, 50, 50, 255), colors=[(255, 255, 255), (255, 236, 160)]), W / 2, 620)
    paste_c(c, character("shock", "up"), W / 2, 1200, 0.68)
    paste_c(c, pill(["My Week · неделя за 1 минуту"], F("Black", 50), (255, 255, 255), PUR + (255,)), W / 2, 1600)
    return c

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("ep10", ep10), ("sunday_plan", sunday)]:
        fn().convert("RGB").save(f"{OUT}/2026-11-29_{name}_cover.jpg", quality=92)
    print("ok")
