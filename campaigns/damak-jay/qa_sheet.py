"""Contact sheets of EVERY frame of a film, 40 frames per sheet, frame number burnt in (time = frame / 30).
python qa_sheet.py renders/preview_local.mp4 review/local [step]"""
import json, os, subprocess, sys
R = os.path.dirname(os.path.abspath(__file__)); FF = os.environ.get('FFMPEG', 'ffmpeg'); film = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 1
os.makedirs(out, exist_ok=True); os.chdir(R)  # relative font path: no drive letter to escape on Windows
vf = f"scale=234:-2,drawtext=fontfile=assets/fonts/Rubik.ttf:text='%{{n}}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black,select='not(mod(n\\,{step}))',tile=8x5:padding=4:color=0xff005a"
subprocess.run([FF, '-y', '-v', 'error', '-i', film, '-vf', vf, '-fps_mode', 'vfr', '-q:v', '3', os.path.join(out, 'sheet_%03d.jpg')], check=True)
print(len([f for f in os.listdir(out) if f.startswith('sheet_')]), 'sheets in', out, '- sheet k holds frames', f'(k-1)*{40 * step} to k*{40 * step}-1')
