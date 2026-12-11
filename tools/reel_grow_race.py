"""11.12: «Город растёт. Мы растём. А твоя компания?» — гонка графиков на светлом «миллиметровке»: город/IT/мы растём,
«твоя компания» на нуле → пришли ТЗ → твой столбик улетает ракетой. Озодбек (Puck, atempo 1.2). БЕЗ музыки.
Usage: reel_grow_race.py voice_dir out.mp4 [--frames sheet.jpg]"""
import math, os, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_speko_kit import *

VD, OUT = sys.argv[1], sys.argv[2]
FR = sys.argv[sys.argv.index("--frames") + 1] if "--frames" in sys.argv else None
SUBS = [("l1", "Город растёт. Мы растём. А твоя компания?", "O"),
        ("l2", "Ташкент — в списке самых перспективных городов мира. IT-экспорт — 623 миллиона долларов!", "O"),
        ("l3", "А мы уже сделали три приложения: My Week, My Capital и My School!", "O"),
        ("l4", "А твоя компания всё ещё стоит на месте? Заказы в тетрадке, клиенты в звонках?", "O"),
        ("l5", "Давай расти вместе! Пришли ТЗ — и мы сделаем тебе приложение!", "O"),
        ("l6", "Подписывайся — посмотрим, кто вырастет быстрее!", "O")]
LINES = [(f"{VD}/{n}.wav", s, w) for n, s, w in SUBS]
INK = (22, 22, 30); GRID = (222, 228, 240); PAPER = (248, 249, 252)
BLU = (40, 120, 255); PUR = (120, 70, 255); GRY = (170, 172, 185); GRN = (30, 200, 110); RED = (240, 60, 70); YEL = (255, 210, 40); ORG = (255, 150, 20)

def paper():
    im = Image.new("RGBA", (W, H), PAPER + (255,)); d = ImageDraw.Draw(im)
    for x in range(0, W, 54): d.line([x, 0, x, H], fill=GRID, width=2)
    for y in range(0, H, 54): d.line([0, y, W, y], fill=GRID, width=2)
    return im
PAPER_IM = paper()
HAP = character("happy", "up"); WAVE = character("happy", "wave"); SAD = character("sad", "down"); SH = character("shock", "up"); NEU = character("neutral", "down")
BASE = 1240

def label(d, cx, y, s, col, size=40):
    f = F("Black", size); tw, th, oy = text_size(d, s, f); d.text((cx - tw / 2, y - oy), s, font=f, fill=col)

def bars(c, vals, names, cols, tops=None, highlight=None):
    d = ImageDraw.Draw(c); n = len(vals); bw = 200; gap = (W - n * bw) / (n + 1)
    d.line([60, BASE, W - 60, BASE], fill=INK, width=8)
    for i, (v, nm, col) in enumerate(zip(vals, names, cols)):
        x = gap + i * (bw + gap); h = int(v * 640)
        if h > 4:
            d.rounded_rectangle([x, BASE - h, x + bw, BASE], 26, fill=col)
            d.rectangle([x, BASE - min(h, 30), x + bw, BASE], fill=col)
        label(d, x + bw / 2, BASE + 24, nm, INK, 38)
        if tops and tops[i]: label(d, x + bw / 2, BASE - h - 80, tops[i], col if col != GRY else RED, 58)

def s1(t, T):
    c = PAPER_IM.copy(); k = t / T
    g1 = ease((k - .02) / .25); g2 = ease((k - .3) / .25)
    tops = ["↑" if g1 > .5 else "", "↑" if g2 > .5 else "", "?" if k > .62 else ""]
    bars(c, [.82 * g1, .7 * g2, 0.0], ["Город", "Мы", "Твоя компания"], [BLU, PUR, GRY], tops)
    lines = [("Город растёт.", INK, .0), ("Мы растём.", PUR, .3), ("А твоя компания?", RED, .62)]
    for i, (s, col, st) in enumerate(lines):
        if k > st: paste_c(c, pill([s], F("Black", 76), col if col != INK else (255, 255, 255), (INK + (255,)) if col == INK else (255, 255, 255, 255)), W / 2, 150 + i * 120, pop((k - st) / .1))
    paste_c(c, WAVE, 930, 1420, 0.24)
    return c

