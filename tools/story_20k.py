import sys, random
sys.path.insert(0, '/home/claude/media/tools')
from PIL import Image, ImageDraw
from reel_kit_ep1 import W, H, F, pill, paste_c, radial
from character_v2 import character
PUR=(110,70,255)
c = radial((10,10,16),(120,60,30),cy=0.42,r=1000).convert("RGBA")
d = ImageDraw.Draw(c); random.seed(20)
cols=[(255,200,60),(110,70,255),(255,90,140),(80,200,255),(120,230,140)]
for _ in range(90):
    x,y=random.randint(30,1050),random.randint(150,1750)
    if (220<y<780 and 120<x<960) or (1380<y<1600 and 190<x<890) or (880<y<1400 and 380<x<720): continue
    s=random.randint(10,22); col=random.choice(cols)
    if random.random()<.5: d.ellipse([x,y,x+s,y+s],fill=col)
    else: d.rounded_rectangle([x,y,x+s*2,y+s],4,fill=col)
paste_c(c, pill(["Наш первый рекорд"], F("Black",50),(255,255,255),PUR+(255,),pad=(40,18)), W/2, 290)
paste_c(c, pill(["21 000"], F("Black",210),(255,210,70),(0,0,0,0)), W/2, 470)
paste_c(c, pill(["просмотров за 30 дней"], F("Black",62),(255,255,255),(0,0,0,0)), W/2, 610)
paste_c(c, pill(["Спасибо, что смотрите! ❤"], F("SemiBold",44),(200,200,215),(0,0,0,0)), W/2, 710)
paste_c(c, character("happy","wave"), W/2, 1130, 0.62)
paste_c(c, pill(["Следующая цель —","50 000 просмотров!"], F("Bold",56),(20,20,24),(255,255,255,255),colors=[(20,20,24),PUR]), W/2, 1490)
c.convert("RGB").save(sys.argv[1], quality=92)
