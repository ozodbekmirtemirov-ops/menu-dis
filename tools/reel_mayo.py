"""r2 28.12 (20:10): «Мама попросила купить майонез. И все… купили». Семейный юмор + поворот (мама проверяла, кто читает чат),
без шаблона двух цифр. Папа — банку, брат — две, я — одну, дядя — ведро → хлеба нет, магазины закрыты → мама: «хлеб я купила сама,
майонез — проверка, кто читает чат» → «проверку прошли все. 5 раз» → общий список покупок: взял — отметил, видно всем.
Голоса: Dmitry (b1, b2 atempo 1.4; b5 1.34), ноутбук cartesia Alexei (b3, b4, b6 atempo 1.29). voice_dir: b1..b6.wav.
Usage: reel_mayo.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from make_plov import LAP
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("b1", "Мама написала в чат: купите к столу майонез. И все… купили.", "O"),
        ("b2", "Папа — банку. Брат — две. Я — ещё одну. А дядя принёс ведро!", "O"),
        ("b3", "Майонеза — на месяц вперёд. А хлеба не купил никто. Магазины уже закрыты.", "L"),
        ("b4", "А мама ответила: «Хлеб я купила сама. А майонез — это была проверка: кто читает чат».", "L"),
        ("b5", "Проверку прошли все. Пять раз!", "O"),
        ("b6", "В общем списке покупок взял — отметил, и видно всем. Отправь в семейный чат перед походом в магазин.", "L")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_BLU = radial((6, 10, 26), (40, 90, 200), cy=0.42, r=1100).convert("RGBA")
G_YEL = radial((24, 18, 6), (190, 140, 30), cy=0.45, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); PHN = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")


def jar(s=1.0, label="МАЙОНЕЗ"):
    im = Image.new("RGBA", (200, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 0, 160, 50], 14, fill=(40, 120, 220))
    d.rounded_rectangle([10, 40, 190, 258], 40, fill=(252, 250, 238), outline=(220, 214, 190), width=4)
    d.rounded_rectangle([20, 110, 180, 190], 16, fill=(255, 210, 60)); center(d, 100, 150, label, F("Black", 21), (40, 80, 160))
    return im.resize((int(200 * s), int(260 * s))) if s != 1 else im


def bucket():
    im = Image.new("RGBA", (360, 380), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.arc([40, 0, 320, 200], 180, 360, fill=(90, 90, 100), width=12)
    d.polygon([(20, 100), (340, 100), (300, 378), (60, 378)], fill=(252, 250, 238), outline=(220, 214, 190))
    d.rounded_rectangle([10, 86, 350, 120], 14, fill=(40, 120, 220))
    d.rounded_rectangle([70, 190, 290, 290], 20, fill=(255, 210, 60)); center(d, 180, 222, "МАЙОНЕЗ", F("Black", 34), (40, 80, 160))
    center(d, 180, 262, "10 кг", F("Black", 34), (200, 40, 40))
    return im


def chat(t, stage):
    pw, ph = 860, 900
    im = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, pw - 1, ph - 1], 70, fill=(18, 18, 22)); d.rounded_rectangle([16, 16, pw - 17, ph - 17], 58, fill=(222, 232, 242))
    d.rounded_rectangle([16, 16, pw - 17, 150], 58, fill=(60, 120, 200)); d.rectangle([16, 100, pw - 17, 150], fill=(60, 120, 200))
    d.text((60, 50), "Семья", font=F("Black", 46), fill=WHITE); d.text((60, 104), "31 декабря", font=F("SemiBold", 26), fill=(210, 225, 255))
    rows = [("Мама", "Купите к столу майонез", PINK)] if stage == 0 else \
           [("Мама", "Хлеб я купила сама", PINK), ("Мама", "А майонез — проверка:", PINK), ("Мама", "кто читает чат", PINK)]
    for i, (nm, tx, col) in enumerate(rows):
        if stage == 0 or t > i * .7: im.alpha_composite(msg(nm, tx, col, w=780), (40, 190 + i * 165))
    if stage == 0 and t > .8:
        for i, (nm, col) in enumerate([("Папа", BLU), ("Брат", GRN), ("Дядя", ORG)]):
            if t > .8 + i * .35: im.alpha_composite(msg(nm, "Ок, куплю!", col, w=780), (40, 355 + i * 165))
    return im


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def s1(t, T):  # крючок
    c = G_BLU.copy(); title(c, ["МАМА: «КУПИТЕ", "МАЙОНЕЗ»"], t, RED, 290, 96)
    paste_c(c, chat(t, 0), W / 2, 960, .82)
    paste_c(c, PHN, 880, 1380, .34)
    return c


def table(c, y=1300, n_jars=4, bkt=True, t=9):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([60, y, W - 60, y + 50], 20, fill=(180, 120, 80)); d.rectangle([120, y + 50, 160, y + 330], fill=(140, 90, 60)); d.rectangle([W - 160, y + 50, W - 120, y + 330], fill=(140, 90, 60))
    xs = [190, 330, 470, 610][:n_jars]
    for i, x in enumerate(xs):
        if t > i * .45: paste_c(c, jar(.9), x, y - 105, pop((t - i * .45) / .2))
    if bkt and t > len(xs) * .45: paste_c(c, bucket(), 840, y - 170, pop((t - len(xs) * .45) / .25))


def s2(t, T):  # все купили
    c = G_YEL.copy(); title(c, ["И все…", "КУПИЛИ"], t, (150, 90, 10), 290, 100)
    names = [("Папа", 190), ("Брат", 400), ("Я", 610), ("Дядя", 840)]
    table(c, 1150, 4, True, t * 1.6)
    d = ImageDraw.Draw(c)
    for i, (nm, x) in enumerate(names):
        if t * 1.6 > i * .45 + (.9 if i == 3 else 0):
            center(d, x, 1250, nm, F("Black", 42), WHITE)
    return c


def basket():
    im = Image.new("RGBA", (420, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(0, 40), (420, 40), (370, 218), (50, 218)], fill=(170, 110, 50)); d.rectangle([0, 30, 420, 60], fill=(140, 90, 40))
    center(d, 210, 140, "хлеба нет", F("Black", 44), WHITE)
    return im


def s3(t, T):  # хлеба нет, закрыто
    c = G_RED.copy(); title(c, ["А ХЛЕБ?!"], t, (120, 20, 30), 270, 110)
    table(c, 1050, 4, True)
    paste_c(c, basket(), 300, 1300, 1)
    paste_c(c, pill(["ЗАКРЫТО"], F("Black", 64), WHITE, (40, 40, 50, 255)), 780, 560, pop((t - .3) / .2))
    paste_c(c, LAP[("smug", talking(t) and t < T - .3)], 820, 1340, .38)
    return c


def s4(t, T):  # поворот: проверка
    c = G_PUR.copy(); title(c, ["ПОВОРОТ…"], t, PINK, 270, 100)
    paste_c(c, chat(t, 1), W / 2, 960, .82)
    paste_c(c, SHK, 880, 1400, .32)
    return c


def s5(t, T):  # прошли все 5 раз
    c = G_YEL.copy(); title(c, ["Проверку прошли все.", "ПЯТЬ РАЗ!"], t, (150, 90, 10), 300, 80)
    table(c, 1150, 4, True)
    paste_c(c, HAP, 900, 640, .3)
    return c


def list_phone(t):
    im, d = phone_frame("Список · 31 дек", "общий для всей семьи", 620, 1000)
    rows = [("Майонез ✓", "взял Папа · больше не надо", BLU), ("Хлеб ✓", "взяла Мама", PINK), ("Мандарины", "Брат · в пути", GRN), ("Торт", "Озод", ORG)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .45: card(d, 34, 230 + i * 165, 552, 140, b, a, col)
    return im


def s6(t, T):
    c = G_GRN.copy(); title(c, ["Взял — отметил"], t, (30, 110, 70), 270, 84)
    paste_c(c, list_phone(t), 380, 940, .8)
    paste_c(c, jar(.8), 860, 760, 1); paste_c(c, WAVE, 860, 1160, .36)
    if t > T * .45:
        paste_c(c, pill(["Отправь в семейный чат", "перед походом в магазин"], F("Bold", 44), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 1440, pop((t - T * .45) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/mayo_scenes", seed=853, frames=fr, tail=1.2)
