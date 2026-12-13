import subprocess, os, math
from PIL import Image, ImageChops
import numpy as np
R='/home/user/docs/proof-print/'
Q={'C81':'Open source is a bigger near‑term problem for the closed frontier labs than the discourse admits.',
   'A102':'Replacing a System of Record is painful. Replacing a System of Action is organizational amnesia.',
   'B119':'Winners reintroduce constraints without killing the magic.',
   'Q4':'The next phase is therefore not less enterprise AI adoption, but a shift from access to allocation.',
   'Q5':'The leak is simultaneously deflationary and inflationary for startup capital.',
   'Q7':'In systems of action, work will be broken into inputs the AI can process, outputs it can evaluate, and decisions it can learn from.',
   'Q8':'Once agentic workloads become real, platform owners will reassert control to capture value.'}
B0,B1,LIM=90,1490,1424   # content band rows; max cluster top
def left_pt(n,v): return 180 if n%2==0 else (200 if v=='pdf' else 64)
def load(n,v):
    d='src/p' if (v=='pdf' or n%2==0) else 'out/p'
    return Image.open(R+f'{d}/{n:03d}.webp').convert('RGB')
def quote(key,top_pt,lp):
    out=f'/tmp/claude-0/s/456551156185/scratchpad/q_{key}_{lp}.png'
    h=float(subprocess.run(['node','q2.js','d1',str(top_pt),str(lp),'368',out],env=dict(os.environ,QT=Q[key]),capture_output=True,text=True).stdout)
    return Image.open(out).convert('RGB'),h
def clusters(a):
    ink=(a[B0:B1]<170).any(axis=1); out=[];s=None;gap=0
    for i,v in enumerate(ink):
        if v:
            if s is None:s=i
            e=i;gap=0
        elif s is not None:
            gap+=1
            if gap>=4: out.append((s+B0,e+B0));s=None
    if s is not None: out.append((s+B0,e+B0))
    return out
def content(img):
    a=np.asarray(img.convert('L'))
    cl=clusters(a); return cl
def S_of(h): return math.ceil((2*h+72)/32)*32
def build(chain,v,mode,key,anchor=None,pitch=None,sadj=0):
    """chain: list of page numbers. mode 'after': quote after the cluster whose top==anchor on chain[0];
       mode 'top': quote at top of chain[0]. pitch: dict break-index -> px between carried last line and next page first line."""
    pages=[load(n,v) for n in chain]
    imgs=[]
    lp=left_pt(chain[0],v)
    # strips: list of (img_strip, top_rel) items laid out as a stream for page 0
    p0=pages[0]; cl=content(p0)
    if mode=='after':
        i=[k for k,(s,e) in enumerate(cl) if abs(s-anchor)<=12][0]
        qtop=cl[i][0]+64
        qimg,h=quote(key,qtop/2,lp); S=S_of(h)+sadj
        split=cl[i][1]+8
    else:
        qimg,h=quote(key,55,lp); S=S_of(h)-32; qtop=110; split=B0
    page=Image.new('RGB',p0.size,'white'); page.paste(p0.crop((0,0,1224,split)),(0,0)); page.paste(p0.crop((0,B1,1224,1584)),(0,B1))
    qband=qimg.crop((0,qtop-40,1224,qtop+int(2*h)+30)); page=ImageChops.darker(page,_at(qband,qtop-40))
    # rest of page0 shifted by S
    rest=crop(p0,split,B1); restcl=[(s-split,e-split) for s,e in cl if s>=split]
    carry=None; k=0; dxcur=0; cur=page; curcl=restcl; curstrip=rest; off=split+S
    out=[]
    while True:
        fits=[c for c in curcl if c[0]+off<=LIM]
        over=[c for c in curcl if c[0]+off>LIM]
        cut=(over[0][0]-6) if over else curstrip.height
        cur=ImageChops.darker(cur,_at(crop(curstrip,0,cut),off,clip=B1,dx=dxcur))
        out.append(cur)
        if not over: break
        k+=1
        nxt=pages[k]; ncl=content(nxt)
        tail=crop(curstrip,over[0][0]-6,over[-1][1]+8); dxt=dxcur+tl(chain[k],v)-tl(chain[k-1],v); tcl=[(s-over[0][0]+6,e-over[0][0]+6) for s,e in over]
        f=ncl[0][0]
        cur=Image.new('RGB',nxt.size,'white'); cur.paste(nxt.crop((0,B1,1224,1584)),(0,B1))
        cur=ImageChops.darker(cur,_at(tail,f-6,dx=dxt))
        newfirst=f+(tcl[-1][0]-tcl[0][0])+pitch[k]
        curstrip=crop(nxt,f-6,B1); curcl=[(s-f+6,e-f+6) for s,e in ncl]; off=newfirst-6; dxcur=0
    for n,img in zip(chain,out): img.save(f'/tmp/claude-0/s/456551156185/scratchpad/new_{v}_{n}.png')
    return out,S,h
def _at(strip,y,clip=None,dx=0):
    c=Image.new('RGB',(1224,1584),'white')
    if clip is not None and y+strip.height>clip: strip=strip.crop((0,0,1224,clip-y))
    c.paste(strip,(dx,y)); return c
def tl(n,v): return 361 if n%2==0 else (401 if v=='pdf' else 129)  # odd print text sits 272px left of odd PDF text
def crop(im,y0,y1): return im.crop((0,max(0,y0),1224,min(im.height,y1)))
if __name__=='__main__':
    for v in ('pdf','print'):
        print(v,'C81',build([81,82],v,'after','C81',anchor=776,pitch={1:48})[1:])
        print(v,'A102',build([102,103,104],v,'after','A102',anchor=296,pitch={1:48,2:48},sadj=-32)[1:])
        print(v,'B119',build([119],v,'after','B119',anchor=360)[1:])
