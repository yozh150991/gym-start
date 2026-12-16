# jerkscan.py EX... — after rendering: frame-to-frame difference of prod/EX/*.png in a 4x4 grid of cells (a snapping arm is
# local, the whole-frame mean hides it); flags a step bigger than 1.5x BOTH neighbouring steps in the same cell (and > 1.5; render noise in slow phases stays under ~1.2):
# a joint that snapped (near-straight elbow, IK branch flip, knee-hinge flip, state that differs at a slice start).
# Run from the anim dir: python3 -I tools/jerkscan.py neck_press incline_bench_pull   (a path with '/' = a frames dir)
import sys, glob, os, cv2, numpy as np
for ex in sys.argv[1:]:
    fs = sorted(glob.glob(os.path.join(ex, '*.png'))) if '/' in ex else sorted(glob.glob('prod/%s/%s_*.png' % (ex, ex)))
    def L(p):
        a = cv2.imread(p, cv2.IMREAD_UNCHANGED); al = a[:, :, 3:4] / 255.0
        return (a[:, :, :3] * al + 200 * (1 - al)).astype(np.int16)
    if len(fs) < 4: print(ex, 'no-frames'); continue
    f = [L(p) for p in fs]; H, W = f[0].shape[:2]; G = 4; hits = []
    for gy in range(G):
        for gx in range(G):
            sl = (slice(gy * H // G, (gy + 1) * H // G), slice(gx * W // G, (gx + 1) * W // G))
            d = [np.abs(f[i + 1][sl] - f[i][sl]).mean() for i in range(len(f) - 1)]
            for i in range(1, len(d) - 1):
                q = d[i] / max(0.15, d[i - 1], d[i + 1])
                if q > 1.5 and d[i] > 1.5: hits.append((i, gx, gy, d[i], q))
    print(ex, 'ok' if not hits else 'JERK ' + ' '.join('%d->%d@%d,%d:%.2f(x%.1f)' % (i, i + 1, gx, gy, v, q) for i, gx, gy, v, q in sorted(hits)))
