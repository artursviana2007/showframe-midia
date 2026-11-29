"""Trilha própria dos Reels do Showframe: batida lo-fi gerada por código (sem direitos de terceiros).

gerar(caminho_wav, duracao, cortes, seed) -> escreve WAV estéreo 48 kHz.
`cortes`: segundos onde entra cada cena; ganha um 'tique' suave.
"""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000

def _midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)

PROGS = [
    [(57, [57, 60, 64, 67]), (53, [53, 57, 60, 64]), (48, [55, 60, 64, 67]), (55, [55, 59, 62, 67])],  # Am7 F C G
    [(50, [57, 62, 65, 69]), (55, [55, 59, 62, 65]), (48, [55, 60, 64, 67]), (57, [57, 60, 64, 67])],  # Dm G C Am
    [(53, [57, 60, 64, 65]), (55, [55, 59, 62, 67]), (52, [55, 59, 64, 67]), (57, [57, 60, 64, 69])],  # Fmaj7 G Em Am
]

def _lp(x, f):
    return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)

def _hp(x, f):
    return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)

def gerar(path, dur, cortes=(), seed=1):
    rng = np.random.default_rng(seed)
    bpm = [92, 96, 100][seed % 3]
    prog = PROGS[seed % len(PROGS)]
    beat = 60 / bpm
    bar = 4 * beat
    n = int((dur + 0.5) * SR)
    t = np.arange(n) / SR
    L = np.zeros(n); R = np.zeros(n)

    def add(sig, start, gain=1.0, pan=0.0):
        i = int(start * SR)
        if i >= n:
            return
        sig = sig[: n - i] * gain
        L[i:i + len(sig)] += sig * (1 - max(pan, 0))
        R[i:i + len(sig)] += sig * (1 + min(pan, 0))

    nbars = int(np.ceil(dur / bar)) + 1
    for b in range(nbars):
        root, chord = prog[b % len(prog)]
        t0 = b * bar
        # pad
        tt = np.arange(int(bar * SR)) / SR
        env = np.minimum(1, tt / 0.6) * np.minimum(1, (bar - tt) / 0.4).clip(0, 1)
        pad = sum(np.sin(2 * np.pi * _midi(m) * tt + rng.uniform(0, 6)) + 0.35 * np.sin(2 * np.pi * _midi(m) * 1.003 * tt) for m in chord)
        add(_lp(pad * env, 1400) * 0.05, t0, pan=0.0)
        # baixo
        for k in (0, 2.5):
            tb = np.arange(int(beat * 1.4 * SR)) / SR
            bs = np.sin(2 * np.pi * _midi(root - 12) * tb) * np.exp(-tb * 2.2)
            add(bs * 0.22, t0 + k * beat)
        # teclado em colcheias
        for k in range(8):
            if rng.random() < 0.25:
                continue
            m = chord[(k * 2 + b) % len(chord)] + 12
            tk = np.arange(int(0.6 * SR)) / SR
            kk = (np.sin(2 * np.pi * _midi(m) * tk) + 0.3 * np.sin(4 * np.pi * _midi(m) * tk)) * np.exp(-tk * 7)
            add(_lp(kk, 3000) * 0.045, t0 + k * beat / 2, pan=0.35 if k % 2 else -0.35)
        # bateria
        for k in range(4):
            tb = t0 + k * beat
            if k in (0, 2):
                tk = np.arange(int(0.35 * SR)) / SR
                f = 45 + 75 * np.exp(-tk * 30)
                kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tk * 9)
                add(kick * 0.5, tb)
            else:
                tk = np.arange(int(0.22 * SR)) / SR
                sn = _lp(_hp(rng.standard_normal(len(tk)), 900), 5000) * np.exp(-tk * 18)
                add(sn * 0.09, tb)
            for h in (0, 0.5):
                th = np.arange(int(0.05 * SR)) / SR
                hat = _hp(rng.standard_normal(len(th)), 7000) * np.exp(-th * 80)
                add(hat * 0.035, tb + h * beat, pan=0.2)
    # tiques de corte de cena
    for c in cortes:
        if c <= 0.05:
            continue
        tk = np.arange(int(0.12 * SR)) / SR
        tick = np.sin(2 * np.pi * 1320 * tk) * np.exp(-tk * 45)
        add(tick * 0.08, c - 0.02)
    mix = np.stack([L, R], 1)[: int(dur * SR)]
    mix = np.tanh(mix * 1.4) / 1.4
    fi, fo = int(0.25 * SR), int(1.3 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)[:, None]
    mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
    rms = np.sqrt(np.mean(mix ** 2)) + 1e-9
    mix *= 10 ** (-17 / 20) / rms
    peak = np.abs(mix).max()
    if peak > 0.89:
        mix *= 0.89 / peak
    wavfile.write(path, SR, (mix * 32767).astype(np.int16))
