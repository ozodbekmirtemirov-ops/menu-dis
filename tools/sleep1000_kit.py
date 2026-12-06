"""Сериал «Вклад на 1000 лет» (06.12): общий движок БЕЗ музыки (Озодбек просил: только голоса).
Голоса Speko google-tts gemini-3.8-flash-lite-tts: Озодбек — Puck (весёлый, молодой), рассказчик — Fenrir,
банкир/старшие — Algenib. Каждая реплика: обрезка тишины + atempo 1.25..1.35.
make_episode(lines, scenes, out, wd): lines=[(wav, subtitle, who)] who: O/N/B; scenes=[fn(t,T)]."""
import math, os, subprocess, sys, wave, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reel_kit_ep1 import W, H, F, ease, pop, pill, paste_c, text_size, render, radial, vgrad
from make_plov import subtitle
from character_v2 import character

SR = 44100
COL = {"O": (255, 236, 160), "N": (255, 255, 255), "B": (170, 220, 255), "X": (200, 255, 200)}
_CH = {}
def ch(mood="neutral", arms="down"):
    k = (mood, arms)
    if k not in _CH: _CH[k] = character(mood, arms)
    return _CH[k]

def read(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def build(lines, pre=0.25, gap=0.28, tail=1.2):
    parts, t, cues = [np.zeros(int(pre * SR))], pre, []
    for i, (p, txt, who) in enumerate(lines):
        a = read(p); cues.append((t, t + len(a) / SR, txt, who)); parts.append(a); t += len(a) / SR
        g = tail if i == len(lines) - 1 else gap; parts.append(np.zeros(int(g * SR))); t += g
    return np.concatenate(parts), cues

def make_episode(lines, scenes, out, wd, sheet=None):
    os.makedirs(wd, exist_ok=True)
    voice, cues = build(lines); dur = len(voice) / SR
    bs = []
    for i in range(len(cues)):
        a = 0 if i == 0 else (cues[i - 1][1] + cues[i][0]) / 2
        b = dur if i == len(cues) - 1 else (cues[i][1] + cues[i + 1][0]) / 2
        bs.append((a, b))
    fns = []
    for i in range(len(cues)):
        a, b = bs[i]; st, en, txt, who = cues[i]
        def g(t, T, i=i, st=st, a=a, txt=txt, who=who, en=en):
            c = scenes[i](t, T, t >= st - a and t <= en - a)
            if txt: subtitle(c, txt, t - (st - a), col=COL[who])
            return c
        fns.append((g, b - a))
    if sheet:
        n = len(fns); cols = min(n, 6); rows = math.ceil(n / cols)
        sh = Image.new("RGB", (270 * cols, 480 * rows))
        for i, (fn, T) in enumerate(fns):
            sh.paste(fn(T * 0.7, T).convert("RGB").resize((270, 480)), ((i % cols) * 270, (i // cols) * 480))
        sh.save(sheet); print("sheet", sheet, "dur", round(dur, 2)); return
    files = []
    for i, (fn, T) in enumerate(fns):
        p = f"{wd}/sc{i:02d}.mp4"; render(fn, T, p, fade=0.08); files.append(p); print("scene", i, flush=True)
    open(f"{wd}/list.txt", "w").write("".join(f"file '{os.path.basename(f)}'\n" for f in files))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-c", "copy", f"{wd}/noaudio.mp4"], check=True)
    with wave.open(f"{wd}/voice.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(voice, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{wd}/noaudio.mp4", "-i", f"{wd}/voice.wav",
                    "-filter_complex", "[1:a]loudnorm=I=-15:TP=-1.5,aresample=44100[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.2f}", "-movflags", "+faststart", out], check=True)
    print("done", out, round(dur, 2))

# ---------------- backgrounds ----------------
def old_city():
    """1026: закат, силуэты куполов и минаретов."""
    im = vgrad((255, 150, 90), (120, 60, 110)).convert("RGBA"); d = ImageDraw.Draw(im)
    d.ellipse([W / 2 - 170, 420, W / 2 + 170, 760], fill=(255, 220, 140))
    sil = (70, 34, 70)
    for x, w_, h_ in [(60, 220, 420), (300, 260, 360), (600, 200, 470), (820, 260, 380)]:
        top = 1200 - h_
        d.rectangle([x, top, x + w_, 1500], fill=sil)
        d.ellipse([x + 20, top - w_ * 0.45, x + w_ - 20, top + w_ * 0.4], fill=sil)
        d.polygon([(x + w_ / 2 - 8, top - w_ * 0.45), (x + w_ / 2 + 8, top - w_ * 0.45), (x + w_ / 2, top - w_ * 0.45 - 60)], fill=sil)
    for x in (250, 560, 790):
        d.rectangle([x, 520, x + 44, 1500], fill=sil); d.rectangle([x - 14, 520, x + 58, 560], fill=sil)
        d.polygon([(x - 6, 520), (x + 50, 520), (x + 22, 450)], fill=sil)
    d.rectangle([0, 1450, W, H], fill=(52, 26, 52))
    return im

def bank_inside():
    im = vgrad((96, 62, 40), (54, 34, 24)).convert("RGBA"); d = ImageDraw.Draw(im)
    for x in (40, 400, 760):
        d.rectangle([x, 300, x + 280, 1150], fill=(120, 80, 52))
        d.pieslice([x, 160, x + 280, 440], 180, 360, fill=(120, 80, 52))
        d.rectangle([x + 30, 330, x + 250, 1120], fill=(70, 120, 150))
        d.pieslice([x + 30, 190, x + 250, 470], 180, 360, fill=(70, 120, 150))
    for x in (120, 960):
        d.ellipse([x - 40, 700, x + 40, 780], fill=(255, 200, 90))
        im.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, 0)))
    d.rectangle([0, 1150, W, H], fill=(86, 54, 34))
    for y in range(1150, H, 90): d.line([(0, y), (W, y)], fill=(70, 44, 28), width=3)
    glow = radial((0, 0, 0), (255, 190, 90), cy=0.38, r=800).convert("L").point(lambda v: v // 3)
    im = Image.composite(Image.new("RGBA", (W, H), (255, 200, 120, 255)), im, glow)
    return im

def counter(d, y=1180):
    d.rounded_rectangle([60, y, W - 60, y + 260], 24, fill=(110, 66, 36))
    d.rectangle([60, y, W - 60, y + 40], fill=(160, 104, 60))

def banker(talk=False, point=False):
    """Старый банкир: чалма, белая борода, полосатый халат (чапан)."""
    s = 2; im = Image.new("RGBA", (500 * s, 760 * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); P = lambda v: v * s
    cx = P(250)
    d.rounded_rectangle([cx - P(170), P(430), cx + P(170), P(760)], P(80), fill=(40, 70, 140))
    for i in range(-4, 5): d.line([(cx + P(i * 38), P(450)), (cx + P(i * 38), P(760))], fill=(200, 60, 70), width=P(10))
    if point:
        d.line([(cx + P(150), P(500)), (cx + P(260), P(380))], fill=(40, 70, 140), width=P(56))
        d.ellipse([cx + P(235), P(345), cx + P(295), P(405)], fill=(226, 180, 140))
    d.ellipse([cx - P(110), P(170), cx + P(110), P(410)], fill=(226, 180, 140))
    d.ellipse([cx - P(130), P(60), cx + P(130), P(250)], fill=(250, 250, 245))
    d.ellipse([cx - P(40), P(40), cx + P(40), P(110)], fill=(250, 250, 245))
    d.line([(cx - P(110), P(200)), (cx + P(110), P(160))], fill=(220, 220, 214), width=P(8))
    d.ellipse([cx - P(15), P(165), cx + P(15), P(195)], fill=(0, 160, 120))
    for sx in (-1, 1):
        d.ellipse([cx + sx * P(45) - P(12), P(260), cx + sx * P(45) + P(12), P(286)], fill=(40, 30, 26))
        d.line([(cx + sx * P(20), P(240)), (cx + sx * P(75), P(236))], fill=(240, 240, 240), width=P(9))
    d.chord([cx - P(115), P(290), cx + P(115), P(520)], 0, 180, fill=(245, 245, 245))
    d.ellipse([cx - P(70), P(300), cx + P(70), P(345)], fill=(245, 245, 245))
    if talk: d.ellipse([cx - P(22), P(330), cx + P(22), P(372)], fill=(120, 40, 40))
    else: d.line([(cx - P(22), P(352)), (cx + P(22), P(352))], fill=(120, 40, 40), width=P(6))
    d.ellipse([cx - P(16), P(285), cx + P(16), P(320)], fill=(210, 150, 115))
    return im.resize((500, 760), Image.LANCZOS)

_B = {}
def bk(talk, point=False):
    k = (talk, point)
    if k not in _B: _B[k] = banker(talk, point)
    return _B[k]

def capsule(glow=1.0, lid=0.0, inside=None):
    """Капсула сна. lid 0 — открыта, 1 — закрыта (стекло)."""
    w, h = 900, 420; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.rounded_rectangle([20, 150, w - 20, h - 20], 140, fill=(80, 220, 255, int(160 * glow)))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    d.rounded_rectangle([40, 170, w - 40, h - 40], 120, fill=(235, 240, 248))
    d.rounded_rectangle([70, 200, w - 70, h - 90], 100, fill=(200, 210, 225))
    d.line([(120, h - 70), (w - 120, h - 70)], fill=(80, 220, 255), width=10)
    if inside is not None: im.alpha_composite(inside, (int(w / 2 - inside.width / 2), 120))
    if lid > 0:
        gl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gld = ImageDraw.Draw(gl)
        y0 = int(200 - 170 * lid)
        gld.rounded_rectangle([60, y0, w - 60, h - 80], 130, fill=(150, 230, 255, int(110 * lid)), outline=(255, 255, 255, int(220 * lid)), width=6)
        im.alpha_composite(gl)
    return im

def zzz(c, t, x, y):
    d = ImageDraw.Draw(c)
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        d.text((x + ph * 120, y - ph * 260), "Z", font=F("Black", int(60 + 50 * ph)), fill=(255, 255, 255, int(255 * (1 - ph))))

def money(n=1):
    im = Image.new("RGBA", (300, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(n):
        o = k * 10
        d.rounded_rectangle([10 + o, 20 - o, 290 - 20 + o, 150 - o], 16, fill=(120, 190, 110), outline=(60, 120, 60), width=5)
        d.ellipse([110 + o, 45 - o, 190 + o, 125 - o], outline=(60, 120, 60), width=5)
        d.text((136 + o, 52 - o), "$", font=F("Black", 56), fill=(50, 100, 50))
    return im

def badge(c, text, t, y=180, bg=(255, 255, 255), fg=(20, 20, 24), size=56, delay=0.1):
    p = pill([text], F("Black", size), fg, bg)
    paste_c(c, p, W / 2, y, pop((t - delay) / 0.4))

def end_card(t, T, title, sub):
    """Анонс следующей серии."""
    c = radial((14, 10, 30), (90, 50, 200), cy=0.4).convert("RGBA")
    badge(c, title, t, 640, (255, 214, 64), (20, 20, 24), 76)
    badge(c, sub, t, 800, (255, 255, 255), (20, 20, 24), 46, 0.3)
    badge(c, "Подпишись, чтобы не пропустить", t, 980, (110, 70, 255), (255, 255, 255), 40, 0.6)
    return c

def ad_card(t, T, sp):
    """Финал каждой серии: реклама Exclusive Apps."""
    c = radial((10, 12, 28), (40, 120, 255), cy=0.42).convert("RGBA"); d = ImageDraw.Draw(c)
    badge(c, "EXCLUSIVE APPS", t, 300, (255, 255, 255), (30, 30, 40), 64)
    badge(c, "Приложение под ваш заказ", t, 470, (110, 70, 255), (255, 255, 255), 50, 0.25)
    for i, s in enumerate(["📱 для офиса", "🏫 для школы", "🛒 для бизнеса"]):
        s = s[2:]
        p = pill(["• " + s], F("Bold", 44), (20, 20, 24), (255, 255, 255))
        paste_c(c, p, W / 2, 620 + i * 120, pop((t - 0.5 - i * 0.2) / 0.4))
    badge(c, "Пришлите ТЗ — сделаем!", t, 1040, (255, 214, 64), (20, 20, 24), 54, 1.2)
    badge(c, "+998 90 970 06 03", t, 1180, (255, 255, 255), (20, 20, 24), 50, 1.5)
    return c
