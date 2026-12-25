"""r2 25.12 (20:10): «Я проснулся ВНУТРИ своего телефона» — мир «приложения живут в одной квартире» + витрина My Week.
Озод внутри телефона → My Week (живая иконка) «до НГ 6 дней — паника!» → Заметки рыдают под горой бумажек (подарки, хлеб, гости…)
→ My Week раскладывает бумажки по дням 26–31 → Озод просыпается за столом, на экране уведомление «31 дек, 18:00 — купить хлеб» —
«это был не сон?!» → «Отправь другу, у которого в заметках 300 списков». Без шаблона двух цифр.
Usage: reel_in_phone.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
SUBS = [("p1", "Стоп… я внутри своего телефона?!", "O"),
        ("p2", "Привет, я My Week! До Нового года шесть дней — тут паника!", "L"),
        ("p3", "А почему Заметки рыдают под горой бумажек?", "O"),
        ("p4", "Ты пишешь туда подарки, хлеб, гостей — и не читаешь. Разложим по дням!", "L"),
        ("p5", "Я проснулся. А на телефоне: «31-е, 18:00 — купить хлеб». Это был не сон?!", "O"),
        ("p6", "Отправь другу, у которого в заметках триста списков.", "O")]
G_IN = radial((10, 6, 26), (110, 70, 255), cy=0.45, r=1050).convert("RGBA")
G_ROOM = radial((14, 10, 20), (60, 50, 90), cy=0.4, r=1000).convert("RGBA")
OZ_SHK = character("shock", "up"); OZ_N = character("neutral", "down"); OZ_H = character("happy", "wave")
OZ_SL = character("sleepy", "down"); OZ_PH = character("shock", "phone")
NOTES = ["подарки маме", "хлеб!!", "гости: 12?", "мандарины", "ёлка", "Деду Морозу", "оливье", "такси 31-го", "салют?", "шары"]
DAYS = ["26", "27", "28", "29", "30", "31"]


def app_char(col, label, mood="happy", talk=False, s=300, tears=False, z=False):
    """Иконка приложения с лицом, ручками и ножками"""
    im = Image.new("RGBA", (s + 80, s + 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im); o = 40
    for sx in (-1, 1):
        d.line([o + s / 2 + sx * s * .2, o + s, o + s / 2 + sx * s * .25, o + s + 90], fill=(30, 30, 40), width=14)
        d.line([o + s / 2 + sx * s * .5, o + s * .6, o + s / 2 + sx * (s * .5 + 40), o + s * .85], fill=(30, 30, 40), width=12)
    d.rounded_rectangle([o, o, o + s, o + s], int(s * .24), fill=col)
    ey = o + s * .42
    for sx in (-1, 1):
        ex = o + s / 2 + sx * s * .18
        if mood == "sleep": d.line([ex - 18, ey, ex + 18, ey], fill=(20, 16, 40), width=9)
        elif mood == "cry": d.arc([ex - 20, ey - 14, ex + 20, ey + 18], 200, 340, fill=(20, 16, 40), width=9)
        else: d.ellipse([ex - 16, ey - 22, ex + 16, ey + 22], fill=(20, 16, 40))
        if tears: d.ellipse([ex - 10, ey + 26, ex + 10, ey + 60], fill=(110, 190, 255))
    my = o + s * .66
    if talk: d.rounded_rectangle([o + s / 2 - 32, my - 14, o + s / 2 + 32, my + 26], 16, fill=(20, 16, 40))
    elif mood == "cry": d.arc([o + s / 2 - 40, my, o + s / 2 + 40, my + 50], 200, 340, fill=(20, 16, 40), width=9)
    else: d.arc([o + s / 2 - 44, my - 30, o + s / 2 + 44, my + 26], 20, 160, fill=(20, 16, 40), width=9)
    center(d, o + s / 2, o + s * .14, label, F("Black", int(s * .12)), WHITE)
    if z: d.text((o + s - 20, 0), "Z z", font=F("Black", 50), fill=WHITE)
    return im


def mw(talk=False, mood="happy", s=300): return app_char(PUR, "My Week", mood, talk, s)


def room(t):
    """Квартира приложений: диван, лампа, окно — всё внутри рамки телефона"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 1380, W, H], fill=(40, 30, 70))
    d.rounded_rectangle([120, 1180, 620, 1400], 50, fill=(200, 80, 110)); d.rounded_rectangle([90, 1260, 650, 1420], 40, fill=(170, 60, 90))
    d.rectangle([700, 560, 1000, 860], fill=(30, 30, 60)); d.rectangle([700, 560, 1000, 860], outline=(200, 200, 220), width=10)
    return im


def phone_rim(c):
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([14, 14, W - 15, H - 15], 120, outline=(20, 20, 26), width=34)
    d.rounded_rectangle([W / 2 - 150, 40, W / 2 + 150, 100], 30, fill=(20, 20, 26))


def s1(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t))
    paste_c(c, app_char(ORG, "Будильник", "sleep", z=True, s=220), 200, 1170, 1)
    paste_c(c, app_char((140, 140, 150), "Калькул.", s=200), 860, 1260, 1)
    sh = math.sin(t * 40) * 10 if t < .8 else 0
    paste_c(c, OZ_SHK, 580 + sh, 1200, 0.62)
    paste_c(c, pill(["Я ВНУТРИ своего", "телефона"], F("Black", 92), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2 + sh, 330, pop((t + .15) / .28))
    phone_rim(c)
    return c


def s2(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t))
    paste_c(c, mw(talking(t) and t < T - .3), 330, 1060 + math.sin(t * 4) * 8, 1.15)
    paste_c(c, OZ_N, 820, 1240, 0.5)
    paste_c(c, pill(["До Нового года", "6 дней — паника!"], F("Black", 80), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 330, pop(t / .25))
    if t > .5: paste_c(c, pill(["31.12"], F("Black", 60), WHITE, RED + (255,)), 860, 640, pop((t - .5) / .25))
    phone_rim(c)
    return c


def paper(txt, rot, col=(255, 250, 220)):
    im = Image.new("RGBA", (330, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 329, 119], 14, fill=col); d.text((20, 34), txt, font=F("Bold", 38), fill=INK)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)


