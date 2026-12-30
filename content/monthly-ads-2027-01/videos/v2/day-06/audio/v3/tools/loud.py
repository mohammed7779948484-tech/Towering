# v3: short-term / momentary loudness readout of a wav (ffmpeg ebur128 framelog), for the hook check.
import subprocess, re, sys
p = sys.argv[1]
out = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
rows = []
for m in re.finditer(r't:\s*([\d.]+)\s+TARGET:-23 LUFS\s+M:\s*(-?[\d.]+|-inf)\s+S:\s*(-?[\d.]+|-inf)', out):
    rows.append((float(m.group(1)), float(m.group(2)), float(m.group(3))))
for t in [0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 8, 10, 12, 14, 16, 18, 20, 22]:
    r = min(rows, key=lambda r: abs(r[0] - t)); print(f"t={t:5.1f}  M={r[1]:7.1f}  S={r[2]:7.1f}")
s = out[out.rfind('Summary'):]
print(' '.join(s.split()))
