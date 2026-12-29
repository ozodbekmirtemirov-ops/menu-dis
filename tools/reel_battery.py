"""r2 29.12 (20:10): «23:58. Батарея 1%. И тут она заговорила». Мир «вещи ожили» + добрый поворот, без шаблона двух цифр.
Батарея: «хватит на один звонок, выбирай» → друзья / чат класса / мама рядом → звоню бабушке → «держусь…» → бабушка плачет от радости,
а телефон всё работает → батарея: «вообще-то у меня 100%, просто хотелось, чтобы ты ей позвонил» → My Week: напоминание позвонить бабушке.
Голоса: Dmitry (b1, b3, b5, b7 atempo 1.4), батарея — cartesia Alexei (b2, b4, b6 atempo 1.3). voice_dir: b1..b7.wav.
Usage: reel_battery.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ui_bits import *
from reel_kit_ep1 import app_icon
VD, OUT = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (None, None)
SUBS = [("b1", "Без двух минут Новый год. Батарея — один процент. И тут она заговорила.", "O"),
        ("b2", "Хватит на один звонок. Выбирай быстрее!", "L"),
        ("b3", "Друзьям? В чат класса? Мама рядом… Звоню бабушке!", "O"),
        ("b4", "Правильно. Держусь… держусь…", "L"),
        ("b5", "Бабушка плакала от радости. Я положил трубку — а телефон всё ещё работает?!", "O"),
        ("b6", "Вообще-то у меня сто процентов. Просто очень хотелось, чтобы ты ей позвонил.", "L"),
        ("b7", "Теперь в My Week напоминание: позвонить бабушке. Отправь другу, у которого телефон всегда на одном проценте.", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
G_NIGHT = radial((4, 6, 18), (30, 50, 130), cy=0.42, r=1100).convert("RGBA")
G_RED = radial((26, 6, 14), (190, 34, 54), cy=0.42, r=1100).convert("RGBA")
G_PUR = radial((14, 8, 30), (120, 60, 200), cy=0.42, r=1100).convert("RGBA")
G_GRN = radial((6, 18, 12), (24, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_YEL = radial((24, 18, 6), (190, 140, 30), cy=0.45, r=1100).convert("RGBA")
SHK = character("shock", "up"); PHN = character("neutral", "phone"); HAP = character("happy", "up"); WAVE = character("happy", "wave")


def battery(level=1, mood="panic", talk=False, s=1.0):
    """Говорящая батарея: level 1..100, mood panic / tired / smug / happy"""
    im = Image.new("RGBA", (420, 680), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([150, 0, 270, 60], 18, fill=(200, 200, 210))
    d.rounded_rectangle([20, 50, 400, 670], 70, fill=(40, 40, 48), outline=(220, 220, 230), width=14)
    col = (230, 40, 40) if level < 20 else (52, 199, 89)
    h = max(26, int(560 * level / 100))
    d.rounded_rectangle([44, 646 - h, 376, 646], 50, fill=col)
    center(d, 210, 600 if level < 50 else 560, f"{level}%", F("Black", 64), WHITE)
    ey = 250
    for x in (140, 280):
        d.ellipse([x - 44, ey - 44, x + 44, ey + 44], fill=WHITE)
        if mood == "tired": d.chord([x - 44, ey - 44, x + 44, ey + 44], 180, 360, fill=(40, 40, 48)); d.ellipse([x - 16, ey, x + 16, ey + 30], fill=INK)
        elif mood == "smug": d.chord([x - 44, ey - 44, x + 44, ey + 44], 180, 360, fill=(40, 40, 48)); d.ellipse([x - 4, ey - 2, x + 28, ey + 30], fill=INK)
        elif mood == "happy": d.ellipse([x - 44, ey - 44, x + 44, ey + 44], fill=(40, 40, 48)); d.arc([x - 30, ey - 20, x + 30, ey + 30], 200, 340, fill=WHITE, width=12)
        else: d.ellipse([x - 20, ey - 20, x + 20, ey + 20], fill=INK)
    if mood == "panic" or mood == "tired": d.ellipse([340, 150, 372, 200], fill=(120, 190, 255))
    if talk: d.ellipse([170, 340, 250, 420], fill=(120, 30, 40))
    elif mood in ("smug", "happy"): d.arc([150, 320, 270, 410], 15, 165, fill=WHITE, width=12)
    else: d.line([170, 375, 250, 375], fill=WHITE, width=10)
    return im.resize((int(420 * s), int(680 * s)), Image.LANCZOS) if s != 1 else im


def title(c, lines, t, bg=RED, y=300, size=86):
    sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, pill(lines, F("Black", size), WHITE, bg + (255,), colors=[WHITE, YEL]), W / 2 + sh, y, pop((t + .12) / .28))


def clock_pill(txt, col=(40, 40, 60)):
    return pill([txt], F("Black", 64), WHITE, col + (255,), pad=(36, 18))


def s1(t, T):  # крючок
    c = G_NIGHT.copy(); title(c, ["23:58. БАТАРЕЯ 1%", "И ТУТ ОНА ЗАГОВОРИЛА"], t, RED, 320, 66)
    blink = int(t * 4) % 2 == 0
    paste_c(c, battery(1, "panic", talk=t > T * .6 and talking(t)), W / 2 - 120, 960, .95 if blink or t > 1 else .9)
    paste_c(c, SHK, 860, 1250, .36)
    return c


def s2(t, T):
    c = G_RED.copy(); title(c, ["«ХВАТИТ НА", "ОДИН ЗВОНОК!»"], t, (120, 20, 30), 300, 86)
    paste_c(c, battery(1, "panic", talk=talking(t) and t < T - .3), W / 2, 960, .9)
    paste_c(c, clock_pill("23:58"), W / 2, 1420)
    return c


def contacts(t, T):
    im, d = phone_frame("Кому звонить?", "1 звонок", 620, 1000, accent=RED)
    rows = [("Друзья", "47 человек", BLU), ("Чат класса", "312 сообщений", ORG), ("Мама", "сидит рядом", PINK), ("Бабушка", "ждёт звонка", GRN)]
    pick = t > T * .7
    for i, (a, b, col) in enumerate(rows):
        if t > i * .4:
            if pick and i == 3: d.rounded_rectangle([24, 220 + i * 170, 596, 380 + i * 170], 30, outline=GRN, width=10)
            card(d, 34, 230 + i * 170, 552, 140, b, a, col)
    return im


def s3(t, T):
    c = G_PUR.copy(); title(c, ["КОМУ?"], t, PINK, 280, 100)
    paste_c(c, contacts(t, T), 380, 960, .8)
    paste_c(c, battery(1, "panic", s=.4), 860, 760, 1)
    paste_c(c, PHN, 870, 1240, .3)
    return c


def call_screen(t):
    im, d = phone_frame("Бабушка", "звонок · 00:00", 560, 900, accent=GRN)
    d.ellipse([180, 220, 380, 420], fill=(236, 196, 160)); d.pieslice([160, 190, 400, 360], 180, 360, fill=(200, 60, 90))
    for x in (245, 315): d.arc([x - 16, 300, x + 16, 326], 200, 340, fill=INK, width=6)
    d.arc([240, 330, 320, 380], 15, 165, fill=(160, 60, 60), width=7)
    center(d, 280, 500, "С Новым годом,", F("Black", 40), INK); center(d, 280, 560, "внучек!", F("Black", 40), INK)
    d.ellipse([230, 700, 330, 800], fill=RED)
    return im


def s4(t, T):  # держусь
    c = G_NIGHT.copy()
    tm = "23:59" if t < T * .5 else "00:00"
    paste_c(c, clock_pill(tm, (30, 110, 70) if tm == "00:00" else (40, 40, 60)), W / 2, 300)
    paste_c(c, call_screen(t), 360, 930, .72)
    sh = math.sin(t * 50) * 6
    paste_c(c, battery(1, "tired", talk=talking(t) and t < T - .3, s=.55), 850 + sh, 900, 1)
    if tm == "00:00":
        d = ImageDraw.Draw(c)
        for k in range(14):
            a = k / 14 * 6.28; r = 120 * min(1, (t - T * .5) * 3)
            d.ellipse([850 + math.cos(a) * r - 10, 560 + math.sin(a) * r - 10, 850 + math.cos(a) * r + 10, 560 + math.sin(a) * r + 10], fill=[YEL, PINK, BLU][k % 3])
    return c


def s5(t, T):
    c = G_YEL.copy(); title(c, ["А ТЕЛЕФОН", "ВСЁ РАБОТАЕТ?!"], t, (150, 90, 10), 300, 84)
    paste_c(c, SHK, 330, 980, .46)
    paste_c(c, battery(1, "smug", s=.62), 790, 960, 1)
    return c


def s6(t, T):  # поворот
    c = G_GRN.copy(); title(c, ["ПОВОРОТ…"], t, (30, 110, 70), 280, 96)
    lvl = 1 if t < .6 else 100
    paste_c(c, battery(lvl, "smug" if lvl == 1 else "happy", talk=talking(t) and t < T - .3), W / 2, 950, pop((t - .6) / .2) * .12 + .85 if lvl == 100 else .85)
    if lvl == 100: paste_c(c, pill(["Вообще-то 100%"], F("Black", 60), INK, YEL + (255,)), W / 2, 1420, pop((t - .6) / .25))
    return c


def week_phone(t):
    im, d = phone_frame("My Week", "31 декабря", 600, 960)
    rows = [("23:55", "Позвонить бабушке", GRN), ("18:00", "Зарядить телефон", ORG), ("20:00", "Стол у бабушки", PINK)]
    for i, (a, b, col) in enumerate(rows):
        if t > i * .4: card(d, 34, 230 + i * 170, 532, 140, a, b, col)
    return im


def s7(t, T):
    c = G_PUR.copy(); title(c, ["Напоминание —", "позвонить бабушке"], t, PUR, 300, 70)
    paste_c(c, week_phone(t), 370, 920, .74)
    paste_c(c, battery(100, "happy", s=.38), 850, 760, 1); paste_c(c, WAVE, 860, 1130, .32)
    if t > T * .4:
        paste_c(c, pill(["Отправь другу, у которого", "телефон всегда на 1%"], F("Bold", 46), WHITE, RED + (255,), colors=[WHITE, YEL]), W / 2, 1340, pop((t - T * .4) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6, s7], OUT, os.path.dirname(os.path.abspath(OUT)) + "/battery_scenes", seed=877, frames=fr, tail=0.9)
