"""r2 11.12 (20:10, главный): «Скидываемся учителю на Новый год — а кто сдал?!» — сезонная ситуация (родители/школьники) + идея приложения для сбора, ~22 с.
Сбор в чате класса → 200 сообщений «я сдал / а кому?» и 3 разные суммы → приложение: список класса, оплата Click, видно кто сдал
→ 28 из 30, двоим ушло напоминание → «Отправь тому, кто каждый год собирает деньги в чате класса».
Usage: reel_class_collect.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("c1", "Скидываемся учителю на Новый год. А кто сдал — никто не знает?!", "O"),
        ("c2", "В чате 200 сообщений: «я сдал», «а кому?» — и три разные суммы.", "L"),
        ("c3", "А если приложение? Список класса, оплата через Click — и сразу видно, кто сдал.", "O"),
        ("c4", "28 из 30. Двоим уже ушло напоминание.", "L"),
        ("c5", "Отправь тому, кто каждый год собирает деньги в чате класса!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); BLU = (60, 150, 255); ORG = (255, 159, 10); PINK = (255, 90, 140)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((6, 10, 18), (30, 80, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); HAP = character("happy", "up"); WAVE = character("happy", "wave"); PH = character("neutral", "phone")


def gift(s=320):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 110, s - 20, s - 10], 24, fill=RED)
    d.rounded_rectangle([5, 70, s - 5, 140], 20, fill=(240, 60, 60))
    d.rectangle([s / 2 - 22, 70, s / 2 + 22, s - 10], fill=(255, 215, 0))
    d.ellipse([s / 2 - 90, 10, s / 2 - 5, 80], outline=(255, 215, 0), width=16)
    d.ellipse([s / 2 + 5, 10, s / 2 + 90, 80], outline=(255, 215, 0), width=16)
    return im


def msg(name, text, col, w=900):
    im = Image.new("RGBA", (w, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 139], 36, fill=(255, 255, 255, 250))
    d.ellipse([22, 30, 102, 110], fill=col)
    tw, th, oy = text_size(d, name[0], F("Black", 44)); d.text((62 - tw / 2, 70 - th / 2 - oy), name[0], font=F("Black", 44), fill=(255, 255, 255))
    d.text((126, 18), name, font=F("Bold", 32), fill=col)
    d.text((126, 64), text, font=F("SemiBold", 42), fill=(20, 20, 24))
    return im


def app(n_paid, k=1.0):
    im, d = phone_frame("Сбор · 7«Б»", "Подарок учителю", accent=GRN)
    # прогресс
    d.text((40, 235), f"Сдали {n_paid} из 30", font=F("Black", 46), fill=(20, 20, 24))
    d.rounded_rectangle([40, 310, 580, 350], 20, fill=(225, 225, 232))
    d.rounded_rectangle([40, 310, 40 + max(40, 540 * n_paid / 30), 350], 20, fill=GRN)
    names = ["Азиз", "Мадина", "Тимур", "Севара", "Бобур", "Камила", "Жасур"]
    shown = max(1, int(k * len(names) + .99))
    for i, nm in enumerate(names[:shown]):
        y = 385 + i * 92; paid = not (n_paid >= 28 and i in (2, 5)) if n_paid >= 28 else i < max(1, round(7 * n_paid / 30))
        d.rounded_rectangle([40, y, 580, y + 78], 22, fill=(255, 255, 255), outline=(230, 230, 236), width=3)
        d.text((70, y + 16), nm, font=F("Bold", 38), fill=(20, 20, 24))
        tag, col = ("Click ✓", GRN) if paid else ("напомнить", ORG)
        f = F("Bold", 32); tw, th, oy = text_size(d, tag, f)
        d.rounded_rectangle([560 - tw - 30, y + 14, 560, y + 64], 18, fill=col)
        d.text((545 - tw, y + 39 - th / 2 - oy), tag, font=f, fill=(255, 255, 255))
    return im


def notif(text, sub, letter="!", col=ORG, w=920):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 34, 138, 146], 28, fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 60)); d.text((82 - tw / 2, 90 - th / 2 - oy), letter, font=F("Black", 60), fill=(255, 255, 255))
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 80), text, font=F("Bold", 42), fill=(20, 20, 24))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Скинулись учителю —", "а кто сдал?!"], F("Black", 76), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 270, pop(t / .28))
    paste_c(c, gift(), 300, 840, 1, min(1, t / .2))
    for i, s in enumerate(["???", "кто?", "сколько?"]):
        if t > .4 + i * .35: paste_c(c, pill([s], F("Black", 50), (20, 20, 24), YEL + (255,)), 300 + (i - 1) * 230 + (40 if i == 2 else 0), 590 - (i % 2) * 60, pop((t - .4 - i * .35) / .2))
    paste_c(c, SH, 790, 1180 + math.sin(t * 10) * 6, 0.46)
    return c


def s2(t, T):  # чат класса
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Чат класса · 200 сообщений"], F("Black", 58), (255, 255, 255), (0, 0, 0, 0)), W / 2, 200, pop(t / .25))
    ms = [("Мама Азиза", "Я сдала 50 000 ✓", PINK), ("Папа Тимура", "А кому сдавать?", BLU),
          ("Мама Севары", "Разве не по 70 000?", ORG), ("Мама Бобура", "Я скинула 40 000 на карту", GRN)]
    for i, (n, s, col) in enumerate(ms):
        a = (k - i * .17) / .1
        if a > 0: paste_c(c, msg(n, s, col), W / 2, 380 + i * 165, 1, min(1, a))
    if k > .75: paste_c(c, pill(["3 разные суммы?!"], F("Black", 60), (255, 255, 255), RED + (255,)), W / 2, 1060, pop((k - .75) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1370, 0.36)
    return c


def s3(t, T):  # приложение
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Приложение для сбора"], F("Black", 68), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    n = int(3 + 22 * min(1, k / .9))
    paste_c(c, app(n, min(1, k / .5)), 620, 950, 0.82, min(1, t / .3))
    paste_c(c, PH, 190, 1300, 0.3)
    return c


def s4(t, T):  # 28 из 30
    c = G_GRN.copy(); k = t / T
    paste_c(c, app(28), 620, 1000, 0.78)
    paste_c(c, pill(["28 из 30 ✓"], F("Black", 84), (255, 255, 255), GRN + (255,)), W / 2, 220, pop(t / .25))
    if k > .4: paste_c(c, notif("Напоминание: сбор учителю до пт", "Сбор · 7«Б» · Тимур, Камила", letter="!"), W / 2, 420, 1, min(1, (k - .4) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1330, 0.28)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь тому,", "кто собирает деньги", "в чате класса"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.48)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/collect_scenes", seed=509, frames=fr, tail=1.4)
