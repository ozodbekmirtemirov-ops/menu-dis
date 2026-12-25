"""r1 25.12 (12:40): добрая история «Каждый вечер бабушка ждала у окна…» (без шаблона двух цифр).
Герой Озод (character_v2) видит соседку-бабушку у окна с телефоном → кнопки мелкие, внук в Москве → Озод делает приложение
«одна большая кнопка + фото внука» → внук отвечает через секунду → поворот: внук тоже ждал, думал, бабушка не умеет видео →
тёплый финал + «Отправь тому, кто давно не звонил бабушке».
Usage: reel_granny_call.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
SUBS = [("b1", "Каждый вечер бабушка Мунира сидела у окна с телефоном.", "O"),
        ("b2", "Я спросил: кого вы ждёте? «Внука. Он в Москве. А кнопки такие мелкие…»", "O"),
        ("b3", "Вечером я сделал ей приложение: одна большая кнопка — и фото внука.", "O"),
        ("b4", "Она нажала… и внук ответил через секунду.", "O"),
        ("b5", "Оказалось, он тоже ждал. Думал, бабушка не умеет отвечать на видео.", "O"),
        ("b6", "Отправь тому, кто давно не звонил бабушке.", "O")]
G_NIGHT = radial((6, 8, 22), (40, 50, 120), cy=0.4, r=1100).convert("RGBA")
G_WARM = radial((24, 12, 8), (190, 110, 50), cy=0.45, r=1000).convert("RGBA")
G_PUR = radial((10, 8, 24), (90, 60, 200), cy=0.45, r=1000).convert("RGBA")
OZ_N = character("neutral", "down"); OZ_PH = character("happy", "phone")
SKIN = (236, 196, 160); SCARF = (200, 60, 90)


def granny(mood="wait", s=1.0, phone=True):
    """Бабушка в платке (ro'mol), очки; mood: wait / squint / happy"""
    im = Image.new("RGBA", (520, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 400, 430, 760], 120, fill=(60, 110, 150))
    for i, x in enumerate(range(120, 420, 50)): d.ellipse([x, 470 + (i % 3) * 60, x + 22, 492 + (i % 3) * 60], fill=(240, 220, 120))
    d.ellipse([140, 120, 380, 400], fill=SKIN)
    d.pieslice([110, 70, 410, 330], 180, 360, fill=SCARF)
    d.polygon([(110, 200), (150, 430), (150, 200)], fill=SCARF); d.polygon([(410, 200), (370, 430), (370, 200)], fill=SCARF)
    for x in range(140, 390, 46): d.ellipse([x, 120, x + 16, 136], fill=(255, 220, 120))
    d.rectangle([150, 180, 370, 205], fill=(230, 230, 235))
    for cx in (215, 305):
        d.ellipse([cx - 40, 225, cx + 40, 295], outline=(90, 70, 60), width=7)
        if mood == "squint": d.line([cx - 18, 262, cx + 18, 262], fill=(40, 30, 30), width=8)
        elif mood == "happy": d.arc([cx - 20, 250, cx + 20, 280], 200, 340, fill=(40, 30, 30), width=8)
        else: d.ellipse([cx - 10, 250, cx + 10, 272], fill=(40, 30, 30))
    d.line([255, 260, 265, 260], fill=(90, 70, 60), width=6)
    for x in (180, 340): d.ellipse([x - 18, 305, x + 18, 330], fill=(240, 160, 150))
    if mood == "happy": d.arc([220, 300, 300, 360], 15, 165, fill=(160, 60, 60), width=9)
    else: d.line([235, 345, 285, 345], fill=(160, 60, 60), width=8)
    if phone:
        d.rounded_rectangle([200, 470, 320, 650], 18, fill=(30, 30, 36)); d.rounded_rectangle([210, 482, 310, 638], 12, fill=(120, 170, 255))
        d.ellipse([160, 600, 230, 670], fill=SKIN); d.ellipse([290, 600, 360, 670], fill=SKIN)
    return im.resize((int(520 * s), int(760 * s)), Image.LANCZOS) if s != 1 else im


def grandson(mood="sad", s=1.0):
    im = Image.new("RGBA", (440, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 330, 380, 640], 110, fill=(70, 70, 80))
    d.ellipse([110, 70, 330, 320], fill=(230, 190, 155)); d.pieslice([100, 50, 340, 220], 180, 360, fill=(40, 30, 25))
    for x in (175, 265):
        if mood == "happy": d.arc([x - 18, 175, x + 18, 205], 200, 340, fill=(30, 25, 25), width=8)
        else: d.ellipse([x - 11, 178, x + 11, 202], fill=(30, 25, 25))
    if mood == "happy": d.arc([180, 225, 260, 285], 15, 165, fill=(150, 60, 60), width=9)
    else: d.arc([185, 255, 255, 295], 200, 340, fill=(150, 60, 60), width=8)
    d.rounded_rectangle([170, 400, 270, 560], 16, fill=(30, 30, 36)); d.rounded_rectangle([180, 410, 260, 548], 10, fill=(120, 170, 255))
    return im.resize((int(440 * s), int(640 * s)), Image.LANCZOS) if s != 1 else im


def stars(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(40):
        x = (i * 263) % W; y = (i * 157) % 600; a = int(120 + 120 * math.sin(t * 3 + i))
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 255, 255, a))
    d.ellipse([840, 150, 960, 270], fill=(250, 240, 200))
    return im


