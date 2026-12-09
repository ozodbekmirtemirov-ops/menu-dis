"""r1 09.12 (12:40): «Мама: „6 часов в телефоне?! Опять игры?“» — семейная ситуация (POV-диалог с ноутбуком), ~22 с.
Экранное время 6 ч → разбор: 4 ч код для клиента / 1 ч домашка / 1 ч игры → мама: «а мне приложение сделаешь?»
→ «Отправь маме, которая думает, что ты просто сидишь в телефоне». Usage: reel_screen_time.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("e1", "Мама: «Шесть часов в телефоне?! Опять игры?»", "O"),
        ("e2", "Мам, смотри: четыре часа из шести — я делал приложение!", "O"),
        ("e3", "Подтверждаю: 4 часа — код для клиента, час — домашка, и только час — игры.", "L"),
        ("e4", "А вечером мама спрашивает: «Сынок, а мне приложение сделаешь?»", "O"),
        ("e5", "Отправь маме, которая думает, что ты просто сидишь в телефоне!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); ORG = (255, 159, 10); RED = (220, 50, 50); PINK = (255, 120, 150); BLU = (60, 150, 255)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((8, 6, 16), (80, 50, 170), cy=0.42, r=1000).convert("RGBA")
G_PINK = radial((16, 8, 12), (170, 50, 100), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); PH = character("happy", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")
BARS = [("Код для клиента", 4, PUR), ("Домашка", 1, GRN), ("Игры", 1, ORG)]

def msg(text, who="Мама", t_str="18:40", letter="М", col=PINK, w=900):
    f = F("Bold", 44); im = Image.new("RGBA", (w, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 199], 40, fill=(255, 255, 255, 250))
    d.ellipse([26, 44, 138, 156], fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 56)); d.text((82 - tw / 2, 100 - th / 2 - oy), letter, font=F("Black", 56), fill=(255, 255, 255))
    d.text((164, 34), f"{who} · {t_str}", font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((164, 86), text, font=f, fill=(20, 20, 24))
    return im

def screen_card(k=1.0, split=0.0):
    """Виджет «Экранное время»: 6 ч 12 мин; split>0 — полоса делится на код/домашку/игры."""
    w, h = 880, 400; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 48, fill=(28, 28, 34, 245))
    d.text((48, 36), "Экранное время · сегодня", font=F("SemiBold", 34), fill=(170, 170, 185))
    hrs = 6 * min(1, k); txt = f"{int(hrs)} ч {int((hrs % 1) * 60):02d} мин" if k < 1 else "6 ч 12 мин"
    d.text((48, 90), txt, font=F("Black", 96), fill=(255, 255, 255))
    x0, x1, y = 48, w - 48, 250
    d.rounded_rectangle([x0, y, x1, y + 56], 28, fill=(60, 60, 72))
    if split <= 0:
        d.rounded_rectangle([x0, y, x0 + max(56, (x1 - x0) * min(1, k)), y + 56], 28, fill=RED)
    else:
        x = x0
        for i, (_, hh, col) in enumerate(BARS):
            ww = (x1 - x0) * hh / 6 * min(1, max(0, split * 3 - i))
            if ww > 0: d.rectangle([x, y, x + ww, y + 56], fill=col)
            x += (x1 - x0) * hh / 6
        d.rounded_rectangle([x0 - 2, y - 2, x1 + 2, y + 58], 30, outline=(28, 28, 34), width=8)
    d.text((48, 330), "Пн  Вт  Ср  Чт  Пт  Сб  Вс", font=F("Medium", 28), fill=(120, 120, 135))
    return im

def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["6 часов", "в телефоне?!"], F("Black", 96), (255, 255, 255), RED + (255,), colors=[YEL, (255, 255, 255)]), W / 2 + sh, 290, pop(t / .28))
    paste_c(c, screen_card(t / (T * .6)), W / 2, 640, 0.95, min(1, t / .25))
    if t > T * .45: paste_c(c, msg("Опять игры?!", t_str="18:40"), W / 2, 920, 0.9, min(1, (t - T * .45) / .2))
    paste_c(c, SH, W / 2, 1290 + math.sin(t * 10) * 6, 0.5)
    return c

def s2(t, T):  # 4 из 6 — приложение
    c = G_PUR.copy(); k = t / T
    paste_c(c, pill(["4 часа из 6 —", "я делал приложение!"], F("Black", 74), (20, 20, 24), YEL + (255,), colors=[(20, 20, 24), PUR]), W / 2, 280, pop(t / .25))
    paste_c(c, screen_card(1, split=min(1, k / .7)), W / 2, 640, 0.95)
    paste_c(c, PH, W / 2, 1230 + math.sin(t * 3) * 4, 0.55)
    return c

def code_win(t):
    w, h = 760, 430; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=(22, 22, 30, 250))
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([28 + i * 40, 24, 54 + i * 40, 50], fill=col)
    d.text((170, 20), "salon_app · клиент", font=F("SemiBold", 28), fill=(150, 150, 165))
    rows = [("def ", "zapis(vaqt, master):", (200, 150, 255)), ("  ", "slot = bo'sh(vaqt)", (140, 210, 255)),
            ("  ", "click.tolov(summa)", (120, 230, 140)), ("  ", "eslatma(1 soat oldin)", (255, 200, 120)), ("", "✓ build ok", (120, 230, 140))]
    n = int(t * 6) + 1
    for i, (a, b, col) in enumerate(rows[:n]):
        d.text((36, 84 + i * 66), a, font=F("Bold", 34), fill=(255, 120, 160)); d.text((36 + (110 if a.strip() else 40), 84 + i * 66), b, font=F("Bold", 34), fill=col)
    return im

def s3(t, T):  # ноутбук подтверждает
    c = DARK.copy(); k = t / T
    y = 230
    for i, (name, hh, col) in enumerate(BARS):
        if k > i * .22:
            paste_c(c, pill([f"{hh} ч — {name.lower()}"], F("Black", 62), (255, 255, 255), col + (255,)), W / 2, y, pop((k - i * .22) / .08))
        y += 140
    paste_c(c, code_win(t), W / 2, 880, 1, min(1, t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1330, 0.42)
    return c

def s4(t, T):  # мама: а мне?
    c = G_PINK.copy(); k = t / T
    paste_c(c, pill(["Вечером…"], F("Black", 70), (255, 255, 255), (0, 0, 0, 0)), W / 2, 230, pop(t / .25))
    paste_c(c, msg("Сынок, а мне приложение", t_str="21:15", w=960), W / 2, 450, 1, min(1, t / .3))
    if k > .35: paste_c(c, msg("сделаешь?", t_str="21:15", w=960), W / 2, 680, 1, min(1, (k - .35) / .1))
    paste_c(c, HAP, W / 2, 1270, 0.46)
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь маме,", "которая думает,", "что ты просто", "сидишь в телефоне"], F("Black", 70), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), (255, 255, 255), YEL]), W / 2, 420, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.5)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/screen_scenes", seed=461, frames=fr, tail=1.4)
