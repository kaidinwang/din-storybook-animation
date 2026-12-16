# Din 繪本動畫｜合成成片
# 把每一頁的畫格照時間表接起來：交叉淡化、狀聲詞黃字跳出、整句字幕（源泉圓體）、配音當聲軌、小音效、結尾卡。
# 用法：python3 make_film.py 時間表.py 成片.mp4 [到哪一頁為止，例如 p04]
#   先做前幾頁給使用者看，確認方向再算整本。
# 需要：ffmpeg（含 libass）、skia-python、numpy、pillow
import skia, sys, os, math, glob, subprocess, importlib.util, random
import numpy as np
from PIL import Image

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

HERE = os.path.dirname(os.path.abspath(__file__))
TL = load(os.path.abspath(sys.argv[1]), 'timeline')
A = load(os.path.join(HERE, 'sfx.py'), 'sfx')
out = sys.argv[2]; until = sys.argv[3] if len(sys.argv) > 3 else None
BASE = os.path.dirname(os.path.abspath(sys.argv[1]))
def P(p): return p if os.path.isabs(p) else os.path.join(BASE, p)

W, H = 1280, 720      # 16:9 滿版
X = 0.5               # 每頁交叉淡化秒數
FPS = 12              # 黏土定格節奏，輸出時轉成 24fps
FD = P(TL.FONT_DIR).rstrip('/') + '/'
TF = {k: skia.Typeface.MakeFromFile(FD + 'GenSenRounded2TW-' + k + '.otf') for k in ('B', 'H')}
YEL = skia.ColorSetRGB(255, 214, 40); BRN = skia.ColorSetRGB(120, 60, 20); RED = skia.ColorSetRGB(214, 58, 50)

def text(c, t, x, y, size, fill, stroke, sw, font, alpha=255):
    f = skia.Font(TF[font], size); w = f.measureText(t); x0 = x - w / 2
    p = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=sw, Color=stroke, StrokeJoin=skia.Paint.kRound_Join); p.setAlpha(alpha)
    c.drawString(t, x0, y, f, p); q = skia.Paint(AntiAlias=True, Color=fill); q.setAlpha(alpha); c.drawString(t, x0, y, f, q)

def popscale(dt, life=1.6):
    """狀聲詞：彈出放大 → 停住 → 縮小消失。"""
    if dt < 0 or dt > life: return 0
    if dt < 0.18: return 1.25 * dt / 0.18
    if dt < 0.3: return 1.25 - 0.25 * (dt - 0.18) / 0.12
    if dt > life - 0.3: return max(0, 1 - (dt - life + 0.3) / 0.3)
    return 1.0

SC = TL.SCENES
ids = [s[0] for s in SC]
if until: SC = SC[:ids.index(until) + 1]
END = TL.TOTAL if (not until or SC[-1][0] == 'end') else TL.SCENES[ids.index(until) + 1][2]
plan = []; a = 0.0
for k, (sid, pre, S, off) in enumerate(SC):
    b = (SC[k + 1][2] + X / 2) if k + 1 < len(SC) else END
    F = max(6, round((b - a) * FPS)); plan.append((sid, pre, off, a, F)); a = a + F / FPS - X
T = plan[-1][3] + plan[-1][4] / FPS
work = '/tmp/_film'; os.makedirs(work, exist_ok=True)
rng = random.Random(5)
FLAKES = [(rng.random() * W, rng.random() * H, rng.uniform(2, 5), rng.uniform(30, 70), rng.random() * 6) for _ in range(90)]
TITLE = getattr(TL, 'TITLE', None); END_CARD = getattr(TL, 'END_CARD', None)
clips = []
for idx, (sid, pre, off, a, F) in enumerate(plan):
    d = f'{work}/{sid}'; os.makedirs(d, exist_ok=True)
    if sid == 'end':
        src = sorted(glob.glob(P(SC[-2][1]) + '[0-9][0-9][0-9][0-9].png'))[-1]; base = Image.open(src).convert('RGB')
    else:
        srcs = sorted(glob.glob(P(pre) + '[0-9][0-9][0-9][0-9].png'))
        if not srcs: raise SystemExit(f'缺畫面 {sid} {pre}')
        if off + F > len(srcs) + 2:
            print(f'注意：{sid} 畫格不夠（要 {off + F} 格，只有 {len(srcs)} 格），尾巴會停在最後一格；請把場景 NF 加長', flush=True)
    for n in range(F):
        t = a + n / FPS
        if sid == 'end':
            u = n / max(1, F - 1); z = 1 + 0.08 * u; bw, bh = int(W * z), int(H * z)
            im = base.resize((bw, bh), Image.LANCZOS).crop(((bw - W) // 2, (bh - H) // 2, (bw - W) // 2 + W, (bh - H) // 2 + H))
        else:
            im = Image.open(srcs[min(off + n, len(srcs) - 1)]).convert('RGB').resize((W, H), Image.LANCZOS)
        surf = skia.Surface(W, H); c = surf.getCanvas()
        c.drawImage(skia.Image.frombytes(im.convert('RGBA').tobytes(), (W, H), skia.kRGBA_8888_ColorType), 0, 0)
        for word, x, y, size, t0, life in TL.POPS:
            s = popscale(t - t0, life)
            if s > 0:
                c.save(); c.translate(x, y - size * 0.35); c.scale(s, s); c.rotate(6 * math.sin((t - t0) * 9))
                text(c, word, 0, size * 0.35, size, YEL, BRN, 14, 'H'); c.restore()
        if idx == 0 and TITLE:
            s2 = popscale(t - TITLE[1], 99)
            if s2 > 0:
                c.save(); c.translate(W / 2, 128); c.scale(s2, s2); c.rotate(2.5 * math.sin(t * 2.2))
                text(c, TITLE[0], 0, 40, 112, RED, skia.ColorWHITE, 22, 'H'); c.restore()
        if sid == 'end' and END_CARD:
            dt = n / FPS
            p = skia.Paint(AntiAlias=True, Color=skia.ColorWHITE)
            for fx, fy, r, sp, ph in FLAKES:
                c.drawCircle((fx + 18 * math.sin(dt * 1.2 + ph)) % W, (fy + sp * dt) % H, r, p)
            s2 = popscale(dt - 0.4, 99)
            if s2 > 0:
                c.save(); c.translate(W / 2, 250); c.scale(s2, s2); c.rotate(2.5 * math.sin(t * 2.2))
                text(c, END_CARD[0], 0, 40, 124, RED, skia.ColorWHITE, 24, 'H'); c.restore()
            al = int(255 * min(1, max(0, (dt - 1.6) / 0.6)))
            if al: text(c, END_CARD[1], W / 2, H - 60, 38, skia.ColorWHITE, skia.ColorBLACK, 8, 'B', al)
        surf.makeImageSnapshot().save(f'{d}/o{n:04d}.png', skia.kPNG)
    p = f'{work}/{sid}.mp4'; clips.append((p, a))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{d}/o%04d.png',
                    '-vf', 'fps=24,format=yuv420p', '-c:v', 'libx264', '-crf', '16', p], check=True)
    print('clip', sid, round(a, 2), F, flush=True)

