"""r1 02.01.2027 (12:40): «Ташкент, 2050. Робот сварил плов за одну минуту». Мир «Ташкент 2050» + добрый поворот, без двух цифр.
Робот-повар: «идеальный, 100 из 100» → бабушка молча отодвинула тарелку → «Ошибка! Чего не хватает?!» → «Души» + старая тетрадь
рецептов → робот сканирует: рецепты бабушки в приложении навсегда → «Отправь тому, у кого бабушка готовит лучший плов».
Голоса: Dmitry (p1, p3, p5, p7; atempo 1.3), робот = cartesia Alexei (p2, p4, p6; 1.25).
Usage: reel_robot_plov.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
import reel_taxi2050 as tx
import reel_robot_ded as rd
from reel_granny_call import granny
from reel_neighbor import plov

VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("", "")
SUBS = [("p1", "Ташкент, 2050. Робот-повар сварил плов за одну минуту.", "O"),
        ("p2", "Плов готов. Идеальный. Сто из ста.", "L"),
        ("p3", "Бабушка попробовала. И молча отодвинула тарелку.", "O"),
        ("p4", "Ошибка! Чего не хватает?!", "L"),
        ("p5", "Бабушка сказала: «Души». И достала старую тетрадь с рецептами.", "O"),
        ("p6", "Сканирую. Рецепты бабушки загружены. Теперь в приложении — навсегда.", "L"),
        ("p7", "Отправь тому, у кого бабушка готовит лучший плов.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT, G_RED, G_TEAL = tx.G_NIGHT, tx.G_RED, tx.G_TEAL
G_WARM = radial((24, 14, 8), (200, 120, 50), cy=0.45, r=1100).convert("RGBA")
SHK = character("shock", "up"); HAP = character("happy", "wave"); PHN = character("happy", "phone")
title = tx.title


def chef(t, s=1.0, talk=False, err=False):
    """Робот-повар: корпус rd.robot, поверх — белый поварской колпак; err — красные глаза."""
    im = rd.robot(t, 1.0, talk); d = ImageDraw.Draw(im)
    d.rectangle([104, 0, 316, 122], fill=(0, 0, 0, 0))
    im2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); im2.alpha_composite(im); d = ImageDraw.Draw(im2)
    for cx in (150, 210, 270): d.ellipse([cx - 55, 0, cx + 55, 100], fill=WHITE)
    d.rounded_rectangle([118, 60, 302, 120], 14, fill=WHITE); d.line([118, 104, 302, 104], fill=(220, 220, 230), width=5)
    if err:
        for x in (175, 245): d.ellipse([x - 18, 148, x + 18, 184], fill=RED)
    return im2.resize((int(420 * s), int(620 * s)), Image.LANCZOS) if s != 1 else im2


def timer(c, t, x, y):
    sec = min(60, int(t * 40))
    paste_c(c, pill([f"00:{sec:02d}" if sec < 60 else "01:00"], F("Black", 60), INK, YEL + (255,), pad=(30, 14)), x, y)


def notebook(t, s=1.0):
    im = Image.new("RGBA", (560, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 559, 639], 26, fill=(150, 60, 40)); d.rounded_rectangle([30, 30, 530, 610], 18, fill=(250, 244, 222))
    pen = (60, 50, 140)
    d.text((70, 60), "Рецепты", font=F("Black", 60), fill=pen); d.text((70, 135), "бабушки Муниры", font=F("SemiBold", 36), fill=pen)
    for i, r in enumerate(["Плов: зира — щепотку", "морковь — соломкой", "рис — замочить", "и не торопиться ❤"]):
        if t > .15 + i * .2: d.text((70, 230 + i * 80), r, font=F("SemiBold", 36), fill=pen)
    return im.resize((int(560 * s), int(640 * s))) if s != 1 else im


def app_phone(t):
    im, d = phone_frame("Рецепты семьи", "загружено роботом", 620, 1100, ORG)
    rows = ["Плов бабушки", "Самса", "Сумаляк", "Чучвара"]
    for i, r in enumerate(rows):
        y = 250 + i * 160
        if t > i * .25:
            d.rounded_rectangle([40, y, 580, y + 130], 26, fill=(255, 243, 225))
            d.text((70, y + 40), r, font=F("Bold", 38), fill=INK)
            d.ellipse([500, y + 40, 550, y + 90], fill=GRN); center(d, 525, y + 65, "✓", F("Black", 34), WHITE)
    d.rounded_rectangle([40, 920, 580, 1020], 30, fill=ORG); center(d, 310, 970, "Навсегда в семье", F("Black", 40), WHITE)
    return im


def s1(t, T):
    c = G_NIGHT.copy(); tx.city(c, t)
    title(c, ["ТАШКЕНТ, 2050", "ПЛОВ ЗА 1 МИНУТУ"], t, (60, 40, 150), 300, 84)
    paste_c(c, chef(t, talk=False), 380, 1000, .95)
    paste_c(c, plov(.9), 800, 1250, pop(t / .3)); timer(c, t, 800, 1000)
    return c


def s2(t, T):
    c = G_TEAL.copy()
    title(c, ["«ИДЕАЛЬНЫЙ.", "100 ИЗ 100»"], t, (20, 110, 140), 300, 84)
    paste_c(c, chef(t, talk=talking(t) and t < T - .3), 330, 1000, .9)
    paste_c(c, plov(1.1), 780, 1150)
    paste_c(c, pill(["100/100"], F("Black", 64), WHITE, GRN + (255,), pad=(30, 14)), 780, 880, pop((t - .3) / .3))
    return c


def s3(t, T):
    c = G_WARM.copy()
    title(c, ["БАБУШКА", "ПОПРОБОВАЛА…"], t, (150, 80, 20), 300, 84)
    paste_c(c, granny("squint", .95, phone=False), 360, 1020)
    dx = min(1, max(0, (t - T * .45) / .5)) * 160
    paste_c(c, plov(.9), 740 + dx * .6, 1330)
    return c


def s4(t, T):
    c = G_RED.copy(); sh = math.sin(t * 50) * 10
    title(c, ["ОШИБКА!", "ЧЕГО НЕ ХВАТАЕТ?!"], t, RED, 300, 80)
    paste_c(c, chef(t, talk=talking(t), err=True), W / 2 + sh, 1000, .95)
    paste_c(c, SHK, 880, 1350, .3)
    return c


def s5(t, T):
    c = G_WARM.copy()
    title(c, ["«ДУШИ»"], t, (170, 50, 80), 290, 110)
    paste_c(c, granny("happy", .8, phone=False), 280, 1060)
    paste_c(c, notebook(t), 760, 1050, .75 * pop(t / .35))
    return c


def s6(t, T):
    c = G_TEAL.copy()
    title(c, ["РЕЦЕПТЫ БАБУШКИ —", "НАВСЕГДА"], t, (200, 110, 20), 290, 72)
    paste_c(c, app_phone(t), 380, 1010, .76)
    paste_c(c, chef(t, talk=talking(t) and t < T - .3), 860, 1250, .42)
    y = 560 + (t * 500) % 900
    ImageDraw.Draw(c).rectangle([130, y, 630, y + 8], fill=(0, 230, 255, 200))
    return c


def s7(t, T):
    c = G_NIGHT.copy(); tx.city(c, t)
    paste_c(c, pill(["Отправь тому, у кого бабушка", "готовит лучший плов"], F("Black", 56), WHITE, PUR + (255,), colors=[WHITE, YEL]), W / 2, 330, pop(t / .3))
    paste_c(c, granny("happy", .62, phone=False), 300, 1000); paste_c(c, chef(t, .6), 620, 1000); paste_c(c, HAP, 890, 1060, .36)
    paste_c(c, plov(.8), 540, 1300)
    if t > .4: paste_c(c, pill(["Своё приложение? Пришлите ТЗ", "+998 90 970 06 03"], F("Bold", 40), WHITE, (20, 20, 24, 230), colors=[WHITE, YEL]), W / 2, 1430, pop((t - .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6, s7], OUT, os.path.dirname(os.path.abspath(OUT)) + "/rplov_scenes", seed=1011, frames=fr, tail=0.9)
