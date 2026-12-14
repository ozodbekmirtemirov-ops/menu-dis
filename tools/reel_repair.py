"""r1 14.12 (12:40): «Отдал телефон в ремонт — а „завтра“ уже 5-й день?!» — POV-ситуация + идея приложения для сервиса ремонта, ~22 с.
5 дней «завтра» → звонки без ответа, «деталь не пришла» → приложение: статус по номеру заказа (принят/диагностика/ждём деталь/готов),
цена в приложении, Click, уведомление «готов» → «Отправь другу, у которого сервис по ремонту телефонов».
Usage: reel_repair.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("p1", "Отдал телефон в ремонт. «Завтра будет готов» — и это уже пятый день!", "O"),
        ("p2", "Звонишь — не берут. Приходишь — «деталь ещё не пришла».", "L"),
        ("p3", "А если приложение? Ввёл номер заказа — и видно, на каком он этапе.", "O"),
        ("p4", "Принят, диагностика, ждём деталь, готов. Цена — в приложении, оплата через Click.", "L"),
        ("p5", "Отправь другу, у которого сервис по ремонту телефонов!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (220, 50, 50); BLUE = (10, 132, 255); GREY = (150, 150, 160)
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_BLU = radial((8, 10, 18), (30, 70, 160), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); SAD = character("sad", "down"); WAVE = character("happy", "wave"); PH = character("happy", "phone")
DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт"]
STEPS = ["Принят", "Диагностика", "Ждём деталь", "Готов"]


def day_card(day, n, crossed=True, w=170):
    im = Image.new("RGBA", (w, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 219], 26, fill=(255, 255, 255))
    d.rounded_rectangle([0, 0, w - 1, 60], 26, fill=RED); d.rectangle([0, 34, w - 1, 60], fill=RED)
    f = F("Bold", 34); tw, th, oy = text_size(d, day, f); d.text((w / 2 - tw / 2, 30 - th / 2 - oy), day, font=f, fill=(255, 255, 255))
    f = F("Black", 34); s = "завтра"; tw, th, oy = text_size(d, s, f); d.text((w / 2 - tw / 2, 120 - th / 2 - oy), s, font=f, fill=(40, 40, 50))
    f = F("Bold", 28); s = f"день {n}"; tw, th, oy = text_size(d, s, f); d.text((w / 2 - tw / 2, 178 - th / 2 - oy), s, font=f, fill=GREY)
    if crossed:
        d.line([22, 90, w - 22, 150], fill=RED, width=10); d.line([22, 150, w - 22, 90], fill=RED, width=10)
    return im


def call_row(text, col, w=760):
    im = Image.new("RGBA", (w, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 119], 34, fill=(255, 255, 255))
    d.ellipse([24, 22, 100, 98], fill=col)
    f = F("Black", 40); tw, th, oy = text_size(d, "✗", f); d.text((62 - tw / 2, 60 - th / 2 - oy), "✗", font=f, fill=(255, 255, 255))
    d.text((126, 18), "Сервис «Мастер»", font=F("Bold", 36), fill=(20, 20, 24))
    d.text((126, 66), text, font=F("SemiBold", 30), fill=col)
    return im


def bubble(text, w=640, col=(255, 255, 255)):
    im = Image.new("RGBA", (w, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 139], 40, fill=col); d.polygon([(w - 140, 138), (w - 90, 138), (w - 90, 169)], fill=col)
    f = F("Black", 44); tw, th, oy = text_size(d, text, f); d.text((w / 2 - tw / 2, 70 - th / 2 - oy), text, font=f, fill=(20, 20, 24))
    return im


def app(k=0.0, typed=1.0, done=False):
    """k: 0..1 прогресс статусов; typed: 0..1 ввод номера"""
    im, d = phone_frame("Ремонт · Мастер", "Статус вашего заказа", accent=BLUE)
    d.rounded_rectangle([40, 220, 580, 320], 26, fill=(238, 238, 244))
    num = "№ 2417"[:max(1, int(6 * typed))]
    d.text((70, 244), num, font=F("Black", 46), fill=(20, 20, 24))
    d.rounded_rectangle([430, 236, 566, 304], 22, fill=BLUE)
    d.text((452, 248), "Найти", font=F("Bold", 32), fill=(255, 255, 255))
    if typed >= 1:
        d.text((54, 350), "iPhone 13 · замена экрана", font=F("SemiBold", 30), fill=GREY)
        n = k * len(STEPS)
        for i, s in enumerate(STEPS):
            y = 420 + i * 118; on = i < n
            if i < len(STEPS) - 1: d.line([96, y + 60, 96, y + 118], fill=GRN if i + 1 < n else (220, 220, 228), width=8)
            d.ellipse([60, y, 132, y + 72], fill=GRN if on else (225, 225, 232))
            if on:
                f = F("Black", 40); tw, th, oy = text_size(d, "✓", f); d.text((96 - tw / 2, y + 36 - th / 2 - oy), "✓", font=f, fill=(255, 255, 255))
            d.text((160, y + 12), s, font=F("Bold", 40), fill=(20, 20, 24) if on else (170, 170, 180))
        if done:
            card(d, 40, 900, 540, 116, "Цена · согласована", "350 000 сум", col=BLUE)
            card(d, 40, 1030, 540, 116, "Оплата", "Click ✓", col=GRN, vcol=GRN)
    return im


def notif(w=860):
    im = Image.new("RGBA", (w, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 149], 36, fill=(245, 245, 250))
    d.rounded_rectangle([24, 30, 114, 120], 22, fill=BLUE)
    f = F("Black", 50); tw, th, oy = text_size(d, "✓", f); d.text((69 - tw / 2, 75 - th / 2 - oy), "✓", font=f, fill=(255, 255, 255))
    d.text((140, 24), "Ремонт · Мастер", font=F("SemiBold", 30), fill=GREY)
    d.text((140, 68), "Ваш телефон готов!", font=F("Black", 44), fill=(20, 20, 24))
    return im


def s1(t, T):  # крючок
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Телефон в ремонте —", "«завтра» уже 5-й день?!"], F("Black", 68), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 250, pop(t / .28))
    for i in range(5):
        a = .15 + i * .3
        if t > a: paste_c(c, day_card(DAYS[i], i + 1, crossed=(t > a + .2)), 150 + i * 195, 600, 0.95, pop((t - a) / .2))
    paste_c(c, SH, W / 2, 1230 + math.sin(t * 10) * 6, 0.6)
    return c


def s2(t, T):  # звонки без ответа
    c = G_BLU.copy(); k = t / T
    paste_c(c, pill(["Звонишь — не берут"], F("Black", 76), (255, 255, 255), RED + (255,)), W / 2, 210, pop(t / .25))
    for i in range(3):
        a = .05 + i * .14
        if k > a: paste_c(c, call_row("Нет ответа ✗" if i < 2 else "Сброшен ✗", RED), W / 2, 400 + i * 140, 1, min(1, (k - a) / .08))
    if k > .55: paste_c(c, bubble("«Деталь ещё не пришла»"), 600, 880, 1, min(1, (k - .55) / .1))
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 280, 1370, 0.3)
    paste_c(c, SAD, 800, 1360, 0.36)
    return c


def s3(t, T):  # приложение: ввод номера
    c = DARK.copy(); k = t / T
    paste_c(c, pill(["Номер заказа →", "и всё видно"], F("Black", 68), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 230, pop(t / .25))
    typed = min(1, k / .4)
    paste_c(c, app(max(0, (k - .45) / .55) * .6, typed), 620, 1010, 0.82, min(1, t / .3))
    paste_c(c, PH, 190, 1330, 0.3)
    return c


def s4(t, T):  # статусы до «готов» + цена/Click + уведомление
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Принят → Готов ✓"], F("Black", 72), (255, 255, 255), GRN + (255,)), W / 2, 200, pop(t / .25))
    paste_c(c, app(min(1, .5 + k / .6 * .5), 1, done=k > .55), 620, 1060, 0.76)
    if k > .78: paste_c(c, notif(), W / 2, 420, 1, pop((k - .78) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 180, 1380, 0.27)
    return c


def s5(t, T):
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "у которого сервис", "по ремонту телефонов"], F("Black", 74), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1020, 0.48)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 42), (255, 255, 255), PUR + (255,)), W / 2, 1370, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1470, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/repair_scenes", seed=563, frames=fr, tail=1.4)
