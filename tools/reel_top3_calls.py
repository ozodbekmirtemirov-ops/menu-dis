"""r1 03.12 (12:40): топ-3 «Бизнесы в Ташкенте, которые теряют клиентов из-за звонков» ~23 с (диалог с ноутбуком).
Крючок: «Клиент звонил 3 раза — и ушёл к соседу?!» (лицо героя в шоке + пропущенные вызовы) → №3 автосервис (онлайн-запись +
напоминание о масле) → №2 стоматология (свободное время видно) → №1 автошкола (расписание вождения + Click) →
«Отправь другу, у которого свой бизнес и вечно занят телефон». Usage: reel_top3_calls.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Клиент звонил три раза — никто не взял. И он ушёл к соседу?!", "O"),
        ("№3 — автосервис. Запись онлайн и напоминание: пора менять масло.", "L"),
        ("№2 — стоматология. Свободное время видно сразу, звонить не надо.", "O"),
        ("№1 — автошкола. Расписание вождения и оплата через Click.", "L"),
        ("Отправь другу, у которого свой бизнес и вечно занят телефон!", "O")]
LINES = [(f"{VD}/b{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
RED = (220, 50, 50); GRN = (52, 199, 89); YEL = (255, 236, 160); ORG = (255, 159, 10); BLU = (60, 150, 255)
PANIC = radial((20, 8, 8), (150, 30, 40), cy=0.42, r=1000).convert("RGBA")
G_ORG = radial((14, 10, 6), (140, 80, 20), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((8, 10, 16), (20, 80, 150), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((8, 12, 10), (20, 100, 60), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "phone"); PH = character("happy", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")

def missed(n):
    im = Image.new("RGBA", (860, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 149], 36, fill=(255, 255, 255, 250))
    d.ellipse([28, 30, 118, 120], fill=RED)
    d.line([(52, 60), (94, 92)], fill=(255, 255, 255), width=8); d.line([(52, 92), (94, 60)], fill=(255, 255, 255), width=8)
    d.text((146, 22), "Пропущенный вызов", font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((146, 66), f"Клиент · {n} раза" if n > 1 else "Клиент", font=F("Black", 46), fill=(20, 20, 24))
    return im

def place(t, T):
    pass

def s1(t, T):  # крючок
    c = PANIC.copy()
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Клиент звонил 3 раза —", "и ушёл к соседу?!"], F("Black", 80), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 300, pop(t / .28))
    for i in range(3):
        if t > .25 + i * .3: paste_c(c, missed(i + 1), W / 2, 560 + i * 175, 1, min(1, (t - .25 - i * .3) / .2))
    paste_c(c, SH, W / 2, 1330 + math.sin(t * 10) * 6, 0.6)
    return c

def biz_phone(title, sub, rows, btn, col, k):
    im, d = phone_frame(title, sub)
    for i, (a, v, cc) in enumerate(rows):
        if k > i * .2: card(d, 40, 230 + i * 160, 540, 136, a, v, cc)
    if k > .7:
        d.rounded_rectangle([40, 1000, 580, 1100], 30, fill=col)
        f = F("Black", 38); tw, th, oy = text_size(d, btn, f); d.text((310 - tw / 2, 1050 - th / 2 - oy), btn, font=f, fill=(255, 255, 255))
    return im

def num(n, label, col):
    return pill([f"№{n}  {label}"], F("Black", 76), (255, 255, 255), col + (255,))

def s2(t, T):  # №3 автосервис
    c = G_ORG.copy(); k = t / (T * .8)
    paste_c(c, num(3, "Автосервис", ORG), W / 2, 210, pop(t / .3))
    rows = [("Запись онлайн", "Сб, 10:00 · Сергели", ORG), ("Машина", "Cobalt · замена масла", BLU), ("Напоминание", "Масло — через 2 нед.", GRN)]
    paste_c(c, biz_phone("AutoServis", "без звонков", rows, "Записаться", ORG, k), 400, 930, 0.9)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 880, 1350, 0.38)
    return c

def slots(k):
    im, d = phone_frame("Dental Clinic", "свободное время · Пт")
    times = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "17:00", "18:00"]
    busy = {0, 2, 3, 6, 8}
    for i, tm in enumerate(times):
        x = 48 + (i % 3) * 180; y = 240 + (i // 3) * 150
        if k < i * .07: continue
        fr = i in busy; sel = i == 4 and k > .75
        d.rounded_rectangle([x, y, x + 160, y + 120], 26, fill=(20, 20, 24) if sel else ((236, 236, 240) if fr else (225, 248, 232)))
        f = F("Bold", 36); tw, th, oy = text_size(d, tm, f)
        d.text((x + 80 - tw / 2, y + 44 - th / 2 - oy), tm, font=f, fill=(255, 255, 255) if sel else ((170, 170, 180) if fr else (30, 140, 70)))
        f2 = F("SemiBold", 22); s = "занято" if fr else ("ваше" if sel else "свободно"); tw, th, oy = text_size(d, s, f2)
        d.text((x + 80 - tw / 2, y + 88 - th / 2 - oy), s, font=f2, fill=(200, 200, 210) if sel else (150, 150, 160))
    if k > .8:
        d.rounded_rectangle([40, 1000, 580, 1100], 30, fill=BLU)
        f = F("Black", 38); s = "Пт 14:00 ✓"; tw, th, oy = text_size(d, s, f); d.text((310 - tw / 2, 1050 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im

def s3(t, T):  # №2 стоматология
    c = G_BLU.copy()
    paste_c(c, num(2, "Стоматология", BLU), W / 2, 210, pop(t / .3))
    paste_c(c, slots(t / (T * .85)), 400, 930, 0.9)
    paste_c(c, PH, 880, 1300, 0.42)
    return c

def s4(t, T):  # №1 автошкола
    c = G_GRN.copy(); k = t / (T * .8)
    paste_c(c, num(1, "Автошкола", GRN), W / 2, 210, pop(t / .3))
    rows = [("Вождение", "Пн 16:00 · инструктор", GRN), ("Вождение", "Ср 17:30 · площадка", BLU), ("Оплата", "Click ✓ оплачено", (110, 70, 255))]
    paste_c(c, biz_phone("AvtoMaktab", "твоё расписание", rows, "Выбрать время", GRN, k), 400, 930, 0.9)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 880, 1350, 0.38)
    if k > .9: paste_c(c, pill(["Без звонков!"], F("Black", 56), (20, 20, 24), YEL + (255,)), 860, 560, pop((k - .9) / .1))
    return c

def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "у которого свой бизнес", "и вечно занят телефон"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/calls_scenes", seed=353, frames=fr, tail=1.3)
