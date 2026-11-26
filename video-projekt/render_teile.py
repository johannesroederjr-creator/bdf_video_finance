"""Rendert in kurzen Teilstücken und setzt nach einem Abbruch dort fort (für Umgebungen mit Zeitlimit).
Aufruf: python render_teile.py [Sekundenbudget]. Mehrfach aufrufen, bis 'ALLES FERTIG' erscheint.
Nach Änderungen an inhalt.py die betroffenen Dateien temp/sz*.mp4 vorher löschen."""
import sys, time, os, subprocess
from multiprocessing import Pool
import build as b
N = 240
def jobs():
    for si, (spec, fn, cl) in enumerate(b.SCENES):
        n = int(round(spec['dur'] * b.FPS))
        for k in range(0, n, N): yield si, k // N, k, min(n, k + N)
def name(j): return b.TEMP / f'sz{j[0]}_{j[1]:02d}.mp4'
def run(args):
    j, deadline = args
    if time.time() > deadline: return None
    si, k, a, e = j; spec, fn, cl = b.SCENES[si]; tmp = str(name(j))[:-4] + '.tmp.mp4'; t0 = time.time()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{b.W}x{b.H}', '-r', str(b.FPS), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(b.FPS), tmp], stdin=subprocess.PIPE)
    only = {f / b.FPS for f in range(a, e)} if cl is None else None
    for f, fr in b.scene_frames(si, only):
        if f >= e: break
        if f >= a: p.stdin.write(fn(spec, f / b.FPS, b.OFFS[si] + f / b.FPS, fr).tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit(f'Fehler {j}')
    os.replace(tmp, name(j)); print('fertig', name(j).name, round(time.time() - t0, 1), 's', flush=True)
    return j
if __name__ == '__main__':
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 1e9
    todo = [j for j in jobs() if not name(j).exists()]
    with Pool(2) as pool: list(pool.imap_unordered(run, [(j, time.time() + budget) for j in todo], chunksize=1))
    allj = list(jobs()); rest = [j for j in allj if not name(j).exists()]
    print('offen', len(rest), 'von', len(allj))
    if not rest:
        for si in range(len(b.SCENES)):
            l = b.TEMP / f'teile_{si}.txt'
            l.write_text(''.join(f"file '{name(j).name}'\n" for j in allj if j[0] == si), encoding='utf-8')
            b._run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(l), '-c', 'copy', str(b.TEMP / f'sz{si}.mp4')])
        print('ALLES FERTIG')
