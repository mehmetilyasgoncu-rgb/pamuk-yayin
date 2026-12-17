import sys; sys.path.insert(0,'/home/claude/scripts')
import importlib
from kit import *
from PIL import Image
mod=importlib.import_module(sys.argv[1]); scenes=getattr(mod,sys.argv[2]); W,H=mod.W,mod.H
items=[tuple(map(float,x.split(':'))) for x in sys.argv[3].split(',')]   # idx:time  (time<0 => relative to last cue)
texts=sorted({ln for sc in scenes for ln in sc.lines}); voice=tts_lines(texts)
tl,total=build_timeline(scenes,voice)
ims=[]
for idx,t in items:
    idx=int(idx)
    if t<0: t=tl[idx][2][-1]-t
    p=f"/home/claude/work/_s{idx}.png"; still(scenes,voice,idx,t,p,W,H); ims.append(Image.open(p).convert("RGB"))
cols=int(sys.argv[4]) if len(sys.argv)>4 else 2
sw,sh=ims[0].size; sc=min(1.0, 1400/(sw*cols)); tw,th=int(sw*sc),int(sh*sc)
rows=(len(ims)+cols-1)//cols
sheet=Image.new("RGB",(tw*cols,th*rows),"white")
for i,im in enumerate(ims): sheet.paste(im.resize((tw,th)),((i%cols)*tw,(i//cols)*th))
sheet.save(sys.argv[5] if len(sys.argv)>5 else "/home/claude/work/sheet.png")
