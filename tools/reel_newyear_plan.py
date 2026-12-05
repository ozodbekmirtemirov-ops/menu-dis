"""r2 05.12 (20:10, главный): «До Нового года 26 дней — а ничего не готово?!» (ситуация + витрина My Week), ~22 с.
Крючок: календарь «31 декабря · осталось 26 дней» + стикеры + герой в шоке → ноутбук: раскидаем в My Week по дням →
подарок маме / ёлка / концерт в школе / поздравить учителя → напоминания заранее, 31-го просто празднуешь →
«Отправь другу, который всё покупает 31 декабря». Снег падает (кодом). Usage: reel_newyear_plan.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys, random
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("До Нового года 26 дней — а у меня ничего не готово?!", "O"),
        ("Спокойно. Открываем My Week — и раскидаем всё по дням.", "L"),
        ("Подарок маме. Ёлка. Концерт в школе. И поздравить учителя!", "O"),
        ("И напоминание заранее. 31-го ты просто празднуешь.", "L"),
        ("Отправь другу, который всё покупает 31 декабря!", "O")]
LINES = [(f"{VD}/n{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
RED = (220, 50, 50); GRN = (52, 199, 89); YEL = (255, 236, 160); BLU = (60, 150, 255); PNK = (255, 120, 160); ORG = (255, 159, 10)
G_RED = radial((16, 8, 10), (160, 30, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((8, 10, 18), (30, 70, 160), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((8, 12, 10), (20, 110, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")
NOTES = [rk.sticky("Маме", (255, 230, 110), 9), rk.sticky("Ёлка", (180, 240, 170), -8),
         rk.sticky("Концерт", (170, 230, 255), 6), rk.sticky("Учителю", (255, 180, 200), -11)]
PLAN = [("Вс, 6 дек", "Подарок маме", PNK), ("Сб, 13 дек", "Ёлка", GRN),
        ("Пт, 25 дек", "Концерт в школе", BLU), ("Вт, 29 дек", "Поздравить учителя", ORG)]
random.seed(5)
FLAKES = [(random.uniform(0, W), random.uniform(0, H), random.uniform(3, 9), random.uniform(60, 160)) for _ in range(70)]

def snow(c, t):
    d = ImageDraw.Draw(c)
    for x, y, r, v in FLAKES:
        yy = (y + v * t) % H; xx = x + math.sin(t * 1.5 + y) * 20
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(255, 255, 255, 170))
    return c

def cal_card(n=26):
    im = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 439, 439], 50, fill=(255, 255, 255))
    d.rounded_rectangle([0, 0, 439, 120], 50, fill=RED); d.rectangle([0, 70, 439, 120], fill=RED)
    f = F("Black", 54); s = "31 ДЕКАБРЯ"; tw, th, oy = text_size(d, s, f); d.text((220 - tw / 2, 60 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    f = F("Black", 190); s = str(n); tw, th, oy = text_size(d, s, f); d.text((220 - tw / 2, 255 - th / 2 - oy), s, font=f, fill=(20, 20, 24))
    f = F("Bold", 36); s = "дней осталось"; tw, th, oy = text_size(d, s, f); d.text((220 - tw / 2, 385 - th / 2 - oy), s, font=f, fill=(140, 140, 150))
    return im

def ny_phone(n, checks=0):
    im, d = phone_frame("MY WEEK", "Декабрь · до Нового года")
    for i, (dy, s, col) in enumerate(PLAN[:n]):
        y = 240 + i * 180
        d.rounded_rectangle([40, y, 580, y + 160], 28, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.rounded_rectangle([62, y + 28, 72, y + 132], 5, fill=col)
        d.text((94, y + 26), dy, font=F("SemiBold", 28), fill=(150, 150, 160))
        d.text((94, y + 72), s, font=F("Bold", 36), fill=(20, 20, 24))
        done = checks > i
        d.ellipse([505, y + 55, 555, y + 105], fill=GRN if done else None, outline=GRN if done else (200, 200, 210), width=5)
        if done: d.line([(517, y + 82), (527, y + 93), (545, y + 69)], fill=(255, 255, 255), width=6)
    if n >= 4:
        d.rounded_rectangle([40, 1000, 580, 1100], 26, fill=(20, 20, 24))
        f = F("Bold", 32); s = "31 дек: празднуй! ✓" if checks >= 4 else "Напоминания: заранее"; tw, th, oy = text_size(d, s, f)
        d.text((310 - tw / 2, 1050 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im

def notif(a, b):
    im = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 199], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(96), 78, 100)
    d.text((150, 34), a, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((150, 86), b, font=F("Black", 44), fill=(20, 20, 24))
    return im

NPOS = [(220, 760), (860, 740), (230, 1000), (860, 990)]
def s1(t, T):  # крючок
    c = snow(G_RED.copy(), t); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["До Нового года 26 дней —", "а ничего не готово?!"], F("Black", 70), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 320, pop(t / .28))
    paste_c(c, cal_card(), W / 2, 760, 0.72, min(1, t / .3))
    for i, (x, y) in enumerate(NPOS):
        if t > .3 + i * .15: paste_c(c, NOTES[i], x, y + math.sin(t * 6 + i) * 8, 0.75 * pop((t - .3 - i * .15) / .25))
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.62)
    return c

def s2(t, T):  # ноутбук: My Week
    c = snow(DARK.copy(), t)
    paste_c(c, pill(["Раскидаем", "по дням"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 320, pop(t / .3))
    paste_c(c, rk.app_icon(170), W / 2, 600, pop((t - .3) / .3) if t > .3 else 0.001)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1150, 0.6)
    return c

def s3(t, T):  # план по дням
    c = snow(G_BLU.copy(), t); n = min(4, int(t / (T * .85) * 4) + 1)
    paste_c(c, ny_phone(n), 380, 860, 0.9)
    for i in range(n, 4): paste_c(c, NOTES[i], 880, 380 + (i - n) * 130, 0.55)
    paste_c(c, PH, 880, 1260, 0.42)
    return c

def s4(t, T):  # напоминания → празднуешь
    c = snow(G_GRN.copy(), t); k = t / T
    paste_c(c, ny_phone(4, checks=min(4, int(k * 6))), 380, 900, 0.82)
    paste_c(c, notif("My Week · 24 дек, 18:00", "Завтра концерт!"), W / 2, 250 - 40 * (1 - ease(t / .3)), 1, min(1, t / .3))
    if k > .6: paste_c(c, pill(["31-го —", "празднуешь!"], F("Black", 58), (20, 20, 24), YEL + (255,)), 860, 640, pop((k - .6) / .12))
    paste_c(c, UP, 880, 1250 + math.sin(t * 8) * 6, 0.42)
    return c

def s5(t, T):
    c = snow(DARK.copy(), t)
    paste_c(c, pill(["Отправь другу,", "который всё покупает", "31 декабря"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["My Week · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ny_scenes", seed=397, frames=fr, tail=1.3)
