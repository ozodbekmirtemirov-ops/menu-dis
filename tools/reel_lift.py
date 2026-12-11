"""r1 11.12 (12:40): «Девятый этаж — а лифт опять сломался?!» — POV-ситуация многоэтажки + идея приложения для дома, ~23 с.
Лифт сломан 3-й раз за неделю → в чате дома все думают, что заявку подал кто-то другой → приложение для дома:
заявка мастеру с фото в 1 клик → «Мастер принял, будет в 15:30», объявления без спама → «Отправь соседу…».
Usage: reel_lift.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("l1", "Девятый этаж. Лифт опять сломался — третий раз за неделю?!", "O"),
        ("l2", "А заявку кто подал? В чате дома все думают, что кто-то другой.", "L"),
        ("l3", "Сделаем приложение для дома: заявка мастеру с фото — в один клик.", "O"),
        ("l4", "Мастер принял заявку, будет в 15:30. И объявления — без спама.", "L"),
        ("l5", "Отправь соседу, который каждый раз пишет «лифт опять не работает»!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); BLU = (60, 150, 255); ORG = (255, 159, 10)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((6, 10, 18), (30, 80, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); HAP = character("happy", "up"); WAVE = character("happy", "wave")
PH = character("neutral", "phone")


def lift(w=620, h=760, k=1.0):
    """Двери лифта с табличкой «НЕ РАБОТАЕТ» и табло этажа."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 30, fill=(60, 62, 74, 255), outline=(120, 120, 135), width=6)
    d.rounded_rectangle([w / 2 - 90, 24, w / 2 + 90, 104], 16, fill=(15, 15, 20))
    f = F("Black", 56); tw, th, oy = text_size(d, "9 ✗", f)
    d.text((w / 2 - tw / 2, 64 - th / 2 - oy), "9 ✗", font=f, fill=(255, 70, 70))
    d.rectangle([40, 130, w / 2 - 4, h - 30], fill=(150, 155, 170)); d.rectangle([w / 2 + 4, 130, w - 40, h - 30], fill=(150, 155, 170))
    d.line([w / 2, 130, w / 2, h - 30], fill=(40, 40, 50), width=6)
    # табличка
    sw, sh = 440, 150; x0, y0 = w / 2 - sw / 2, 330
    d.rounded_rectangle([x0, y0, x0 + sw, y0 + sh], 14, fill=(255, 255, 255), outline=RED, width=8)
    for i, s in enumerate(["НЕ", "РАБОТАЕТ"]):
        f = F("Black", 50); tw, th, oy = text_size(d, s, f)
        d.text((w / 2 - tw / 2, y0 + 18 + i * 60 - oy), s, font=f, fill=RED)
    return im.rotate(math.sin(k * 3) * 1.5, resample=Image.BICUBIC, expand=True)


def msg(name, text, col, w=900):
    im = Image.new("RGBA", (w, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 139], 36, fill=(255, 255, 255, 250))
    d.ellipse([22, 30, 102, 110], fill=col)
    tw, th, oy = text_size(d, name[0], F("Black", 44)); d.text((62 - tw / 2, 70 - th / 2 - oy), name[0], font=F("Black", 44), fill=(255, 255, 255))
    d.text((126, 18), name, font=F("Bold", 32), fill=col)
    d.text((126, 64), text, font=F("SemiBold", 42), fill=(20, 20, 24))
    return im


def notif(text, sub, letter="Д", col=GRN, w=920):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 34, 138, 146], 28, fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 60)); d.text((82 - tw / 2, 90 - th / 2 - oy), letter, font=F("Black", 60), fill=(255, 255, 255))
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 80), text, font=F("Bold", 42), fill=(20, 20, 24))
    return im


def app(k=1.0, done=False):
    im, d = phone_frame("Наш дом", "Заявка мастеру", accent=GRN)
    # фото лифта
    d.rounded_rectangle([40, 240, 580, 560], 26, fill=(60, 62, 74))
    d.rectangle([150, 290, 306, 540], fill=(150, 155, 170)); d.rectangle([314, 290, 470, 540], fill=(150, 155, 170))
    d.rounded_rectangle([200, 380, 420, 440], 10, fill=(255, 255, 255), outline=RED, width=5)
    f = F("Black", 30); tw, th, oy = text_size(d, "НЕ РАБОТАЕТ", f); d.text((310 - tw / 2, 410 - th / 2 - oy), "НЕ РАБОТАЕТ", font=f, fill=RED)
    d.text((60, 255), "фото", font=F("Bold", 30), fill=(255, 255, 255))
    rows = [("Что сломалось", "Лифт · подъезд 2", BLU), ("Где", "9-й этаж · стоит с утра", ORG)]
    for i, (a, b, col) in enumerate(rows[:max(1, int(k * 2 + .99))]):
        card(d, 40, 590 + i * 150, 540, 130, a, b, col=col)
    st = ("Принято · мастер в 15:30 ✓", GRN) if done else ("Отправить заявку", PUR)
    d.rounded_rectangle([40, 920, 580, 1030], 30, fill=st[1])
    f = F("Black", 38); tw, th, oy = text_size(d, st[0], f); d.text((310 - tw / 2, 975 - th / 2 - oy), st[0], font=f, fill=(255, 255, 255))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Девятый этаж —", "а лифт опять сломался?!"], F("Black", 66), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 270, pop(t / .28))
    paste_c(c, lift(k=t), 330, 880, 0.82, min(1, t / .2))
    paste_c(c, SH, 800, 1180 + math.sin(t * 10) * 6, 0.46)
    if t > 1.2: paste_c(c, pill(["3-й раз за неделю"], F("Black", 54), (20, 20, 24), YEL + (255,)), W / 2, 1450, pop((t - 1.2) / .25))
    return c


def s2(t, T):  # чат дома
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Чат дома · 312 сообщений"], F("Black", 60), (255, 255, 255), (0, 0, 0, 0)), W / 2, 200, pop(t / .25))
    ms = [("Соседка, 5 эт.", "Лифт опять не работает", (255, 90, 140)),
          ("Сосед, 7 эт.", "Кто-нибудь звонил мастеру?", BLU),
          ("Сосед, 3 эт.", "Думал, вы позвонили…", ORG),
          ("Соседка, 9 эт.", "Продаю диван, недорого", GRN)]
    for i, (n, s, col) in enumerate(ms):
        a = (k - i * .17) / .1
        if a > 0: paste_c(c, msg(n, s, col), W / 2, 380 + i * 165, 1, min(1, a))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1360, 0.4)
    return c


def s3(t, T):  # приложение
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Приложение для дома"], F("Black", 70), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    paste_c(c, app(min(1, k / .6)), 620, 950, 0.82, min(1, t / .3))
    paste_c(c, PH, 190, 1300, 0.3)
    return c


def s4(t, T):  # принято + объявления
    c = G_GRN.copy(); k = t / T
    paste_c(c, app(1, done=True), 620, 1000, 0.78)
    paste_c(c, notif("Мастер принял: будет в 15:30", "Наш дом · заявка №27"), W / 2, 230, 1, min(1, t / .2))
    if k > .5: paste_c(c, notif("Воду отключат завтра 10–12", "Наш дом · объявление", letter="!", col=BLU), W / 2, 430, 1, min(1, (k - .5) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1330, 0.28)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь соседу,", "который пишет", "«лифт опять", "не работает»"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL, YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1050, 0.46)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1380, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1480, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/lift_scenes", seed=503, frames=fr, tail=1.4)
