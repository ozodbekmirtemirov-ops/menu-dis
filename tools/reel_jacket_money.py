"""r2 09.12 (20:10, главный): «Нашёл $100 в старой куртке?!» — узнаваемая ситуация + витрина My Capital, ~22 с.
Деньги дома в куртке/книге/шкафу/мамино золото → сколько всего — никто не знает → My Capital: всё на одном экране, итог в сумах
→ ИИ-советчик → «Отправь другу, у которого деньги в каждой куртке». Usage: reel_jacket_money.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("m1", "Нашёл 100 долларов в старой куртке! Откуда?!", "O"),
        ("m2", "А дома ещё: деньги в книге, в шкафу, мамино золото… Сколько всего — никто не знает!", "O"),
        ("m3", "В My Capital всё на одном экране: доллары, золото, карта. Итог — сразу в сумах.", "L"),
        ("m4", "А ИИ-советчик подскажет, где деньгам лучше, чем в куртке.", "L"),
        ("m5", "Отправь другу, у которого деньги в каждой куртке!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
GRN = (52, 199, 89); RED = (230, 60, 70); GOLD = (230, 190, 40); YEL = (255, 236, 160); BLU = (60, 150, 255); ORG = (255, 159, 10)
G_GRN = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
G_ORG = radial((14, 10, 6), (150, 80, 20), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); UP = character("happy", "up"); WAVE = character("happy", "wave")
ASSETS = [("Доллары · куртка + шкаф", "$1 300", GRN), ("Золото · мамино", "42 г  ▲", GOLD),
          ("Карта Humo", "8,4 млн сум", BLU), ("Наличные · в книге", "3 млн сум", ORG)]

def bill(w=420):
    h = int(w * .45); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=(150, 200, 140), outline=(60, 110, 60), width=6)
    d.rounded_rectangle([16, 16, w - 17, h - 17], 12, outline=(80, 130, 80), width=3)
    d.ellipse([w / 2 - 60, h / 2 - 60, w / 2 + 60, h / 2 + 60], fill=(120, 170, 110), outline=(60, 110, 60), width=4)
    for txt, x, y in [("100", 30, 22), ("100", w - 120, h - 80)]: d.text((x, y), txt, font=F("Black", 50), fill=(40, 80, 40))
    tw, th, oy = text_size(d, "$", F("Black", 80)); d.text((w / 2 - tw / 2, h / 2 - th / 2 - oy), "$", font=F("Black", 80), fill=(40, 80, 40))
    return im

def jacket(w=520):
    h = int(w * 1.1); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = (70, 80, 110); dk = (45, 52, 75)
    d.polygon([(w * .3, 30), (w * .7, 30), (w * .95, h * .2), (w, h * .95), (w * .78, h * .95), (w * .76, h * .45), (w * .74, h), (w * .26, h), (w * .24, h * .45), (w * .22, h * .95), (0, h * .95), (w * .05, h * .2)], fill=col)
    d.polygon([(w * .3, 30), (w * .5, h * .25), (w * .7, 30)], fill=(30, 30, 40))
    d.line([(w * .5, h * .25), (w * .5, h)], fill=dk, width=8)
    d.rounded_rectangle([w * .3, h * .62, w * .46, h * .72], 10, fill=dk)
    return im

def s1(t, T):  # крючок
    c = G_GRN.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Нашёл $100", "в старой куртке?!"], F("Black", 92), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 300, pop(t / .28))
    paste_c(c, jacket(), 790, 860, 0.9)
    k = min(1, t / (T * .5))
    paste_c(c, bill(), 760, 900 - 260 * ease(k), 0.9 + .15 * ease(k), min(1, t / .2))
    paste_c(c, SH, 300, 1240 + math.sin(t * 10) * 6, 0.56)
    return c

SPOTS = [("Книга", ORG, (250, 520)), ("Шкаф", BLU, (820, 500)), ("Мамино золото", GOLD, (300, 840)), ("Куртка", GRN, (790, 860))]

def s2(t, T):  # деньги везде
    c = G_ORG.copy()
    paste_c(c, pill(["Сколько всего — ?"], F("Black", 78), (255, 255, 255), PUR + (255,)), W / 2, 240, pop(t / .3))
    for i, (s, col, (x, y)) in enumerate(SPOTS):
        k = (t - .2 - i * T * .14) / .3
        if k > 0: paste_c(c, pill([s], F("Black", 58), (20, 20, 24) if col in (GOLD, ORG) else (255, 255, 255), col + (255,)), x, y + math.sin(t * 3 + i) * 10, pop(k))
    paste_c(c, character("shock", "down"), W / 2, 1290 + math.sin(t * 6) * 5, 0.46)
    return c

def cap_phone(k):
    im, d = phone_frame("My Capital", "всё моё · в сумах")
    for i, (a, v, col) in enumerate(ASSETS):
        if k > i * .17: card(d, 40, 230 + i * 160, 540, 136, a, v, col)
    if k > .8:
        d.rounded_rectangle([40, 920, 580, 1080], 28, fill=(20, 20, 24))
        d.text((70, 944), "Итого", font=F("SemiBold", 30), fill=(170, 170, 180))
        d.text((70, 990), "≈ 95 млн сум", font=F("Black", 54), fill=(120, 230, 140))
    return im

def s3(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Всё на одном экране"], F("Black", 64), (255, 255, 255), GRN + (255,)), W / 2, 210, pop(t / .3))
    paste_c(c, cap_phone(t / (T * .8)), 620, 930, 0.95)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1330, 0.3)
    return c

def s4(t, T):  # ИИ-советчик
    c = DARK.copy()
    paste_c(c, pill(["Золото  ▲"], F("Black", 66), (20, 20, 24), GOLD + (255,)), W / 2, 280, pop(t / .3))
    if t > T * .2: paste_c(c, pill(["$100 в куртке  — лежат без дела"], F("Black", 50), (255, 255, 255), RED + (255,)), W / 2, 440, pop((t - T * .2) / .3))
    if t > T * .4:
        b = Image.new("RGBA", (920, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
        d.rounded_rectangle([0, 0, 919, 259], 44, fill=(255, 255, 255))
        d.rounded_rectangle([36, 34, 150, 84], 20, fill=PUR); d.text((58, 38), "ИИ", font=F("Black", 36), fill=(255, 255, 255))
        d.text((170, 40), "советчик", font=F("SemiBold", 34), fill=(140, 140, 150))
        d.text((40, 130), "Где деньгам лучше, чем в куртке?", font=F("Black", 44), fill=(20, 20, 24))
        paste_c(c, b, W / 2, 680, 1, min(1, (t - T * .4) / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1200, 0.6)
    return c

def s5(t, T):
    c = G_GRN.copy()
    paste_c(c, pill(["Отправь другу,", "у которого деньги", "в каждой куртке"], F("Black", 82), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 970, 0.55)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1340, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1440, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/jacket_scenes", seed=467, frames=fr, tail=1.6)
