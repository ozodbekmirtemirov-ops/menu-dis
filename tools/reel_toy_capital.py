"""r2 03.12 (20:10, главный): «Мне 13, а мама уже копит на мой той?!» — узнаваемая ташкентская семейная ситуация + витрина
My Capital, ~22 с. Аудитория: семьи/мамы/школьники. Повод переслать: «Отправь маме, которая уже копит на твой той».
Голос Speko: Озодбек Dmitry, ноутбук cartesia. Usage: reel_toy_capital.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Мне 13, а мама уже копит на мой той?!", "O"),
        ("Золото, доллары, депозит, участок в Кибрае. А сколько всего — никто не знает.", "L"),
        ("В My Capital — всё на одном экране. И итог сразу в сумах.", "O"),
        ("Золото выросло, депозит принёс проценты. И ИИ подскажет, что выгоднее.", "L"),
        ("Отправь маме, которая уже копит на твой той!", "O")]
LINES = [(f"{VD}/k{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
GLOW = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
PINK = radial((16, 8, 12), (150, 40, 90), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
GRN = (52, 199, 89); RED = (230, 60, 70); GOLD = (230, 190, 40); YEL = (255, 236, 160); MAG = (220, 60, 140)
ASSETS = [("Золото · мамины украшения", "120 млн сум", GOLD), ("Доллары · $5 000", "64 млн сум", GRN),
          ("Депозит · банк", "50 млн сум", (60, 150, 255)), ("Участок · Кибрай", "400 млн сум", (255, 159, 10))]
SH = character("shock", "up"); UP = character("happy", "up"); WAVE = character("happy", "wave")

def jar(k):  # копилка «ТОЙ» наполняется монетами
    im = Image.new("RGBA", (460, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lvl = 500 - int(330 * min(1, max(0, k)))
    d.rounded_rectangle([40, 90, 420, 540], 70, fill=(255, 255, 255, 60), outline=(255, 255, 255), width=8)
    d.rounded_rectangle([48, max(lvl, 98), 412, 532], 62, fill=GOLD + (255,))
    for i in range(14):
        x = 80 + (i * 53) % 300; y = lvl + 20 + (i * 37) % max(10, 520 - lvl - 30)
        if y < 520: d.ellipse([x, y, x + 46, y + 46], fill=(255, 215, 80), outline=(190, 140, 20), width=4)
    d.rounded_rectangle([100, 40, 360, 100], 20, fill=(200, 200, 210))
    d.rounded_rectangle([120, 260, 340, 360], 26, fill=MAG)
    f = F("Black", 64); tw, th, oy = text_size(d, "ТОЙ", f); d.text((230 - tw / 2, 310 - th / 2 - oy), "ТОЙ", font=f, fill=(255, 255, 255))
    return im

def s1(t, T):  # крючок
    c = PINK.copy()
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Мне 13 —", "а мама уже копит", "на мой той?!"], F("Black", 88), (255, 255, 255), MAG + (255,), colors=[YEL, (255, 255, 255), (255, 255, 255)]), W / 2 + sh, 360, pop(t / .28))
    paste_c(c, jar(t / T), 800, 1050, 0.8, min(1, t / .3))
    paste_c(c, SH, 300, 1230 + math.sin(t * 10) * 6, 0.6)
    return c

ICONS = [("Золото", GOLD, (230, 470)), ("Доллары", GRN, (850, 430)), ("Депозит", (60, 150, 255), (240, 830)),
         ("Участок · Кибрай", (255, 159, 10), (780, 800))]

def s2(t, T):  # всё в разных местах
    c = DARK.copy()
    paste_c(c, pill(["Сколько всего — ?"], F("Black", 76), (255, 255, 255), PUR + (255,)), W / 2, 230, pop(t / .3))
    for i, (s, col, (x, y)) in enumerate(ICONS):
        k = (t - .3 - i * T * .13) / .3
        if k > 0: paste_c(c, pill([s], F("Black", 56), (255, 255, 255) if col != GOLD else (20, 20, 24), col + (255,)), x, y + math.sin(t * 3 + i) * 10, pop(k))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 1200, 0.6)
    return c

def cap_phone(k):
    im, d = phone_frame("My Capital", "копилка на той · в сумах")
    for i, (a, v, col) in enumerate(ASSETS):
        if k > i * .17: card(d, 40, 230 + i * 160, 540, 136, a, v, col)
    if k > .8:
        d.rounded_rectangle([40, 940, 580, 1080], 28, fill=(20, 20, 24))
        d.text((70, 960), "Итого", font=F("SemiBold", 28), fill=(170, 170, 180))
        d.text((70, 1004), "634 млн сум", font=F("Black", 48), fill=(120, 230, 140))
    return im

def s3(t, T):
    c = GLOW.copy()
    paste_c(c, pill(["Всё на одном экране"], F("Black", 64), (255, 255, 255), GRN + (255,)), W / 2, 210, pop(t / .3))
    paste_c(c, cap_phone(t / (T * .85)), 620, 930, 0.95)
    paste_c(c, UP, 170, 1320, 0.4)
    return c

def s4(t, T):  # рост + ИИ
    c = DARK.copy()
    paste_c(c, pill(["Золото  +12% ▲"], F("Black", 64), (20, 20, 24), GOLD + (255,)), W / 2, 300, pop(t / .3))
    if t > T * .22: paste_c(c, pill(["Депозит  + проценты ▲"], F("Black", 60), (255, 255, 255), (60, 150, 255, 255)), W / 2, 460, pop((t - T * .22) / .3))
    if t > T * .45:
        b = Image.new("RGBA", (900, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        d.rounded_rectangle([0, 0, 899, 259], 44, fill=(255, 255, 255))
        d.rounded_rectangle([36, 34, 150, 84], 20, fill=PUR); d.text((58, 38), "ИИ", font=F("Black", 36), fill=(255, 255, 255))
        d.text((170, 40), "советчик", font=F("SemiBold", 34), fill=(140, 140, 150))
        d.text((40, 130), "Что выгоднее: золото или депозит?", font=F("Black", 42), fill=(20, 20, 24))
        paste_c(c, b, W / 2, 690, 1, min(1, (t - T * .45) / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1190, 0.6)
    return c

def s5(t, T):
    c = PINK.copy()
    paste_c(c, pill(["Отправь маме,", "которая уже копит", "на твой той"], F("Black", 84), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 970, 0.55)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1340, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1440, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/toy_scenes", seed=359, frames=fr, tail=1.6)
