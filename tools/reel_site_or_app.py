"""r1 04.12 (12:40): «Сайт или приложение?!» — ответ на вопрос из директа (диалог с ноутбуком), ~23 с.
Крючок: лицо героя в шоке + сообщение из директа → сайт = один визит (цены, адрес, контакты) →
приложение = клиент возвращается (запись, бонусы, Click, напоминания) → «не знаете — пришлите ТЗ, подскажем» →
«Отправь другу, который уже год выбирает: сайт или приложение». Usage: reel_site_or_app.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Нам написали в директ: «Мне нужен сайт или приложение?!» Все путают!", "O"),
        ("Сайт — когда клиент зашёл один раз: цены, адрес, контакты.", "L"),
        ("А приложение — когда он возвращается: запись, бонусы, Click, напоминания!", "O"),
        ("Не знаете, что нужно именно вам? Пришлите ТЗ — подскажем.", "L"),
        ("Отправь другу, который уже год выбирает: сайт или приложение!", "O")]
LINES = [(f"{VD}/a{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
YEL = (255, 236, 160); BLU = (60, 150, 255); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50)
G_RED = radial((16, 8, 14), (140, 30, 90), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((8, 10, 16), (20, 80, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((8, 12, 10), (20, 100, 60), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); WAVE = character("happy", "wave")

def dm(k):
    """Окно директа с входящим сообщением."""
    im = Image.new("RGBA", (860, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 329], 40, fill=(255, 255, 255, 250))
    d.ellipse([30, 30, 120, 120], fill=(230, 80, 160)); d.text((150, 38), "Новое сообщение", font=F("Bold", 34), fill=(20, 20, 24))
    d.text((150, 84), "Direct · только что", font=F("Medium", 26), fill=(140, 140, 150))
    d.rounded_rectangle([30, 150, 830, 300], 34, fill=(238, 238, 244))
    txt = "Мне нужен сайт или приложение?!"
    n = max(1, int(len(txt) * min(1, k)))
    d.text((60, 196), txt[:n], font=F("Bold", 42), fill=(20, 20, 24))
    return im

def browser():
    im = Image.new("RGBA", (820, 620), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 819, 619], 30, fill=(250, 250, 252))
    d.rounded_rectangle([0, 0, 819, 80], 30, fill=(225, 228, 236)); d.rectangle([0, 50, 819, 80], fill=(225, 228, 236))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([28 + i * 40, 26, 54 + i * 40, 52], fill=col)
    d.rounded_rectangle([160, 20, 780, 60], 20, fill=(255, 255, 255)); d.text((184, 24), "autoservice.uz", font=F("Medium", 28), fill=(110, 110, 120))
    d.text((50, 120), "Автосервис «Мотор»", font=F("Black", 46), fill=(20, 20, 24))
    for i, (lab, val) in enumerate([("Цены", "Замена масла — от 150 000"), ("Адрес", "Сергели, ул. Янги Сергели"), ("Телефон", "+998 .. ... .. ..")]):
        y = 220 + i * 120
        d.rounded_rectangle([40, y, 780, y + 100], 22, fill=(255, 255, 255), outline=(228, 228, 236), width=2)
        d.text((70, y + 14), lab, font=F("SemiBold", 26), fill=(150, 150, 160)); d.text((70, y + 48), val, font=F("Bold", 34), fill=(20, 20, 24))
    return im
BROWSER = browser()

def app_screen(k):
    im, d = phone_frame("Мотор · приложение", "клиент возвращается", accent=GRN)
    items = [("Запись", "Пт 17:00 · мастер Азиз", GRN), ("Бонусы", "+12 000 сум на счёте", ORG),
             ("Оплата", "Click · 150 000 сум ✓", BLU), ("Напоминание", "Через 5 000 км — масло", PUR)]
    for i, (lab, val, col) in enumerate(items):
        if k > i * .2: card(d, 40, 240 + i * 170, 540, 150, lab, val, col)
    return im

def s1(t, T):  # крючок
    c = G_RED.copy()
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Сайт или", "приложение?!"], F("Black", 104), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 380, pop(t / .3))
    paste_c(c, dm(t / (T * .6)), W / 2, 720, 1.0, min(1, t / .3))
    paste_c(c, SH, W / 2, 1210 + math.sin(t * 9) * 6, 0.55)
    return c

def s2(t, T):  # сайт
    c = G_BLU.copy()
    paste_c(c, pill(["САЙТ = зашёл 1 раз"], F("Black", 74), (255, 255, 255), BLU + (255,)), W / 2, 250, pop(t / .3))
    paste_c(c, BROWSER, W / 2, 730, 1.0, min(1, t / .3))
    paste_c(c, pill(["цены · адрес · контакты"], F("Bold", 50), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1120, pop((t - .4) / .3) if t > .4 else 0.01)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1360, 0.4)
    return c

def s3(t, T):  # приложение
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["ПРИЛОЖЕНИЕ =", "клиент возвращается"], F("Black", 70), (255, 255, 255), GRN + (255,), colors=[(255, 255, 255), YEL]), W / 2, 260, pop(t / .3))
    paste_c(c, app_screen(k * 1.3).crop((0, 0, 620, 960)), 400, 940, 0.9)
    paste_c(c, PH, 860, 1160 + math.sin(t * 8) * 6, 0.42)
    return c

def s4(t, T):  # не знаете — ТЗ
    c = DARK.copy()
    paste_c(c, pill(["Не знаете, что", "нужно именно вам?"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0)), W / 2, 330, pop(t / .3))
    if t > .6: paste_c(c, pill(["Пришлите ТЗ — подскажем"], F("Black", 62), (20, 20, 24), YEL + (255,)), W / 2, 590, pop((t - .6) / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1100, 0.75)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который год выбирает:", "сайт или приложение"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.52)
    if t > .5: paste_c(c, pill(["Exclusive Apps · пришлите ТЗ — сделаем"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1320, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1420, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/site_scenes", seed=373, frames=fr, tail=1.6)
