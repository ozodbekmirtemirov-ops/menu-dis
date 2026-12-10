"""r1 10.12 (12:40): «Два тоя в одну субботу?!» — до/после для малого бизнеса (тойхона), диалог с ноутбуком, ~23 с.
Тетрадка тойханы: на СБ 19.12 записаны две семьи, обе с предоплатой → приложение: календарь зала (занято = красное),
бронь + предоплата Click, напоминание за неделю → «Отправь другу, у которого тойхона, а брони — в тетрадке».
Usage: reel_toyxona.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("e1", "Два тоя в одну субботу?! В одном зале?!", "O"),
        ("e2", "В тетрадке тойханы на 19 декабря записаны две семьи. И обе внесли предоплату.", "L"),
        ("e3", "Делаем приложение: календарь зала — занятая дата сразу красная.", "O"),
        ("e4", "Бронь с предоплатой через Click, напоминание семье за неделю. Двойной брони больше нет.", "L"),
        ("e5", "Отправь другу, у которого тойхона, а брони — в тетрадке!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); GOLD = (230, 190, 40); BLU = (60, 150, 255)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_GOLD = radial((14, 10, 6), (150, 100, 20), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); WAVE = character("happy", "wave")


def notebook(k=1.0, circle=0.0, w=960):
    """Страница тетради тойханы: две записи на одну дату."""
    h = 560; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(250, 246, 232))
    for y in range(120, h, 70): d.line([(30, y), (w - 30, y)], fill=(190, 210, 235), width=3)
    d.line([(110, 0), (110, h)], fill=(235, 150, 150), width=4)
    d.text((140, 36), "Брони · декабрь", font=F("Bold", 42), fill=(60, 60, 90))
    rows = [("12.12 СБ", "Алимовы · 200 чел.", False), ("19.12 СБ", "Каримовы · 300 · оплачено", True),
            ("19.12 СБ", "Рахимовы · 250 · оплачено", True), ("20.12 ВС", "свободно", False)]
    n = max(1, int(k * len(rows) + .99))
    for i, (dt, who, hot) in enumerate(rows[:n]):
        y = 140 + i * 100
        d.text((130, y), dt, font=F("Bold", 38), fill=(200, 40, 40) if hot and circle > 0 else (40, 40, 70))
        d.text((360, y), who, font=F("Medium", 36), fill=(40, 40, 70))
    if circle > 0:
        a = 360 * min(1, circle)
        d.arc([100, 220, 360, 440], -90, -90 + a, fill=RED, width=9)
    return im


def calendar(sel=None, w=620):
    """Календарь зала (декабрь 2026, 1-е — вторник): занятые даты красные."""
    im, d = phone_frame("Зал «Навруз»", "Декабрь 2026 · свободные даты", accent=GOLD)
    busy = {5, 6, 12, 13, 19, 26}
    x0, y0, cw = 54, 250, 74
    for j, dn in enumerate(["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]):
        d.text((x0 + j * cw + 10, y0), dn, font=F("SemiBold", 26), fill=(150, 150, 160))
    for day in range(1, 32):
        idx = day + 0  # 1 декабря 2026 — вторник (col 1)
        col, row = idx % 7, idx // 7
        x, y = x0 + col * cw, y0 + 56 + row * 84
        fill = (255, 225, 225) if day in busy else (225, 245, 230)
        tc = RED if day in busy else (30, 140, 60)
        if sel == day: fill, tc = RED, (255, 255, 255)
        d.rounded_rectangle([x, y, x + 64, y + 70], 16, fill=fill)
        tw, th, oy = text_size(d, str(day), F("Bold", 30)); d.text((x + 32 - tw / 2, y + 35 - th / 2 - oy), str(day), font=F("Bold", 30), fill=tc)
    card(d, 40, 820, 540, 130, "Суббота, 19 декабря", "Занято · Каримовы", col=RED, vcol=RED)
    d.rounded_rectangle([40, 980, 580, 1090], 30, fill=(235, 235, 240))
    d.text((70, 1012), "Двойная бронь: невозможно", font=F("Bold", 32), fill=(120, 120, 130))
    return im


def booking():
    im, d = phone_frame("Бронь зала", "Воскресенье, 20 декабря", accent=GOLD)
    card(d, 40, 240, 540, 130, "Дата", "ВС 20.12 · свободно", col=GRN, vcol=(30, 140, 60))
    card(d, 40, 390, 540, 130, "Гостей", "250 человек", col=BLU)
    card(d, 40, 540, 540, 130, "Предоплата", "через Click", col=(0, 160, 230))
    d.rounded_rectangle([40, 700, 580, 810], 40, fill=PUR)
    tw, th, oy = text_size(d, "Забронировать", F("Black", 40)); d.text((310 - tw / 2, 755 - th / 2 - oy), "Забронировать", font=F("Black", 40), fill=(255, 255, 255))
    return im


def notif(text, sub, w=900):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 34, 138, 146], 28, fill=GOLD)
    tw, th, oy = text_size(d, "T", F("Black", 60)); d.text((82 - tw / 2, 90 - th / 2 - oy), "T", font=F("Black", 60), fill=(255, 255, 255))
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 80), text, font=F("Bold", 42), fill=(20, 20, 24))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Два тоя", "в одну субботу?!"], F("Black", 100), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 300, pop(t / .28))
    paste_c(c, notebook(1, circle=min(1, t / T * 1.4)), W / 2, 760, 0.9, min(1, t / .25))
    paste_c(c, SH, W / 2, 1310 + math.sin(t * 10) * 6, 0.5)
    return c


def s2(t, T):  # ноутбук: тетрадка
    c = G_GOLD.copy(); k = t / T
    paste_c(c, pill(["19.12 — две семьи.", "Обе с предоплатой"], F("Black", 70), (20, 20, 24), YEL + (255,), colors=[(20, 20, 24), RED]), W / 2, 270, pop(t / .25))
    paste_c(c, notebook(min(1, k / .5), circle=max(0, (k - .5) / .3)), W / 2, 720, 0.95)
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1320, 0.42)
    return c


def s3(t, T):  # календарь зала
    c = G_GRN.copy()
    paste_c(c, pill(["Занято — сразу красное"], F("Black", 70), (255, 255, 255), RED + (255,)), W / 2, 230, pop(t / .25))
    paste_c(c, calendar(sel=19 if t > T * .5 else None), 640, 920 + 30 * (1 - ease(t / .4)), 0.95)
    paste_c(c, PH, 200, 1260, 0.42)
    return c


def s4(t, T):  # бронь + Click + напоминание
    c = DARK.copy(); k = t / T
    paste_c(c, booking(), 640, 860, 0.88, min(1, t / .3))
    paste_c(c, pill(["Предоплата · Click"], F("Black", 62), (255, 255, 255), PUR + (255,)), W / 2, 230, pop(t / .25))
    if k > .45: paste_c(c, notif("Ваш той через 7 дней", "Тойхона · напоминание"), W / 2, 420, 1, min(1, (k - .45) / .1))
    if k > .75: paste_c(c, pill(["Двойной брони — нет ✓"], F("Black", 60), (20, 20, 24), YEL + (255,)), W / 2, 1440, pop((k - .75) / .08))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 200, 1280, 0.3)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "у которого тойхона,", "а брони — в тетрадке"], F("Black", 72), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1000, 0.5)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/toy_scenes", seed=479, frames=fr, tail=1.4)
