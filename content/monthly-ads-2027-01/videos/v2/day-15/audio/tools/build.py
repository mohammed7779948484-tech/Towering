# Rebuilds every audio deliverable of this day from raw/ and tools/config.json.
# Run from the audio folder:  python3 -I tools/build.py
# Same engine as days 03, 06 and 09 (only config.json differs), plus one optional music key
# 'muffle_until' (day 11: the bed starts low-passed, as if heard through the haze, and opens up).
import subprocess, json, re, os, numpy as np
SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(HERE, 'config.json')))
os.makedirs('sfx', exist_ok=True)
db = lambda g: 10 ** (g / 20)

def load(p, ch=2, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', p]
    if af: cmd += ['-af', af]
    cmd += ['-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-']
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, ch).copy()

def save(p, x):
    x = np.asarray(x, dtype=np.float32); ch = 1 if x.ndim == 1 else x.shape[1]
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', str(ch), '-i', '-',
                    '-c:a', 'pcm_s24le', p], input=x.tobytes(), check=True)

def ebur(p):
    out = subprocess.run(['ffmpeg', '-hide_banner', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    s = out[out.rfind('Summary'):]
    I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', s).group(1))
    tp = float(re.search(r'Peak:\s+(-?[\d.]+|-inf) dBFS', s).group(1))
    lra = float(re.search(r'LRA:\s+(-?[\d.]+) LU', s).group(1))
    return I, tp, lra

def fade(x, fi, fo):
    x = x.copy(); n = len(x); a = int(fi * SR); b = min(n, int(fo * SR))
    shp = (lambda v: v[:, None]) if x.ndim > 1 else (lambda v: v)
    if a: x[:a] *= shp(np.linspace(0, 1, a))
    if b: x[n - b:] *= shp(np.linspace(1, 0, b))
    return x

def speech_span(x):
    """speech start/end (s) in a mono take: 20 ms frames above (max - 40 dB)."""
    w = int(0.02 * SR); n = len(x) // w
    d = 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)
    idx = np.where(d > d.max() - 40)[0]
    return idx[0] * 0.02, (idx[-1] + 1) * 0.02

def frames_db(x, w):
    n = len(x) // w
    return 20 * np.log10(np.sqrt((x[:n * w].reshape(n, w) ** 2).mean(1)) + 1e-9)

# ---------------- VO
lines, words, prev_end, placed = [], [], None, []
total_len_guess = 40.0
vo = np.zeros(int(total_len_guess * SR), dtype=np.float32)
speech_total = 0.0
for L in cfg['lines']:
    x = load(L['take'], 1)[:, 0]
    s0, s1 = speech_span(x)
    a = max(0, int((s0 - 0.03) * SR)); b = min(len(x), int((s1 + 0.15) * SR))
    seg = fade(x[a:b], 0.01, 0.06) * db(L.get('gain_db', 0.0))   # optional per-line trim (day 06 whisper)
    if 'first_word_at' in L:   # place so the first Scribe word starts at this film time
        off = L['first_word_at'] - L['asr'][0][1]
    else:
        off = prev_end + L['gap_before'] - s0
    st = int(round((off + a / SR) * SR)); vo[st:st + len(seg)] += seg
    sw = L['text'].split()
    assert len(sw) == len(L['asr']), (L['line'], len(sw), len(L['asr']))
    ws = [{"text": w, "asr": r[0], "start": round(off + r[1], 3), "end": round(off + r[2], 3)} for w, r in zip(sw, L['asr'])]
    words += [dict(w, line=L['line']) for w in ws]
    speech_total += s1 - s0
    lines.append({"line": L['line'], "text": L['text'], "tts_prompt": L['prompt'], "take": L['take_label'],
                  "take_generation_id": L['gen_id'], "source_file": L['take'], "file_offset_s": round(off, 3),
                  "speech_start": round(off + s0, 3), "speech_end": round(off + s1, 3),
                  "first_word_start": ws[0]["start"], "last_word_end": ws[-1]["end"],
                  "scribe_language_probability": L.get('lang_p'), "line_gain_db": L.get('gain_db', 0.0)})
    prev_end = off + s1
vo_end = max(w["end"] for w in words)
FILM = round(round((vo_end + cfg['end_card_tail_s']) * 30) / 30, 3)  # whole frames at 30 fps
N = int(FILM * SR)
vo = vo[:N]
save('vo_tmp.wav', vo); I, _, _ = ebur('vo_tmp.wav'); vo *= db(-16.0 - I)
end_card_from = round(vo_end + cfg.get('end_card_gap_s', 0.5), 3)

def W(txt, line, edge='start'):
    for w in words:
        if w['line'] == line and w['text'].startswith(txt): return w[edge]
    raise KeyError((txt, line))

def resolve(c):
    if 't' in c: return c['t']
    if 'idx' in c: return [w for w in words if w['line'] == c['line']][c['idx']][c.get('edge', 'start')] + c.get('offset', 0.0)
    if 'word' in c: return W(c['word'], c['line'], c.get('edge', 'start')) + c.get('offset', 0.0)
    if 'rel' in c:
        base = {'vo_end': vo_end, 'end_card': end_card_from}[c['rel']]
        return base + c.get('offset', 0.0)
    if 'line_end' in c: return next(l['speech_end'] for l in lines if l['line'] == c['line_end']) + c.get('offset', 0.0)
    if 'line_start' in c: return next(l['speech_start'] for l in lines if l['line'] == c['line_start']) + c.get('offset', 0.0)
    raise ValueError(c)

# voice activity (10 ms) for ducking and measurements
w10 = int(0.01 * SR); n10 = N // w10
vact = frames_db(vo, w10)[:n10] > -45
t10 = np.arange(n10) * 0.01
hold = 12
act = np.convolve(vact.astype(float), np.ones(2 * hold + 1), 'same') > 0

# ---------------- music
M = cfg['music']
mus_full = load(M['src'], 2)
md = frames_db(mus_full.mean(1), int(0.1 * SR))
med = np.median(md[:int(len(md) * 0.8)])
nat_end = (np.where(md > med - 10)[0][-1] + 1) * 0.1      # where the take's own ending decays
enter = resolve(M['enter']) if isinstance(M.get('enter'), dict) else M.get('enter', 0.0)
target_end = FILM - M.get('end_before_film_end_s', 0.4)
content_start = nat_end - (target_end - enter)              # skip into the take so its resolve lands near the end
delay = enter
if content_start < 0: delay = enter - content_start; content_start = 0.0
mus = np.zeros((N, 2), np.float32)
src = mus_full[int(content_start * SR):]
st = int(delay * SR); e = min(N, st + len(src)); mus[st:e] = src[:e - st]
mus = fade(mus, 0.0, 0.8)
if M.get('fade_in_s'):
    fi = int(M['fade_in_s'] * SR); mus[st:st + fi] *= np.linspace(0, 1, fi)[:, None]
if M.get('muffle_until'):
    # bed low-passed until a cue time, then a 0.6 s crossfade to the open bed
    t_open = resolve(M['muffle_until']) if isinstance(M['muffle_until'], dict) else float(M['muffle_until'])
    save('mus_tmp.wav', mus); mus_lp = load('mus_tmp.wav', 2, f"lowpass=f={M.get('muffle_hz', 900)},lowpass=f={M.get('muffle_hz', 900)}")[:N]; os.remove('mus_tmp.wav')
    xf = np.clip((np.arange(N) / SR - (t_open - 0.6)) / 0.6, 0, 1)[:, None]
    mus = (mus_lp * (1 - xf) + mus * xf).astype(np.float32)
save('music.wav', mus)
# music gain so the voice sits ~target dB above the bed while speaking
vo_sp = 10 * np.log10(np.mean(vo[:n10 * w10].reshape(n10, w10)[vact] ** 2) + 1e-12)
mus_mono = mus.mean(1)
mfr = mus_mono[:n10 * w10].reshape(n10, w10)
m_on = vact & (t10 >= delay + 0.5)
mus_sp = 10 * np.log10(np.mean(mfr[m_on] ** 2) + 1e-12) if m_on.any() else -60
g_speech = (vo_sp - M['voice_over_music_db']) - mus_sp
g_gap = g_speech + M['gap_lift_db']; g_end = g_speech + M['end_card_lift_db']
env = np.where(act, g_speech, g_gap).astype(float)
line_gains = {}
if M.get('per_line'):
    # optional: a bed whose own level drifts (day 17) gets one gain per line, so each line sits ~target dB over it (clamped +-6 dB)
    vfr0 = vo[:n10 * w10].reshape(n10, w10)
    for l in lines:
        win = (t10 >= l['speech_start'] - 0.1) & (t10 <= l['speech_end'] + 0.1)
        sel = win & vact & (t10 >= delay + 0.5)
        if not sel.any(): continue
        vl = 10 * np.log10(np.mean(vfr0[sel] ** 2) + 1e-12); ml = 10 * np.log10(np.mean(mfr[sel] ** 2) + 1e-12)
        gl = float(np.clip(vl - M['voice_over_music_db'] - ml, g_speech - 6, g_speech + 6))
        env[win & act] = gl; line_gains[f"L{l['line']}"] = round(gl, 2)
env[t10 < cfg['lines'][0].get('first_word_at', 0.3) - 0.15] = g_speech + M.get('intro_lift_db', M['gap_lift_db'])
env[t10 >= end_card_from - 0.15] = g_end
sm = np.empty_like(env); sm[0] = env[0]
for i in range(1, n10):
    tau = 0.06 if env[i] < sm[i - 1] else 0.30
    a_ = np.exp(-0.01 / tau); sm[i] = a_ * sm[i - 1] + (1 - a_) * env[i]
genv = np.repeat(db(sm), w10); genv = np.concatenate([genv, np.full(N - len(genv), genv[-1])])
mus_d = mus * genv[:, None]
save('music-ducked.wav', mus_d)

# ---------------- room tone (optional, looped bed under everything)
room = np.zeros((N, 2), np.float32); room_info = None
if cfg.get('room_tone'):
    R = cfg['room_tone']; r = load(R['src'], 2)
    xf = int(0.5 * SR); body = r
    out = body.copy()
    while len(out) < N + xf:
        ramp = np.linspace(0, 1, xf)[:, None]
        out = np.vstack([out[:-xf], out[-xf:] * (1 - ramp) + body[:xf] * ramp, body[xf:]])
    room = fade(out[:N], 0.4, 0.8)
    rr = 10 * np.log10(np.mean(room.mean(1) ** 2) + 1e-12)
    room *= db(vo_sp - R['below_voice_db'] - rr)
    save('sfx/room-tone.wav', room)
    room_info = {"source": R['src'], "file": "sfx/room-tone.wav", "below_voice_db": R['below_voice_db'], "loop_crossfade_s": 0.5,
                 "note": "full-length looped bed at its mix level (already inside sfx-bus.wav); place at 0 s"}

# ---------------- SFX: trim to onset, normalise to -1.5 dBFS peak
sfx, sfxinfo = {}, {}
for name, spec in cfg['sfx'].items():
    p = spec['src']; x = load(p, 2, spec.get('af'))
    m = np.abs(x).max(1); pk = m.max()
    env_ = np.convolve(m, np.ones(96) / 96, 'same'); idx = np.where(env_ > pk * db(-40))[0]
    a = max(0, idx[0] - int(0.005 * SR)); b = min(len(x), idx[-1] + int(0.08 * SR))
    if spec.get('max_s'): b = min(b, a + int(spec['max_s'] * SR))
    y = fade(x[a:b], 0.002, min(spec.get('fade_out_s', 0.05), (b - a) / SR / 3))
    y *= db(-1.5) / np.abs(y).max()
    sfx[name] = y; save(f'sfx/{name}.wav', y)
    sfxinfo[name] = {"file": f"sfx/{name}.wav", "source": p, "why_this_take": spec.get('why', ''),
                     "duration_s": round(len(y) / SR, 3), "transient_at_s": round(np.argmax(np.abs(y).max(1)) / SR, 3),
                     **({"processing": spec['af']} if spec.get('af') else {})}

def pitched(y, semis):
    if not semis: return y
    r = 2 ** (semis / 12); n = int(len(y) / r); t = np.arange(n) * r
    return np.stack([np.interp(t, np.arange(len(y)), y[:, c]) for c in range(2)], 1).astype(np.float32)

cues = []
fx = np.zeros((N, 2), np.float32)
for c in cfg['cues']:
    t = round(resolve(c), 3)
    y = pitched(sfx[c['sfx']], c.get('pitch', 0)) * db(c['gain_db'])
    if c.get('dur_s'): y = fade(y[:int(c['dur_s'] * SR)], 0.0, c.get('fade_s', 0.3))
    # default: the sound's loudest moment (its transient) lands exactly on t; 'onset' cues start at t
    align = c.get('align', 'onset' if c.get('dur_s') else 'peak')
    lead = float(np.argmax(np.abs(y).max(1))) / SR if align == 'peak' else 0.0
    st = int(round((t - lead) * SR)); e = min(N, st + len(y))
    if st < 0: y = y[-st:]; st = 0
    if st < N: fx[st:e] += y[:e - st]
    cues.append({k: v for k, v in {"t": t, "align": align, "file_start_s": round(st / SR, 3), "sfx": c['sfx'], "gain_db": c['gain_db'], "pitch_semitones": c.get('pitch'),
                 "dur_s": c.get('dur_s'), "tied_to": (c.get('word') or ('idx' in c and [w for w in words if w['line'] == c['line']][c['idx']]['text'])) and f"L{c['line']} «{c.get('word') or [w for w in words if w['line'] == c['line']][c['idx']]['text']}» {c.get('edge','start')}{'+' if c.get('offset',0)>=0 else ''}{c.get('offset',0)} s",
                 "why": c['why']}.items() if v is not None and v is not False})
fx += room
save('sfx-bus.wav', fx)

mix = vo[:, None] + mus_d + fx
save('mix_tmp.wav', mix)
I, tp, _ = ebur('mix_tmp.wav'); g = -14.0 - I
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'mix_tmp.wav', '-af',
                f'volume={g:.3f}dB,alimiter=limit={db(-1.6):.4f}:attack=2:release=50:level=disabled,aresample=48000',
                '-c:a', 'pcm_s24le', 'mix-preview.wav'], check=True)
