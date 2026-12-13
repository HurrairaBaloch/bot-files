import json, sys
from pathlib import Path
sys.path.insert(0, ".")
import pipeline_audio as A
sc = json.load(open("script.json"))["scenes"]
m = A.voice_scenes(sc, Path("audio"))
print(sum(m["durations"]), "s voice", flush=True)
W = [A.align_scene(Path("audio")/f, A.spoken(s["narration"])) for f, s in zip(m["files"], sc)]
json.dump({"words": W}, open("audio/words.json", "w"))
print("aligned")
