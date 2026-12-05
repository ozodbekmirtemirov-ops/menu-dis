"""r1 05.12 (12:40): POV «Одна маленькая правка — в 23:59?!» (диалог с ноутбуком), ~22 с.
Крючок: лицо героя в шоке + сообщение клиента в 23:59 → ноутбук читает: кнопку побольше / цвет / И МАГАЗИН → герой спокойно:
кнопка и цвет — правки, магазин — новая функция → ноутбук: поэтому сначала ТЗ, всё видно заранее, правки по ТЗ →
«Отправь другу, которому „одну маленькую правку“ присылают в полночь». Usage: reel_tiny_fix.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("«Одна маленькая правка» — в 23:59?!", "O"),
        ("Кнопку побольше. Цвет другой. И… добавить магазин?!", "L"),
        ("Спокойно. Кнопка и цвет — это правки. А магазин — новая функция.", "O"),
        ("Поэтому сначала ТЗ: всё, что входит, видно заранее. Правки — по ТЗ, без сюрпризов.", "L"),
        ("Отправь другу, которому «одну маленькую правку» присылают в полночь!", "O")]
LINES = [(f"{VD}/e{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50)
G_RED = radial((16, 8, 10), (150, 30, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((8, 10, 16), (20, 80, 150), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((10, 8, 16), (80, 40, 160), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); NEU = character("neutral", "down"); HAP = character("happy", "up"); WAVE = character("happy", "wave")

def bubble(text, sub="Клиент · 23:59", w=820):
    im = Image.new("RGBA", (w, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 189], 40, fill=(255, 255, 255, 250))
    d.ellipse([28, 28, 108, 108], fill=(60, 150, 255))
    f = F("Black", 40); tw, th, oy = text_size(d, "К", f); d.text((68 - tw / 2, 68 - th / 2 - oy), "К", font=f, fill=(255, 255, 255))
    d.text((134, 30), sub, font=F("SemiBold", 28), fill=(140, 140, 150))
    d.text((134, 82), text, font=F("Bold", 44), fill=(20, 20, 24))
    return im

def clock():
    im = Image.new("RGBA", (420, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 419, 169], 40, fill=(20, 20, 24, 240))
    f = F("Black", 110); tw, th, oy = text_size(d, "23:59", f); d.text((210 - tw / 2, 85 - th / 2 - oy), "23:59", font=f, fill=RED)
    return im

def col_card(title, items, col, mark):
    im = Image.new("RGBA", (440, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 439, 419], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([0, 0, 439, 110], 40, fill=col); d.rectangle([0, 70, 439, 110], fill=col)
    f = F("Black", 44); tw, th, oy = text_size(d, title, f); d.text((220 - tw / 2, 55 - th / 2 - oy), title, font=f, fill=(255, 255, 255))
    for i, s in enumerate(items):
        y = 150 + i * 90
        d.text((40, y), mark, font=F("Black", 44), fill=col); d.text((100, y + 2), s, font=F("Bold", 42), fill=(20, 20, 24))
    return im

def tz_doc(k):
    im = Image.new("RGBA", (620, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 619, 639], 40, fill=(255, 255, 255, 250))
    d.text((44, 36), "ТЗ", font=F("Black", 70), fill=PUR)
    d.text((150, 58), "что входит в проект", font=F("SemiBold", 30), fill=(140, 140, 150))
    rows = ["Экраны", "Кнопки и цвета", "Функции", "Что входит в правки"]
    for i, s in enumerate(rows):
        y = 170 + i * 110; on = k > (i + 1) / (len(rows) + 1)
        d.rounded_rectangle([40, y, 580, y + 90], 26, fill=(244, 244, 248))
        d.ellipse([60, y + 22, 106, y + 68], fill=GRN if on else None, outline=GRN if on else (200, 200, 210), width=5)
        if on: d.line([(71, y + 46), (81, y + 57), (97, y + 34)], fill=(255, 255, 255), width=6)
        d.text((130, y + 22), s, font=F("Bold", 38), fill=(20, 20, 24))
    return im

def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["«Одна маленькая", "правка» — в 23:59?!"], F("Black", 84), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 330, pop(t / .28))
    if t > .25: paste_c(c, bubble("Одна маленькая правка :)"), W / 2, 620, 1, min(1, (t - .25) / .25))
    paste_c(c, clock(), 860, 880, 0.8, min(1, t / .4))
    paste_c(c, SH, W / 2, 1230 + math.sin(t * 10) * 6, 0.62)
    return c

MSGS = ["Кнопку побольше", "Цвет другой", "И добавить МАГАЗИН"]
def s2(t, T):  # ноутбук читает правки
    c = DARK.copy(); k = t / T
    for i, m in enumerate(MSGS):
        a = .05 + i * .26
        if k > a:
            sh = math.sin(t * 40) * 8 if i == 2 and k < a + .15 else 0
            paste_c(c, bubble(m, f"Клиент · 23:5{9 if i < 2 else 9}"), W / 2 + sh, 260 + i * 210, 1, min(1, (k - a) / .08))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1270, 0.62)
    return c

def s3(t, T):  # правки vs новая функция
    c = G_BLU.copy()
    paste_c(c, col_card("Правки", ["кнопка", "цвет"], GRN + (255,), "✓"), 290, 520, 0.95, pop(t / .3))
    if t > T * .45: paste_c(c, col_card("Новая функция", ["магазин"], ORG + (255,), "+"), 790, 520, 0.95, pop((t - T * .45) / .3))
    paste_c(c, NEU, W / 2, 1200, 0.6)
    return c

def s4(t, T):  # сначала ТЗ
    c = G_PUR.copy(); k = t / T
    paste_c(c, tz_doc(k * 1.2), 380, 700, 0.95)
    steps = ["ТЗ", "Дизайн", "Правки", "Готово"]
    for i, s in enumerate(steps):
        if k > .55 + i * .08: paste_c(c, pill([s], F("Black", 44), (20, 20, 24), (255, 255, 255, 255) if i < 3 else YEL + (255,), pad=(30, 16)), 165 + i * 250, 1180, pop((k - .55 - i * .08) / .08))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 880, 620, 0.42)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "которому «одну правку»", "присылают в полночь"], F("Black", 72), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/fix_scenes", seed=389, frames=fr, tail=1.3)
