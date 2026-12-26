#!/usr/bin/env python3
"""Mixa narração + efeitos sonoros + fundo num WAV estéreo 44,1 kHz, normalizado para ~-14 LUFS (Instagram).

Uso: python3 scripts/mix_audio.py mix.json saida.wav

mix.json:
{
  "duration": 22.8,
  "voice": [{"file": "voz/01.ogg", "at": 0.45}, ...],        # cada frase no seu instante
  "sfx":   [{"file": "sfx/whoosh.wav", "at": 3.8, "gain_db": -6}, ...],
  "pad":   {"file": "sfx/pad.wav", "gain_db": -20, "duck_db": -6},  # o fundo abaixa enquanto a voz fala
  "voice_gain_db": 0
}
Os efeitos devem ficar abaixo da voz (gain_db de -6 a -14). Requer ffmpeg e numpy.
"""
import sys, json, subprocess, pathlib
import numpy as np
SR = 44100
def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
def db(x): return 10 ** (x / 20)
def place(buf, x, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf): return
    n = min(len(x), len(buf) - i); buf[i:i+n] += x[:n] * g
def main():
    cfg = json.load(open(sys.argv[1])); base = pathlib.Path(sys.argv[1]).parent
    n = int(cfg["duration"] * SR); voice = np.zeros((n, 2), np.float32); fx = np.zeros_like(voice); pad = np.zeros_like(voice)
    for v in cfg["voice"]:
        place(voice, load(base / v["file"]), v["at"], db(cfg.get("voice_gain_db", 0)))
    for s in cfg.get("sfx", []):
        place(fx, load(base / s["file"]), s["at"], db(s.get("gain_db", -8)))
    if "pad" in cfg:
        p = load(base / cfg["pad"]["file"])
        reps = int(np.ceil(n / len(p))); p = np.tile(p, (reps, 1))[:n]
        # envelope da voz suavizado → ducking do fundo
        env = np.abs(voice).max(1); k = int(.25 * SR)
        env = np.convolve(env, np.ones(k) / k, "same"); env = np.clip(env / (env.max() + 1e-9) * 4, 0, 1)
        duck = db(cfg["pad"].get("gain_db", -20)) * (1 - env * (1 - db(cfg["pad"].get("duck_db", -6))))
        fade = np.minimum(1, np.minimum(np.arange(n) / (1.0 * SR), (n - np.arange(n)) / (1.5 * SR)))
        pad = p * (duck * fade)[:, None]
    mix = voice + fx + pad
    tmp = pathlib.Path(sys.argv[2]).with_suffix(".raw.wav")
    pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
    import wave
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR), sys.argv[2]], check=True)
    tmp.unlink()
    print(sys.argv[2])
if __name__ == "__main__":
    main()
