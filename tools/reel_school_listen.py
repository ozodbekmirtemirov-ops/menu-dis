"""r2 14.12 (20:10, главный): «Из 30 учеников слушают только 3?!» — ситуация + витрина My School (после паузы с 08.12), ~21 с.
Первый урок, 3 из 30 слушают → учитель включает My School, QR на доске → игра: вопросы на время, рейтинг, задние парты проснулись →
итоги класса у завуча и директора в админке → «Отправь учителю, у которого на уроке все спят».
Usage: reel_school_listen.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
from school_game_ui import qr, game_phone, admin_phone, class_row, ORG, GRN
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("c1", "Первый урок. Из 30 учеников слушают только трое!", "O"),
        ("c2", "Учитель включает My School. QR-код на доске — и весь класс в игре.", "L"),
        ("c3", "Вопросы на время, рейтинг класса… Даже задние парты проснулись!", "O"),
        ("c4", "А итоги класса видят завуч и директор — в своей админке.", "L"),
        ("c5", "Отправь учителю, у которого на уроке все спят!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
CLASS = vgrad((40, 70, 60), (20, 36, 30)).convert("RGBA")
GLOW = radial((14, 10, 6), (140, 80, 10), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
RED = (220, 50, 50); YEL = (255, 236, 160)
SH = character("shock", "up"); SLEEPY = character("sleepy", "down"); HAPPY = character("happy", "up"); WAVE = character("happy", "wave")
QR = qr(380, seed=53)


def board(c, title="Алгебра · 8 «Б» · 1-й урок", body=""):
    d = ImageDraw.Draw(c); d.rounded_rectangle([90, 200, W - 90, 520], 24, fill=(30, 60, 45), outline=(150, 110, 70), width=16)
    d.text((140, 236), title, font=F("Bold", 42), fill=(220, 235, 225))
    if body: d.text((140, 320), body, font=F("Black", 72), fill=(255, 255, 255))


def big_ratio(w=760):
    im = Image.new("RGBA", (w, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x, s, col in ((w * .25, "3", YEL), (w * .5, "/", (255, 255, 255)), (w * .75, "30", (255, 120, 120))):
        f = F("Black", 210); tw, th, oy = text_size(d, s, f); d.text((x - tw / 2, 130 - th / 2 - oy), s, font=f, fill=col)
    return im


def zzz(c, x, y, t):
    for i in range(3):
        ph = (t * .9 + i * .33) % 1
        paste_c(c, pill(["z"], F("Black", 40 + i * 12), (200, 220, 255), (0, 0, 0, 0)), x + i * 34 + ph * 20, y - i * 50 - ph * 40, 1, 1 - ph)


def s1(t, T):  # крючок
    c = CLASS.copy(); board(c, body="x² + 5x + 6 = 0")
    sh = math.sin(t * 40) * 10 if t < .9 else 0
    paste_c(c, pill(["Из 30 учеников", "слушают только 3?!"], F("Black", 76), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 690, pop(t / .28))
    paste_c(c, big_ratio(), W / 2, 950, pop((t - .25) / .3) if t > .25 else 0)
    paste_c(c, SH, 780, 1330 + math.sin(t * 10) * 6, 0.42)
    paste_c(c, SLEEPY, 300, 1400, 0.34); zzz(c, 390, 1300, t)
    return c


def s2(t, T):  # QR -> игра
    c = GLOW.copy(); k = t / T
    paste_c(c, pill(["My School: QR → игра"], F("Black", 66), (255, 255, 255), GRN + (255,)), W / 2, 230, pop(t / .3))
    if k < .45:
        paste_c(c, QR, W / 2, 700, 1.0, min(1, t / .3))
        d = ImageDraw.Draw(c); y = 525 + int(350 * ((t * 1.4) % 1))
        d.rectangle([345, y, 735, y + 8], fill=(255, 70, 70))
        paste_c(c, pill(["Сканирует весь класс"], F("Black", 56), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1010)
    else:
        paste_c(c, game_phone((k - .45) / .45).crop((0, 0, 620, 860)), W / 2, 720, 0.82, min(1, (k - .45) / .1))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.36)
    paste_c(c, class_row(k * 1.2), 430, 1360, 0.62)
    return c


def s3(t, T):  # рейтинг, задние парты
    c = CLASS.copy(); k = t / T
    paste_c(c, pill(["Задние парты", "проснулись!"], F("Black", 76), (20, 20, 24), YEL + (255,)), W / 2, 260, pop(t / .3))
    paste_c(c, game_phone(.8 + k * .3).crop((0, 860, 620, 1150)), W / 2, 600, 1.25, min(1, t / .3))
    paste_c(c, pill([f"Слушают: {min(30, 3 + int(k * 40))} / 30"], F("Black", 58), (255, 255, 255), GRN + (255,)), W / 2, 830)
    paste_c(c, class_row(.3 + k * 1.2), W / 2, 1360, 0.85)
    paste_c(c, HAPPY, W / 2, 1080 + math.sin(t * 8) * 6, 0.42)
    return c


def s4(t, T):  # админка
    c = DARK.copy()
    paste_c(c, pill(["Итоги — у завуча", "и директора"], F("Black", 64), (255, 255, 255), PUR + (255,), colors=[(255, 255, 255), YEL]), W / 2, 220, pop(t / .3))
    paste_c(c, admin_phone(t / (T * .75)), 420, 900, 0.8)
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 870, 1290, 0.4)
    return c


def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь учителю,", "у которого на уроке", "все спят"], F("Black", 84), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 980, 0.52)
    if t > .5: paste_c(c, pill(["My School · Своё приложение? Пришлите ТЗ"], F("Bold", 40), (255, 255, 255), PUR + (255,)), W / 2, 1320, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1420, 1, min(1, (t - .9) / .3))
    return c


if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/listen_scenes", seed=569, frames=fr, tail=1.6)
