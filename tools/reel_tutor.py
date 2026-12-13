"""r1 13.12 (12:40): «Заплатили репетитору за 12 уроков — а было 9?!» — POV-ситуация + идея приложения для репетитора, ~22 с.
Блокнот репетитора vs память мамы → приложение: каждый урок отмечен, родителям видно «оплачено 12 / проведено 9 / в запасе 3»
→ «Отправь другу-репетитору, у которого всё в блокноте». Usage: reel_tutor.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("t1", "Мама заплатила репетитору за 12 уроков — а было всего 9?!", "O"),
        ("t2", "У репетитора — блокнот. У мамы — память. А правды — ни у кого.", "L"),
        ("t3", "А если приложение? Каждый урок отмечается, и родителям всё видно.", "O"),
        ("t4", "12 оплачено, 9 проведено. Три урока — в запасе.", "L"),
        ("t5", "Отправь другу-репетитору, у которого всё в блокноте!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); ORG = (255, 159, 10); TEAL = (40, 180, 170)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_ORG = radial((16, 10, 6), (160, 90, 20), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); WAVE = character("happy", "wave"); PH = character("happy", "phone")


def big_num(a, b, w=860):
    """«12 ≠ 9» крупно"""
    im = Image.new("RGBA", (w, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, s, col in ((w * .2, a, YEL), (w * .5, "≠", (255, 255, 255)), (w * .8, b, (255, 120, 120))):
        f = F("Black", 230); tw, th, oy = text_size(d, s, f); d.text((x - tw / 2, 150 - th / 2 - oy), s, font=f, fill=col)
    return im


def notebook(w=560):
    h = 640; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=(255, 250, 225))
    for y in range(110, h, 62): d.line([30, y, w - 30, y], fill=(170, 200, 230), width=3)
    d.line([90, 0, 90, h], fill=(240, 120, 120), width=4)
    d.text((110, 30), "Азиз · англ.", font=F("Bold", 44), fill=(40, 40, 90))
    rows = ["02.12 ✓", "04.12 ✓", "06.12 ?", "09.12 ✓", "?? оплата"]
    for i, r in enumerate(rows):
        d.text((110, 120 + i * 62), r, font=F("SemiBold", 40), fill=(60, 60, 120) if "?" not in r else (200, 50, 50))
    return im


def bubble(text, w=520, col=(255, 255, 255)):
    im = Image.new("RGBA", (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 139], 40, fill=col); d.polygon([(70, 138), (120, 138), (70, 169)], fill=col)
    f = F("Black", 50); tw, th, oy = text_size(d, text, f); d.text((w / 2 - tw / 2, 70 - th / 2 - oy), text, font=f, fill=(20, 20, 24))
    return im


def app(k=1.0, done=False):
    im, d = phone_frame("Уроки · Азиз", "Английский · декабрь", accent=TEAL)
    n = int(min(12, 12 * k))
    for i in range(12):
        x = 54 + (i % 4) * 132; y = 240 + (i // 4) * 132
        if i < 9 and i < n:
            d.rounded_rectangle([x, y, x + 112, y + 112], 28, fill=GRN)
            f = F("Black", 56); tw, th, oy = text_size(d, "✓", f); d.text((x + 56 - tw / 2, y + 56 - th / 2 - oy), "✓", font=f, fill=(255, 255, 255))
        else:
            d.rounded_rectangle([x, y, x + 112, y + 112], 28, fill=(236, 236, 242), outline=(210, 210, 220), width=3)
        f = F("SemiBold", 24); s = str(i + 1); d.text((x + 10, y + 6), s, font=f, fill=(255, 255, 255) if (i < 9 and i < n) else (150, 150, 160))
    if k > .7 or done:
        card(d, 40, 660, 540, 120, "Оплачено · Click", "12 уроков", col=TEAL)
        card(d, 40, 800, 540, 120, "Проведено", "9 уроков", col=GRN)
    if done:
        d.rounded_rectangle([40, 940, 580, 1100], 30, fill=(20, 20, 24))
        d.text((70, 962), "В запасе", font=F("SemiBold", 32), fill=(170, 170, 180))
        d.text((70, 1004), "3 урока", font=F("Black", 66), fill=(120, 230, 140))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Заплатили за 12 уроков —", "а было 9?!"], F("Black", 68), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 260, pop(t / .28))
    paste_c(c, big_num("12", "9"), W / 2, 620, pop((t - .2) / .3) if t > .2 else 0)
    paste_c(c, SH, W / 2, 1230 + math.sin(t * 10) * 6, 0.62)
    return c


def s2(t, T):  # блокнот vs память
    c = G_ORG.copy(); k = t / T
    paste_c(c, pill(["Блокнот vs память"], F("Black", 76), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    paste_c(c, notebook(), 330, 700, 0.95, min(1, t / .25))
    if k > .3: paste_c(c, bubble("Было 12!"), 790, 520, 0.9, min(1, (k - .3) / .1))
    if k > .5: paste_c(c, bubble("Нет, 9!", col=YEL), 790, 760, 0.9, min(1, (k - .5) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 300, 1380, 0.3)
    paste_c(c, SAD, 800, 1370, 0.36)
    return c


def s3(t, T):  # приложение
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Каждый урок — отмечен"], F("Black", 68), (255, 255, 255), PUR + (255,)), W / 2, 210, pop(t / .25))
    paste_c(c, app(min(1, k / .9)), 620, 980, 0.85, min(1, t / .3))
    paste_c(c, PH, 190, 1300, 0.3)
    return c


def s4(t, T):  # 12/9/3
    c = G_GRN.copy()
    paste_c(c, app(1, done=True), 620, 1040, 0.76)
    paste_c(c, pill(["Спорить не о чем ✓"], F("Black", 72), (255, 255, 255), GRN + (255,)), W / 2, 200, pop(t / .25))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 190, 1360, 0.28)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу-", "репетитору, у которого", "всё в блокноте"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.48)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tutor_scenes", seed=541, frames=fr, tail=1.4)
