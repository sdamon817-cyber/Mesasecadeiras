#!/usr/bin/env python3
"""Reel 1080x1920 em tela dividida com o mascote (aprendido 23/12):
topo = vídeo do mascote sentado na cadeira (loop, sem o áudio dele);
meio = faixa vermelha com o texto da cena (palavras de destaque em verde);
baixo = fotos reais da cena com zoom lento.
Uso: python3 montar_reel_avatar.py roteiro.json saida.mp4 [avatar.mp4]
roteiro = {"musica": "...mp3", "cenas": [{"foto": "...", "texto": "...", "destaque": 2, "dur": 2.4}, ...]}"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
TOP, BAND = 860, 230
BOT = H - TOP - BAND
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def run(c): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def faixa(texto, destaque, path):
    f = ImageFont.truetype(FONT, 60); pal = texto.upper().split(); n = len(pal)
    im = Image.new("RGBA", (W, BAND), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    linhas, cur = [], []
    for i, p in enumerate(pal):
        t = " ".join(pal[j] for j in cur + [i])
        if cur and d.textlength(t, font=f) > 960: linhas.append(cur); cur = [i]
        else: cur.append(i)
    linhas.append(cur)
    lh = 70; bh = len(linhas) * lh + 40
    larg = max(d.textlength(" ".join(pal[j] for j in l), font=f) for l in linhas) + 60
    y0 = (BAND - bh) // 2
    d.rounded_rectangle(((W - larg) / 2, y0, (W + larg) / 2, y0 + bh), 22, fill=(196, 24, 36, 245))
    esp = d.textlength(" ", font=f)
    for li, l in enumerate(linhas):
        x = (W - d.textlength(" ".join(pal[j] for j in l), font=f)) / 2; y = y0 + 16 + li * lh
        for j in l:
            cor = (70, 240, 90) if j >= n - destaque else (255, 255, 255)
            d.text((x + 2, y + 3), pal[j], font=f, fill=(0, 0, 0, 140)); d.text((x, y), pal[j], font=f, fill=cor)
            x += d.textlength(pal[j], font=f) + esp
    im.save(path)

def montar(r, saida, avatar):
    tmp = tempfile.mkdtemp(prefix="rav_"); segs = []
    for i, c in enumerate(r["cenas"]):
        d = c.get("dur", 2.4); nf = int(round(d * FPS))
        fx = os.path.join(tmp, f"f{i}.png"); faixa(c["texto"], c.get("destaque", 2), fx)
        s = os.path.join(tmp, f"s{i}.mp4")
        z = f"1+0.08*on/{nf}" if i % 2 == 0 else f"1.08-0.08*on/{nf}"
        run(["ffmpeg", "-y", "-loop", "1", "-i", os.path.join(RAIZ, c["foto"]), "-loop", "1", "-i", fx, "-filter_complex",
             f"[0]scale={int(W*1.4)}:{int(BOT*1.4)}:force_original_aspect_ratio=increase,crop={int(W*1.4)}:{int(BOT*1.4)},"
             f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s={W}x{BOT}:fps={FPS}[b];"
             f"color=c=black:s={W}x{H-TOP}:r={FPS}:d={d}[cv];[cv][b]overlay=0:{BAND}[cb];[cb][1]overlay=0:0,format=yuv420p[v]",
             "-map", "[v]", "-frames:v", str(nf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", s])
        segs.append((s, d))
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{s}'\n" for s, _ in segs))
    baixo = os.path.join(tmp, "baixo.mp4"); run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", baixo])
    total = sum(d for _, d in segs)
    info = {m["arquivo"]: m for m in json.load(open(os.path.join(RAIZ, "musicas", "musicas.json")))}
    mus = r.get("musica", "prettyjohn1-motivational-526517.mp3"); off = info.get(mus, {}).get("offset_s", 0)
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", avatar, "-i", baixo, "-ss", str(off), "-i", os.path.join(RAIZ, "musicas", mus),
         "-filter_complex",
         f"[0:v]fps={FPS},scale=-2:{TOP},crop={W}:{TOP},setsar=1[top];[1:v]setsar=1[bt];[top][bt]vstack=inputs=2[st];"
         f"color=c=0x38E05A:s={W}x10:r={FPS}:d={total:.3f}[bar];[st][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={TOP-10}:shortest=1,format=yuv420p[v];"
         f"[2:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume=0.8,afade=t=in:d=0.3,afade=t=out:st={total-0.8:.3f}:d=0.8[a]",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", saida])
    return total

if __name__ == "__main__":
    r = json.load(open(sys.argv[1])); av = sys.argv[3] if len(sys.argv) > 3 else os.path.join(RAIZ, "avatar", "mascote-1.mp4")
    print(f"{sys.argv[2]}: {montar(r, sys.argv[2], av):.2f}s")
