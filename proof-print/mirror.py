"""Mirror the side-note column on right-hand (odd) pages of the proof.

Right pages are set with side notes at 64-178pt and the text column at 200-568pt.
For print, the text column moves to 64-432pt and the side notes to 454-568pt.
Images are 2px per pt (1224 x 1584). Blocks that span the full measure (wide
exhibits and tables) stay where they are. Pages that are not standard text
pages (openers, dark grounds, blanks) are copied unchanged.

usage: python3 -I mirror.py SRC_DIR OUT_DIR
"""
import sys, shutil
from pathlib import Path
import numpy as np
from PIL import Image

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
COL = (400, 1136)      # current text column, px
SIDE = (100, 360)      # current side-note column, px
GAP = (362, 396)       # gutter between them: ink here means a wide block
NEW_COL, NEW_SIDE = 128, 876
FOOT = 1480            # folio line and below stay put

report = []
for f in sorted(SRC.glob('*.webp')):
    n = int(f.stem)
    if n % 2 == 0:
        shutil.copy(f, OUT / f.name); continue
    a = np.asarray(Image.open(f).convert('RGB')).astype(np.int16)
    corners = np.concatenate([a[:20, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)])
    ink = a.min(axis=2) < 235
    starts = [np.argmax(r) for r in ink[100:FOOT] if r.any()]
    at_col = sum(1 for x in starts if 396 <= x <= 404)
    if corners.min() < 240 or at_col < 15:
        shutil.copy(f, OUT / f.name); report.append(f'{n:03d} skip'); continue
    rows = ink.any(axis=1)
    blocks, y = [], 0
    while y < FOOT:
        if rows[y]:
            s, gap = y, 0
            while y < FOOT and gap < 14:
                gap = 0 if rows[y] else gap + 1; y += 1
            blocks.append([s, y - gap])
        else:
            y += 1
    kind = []
    for s, e in blocks:
        b = ink[s:e]
        if b[:, GAP[0]:GAP[1]].any(): kind.append('wide')
        elif not b[:, COL[0]:COL[1]].any(): kind.append('side')
        else: kind.append('move')
    # a side-only block next to a wide block is part of that exhibit (its label)
    for i, k in enumerate(kind):
        if k == 'side':
            s, e = blocks[i]
            near = any(kind[j] == 'wide' and min(abs(blocks[j][0] - e), abs(s - blocks[j][1])) < 60
                       for j in (i - 1, i + 1) if 0 <= j < len(blocks))
            kind[i] = 'wide' if near else 'move'
    out = a.copy()
    for (s, e), k in zip(blocks, kind):
        if k == 'wide': continue
        seg = a[s:e].copy(); out[s:e] = 255
        w = COL[1] - COL[0]; sw = SIDE[1] - SIDE[0]
        out[s:e, NEW_COL:NEW_COL + w] = np.minimum(out[s:e, NEW_COL:NEW_COL + w], seg[:, COL[0]:COL[1]])
        out[s:e, NEW_SIDE:NEW_SIDE + sw] = np.minimum(out[s:e, NEW_SIDE:NEW_SIDE + sw], seg[:, SIDE[0]:SIDE[1]])
    Image.fromarray(out.astype('uint8')).save(OUT / f.name, quality=90, method=6)
    report.append(f'{n:03d} mirrored ({kind.count("wide")} wide blocks kept)')
print('\n'.join(report))
