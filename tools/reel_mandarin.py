"""r1 26.12 (12:40): «31 декабря близко. Кто съел все мандарины?» — детектив с неожиданной развязкой (семейный юмор), без двух цифр в крючке.
Ваза пустая → ноутбук-детектив: корки под диваном → папа/сестра/бабушка «только одну» → камера 02:14: к вазе шёл… сам Озод →
«я думал, мне это снилось!» → My Week: 30 дек — купить мандарины. И спрятать! Голоса: Dmitry (Озод), cartesia Alexei (ноутбук).
voice_dir: m1..m6.wav (после voice_prep). Usage: reel_mandarin.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("m1", "Вчера было 3 кило мандаринов. Сегодня — ни одного!", "O"),
        ("m2", "Начинаю расследование. Улика №1: корки под диваном.", "L"),
        ("m3", "Папа: «Я только одну». Сестра: «Одну». Бабушка: «Одну!»", "O"),
        ("m4", "А ночью, в 02:14, к вазе подходил… ты.", "L"),
        ("m5", "Я?! Я думал, мне это снилось!", "O"),
        ("m6", "Ладно. My Week: 30 декабря — купить мандарины. И спрятать!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
MAN = (255, 140, 20)
G_ORG = radial((26, 10, 4), (220, 100, 20), cy=0.45, r=1100).convert("RGBA")
G_NOIR = radial((10, 10, 16), (80, 60, 120), cy=0.45, r=1000).convert("RGBA")
G_CAM = radial((4, 14, 10), (30, 90, 60), cy=0.45, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); NEU = character("neutral", "down"); HAP = character("happy", "phone")
SLP = character("sleepy", "down"); WAVE = character("happy", "wave")


def mandarin(r=60, rot=0):
    s = r * 2 + 30; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse([c - r, c - r * .9, c + r, c + r * .9], fill=MAN)
    d.ellipse([c - r * .55, c - r * .65, c - r * .1, c - r * .3], fill=(255, 190, 90))
    d.ellipse([c - 6, c - r * .9 - 4, c + 6, c - r * .9 + 8], fill=(90, 60, 20))
    d.polygon([(c + 4, c - r * .9), (c + r * .6, c - r * 1.15), (c + r * .25, c - r * .75)], fill=(60, 170, 70))
    return im.rotate(rot, resample=Image.BICUBIC)


def peel(s=90, rot=0):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.chord([4, 10, s - 4, s - 10], 200, 340, fill=MAN); d.chord([16, 22, s - 16, s - 4], 200, 340, fill=(255, 230, 190))
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)


def bowl(n, w=560):
    im = Image.new("RGBA", (w, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pos = [(150, 190), (280, 175), (410, 190), (215, 120), (345, 120), (280, 70)][:n]
    for i, (x, y) in enumerate(pos): im.alpha_composite(mandarin(70, i * 23 - 30), (x - 85, y - 85))
    d.chord([20, 80, w - 20, 400], 0, 180, fill=(70, 130, 210)); d.rounded_rectangle([20, 228, w - 20, 252], 12, fill=(110, 170, 240))
    d.ellipse([w / 2 - 90, 380, w / 2 + 90, 410], fill=(50, 100, 170))
    return im


def hat(w=360):
    im = Image.new("RGBA", (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 110, w, 165], fill=(70, 55, 45)); d.rounded_rectangle([w * .2, 20, w * .8, 140], 40, fill=(90, 70, 55))
    d.rectangle([w * .2, 100, w * .8, 126], fill=(30, 24, 20)); return im


def magnifier(s=260):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.line([s * .62, s * .62, s - 12, s - 12], fill=(90, 60, 40), width=26)
    d.ellipse([10, 10, s * .7, s * .7], fill=(200, 230, 255, 90), outline=(220, 220, 230), width=16); return im


def detective(c, x, y, sc, talk, expr="neutral"):
    lp = LAP[(expr, talk)]; paste_c(c, lp, x, y, sc)
    paste_c(c, hat(int(380 * sc / .6)), x, y - 620 * sc / 2 - 40 * sc / .6, 1)


def sofa(t):
    im = Image.new("RGBA", (W, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 40, 990, 300], 60, fill=(120, 60, 90)); d.rounded_rectangle([60, 180, 1020, 380], 50, fill=(150, 75, 110))
    d.rectangle([120, 380, 160, 430], fill=(60, 30, 40)); d.rectangle([920, 380, 960, 430], fill=(60, 30, 40))
    d.rectangle([0, 430, W, 520], fill=(40, 26, 30))
    for i, (x, r) in enumerate([(260, 20), (420, -40), (560, 70), (700, 10), (820, -60)]):
        if t > .25 + i * .12: im.alpha_composite(peel(90, r), (x - 45, 395))
    return im


def face(kind, s=230):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s / 230
    R = lambda *a: [v * k for v in a]
    hair = {"dad": (40, 30, 24), "sis": (70, 40, 30), "gran": (200, 200, 205)}[kind]
    if kind == "sis": d.ellipse(R(150, 20, 220, 120), fill=hair)
    d.ellipse(R(30, 26, 200, 206), fill=hair); d.ellipse(R(42, 52, 188, 214), fill=(240, 198, 164))
    if kind == "gran": d.pieslice(R(26, 10, 204, 150), 180, 360, fill=(220, 60, 80)); d.polygon(R(26, 80, 60, 80, 36, 150), fill=(220, 60, 80))
    else: d.pieslice(R(36, 30, 194, 130), 180, 360, fill=hair)
    for x in (88, 142): d.ellipse(R(x - 9, 118, x + 9, 138), fill=INK)
    if kind == "gran":
        for x in (88, 142): d.ellipse(R(x - 22, 106, x + 22, 150), outline=(90, 70, 50), width=int(5 * k))
    if kind == "dad": d.rounded_rectangle(R(84, 160, 146, 176), 8, fill=(40, 30, 24))
    d.arc(R(94, 162, 136, 192), 20, 160, fill=(170, 70, 70), width=int(6 * k))
    return im


def suspect(kind, name, t, s=300):
    im = Image.new("RGBA", (s, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, s - 1, 469], 34, fill=(255, 255, 255, 245))
    im.alpha_composite(face(kind, 230), ((s - 230) // 2, 20))
    center(d, s / 2, 290, name, F("Black", 44), INK)
    d.rounded_rectangle([30, 340, s - 30, 440], 30, fill=MAN); center(d, s / 2, 390, "«одну»", F("Black", 44), WHITE)
    return im


def stamp(l1, l2, col=RED, w=820):
    im = Image.new("RGBA", (w, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, w - 6, 294], 26, outline=col, width=14)
    center(d, w / 2, 95, l1, F("Black", 70), col); center(d, w / 2, 210, l2, F("Black", 110), col)
    return im.rotate(-8, expand=True, resample=Image.BICUBIC)


def title(c, lines, t, bg=RED, y=330, size=84):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def s1(t, T):  # крючок: ваза пустая
    c = G_ORG.copy(); title(c, ["МАНДАРИНЫ", "ИСЧЕЗЛИ"], t, RED, 330, 96)
    paste_c(c, bowl(0), 330, 1180, 1)
    for i, (x, y, r) in enumerate([(150, 1000, 20), (520, 960, -50), (300, 940, 80)]): paste_c(c, peel(110, r + t * 30), x, y, 1)
    sh = math.sin(t * 50) * 10 if t < .8 else 0
    paste_c(c, SHK, 800 + sh, 1150, .55)
    return c


def s2(t, T):  # детектив: корки под диваном
    c = G_NOIR.copy(); title(c, ["Улика №1"], t, (90, 70, 55), 300, 84)
    c.alpha_composite(sofa(t / T), (0, 1050))
    detective(c, W / 2, 780, .62, talking(t))
    if t > .6:
        mx = 260 + (t - .6) / max(.1, T - .6) * 560
        paste_c(c, magnifier(), mx, 1400, 1)
    return c


def s3(t, T):  # подозреваемые
    c = G_NOIR.copy(); title(c, ["Подозреваемые"], t, (90, 70, 55), 300, 80)
    for i, (k, n) in enumerate([("dad", "ПАПА"), ("sis", "СЕСТРА"), ("gran", "БАБУШКА")]):
        a = (t - i * T * .28) / .3
        if a > 0: paste_c(c, suspect(k, n, t), 200 + i * 340, 760, pop(a))
    paste_c(c, NEU, W / 2, 1320, .42)
    return c


def s4(t, T):  # камера 02:14
    c = G_CAM.copy(); d = ImageDraw.Draw(c)
    for y in range(0, H, 6): d.line([0, y, W, y], fill=(0, 0, 0, 40))
    d.rectangle([60, 200, W - 60, 1440], outline=(120, 255, 160), width=6)
    d.text((100, 230), "CAM-1  КУХНЯ", font=F("Bold", 46), fill=(120, 255, 160))
    d.text((W - 400, 230), "02:14:07", font=F("Bold", 46), fill=(120, 255, 160))
    if int(t * 2) % 2 == 0: d.ellipse([100, 310, 136, 346], fill=RED); d.text((150, 304), "REC", font=F("Bold", 40), fill=RED)
    paste_c(c, bowl(3), 300, 1150, .9)
    x = 1000 - min(1, t / (T * .7)) * 260
    paste_c(c, SLP, x, 1080, .55)
    if t > T * .55: paste_c(c, stamp("ПОДОЗРЕВАЕМЫЙ:", "ТЫ"), W / 2, 560, pop((t - T * .55) / .25))
    detective(c, 860, 1500, .3, talking(t), "smug")
    return c


def s5(t, T):  # Я?!
    c = G_ORG.copy(); title(c, ["Я?!"], t, RED, 340, 150)
    sh = math.sin(t * 50) * 12 if t < .9 else 0
    paste_c(c, SHK, W / 2 + sh, 1100, .72)
    for i, (x, y) in enumerate([(200, 760), (880, 820), (240, 1350)]): paste_c(c, mandarin(50, t * 90 + i * 60), x, y + math.sin(t * 4 + i) * 20, 1)
    return c


def mw_phone(t):
    im, d = phone_frame("My Week", "30 декабря, ВТ", 600, 1000)
    card(d, 40, 230, 520, 130, "10:00", "Купить мандарины, 3 кг", MAN)
    if t > .7: card(d, 40, 380, 520, 130, "10:30", "Спрятать от всех!", RED)
    if t > 1.4: card(d, 40, 530, 520, 130, "31 дек, 23:00", "Достать на стол", GRN)
    return im


def s6(t, T):  # развязка + My Week + ТЗ
    c = G_GRN.copy(); title(c, ["Дело закрыто"], t, (30, 110, 70), 280, 80)
    paste_c(c, mw_phone(t), 360, 960, .9)
    paste_c(c, WAVE, 850, 1080, .42); paste_c(c, mandarin(56, 10), 850, 760, 1)
    if t > T * .55: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 40), WHITE, PUR + (255,)), W / 2, 1440, pop((t - T * .55) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/mand_scenes", seed=797, frames=fr, tail=1.4)
