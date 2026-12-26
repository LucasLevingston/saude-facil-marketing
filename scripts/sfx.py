#!/usr/bin/env python3
"""Gera os efeitos sonoros suaves da marca (WAV 44,1 kHz) em uma pasta.

Uso: python3 scripts/sfx.py <pasta_saida>
Sons: whoosh (transição), pop (elemento entra), tick (texto entra), chime (check/confirmação),
blip (notificação no painel), type (digitação), pad (fundo ambiente, 30 s em loop suave).
Sons do agente de motion: shimmer (cristal suave para o check), swoosh (ar macio para crossfade de cena),
riser (subida curta antes do CTA), scan (varredura discreta do leitor de QR), glint (brilho do lightSweep).
Todos com ataque e release em rampa (sem cliques) e pico ≤ 0,4.
"""
import sys, wave, pathlib
import numpy as np
SR = 44100
def save(p, x):
    x = np.clip(x, -1, 1); x = (x * 32767).astype(np.int16)
    st = np.stack([x, x], 1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
def t(d): return np.arange(int(SR * d)) / SR
def env(n, a, r):
    e = np.ones(n); A = int(a * SR); R = int(r * SR)
    if A: e[:A] = np.linspace(0, 1, A) ** 2
    if R: e[-R:] *= np.linspace(1, 0, R) ** 2
    return e
def lp(x, k):  # passa-baixa simples (média móvel exponencial)
    y = np.zeros_like(x); a = k; acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y
rng = np.random.default_rng(3)
def whoosh(d=0.7):
    n = int(SR * d); x = rng.standard_normal(n)
    # varredura: filtro que abre e fecha
    k = 0.02 + 0.25 * np.sin(np.linspace(0, np.pi, n)) ** 2
    y = np.zeros(n); acc = 0.0
    for i in range(n): acc += k[i] * (x[i] - acc); y[i] = acc
    y -= lp(y, 0.01)
    return 0.35 * y / np.abs(y).max() * np.sin(np.linspace(0, np.pi, n)) ** 1.5
def bell(f, d, amp=1.0):
    tt = t(d); e = np.exp(-tt * 5)
    return amp * e * (np.sin(2*np.pi*f*tt) + .35*np.sin(2*np.pi*f*2.01*tt)*np.exp(-tt*9) + .12*np.sin(2*np.pi*f*3.02*tt)*np.exp(-tt*14))
def pop():
    tt = t(.12); f = 520 + 380*np.exp(-tt*40)
    return .45*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*38)*env(len(tt), .002, .02)
def tick():
    tt = t(.05); return .22*np.sin(2*np.pi*1800*tt)*np.exp(-tt*120)*env(len(tt), .0025, .01)  # rampa de 2,5 ms: sem clique
def chime():
    a = bell(1318.5, 1.6, .5); b = np.zeros_like(a); off = int(.09*SR)
    b[off:] = bell(1975.5, 1.6, .38)[:len(a)-off]
    c = np.zeros_like(a); off2 = int(.18*SR); c[off2:] = bell(2637, 1.6, .18)[:len(a)-off2]
    x = a + b + c; return .42 * x / np.abs(x).max() * env(len(x), .003, .3)
def blip():
    x = bell(880, .68, .5) * env(int(SR*.68), 0, .5); o = int(.16*SR)  # notas sobrepostas, sem corte seco
    x[o:] += bell(1318.5, .68, .5)[:len(x)-o]
    return .3 * x / np.abs(x).max() * env(len(x), .004, .08)
def typing():
    out = np.zeros(int(SR*.9))
    for i, s in enumerate([0, .16, .33, .52]):
        k = tick()*1.3; o = int(s*SR); out[o:o+len(k)] += k
    return out
def pad(d=30.0):
    tt = t(d); x = np.zeros_like(tt)
    for f, a in [(130.81, .5), (196.0, .35), (246.94, .28), (329.63, .2), (493.88, .08)]:
        lfo = 1 + .004*np.sin(2*np.pi*.11*tt + f)
        x += a*np.sin(2*np.pi*f*lfo*tt) * (.75 + .25*np.sin(2*np.pi*(.07 + f/5000)*tt))
    x = lp(x, .08)
    return .16 * x / np.abs(x).max() * env(len(x), 2.0, 2.5)