I2, tp2, lra2 = ebur('mix-preview.wav')
for f in ('vo_tmp.wav', 'mix_tmp.wav'): os.remove(f)
save('vo.wav', vo)

# measured voice-over-music margin per line, in the final mix
mfr_d = mus_d.mean(1)[:n10 * w10].reshape(n10, w10)
vfr = vo[:n10 * w10].reshape(n10, w10)
margins = {}
for l in lines:
    sel = vact & (t10 >= l['speech_start']) & (t10 <= l['speech_end'])
    mv = np.mean(mfr_d[sel] ** 2)
    margins[f"L{l['line']}"] = round(float(10 * np.log10(np.mean(vfr[sel] ** 2) / mv)), 1) if mv > 0 else None

tl = {"film": cfg['film'], "sample_rate": SR, "film_length_s": FILM,
      "film_length_rule": f"VO end + {cfg['end_card_tail_s']} s, rounded to whole frames at 30 fps",
      "vo_first_word_s": words[0]["start"], "vo_end_s": vo_end, "end_card_from_s": end_card_from,
      "speech_seconds": round(speech_total, 2), "words_count": len(words),
      "words_per_second_of_speech": round(len(words) / speech_total, 2),
      "voice": {"name": "Ziyad - Natural Saudi Arabic", "voice_id": "pNGUEZc2WLum9bjP611g", "model": "eleven_v4"},
      "timing_source": "word times from an independent ElevenLabs Scribe v1 transcription of each chosen take (attached as a fresh asset), offset onto the final timeline; text = script spelling, asr = what Scribe heard",
      "lines": lines, "words": words, "sfx": sfxinfo, "sfx_cues": cues,
      "music": {"file": "music.wav", "ducked_file": "music-ducked.wav", "source": M['src'], "why_this_take": M.get('why', ''),
                "enters_at_s": round(delay, 3), "content_start_in_take_s": round(content_start, 2),
                "take_natural_end_s": round(nat_end, 2), "muffled_until_s": (round(t_open, 3) if M.get('muffle_until') else None), "gain_under_vo_db": round(float(g_speech), 2),
                "gain_between_lines_db": round(float(g_gap), 2), "per_line_gain_db": (line_gains or None), "gain_end_card_db": round(float(g_end), 2),
                "target_voice_over_music_db": M['voice_over_music_db'], "measured_voice_over_music_db": margins},
      "room_tone": room_info,
      "loudness": {"mix_integrated_lufs": I2, "mix_true_peak_dbtp": tp2, "mix_lra_lu": lra2,
                   "recipe": "mix-preview = (vo.wav + music-ducked.wav + sfx-bus.wav) * mix_gain_db, then limiter at -1.6 dBFS",
                   "mix_gain_db": round(g, 2), "vo_stem_lufs": -16.0},
      "notes": cfg.get('notes', [])}
json.dump(tl, open('timeline.json', 'w'), ensure_ascii=False, indent=1, default=float)
print(json.dumps({"film": FILM, "vo_first": words[0]["start"], "vo_end": vo_end, "speech_s": round(speech_total, 2),
                  "wps": tl["words_per_second_of_speech"], "I": I2, "TP": tp2, "LRA": lra2, "margins": margins,
                  "music_enter": round(delay, 2), "content_start": round(content_start, 2), "nat_end": round(nat_end, 2),
                  "lines": [(l['line'], l['speech_start'], l['speech_end']) for l in lines]}, ensure_ascii=False, default=float))