def s3(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t))
    paste_c(c, app_char((255, 200, 40), "Заметки", "cry", tears=True, s=280), W / 2, 960, 1)
    n = min(len(NOTES), int(3 + t / T * 9))
    for i in range(n):
        x = 230 + (i * 173) % 620; y = 1420 - (i % 4) * 60 - (i // 4) * 30
        c.alpha_composite(paper(NOTES[i], (i * 37) % 40 - 20), (int(x - 160), int(y - 60)))
    paste_c(c, OZ_N, 900, 1500, 0.3)
    paste_c(c, pill(["Заметки рыдают", "под горой бумажек"], F("Black", 76), WHITE, (0, 0, 0, 200), colors=[WHITE, YEL]), W / 2, 330, pop(t / .25))
    phone_rim(c)
    return c


def s4(t, T):
    c = G_IN.copy(); d = ImageDraw.Draw(c); k = min(1, t / (T * .8))
    for i, dd in enumerate(DAYS):
        x = 90 + i * 155
        d.rounded_rectangle([x, 560, x + 140, 1180], 26, fill=(255, 255, 255, 235))
        center(d, x + 70, 610, dd, F("Black", 50), RED if dd == "31" else INK)
        center(d, x + 70, 660, "дек", F("SemiBold", 26), GREY)
    tasks = [(0, "шары"), (1, "подарки"), (2, "ёлка"), (3, "оливье"), (4, "такси"), (5, "хлеб 18:00"), (2, "мандар."), (4, "гости 12")]
    for j, (col, txt) in enumerate(tasks):
        p = max(0, min(1, k * len(tasks) - j)); x0, y0 = W / 2, 1450; x1 = 90 + col * 155 + 70; y1 = 730 + (j // 6) * 110 + 60
        x, y = x0 + (x1 - x0) * ease(p), y0 + (y1 - y0) * ease(p)
        if p > 0:
            f = F("Bold", 24); tw = text_size(d, txt, f)[0]
            d.rounded_rectangle([x - 64, y - 34, x + 64, y + 34], 14, fill=GRN if p >= 1 else (255, 250, 220))
            d.text((x - tw / 2, y - 16), txt, font=f, fill=WHITE if p >= 1 else INK)
    paste_c(c, mw(talking(t) and t < T - .3, s=240), 230, 1480, 0.9)
    paste_c(c, OZ_H, 860, 1500, 0.34)
    paste_c(c, pill(["Разложим по дням!"], F("Black", 80), WHITE, PUR + (255,)), W / 2, 330, pop(t / .25))
    phone_rim(c)
    return c


def desk_phone(t):
    im, d = phone_frame("25 декабря", "четверг · 23:59")
    n = Image.new("RGBA", (560, 230), (0, 0, 0, 0)); nd = ImageDraw.Draw(n)
    nd.rounded_rectangle([0, 0, 559, 229], 36, fill=(255, 255, 255, 250), outline=(225, 225, 232), width=3)
    nd.rounded_rectangle([22, 30, 112, 120], 24, fill=PUR); center(nd, 67, 75, "M", F("Black", 52), WHITE)
    nd.text((132, 34), "MY WEEK · сейчас", font=F("SemiBold", 28), fill=GREY)
    nd.text((132, 80), "31 дек, 18:00", font=F("Black", 40), fill=INK); nd.text((132, 140), "купить хлеб", font=F("Bold", 40), fill=RED)
    im.alpha_composite(n, (30, 250))
    return im


def s5(t, T):
    c = G_ROOM.copy(); d = ImageDraw.Draw(c)
    d.rectangle([0, 1300, W, H], fill=(90, 60, 40)); d.rectangle([0, 1290, W, 1320], fill=(120, 85, 55))
    awake = t > .9
    paste_c(c, OZ_PH if awake else OZ_SL, 290, 1150, 0.6)
    paste_c(c, desk_phone(t), 760, 980, 0.62, min(1, t / .3))
    if awake: paste_c(c, pill(["Это был не сон?!"], F("Black", 86), WHITE, RED + (255,)), W / 2, 330, pop((t - .9) / .25))
    else: paste_c(c, pill(["Проснулся…"], F("Black", 80), WHITE, (0, 0, 0, 200)), W / 2, 330, pop(t / .25))
    return c


def s6(t, T):
    c = G_IN.copy(); c.alpha_composite(room(t))
    paste_c(c, mw(False, s=260), 300, 1180, 1)
    paste_c(c, OZ_H, 780, 1200, 0.5)
    paste_c(c, pill(["Отправь другу, у которого", "в заметках 300 списков"], F("Black", 62), WHITE, (0, 0, 0, 210), colors=[WHITE, YEL]), W / 2, 330, pop(t / .25))
    if t > .4: paste_c(c, pill(["My Week — наше приложение"], F("Bold", 44), WHITE, PUR + (255,)), W / 2, 540, pop((t - .4) / .25))
    if t > .8: paste_c(c, pill(["Своё? Пришлите ТЗ · +998 90 970 06 03"], F("SemiBold", 36), WHITE, (0, 0, 0, 170)), W / 2, 650, 1, min(1, (t - .8) / .3))
    phone_rim(c)
    return c


if __name__ == "__main__":
    VD, OUT = sys.argv[1], sys.argv[2]
    LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ip_scenes", seed=769, frames=fr, tail=1.1)
