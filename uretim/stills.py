import sys; sys.path.insert(0,'/home/claude/scripts')
import importlib, kit
from kit import *
mod=importlib.import_module(sys.argv[1]); scenes=getattr(mod,sys.argv[2]); W,H=getattr(mod,'W'),getattr(mod,'H')
if len(sys.argv)>5: W,H=int(sys.argv[5]),int(sys.argv[6])
texts=sorted({ln for sc in scenes for ln in sc.lines}); voice=tts_lines(texts)
tl,total=build_timeline(scenes,voice); print("total",round(total,1),[round(d,1) for _,d,_ in tl])
idx=int(sys.argv[3]); t=float(sys.argv[4])
still(scenes,voice,idx,t,f"/home/claude/work/still_{sys.argv[2]}_{idx}.png",W,H)
