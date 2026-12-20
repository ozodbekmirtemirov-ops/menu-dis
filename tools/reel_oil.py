"""r1 20.12 (12:40): «Заплатил за замену масла — а масло старое?!» — «расследование» (ноутбук-детектив) + идея приложения для автосервиса, ~22 с.
Машина + чёрное масло на щупе → улика: только бумажный чек → приложение: этапы с фото (старое/новое масло, фильтр) →
история машины + напоминание через 8000 км, «Дело закрыто» → CTA «Отправь другу, у которого автосервис».
Usage: reel_oil.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
_a = sys.argv; sys.argv = [_a[0], '', '']
from reel_wardrobe import hat, lens, G_NOIR
sys.argv = _a
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("a1", "Заплатил за замену масла — а масло старое?!", "O"),
        ("a2", "Начинаем расследование. Мастер говорит: «поменяли». А доказательство — только бумажный чек.", "L"),
        ("a3", "А если приложение для автосервиса? Каждый этап — с фото: старое масло, новое, фильтр.", "O"),
        ("a4", "Вся история машины — в телефоне. А через 8000 км — напоминание о замене.", "L"),
        ("a5", "Отправь другу, у которого автосервис!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_GAR = radial((14, 12, 10), (150, 90, 30), cy=0.5, r=1050).convert("RGBA")
G_BLU = radial((6, 12, 26), (30, 90, 190), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
OIL_OLD, OIL_NEW = (30, 24, 18), (232, 172, 40)


def car(col=(236, 238, 244)):
    im = Image.new("RGBA", (900, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 160, 860, 330], 60, fill=col)
    d.polygon([(220, 170), (300, 60), (600, 60), (700, 170)], fill=col)
    d.polygon([(250, 165), (318, 80), (440, 80), (440, 165)], fill=(140, 190, 230)); d.polygon([(460, 165), (460, 80), (590, 80), (660, 165)], fill=(140, 190, 230))
    d.rectangle([40, 250, 860, 262], fill=(200, 202, 212))
    for x in (210, 690): d.ellipse([x - 78, 260, x + 78, 416], fill=(30, 30, 34)); d.ellipse([x - 38, 300, x + 38, 376], fill=(170, 172, 180))
    d.ellipse([800, 200, 850, 236], fill=(255, 236, 160)); d.rounded_rectangle([40, 196, 80, 230], 10, fill=(220, 50, 50))
    return im


def drop(col, s=160):
    im = Image.new("RGBA", (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(100, 10), (30, 150), (170, 150)], fill=col); d.ellipse([28, 90, 172, 240], fill=col)
    d.ellipse([60, 130, 90, 170], fill=(255, 255, 255, 90))
    return im.resize((s, int(260 * s / 200)), Image.LANCZOS)


def receipt():
    im = Image.new("RGBA", (520, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, 0), (520, 0), (520, 520)] + [(520 - i * 40 - 20, 560 if i % 2 == 0 else 520) for i in range(13)] + [(0, 520)]
    d.polygon(pts, fill=(250, 248, 240))
    d.text((40, 36), "АВТОСЕРВИС", font=F("Black", 44), fill=INK); d.text((40, 100), "Чек № 0371", font=F("SemiBold", 32), fill=GREY)
    for i in range(3): d.line([40, 170 + i * 4, 480, 170 + i * 4], fill=(220, 220, 226), width=1)
    d.text((40, 200), "Замена масла", font=F("Bold", 40), fill=INK); d.text((40, 260), "450 000 сум", font=F("Black", 54), fill=INK)
    d.text((40, 350), "Фото: нет", font=F("Bold", 40), fill=RED); d.text((40, 410), "Доказательств: нет", font=F("Bold", 40), fill=RED)
    return im.rotate(4, expand=True, resample=Image.BICUBIC)


def det(c, x, y, sc, expr, on):
    L = LAP[(expr, on)]; paste_c(c, L, x, y, sc); paste_c(c, hat(int(L.width * sc * .52)), x, y - L.height * sc * .5)


def s1(t, T):
    c = G_GAR.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Масло поменяли —", "а оно старое?!"], F("Black", 88), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 290, pop((t + .12) / .28))
    z = max(0, min(1, (1.0 - t) / .3))
    paste_c(c, car(), W / 2, 1360, 1, min(1, t / .3))
    if t > .5: paste_c(c, drop(OIL_OLD, 170), 860, 980 + math.sin(t * 5) * 10, 1, pop((t - .5) / .2))
    paste_c(c, SHK, W / 2 - 160 * (1 - z), 860 - 60 * (1 - z) + math.sin(t * 10) * 6, 0.36 + .38 * z)
    return c


def s2(t, T):
    c = G_NOIR.copy(); k = t / T
    paste_c(c, pill(["РАССЛЕДОВАНИЕ"], F("Black", 76), INK, YEL + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, pill(["Мастер: «Поменяли!»"], F("Bold", 52), WHITE, (40, 40, 52, 255)), W / 2, 380, pop((k - .1) / .08))
    if k > .35: paste_c(c, receipt(), 380, 820, 1, pop((k - .35) / .08))
    if k > .55:
        lx = 380 + math.sin(t * 2) * 50; paste_c(c, lens(110), lx + 70, 900, 1, min(1, (k - .55) / .08))
    det(c, 860, 1320, 0.5, "wide" if k > .5 else "smug", talking(t) and t < T - .3)
    return c


STEPS = [("Старое масло", OIL_OLD, "слито · фото 14:02"), ("Новое масло", OIL_NEW, "залито · фото 14:10"), ("Фильтр", (90, 150, 230), "заменён · фото 14:12")]


def app(k):
    im, d = phone_frame("Автосервис", "Nexia 3 · 01 A 777 AA", accent=ORG)
    for i, (nm, col, sub) in enumerate(STEPS):
        y = 230 + i * 250; ok = k > .12 + i * .2
        d.rounded_rectangle([40, y, 580, y + 220], 30, fill=WHITE, outline=(226, 226, 234), width=2)
        d.rounded_rectangle([64, y + 24, 236, y + 196], 24, fill=col if ok else (232, 232, 238))
        if ok:
            d.ellipse([110, y + 60, 190, y + 160], fill=tuple(min(255, v + 40) for v in col)); center(d, 150, y + 110, "📷" if False else "", F("Black", 30), WHITE)
        d.text((256, y + 50), nm, font=F("Black", 34), fill=INK)
        d.text((256, y + 106), sub if ok else "ожидает", font=F("SemiBold", 28), fill=GRN if ok else GREY)
        if ok: d.ellipse([510, y + 150, 560, y + 200], fill=GRN); center(d, 535, y + 175, "✓", F("Black", 34), WHITE)
    if k > .78:
        d.rounded_rectangle([40, 990, 580, 1110], 30, fill=GRN); center(d, 310, 1050, "Готово · 450 000 · Click", F("Black", 36), WHITE)
    return im


def s3(t, T):
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Каждый этап — с фото"], F("Black", 74), WHITE, ORG + (255,)), W / 2, 230, pop(t / .2))
    paste_c(c, app(k), 640, 1020, 0.84, min(1, t / .3)); paste_c(c, PH, 170, 1340, 0.3)
    return c


HIST = [("20.12.2026", "Масло + фильтр", "142 000 км"), ("05.07.2026", "Колодки", "134 500 км"), ("12.03.2026", "Масло", "128 000 км")]


def hist():
    im, d = phone_frame("История машины", "Nexia 3", accent=ORG)
    for i, (dt, w, km) in enumerate(HIST):
        y = 230 + i * 160
        d.rounded_rectangle([40, y, 580, y + 136], 28, fill=WHITE, outline=(226, 226, 234), width=2)
        d.text((70, y + 20), w, font=F("Black", 40), fill=INK); d.text((70, y + 78), f"{dt} · {km}", font=F("SemiBold", 28), fill=GREY)
    return im


def stamp():
    im = Image.new("RGBA", (620, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 612, 192], 30, outline=GRN, width=12); center(d, 310, 100, "ДЕЛО ЗАКРЫТО", F("Black", 72), GRN)
    return im.rotate(-8, expand=True, resample=Image.BICUBIC)


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, hist(), W / 2, 760, 0.62, min(1, t / .25))
    if k > .35: paste_c(c, notif("Через 8 000 км — замена масла", "Автосервис · напоминание", "!", ORG, w=960), W / 2, 1220, pop((k - .35) / .08))
    if k > .62: paste_c(c, stamp(), W / 2, 1450, pop((k - .62) / .08))
    det(c, 900, 420, 0.32, "smug", talking(t) and t < T - .3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу,", "у которого", "автосервис"], t, WAVE, size=80); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/oil_scenes", seed=673, frames=fr, tail=1.1)
