# Spread 16-17: finish the paragraph at the top of p17, then Exhibit 1, then Exhibit 2.
from PIL import Image
R='/home/user/docs/proof-print/'
for v,(b0,b1),(s0,s1) in (('pdf',(380,1224),(0,380)),('print',(0,890),(890,1224))):
    src=Image.open(R+f'final/017_{v}.webp').convert('RGB'); out=src.copy()
    out.paste(Image.new('RGB',(1224,640),'white'),(0,100))            # clear rows 100-740
    out.paste(src.crop((b0,645,b1,712)),(b0,112))                    # continuation lines -> top (line top 120)
    out.paste(src.crop((0,112,1224,614)),(0,202))                    # Exhibit 1 below, 40px after the text
    out.paste(src.crop((s0,671,s1,745)),(s0,138))                    # side note 11 moves with them
    out.save(R+f'exhibits/017_{v}.webp',quality=92,method=6)
    c=Image.new('RGB',(2448,1584),'white'); c.paste(Image.open(R+'final/016.webp'),(0,0)); c.paste(out,(1224,0))
    c.save(f'/tmp/claude-0/s/456551156185/scratchpad/sp1617_{v}_after.png')