def s2(t, T):
    c = PAPER_IM.copy(); d = ImageDraw.Draw(c); k = t / T
    pts = [(90, 1180), (260, 1130), (420, 1020), (580, 960), (740, 760), (900, 560), (1000, 420)]
    m = ease(k / .8) * (len(pts) - 1); n = int(m)
    seg = pts[:n + 1]
    if n < len(pts) - 1:
        a = m - n; x0, y0 = pts[n]; x1, y1 = pts[n + 1]; seg = seg + [(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a)]
    d.line([60, 1240, W - 60, 1240], fill=INK, width=8); d.line([70, 1240, 70, 300], fill=INK, width=8)
    if len(seg) > 1: d.line(seg, fill=GRN, width=18, joint="curve")
    ex, ey = seg[-1]; d.ellipse([ex - 22, ey - 22, ex + 22, ey + 22], fill=GRN)
    paste_c(c, pill(["Ташкент — в топе", "перспективных городов мира"], F("Black", 54), (255, 255, 255), BLU + (255,)), W / 2, 220, pop(k / .1))
    if k > .5:
        v = 623.2 * ease((k - .5) / .3)
        paste_c(c, pill([f"IT-экспорт ${v:,.1f} млн".replace(",", " ").replace(".", ",")], F("Black", 58), INK, YEL + (255,)), 520, 640, pop((k - .5) / .1))
    paste_c(c, HAP, 150, 1420, 0.24)
    return c

def app_block(name, col, w=520, h=170):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=col)
    d.rounded_rectangle([24, 30, 134, 140], 30, fill=(255, 255, 255, 230))
    f = F("Black", 64); tw, th, oy = text_size(d, name[3], f); d.text((79 - tw / 2, 85 - th / 2 - oy), name[3], font=f, fill=col)
    d.text((160, 52), name, font=F("Black", 58), fill=(255, 255, 255))
    return im

def s3(t, T):
    c = PAPER_IM.copy(); d = ImageDraw.Draw(c); k = t / T
    paste_c(c, pill(["Мы уже сделали"], F("Black", 70), (255, 255, 255), PUR + (255,)), W / 2, 180, pop(k / .1))
    d.line([60, BASE, W - 60, BASE], fill=INK, width=8)
    apps = [("My Week", BLU), ("My Capital", GRN), ("My School", ORG)]
    for i, (nm, col) in enumerate(apps):
        st = .22 + i * .2
        if k > st:
            a = ease((k - st) / .12); x = 300 + i * 120; y = BASE - 100 - i * 200 - (1 - a) * 500
            paste_c(c, app_block(nm, col), x + 140, y, 1, a)
    if k > .82: label(d, 880, 380, "3 ↑", PUR, 120)
    paste_c(c, HAP, 150, 1420, 0.24)
    return c

def s4(t, T):
    c = PAPER_IM.copy(); d = ImageDraw.Draw(c); k = t / T
    paste_c(c, pill(["Твоя компания"], F("Black", 70), (255, 255, 255), INK + (255,)), W / 2, 180, pop(k / .1))
    d.line([60, 900, W - 60, 900], fill=GRY, width=16)
    x = 60 + (W - 120) * (k * 1.2 % 1); d.ellipse([x - 20, 880, x + 20, 920], fill=RED)
    label(d, W / 2, 960, "0%  —  стоит на месте", GRY, 56)
    if k > .4: paste_c(c, pill(["Заказы — в тетрадке"], F("Black", 52), INK, (255, 255, 255, 255)), 380, 520, pop((k - .4) / .1))
    if k > .6: paste_c(c, pill(["Клиенты — в звонках"], F("Black", 52), INK, (255, 255, 255, 255)), 640, 660, pop((k - .6) / .1))
    paste_c(c, SAD, W / 2, 1300, 0.36)
    return c