def window(mood="wait"):
    im = Image.new("RGBA", (760, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 760, 900], fill=(150, 140, 130)); d.rectangle([50, 50, 710, 850], fill=(255, 210, 130))
    paste_c(im, granny(mood), 380, 520, 0.95)
    d.rectangle([370, 50, 390, 300], fill=(120, 100, 80)); d.rectangle([50, 290, 710, 306], fill=(120, 100, 80))
    d.rectangle([20, 840, 740, 900], fill=(110, 100, 95))
    return im


def s1(t, T):
    c = G_NIGHT.copy(); c.alpha_composite(stars(t))
    d = ImageDraw.Draw(c); d.rectangle([0, 600, W, H], fill=(46, 44, 60))
    for i in range(4):
        for j in range(4): d.rectangle([40 + j * 270, 640 + i * 320, 200 + j * 270, 820 + i * 320], fill=(30, 30, 44))
    paste_c(c, window(), W / 2, 1100, 0.9 + 0.06 * min(1, t / T))
    paste_c(c, pill(["Каждый вечер бабушка", "ждала у окна…"], F("Black", 78), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 300, pop((t + .15) / .28))
    if t > .3: paste_c(c, pill(["21:00"], F("Black", 52), INK, WHITE + (255,)), 190, 540, pop((t - .3) / .25))
    return c


def tiny_phone():
    im, d = phone_frame("Контакты", "247 номеров")
    for i in range(48):
        x = 40 + (i % 8) * 68; y = 220 + (i // 8) * 70
        d.rounded_rectangle([x, y, x + 52, y + 52], 12, fill=[BLU, GRN, ORG, PINK, (150, 90, 230), GREY][i % 6])
    for i in range(6): d.text((50, 660 + i * 70), "Абдулла  Азиз  Акмал  Алишер", font=F("Medium", 22), fill=(120, 120, 130))
    return im


TINY = tiny_phone()


def s2(t, T):
    c = G_WARM.copy()
    paste_c(c, TINY, 360, 1020, 0.85, min(1, t / .25))
    paste_c(c, granny("squint", phone=False), 830, 1050, 0.55)
    paste_c(c, OZ_N, 850, 1480, 0.3)
    paste_c(c, pill(["«Внук в Москве…", "а кнопки мелкие»"], F("Black", 74), WHITE, (0, 0, 0, 190), colors=[WHITE, YEL]), W / 2, 290, pop(t / .25))
    return c


GS_FACE = grandson("happy").resize((300, 436), Image.LANCZOS).crop((0, 0, 300, 300))


def big_app(k, pressed=False):
    im, d = phone_frame("Позвонить внуку", "бабушка Мунира")
    r = 200 + (16 * math.sin(k * 14) if pressed else 0)
    d.ellipse([310 - r, 600 - r, 310 + r, 600 + r], fill=GRN)
    mask = Image.new("L", (300, 300), 0); ImageDraw.Draw(mask).ellipse([0, 0, 300, 300], fill=255)
    im.paste(GS_FACE, (160, 450), mask)
    center(d, 310, 880, "Азиз", F("Black", 72), INK); center(d, 310, 970, "нажмите один раз", F("SemiBold", 34), GREY)
    return im


def s3(t, T):
    c = G_PUR.copy()
    paste_c(c, OZ_PH, 230, 1320, 0.55)
    paste_c(c, big_app(t / T), 700, 1000, 0.76, min(1, t / .3))
    paste_c(c, pill(["Одна кнопка —", "и фото внука"], F("Black", 80), WHITE, GRN + (255,), colors=[WHITE, YEL]), W / 2, 280, pop(t / .25))
    return c


def call_screen(t, who="grandson"):
    im, d = phone_frame("Видеозвонок", "00:0" + str(int(t) % 10))
    d.rounded_rectangle([40, 210, 580, 1000], 40, fill=(200, 220, 240) if who == "grandson" else (255, 210, 130))
    if who == "grandson": paste_c(im, grandson("happy"), 310, 640, 1.0)
    else: paste_c(im, granny("happy", phone=False), 310, 680, 0.9)
    d.ellipse([250, 1030, 370, 1150], fill=RED); center(d, 310, 1090, "X", F("Black", 50), WHITE)
    return im


def s4(t, T):
    c = G_WARM.copy()
    if t < .7:
        paste_c(c, big_app(t, True), W / 2, 1000, 0.85); d = ImageDraw.Draw(c)
        for i in range(3):
            r = ((t * 2 + i / 3) % 1) * 500
            d.ellipse([W / 2 - r, 1000 - r, W / 2 + r, 1000 + r], outline=(255, 255, 255, int(200 * (1 - r / 500))), width=6)
    else:
        paste_c(c, call_screen(t), W / 2, 1000, 0.85, min(1, (t - .7) / .2))
    paste_c(c, pill(["Ответил через", "секунду!"], F("Black", 82), WHITE, (0, 0, 0, 190), colors=[WHITE, YEL]), W / 2, 280, pop(t / .25))
    return c


def s5(t, T):
    c = G_NIGHT.copy(); d = ImageDraw.Draw(c)
    d.rectangle([0, 520, W, 1500], fill=(190, 210, 235))
    for i in range(60):
        x = (i * 211 + math.sin(t + i) * 20) % W; y = 520 + (i * 137 + t * 90) % 980
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=WHITE)
    d.rectangle([0, 520, W, 540], fill=(120, 100, 80)); d.rectangle([0, 1480, W, 1500], fill=(120, 100, 80))
    paste_c(c, pill(["МОСКВА"], F("Black", 44), WHITE, (40, 60, 120, 255)), 190, 610)
    paste_c(c, grandson("sad" if t < T * .45 else "happy"), W / 2, 1120, 1.1)
    paste_c(c, pill(["Он тоже ждал…"], F("Black", 86), WHITE, PINK + (255,)), W / 2, 260, pop(t / .25))
    if t > T * .4: paste_c(c, pill(["«бабушка не умеет видео»"], F("Bold", 50), INK, WHITE + (255,)), W / 2, 410, pop((t - T * .4) / .25))
    return c


def heart(s, col=PINK):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s * .55, s * .55], fill=col); d.ellipse([s * .45, 0, s, s * .55], fill=col)
    d.polygon([(s * .03, s * .38), (s * .97, s * .38), (s / 2, s * .95)], fill=col); return im


def s6(t, T):
    c = G_WARM.copy()
    paste_c(c, call_screen(t, "grandson"), 290, 1080, 0.6)
    paste_c(c, call_screen(t, "granny"), 790, 1080, 0.6)
    for i in range(6):
        y = 1560 - ((t * 220 + i * 160) % 900); paste_c(c, heart(70), 110 + i * 172, y, 1, max(0, min(1, (y - 700) / 300)))
    paste_c(c, pill(["Отправь тому, кто давно", "не звонил бабушке"], F("Black", 66), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 270, pop(t / .25))
    if t > .4: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), WHITE, PUR + (255,)), W / 2, 470, pop((t - .4) / .25))
    if t > .8: paste_c(c, pill(["+998 90 970 06 03"], F("SemiBold", 38), WHITE, (0, 0, 0, 160)), W / 2, 570, 1, min(1, (t - .8) / .3))
    return c


if __name__ == "__main__":
    VD, OUT = sys.argv[1], sys.argv[2]
    LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/gc_scenes", seed=761, frames=fr, tail=1.3)
