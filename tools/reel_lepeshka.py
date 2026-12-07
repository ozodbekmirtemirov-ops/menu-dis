"""r2 07.12 (20:10): «Мама: „Купи лепёшку!“ — а я опять забыл?!» (семейная ситуация + витрина My Week), ~21 с.
Крючок: лицо героя в шоке + сообщение мамы → «3-й раз за неделю», мама вздыхает → «я же помнил утром» →
My Week: 18:30 по дороге домой — 2 лепёшки → напоминание → горячие лепёшки → «Отправь брату, который всегда забывает лепёшку».
Usage: reel_lepeshka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("n1", "Мама попросила купить лепёшку — а я опять забыл?!", "O"),
        ("n2", "Третий раз за неделю. Мама уже не спрашивает — она просто вздыхает.", "L"),
        ("n3", "Ну я же помнил! Утром…", "O"),
        ("n4", "Ставим в My Week: 18:30, по дороге домой — 2 лепёшки.", "L"),
        ("n5", "Пришло напоминание — и я взял даже горячие!", "O"),
        ("n6", "Отправь брату, который всегда забывает лепёшку!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50); BROWN = (196, 120, 50)
G_ORG = radial((16, 10, 6), (170, 90, 20), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((6, 8, 16), (30, 70, 150), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((10, 8, 16), (80, 40, 160), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (20, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); NEU = character("neutral", "phone")
HAP = character("happy", "up"); WAVE = character("happy", "wave")

def lepeshka(size=360, steam=0.0, t=0):
    im = Image.new("RGBA", (size, size + 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = 140
    d.ellipse([0, o, size - 1, o + size - 1], fill=(205, 140, 60))
    d.ellipse([size * .08, o + size * .08, size * .92, o + size * .92], fill=(226, 168, 84))
    d.ellipse([size * .3, o + size * .3, size * .7, o + size * .7], fill=(240, 205, 140))
    import random; r = random.Random(3)
    for _ in range(26):
        a = r.random() * 6.28; rr = size * (.1 + r.random() * .08)
        x, y = size / 2 + math.cos(a) * rr, o + size / 2 + math.sin(a) * rr
        d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=(60, 40, 30))
    for i in range(8):
        a = i / 8 * 6.28; x, y = size / 2 + math.cos(a) * size * .34, o + size / 2 + math.sin(a) * size * .34
        d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(190, 120, 45))
    if steam > 0:
        for j in range(3):
            x0 = size * (.3 + j * .2)
            pts = [(x0 + math.sin(t * 4 + j + k * .6) * 14, o - 10 - k * 18) for k in range(7)]
            d.line(pts, fill=(255, 255, 255, int(200 * steam)), width=10, joint="curve")
    return im

def msg(text, who="Мама", t_str="08:05"):
    im = Image.new("RGBA", (860, 210), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 209], 40, fill=(255, 255, 255, 250))
    d.ellipse([28, 45, 148, 165], fill=(255, 120, 150))
    tw, th, oy = text_size(d, "М", F("Black", 60)); d.text((88 - tw / 2, 105 - th / 2 - oy), "М", font=F("Black", 60), fill=(255, 255, 255))
    d.text((176, 36), f"{who} · {t_str}", font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((176, 88), text, font=F("Bold", 46), fill=(20, 20, 24))
    return im

def week_phone(k, done=False):
    im, d = phone_frame("My Week", "понедельник, 7 декабря")
    rows = [("08:00", "Школа", (60, 150, 255)), ("15:00", "Домашка", PUR), ("18:30", "Купить 2 лепёшки", ORG), ("20:00", "Футбол", GRN)]
    for i, (tm, name, col) in enumerate(rows):
        if i != 2 or k > .3:
            y = 230 + i * 170
            card(d, 44, y, 532, 140, tm, ("✓ " if done and i == 2 else "") + name, col=col)
    return im

def notif():
    im = Image.new("RGBA", (900, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 189], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(100), 78, 95)
    d.text((156, 34), "My Week · 18:30", font=F("SemiBold", 28), fill=(140, 140, 150))
    d.text((156, 84), "По дороге домой: купи 2 лепёшки!", font=F("Bold", 38), fill=(20, 20, 24))
    return im

def s1(t, T):  # крючок
    c = G_ORG.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Мама: «Купи лепёшку!» —", "а я опять забыл?!"], F("Black", 62), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 300, pop(t / .28))
    if t > .3: paste_c(c, msg("Не забудь лепёшку!"), W / 2, 560, 1, min(1, (t - .3) / .2))
    paste_c(c, lepeshka(300), 790, 1010, 0.9, pop((t - .5) / .2) if t > .5 else 0)
    paste_c(c, SH, 330, 1180 + math.sin(t * 10) * 6, 0.62)
    return c

def s2(t, T):  # 3-й раз за неделю
    c = DARK.copy(); k = t / T
    for i, dname in enumerate(["Пн", "Ср", "Пт"]):
        if k > i * .18:
            paste_c(c, pill([f"{dname}  ✗ забыл"], F("Black", 56), (255, 255, 255), RED + (255,), pad=(34, 16)), W / 2, 300 + i * 130, pop((k - i * .18) / .1))
    if k > .6: paste_c(c, pill(["*вздох мамы*"], F("Black", 60), (20, 20, 24), YEL + (255,)), W / 2, 740, pop((k - .6) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1260, 0.55)
    return c

def s3(t, T):  # я же помнил утром
    c = G_BLU.copy()
    paste_c(c, pill(["08:00 — помнил", "18:30 — ???"], F("Black", 66), (255, 255, 255), (0, 0, 0, 0), colors=[GRN, RED]), W / 2, 380, pop(t / .25))
    paste_c(c, SAD, W / 2, 1100 + math.sin(t * 3) * 4, 0.64)
    return c

def s4(t, T):  # My Week
    c = G_PUR.copy(); k = t / T
    paste_c(c, week_phone(k), 370, 880, 0.92, pop(t / .25))
    if k > .4: paste_c(c, pill(["18:30", "2 лепёшки"], F("Black", 56), (20, 20, 24), YEL + (255,)), 860, 520, pop((k - .4) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 860, 1250, 0.4)
    return c

def s5(t, T):  # напоминание → горячие
    c = G_GRN.copy(); k = t / T
    paste_c(c, notif(), W / 2, 300 + (1 - ease(min(1, t / .4))) * -200, 1, min(1, t / .3))
    paste_c(c, lepeshka(320, steam=1, t=t), 300, 820, 1, pop((k - .3) / .15) if k > .3 else 0)
    paste_c(c, lepeshka(320, steam=1, t=t + 1), 560, 860, 0.9, pop((k - .4) / .15) if k > .4 else 0)
    paste_c(c, HAP, 840, 1160, 0.55)
    if k > .55: paste_c(c, pill(["Даже горячие!"], F("Black", 60), (20, 20, 24), YEL + (255,)), W / 2, 1450, pop((k - .55) / .1))
    return c

def s6(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь брату,", "который всегда", "забывает лепёшку"], F("Black", 70), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/lepeshka_scenes", seed=433, frames=fr, tail=1.3)
