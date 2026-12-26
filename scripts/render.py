#!/usr/bin/env python3
"""Renderiza os slides HTML de um post em PNG.

Uso:
  python3 scripts/render.py templates/post-01-apresentacao [pasta_saida] [--size 1080x1350] [--scale 1]

Renderiza cada slide-*.html da pasta, em ordem, para <saida>/slide-XX.png.
Espera as fontes carregarem (document.fonts.ready) antes de cada captura.
Requer: pip install playwright && playwright install chromium
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opts = dict(a.lstrip("-").split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
    src = pathlib.Path(args[0]).resolve()
    out = pathlib.Path(args[1]).resolve() if len(args) > 1 else src / "out"
    out.mkdir(parents=True, exist_ok=True)
    w, h = map(int, opts.get("size", "1080x1350").split("x"))
    scale = float(opts.get("scale", "1"))
    slides = sorted(src.glob("slide-*.html"))
    if not slides:
        sys.exit(f"Nenhum slide-*.html em {src}")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        for f in slides:
            pg.goto(f.as_uri())
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(150)
            dest = out / (f.stem + ".png")
            pg.screenshot(path=str(dest), clip={"x": 0, "y": 0, "width": w, "height": h})
            print(dest)
        b.close()

if __name__ == "__main__":
    main()
