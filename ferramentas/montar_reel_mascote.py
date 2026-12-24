#!/usr/bin/env python3
"""Reel 1080x1920 com o mascote (formato 23/12, v2):
topo 760px = mascote (loop ida-e-volta, logo na camisa) sobre fundo desfocado;
faixa vermelha 210px com texto (destaque em verde); baixo 950px = vídeo real (Pixabay) da cena.
roteiro = {"musica": "...mp3", "cenas": [{"video" ou "foto": "banco-de-videos/x.mp4", "ini": 1.0, "texto": "...", "destaque": 2, "dur": 2.5}]}
Uso: python3 montar_reel_mascote.py roteiro.json saida.mp4"""
import json, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from montar_reel_avatar import faixa as _faixa
import montar_reel_avatar as mra
W, H, FPS = 1080, 1920, 30
TOP, BAND = 760, 210
BOT = H - TOP - BAND
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
AV = os.path.join(RAIZ, "avatar", "mascote-2-loop.mp4")

def run(c):
    p = subprocess.run(c, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if p.returncode: sys.exit(p.stderr.decode()[-1500:])

def dur_audio(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

def montar(r, saida):
    mra.BAND = BAND
    tmp = tempfile.mkdtemp(prefix="rmc_"); segs = []; total = 0
    narr = os.path.join(RAIZ, r["narracao"]) if r.get("narracao") else None
    k_dur = dur_audio(narr) / sum(c.get("dur", 2.5) for c in r["cenas"]) if narr else 1.0
    for i, c in enumerate(r["cenas"]):
        d = c.get("dur", 2.5) * k_dur; fx = os.path.join(tmp, f"f{i}.png"); _faixa(c["texto"], c.get("destaque", 2), fx)
        s = os.path.join(tmp, f"s{i}.mp4")
        k = 0.10 if c.get("foto") else 0.05
        z = f"1.0+{k}*t/{d}" if i % 2 == 0 else f"{1+k}-{k}*t/{d}"
        src = (["-loop", "1", "-framerate", str(FPS), "-i", os.path.join(RAIZ, c["foto"])] if c.get("foto")
               else ["-ss", str(c.get("ini", 0)), "-i", os.path.join(RAIZ, c["video"])])
        run(["ffmpeg", "-y", *src, "-loop", "1", "-i", fx, "-filter_complex",
             f"[0]fps={FPS},scale={W}:{BOT}:force_original_aspect_ratio=increase,crop={W}:{BOT},"
             f"scale=w='trunc({W}*({z})/2)*2':h='trunc({BOT}*({z})/2)*2':eval=frame,crop={W}:{BOT},setsar=1,"
             f"eq=saturation=1.12:contrast=1.04[b];color=c=black:s={W}x{H-TOP}:r={FPS}:d={d}[cv];[cv][b]overlay=0:{BAND}[cb];"
             f"[cb][1]overlay=0:0,format=yuv420p[v]",
             "-map", "[v]", "-t", str(d), "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", s + ".tmp.mp4"])
        os.rename(s + ".tmp.mp4", s); segs.append(s); total += d
    lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
    baixo = os.path.join(tmp, "baixo.mp4"); run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", baixo])
    if narr:
        total = dur_audio(narr)
        print("narração", round(total, 2), "s")
    info = {m["arquivo"]: m for m in json.load(open(os.path.join(RAIZ, "musicas", "musicas.json")))}
    mus = r.get("musica", "prettyjohn1-motivational-526517.mp3"); off = info.get(mus, {}).get("offset_s", 0)
    aw = int(round(720 * TOP / 690 / 2)) * 2
    extra = ["-i", narr] if narr else []
    fa = (f"[2:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume=0.12[m];[3:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume=1.3[n];[m][n]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={total-0.8:.3f}:d=0.8[a]" if narr
          else f"[2:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,volume=0.8,afade=t=in:d=0.3,afade=t=out:st={total-0.8:.3f}:d=0.8[a]")
    run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", AV, "-i", baixo, "-ss", str(off), "-i", os.path.join(RAIZ, "musicas", mus), *extra,
         "-filter_complex",
         f"[0:v]setsar=1,split[a][b];[b]crop=8:ih:0:0,scale={W}:{TOP},boxblur=20:1[bg];"
         f"[a]scale={aw}:{TOP}[fg1];"
         f"[bg][fg1]overlay=(W-w)/2:0[top];[1:v]setsar=1[bt];[top][bt]vstack=inputs=2[st];"
         f"color=c=0x38E05A:s={W}x10:r={FPS}:d={total:.3f}[bar];[st][bar]overlay=x='-{W}+{W}*t/{total:.3f}':y={TOP-10}:shortest=1,setsar=1,format=yuv420p[v];"
         + fa + ",",
         "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}", "-c:v", "libx264", "-profile:v", "main", "-level", "4.0", "-g", "30", "-bf", "0", "-preset", "veryfast", "-crf", "21",
         "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", saida + ".tmp.mp4"])
    os.rename(saida + ".tmp.mp4", saida)
    return total

if __name__ == "__main__":
    print(f"{sys.argv[2]}: {montar(json.load(open(sys.argv[1])), sys.argv[2]):.2f}s")
