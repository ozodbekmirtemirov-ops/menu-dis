"""Эп.10 ФИНАЛ «Что в конверте?!» (29.11, 12:40, ВС), ~26 с. Разгадка тизера 28.11 («внутри — чья-то мечта»): в конверте
ТЗ друга — приложение для футбольной команды двора (расписание игр, состав, сборы) → «Беру! Первый заказ — от друга».
Все загадки закрыты: «Среда, 15:00» — ноутбук (эп.3), «Не бойся»/«Суббота, 10:00» — друг (эп.9), код сопернику — директор
(эп.8). Итог недели в My Week: ПН проспал → ВС всё ✓. Без клиффхэнгера, тёплая концовка + «Пришлите ТЗ».
Usage: reel_ep10.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import character_v2 as cv
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Воскресенье. Открываю конверт… Это ТЗ моего друга!", "O"),
        ("Его мечта — приложение для футбольной команды двора. Расписание игр, состав, сборы.", "L"),
        ("Беру! Мой первый заказ — от друга.", "O"),
        ("Все загадки недели: «Среда, 15:00» ставил я, «Не бойся» — друг, а код сопернику прислал директор.", "L"),
        ("В понедельник я проспал. А в воскресенье — всё с галочкой. Спасибо, что были со мной!", "O"),
        ("", "L")]
LINES = [(f"{VD}/e{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
WARM = radial((20, 12, 8), (150, 90, 30), cy=0.42, r=1000).convert("RGBA")
GRASS = radial((8, 16, 10), (30, 120, 60), cy=0.42, r=1000).convert("RGBA")
SUNNY = vgrad((70, 110, 170), (24, 36, 80)).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); HP = character("happy"); UP = character("happy", "up"); WAVE = character("happy", "wave")
RED = (220, 50, 50); GRN = (52, 199, 89); ORG = (255, 159, 10)

def friend(mood="happy", arms="wave"):
    """Друг из эп.1/эп.9: тот же рисовальщик, оранжевое худи и кепка."""
    keep = (cv.HOOD, cv.HOOD_D, cv.HOOD_L)
    cv.HOOD, cv.HOOD_D, cv.HOOD_L = (255, 140, 40), (220, 110, 20), (255, 175, 90)
    try: im = cv.character(mood, arms)
    finally: cv.HOOD, cv.HOOD_D, cv.HOOD_L = keep
    d = ImageDraw.Draw(im); w = im.size[0]
    d.chord([w / 2 - 165, 40, w / 2 + 165, 330], 180, 360, fill=(30, 30, 40))
    d.rounded_rectangle([w / 2 - 20, 175, w / 2 + 230, 205], 14, fill=(30, 30, 40))
    return im
FR = friend(); FR_UP = friend("happy", "up")

def day(c, s="ВС · ФИНАЛ"):
    paste_c(c, pill([s], F("Bold", 34), (20, 20, 24), (255, 236, 160, 255), pad=(24, 10)), 180, 120)
    paste_c(c, pill(["Серия 10"], F("Bold", 34), (255, 255, 255), PUR + (255,), pad=(24, 10)), W - 150, 120)

def envelope(k):
    """k 0..1 — клапан открывается, лист «ТЗ» выезжает вверх."""
    im = Image.new("RGBA", (700, 760), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    oy = 300
    up = int(260 * ease(max(0, (k - .3) / .7)))
    d.rounded_rectangle([60, oy + 20 - up, 640, oy + 420 - up], 18, fill=(255, 255, 255), outline=(220, 220, 228), width=3)
    d.text((110, oy + 50 - up), "ТЗ", font=F("Black", 90), fill=(20, 20, 24))
    d.text((110, oy + 160 - up), "Приложение для", font=F("Bold", 40), fill=(90, 90, 100))
    d.text((110, oy + 210 - up), "нашей команды!", font=F("Bold", 40), fill=(90, 90, 100))
    d.rounded_rectangle([0, oy + 200, 699, oy + 459], 30, fill=(250, 240, 220))
    fk = ease(min(1, k / .35))
    tip = oy + 200 + 200 * (1 - 2 * fk)
    d.polygon([(0, oy + 200), (699, oy + 200), (350, tip)], fill=(235, 220, 190), outline=(200, 180, 150))
    return im

def s1(t, T):  # крючок
    c = WARM.copy(); day(c)
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["ФИНАЛ:", "что в конверте?!"], F("Black", 100), (255, 255, 255), RED + (255,), colors=[(255, 236, 160), (255, 255, 255)]), W / 2 + sh, 380, pop(t / .3))
    paste_c(c, envelope(t / (T * .8)), W / 2, 900, 0.85)
    paste_c(c, SH, 250, 1330 + math.sin(t * 9) * 6, 0.5)
    return c

def team_phone(k):
    im, d = phone_frame("ДВОР FC", "Команда 5-го дома")
    rows = [("Игра", "ВС 16:00 · против 7-го дома", GRN), ("Состав", "9 из 11 · ждём 2 игроков", (60, 150, 255)),
            ("Сборы", "Мяч и форма: 7 из 9 ✓", ORG), ("Счёт", "Прошлая игра 3 : 2", PUR)]
    for i, (lab, val, col) in enumerate(rows):
        if k > i * .2: card(d, 40, 240 + i * 180, 540, 150, lab, val, col)
    return im

def s2(t, T):  # мечта друга
    c = GRASS.copy(); day(c)
    paste_c(c, pill(["Мечта друга"], F("Black", 76), (20, 20, 24), (255, 236, 160, 255)), W / 2, 260, pop(t / .3))
    paste_c(c, team_phone(t / (T * .7)), 400, 860, 0.8, min(1, t / .3))
    paste_c(c, FR, 870, 1250, 0.42)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 860, 640, 0.36)
    return c

def s3(t, T):  # Беру!
    c = SUNNY.copy(); day(c)
    sh = math.sin(t * 30) * 6 if t < .5 else 0
    paste_c(c, pill(["БЕРУ!"], F("Black", 150), (255, 255, 255), GRN + (255,)), W / 2 + sh, 360, pop(t / .25))
    if t > .5: paste_c(c, pill(["Первый заказ —", "от друга"], F("Black", 62), (20, 20, 24), (255, 255, 255, 255)), W / 2, 620, pop((t - .5) / .3))
    paste_c(c, UP, 330, 1240 + math.sin(t * 9) * 8, 0.6)
    paste_c(c, FR_UP, 760, 1240 + math.sin(t * 9 + 1) * 8, 0.6)
    return c

def riddle(q, a, k):
    b = Image.new("RGBA", (920, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.rounded_rectangle([0, 0, 919, 169], 34, fill=(255, 255, 255, 250))
    d.text((40, 24), q, font=F("Black", 44), fill=(20, 20, 24))
    d.text((40, 96), "→ " + a, font=F("Bold", 40), fill=GRN if k > .4 else (180, 180, 190))
    if k > .4:
        d.ellipse([820, 50, 890, 120], fill=GRN)
        d.line([(838, 86), (852, 100), (874, 70)], fill=(255, 255, 255), width=8)
    return b

def s4(t, T):  # все загадки
    c = DARK.copy(); day(c)
    paste_c(c, pill(["Все загадки — разгаданы"], F("Black", 62), (255, 255, 255), PUR + (255,)), W / 2, 260, pop(t / .3))
    items = [("«Среда, 15:00»", "ноутбук"), ("«Не бойся»", "друг"), ("Код сопернику", "директор")]
    for i, (q, a) in enumerate(items):
        st = .3 + i * T * .26
        if t > st: paste_c(c, riddle(q, a, (t - st) / .8), W / 2, 470 + i * 200, 1, min(1, (t - st) / .25))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 320, 1330, 0.5)
    paste_c(c, HP, 800, 1300, 0.5)
    return c

WEEK = [("ПН", "Проспал", False), ("ВТ", "Всё по плану", True), ("СР", "Первый клиент", True),
        ("ЧТ", "Вызвал директор", True), ("ПТ", "Педсовет — победа", True), ("СБ", "Тайна раскрыта", True),
        ("ВС", "Заказ от друга", True)]

def week_phone(n):
    im, d = phone_frame("MY WEEK", "Итог недели")
    for i, (dy, s, ok) in enumerate(WEEK):
        y = 220 + i * 118
        d.rounded_rectangle([40, y, 580, y + 104], 24, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.text((64, y + 30), dy, font=F("Black", 36), fill=(150, 150, 160))
        d.text((150, y + 30), s, font=F("Bold", 34), fill=(20, 20, 24))
        done = i < n
        if done:
            col = GRN if ok else RED
            d.ellipse([500, y + 22, 560, y + 82], fill=col)
            if ok: d.line([(514, y + 53), (526, y + 66), (546, y + 38)], fill=(255, 255, 255), width=7)
            else: d.line([(516, y + 38), (544, y + 66)], fill=(255, 255, 255), width=7); d.line([(544, y + 38), (516, y + 66)], fill=(255, 255, 255), width=7)
        else:
            d.ellipse([500, y + 22, 560, y + 82], outline=(200, 200, 210), width=5)
    return im

def s5(t, T):  # итог недели
    c = SUNNY.copy(); day(c)
    n = min(7, int(t / (T * .75) * 7) + 1)
    paste_c(c, week_phone(n), 380, 900, 0.85)
    if t > T * .75: paste_c(c, pill(["6 из 7 ✓"], F("Black", 72), (255, 255, 255), GRN + (255,)), 820, 420, pop((t - T * .75) / .3))
    paste_c(c, UP, 870, 1250 + math.sin(t * 8) * 6, 0.45)
    return c

def s6(t, T):  # тёплая концовка + CTA
    c = DARK.copy()
    paste_c(c, pill(["Конец сериала ❤️"], F("Bold", 50), (255, 236, 160), (0, 0, 0, 0)), W / 2, 240, min(1, t / .3))
    paste_c(c, pill(["Хотите своё", "приложение?"], F("Black", 96), (255, 255, 255), (0, 0, 0, 0)), W / 2, 450, pop(t / .3))
    paste_c(c, WAVE, 360, 1060, 0.5); paste_c(c, FR, 740, 1060, 0.5)
    if t > .3: paste_c(c, pill(["Пришлите ТЗ — сделаем"], F("Black", 58), (255, 255, 255), PUR + (255,)), W / 2, 1400, pop((t - .3) / .3))
    if t > .6: paste_c(c, pill(["+998 90 970 06 03"], F("Bold", 46), (220, 220, 235), (0, 0, 0, 0)), W / 2, 1520, min(1, (t - .6) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5, s6], OUT, os.path.dirname(os.path.abspath(OUT)) + "/ep10_scenes", seed=269, frames=fr, tail=0.4)
