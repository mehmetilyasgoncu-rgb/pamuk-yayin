"""hizli on izleme: her sahneden 4 kare, tek sayfa"""
import sys, importlib
sys.path.insert(0,'/home/claude/scripts')
from kit import *
from PIL import Image
mod=importlib.import_module(sys.argv[1]); _,scenes,W,H,_=mod.EPISODES[0]
voice=tts_lines(sorted({l for s in scenes for l in s.lines})); tl,total=build_timeline(scenes,voice)
want=[int(a) for a in sys.argv[2].split(',')] if len(sys.argv)>2 else range(len(scenes))
rows=[]
for i in want:
    _,dur,cues=tl[i]
    for t in (cues[0]+0.9, cues[len(cues)//3]+1.0, cues[2*len(cues)//3]+0.9, min(dur-0.5,cues[-1]+cues.lens[-1]+0.6)):
        still(scenes,voice,i,t,'/home/claude/work/_o.png',W,H); rows.append(Image.open('/home/claude/work/_o.png').convert('RGB').resize((int(W*360/max(W,H)*1.0),int(H*360/max(W,H)*1.0))))
w,h=rows[0].size; sh=Image.new('RGB',(w*4,h*((len(rows)+3)//4)),'black')
for n,im in enumerate(rows): sh.paste(im,((n%4)*w,(n//4)*h))
sh.save('/home/claude/work/_sheet.png'); print(round(total,1),'sn', len(rows))
