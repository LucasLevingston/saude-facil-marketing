#!/usr/bin/env python3
"""Filma uma página HTML animada (com uma função global render(t), t em segundos) e gera MP4 1080x1920.

Uso:
  python3 scripts/render_reels.py templates/reels-01-checkin/reels.html saida.mp4 --cuts=0,2.8,10,14.6,18.5 [--fps=30] [--stills=1.8,7.3] [--tema=claro|escuro]

- --cuts: limites das cenas em segundos (o último é a duração). Cada cena vira um arquivo; depois são unidos sem
  re-encode. As transições devem ser desenhadas dentro de render(t), atravessando os cortes.
- --stills: só salva JPEGs desses instantes (para conferir antes do render completo), sem gerar vídeo.
- --tema: abre a página com ?tema=... (páginas que usam templates/temas.css; veja templates/reels-base).
Requer playwright (chromium) e ffmpeg.
"""
import sys, pathlib, subprocess, os
from playwright.sync_api import sync_playwright

def opt(name, default=None):
    for a in sys.argv[1:]:
        if a.startswith(f"--{name}="):
            return a.split("=", 1)[1]
    return default

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    page = pathlib.Path(args[0]).resolve()
    out = pathlib.Path(args[1] if len(args) > 1 else page.with_suffix(".mp4")).resolve()
    fps = int(opt("fps", "30"))
    stills = opt("stills")
    tema = opt("tema")
    if tema and tema not in ("claro", "escuro"):
        sys.exit("--tema deve ser claro ou escuro")
    cuts = [float(x) for x in opt("cuts", "0,15").split(",")]
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(page.as_uri() + (f"?tema={tema}" if tema else ""))
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        if stills:
            for t in stills.split(","):
                pg.evaluate(f"render({float(t)})")
                dest = out.parent / f"{out.stem}-still-{t}.jpg"
                pg.screenshot(path=str(dest), type="jpeg", quality=90)
                print(dest)
            return
        work = out.parent / f".{out.stem}-cenas"
        work.mkdir(parents=True, exist_ok=True)
        parts = []
        for k in range(len(cuts) - 1):
            a, z = cuts[k], cuts[k + 1]
            n = round((z - a) * fps)
            tmp, final = work / f"cena{k:02d}.tmp.mp4", work / f"cena{k:02d}.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps),
                                   "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                                   "-pix_fmt", "yuv420p", "-r", str(fps), str(tmp)], stdin=subprocess.PIPE)
            for i in range(n):
                pg.evaluate(f"render({a + i / fps})")
                ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            if ff.wait() != 0:
                sys.exit(f"ffmpeg falhou na cena {k}")
            os.replace(tmp, final)
            parts.append(final)
            print(f"cena {k}: {a}–{z}s ({n} quadros)")
        b.close()
    lst = work / "lista.txt"
    lst.write_text("".join(f"file '{p}'\n" for p in parts))
    joined = work / "junto.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)], check=True)
    # faixa de áudio silenciosa: a música entra no próprio Instagram
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(joined), "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(out)], check=True)
    print(out)

if __name__ == "__main__":
    main()
