"""r2 02.12 (20:10, главный): студенты + витрина My Week «4 дедлайна в одну пятницу?!» ~21 с.
ДО: 4 стикера на пятнице, герой в шоке → ноутбук: «до пятницы 4 дня, раскидаем в My Week» → Пн реферат / Вт презентация /
Ср курсовая / Чт день рождения подруги → напоминания за день → ПТ всё сдано → «Отправь одногруппнику, который всё делает
в последнюю ночь». Usage: reel_deadlines.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Четыре дедлайна в одну пятницу?! Я студент, а не робот!", "O"),
        ("Спокойно. До пятницы четыре дня. Раскидаем всё в My Week.", "L"),
        ("Понедельник — реферат. Вторник — презентация. Среда — курсовая. А в четверг — день рождения подруги!", "O"),
        ("И напоминание за день до каждого. В пятницу ты просто сдаёшь.", "L"),
        ("Отправь одногруппнику, который всё делает в последнюю ночь!", "O")]
LINES = [(f"{VD}/d{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
RED = (220, 50, 50); GRN = (52, 199, 89); YEL = (255, 236, 160)
PANIC = radial((20, 8, 8), (150, 30, 40), cy=0.42, r=1000).convert("RGBA")
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
GREEN = radial((8, 12, 10), (20, 100, 60), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")
NOTES = [rk.sticky("Реферат", (255, 230, 110), 9), rk.sticky("Презентация", (170, 230, 255), -8),
         rk.sticky("Курсовая", (255, 180, 200), 5), rk.sticky("ДР подруги", (180, 240, 170), -12)]
PLAN = [("Пн", "Реферат", (255, 190, 60)), ("Вт", "Презентация", (60, 150, 255)),
        ("Ср", "Курсовая", (255, 120, 160)), ("Чт", "ДР подруги", GRN)]

def fri_card():
    im = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 419, 419], 50, fill=(255, 255, 255))
    d.rounded_rectangle([0, 0, 419, 120], 50, fill=RED); d.rectangle([0, 70, 419, 120], fill=RED)
    f = F("Black", 64); tw, th, oy = text_size(d, "ПЯТНИЦА", f); d.text((210 - tw / 2, 60 - th / 2 - oy), "ПЯТНИЦА", font=f, fill=(255, 255, 255))
    f = F("Black", 200); tw, th, oy = text_size(d, "4", f); d.text((210 - tw / 2, 270 - th / 2 - oy), "4", font=f, fill=(20, 20, 24))
    return im

def week_phone(n, checks=0):
    im, d = phone_frame("MY WEEK", "Неделя 07.12 – 13.12")
    for i, dy in enumerate(rk.DAYS):
        x = 54 + i * 74; act = i == (min(n, 4) - 1 if n else -1) or (n >= 5 and i == 4)
        d.rounded_rectangle([x, 220, x + 62, 300], 20, fill=(20, 20, 24) if act else (234, 234, 240))
        f = F("SemiBold", 26); tw, th, oy = text_size(d, dy, f)
        d.text((x + 31 - tw / 2, 246 - oy), dy, font=f, fill=(255, 255, 255) if act else (90, 90, 100))
    for i, (dy, s, col) in enumerate(PLAN[:n]):
        y = 340 + i * 170
        d.rounded_rectangle([40, y, 580, y + 150], 28, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.rounded_rectangle([62, y + 26, 72, y + 124], 5, fill=col)
        d.text((94, y + 22), dy, font=F("SemiBold", 28), fill=(150, 150, 160))
        d.text((94, y + 66), s, font=F("Bold", 34), fill=(20, 20, 24))
        done = checks > i
        d.ellipse([500, y + 50, 550, y + 100], fill=GRN if done else None, outline=GRN if done else (200, 200, 210), width=5)
        if done: d.line([(512, y + 77), (522, y + 88), (540, y + 64)], fill=(255, 255, 255), width=6)
    if n >= 4:
        d.rounded_rectangle([40, 1030, 580, 1110], 26, fill=(20, 20, 24))
        f = F("Bold", 30); s = "Пт: всё сдано ✓" if checks >= 4 else "Напоминания: за день"; tw, th, oy = text_size(d, s, f)
        d.text((310 - tw / 2, 1070 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im

def notif(a, b):
    im = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 199], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(96), 78, 100)
    d.text((150, 34), a, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((150, 86), b, font=F("Black", 44), fill=(20, 20, 24))
    return im

NPOS = [(230, 760), (850, 740), (240, 1000), (860, 990)]
def s1(t, T):  # крючок
    c = PANIC.copy()
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["4 дедлайна", "в одну пятницу?!"], F("Black", 90), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 320, pop(t / .28))
    paste_c(c, fri_card(), W / 2, 760, 0.7, min(1, t / .3))
    for i, (x, y) in enumerate(NPOS):
        if t > .3 + i * .15: paste_c(c, NOTES[i], x, y + math.sin(t * 6 + i) * 8, 0.8 * pop((t - .3 - i * .15) / .25))
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.62)
    return c

def s2(t, T):  # до пятницы 4 дня
    c = DARK.copy()
    paste_c(c, pill(["До пятницы —", "4 дня"], F("Black", 90), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 320, pop(t / .3))
    for i, dy in enumerate(["Пн", "Вт", "Ср", "Чт"]):
        if t > .3 + i * .15: paste_c(c, pill([dy], F("Black", 60), (20, 20, 24), (255, 255, 255, 255), pad=(34, 18)), 210 + i * 220, 620, pop((t - .3 - i * .15) / .25))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1150, 0.6)
    return c

def s3(t, T):  # раскидываем по дням
    c = BLUE.copy(); n = min(4, int(t / (T * .85) * 4) + 1)
    paste_c(c, week_phone(n), 380, 860, 0.9)
    for i in range(n, 4): paste_c(c, NOTES[i], 880, 380 + (i - n) * 120, 0.55)
    paste_c(c, PH, 880, 1260, 0.42)
    return c

def s4(t, T):  # напоминания → пятница всё сдано
    c = GREEN.copy(); k = t / T
    paste_c(c, week_phone(4, checks=min(4, int(k * 6))), 380, 900, 0.82)
    paste_c(c, notif("My Week · Вт 19:00", "Завтра: курсовая!"), W / 2, 250 - 40 * (1 - ease(t / .3)), 1, min(1, t / .3))
    if k > .6: paste_c(c, pill(["ПТ: всё", "сдано!"], F("Black", 60), (20, 20, 24), YEL + (255,)), 870, 640, pop((k - .6) / .12))
    paste_c(c, UP, 880, 1250 + math.sin(t * 8) * 6, 0.42)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь одногруппнику,", "который всё делает", "в последнюю ночь"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["My Week · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/dl_scenes", seed=337, frames=fr, tail=1.3)
