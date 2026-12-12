from PIL import Image
S='/tmp/claude-0/s/456551156185/scratchpad/'
note=lambda nid: Image.open(f'nn/n{nid}.png').convert('RGB')
def white(im,box): im.paste((255,255,255),box)
p16=Image.open('../final/016.webp').convert('RGB'); r=Image.open('r16_sup.png').convert('RGB')
white(p16,(350,860,1112,1472)); p16.paste(r.crop((350,860,1112,1472)),(350,860))
white(p16,(84,900,348,1480))
for nid,top in [(3,930),(4,1106),(5,1150),(6,1195),(7,1239),(8,1327),(9,1363),(10,1407)]: p16.paste(note(nid),(87,top-6))
p16.save('p016_sup.webp',quality=92,method=6)
out={}
for v,src,body,nx in [('pdf','../src/p/017.webp',(390,644,1150,712),128),('print','../out/p/017.webp',(118,644,890,712),904)]:
    im=Image.open(src).convert('RGB'); rr=Image.open(f'r17_{v}.png').convert('RGB')
    white(im,body); im.paste(rr.crop(body),body[:2])
    white(im,(84,660,370,730) if v=='pdf' else (860,660,1150,730)); im.paste(note(11),(nx,672))
    im.save(f'p017_sup_{v}.webp',quality=92,method=6); out[v]=im
for v in ('pdf','print'):
    sp=Image.new('RGB',(2488,1624),'#d9dade'); sp.paste(p16,(20,20)); sp.paste(out[v],(1244,20)); sp.save(S+f'spread16-17_superscripts_{v}.png')
before=Image.open('../final/016.webp').convert('RGB').crop((60,1090,1130,1480)); after=p16.crop((60,1090,1130,1480))
c=Image.new('RGB',(1070,820),'#d9dade'); c.paste(before,(0,0)); c.paste(after,(0,430)); c.save(S+'superscripts_closeup_before_after.png')
