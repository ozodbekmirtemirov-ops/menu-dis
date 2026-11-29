"""r2 29.11 (20:10, главный, ВС): узнаваемая ситуация + витрина My Week «Воскресенье, 21:00. Завтра понедельник —
а что сдавать, не помню!» → ноутбук: «одна минута» → неделя по дням в My Week за 40 секунд + напоминания.
Аудитория: школьники/студенты Ташкента в воскресенье вечером. Повод переслать: «Отправь однокласснику, который в
понедельник всё забудет». Usage: reel_sunday_plan.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Воскресенье, 21:00. Завтра понедельник — а что сдавать, я не помню!", "O"),
        ("Без паники. Даю тебе одну минуту. Открывай My Week.", "L"),
        ("Понедельник — алгебра. Вторник — реферат. Среда — кружок. Пятница — контрольная!", "O"),
        ("Сорок секунд. Вся неделя по дням, а напоминания придут сами.", "L"),
        ("Отправь однокласснику, который в понедельник всё забудет!", "O")]
LINES = [(f"{VD}/w{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
NIGHT = vgrad((10, 12, 34), (34, 26, 74)).convert("RGBA")
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")
RED = (220, 50, 50); GRN = (52, 199, 89)
PLAN = [("Пн", "Алгебра: №212–215", (255, 190, 60)), ("Вт", "Реферат по истории", (60, 150, 255)),
        ("Ср", "Кружок 16:00", (255, 120, 160)), ("Пт", "Контрольная!", RED)]
DAYI = {"Пн": 0, "Вт": 1, "Ср": 2, "Пт": 4}

def timer(sec, col=(255, 255, 255), size=260):
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, size - 10, size - 10], outline=(255, 255, 255, 60), width=18)
    frac = max(0, min(1, sec / 60))
    d.arc([10, 10, size - 10, size - 10], -90, -90 + 360 * frac, fill=col, width=18)
    s = f"0:{int(sec):02d}" if sec < 60 else "1:00"
    f = F("Black", int(size * .27)); tw, th, oy = text_size(d, s, f)
    d.text((size / 2 - tw / 2, size / 2 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im

def week_phone(n, active=None):
    im, d = phone_frame("MY WEEK", "Неделя 30.11 – 06.12")
    for i, dy in enumerate(rk.DAYS):
        x = 54 + i * 74; act = i == active
        d.rounded_rectangle([x, 220, x + 62, 300], 20, fill=(20, 20, 24) if act else (234, 234, 240))
        f = F("SemiBold", 26); tw, th, oy = text_size(d, dy, f)
        d.text((x + 31 - tw / 2, 246 - oy), dy, font=f, fill=(255, 255, 255) if act else (90, 90, 100))
    for i, (dy, s, col) in enumerate(PLAN[:n]):
        y = 340 + i * 170
        d.rounded_rectangle([40, y, 580, y + 150], 28, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.rounded_rectangle([62, y + 26, 72, y + 124], 5, fill=col)
        d.text((94, y + 22), dy, font=F("SemiBold", 28), fill=(150, 150, 160))
        d.text((94, y + 66), s, font=F("Bold", 34), fill=(20, 20, 24))
        d.ellipse([500, y + 50, 550, y + 100], outline=(200, 200, 210), width=5)
    if n >= 4:
        d.rounded_rectangle([40, 1030, 580, 1110], 26, fill=(20, 20, 24))
        f = F("Bold", 30); s = "Напоминания включены"; tw, th, oy = text_size(d, s, f)
        d.text((310 - tw / 2, 1070 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im

def notif(a, b):
    im = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 199], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(96), 78, 100)
    d.text((150, 34), a, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((150, 86), b, font=F("Black", 44), fill=(20, 20, 24))
    return im

def s1(t, T):  # крючок
    c = NIGHT.copy()
    paste_c(c, pill(["ВС · 21:00"], F("Black", 110), (255, 236, 160), (0, 0, 0, 0)), W / 2, 240)
    sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["Завтра понедельник.", "А что сдавать?!"], F("Black", 76), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), (255, 236, 160)]), W / 2 + sh, 500, pop(t / .3))
    paste_c(c, rk.qmark(), 220, 860 + math.sin(t * 3) * 12, 0.45)
    paste_c(c, rk.qmark(), 880, 820 + math.sin(t * 3 + 1) * 12, 0.4)
    paste_c(c, SH, W / 2, 1180 + math.sin(t * 10) * 6, 0.68)
    return c

def s2(t, T):  # одна минута
    c = DARK.copy()
    paste_c(c, pill(["Одна минута"], F("Black", 84), (255, 255, 255), PUR + (255,)), W / 2, 260, pop(t / .3))
    paste_c(c, timer(60, GRN, 360), W / 2, 620, pop((t - .2) / .3) if t > .2 else 0)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1220, 0.55)
    return c

def s3(t, T):  # заполняем неделю
    c = BLUE.copy()
    n = min(4, int(t / (T * .85) * 4) + 1)
    paste_c(c, week_phone(n, DAYI[PLAN[n - 1][0]]), 380, 860, 0.9)
    paste_c(c, timer(max(20, 60 - t * 4.5), GRN, 220), 880, 330)
    paste_c(c, PH, 880, 1250, 0.42)
    return c

def s4(t, T):  # 40 секунд + напоминание
    c = BLUE.copy()
    paste_c(c, week_phone(4), 380, 900, 0.82)
    paste_c(c, timer(40, (255, 236, 160), 220), 880, 520)
    paste_c(c, pill(["40 сек!"], F("Black", 60), (20, 20, 24), (255, 236, 160, 255)), 880, 700, pop(t / .3))
    if t > T * .4: paste_c(c, notif("My Week · Пн 07:30", "Не забудь: алгебра!"), W / 2, 250 - 40 * (1 - ease((t - T * .4) / .3)), 1, min(1, (t - T * .4) / .3))
    paste_c(c, UP, 880, 1250 + math.sin(t * 8) * 6, 0.42)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь однокласснику,", "который в понедельник", "всё забудет"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), (255, 255, 255), (255, 236, 160)]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1000, 0.56)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1380, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03"], F("SemiBold", 38), (200, 200, 215), (0, 0, 0, 0)), W / 2, 1480, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/sun_scenes", seed=277, frames=fr, tail=1.4)