# 字幕：ASS，源泉圓體 B 60 號、白字黑邊、置中下方、整句淡入
def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f'{h}:{m:02d}:{s:05.2f}'
ass = f'{work}/subs.ass'
with open(ass, 'w', encoding='utf-8') as f:
    f.write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1280\nPlayResY: 720\nWrapStyle: 2\n\n[V4+ Styles]\n'
            'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'
            'Style: S,GenSenRounded2 TW B,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,1,0,1,5,1,2,40,40,30,1\n\n'
            '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    for t0, t1, line in TL.SUBS:
        if t0 < T: f.write(f'Dialogue: 0,{ts(t0)},{ts(min(t1, T))},S,,0,0,0,,{{\\fad(120,120)}}{line}\n')

# 聲音：配音原封不動（含背景音樂也照用），小音效輕輕疊上，不蓋過人聲
SR = A.SR
r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', P(TL.AUDIO), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
vo = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)
n = int(T * SR); vo = np.pad(vo, ((0, max(0, n - len(vo))), (0, 0)))[:n]
nrng = np.random.default_rng(3)
def step(): return A.pluck(A.nf(nrng.choice(['G5', 'A5', 'C6', 'D6'])), 0.12, 0.05)
FX = {'sparkle': (lambda: A.sparkle(), 0.10), 'hop': (lambda: A.pop(), 0.14), 'twinkle': (lambda: A.bell(A.nf('E7'), 1.0, 0.35), 0.06),
      'page': (lambda: A.swoosh(0.75), 0.22), 'step': (step, 0.05), 'confetti': (lambda: A.sparkle(('C6', 'E6', 'G6', 'C7', 'E7', 'G7')), 0.11),
      'toot': (lambda: A.toot(), 0.10), 'chirp': (lambda: A.chirp(), 0.10)}
fx = np.zeros((n + SR * 3, 2))
for k, tt in TL.SFX:
    if tt < T: f_, g = FX[k]; A.add(fx, f_(), tt, g, 0)
mix = vo + fx[:n]
pk = np.max(np.abs(mix)); mix *= (0.98 / pk if pk > 0.98 else 1)
fo = int(1.2 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
wav = f'{work}/audio.wav'; A.write(wav, mix)

args = ['ffmpeg', '-y', '-loglevel', 'error']
for p, _ in clips: args += ['-i', p]
args += ['-i', wav]
if len(clips) == 1:
    fc = '[0:v]null[x0]'; lastv = 'x0'
else:
    parts = []; prev = '0:v'
    for j in range(1, len(clips)):
        parts.append(f'[{prev}][{j}:v]xfade=transition=fade:duration={X}:offset={clips[j][1]:.4f}[x{j}]'); prev = f'x{j}'
    fc = ';'.join(parts); lastv = prev
fc += f";[{lastv}]subtitles={ass}:fontsdir={FD},fade=t=in:st=0:d=0.5,fade=t=out:st={T - 1.2:.2f}:d=1.2,format=yuv420p[v]"
args += ['-filter_complex', fc, '-map', '[v]', '-map', f'{len(clips)}:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
         '-c:a', 'aac', '-b:a', '192k', '-t', f'{T:.3f}', out]
subprocess.run(args, check=True); print('OK', out, round(T, 2))
