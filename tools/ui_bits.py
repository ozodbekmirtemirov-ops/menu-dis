"""Общие элементы для рилсов (с 15.12): center, msg (сообщение чата), notif (уведомление), ball, jersey, kid, cta."""
import math
from PIL import Image, ImageDraw
from reel_speko_kit import *
import reel_kit_ep1 as rk
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); BLU = (60, 150, 255); ORG = (255, 159, 10); PINK = (255, 90, 140)
WHITE = (255, 255, 255); INK = (20, 20, 24); GREY = (150, 150, 160)


def center(d, x, y, s, f, fill):
    tw, th, oy = text_size(d, s, f); d.text((x - tw / 2, y - th / 2 - oy), s, font=f, fill=fill)


def msg(name, text, col, w=900):
    im = Image.new("RGBA", (w, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 139], 36, fill=(255, 255, 255, 250)); d.ellipse([22, 30, 102, 110], fill=col)
    center(d, 62, 70, name[0], F("Black", 44), WHITE)
    d.text((126, 18), name, font=F("Bold", 32), fill=col); d.text((126, 64), text, font=F("SemiBold", 42), fill=INK)
    return im


def notif(text, sub, letter="!", col=ORG, w=920):
    im = Image.new("RGBA", (w, 180), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 179], 40, fill=(255, 255, 255, 250)); d.rounded_rectangle([26, 34, 138, 146], 28, fill=col)
    center(d, 82, 90, letter, F("Black", 60), WHITE)
    d.text((164, 30), sub, font=F("SemiBold", 30), fill=(140, 140, 150)); d.text((164, 80), text, font=F("Bold", 42), fill=INK)
    return im


def ball(r=70, rot=0):
    s = r * 2 + 8; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = s / 2
    d.ellipse([4, 4, s - 4, s - 4], fill=WHITE, outline=INK, width=5)
    def pent(x, y, q, a): d.polygon([(x + q * math.sin(a + i * 1.2566), y - q * math.cos(a + i * 1.2566)) for i in range(5)], fill=INK)
    pent(c, c, r * .34, rot)
    for i in range(5):
        a = rot + .628 + i * 1.2566; x, y = c + r * .72 * math.sin(a), c - r * .72 * math.cos(a)
        pent(x, y, r * .19, a); d.line([c + r * .3 * math.sin(rot + i * 1.2566), c - r * .3 * math.cos(rot + i * 1.2566), c + r * .86 * math.sin(rot + i * 1.2566), c - r * .86 * math.cos(rot + i * 1.2566)], fill=INK, width=4)
    return im


def jersey(n, col, s=150, label=None):
    """Футболка с номером; col=None — пустое место (не пришёл)"""
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s / 150
    pts = [(45, 14), (12, 40), (28, 72), (42, 62), (42, 138), (108, 138), (108, 62), (122, 72), (138, 40), (105, 14), (90, 26), (60, 26)]
    pts = [(x * k, y * k) for x, y in pts]
    d.polygon(pts, fill=col or (255, 255, 255, 50)); d.line(pts + [pts[0]], fill=WHITE if col else (255, 130, 130), width=int(5 * k), joint="curve")
    center(d, s / 2, s * .58, label or str(n), F("Black", int((52 if n < 10 else 44) * k)), WHITE if col else (255, 130, 130))
    return im


def kid(col, mood="smile", s=190, hair=(60, 40, 30)):
    im = Image.new("RGBA", (s, int(s * 1.35)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = s / 190
    R = lambda a: [v * k for v in a]
    d.rounded_rectangle(R([38, 150, 152, 254]), int(40 * k), fill=col)
    d.ellipse(R([20, 10, 170, 168]), fill=hair); d.ellipse(R([30, 34, 160, 170]), fill=(240, 198, 164))
    d.pieslice(R([28, 16, 162, 120]), 180, 360, fill=hair)
    for x in (70, 120): d.ellipse(R([x - 8, 92, x + 8, 112]), fill=(50, 34, 28))
    for x in (52, 138): d.ellipse(R([x - 11, 114, x + 11, 130]), fill=(245, 165, 150))
    if mood == "smile": d.arc(R([74, 108, 116, 144]), 15, 165, fill=(170, 70, 70), width=int(6 * k))
    else: d.arc(R([74, 128, 116, 158]), 195, 345, fill=(170, 70, 70), width=int(6 * k)); d.ellipse(R([58, 114, 70, 136]), fill=(110, 180, 255))
    return im


def cta(c, lines, t, who, tag="Своё приложение? Пришлите ТЗ", size=74):
    paste_c(c, pill(lines, F("Black", size), WHITE, (0, 0, 0, 0), colors=[WHITE] * (len(lines) - 1) + [YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, who, W / 2, 1020, 0.48)
    if t > .5: paste_c(c, pill([tag], F("Bold", 42), WHITE, PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
