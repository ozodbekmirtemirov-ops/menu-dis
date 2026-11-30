"""r1 30.11 (12:40, второй креатив — сериала больше нет): «Реакция ноутбука на странные заказы из директа», ~20 с.
Заказ №1 «приложение, которое делает домашку за меня» → НЕТ, но напомню в 17:00; заказ №2 «запись в барбершоп на
Чиланзаре без звонков» → БЕРЁМ: время, мастер, Click. Повод переслать: «Отправь другу с самой странной идеей приложения».
Голос Speko: Озодбек Dmitry, ноутбук cartesia. Usage: reel_weird_orders.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Нам прислали ЭТО в директ. Читаю!", "O"),
        ("Приложение, которое делает домашку за меня.", "O"),
        ("Нет. Но могу напомнить про неё в пять вечера.", "L"),
        ("А вот это: запись в барбершоп на Чиланзаре, без звонков.", "O"),
        ("Вот это берём! Время, мастер и оплата через Click.", "L"),
        ("Отправь другу с самой странной идеей приложения!", "O")]
LINES = [(f"{VD}/d{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
DARK = rk.DARK
PINK = radial((14, 8, 18), (120, 30, 110), cy=0.42, r=1000).convert("RGBA")
GLOW = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
RED = (230, 60, 70); GRN = (52, 199, 89); YEL = (255, 236, 160)
SH = character("shock", "phone"); NEU = character("neutral", "phone"); HP = character("happy", "up"); WAVE = character("happy", "wave")

def dm(user, text, n):  # пузырь сообщения из директа
    im = Image.new("RGBA", (900, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 379], 48, fill=(255, 255, 255))
    d.ellipse([36, 32, 116, 112], fill=(255, 120, 160)); d.text((58, 44), user[0].upper(), font=F("Black", 48), fill=(255, 255, 255))
    d.text((140, 36), user, font=F("Bold", 34), fill=(20, 20, 24))
    d.text((140, 80), "сообщение в директ", font=F("Medium", 26), fill=(150, 150, 160))
    d.rounded_rectangle([700, 40, 860, 96], 28, fill=PUR)
    f = F("Bold", 28); s = f"Заказ №{n}"; tw, th, oy = text_size(d, s, f); d.text((780 - tw / 2, 68 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    y = 150
    for ln in text: d.text((44, y), ln, font=F("Bold", 50), fill=(20, 20, 24)); y += 68
    return im

DM1 = dm("aziz_2012", ["Сделайте приложение,", "которое делает", "домашку ЗА МЕНЯ"], 1)
DM2 = dm("barber_chilonzor", ["Запись в барбершоп", "на Чиланзаре —", "без звонков"], 2)

def stamp(s, col):
    im = Image.new("RGBA", (520, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, 513, 213], 30, outline=col, width=14)
    f = F("Black", 120); tw, th, oy = text_size(d, s, f); d.text((260 - tw / 2, 110 - th / 2 - oy), s, font=f, fill=col)
    return im.rotate(-12, expand=True, resample=Image.BICUBIC)
NO = stamp("НЕТ", RED); YES = stamp("БЕРЁМ", GRN)

def notif(a, b):
    im = Image.new("RGBA", (900, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 899, 199], 40, fill=(255, 255, 255, 250))
    paste_c(im, rk.app_icon(96), 78, 100)
    d.text((150, 34), a, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((150, 86), b, font=F("Black", 44), fill=(20, 20, 24))
    return im

def barber_phone(k):
    im, d = phone_frame("Barber · Чиланзар", "запись онлайн")
    rows = [("Время", "Сегодня, 18:30", (60, 150, 255)), ("Мастер", "Азиз · фейд", (255, 159, 10)),
            ("Оплата", "Click · 80 000 сум", GRN)]
    for i, (a, v, col) in enumerate(rows):
        if k > i * .22: card(d, 40, 240 + i * 160, 540, 134, a, v, col)
    if k > .75:
        d.rounded_rectangle([40, 760, 580, 860], 30, fill=(20, 20, 24))
        f = F("Black", 38); s = "Записаться ✓"; tw, th, oy = text_size(d, s, f)
        d.text((310 - tw / 2, 810 - th / 2 - oy), s, font=f, fill=(120, 230, 140))
    return im

def s1(t, T):  # крючок
    c = PINK.copy()
    sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["Нам прислали", "ЭТО в директ"], F("Black", 104), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 380, pop(t / .3))
    paste_c(c, SH, W / 2, 1150 + math.sin(t * 10) * 6, 0.75)
    return c

def s2(t, T):  # заказ 1
    c = DARK.copy()
    paste_c(c, DM1, W / 2, 470 - 40 * (1 - ease(t / .3)), 1, min(1, t / .25))
    paste_c(c, NEU, 300, 1230, 0.55)
    paste_c(c, LAP[("wide", False)], 790, 1260, 0.55)
    return c

def s3(t, T):  # НЕТ + напоминание
    c = DARK.copy()
    paste_c(c, DM1, W / 2, 470, 1)
    paste_c(c, NO, W / 2, 470, pop(t / .25) * 1.0)
    if t > T * .45: paste_c(c, notif("My Week · 17:00", "Пора делать домашку!"), W / 2, 820 - 40 * (1 - ease((t - T * .45) / .3)), 1, min(1, (t - T * .45) / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1300, 0.6)
    return c

def s4(t, T):  # заказ 2
    c = DARK.copy()
    paste_c(c, DM2, W / 2, 470 - 40 * (1 - ease(t / .3)), 1, min(1, t / .25))
    paste_c(c, character("happy", "phone"), 300, 1230, 0.55)
    paste_c(c, LAP[("wide", False)], 790, 1260, 0.55)
    return c

def s5(t, T):  # БЕРЁМ + мокап
    c = GLOW.copy()
    paste_c(c, barber_phone(t / (T * .8)), 400, 900, 0.92)
    paste_c(c, YES, 820, 330, pop(t / .25) * 0.8)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 860, 1360, 0.42)
    return c

def s6(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу", "с самой странной", "идеей приложения"], F("Black", 84), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.55)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1330, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03"], F("SemiBold", 38), (200, 200, 215), (0, 0, 0, 0)), W / 2, 1430, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/weird_scenes", seed=283, frames=fr, tail=1.4)
