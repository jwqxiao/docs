# Swap a visual block with the paragraph ending that follows it, so the paragraph is not split.
# Each case: X block then Y block (rows, ink) -> Y at row t, then X after a gap.
from PIL import Image
R='/home/user/docs/proof-print/'
C={ # page: (X=(top,bottom), Y=(top,bottom), new top of Y, gap, x-range or None for full width)
 23:((120,1068),(1112,1162),120,40,None),
 24:((119,836),(880,1057),120,37,None),
 25:((119,1280),(1324,1439),120,40,None),
 28:((119,638),(682,860),120,37,None),
 30:((119,616),(660,710),120,35,None),
 31:((119,676),(720,770),120,37,None),
 45:((119,1119),(1162,1276),120,40,None),
 46:((606,689),(729,1462),605,40,None),          # exhibit moves above the paragraph's first lines
 70:((307,1132),(1174,1290),278,40,(322,1224)),   # body column only: side note [2] stays put
 108:((118,722),(792,874),120,40,None),
 125:((333,846),(927,1041),312,35,None),
}
M=6
def src(n,v): return R+('src/p' if v=='pdf' or n%2==0 else 'out/p')+f'/{n:03d}.webp'
for n,(X,Y,t,gap,xr) in C.items():
    for v in ('pdf','print'):
        im=Image.open(src(n,v)).convert('RGB'); out=im.copy()
        x0,x1=xr or (0,1224)
        top=min(X[0],Y[0],t)-M; bot=max(X[1],Y[1])+M
        out.paste(Image.new('RGB',(x1-x0,bot-top),'white'),(x0,top))
        ny=t; nx=t+(Y[1]-Y[0])+gap
        out.paste(im.crop((x0,Y[0]-M,x1,Y[1]+M)),(x0,ny-M))
        out.paste(im.crop((x0,X[0]-M,x1,X[1]+M)),(x0,nx-M))
        assert nx+(X[1]-X[0])<=1470, (n,nx+(X[1]-X[0]))
        out.save(R+f'exhibits/{n:03d}_{v}.webp',quality=92,method=6)
print('ok')
# Print p45: remove a faint leftover mark from the earlier mirroring step (rows ~715, outer margin).
im=Image.open(R+'exhibits/045_print.webp').convert('RGB'); import numpy as np
a=np.asarray(im).copy(); reg=a[700:740,960:1224]; m=reg.min(axis=2)>200; reg[m]=255; a[700:740,960:1224]=reg
Image.fromarray(a).save(R+'exhibits/045_print.webp',quality=92,method=6)
