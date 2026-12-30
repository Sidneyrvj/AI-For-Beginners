"""Motor dinâmico (6 Estrelas): fundo SEMPRE em movimento (pan lento), cartões animados sobre o vídeo, camadas com fade/slide.
Somente clipes do acervo do curso. Fonte Anton."""
import sys, os, subprocess, re, glob, unicodedata, difflib, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from concurrent.futures import ThreadPoolExecutor
from lib_av import SR, lp, load_wav_mono, voice_env, duck, place, write_wav_stereo, t_axis, whoosh, tick

W, H, FPS = 1920, 1080, 30
LIB = "/tmp/6e3/rad"
SRCS = {os.path.basename(p)[:-4]: p for p in glob.glob(f"{LIB}/*.mp4")}
fr = lambda t: int(round(t * FPS))
FONT = "/home/user/AI-For-Beginners/6-estrelas/_fonts/Anton-Regular.ttf"
_fc = {}
def F(sz):
    if sz not in _fc: _fc[sz] = ImageFont.truetype(FONT, sz)
    return _fc[sz]
WHITE = (255, 255, 255); GREY = (184, 188, 198); GOLD = (255, 197, 61); RED = (230, 90, 80); CON = (60, 190, 120); HIP = (120, 170, 255)
LABEL = {"CONFIRMADO": CON, "REPORTADO": GOLD, "RUMOR": RED, "ESPECULAÇÃO": RED, "ANÁLISE": HIP, "OPINIÃO": HIP, "NÃO VERIFICADO": RED, "HIPOTÉTICO": HIP}

# ---------- tempo
def norm(s): return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode()).strip()
TR = []
def load_tr(path):
    for l in open(path):
        m = re.match(r"\[\s*([\d.]+)-\s*([\d.]+)\]\s*(.*)", l.strip())
        if m: TR.append((float(m.group(1)), float(m.group(2)), m.group(3)))
def at(ph, occ=0):
    p = norm(ph); k = 0
    for a, b, tx in TR:
        n = norm(tx); i = -1
        while True:
            i = n.find(p, i + 1)
            if i < 0: break
            if k == occ: return a + (b - a) * i / max(1, len(n))
            k += 1
    pw = p.split(); best = (0, None)
    for a, b, tx in TR:
        ws = norm(tx).split()
        for i in range(max(1, len(ws) - len(pw) + 1)):
            r = difflib.SequenceMatcher(None, " ".join(ws[i:i + len(pw)]), p).ratio()
            if r > best[0]: best = (r, a + (b - a) * i / max(1, len(ws)))
    if best[0] >= 0.72: return best[1]
    raise KeyError(ph)

# ---------- animação
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def _dur(p): return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)
_DUR = {}
def dur_of(nm):
    if nm not in _DUR: _DUR[nm] = _dur(SRCS[nm])
    return _DUR[nm]

class Draw:
    """Ajudantes de desenho para um quadro RGBA; t = tempo local; a(delay) = progresso suave da entrada."""
    def __init__(self, t): self.im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im); self.t = t
    def e(self, delay, dur=0.5): return ease((self.t - delay) / dur)
    def col(self, c, al): return (c[0], c[1], c[2], int(255 * max(0, min(1, al))))
    def head(self, txt, y=120, delay=0.1):
        al = self.e(delay); self.d.text((W / 2, y + (1 - al) * -24), txt, font=F(84), fill=self.col(WHITE, al), anchor="mm")
        w = 180 * al; self.d.rectangle([W / 2 - w, y + 62, W / 2 + w, y + 68], fill=self.col(GOLD, al))
    def line(self, txt, y, delay, c=WHITE, sz=62, x=W / 2, anchor="mm", slide=40):
        al = self.e(delay); sz = int(sz * 1.12) if sz <= 70 else sz; f = F(sz)
        while self.d.textlength(txt, font=f) > 1700 and sz > 28: sz -= 2; f = F(sz)
        self.d.text((x - (1 - al) * slide if anchor == "lm" else x, y + (0 if anchor == "lm" else (1 - al) * 26)), txt, font=f, fill=self.col(c, al), anchor=anchor)
    def panel(self, x0, y0, x1, y1, delay, c=(80, 84, 94), slide=60, fill=(10, 11, 16, 175)):
        al = self.e(delay); off = (1 - al) * slide
        self.d.rectangle([x0 + off, y0, x1 + off, y1], fill=(fill[0], fill[1], fill[2], int(fill[3] * al)), outline=self.col(c, al), width=3)
        return off
    def chip(self, txt, cx, y, delay, c=GOLD, sz=40):
        al = self.e(delay, 0.35); f = F(sz); w = self.d.textlength(txt, font=f) + 52; sc = 0.92 + 0.08 * al
        self.d.rectangle([cx - w / 2 * sc, y - 36 * sc, cx + w / 2 * sc, y + 36 * sc], fill=(14, 15, 22, int(235 * al)), outline=self.col(c, al), width=3)
        self.d.text((cx, y + 2), txt, font=f, fill=self.col(c, al), anchor="mm")
    def label(self, name, cx, y, delay, extra=""):
        self.chip(name + (" · " + extra if extra else ""), cx, y, delay, LABEL.get(name, GOLD), 38)
    def stack(self, items, y0=300, dy=120, sz=54, x0=200, w=1520, c=GOLD):
        for i, (tx, dl) in enumerate(items):
            al = self.e(dl); y = y0 + i * dy; off = self.panel(x0, y - 48, x0 + w, y + 48, dl, slide=90)
            self.d.rectangle([x0 + off, y - 48, x0 + 12 + off, y + 48], fill=self.col(c, al))
            sz2 = int(sz * 1.1); f = F(sz2); s = sz2
            while self.d.textlength(tx, font=f) > w - 90 and s > 28: s -= 2; f = F(s)
            self.d.text((x0 + 50 + off, y), tx, font=f, fill=self.col(WHITE, al), anchor="lm")
    def counter(self, val, delay, dur, y, sz, c=GOLD, fmt="{:.0f}", x=W / 2):
        al = self.e(delay, 0.3); v = val * ease((self.t - delay) / dur)
        self.d.text((x, y), fmt.format(v), font=F(sz), fill=self.col(c, al), anchor="mm")
    def bar(self, x0, y, wmax, frac, delay, dur, c=GOLD, h=70):
        p = ease((self.t - delay) / dur); self.d.rectangle([x0, y - h / 2, x0 + wmax * frac * p, y + h / 2], fill=self.col(c, min(1, p * 3)))
    def stamp(self, txt, cx, cy, delay, c=RED, sz=84):
        al = self.e(delay, 0.2); sc = 1.5 - 0.5 * al; f = F(int(sz * sc)); w = self.d.textlength(txt, font=f) + 70
        self.d.rectangle([cx - w / 2, cy - sz * sc * 0.75, cx + w / 2, cy + sz * sc * 0.75], outline=self.col(c, al), width=6)
        self.d.text((cx, cy + 4), txt, font=f, fill=self.col(c, al), anchor="mm")
    def arrow(self, x0, x1, y, delay, dur, c=GOLD, w=10):
        p = ease((self.t - delay) / dur)
        if p <= 0: return
        xe = x0 + (x1 - x0) * p; self.d.line([x0, y, xe, y], fill=self.col(c, 1), width=w)
        if p > 0.98: self.d.polygon([(x1, y), (x1 - 34, y - 22), (x1 - 34, y + 22)], fill=self.col(c, 1))

