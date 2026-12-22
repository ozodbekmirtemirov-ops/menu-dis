"""r1 22.12 (12:40): «Ремонт: обещали 2 недели — а уже 3-й месяц?!» — до/после + идея приложения для ремонтной бригады, ~22 с.
Голая комната, календарь 11 недель → чат прораба «плитка не приехала / мастер заболел / завтра точно», оплачено 45 млн →
«за что заплатили?» → приложение: этапы с фото и сроками, оплата по этапам через Click → CTA «другу, у которого ремонт „почти закончили“».
Usage: reel_remont.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("p1", "Ремонт квартиры. Обещали 2 недели — а идёт уже 3-й месяц?!", "O"),
        ("p2", "Прораб: «Плитка не приехала», «мастер заболел», «завтра точно». А деньги уже отданы.", "L"),
        ("p3", "И непонятно: что сделали, что нет — и за что мы вообще заплатили!", "O"),
        ("p4", "В приложении для ремонтной бригады — этапы с фото и сроками. Оплата по этапам через Click: сделали — заплатил.", "L"),
        ("p5", "Отправь другу, у которого ремонт «почти закончили»!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_REM = radial((22, 14, 8), (190, 110, 40), cy=0.45, r=1050).convert("RGBA")
G_CHT = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); SAD = character("sad", "phone")


def room(t=0, done=False, w=900, h=700):
    """Комната в ремонте: голые стены, лестница, ведро; done=True — готовая"""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(236, 226, 205) if done else (150, 145, 140))
    fh = int(h * .24); d.rectangle([0, h - fh, w - 1, h - 1], fill=(170, 120, 80) if done else (110, 105, 100))
    if not done:
        for x, y, r in [(120, 140, 70), (520, 90, 90), (700, 300, 60), (300, 330, 50)]:
            d.ellipse([x - r, y - r * .6, x + r, y + r * .6], fill=(120, 115, 110))
        for i in range(5):  # провода
            d.line([60 + i * 170, 0, 70 + i * 170 + math.sin(t * 3 + i) * 8, 60], fill=(30, 30, 30), width=6)
        # лестница
        d.line([600, 230, 520, h - 60], fill=(200, 160, 60), width=16); d.line([720, 230, 800, h - 60], fill=(200, 160, 60), width=16)
        for k in range(5):
            y = 280 + k * 80; d.line([600 - (y - 230) * .19, y, 720 + (y - 230) * .19, y], fill=(200, 160, 60), width=12)
        # ведро
        d.polygon([(140, h - 210), (260, h - 210), (245, h - 80), (155, h - 80)], fill=(240, 240, 245)); d.ellipse([140, h - 225, 260, h - 195], fill=(90, 160, 240))
        # плитка в коробке
        d.rectangle([330, h - 200, 470, h - 90], fill=(200, 160, 110)); center(d, 400, h - 145, "?", F("Black", 60), RED)
    else:
        for i in range(6): d.rectangle([i * w / 6 + 4, h - fh, (i + 1) * w / 6 - 4, h - 6], outline=(150, 100, 60), width=4)
        d.rounded_rectangle([w * .1, h * .17, w * .37, h * .54], 16, fill=(160, 210, 255), outline=WHITE, width=12)
        d.rounded_rectangle([w * .58, h * .4, w * .91, h * .78], 30, fill=(120, 90, 200))
        d.ellipse([w * .47, h * .06, w * .53, h * .14], fill=(255, 230, 140))
    return im


def calendar(n):
    im = Image.new("RGBA", (420, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 419, 299], 36, fill=WHITE); d.rounded_rectangle([0, 0, 419, 90], 36, fill=RED); d.rectangle([0, 50, 419, 90], fill=RED)
    center(d, 210, 46, "Ремонт идёт", F("Black", 40), WHITE)
    center(d, 210, 170, f"{n} нед.", F("Black", 92), INK); center(d, 210, 250, "обещали 2", F("Bold", 34), GREY)
    return im


def s1(t, T):
    c = G_REM.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Обещали 2 недели —", "а уже 3-й месяц?!"], F("Black", 72), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 250, pop((t + .12) / .28))
    paste_c(c, room(t), W / 2, 900, min(1, .3 + t / .6) * .95)
    n = min(11, 2 + int(max(0, t - .4) * 6))
    paste_c(c, calendar(n), 820, 1330, pop((t - .5) / .25) * .8)
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 - 330 * (1 - z), 1340 - 90 * z + math.sin(t * 10) * 6, 0.36 + .38 * z)
    return c


CHAT = [("Прораб Бахтиёр", "Плитка не приехала", ORG), ("Прораб Бахтиёр", "Мастер заболел", ORG), ("Прораб Бахтиёр", "Завтра точно!", ORG)]


def s2(t, T):
    c = G_CHT.copy(); k = t / T
    paste_c(c, pill(["Чат «Ремонт»"], F("Black", 66), WHITE, (0, 0, 0, 0)), W / 2, 220, pop(t / .25))
    for i, (n, s, col) in enumerate(CHAT):
        a = .05 + i * .16
        if k > a: paste_c(c, msg(n, s, col), W / 2, 430 + i * 170, pop((k - a) / .05))
    if k > .62:
        paste_c(c, pill(["Оплачено:", "45 млн сум"], F("Black", 66), WHITE, RED + (255,), colors=[WHITE, YEL]), 700, 1150, pop((k - .62) / .06))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, 250, 1330, 0.45)
    return c


Q = ["Демонтаж", "Электрика", "Стяжка", "Плитка", "Покраска"]


def s3(t, T):
    c = G_RED.copy(); k = t / T
    paste_c(c, pill(["А что уже", "сделали?"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 230, pop(t / .25))
    for i, q in enumerate(Q):
        if k > .05 + i * .1:
            paste_c(c, pill([f"{q}   ?"], F("Bold", 50), INK, WHITE + (245,), pad=(40, 20)), 620, 470 + i * 120, pop((k - .05 - i * .1) / .06))
    if k > .6: paste_c(c, pill(["За что", "заплатили?!"], F("Black", 60), INK, YEL + (255,)), 640, 1180, pop((k - .6) / .08))
    paste_c(c, SAD, 220, 1300 + math.sin(t * 6) * 6, 0.42)
    return c


STG = [("Демонтаж", "✓ фото · 3 дня", GRN, "✓"), ("Электрика", "✓ фото · 5 дней", GRN, "✓"), ("Стяжка", "в работе · до 28.12", ORG, "…"),
       ("Плитка", "ждёт · с 29.12", GREY, "4"), ("Покраска", "ждёт · с 05.01", GREY, "5")]


def app(k):
    im, d = phone_frame("Ремонт · кв. 47", "этапы, фото, сроки", accent=ORG)
    n = int(k * 7) + 1
    for i, (nm, st, col, g) in enumerate(STG[:n]):
        y = 230 + i * 118; d.rounded_rectangle([40, y, 580, y + 100], 28, fill=(244, 244, 248))
        d.ellipse([58, y + 22, 114, y + 78], fill=col); center(d, 86, y + 50, g, F("Black", 34), WHITE)
        d.text((134, y + 12), nm, font=F("Bold", 36), fill=INK); d.text((134, y + 56), st, font=F("SemiBold", 28), fill=col if col != GREY else (120, 120, 130))
        if col == GRN: d.rounded_rectangle([470, y + 18, 560, y + 82], 14, fill=(200, 225, 245))
    if k > .75: card(d, 40, 850, 540, 112, "Оплата по этапам · Click", "2 из 5 оплачено ✓", col=GRN)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Сделали —", "заплатил"], F("Black", 80), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 210, pop(t / .2))
    paste_c(c, app(k), 620, 1010, 0.8, min(1, t / .3))
    if k > .5: paste_c(c, room(t, done=True, w=420, h=330), 190, 640, pop((k - .5) / .1) * .75)
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу,", "у которого ремонт", "«почти закончили»"], t, WAVE, size=78); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/rem_scenes", seed=721, frames=fr, tail=1.1)