def rocket(sz=1.0):
    im = Image.new("RGBA", (200, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(100, 0), (160, 120), (160, 230), (40, 230), (40, 120)], fill=(255, 255, 255), outline=INK)
    d.ellipse([72, 90, 128, 146], fill=BLU, outline=INK, width=6)
    d.polygon([(40, 170), (0, 250), (40, 230)], fill=RED); d.polygon([(160, 170), (200, 250), (160, 230)], fill=RED)
    d.polygon([(60, 230), (140, 230), (100, 320)], fill=ORG)
    return im

def s5(t, T):
    c = PAPER_IM.copy(); k = t / T
    g = ease((k - .35) / .35)
    bars(c, [.82, .7, .05 + .95 * g], ["Город", "Мы", "Твоя компания"], [BLU, PUR, GRN if g > .05 else GRY], ["↑", "↑", "↑↑↑" if g > .9 else ""])
    if g > 0:
        bw = 200; gap = (W - 3 * bw) / 4; x = gap * 3 + bw * 2 + bw / 2; h = (.05 + .95 * g) * 640
        paste_c(c, rocket(), x, BASE - h - 140, 0.7)
    paste_c(c, pill(["Давай расти вместе!"], F("Black", 72), (255, 255, 255), GRN + (255,)), W / 2, 150, pop(k / .1))
    if k > .3: paste_c(c, pill(["Пришли ТЗ — сделаем приложение"], F("Black", 50), INK, YEL + (255,)), W / 2, 290, pop((k - .3) / .1))
    paste_c(c, SH, 150, 1420, 0.24)
    return c

def s6(t, T):
    c = PAPER_IM.copy(); d = ImageDraw.Draw(c); k = t / T
    bars(c, [.82, .7, 1.0], ["Город", "Мы", "Ты"], [BLU, PUR, GRN], ["↑", "↑", "↑↑↑"])
    paste_c(c, pill(["Кто вырастет быстрее?"], F("Black", 70), (255, 255, 255), INK + (255,)), W / 2, 150, pop(k / .12))
    paste_c(c, pill(["Подписывайся!"], F("Black", 64), INK, YEL + (255,)), W / 2, 290, pop((k - .2) / .12))
    paste_c(c, pill(["@exclusive_apps.uz · +998 90 970 06 03"], F("Bold", 36), (255, 255, 255), PUR + (255,)), W / 2, 1440, 1)
    paste_c(c, WAVE, 930, 1420, 0.24)
    return c

SCENES = [s1, s2, s3, s4, s5, s6]
if __name__ == "__main__":
    voice, cues = build_dialog(LINES, pre=0.15, gap=0.25, tail=0.9)
    dur = len(voice) / SR; bs = bounds(cues, dur); fns = []
    for i in range(len(cues)):
        a, b = bs[i]; st, en, txt, who = cues[i]
        def g(t, T, i=i, st=st, a=a, txt=txt):
            c = SCENES[i](t, T); subtitle(c, txt, t - (st - a), col=(255, 255, 255)); return c
        fns.append((g, b - a))
    if FR:
        sheet = Image.new("RGB", (270 * len(fns), 480))
        for i, (fn, T) in enumerate(fns): sheet.paste(fn(T * .85, T).convert("RGB").resize((270, 480)), (i * 270, 0))
        sheet.save(FR); print("dur", round(dur, 2)); sys.exit()
    wd = os.path.dirname(os.path.abspath(OUT)) + "/race_build"; os.makedirs(wd, exist_ok=True); files = []
    for i, (fn, T) in enumerate(fns):
        p = f"{wd}/sc{i:02d}.mp4"; render(fn, T, p, fade=0.05); files.append(p)
    open(f"{wd}/list.txt", "w").write("".join(f"file '{os.path.basename(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-c", "copy", f"{wd}/noaudio.mp4"], check=True)
    with wave.open(f"{wd}/voice.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voice, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/noaudio.mp4", "-i", f"{wd}/voice.wav", "-af", "loudnorm=I=-16:TP=-1.5,aresample=44100",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", "-movflags", "+faststart", OUT + ".part.mp4"], check=True)
    os.replace(OUT + ".part.mp4", OUT); print("ok", round(dur, 2))