# ---------- segmentos
SEG = []   # (t0, t1, kind, opts)
LAY = []   # camadas globais: dict(type, txt, a, b, slot)
_pi = [0]
POOL = []
def C(t0, t1, src, ss=None, **o): SEG.append((t0, t1, "clip", dict(src=src, ss=ss, **o)))
def X(t0, t1, kind, bg=None, **o): SEG.append((t0, t1, kind, dict(bg=bg, **o)))
def FILL(t0, t1, maxd=4.5):
    n = max(1, int(round((t1 - t0) / maxd)))
    for k in range(n):
        a = t0 + (t1 - t0) * k / n; b = t0 + (t1 - t0) * (k + 1) / n
        C(a, b, None)
def lower(txt, a, dur=3.6): LAY.append(dict(type="lower", txt=txt, a=a, b=a + dur))
def chapter(num, txt, a, dur=3.0): LAY.append(dict(type="chapter", txt=txt, num=num, a=a, b=a + dur))
def punch(txt, a, b, c=GOLD, y=880): LAY.append(dict(type="punch", txt=txt, a=a, b=b, c=c, y=y))
def tag(txt, a, b, slot, c=GOLD): LAY.append(dict(type="tag", txt=txt, a=a, b=b, slot=slot, c=c))

def draw_layers(D, tt):
    for L in LAY:
        if not (L["a"] <= tt <= L["b"]): continue
        s = tt - L["a"]; r = L["b"] - tt; al = min(ease(s / 0.35), ease(r / 0.35)); d = D.d
        if L["type"] == "lower":
            f = F(32); w = d.textlength(L["txt"], font=f); off = (1 - ease(s / 0.4)) * -60
            d.rectangle([70 + off, 1000, 70 + w + 36 + off, 1048], fill=(0, 0, 0, int(190 * al))); d.text((88 + off, 1024), L["txt"], font=f, fill=(184, 188, 198, int(255 * al)), anchor="lm")
        elif L["type"] == "chapter":
            f = F(52); t1 = f"{L['num']}  ·  {L['txt']}"; w = d.textlength(t1, font=f); off = (1 - ease(s / 0.45)) * -140
            d.rectangle([70 + off, 900, 80 + off, 980], fill=(255, 197, 61, int(255 * al))); d.rectangle([80 + off, 900, 80 + w + 50 + off, 980], fill=(0, 0, 0, int(200 * al)))
            d.text((105 + off, 941), t1, font=f, fill=(255, 255, 255, int(255 * al)), anchor="lm")
        elif L["type"] == "punch":
            f = F(110); w = d.textlength(L["txt"], font=f); sc = 1.0 + 0.10 * (1 - ease(s / 0.3)); ff = F(int(110 * sc)); w = d.textlength(L["txt"], font=ff)
            d.rectangle([W / 2 - w / 2 - 40, L["y"] - 78, W / 2 + w / 2 + 40, L["y"] + 78], fill=(0, 0, 0, int(190 * al)))
            d.rectangle([W / 2 - w / 2 - 40, L["y"] + 70, W / 2 + w / 2 + 40, L["y"] + 78], fill=D.col(L["c"], al))
            d.text((W / 2, L["y"] - 4), L["txt"], font=ff, fill=D.col(WHITE, al), anchor="mm")
        elif L["type"] == "tag":
            f = F(70); w = d.textlength(L["txt"], font=f); y = 250 + L["slot"] * 120; off = (1 - ease(s / 0.35)) * -300
            d.rectangle([90 + off, y - 50, 90 + w + 70 + off, y + 50], fill=(0, 0, 0, int(200 * al))); d.rectangle([90 + off, y - 50, 102 + off, y + 50], fill=D.col(L["c"], al))
            d.text((125 + off, y + 2), L["txt"], font=f, fill=D.col(WHITE, al), anchor="lm")
