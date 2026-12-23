#!/usr/bin/env python3
"""Monta um Reel 1080x1920 no padrão @lucrocommesas.

Cada cena = foto com zoom lento + caixa escura com texto em caixa alta
(palavras finais destacadas em amarelo/verde) + barra de progresso verde.
Trilha: batida simples gerada aqui (sem direitos de terceiros) + whoosh nos cortes.

Uso: python3 montar_reel.py roteiro.json saida.mp4
roteiro.json = {"cenas": [{"foto": "banco-de-imagens/x.jpg", "texto": "...",
                           "destaque": 2, "cor": "amarelo", "dur": 2.6}, ...],
                "semente": 3}
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
CORES = {"amarelo": (255, 198, 41), "verde": (56, 224, 90), "branco": (255, 255, 255),
         "laranja": (255, 140, 40), "ciano": (60, 210, 255), "rosa": (255, 90, 160),
         "vermelho": (200, 30, 30), "preto": (20, 20, 20)}
XF = 0.25  # duração do dissolve entre cenas


def fundo(foto, path):
    """Foto preenchendo 9:16; se for horizontal/pequena, usa fundo desfocado."""
    im = Image.open(foto).convert("RGB")
    S = 1.5
    w, h = int(W * S), int(H * S)
    r = im.height / im.width
    def cover(img):
        k = max(w / img.width, h / img.height)
        img = img.resize((math.ceil(img.width * k), math.ceil(img.height * k)), Image.LANCZOS)
        x, y = (img.width - w) // 2, (img.height - h) // 2
        return img.crop((x, y, x + w, y + h))
    if r >= 1.25:
        out = cover(im)
    else:
        bg = cover(im).filter(ImageFilter.GaussianBlur(40))
        bg = Image.blend(bg, Image.new("RGB", bg.size, (0, 0, 0)), 0.35)
        k = w / im.width
        fg = im.resize((w, int(im.height * k)), Image.LANCZOS)
        bg.paste(fg, (0, (h - fg.height) // 2))
        out = bg
    out.save(path, quality=92)


def fundo_dividido(foto1, foto2, path):
    """Tela dividida (quebra de padrão): foto1 em cima, foto2 embaixo, linha fina no meio."""
    S = 1.5
    w, h = int(W * S), int(H * S)
    def cover(img, ww, hh):
        img = Image.open(img).convert("RGB")
        k = max(ww / img.width, hh / img.height)
        img = img.resize((math.ceil(img.width * k), math.ceil(img.height * k)), Image.LANCZOS)
        x, y = (img.width - ww) // 2, (img.height - hh) // 2
        return img.crop((x, y, x + ww, y + hh))
    out = Image.new("RGB", (w, h))
    out.paste(cover(foto1, w, h // 2), (0, 0))
    out.paste(cover(foto2, w, h - h // 2), (0, h // 2))
    ImageDraw.Draw(out).rectangle((0, h // 2 - 4, w, h // 2 + 4), fill=(255, 255, 255))
    out.save(path, quality=92)


def caixa_texto(texto, destaque, cor, path, pos=0.44, caixa=(22, 22, 22, 190), base="branco"):
    font = ImageFont.truetype(FONT, 76)
    palavras = texto.upper().split()
    n = len(palavras)
    cores = [CORES[base]] * (n - destaque) + [CORES[cor]] * destaque
    maxw = 880
    linhas, atual = [], []
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for i, p in enumerate(palavras):
        teste = " ".join(palavras[j] for j in atual + [i])
        if atual and d.textlength(teste, font=font) > maxw:
            linhas.append(atual)
            atual = [i]
        else:
            atual.append(i)
    linhas.append(atual)
    lh = 92
    pad_x, pad_y = 46, 40
    larg = max(d.textlength(" ".join(palavras[j] for j in l), font=font) for l in linhas)
    bw, bh = int(larg + 2 * pad_x), int(len(linhas) * lh + 2 * pad_y)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    x0, y0 = (W - bw) // 2, int(H * pos - bh / 2)
    dr.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), 34, fill=tuple(caixa))
    esp = d.textlength(" ", font=font)
    for li, l in enumerate(linhas):
        lw = d.textlength(" ".join(palavras[j] for j in l), font=font)
        x = (W - lw) / 2
        y = y0 + pad_y + li * lh - 6
        for j in l:
            if base == "branco":
                dr.text((x + 2, y + 3), palavras[j], font=font, fill=(0, 0, 0, 120))
            dr.text((x, y), palavras[j], font=font, fill=cores[j] + (255,))
            x += d.textlength(palavras[j], font=font) + esp
    img.save(path)


def trilha(cortes, dur, semente, path, sr=44100):
    rng = np.random.default_rng(semente)
    bpm = [100, 104, 108, 112, 96][semente % 5]
    raiz = [196.0, 220.0, 174.6, 207.7, 185.0][(semente // 5) % 5]
    t = np.arange(int(sr * dur)) / sr
    out = np.zeros_like(t)
    beat = 60 / bpm
    def env(n, a, d):
        e = np.exp(-np.arange(n) / sr / d)
        e[: int(a * sr)] *= np.linspace(0, 1, int(a * sr)) if int(a * sr) else 1
        return e
    # progressão I–V–vi–IV
    graus = [0, 7, 9, 5]
    for b in range(int(dur / beat) + 1):
        i0 = int(b * beat * sr)
        # kick
        n = int(0.25 * sr)
        tt = np.arange(n) / sr
        k = np.sin(2 * np.pi * (50 + 90 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12)
        seg = out[i0:i0 + n]; seg += 0.9 * k[: len(seg)]
        # clap nos tempos 2 e 4
        if b % 2 == 1:
            n2 = int(0.15 * sr)
            c = rng.standard_normal(n2) * np.exp(-np.arange(n2) / sr * 30)
            seg = out[i0:i0 + n2]; seg += 0.25 * c[: len(seg)]
        # chimbal em colcheias
        for h in (0, 0.5):
            j0 = int((b + h) * beat * sr)
            n3 = int(0.05 * sr)
            hh = rng.standard_normal(n3) * np.exp(-np.arange(n3) / sr * 80)
            hh = np.diff(hh, prepend=0)
            seg = out[j0:j0 + n3]; seg += 0.12 * hh[: len(seg)]
    # pad + baixo, 1 acorde por compasso (4 tempos)
    comp = 4 * beat
    for c in range(int(dur / comp) + 1):
        g = graus[c % 4]
        f = raiz * 2 ** (g / 12)
        i0, i1 = int(c * comp * sr), min(int((c + 1) * comp * sr), len(t))
        if i0 >= len(t):
            break
        tt = t[i0:i1] - t[i0]
        e = np.minimum(1, tt / 0.3) * np.exp(-tt * 0.4)
        menor = g == 9
        terca = 3 if menor else 4
        pad = sum(np.sin(2 * np.pi * f * 2 ** (s / 12) * tt) for s in (0, terca, 7, 12)) / 4
        out[i0:i1] += 0.16 * pad * e
        out[i0:i1] += 0.30 * np.sin(2 * np.pi * f / 2 * tt) * np.exp(-((tt % beat)) * 4)
    # whoosh nos cortes
    for c in cortes:
        n = int(0.45 * sr)
        i0 = max(0, int((c - 0.3) * sr))
        tt = np.arange(n) / sr
        nz = rng.standard_normal(n)
        # filtro passa-baixa variável (média móvel decrescente)
        sm = np.convolve(nz, np.ones(6) / 6, mode="same")
        w = sm * np.sin(np.pi * tt / tt[-1]) ** 2
        seg = out[i0:i0 + n]; seg += 0.35 * w[: len(seg)]
    out /= np.max(np.abs(out)) + 1e-9
    out *= 0.6
    fo = int(0.6 * sr)
    out[-fo:] *= np.linspace(1, 0, fo)
    pcm = (out * 32767).astype(np.int16)
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def montar(roteiro, saida):
    cenas = roteiro["cenas"]
    tmp = tempfile.mkdtemp(prefix="reel_")
    segs = []
    for i, c in enumerate(cenas):
        bg = os.path.join(tmp, f"bg{i}.jpg")
        tx = os.path.join(tmp, f"tx{i}.png")
        # quebra de padrão (aprendido 23/12): com "quebra": true no roteiro, os itens pares
        # (cenas 2, 4…) viram tela dividida com a foto da próxima cena embaixo; capa e CTA ficam cheias.
        split = c.get("foto2")
        if not split and roteiro.get("quebra") and 0 < i < len(cenas) - 1 and i % 2 == 0:
            split = cenas[i + 1]["foto"]
        if split:
            fundo_dividido(c["foto"], split, bg)
        else:
            fundo(c["foto"], bg)
        caixa_texto(c["texto"], c.get("destaque", 2), c.get("cor", "amarelo"), tx,
                    c.get("pos", 0.5 if split else 0.44), c.get("caixa", (22, 22, 22, 190)), c.get("base", "branco"))
        d = c.get("dur", 2.5)
        nf = int(round(d * FPS))
        zin = i % 2 == 0
        z = f"1+0.10*on/{nf}" if zin else f"1.10-0.10*on/{nf}"
        if split:
            z = f"1+0.04*on/{nf}"
        seg = os.path.join(tmp, f"s{i}.mp4")
        run(["ffmpeg", "-y", "-loop", "1", "-i", bg, "-loop", "1", "-i", tx,
             "-filter_complex",
             f"[0]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={nf}:s={W}x{H}:fps={FPS}[b];" +
             (f"[1]format=rgba[t];" if i == 0 else f"[1]format=rgba,fade=in:st=0.05:d=0.2:alpha=1[t];")+
             f"[b][t]overlay=0:0:shortest=1,format=yuv420p[v]",
             "-map", "[v]", "-frames:v", str(nf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", seg])
        segs.append((seg, nf / FPS))
    # dissolves
    inputs, fc, off, prev = [], [], 0.0, "0:v"
    for s, _ in segs:
        inputs += ["-i", s]
    cortes = []
    for i in range(1, len(segs)):
        off += segs[i - 1][1] - XF
        cortes.append(off + XF / 2)
        lab = f"x{i}"
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}[{lab}]")
        prev = lab
    total = sum(d for _, d in segs) - XF * (len(segs) - 1)
    au = os.path.join(tmp, "a.wav")
    mus = roteiro.get("musica")  # nome de arquivo em musicas/ (licença Pixabay); senão, batida própria
    if mus:
        base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "musicas")
        info = {m["arquivo"]: m for m in json.load(open(os.path.join(base, "musicas.json")))}
        off_m = roteiro.get("musica_offset", info.get(mus, {}).get("offset_s", 0))
        run(["ffmpeg", "-y", "-ss", str(off_m), "-i", os.path.join(base, mus), "-t", f"{total:.3f}",
             "-af", f"volume=0.8,afade=t=in:d=0.3,afade=t=out:st={max(0, total - 0.8):.3f}:d=0.8",
             "-ar", "44100", "-ac", "2", au])
    else:
        trilha(cortes, total, roteiro.get("semente", 1), au)
    n = len(segs)
    fc.append(f"color=c=0x38E05A:s={W}x12:r={FPS}:d={total:.3f}[bar]")
    fc.append(f"[{prev}][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y=0:shortest=1,format=yuv420p[v]")
    run(["ffmpeg", "-y", *inputs, "-i", au, "-filter_complex", ";".join(fc),
         "-map", "[v]", "-map", f"{n}:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
         "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2", "-movflags", "+faststart",
         "-t", f"{total:.3f}", saida])
    return total


if __name__ == "__main__":
    r = json.load(open(sys.argv[1]))
    print(f"{sys.argv[2]}: {montar(r, sys.argv[2]):.2f}s")
