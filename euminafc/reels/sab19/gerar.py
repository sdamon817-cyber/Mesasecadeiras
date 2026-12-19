#!/usr/bin/env python3
"""Reels Mina 19/12: foto própria (IA) + frase motivacional original, sem logo, zoom suave."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.abspath(__file__))
FOT = os.path.join(R, "..", "..", "fotos")
MUS = os.path.join(R, "..", "..", "..", "musicas")
F = "/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf"
W, H = 1080, 1920
OURO = (232, 196, 104)
POSTS_A = [
 ("foto21", "Ninguém vê os dias em que você escolheu *não* *desistir.*", "danyvin-this-is-luxury-real-estate-634726.mp3", 6),
 ("foto19", "Descanso também faz parte do *plano.*", "blesksound-lo-fi-background-648361.mp3", 14),
 ("foto11", "Calma. O que é seu está sendo *construído.*", "the_mountain-jazz-lounge-645579.mp3", 16),
 ("foto20", "Primeiro você faz por necessidade. Depois, por *escolha.*", "sub_clair-luxury-571903.mp3", 33),
]
POSTS = [
 ("foto4", "Ninguém vai acreditar antes de *você.* Começa por aí.", "prettyjohn1-motivational-526517.mp3", 12),
 ("foto6", "Seu futuro agradece cada *não* que você disse hoje.", "blesksound-rap-beat-638268.mp3", 4),
 ("foto10", "Constância vence talento que não *aparece.*", "danyvin-this-is-luxury-real-estate-634726.mp3", 20),
]
INI = 5

def texto(frase, out):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(H // 2, H):  # degradê escuro só embaixo
        a = int(170 * (y - H / 2) / (H / 2)); d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    f = ImageFont.truetype(F, 68); words = frase.split(); lines, cur = [], []
    for w in words:
        t = " ".join(x.strip("*") for x in cur + [w])
        if cur and d.textlength(t, font=f) > 880: lines.append(cur); cur = [w]
        else: cur.append(w)
    lines.append(cur)
    y = 1330 - len(lines) * 84 / 2
    for ln in lines:
        x = (W - d.textlength(" ".join(p.strip("*") for p in ln), font=f)) / 2
        for i, p in enumerate(ln):
            t = p.strip("*") + (" " if i < len(ln) - 1 else "")
            d.text((x + 2, y + 3), t, font=f, fill=(0, 0, 0, 140))
            d.text((x, y), t, font=f, fill=OURO + (255,) if p.startswith("*") else (255, 255, 255, 255))
            x += d.textlength(t, font=f)
        y += 84
    im.save(out)

for i, (foto, frase, mus, off) in enumerate(POSTS, INI):
    ov = f"ov{i}.png"; texto(frase, ov); out = f"mina-sab-{i}.mp4"
    vf = (f"[0:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
          f"zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=240:s={W}x{H}:fps=30,format=yuv420p[b];"
          f"[1:v]format=rgba,fade=in:st=0.4:d=0.6:alpha=1[t];[b][t]overlay=0:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg","-y","-loglevel","error","-loop","1","-i",os.path.join(FOT,foto+".jpg"),"-loop","1","-i",ov,
        "-ss",str(off),"-i",os.path.join(MUS,mus),"-filter_complex",vf,"-map","[v]","-map","2:a","-t","8",
        "-af","afade=t=in:d=0.4,afade=t=out:st=7.2:d=0.8,volume=0.85","-c:v","libx264","-preset","veryfast","-crf","20",
        "-c:a","aac","-b:a","160k","-shortest",out], check=True)
    print(out)
