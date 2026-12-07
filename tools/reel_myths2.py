"""r1 07.12 (12:40): «Приложение — только для больших компаний?!» (мифы, диалог с ноутбуком), ~21 с.
Крючок: лицо героя в шоке + цитата → МИФ (штамп) → репетитор/барбершоп/магазин у дома → «не умею программировать» →
ТЗ → код пишем мы → «Отправь другу, который думает, что приложение не для него». Usage: reel_myths2.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("m1", "Мне сказали: приложение — это только для больших компаний?!", "O"),
        ("m2", "МИФ! Репетитор, барбершоп, магазин у дома — им приложение нужнее всего.", "L"),
        ("m3", "Ладно. Но я же не умею программировать!", "O"),
        ("m4", "И не надо. Опишите идею в ТЗ — код напишем мы.", "L"),
        ("m7", "Отправь другу, который думает, что приложение — это не для него!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50); BLU = (60, 150, 255)
G_RED = radial((16, 6, 8), (160, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (20, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((10, 8, 16), (80, 40, 160), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); NEU = character("neutral", "phone"); WAVE = character("happy", "wave")

def stamp(text, col=RED, rot=-12):
    f = F("Black", 120); im = Image.new("RGBA", (620, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 611, 211], 30, outline=col, width=14)
    tw, th, oy = text_size(d, text, f); d.text((310 - tw / 2, 110 - th / 2 - oy), text, font=f, fill=col)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)

def biz_tile(col, glyph, name):
    im = Image.new("RGBA", (300, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 0, 260, 220], 50, fill=col)
    f = F("Black", 110); tw, th, oy = text_size(d, glyph, f); d.text((150 - tw / 2, 110 - th / 2 - oy), glyph, font=f, fill=(255, 255, 255))
    f2 = F("Bold", 38); tw, th, oy = text_size(d, name, f2); d.text((150 - tw / 2, 265 - oy), name, font=f2, fill=(255, 255, 255))
    return im

def tz_doc(k):
    im = Image.new("RGBA", (560, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 559, 639], 34, fill=(250, 250, 252))
    d.text((40, 34), "ТЗ", font=F("Black", 70), fill=PUR)
    rows = ["Для кого: мои клиенты", "Запись онлайн", "Оплата Click / Payme", "Напоминания"]
    for i, r in enumerate(rows):
        if k > i * .2:
            d.rounded_rectangle([40, 150 + i * 115, 80, 190 + i * 115], 10, fill=GRN)
            d.text((50, 150 + i * 115), "✓", font=F("Black", 30), fill=(255, 255, 255))
            d.text((100, 150 + i * 115), r, font=F("SemiBold", 36), fill=(40, 40, 50))
    return im

def code_win(t):
    im = Image.new("RGBA", (560, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 559, 419], 30, fill=(24, 24, 34))
    for i, cc in enumerate([(255, 95, 87), (255, 189, 46), (40, 200, 64)]): d.ellipse([24 + i * 36, 22, 48 + i * 36, 46], fill=cc)
    cols = [(198, 120, 221), (97, 175, 239), (152, 195, 121), (229, 192, 123)]
    for i in range(7):
        w = int(120 + (i * 97 % 300) * min(1, max(0, t * 3 - i * .3)))
        d.rounded_rectangle([40 + (i % 3) * 30, 80 + i * 44, 40 + (i % 3) * 30 + w, 104 + i * 44], 10, fill=cols[i % 4])
    return im

def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Приложение — только", "для больших компаний?!"], F("Black", 66), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 320, pop(t / .28))
    if t > .4: paste_c(c, pill(["1000 сотрудников?"], F("Bold", 48), (20, 20, 24), (255, 255, 255, 255)), 720, 640, pop((t - .4) / .2))
    paste_c(c, SH, W / 2 - 120, 1150 + math.sin(t * 10) * 6, 0.66)
    return c

def s2(t, T):  # МИФ + малый бизнес
    c = G_GRN.copy(); k = t / T
    paste_c(c, stamp("МИФ"), W / 2, 330, pop(t / .2))
    tiles = [(BLU, "Aa", "Репетитор"), (ORG, "B", "Барбершоп"), ((220, 80, 120), "M", "Магазин у дома")]
    for i, (col, g, n) in enumerate(tiles):
        if k > .15 + i * .17: paste_c(c, biz_tile(col, g, n), 200 + i * 340, 720, pop((k - .15 - i * .17) / .1))
    if k > .7: paste_c(c, pill(["нужнее всего!"], F("Black", 64), (20, 20, 24), YEL + (255,)), W / 2, 980, pop((k - .7) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1330, 0.5)
    return c

def s3(t, T):  # не умею программировать
    c = DARK.copy()
    paste_c(c, code_win(.25), W / 2, 520, 1, pop(t / .25))
    paste_c(c, pill(["???"], F("Black", 90), (255, 255, 255), RED + (255,), pad=(36, 14)), 820, 330, pop((t - .3) / .2) if t > .3 else 0)
    paste_c(c, SAD, W / 2, 1150 + math.sin(t * 3) * 4, 0.6)
    return c

def s4(t, T):  # ТЗ → код
    c = G_PUR.copy(); k = t / T
    paste_c(c, tz_doc(k * 1.4), 330, 640, 0.85, pop(t / .25))
    if k > .35:
        paste_c(c, pill(["→"], F("Black", 90), (255, 255, 255), (0, 0, 0, 0)), 620, 640, pop((k - .35) / .1))
        paste_c(c, code_win((k - .35) * 2), 860, 640, 0.6, pop((k - .4) / .1) if k > .4 else 0)
    if k > .55: paste_c(c, pill(["Код пишем мы"], F("Black", 64), (20, 20, 24), YEL + (255,)), W / 2, 1010, pop((k - .55) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], W / 2, 1340, 0.48)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который думает:", "«приложение — не для меня»"], F("Black", 60), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/myths2_scenes", seed=431, frames=fr, tail=1.3)
