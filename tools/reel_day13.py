"""r1 02.12 (12:40): «День из жизни: мне 13, и у меня IT-компания» ~21 с (сериала нет, второй креатив).
Крючок: лицо героя + «Мне 13. Утром — школа, вечером — клиенты!» → день в My Week (08:00 школа … 21:00 новое ТЗ) →
18:00 код, ошибки, «не сдаюсь» → 21:00 новое ТЗ: салон на Чиланзаре, онлайн-запись → «Отправь другу, который говорит:
„Я ещё маленький“». Usage: reel_day13.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
SUBS = [("Мне 13. Утром — школа, а вечером — клиенты!", "O"),
        ("Его день в My Week: 8:00 — школа, 15:00 — домашка, 17:00 — звонок клиенту.", "L"),
        ("В 18:00 — код. Ошибка за ошибкой… но я не сдаюсь!", "O"),
        ("А в 21:00 — новое ТЗ. Салон на Чиланзаре хочет онлайн-запись.", "L"),
        ("Отправь другу, который говорит: «Я ещё маленький»!", "O")]
LINES = [(f"{VD}/c{i + 1}.wav", s, w) for i, (s, w) in enumerate(SUBS)]
MORN = vgrad((255, 170, 90), (90, 60, 150)).convert("RGBA")
BLUE = radial((10, 10, 16), (20, 70, 140), cy=0.42, r=1000).convert("RGBA")
CODEBG = radial((6, 8, 12), (20, 60, 40), cy=0.4, r=1000).convert("RGBA")
NIGHT = vgrad((10, 12, 34), (40, 26, 80)).convert("RGBA")
DARK = rk.DARK
RED = (220, 50, 50); GRN = (52, 199, 89); YEL = (255, 236, 160)
SH = character("shock", "up"); HAPPY = character("happy", "up"); PH = character("happy", "phone")
SAD = character("sad", "down"); WAVE = character("happy", "wave")
DAY = [("08:00", "Школа", (255, 190, 60)), ("15:00", "Домашка", (90, 200, 120)),
       ("17:00", "Звонок клиенту", (140, 110, 255)), ("18:00", "Код", (60, 150, 255)), ("21:00", "Новое ТЗ?", RED)]

def day_phone(n):
    im, d = phone_frame("MY WEEK", "Среда · день Озодбека")
    for i, (tm, s, col) in enumerate(DAY[:n]):
        y = 230 + i * 150
        d.rounded_rectangle([40, y, 580, y + 132], 28, fill=(255, 255, 255), outline=(230, 230, 236), width=2)
        d.rounded_rectangle([62, y + 24, 72, y + 108], 5, fill=col)
        d.text((94, y + 18), tm, font=F("SemiBold", 28), fill=(150, 150, 160))
        d.text((94, y + 58), s, font=F("Bold", 38), fill=(20, 20, 24))
    return im

def code_screen(k):
    im = Image.new("RGBA", (860, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 859, 559], 30, fill=(22, 24, 30), outline=(70, 70, 90), width=4)
    for i, col in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse([28 + i * 40, 24, 52 + i * 40, 48], fill=col)
    code = ["fun bookSlot(time) {", "  if (busy) return ERROR", "  save(time, master)", "  pay.click(sum)", "}"]
    f = F("Medium", 34)
    for i, l in enumerate(code): d.text((40, 90 + i * 56), l, font=f, fill=(170, 220, 255) if i % 2 == 0 else (200, 255, 200))
    if k < .7:
        n = min(3, int(k / .7 * 3) + 1)
        for j in range(n):
            d.rounded_rectangle([420 - j * 30, 380 + j * 40 - 60, 840 - j * 30, 440 + j * 40 - 60], 16, fill=RED)
            d.text((440 - j * 30, 390 + j * 40 - 60), "Ошибка!", font=F("Black", 38), fill=(255, 255, 255))
    else:
        d.rounded_rectangle([420, 400, 840, 480], 16, fill=GRN)
        d.text((444, 410), "Работает ✓", font=F("Black", 40), fill=(255, 255, 255))
    return im

def tz_note():
    im = Image.new("RGBA", (700, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 699, 519], 34, fill=(255, 255, 255))
    d.text((44, 36), "ТЗ: салон красоты", font=F("Black", 46), fill=(20, 20, 24))
    d.text((44, 100), "Чиланзар", font=F("SemiBold", 32), fill=(150, 150, 160))
    for i, s in enumerate(["• онлайн-запись без звонков", "• мастера и время", "• оплата через Click"]):
        d.text((44, 180 + i * 90), s, font=F("Bold", 38), fill=(40, 40, 50))
    return im

def clock(c, s, x, y, col=YEL):
    paste_c(c, pill([s], F("Black", 96), col, (0, 0, 0, 0)), x, y)

def s1(t, T):  # крючок: лицо + шок-фраза
    c = MORN.copy()
    sh = math.sin(t * 40) * 9 if t < .8 else 0
    paste_c(c, pill(["Мне 13."], F("Black", 120), (255, 255, 255), RED + (255,)), W / 2 + sh, 300, pop(t / .25))
    paste_c(c, pill(["Утром — школа,", "вечером — клиенты!"], F("Black", 76), (20, 20, 24), (255, 255, 255, 255), colors=[(20, 20, 24), PUR]), W / 2, 540, pop((t - .2) / .3) if t > .2 else 0)
    paste_c(c, SH if t < T * .5 else HAPPY, W / 2, 1130 + math.sin(t * 9) * 6, 0.85)
    return c

def s2(t, T):  # день в My Week
    c = BLUE.copy(); n = min(5, int(t / (T * .8) * 5) + 1)
    paste_c(c, day_phone(n), 380, 820, 0.88)
    paste_c(c, pill(["Мой день"], F("Black", 64), (255, 255, 255), PUR + (255,)), 880, 300, pop(t / .3))
    paste_c(c, LAP[("smug", talking(t) and t < T - .4)], 880, 1250, 0.4)
    return c

def s3(t, T):  # код, ошибки, не сдаюсь
    c = CODEBG.copy(); k = t / T
    clock(c, "18:00", W / 2, 230)
    sh = math.sin(t * 35) * 8 if .1 < k < .6 else 0
    paste_c(c, code_screen(k), W / 2 + sh, 660)
    paste_c(c, (SAD if k < .55 else HAPPY), W / 2, 1230 + math.sin(t * 8) * 6, 0.45)
    if k > .7: paste_c(c, pill(["Не сдаюсь!"], F("Black", 60), (20, 20, 24), YEL + (255,)), 830, 1100, pop((k - .7) / .1))
    return c

def s4(t, T):  # 21:00 новое ТЗ
    c = NIGHT.copy()
    clock(c, "21:00", W / 2, 230)
    paste_c(c, pill(["Новое ТЗ!"], F("Black", 70), (255, 255, 255), RED + (255,)), W / 2, 400, pop(t / .3))
    paste_c(c, tz_note(), W / 2, 760, 1, min(1, t / .4))
    paste_c(c, PH, 300, 1260, 0.4)
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 800, 1270, 0.4)
    return c

def s5(t, T):  # CTA
    c = DARK.copy()
    paste_c(c, pill(["Отправь другу,", "который говорит:", "«Я ещё маленький»"], F("Black", 80), (255, 255, 255), (0, 0, 0, 0),
                    colors=[(255, 255, 255), (255, 255, 255), YEL]), W / 2, 400, pop(t / .3))
    paste_c(c, WAVE, W / 2, 990, 0.54)
    if t > .5: paste_c(c, pill(["Своё приложение? Пришлите ТЗ"], F("Bold", 46), (255, 255, 255), PUR + (255,)), W / 2, 1360, pop((t - .5) / .3))
    if t > .9: paste_c(c, pill(["+998 90 970 06 03 · TZ yuboring"], F("SemiBold", 38), (210, 210, 225), (0, 0, 0, 0)), W / 2, 1460, 1, min(1, (t - .9) / .3))
    return c

if __name__ == "__main__":
    fr = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else False
    make_reel(LINES, [s1, s2, s3, s4, s5], OUT, os.path.dirname(os.path.abspath(OUT)) + "/day13_scenes", seed=331, frames=fr, tail=1.3)
