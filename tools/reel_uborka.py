"""r2 30.12 (20:10): «Мама: „Завтра генеральная уборка!“ А в чате — тишина». Семейный юмор + групповой чат (механика «Буду!»/«Майонез»).
Брат «на смене», сестра «маникюр», папа «в гараже» → мама пишет ещё одно сообщение: «Кто придёт первым — тому первый кусок наполеона» →
через 10 минут дома все, даже папа → Озод делает маме список в My Week. Голоса: Dmitry (b1–b3, b5, b6; atempo 1.3), мама inworld Svetlana (b4; 1.15).
Usage: reel_uborka.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("b1", "30 декабря. Мама пишет в семейный чат: «Завтра генеральная уборка!»", "O"),
        ("b2", "Брат: «я на смене». Сестра: «у меня маникюр». Папа: «я в гараже».", "O"),
        ("b3", "И тогда мама пишет ещё одно сообщение…", "O"),
        ("b4", "Кто придёт первым — тому первый кусок наполеона.", "M"),
        ("b5", "Через десять минут дома все. Даже папа. Без гаража.", "O"),
        ("b6", "А я сделал маме список в My Week: у каждого своё дело и галочка. Отправь в семейный чат, где все вдруг заняты.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((6, 10, 26), (40, 90, 200), cy=0.42, r=1100).convert("RGBA")
G_YEL = radial((24, 18, 6), (190, 140, 30), cy=0.45, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SKIN = (236, 196, 160)
SHK = character("shock", "up"); PHN = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")


def woman(mood="talk", hair=(58, 34, 26), dress=(150, 90, 230), mouth=True):
    """Мама 560x900 (копия из reel_teacher_gift.py, без телефона)"""
    im = Image.new("RGBA", (1120, 1800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda *a: [v * 2 for v in a]
    d.rounded_rectangle(R(116, 90, 444, 600), 300, fill=hair)
    d.rounded_rectangle(R(126, 500, 434, 896), 150, fill=dress)
    d.rounded_rectangle(R(240, 420, 320, 540), 60, fill=(222, 172, 136)); d.polygon(R(214, 498, 346, 498, 280, 590), fill=(222, 172, 136))
    d.ellipse(R(152, 150, 408, 470), fill=SKIN)
    d.pieslice(R(134, 96, 426, 420), 180, 360, fill=hair); d.pieslice(R(150, 190, 410, 330), 180, 300, fill=SKIN)
    d.polygon(R(134, 250, 172, 250, 160, 470, 130, 500), fill=hair); d.polygon(R(426, 250, 388, 250, 400, 470, 430, 500), fill=hair)
    for x in (224, 336):
        r = 21
        d.ellipse(R(x - 24, 308 - r, x + 24, 308 + r), fill=WHITE); d.ellipse(R(x - 13, 296, x + 13, 322), fill=(66, 40, 28)); d.ellipse(R(x + 1, 299, x + 8, 306), fill=WHITE)
        d.arc(R(x - 27, 300 - r, x + 27, 336), 200, 340, fill=INK, width=10)
        d.arc(R(x - 30, 258 if mood == "talk" else 270, x + 30, 298 if mood == "talk" else 300), 205, 335, fill=hair, width=13)
        d.ellipse(R(x - 34 + (-14 if x < 280 else 14), 346, x + 34 + (-14 if x < 280 else 14), 380), fill=(246, 164, 150))
    d.arc(R(268, 330, 292, 356), 20, 160, fill=(206, 150, 116), width=7)
    if mouth: d.ellipse(R(252, 382, 308, 432), fill=(140, 34, 44)); d.ellipse(R(264, 410, 296, 430), fill=(236, 120, 120))
    else: d.arc(R(248, 376, 312, 416), 20, 160, fill=(190, 50, 70), width=13)
    for x in (146, 414): d.ellipse(R(x - 9, 400, x + 9, 422), fill=(255, 210, 90))
    d.rounded_rectangle(R(214, 600, 300, 752), 24, fill=INK); d.rounded_rectangle(R(222, 610, 292, 742), 14, fill=(130, 196, 255))
    d.ellipse(R(206, 680, 262, 736), fill=SKIN)
    return im.resize((560, 900), Image.LANCZOS)


MOM = {m: woman("talk", mouth=m) for m in (True, False)}
MOM_SLY = woman("sly", mouth=False)


def chat(t, rows, title_="Семья", typing=False, start=0.0, step=.45):
    pw, ph = 860, 900
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], 70, fill=(18, 18, 22)); d.rounded_rectangle([16, 16, pw - 17, ph - 17], 58, fill=(222, 232, 242))
    d.rounded_rectangle([16, 16, pw - 17, 150], 58, fill=(60, 120, 200)); d.rectangle([16, 100, pw - 17, 150], fill=(60, 120, 200))
    d.text((60, 50), title_, font=F("Black", 46), fill=WHITE); d.text((60, 104), "30 декабря · 6 участников", font=F("SemiBold", 26), fill=(210, 225, 255))
    n = 0
    for i, (nm, tx, col) in enumerate(rows):
        if t > start + i * step: im.alpha_composite(msg(nm, tx, col, w=780), (40, 190 + i * 160)); n = i + 1
    if typing:
        y = 190 + n * 160; im.alpha_composite(msg("Мама", "печатает" + "." * (1 + int(t * 4) % 3), PINK, w=500), (40, y))
    return im


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def napoleon(s=1.0):
    im = Image.new("RGBA", (460, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 240, 450, 320], fill=(235, 235, 240))
    for i in range(6):
        y = 80 + i * 30; d.rectangle([60, y, 400, y + 18], fill=(222, 170, 100)); d.rectangle([60, y + 18, 400, y + 30], fill=(255, 246, 220))
    d.rectangle([60, 60, 400, 84], fill=(240, 220, 170))
    for x in range(70, 400, 22): d.ellipse([x, 52, x + 14, 66], fill=(210, 160, 90))
    d.polygon([(400, 60), (440, 100), (440, 270), (400, 260)], fill=(200, 150, 90))
    return im.resize((int(460 * s), int(320 * s))) if s != 1 else im


def broom(s=1.0, col=ORG):
    im = Image.new("RGBA", (120, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([54, 0, 66, 300], fill=(150, 100, 60)); d.polygon([(20, 290), (100, 290), (118, 418), (2, 418)], fill=col)
    for x in range(14, 110, 14): d.line([x, 300, x - 4, 416], fill=(120, 80, 30), width=3)
    return im.resize((int(120 * s), int(420 * s))) if s != 1 else im


def s1(t, T):  # крючок
    c = G_BLU.copy(); title(c, ["МАМА: «ЗАВТРА", "ГЕНЕРАЛЬНАЯ УБОРКА!»"], t, RED, 290, 68)
    paste_c(c, chat(t, [("Мама", "Завтра генеральная уборка!", PINK)]), W / 2, 960, .82)
    if t > T * .6: paste_c(c, pill(["…тишина"], F("Black", 64), INK, YEL + (255,)), 760, 1180, pop((t - T * .6) / .25))
    paste_c(c, PHN, 880, 1390, .32)
    return c


def s2(t, T):  # все заняты
    c = G_RED.copy(); title(c, ["И ВСЕ ВДРУГ…", "ЗАНЯТЫ"], t, (120, 20, 30), 290, 90)
    rows = [("Мама", "Завтра генеральная уборка!", PINK), ("Брат", "Я на смене", GRN), ("Сестра", "У меня маникюр", ORG), ("Папа", "Я в гараже", BLU)]
    paste_c(c, chat(t, rows, start=-.1, step=T / 4.2), W / 2, 980, .82)
    return c


def s3(t, T):  # мама печатает
    c = G_PUR.copy(); title(c, ["И ТОГДА МАМА", "ПИШЕТ ЕЩЁ…"], t, PINK, 290, 86)
    paste_c(c, MOM_SLY, 300, 1080, .62)
    paste_c(c, msg("Мама", "печатает" + "." * (1 + int(t * 4) % 3), PINK, w=560), 720, 760, pop((t - .2) / .25))
    paste_c(c, SHK, 860, 1320, .34)
    return c


def s4(t, T):  # наполеон
    c = G_YEL.copy(); title(c, ["ГЛАВНОЕ СООБЩЕНИЕ"], t, (150, 90, 10), 270, 80)
    paste_c(c, msg("Мама", "Кто придёт первым —", PINK, w=900), W / 2, 520, pop(t / .25))
    if t > .5: paste_c(c, msg("Мама", "тому первый кусок наполеона", PINK, w=900), W / 2, 690, pop((t - .5) / .25))
    paste_c(c, MOM[talking(t) and t < T - .3], 300, 1180, .55)
    paste_c(c, napoleon(1.0), 760, 1230 + 10 * math.sin(t * 6), pop((t - .3) / .3))
    return c


def s5(t, T):  # все дома
    c = G_GRN.copy(); title(c, ["10 МИНУТ —", "ВСЕ ДОМА!"], t, (30, 110, 70), 290, 96)
    fam = [(kid(GRN, "smile", 200), "Брат"), (kid(ORG, "smile", 200, hair=(30, 20, 20)), "Сестра"), (kid(BLU, "smile", 230, hair=(70, 70, 75)), "Папа")]
    d = ImageDraw.Draw(c)
    for i, (k, nm) in enumerate(fam):
        x = 220 + i * 320; tt = t * 1.4 - i * .35
        if tt > 0:
            paste_c(c, k, x, 1000 - 40 * max(0, 1 - tt / .4), pop(tt / .3)); paste_c(c, broom(.7, [PINK, YEL, BLU][i]), x + 110, 1020)
            center(d, x, 1250, nm, F("Black", 46), WHITE)
    if t > T * .55: paste_c(c, pill(["даже папа. без гаража"], F("Bold", 50), INK, YEL + (255,)), W / 2, 1400, pop((t - T * .55) / .25))
    return c


def list_phone(t):
    im, d = phone_frame("My Week · Уборка", "31 декабря · вся семья", 620, 1000)
    rows = [("Брат", "Окна ✓", GRN), ("Сестра", "Ковёр ✓", ORG), ("Папа", "Балкон ✓ (не гараж)", BLU), ("Озод", "Ёлка ✓", PUR)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .4: card(d, 34, 230 + i * 165, 552, 140, a, b, col)
    return im


def s6(t, T):
    c = G_GRN.copy()
    if t <= T * .45: title(c, ["Каждому — своё дело"], t, (30, 110, 70), 270, 78)
    paste_c(c, list_phone(t), 380, 940, .8)
    paste_c(c, napoleon(.5), 860, 700); paste_c(c, WAVE, 860, 1160, .36)
    if t > T * .45:
        paste_c(c, pill(["Отправь в семейный чат,", "где все вдруг заняты"], F("Bold", 46), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 290, pop((t - T * .45) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/uborka_scenes", seed=901, frames=fr, tail=1.1)
