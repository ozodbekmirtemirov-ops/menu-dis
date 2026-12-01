"""r1 01.12 (12:40): таймлапс «Из ТЗ — в приложение» ~22 с. ТЗ из 5 строк от репетитора английского в Юнусабаде →
дизайн → код → тесты → правки → готово: ученики записываются сами, оплата через Click. Сроков/цен не обещаем.
Повод переслать: «Отправь другу-репетитору, который ведёт учеников в блокноте».
Usage: reel_tz_to_app.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Нам прислали ТЗ из пяти строчек. Смотри, что из него будет!", "O"),
        ("Репетитор английского в Юнусабаде: ученики, расписание, домашка, оплата.", "L"),
        ("Сначала дизайн экранов. Потом код. Потом тесты.", "L"),
        ("Правки от клиента — и готово! Ученики записываются сами, а оплата — через Click.", "O"),
        ("Отправь другу-репетитору, который ведёт учеников в блокноте!", "O")]
LINES = [(f"{VD}/c{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
DARK = rk.DARK
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
VIO = radial((12, 8, 20), (90, 40, 160), cy=0.42, r=1000).convert("RGBA")
GRNG = radial((8, 12, 10), (20, 110, 60), cy=0.42, r=1000).convert("RGBA")
GRN = (52, 199, 89); RED = (220, 50, 50); YEL = (255, 236, 160); BLU = (60, 150, 255); ORG = (255, 159, 10)
SH = character("shock", "phone"); UP = character("happy", "up"); WAVE = character("happy", "wave")
TZ = ["1. Ученики и группы", "2. Расписание занятий", "3. Домашка с фото", "4. Оплата через Click", "5. Напоминания"]

def tz_doc(n=5, small=False):
    im = Image.new("RGBA", (700, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 699, 639], 30, fill=(255, 255, 255))
    d.rounded_rectangle([0, 0, 699, 120], 30, fill=PUR); d.rectangle([0, 80, 699, 120], fill=PUR)
    d.text((40, 30), "ТЗ · English Club", font=F("Black", 50), fill=(255, 255, 255))
    d.text((40, 140), "Репетитор · Юнусабад", font=F("SemiBold", 32), fill=(140, 140, 150))
    for i, s in enumerate(TZ[:n]): d.text((40, 210 + i * 84), s, font=F("Bold", 42), fill=(20, 20, 24))
    return im

def s1(t, T):  # крючок
    c = DARK.copy()
    sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["Из этого ТЗ —", "приложение?!"], F("Black", 100), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 330, pop(t / .3))
    paste_c(c, tz_doc(5), 640, 930 + math.sin(t * 3) * 8, 0.8, min(1, t / .3))
    paste_c(c, SH, 230, 1180 + math.sin(t * 10) * 5, 0.55)
    paste_c(c, pill(["5 строчек"], F("Black", 56), (20, 20, 24), YEL + (255,)), 640, 1250, pop((t - .5) / .3) if t > .5 else 0)
    return c

def s2(t, T):  # что в ТЗ
    c = BLUE.copy(); k = t / T
    paste_c(c, pill(["Клиент: репетитор", "английского"], F("Black", 64), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 240, pop(t / .3))
    paste_c(c, tz_doc(min(5, 1 + int(k * 6))), W / 2, 760, 1.0)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], W / 2, 1300, 0.42)
    return c

STAGES = [("Дизайн", BLU), ("Код", PUR), ("Тесты", ORG)]
def wire(k):  # каркас экрана -> код
    im = Image.new("RGBA", (420, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 419, 639], 50, fill=(30, 30, 36)); d.rounded_rectangle([14, 14, 405, 625], 40, fill=(245, 245, 250))
    for i in range(4):
        if k > i * .2: d.rounded_rectangle([40, 80 + i * 130, 380, 180 + i * 130], 20, outline=(120, 120, 140), width=5)
    return im
def code(k):
    im = Image.new("RGBA", (460, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 459, 639], 26, fill=(22, 22, 30))
    lines = ["fun book(s: Student)", "  schedule.add(s)", "  remind(s, 18:00)", "fun pay(click: Click)", "  if (ok) save()", "  notify(teacher)"]
    cols = [(255, 159, 10), (150, 200, 255), (150, 200, 255), (255, 159, 10), (120, 230, 140), (150, 200, 255)]
    for i, (s, col) in enumerate(zip(lines, cols)):
        if k > i * .14: d.text((28, 40 + i * 96), s, font=F("Bold", 34), fill=col)
    return im

def s3(t, T):  # этапы
    c = VIO.copy(); k = t / T; d = ImageDraw.Draw(c)
    for i, (name, col) in enumerate(STAGES):
        kk = max(0, min(1, (k - i * .3) / .28)); y = 190 + i * 120
        d.text((110, y), name, font=F("Black", 54), fill=(255, 255, 255))
        d.rounded_rectangle([420, y + 12, 900, y + 56], 22, fill=(60, 60, 80))
        if kk > 0: d.rounded_rectangle([420, y + 12, 420 + int(480 * kk), y + 56], 22, fill=col)
        if kk >= 1: paste_c(c, pill(["✓"], F("Black", 50), (255, 255, 255), GRN + (255,), pad=(22, 6)), 970, y + 34)
    if k < .3: paste_c(c, wire(k / .3), W / 2, 1050, 1.0)
    elif k < .6: paste_c(c, code((k - .3) / .3), W / 2, 1050, 1.0)
    else:
        paste_c(c, code(1), W / 2, 1050, 1.0)
        paste_c(c, pill(["0 ошибок"], F("Black", 70), (255, 255, 255), GRN + (255,)), W / 2, 1050, pop((k - .6) / .12))
    return c

def app_phone(k):
    im, d = phone_frame("English Club", "Юнусабад · сегодня")
    rows = [("16:00 · Group A", "Азиз, Малика +6", BLU), ("17:30 · IELTS", "Тимур — записан сам", GRN), ("19:00 · Kids", "Домашка: 5 из 6 ✓", ORG)]
    for i, (a, b, col) in enumerate(rows):
        if k > i * .15: card(d, 40, 220 + i * 150, 540, 128, a, b, col)
    if k > .5:
        d.rounded_rectangle([40, 700, 580, 800], 30, fill=PUR); d.text((150, 724), "Записаться", font=F("Black", 44), fill=(255, 255, 255))
    if k > .65:
        d.rounded_rectangle([40, 830, 580, 930], 30, fill=(0, 170, 230)); d.text((110, 854), "Оплатить · Click", font=F("Black", 44), fill=(255, 255, 255))
    if k > .8: card(d, 40, 960, 540, 128, "Оплачено в этом месяце", "18 из 20 учеников", GRN)
    return im

def s4(t, T):  # готово
    c = GRNG.copy()
    paste_c(c, pill(["Правки — и ГОТОВО!"], F("Black", 72), (20, 20, 24), YEL + (255,)), W / 2, 200, pop(t / .3))
    paste_c(c, app_phone(t / (T * .8)), 620, 900, 0.92)
    paste_c(c, UP, 180, 1270, 0.4)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу-", "репетитору, который", "ведёт учеников", "в блокноте"], F("Black", 78), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL, YEL]), W / 2, 430, pop(t / .3))
    paste_c(c, WAVE, W / 2, 1010, 0.5)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1330, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1430, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/tz_scenes", seed=311, frames=fr, tail=1.6)
