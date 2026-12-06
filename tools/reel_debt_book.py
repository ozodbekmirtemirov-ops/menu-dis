"""r1 06.12 (12:40): «Магазин у дома — а долги до сих пор в тетрадке?!» (кейс-идея: приложение для магазина у дома, диалог с ноутбуком), ~21 с.
Крючок: лицо героя в шоке + тетрадь «ДОЛГИ» → 200 страниц, ничего не найти → приложение: клиент/сумма/дата в 1 клик →
напоминание через неделю + итог в сумах → «Отправь другу, у которого магазин у дома». Usage: reel_debt_book.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Магазин у дома — а долги до сих пор в тетрадке?!", "O"),
        ("Двести страниц долгов. Кто взял, сколько, когда — уже не найти.", "L"),
        ("Делаем приложение: клиент, сумма, дата — в один клик.", "O"),
        ("Через неделю — напоминание клиенту. А итог всех долгов — сразу в сумах.", "L"),
        ("Отправь другу, у которого магазин у дома и тетрадка долгов!", "O")]
LINES = [(f"{VD}/d{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50)
G_ORG = radial((16, 10, 6), (160, 80, 20), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (20, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((10, 8, 16), (80, 40, 160), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); NEU = character("neutral", "phone"); WAVE = character("happy", "wave")
ROWS = [("Акмаль ака", "85 000"), ("Дильноза опа", "42 000"), ("Шерзод", "120 000"), ("Тётя Зарина", "67 500"), ("Бобур", "15 000")]

def notebook(k=1, messy=0.0):
    im = Image.new("RGBA", (660, 600), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 659, 599], 30, fill=(250, 246, 225))
    d.rectangle([0, 0, 40, 599], fill=(60, 110, 200))
    for y in range(150, 600, 70): d.line([(60, y), (640, y)], fill=(200, 210, 230), width=2)
    d.text((80, 30), "ДОЛГИ · Qarz daftar", font=F("Black", 50), fill=(40, 70, 160))
    for i, (n, s) in enumerate(ROWS):
        if k > i / len(ROWS):
            y = 92 + (i + 1) * 70; dx = math.sin(i * 2.1) * 18 * messy
            d.text((80 + dx, y - 50), f"{n} — {s}", font=F("SemiBold", 38), fill=(50, 50, 70))
            if messy > .3 and i % 2 == 0: d.line([(80, y - 28), (560, y - 34)], fill=(80, 80, 110), width=4)
    return im

def page_counter(n):
    return pill([f"стр. {n} / 200"], F("Black", 56), (255, 255, 255), RED + (255,), pad=(34, 16))

def app_phone(k, total=False, notif=False):
    im, d = phone_frame("Daftar", "долги клиентов")
    y0 = 230
    for i, (n, s) in enumerate(ROWS[:4]):
        if k > i * .2:
            card(d, 44, y0 + i * 150, 532, 128, n, f"{s} сум · {28 + i if i < 3 else 1} {'ноя' if i < 3 else 'дек'}", col=ORG)
    if total:
        d.rounded_rectangle([44, 860, 576, 1000], 30, fill=(20, 20, 24))
        d.text((74, 878), "Итого долгов", font=F("SemiBold", 28), fill=(170, 170, 185))
        d.text((74, 920), "1 240 000 сум", font=F("Black", 50), fill=YEL)
    d.rounded_rectangle([200, 1040, 420, 1120], 40, fill=PUR)
    tw, th, oy = text_size(d, "+ Долг", F("Bold", 36)); d.text((310 - tw / 2, 1080 - th / 2 - oy), "+ Долг", font=F("Bold", 36), fill=(255, 255, 255))
    return im

def notif_card():
    im = Image.new("RGBA", (880, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 879, 189], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([28, 40, 128, 140], 26, fill=ORG)
    tw, th, oy = text_size(d, "D", F("Black", 56)); d.text((78 - tw / 2, 90 - th / 2 - oy), "D", font=F("Black", 56), fill=(255, 255, 255))
    d.text((156, 34), "Напоминание · через 7 дней", font=F("SemiBold", 28), fill=(140, 140, 150))
    d.text((156, 84), "Акмаль ака, долг 85 000 сум", font=F("Bold", 42), fill=(20, 20, 24))
    return im

def s1(t, T):  # крючок
    c = G_ORG.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Магазин у дома —", "а долги в тетрадке?!"], F("Black", 84), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 300, pop(t / .28))
    if t > .2: paste_c(c, notebook(1, .2), 760, 760, 0.72, min(1, (t - .2) / .25))
    paste_c(c, SH, 330, 1180 + math.sin(t * 10) * 6, 0.62)
    return c

def s2(t, T):  # 200 страниц, ничего не найти
    c = DARK.copy(); k = t / T
    n = min(200, int(8 + k * 260))
    paste_c(c, notebook(1, min(1, .3 + k)), W / 2 + math.sin(t * 25) * (6 if k > .5 else 0), 480, 0.95)
    paste_c(c, page_counter(n), W / 2, 880, pop(t / .2))
    if k > .5: paste_c(c, pill(["Кто? Сколько? Когда?"], F("Black", 64), (255, 255, 255), (0, 0, 0, 0), colors=[YEL]), W / 2, 1000, pop((k - .5) / .12))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1360, 0.55)
    return c

def s3(t, T):  # приложение
    c = G_GRN.copy(); k = t / T
    paste_c(c, app_phone(k * 1.3), 360, 830, 0.95, pop(t / .25))
    for i, s in enumerate(["клиент", "сумма", "дата"]):
        if k > .2 + i * .15: paste_c(c, pill([f"✓ {s}"], F("Black", 50), (20, 20, 24), (255, 255, 255, 255), pad=(30, 14)), 870, 520 + i * 140, pop((k - .2 - i * .15) / .1))
    paste_c(c, NEU, 870, 1240, 0.42)
    return c

def s4(t, T):  # напоминание + итог
    c = G_PUR.copy(); k = t / T
    paste_c(c, app_phone(1, total=k > .45), W / 2, 1010, 0.82)
    paste_c(c, notif_card(), W / 2, 300 + (1 - ease(min(1, t / .4))) * -200, 1, min(1, t / .3))
    if k > .45: paste_c(c, pill(["Итог — сразу в сумах"], F("Black", 50), (20, 20, 24), YEL + (255,)), W / 2, 470, pop((k - .45) / .1))
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "у которого магазин", "у дома и тетрадка долгов"], F("Black", 68), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/debt_scenes", seed=419, frames=fr, tail=1.3)
