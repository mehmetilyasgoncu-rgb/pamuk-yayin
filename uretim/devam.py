"""eksik sahneleri isleyip bolumu tamamlar: devam.py ep isim"""
import sys, os, subprocess, importlib
sys.path.insert(0,'/home/claude/scripts')
import kit
mod=importlib.import_module(sys.argv[1]); name,scenes,W,H,seed=mod.EPISODES[0]
sd=f"/home/claude/work/out/{name}_scenes"
voice=kit.tts_lines(sorted({l for s in scenes for l in s.lines})); tl,_=kit.build_timeline(scenes,voice)
kit._G["scenes"],kit._G["tl"]=scenes,tl
for i in range(len(scenes)):
    p=f"{sd}/s{i:02d}.mp4"
    if not os.path.exists(p): kit._render_scene((i,p,W,H)); print("sahne",i,flush=True)
raw,total=kit.build(name,scenes,W,H,seed,skip_render=True)
fin=f"/home/claude/work/final/{name}.mp4"
subprocess.check_call(["ffmpeg","-y","-v","error","-i",raw,"-af","loudnorm=I=-16:TP=-1.5:LRA=11","-c:v","copy","-c:a","aac","-b:a","128k","-ar","44100","-movflags","+faststart",fin+".tmp.mp4"])
os.replace(fin+".tmp.mp4",fin)
subprocess.call(["cp",f"/home/claude/work/out/{name}.srt",f"/home/claude/work/final/{name}.srt"])
print("TAMAM",name,round(total,1))
