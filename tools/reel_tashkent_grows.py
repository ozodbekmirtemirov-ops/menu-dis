"""11.12 (21:00): «Ого! Ташкент — среди самых перспективных городов мира» — Озодбек читает новость (Ташкент, IT-экспорт $623,2 млн),
поворот «а твой бизнес до сих пор в тетрадке?», ноутбук: «конкурент уже заказал приложение», Озодбек: сделаем как My Week/Capital/School,
финал «следующей новостью будешь ты». Голос: Озодбек — Speko Puck (atempo 1.22), ноутбук — cartesia Alexei. БЕЗ музыки (просьба 11.12).
Usage: reel_tashkent_grows.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *
import reel_kit_ep1 as rk

VD, OUT = sys.argv[1], sys.argv[2]
FR = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else None
SUBS = [("l1", "Ого! Ташкент — среди самых перспективных городов мира!", "O"),
        ("l2", "А экспорт IT-услуг — уже 623 миллиона долларов! Город растёт, IT растёт!", "O"),
        ("l3", "А твой бизнес до сих пор в тетрадке?!", "O"),
        ("l4", "Пока ты смотришь это видео, конкурент уже заказал приложение.", "L"),
        ("l5", "Не отставай! Сделаем тебе новое приложение — как My Week, My Capital и My School!", "O"),
        ("l6", "Пришли ТЗ — и следующей новостью будешь ты! Подписывайся!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
YEL = (255, 236, 160); GRN = (52, 199, 89); RED = (230, 50, 60); BLU = (60, 150, 255); ORG = (255, 159, 10); MINT = (80, 230, 190)
G_BLU = radial((6, 10, 22), (40, 90, 190), cy=0.42, r=1000).convert("RGBA")
G_RED = radial((16, 8, 10), (170, 40, 50), cy=0.42, r=1000).convert("RGBA")
G_GRN = radial((6, 14, 10), (30, 120, 70), cy=0.42, r=1000).convert("RGBA")
G_PUR = radial((10, 6, 22), (90, 60, 220), cy=0.42, r=1000).convert("RGBA")
DARK = rk.DARK
SH = character("shock", "up"); HAP = character("happy", "up"); WAVE = character("happy", "wave"); PH = character("neutral", "phone")
SAD = character("sad", "down")

def skyline(w=1080, h=620, grow=1.0):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    import random; r = random.Random(4)
    xs = list(range(-20, w, 92))
    for i, x in enumerate(xs):
        bh = int(r.randint(180, 520) * ease(grow * 1.6 - i * 0.05)); bw = r.randint(70, 110)
        if bh <= 0: continue
        d.rounded_rectangle([x, h - bh, x + bw, h], 10, fill=(22, 30, 60, 255))
        rr = random.Random(i)
        for wy in range(h - bh + 22, h - 18, 40):
            for wx in range(x + 14, x + bw - 12, 28):
                if rr.random() < .5: d.rectangle([wx, wy, wx + 11, wy + 17], fill=(255, 214, 110, 255))
    th = int(560 * ease(grow * 1.4 - .3))
    if th > 0:
        d.polygon([(760, h), (785, h - th), (810, h)], fill=(22, 30, 60, 255))
        if th > 300: d.ellipse([764, h - th + 150, 806, h - th + 192], fill=(60, 80, 140, 255))
    return im

def news_card(lines, tag, col, w=940):
    f = F("Black", 64); h = 120 + 84 * len(lines)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(255, 255, 255, 250))
    tw, th, oy = text_size(d, tag, F("Black", 32))
    d.rounded_rectangle([36, 30, 36 + tw + 40, 30 + 58], 18, fill=col); d.text((56, 59 - th / 2 - oy), tag, font=F("Black", 32), fill=(255, 255, 255))
    for i, s in enumerate(lines):
        d.text((36, 108 + i * 84), s, font=f, fill=(20, 20, 24))
    return im

def notebook(k=1.0):
    im = Image.new("RGBA", (560, 640), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 559, 639], 24, fill=(245, 232, 200, 255), outline=(150, 120, 80), width=6)
    for y in range(90, 620, 52): d.line([30, y, 530, y], fill=(170, 190, 230), width=3)
    d.line([90, 0, 90, 640], fill=(230, 120, 120), width=4)
    rows = ["Алишер — 150 000?", "Заказ: 3 шт...", "позвонить??", "долг — ???"]
    for i, s in enumerate(rows[:max(1, int(k * 4 + .99))]):
        d.text((110, 52 + i * 104), s, font=F("Bold", 40), fill=(60, 60, 140))
    return im.rotate(-6, resample=Image.BICUBIC, expand=True)

def notif(text, sub, letter="!", col=RED, w=940):
    im = Image.new("RGBA", (w, 190), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, 189], 42, fill=(255, 255, 255, 250))
    d.rounded_rectangle([26, 38, 138, 150], 28, fill=col)
    tw, th, oy = text_size(d, letter, F("Black", 64)); d.text((82 - tw / 2, 94 - th / 2 - oy), letter, font=F("Black", 64), fill=(255, 255, 255))
    d.text((166, 34), sub, font=F("SemiBold", 30), fill=(140, 140, 150))
    d.text((166, 86), text, font=F("Bold", 44), fill=(20, 20, 24))
    return im

def mini_app(title, rows, col):
    im, d = phone_frame(title, "уже работает", accent=col)
    for i, (a, b) in enumerate(rows):
        card(d, 40, 240 + i * 160, 540, 136, a, b, col=col)
    d.rounded_rectangle([40, 760, 580, 870], 30, fill=col)
    f = F("Black", 40); s = "Открыть"; tw, th, oy = text_size(d, s, f); d.text((310 - tw / 2, 815 - th / 2 - oy), s, font=f, fill=(255, 255, 255))
    return im
APPS = [mini_app("My Week", [("Понедельник", "Школа 8:00"), ("Вторник", "Футбол 18:00"), ("Среда", "Купить лепёшку!")], BLU),
        mini_app("My Capital", [("Золото", "+12% за год"), ("Доллары", "$3 400"), ("Итог", "512 млн сум")], GRN),
        mini_app("My School", [("Игра по QR", "7«Б» — 28 учеников"), ("1 место", "Ахмад · 980"), ("2 место", "Малика · 940")], ORG)]

def s1(t, T):
    c = G_BLU.copy(); sh = math.sin(t * 40) * 8 if t < .7 else 0
    paste_c(c, skyline(grow=t / T * 1.3), W / 2, 1300, 1.0)
    paste_c(c, news_card(["Ташкент — среди самых", "перспективных", "городов мира"], "НОВОСТЬ · 09.12", RED), W / 2 + sh, 330, pop(t / .3))
    paste_c(c, SH, 820, 1180 + math.sin(t * 9) * 6, 0.42)
    paste_c(c, pill(["ОГО!"], F("Black", 90), (20, 20, 24), YEL + (255,)), 300, 760, pop((t - .1) / .25), min(1, t / .15))
    return c

def s2(t, T):
    c = G_BLU.copy(); k = t / T
    paste_c(c, skyline(grow=1.3 + k * .3), W / 2, 1300, 1.0)
    paste_c(c, pill(["Экспорт IT-услуг"], F("Black", 62), (255, 255, 255), BLU + (255,)), W / 2, 220, pop(t / .25))
    v = 623.2 * ease((t - .5) / 1.5)
    paste_c(c, pill([f"${v:,.1f} млн".replace(",", " ").replace(".", ",")], F("Black", 120), (20, 20, 24), MINT + (255,)), W / 2, 420, pop((t - .3) / .3))
    if k > .55:
        paste_c(c, pill(["Город растёт ↑", "IT растёт ↑"], F("Black", 64), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 650, pop((k - .55) / .12))
    paste_c(c, HAP, 820, 1190 + math.sin(t * 8) * 8, 0.42)
    return c

def s3(t, T):
    c = G_RED.copy(); sh = math.sin(t * 40) * 10 if t < .6 else 0
    paste_c(c, pill(["А твой бизнес", "до сих пор в тетрадке?!"], F("Black", 70), (255, 255, 255), RED + (255,), colors=[(255, 255, 255), YEL]), W / 2 + sh, 280, pop(t / .25))
    paste_c(c, notebook(t / T), 380, 900, 0.95, min(1, t / .2))
    paste_c(c, SAD, 820, 1180, 0.42)
    return c

def s4(t, T):
    c = DARK.copy(); k = t / T
    # часы
    cl = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(cl)
    d.ellipse([10, 10, 410, 410], fill=(255, 255, 255), outline=(30, 30, 36), width=14)
    for i in range(12):
        a = i * math.pi / 6; d.line([210 + math.sin(a) * 160, 210 - math.cos(a) * 160, 210 + math.sin(a) * 185, 210 - math.cos(a) * 185], fill=(30, 30, 36), width=8)
    a = t * math.pi * 1.6; d.line([210, 210, 210 + math.sin(a) * 150, 210 - math.cos(a) * 150], fill=RED, width=9)
    d.ellipse([196, 196, 224, 224], fill=(30, 30, 36))
    paste_c(c, cl, 300, 470, 0.9)
    paste_c(c, LAP[("wide", talking(t) and t < T - .4)], 760, 520, 0.38)
    if k > .5: paste_c(c, notif("Конкурент заказал приложение ✓", "Только что · Exclusive Apps"), W / 2, 900, 1, min(1, (k - .5) / .08))
    paste_c(c, SH, W / 2, 1270, 0.38)
    return c

def s5(t, T):
    c = G_PUR.copy(); k = t / T
    paste_c(c, pill(["НЕ ОТСТАВАЙ!"], F("Black", 84), (20, 20, 24), YEL + (255,)), W / 2, 190, pop(t / .25))
    i = min(2, int(max(0, k - .35) / .2)) if k > .35 else -1
    if i < 0:
        paste_c(c, pill(["Сделаем тебе", "НОВОЕ приложение"], F("Black", 76), (255, 255, 255), (0, 0, 0, 0), colors=[(255, 255, 255), YEL]), W / 2, 560, pop((t - .3) / .3))
    else:
        lk = (k - .35 - i * .2) / .05
        paste_c(c, APPS[i], W / 2 + (1 - ease(lk)) * 700, 900, 0.78)
        for j in range(3): paste_c(c, pill([" "], F("Black", 20), (0, 0, 0), ((255, 255, 255, 255) if j == i else (120, 100, 180, 255)), pad=(10, 4)), 490 + j * 50, 1420, 1)
    paste_c(c, WAVE, 170, 1340, 0.3)
    return c

def s6(t, T):
    c = G_GRN.copy(); k = t / T
    paste_c(c, pill(["Пришли ТЗ —"], F("Black", 80), (255, 255, 255), (0, 0, 0, 0)), W / 2, 200, pop(t / .25))
    card_ = news_card(["ТВОЙ бизнес", "запустил своё", "приложение!"], "СЛЕДУЮЩАЯ НОВОСТЬ", RED)
    paste_c(c, card_, W / 2, 560, pop((t - .3) / .35))
    if k > .55: paste_c(c, pill(["Подписывайся!"], F("Black", 70), (20, 20, 24), YEL + (255,)), W / 2, 930, pop((k - .55) / .12))
    paste_c(c, HAP, 820, 1230 + math.sin(t * 8) * 8, 0.38)
    paste_c(c, pill(["@exclusive_apps.uz · +998 90 970 06 03"], F("Bold", 34), (20, 20, 24), (255, 255, 255, 255)), W / 2, 1480, 1)
    return c

SCENES = [s1, s2, s3, s4, s5, s6]

if __name__ == "__main__":
    voice, cues = build_dialog(LINES, tail=0.9)
    dur = len(voice) / SR; bs = bounds(cues, dur)
    fns = []
    for i in range(len(cues)):
        a, b = bs[i]; st, en, txt, who = cues[i]
        col = (190, 220, 255) if who == "L" else (255, 236, 160)
        def g(t, T, i=i, st=st, a=a, txt=txt, col=col):
            c = SCENES[i](t, T); subtitle(c, txt, t - (st - a), col=col); return c
        fns.append((g, b - a))
    if FR:
        sheet = Image.new("RGB", (270 * len(fns), 480))
        for i, (fn, T) in enumerate(fns): sheet.paste(fn(T * .8, T).convert("RGB").resize((270, 480)), (i * 270, 0))
        sheet.save(FR); print("dur", round(dur, 2)); sys.exit()
    wd = os.path.dirname(os.path.abspath(OUT)) + "/tg_build"; os.makedirs(wd, exist_ok=True); files = []
    for i, (fn, T) in enumerate(fns):
        p = f"{wd}/sc{i:02d}.mp4"; render(fn, T, p, fade=0.06); files.append(p)
    open(f"{wd}/list.txt", "w").write("".join(f"file '{os.path.basename(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-c", "copy", f"{wd}/noaudio.mp4"], check=True)
    with wave.open(f"{wd}/voice.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voice, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/noaudio.mp4", "-i", f"{wd}/voice.wav", "-af", "loudnorm=I=-16:TP=-1.5,aresample=44100",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", "-movflags", "+faststart", OUT + ".part.mp4"], check=True)
    os.replace(OUT + ".part.mp4", OUT); print("ok", round(dur, 2))
