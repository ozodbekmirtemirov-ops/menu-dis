"""r1 18.12 (12:40): «5 клиентов не пришли — сколько потерял барбер?!» — мини-квиз + идея приложения для барбершопа, ~21 с.
Пустое кресло, 5 зачёркнутых записей → варианты А/Б/В → ответ В: 500 тыс./день = 10 млн/мес → приложение: запись,
напоминание за 2 часа, отмена → слот сразу берёт другой → CTA. Usage: reel_barber.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("b1", "Барбер ждал пятерых клиентов. А не пришёл никто! Сколько он потерял?", "O"),
        ("b2", "А — 50 тысяч? Б — 250 тысяч? В — полмиллиона?", "L"),
        ("b3", "Правильно — В! Пять стрижек по 100 тысяч. А за месяц — 10 миллионов!", "O"),
        ("b4", "В приложении — запись и напоминание за 2 часа. Отменил — место берёт другой.", "L"),
        ("b5", "Отправь другу-барберу, у которого клиенты не приходят!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_SHOP = radial((10, 12, 22), (30, 90, 170), cy=0.45, r=1050).convert("RGBA")
G_QZ = radial((14, 8, 26), (110, 60, 200), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((24, 6, 10), (170, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
SHK = character("shock", "up"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
NAMES = [("10:00", "Азиз"), ("11:00", "Шерзод"), ("13:00", "Тимур"), ("15:00", "Бобур"), ("17:00", "Жасур")]


def chair(s=1.0):
    """Пустое барберское кресло"""
    im = Image.new("RGBA", (420, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([110, 20, 310, 250], 40, fill=(160, 30, 40)); d.rounded_rectangle([130, 40, 290, 230], 30, fill=(190, 45, 55))
    d.rounded_rectangle([70, 240, 350, 330], 30, fill=(160, 30, 40)); d.rounded_rectangle([40, 210, 110, 250], 16, fill=(60, 60, 70)); d.rounded_rectangle([310, 210, 380, 250], 16, fill=(60, 60, 70))
    d.rectangle([195, 330, 225, 470], fill=(170, 170, 180)); d.ellipse([90, 450, 330, 530], fill=(120, 120, 130)); d.ellipse([110, 455, 310, 515], fill=(170, 170, 180))
    return im.resize((int(420 * s), int(560 * s)), Image.LANCZOS)


def pole(t, h=420):
    """Вращающийся столб барбершопа"""
    im = Image.new("RGBA", (110, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 0, 100, 40], 14, fill=(200, 200, 210)); d.rounded_rectangle([10, h + 40, 100, h + 80], 14, fill=(200, 200, 210))
    st = Image.new("RGBA", (70, h), WHITE + (255,)); sd = ImageDraw.Draw(st); off = (t * 120) % 80
    for k in range(-2, h // 40 + 3):
        y = k * 80 + off; col = RED if k % 2 else BLU
        sd.polygon([(0, y), (70, y - 40), (70, y), (0, y + 40)], fill=col)
    im.paste(st, (20, 40)); return im


def booking(i, k, crossed=True):
    im = Image.new("RGBA", (560, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im); tm, nm = NAMES[i]
    d.rounded_rectangle([0, 0, 559, 95], 26, fill=(255, 255, 255, 245)); d.text((26, 22), tm, font=F("Black", 44), fill=INK); d.text((190, 22), nm, font=F("Bold", 44), fill=(70, 70, 80))
    if crossed and k > 0:
        d.line([170, 48, 170 + 260 * min(1, k), 48], fill=RED, width=8); d.ellipse([470, 18, 530, 78], fill=RED); center(d, 500, 48, "✗", F("Black", 40), WHITE)
    return im


def option(letter, text, col, state=0):
    """state 0 обычный, 1 верный (зелёный), -1 неверный (тусклый)"""
    im = Image.new("RGBA", (820, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bg = (52, 199, 89, 255) if state == 1 else ((255, 255, 255, 90) if state == -1 else (255, 255, 255, 250))
    d.rounded_rectangle([0, 0, 819, 169], 44, fill=bg); d.ellipse([22, 22, 148, 148], fill=WHITE if state == 1 else col)
    center(d, 85, 85, letter, F("Black", 76), GRN if state == 1 else WHITE)
    center(d, 490, 85, text + (" ✓" if state == 1 else ""), F("Black", 70), WHITE if state == 1 else INK); return im


OPTS = [("А", "50 000 сум", BLU), ("Б", "250 000 сум", ORG), ("В", "500 000 сум", PINK)]


def s1(t, T):
    c = G_SHOP.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["5 клиентов не пришли.", "Сколько потерял барбер?"], F("Black", 68), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 270, pop((t + .12) / .28))
    paste_c(c, pole(t), 110, 760, 0.9)
    for i in range(5):
        a = .25 + i * .32
        if t > a: paste_c(c, booking(i, (t - a - .1) / .2), 610, 500 + i * 108, pop((t - a) / .12))
    paste_c(c, chair(.72), 270, 1300)
    z = max(0, min(1, (1.3 - t) / .3))  # первая секунда — герой крупно
    paste_c(c, SHK, W / 2 + 230 * (1 - z), 1360 - 230 * z + math.sin(t * 10) * 6, 0.40 + .34 * z)
    return c


def s2(t, T):
    c = G_QZ.copy(); k = t / T
    paste_c(c, pill(["Угадай: сколько", "потерял за день?"], F("Black", 76), WHITE, (0, 0, 0, 0), colors=[WHITE, YEL]), W / 2, 230, pop(t / .25))
    for i, (L, s, col) in enumerate(OPTS):
        a = .12 + i * .25
        if k > a: paste_c(c, option(L, s, col), W / 2, 500 + i * 200, pop((k - a) / .06))
    Lp = LAP[("wide", talking(t) and t < T - .3)]; paste_c(c, Lp, W / 2 - 160, 1290, 0.5)
    if k > .55: paste_c(c, pill(["Пиши ответ", "в комменты!"], F("Black", 52), INK, YEL + (255,)), 760, 1250, pop((k - .55) / .08))
    return c


def s3(t, T):
    k = t / T; c = (G_RED if k > .55 else G_QZ).copy()
    if k < .55:
        for i, (L, s, col) in enumerate(OPTS):
            paste_c(c, option(L, s, col, 1 if i == 2 else -1), W / 2, 420 + i * 200, 1.08 if i == 2 else .95)
        paste_c(c, pill(["5 × 100 000 сум"], F("Black", 84), WHITE, (24, 24, 32, 255)), W / 2, 1100, pop((k - .12) / .08))
        paste_c(c, PH, W / 2, 1420, 0.34)
    else:
        u = t - T * .55
        paste_c(c, pill(["За месяц"], F("Bold", 64), (255, 220, 220), (0, 0, 0, 0)), W / 2, 420, pop(u / .15))
        paste_c(c, pill(["−10 000 000"], F("Black", 120), WHITE, (24, 24, 32, 255)), W / 2 + math.sin(u * 30) * (6 if u < .5 else 0), 620, pop(u / .2))
        paste_c(c, pill(["сум"], F("Black", 70), YEL, (0, 0, 0, 0)), W / 2, 790, pop((u - .1) / .2))
        paste_c(c, SHK, W / 2, 1290 + math.sin(u * 9) * 8, 0.42)
    return c


def app(k):
    im, d = phone_frame("Барбершоп", "Запись · сегодня", accent=BLU)
    for i, (tm, nm) in enumerate(NAMES):
        y = 230 + i * 118; moved = i == 3 and k > .62
        col = (255, 236, 236) if (i == 3 and .36 < k <= .62) else ((226, 248, 233) if moved else (240, 240, 246))
        d.rounded_rectangle([40, y, 580, y + 100], 28, fill=col); d.text((66, y + 26), tm, font=F("Black", 42), fill=INK)
        name = "Тимур" if moved else ("Бобур" if i == 3 else ["Азиз", "Шерзод", "Ойбек", "", "Жасур"][i])
        d.text((220, y + 26), name, font=F("Bold", 42), fill=(70, 70, 80))
        d.text((500, y + 22), "✓" if (i != 3 or moved) else ("✗" if k > .36 else "✓"), font=F("Black", 48), fill=GRN if (i != 3 or moved or k <= .36) else RED)
    if k > .78: card(d, 40, 850, 540, 112, "Кресло сегодня", "5 из 5 ✓", col=GRN)
    return im


def s4(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Запись + напоминание", "за 2 часа"], F("Black", 70), WHITE, BLU + (255,), colors=[WHITE, YEL]), W / 2, 220, pop(t / .2))
    paste_c(c, app(k), 600, 1000, 0.78, min(1, t / .3))
    if .14 < k < .5: paste_c(c, notif("Придёте в 15:00?", "Барбершоп · через 2 часа", "?", ORG, w=860), W / 2, 560, pop((k - .14) / .06))
    if .5 <= k < .78: paste_c(c, notif("15:00 освободилось → Тимур", "Лист ожидания · записан", "✓", GRN, w=900), W / 2, 560, pop((k - .5) / .06))
    Lp = LAP[("smug", talking(t))]; paste_c(c, Lp, 180, 1450, 0.3)
    return c


def s5(t, T):
    c = rk.DARK.copy(); cta(c, ["Отправь другу-барберу,", "у которого клиенты", "не приходят"], t, WAVE, size=76); return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/bb_scenes", seed=631, frames=fr, tail=1.1)
