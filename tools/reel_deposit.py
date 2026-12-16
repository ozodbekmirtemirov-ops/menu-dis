"""r1 16.12 (12:40): «Съезжаю с квартиры — а залог 3 млн не отдают?!» — формат «суд» (ноутбук-судья), идея приложения для аренды, ~22 с.
Залог → хозяин vs жилец, доказательств нет → приложение: фото в день заезда, оба «Согласен» → аренда/свет/газ, сравнили фото → CTA.
Usage: reel_deposit.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("h1", "Съезжаю с квартиры. А залог, 3 миллиона, не отдают?!", "O"),
        ("h2", "Хозяин: диван был целый! Жилец: он таким и был! А доказательств — ни у кого.", "L"),
        ("h3", "А если приложение? В день заезда сняли диван, стены, счётчики. И оба нажали «Согласен»!", "O"),
        ("h4", "Оплаты записаны. Съехал — сравнили фото. Спора нет!", "L"),
        ("h5", "Отправь другу, который снимает квартиру!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
DARK = rk.DARK
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_WOOD = radial((20, 12, 8), (130, 78, 36), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
SH = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
HAIRS = [(60, 40, 30), (30, 24, 22)]


def sofa(torn=True, w=560):
    im = Image.new("RGBA", (600, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a, b = (78, 132, 196), (98, 154, 218)
    for x in (70, 500): d.rectangle([x, 280, x + 30, 322], fill=(92, 60, 36))
    d.rounded_rectangle([40, 20, 560, 230], 50, fill=a)
    d.rounded_rectangle([70, 150, 300, 270], 28, fill=b); d.rounded_rectangle([304, 150, 530, 270], 28, fill=b)
    d.rounded_rectangle([8, 110, 92, 292], 38, fill=(66, 116, 176)); d.rounded_rectangle([508, 110, 592, 292], 38, fill=(66, 116, 176))
    if torn:
        d.polygon([(350, 52), (376, 78), (402, 60), (420, 92), (452, 84), (428, 120), (440, 142), (402, 128), (374, 146), (376, 112), (344, 98)], fill=(250, 236, 200))
        d.line([(352, 54), (440, 140)], fill=(190, 160, 110), width=5)
    return im.resize((w, int(330 * w / 600)), Image.LANCZOS)


def meter():
    im = Image.new("RGBA", (220, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, 216, 186], 24, fill=(236, 238, 242), outline=(170, 175, 186), width=5)
    d.rounded_rectangle([26, 34, 194, 92], 10, fill=INK); center(d, 110, 63, "04 182", F("Black", 40), WHITE)
    d.text((32, 116), "кВт·ч", font=F("Bold", 30), fill=GREY); d.ellipse([160, 116, 190, 146], fill=RED)
    return im


def wall():
    im = Image.new("RGBA", (220, 190), (244, 226, 200, 255)); d = ImageDraw.Draw(im)
    for x in range(0, 220, 44): d.rectangle([x, 0, x + 20, 190], fill=(236, 212, 180))
    d.rectangle([60, 34, 160, 110], fill=(150, 196, 232), outline=(120, 84, 52), width=8); d.polygon([(70, 102), (108, 60), (150, 102)], fill=(96, 160, 110))
    d.rectangle([0, 168, 220, 190], fill=(150, 104, 66))
    return im


def gavel(hit):
    im = Image.new("RGBA", (760, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([366, 320, 394, 550], 14, fill=(150, 98, 52)); d.rounded_rectangle([270, 250, 490, 350], 24, fill=(120, 72, 36))
    for x in (296, 448): d.rectangle([x, 250, x + 16, 350], fill=(226, 178, 80))
    return im.rotate(82 if hit else 30, resample=Image.BICUBIC, center=(380, 540))


def tag(s, col, size=44): return pill([s], F("Black", size), WHITE, col + (255,), pad=(28, 14), radius=24)


def photo(d, im, x, y, w, h, pic, label):
    d.rounded_rectangle([x, y, x + w, y + h], 22, fill=(228, 232, 240))
    k = min((w - 20) / pic.width, (h - 60) / pic.height); p = pic.resize((int(pic.width * k), int(pic.height * k)), Image.LANCZOS)
    im.alpha_composite(p, (int(x + (w - p.width) / 2), int(y + 8 + (h - 56 - p.height) / 2)))
    center(d, x + w / 2, y + h - 26, label, F("Bold", 26), INK)


def app_in(n, ok):
    """Экран «День заезда»: n фото, ok — сколько сторон согласились (0..2)"""
    im, d = phone_frame("Моя аренда", "День заезда · 2 марта", accent=PUR)
    if n > 0: photo(d, im, 40, 230, 540, 300, sofa(True), "Диван: дырка уже есть")
    if n > 1: photo(d, im, 40, 546, 262, 236, wall(), "Стены")
    if n > 2: photo(d, im, 318, 546, 262, 236, meter(), "Счётчик")
    for i, nm in enumerate(["Хозяин", "Жилец"]):
        y = 806 + i * 146; on = ok > i
        d.rounded_rectangle([40, y, 580, y + 126], 30, fill=GRN if on else (205, 210, 218))
        d.text((70, y + 16), nm, font=F("SemiBold", 30), fill=WHITE if on else (110, 115, 125)); d.text((70, y + 54), "Согласен ✓" if on else "Согласен?", font=F("Black", 46), fill=WHITE if on else (110, 115, 125))
    return im


def app_pay(k):
    im, d = phone_frame("Моя аренда", "Ноябрь", accent=GRN)
    for i, (a, b, col) in enumerate([("Аренда", "Click ✓", BLU), ("Свет", "оплачено ✓", ORG), ("Газ", "оплачено ✓", PINK)]):
        if k > .04 + i * .1: card(d, 40, 226 + i * 122, 540, 108, a, b, col=col, vcol=GRN)
    if k > .42:
        d.text((44, 604), "Сравнение фото", font=F("Black", 38), fill=INK)
        photo(d, im, 40, 660, 262, 220, sofa(True), "Заезд"); photo(d, im, 318, 660, 262, 220, sofa(True), "Выезд")
    if k > .6:
        d.rounded_rectangle([40, 900, 580, 968], 24, fill=(222, 246, 228)); center(d, 310, 934, "Совпадает ✓", F("Black", 40), GRN)
    if k > .74:
        d.rounded_rectangle([40, 986, 580, 1110], 34, fill=GRN); center(d, 310, 1026, "Залог вернуть", F("SemiBold", 32), WHITE); center(d, 310, 1072, "3 000 000 сум", F("Black", 46), WHITE)
    return im


def s1(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Залог 3 000 000 —", "не отдают?!"], F("Black", 84), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    paste_c(c, SH, W / 2, 800 + math.sin(t * 10) * 6, 0.66)
    paste_c(c, sofa(True, 720), W / 2, 1310, pop((t - .25) / .25))
    if t > 1.1: paste_c(c, tag("Это не я!", ORG, 50), 830, 1120, pop((t - 1.1) / .2))
    return c


def s2(t, T):
    c = G_WOOD.copy(); k = t / T
    paste_c(c, pill(["СУД: кто порвал диван?"], F("Black", 70), WHITE, (60, 34, 18, 255)), W / 2, 220, pop(t / .25))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], W / 2, 560, 0.5)
    hit = (t * 1.6) % 1 < .22
    paste_c(c, gavel(hit), 950, 560, 0.62)
    paste_c(c, kid((120, 70, 60), "cry", hair=HAIRS[1]), 220, 1010, 1.35); paste_c(c, kid(BLU, "cry", hair=HAIRS[0]), 860, 1010, 1.35)
    paste_c(c, tag("Хозяин", (120, 70, 60)), 220, 1200); paste_c(c, tag("Жилец", BLU), 860, 1200)
    if k > .03: paste_c(c, pill(["«Был целый!»"], F("Black", 50), INK, WHITE + (255,)), 280, 812, pop((k - .03) / .06))
    if k > .34: paste_c(c, pill(["«Таким и был!»"], F("Black", 50), INK, WHITE + (255,)), 790, 812, pop((k - .34) / .06))
    paste_c(c, sofa(True, 330), W / 2, 1040)
    if k > .64: paste_c(c, pill(["Доказательств: 0"], F("Black", 76), WHITE, RED + (255,)), W / 2, 1370, pop((k - .64) / .07))
    return c


def s3(t, T):
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["День заезда:", "сняли — и согласились"], F("Black", 68), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 240, pop(t / .25))
    n = sum(k > a for a in (.16, .42, .52)); ok = sum(k > a for a in (.72, .8))
    paste_c(c, app_in(n, ok), 630, 1000, 0.84, min(1, t / .3))
    for a in (.16, .42, .52):
        if 0 < k - a < .025: paste_c(c, Image.new("RGBA", (W, H), (255, 255, 255, 110)), W / 2, H / 2)
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Спорить не о чем ✓"], F("Black", 76), WHITE, GRN + (255,)), W / 2, 210, pop(t / .25))
    paste_c(c, app_pay(k), 610, 950, 0.94, min(1, t / .25))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 170, 1400, 0.26)
    return c


def s5(t, T):
    c = DARK.copy(); cta(c, ["Отправь другу,", "который снимает", "квартиру"], t, WAVE, size=84); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/dp_scenes", seed=599, frames=fr, tail=1.1)
