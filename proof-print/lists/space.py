# Re-space list items on a proof page by moving line strips. usage: space.py page item_gap_pt out.png
import sys
from PIL import Image; import numpy as np
n=int(sys.argv[1]); gap=float(sys.argv[2]); out=sys.argv[3]
src=f'../src/p/{n:03d}.webp'
im=Image.open(src).convert('RGB'); a=np.asarray(im.convert('L')).astype(int)
odd=n%2==1
COL=(380,1150) if odd else (340,1110)       # body column incl. bullets
SIDE=(100,370) if odd else (80,340)
BUL=(395,412) if odd else (355,372)          # where the bullet dot sits
BOT=1480
def runs(x0,x1,y0,y1,thr=150,merge=0):
    rows=(a[y0:y1,x0:x1]<thr).any(axis=1);out=[];s=None
    for y,v in enumerate(rows):
        if v and s is None:s=y
        if not v and s is not None: out.append([s+y0,y+y0]); s=None
    if s is not None: out.append([s+y0,y1])
    if merge:
        m=[out[0]]
        for r in out[1:]:
            if r[0]-m[-1][1]<merge: m[-1][1]=r[1]
            else: m.append(r)
        out=m
    return out
L=runs(*COL,40,BOT)
def kind(r):
    seg=a[r[0]:r[1]]
    bul=(seg[:,BUL[0]:BUL[1]]<150).any(); after=(seg[:,BUL[1]+4:BUL[1]+20]<150).any()
    first=np.nonzero((seg[:,COL[0]:COL[1]]<150).any(axis=0))[0].min()+COL[0]
    if bul and not after: return 'item'
    if first>BUL[1]+15: return 'cont'
    return 'body'
K=[kind(r) for r in L]
shift=[0]*len(L); cur=0
for i in range(1,len(L)):
    if K[i]=='item' and K[i-1] in('item','cont'):
        # previous item ends at L[i-1]; original top-to-top pitch includes 12pt leading + 8pt space
        pitch=L[i][0]-L[i-1][0]
        new=round(pitch-(8-gap)*2) if pitch>=36 else pitch
        cur+=new-pitch
    shift[i]=cur
out_im=Image.new('RGB',im.size,'white')
# copy everything outside the body column and side column unchanged
out_im.paste(im,(0,0))
out_im.paste((255,255,255),(COL[0],40,COL[1],BOT)); out_im.paste((255,255,255),(SIDE[0],40,SIDE[1],BOT))
def shift_at(y):
    s=0
    for r,sh in zip(L,shift):
        if r[0]<=y+6: s=sh
    return s
for r,sh in zip(L,shift):
    out_im.paste(im.crop((COL[0],r[0]-2,COL[1],r[1]+2)),(COL[0],r[0]-2+sh))
for r in runs(*SIDE,40,BOT,merge=10):
    out_im.paste(im.crop((SIDE[0],r[0]-2,SIDE[1],r[1]+2)),(SIDE[0],r[0]-2+shift_at(r[0])))
out_im.save(out)
print(n,'kinds',''.join(k[0] for k in K),'total shift',cur)
