"""r2 12.12 (20:10, главный): «Доллар опять вырос — а сколько у нас в сумах?!» — ситуация + витрина My Capital, ~23 с.
Доллар ▲ → доллары в шкафу, сумы на Humo, мамино золото — «считать до вечера» → My Capital: всё на одном экране, итог в сумах
→ курс обновился сам, итог пересчитан, видно что выросло/нет → «Отправь другу, который каждое утро проверяет курс доллара».
Курс конкретной цифрой НЕ называем (без финансовых советов).
Usage: reel_dollar_capital.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_jacket_money import bill
sys.argv = _a

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("d1", "Доллар опять вырос! А сколько теперь у нас денег в сумах?!", "O"),
        ("d2", "Доллары в шкафу, сумы на Humo, мамино золото. Считать будешь до вечера.", "L"),
        ("d3", "Открываю My Capital: всё на одном экране, итог сразу в сумах.", "O"),
        ("d4", "Курс обновился сам — итог пересчитан за секунду. Что выросло, а что нет — видно сразу.", "L"),
        ("d5", "Отправь другу, который каждое утро проверяет курс доллара!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
GRN = (52, 199, 89); RED = (230, 60, 70); GOLD = (230, 190, 40); YEL = (255, 236, 160); BLU = (60, 150, 255); ORG = (255, 159, 10)
G_GRN = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
G_ORG = radial((14, 10, 6), (150, 80, 20), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")


def rate_chart(k=1.0, w=900, h=420):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(255, 255, 255, 245))
    d.text((40, 28), "USD / UZS", font=F("Black", 44), fill=(20, 20, 24))
    d.text((w - 200, 34), "▲ растёт", font=F("Bold", 36), fill=GRN)
    pts = [(60 + i * (w - 120) / 11, h - 70 - (math.sin(i * 1.3) * 18 + i * 22)) for i in range(12)]
    n = max(2, int(2 + 10 * k))
    d.line(pts[:n], fill=GRN, width=10, joint="curve")
    x, y = pts[n - 1]; d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=GRN)
    return im


def cap_phone(k, upd=False):
    im, d = phone_frame("My Capital", "всё наше · в сумах", accent=GRN)
    rows = [("Доллары · шкаф", "$2 000", "▲" if upd else "", GRN), ("Карта Humo", "6,5 млн сум", "=" if upd else "", BLU),
            ("Золото · мамино", "30 г", "▲" if upd else "", GOLD), ("Наличные · сумы", "2 млн сум", "=" if upd else "", ORG)]
    for i, (a, v, m, col) in enumerate(rows):
        if k > i * .17:
            card(d, 40, 230 + i * 160, 540, 136, a, v, col)
            if m: d.text((520, 290 + i * 160), m, font=F("Black", 44), fill=GRN if m == "▲" else (150, 150, 160))
    if k > .8:
        d.rounded_rectangle([40, 920, 580, 1100], 28, fill=(20, 20, 24))
        d.text((70, 944), "Итого · курс обновлён" if upd else "Итого", font=F("SemiBold", 30), fill=(170, 170, 180))
        d.text((70, 992), "≈ 47 млн сум" if upd else "≈ 46 млн сум", font=F("Black", 58), fill=(120, 230, 140))
    return im


def s1(t, T):  # крючок
    c = G_GRN.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Доллар опять вырос!", "А сколько в сумах?!"], F("Black", 84), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 280, pop(t / .28))
    paste_c(c, rate_chart(min(1, t / (T * .7))), W / 2, 700, 0.95, min(1, t / .2))
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.52)
    return c


SPOTS = [("$ в шкафу", GRN, (270, 520)), ("Humo", BLU, (810, 500)), ("Мамино золото", GOLD, (290, 760)), ("Сумы в кошельке", ORG, (760, 900))]


def s2(t, T):  # деньги везде
    c = G_ORG.copy()
    paste_c(c, pill(["Считать — до вечера?"], F("Black", 76), (255, 255, 255), PUR + (255,)), W / 2, 240, pop(t / .3))
    for i, (s, col, (x, y)) in enumerate(SPOTS):
        k = (t - .2 - i * T * .14) / .3
        if k > 0: paste_c(c, pill([s], F("Black", 56), (20, 20, 24) if col in (GOLD, ORG) else (255, 255, 255), col + (255,)), x, y + math.sin(t * 3 + i) * 10, pop(k))
    paste_c(c, bill(), W / 2, 1060, 0.7, min(1, t / .3))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 230, 1390, 0.28)
    paste_c(c, character("shock", "down"), 820, 1380, 0.36)
    return c


def s3(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Всё на одном экране"], F("Black", 66), (255, 255, 255), GRN + (255,)), W / 2, 210, pop(t / .3))
    paste_c(c, cap_phone(t / (T * .8)), 620, 950, 0.92)
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):  # курс обновился
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Курс обновился сам ✓"], F("Black", 66), (255, 255, 255), GRN + (255,)), W / 2, 200, pop(t / .3))
    paste_c(c, cap_phone(1, upd=k > .25), 620, 980, 0.85)
    if k > .55: paste_c(c, pill(["$ ▲   золото ▲   сумы ="], F("Black", 50), (20, 20, 24), YEL + (255,)), W / 2, 360, pop((k - .55) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1360, 0.28)
    return c


def s5(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Отправь другу,", "который каждое утро", "проверяет курс $"], F("Black", 80), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.52)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 44), (255, 255, 255), PUR + (255,)), W / 2, 1350, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1450, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/dollar_scenes", seed=523, frames=fr, tail=1.4)