def soft_noise(d, k0, k1, seed):
    """ruído filtrado com corte que varia de k0 a k1 (passa-baixa de 1 polo), sem cliques."""
    r = np.random.default_rng(seed); n = int(SR*d); x = r.standard_normal(n)
    k = np.linspace(k0, k1, n); y = np.zeros(n); acc = 0.0
    for i in range(n): acc += k[i]*(x[i]-acc); y[i] = acc
    return y / (np.abs(y).max() + 1e-9)
def shimmer():
    """cristal: parciais altas e inarmônicas, em arpejo rápido, decaimento longo e macio."""
    d = 1.8; out = np.zeros(int(SR*d))
    for j, (f, a) in enumerate([(1568.0, .5), (2093.0, .42), (2637.0, .34), (3136.0, .26), (4186.0, .16)]):
        o = int(j*.045*SR); tt = t(d)[:len(out)-o]
        tone = np.sin(2*np.pi*f*tt) + .25*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*7)
        out[o:] += a*tone*np.exp(-tt*3.2)
    air = soft_noise(d, .25, .05, 11) * np.exp(-t(d)*6) * .05
    x = out + air; x -= lp(x, .004)
    return .34 * x / np.abs(x).max() * env(len(x), .004, .5)
def swoosh(d=0.55):
    """ar macio: ruído escuro com corte que sobe e desce, curva em seno (sem ataque seco)."""
    n = int(SR*d); r = np.random.default_rng(21); x = r.standard_normal(n)
    k = 0.01 + 0.09*np.sin(np.linspace(0, np.pi, n))**2
    y = np.zeros(n); acc = 0.0
    for i in range(n): acc += k[i]*(x[i]-acc); y[i] = acc
    y -= lp(y, .006)
    return .3 * y / np.abs(y).max() * np.sin(np.linspace(0, np.pi, n))**2
def riser(d=0.75):
    """subida curta: tom suave que sobe uma quinta + ar que abre, termina em fade (não em pancada)."""
    tt = t(d); f = 392*(1 + .5*(tt/d)**1.6)
    tone = np.sin(2*np.pi*np.cumsum(f)/SR) + .3*np.sin(2*np.pi*2*np.cumsum(f)/SR)
    air = soft_noise(d, .02, .3, 31)
    shape = (tt/d)**2 * (1 - np.clip((tt-d*.82)/(d*.18), 0, 1))**2
    x = (.6*tone + .5*air) * shape; x -= lp(x, .004)
    return .3 * x / np.abs(x).max() * env(len(x), .01, .05)
def scan(d=1.3):
    """varredura discreta: senoide que desliza devagar com leve trêmulo, bem baixa."""
    tt = t(d); f = 660 + 220*np.sin(np.pi*tt/d)
    x = np.sin(2*np.pi*np.cumsum(f)/SR) * (.8 + .2*np.sin(2*np.pi*7*tt))
    x += .25*soft_noise(d, .08, .08, 41)
    return .16 * x / np.abs(x).max() * env(len(x), .15, .35)
def glint():
    """brilho mínimo: dois sininhos agudos em sequência, muito curtos."""
    x = np.zeros(int(SR*.6)); a = bell(3520, .6, .5); x += a
    b = bell(5274, .6, .3); o = int(.06*SR); x[o:] += b[:len(x)-o]
    return .25 * x / np.abs(x).max() * env(len(x), .002, .2)
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for name, fn in [("whoosh", whoosh), ("pop", pop), ("tick", tick), ("chime", chime), ("blip", blip), ("type", typing), ("pad", pad),
                     ("shimmer", shimmer), ("swoosh", swoosh), ("riser", riser), ("scan", scan), ("glint", glint)]:
        save(out/f"{name}.wav", fn()); print(out/f"{name}.wav")
