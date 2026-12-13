import time, torch, sys
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(8)
out = "/workspace/youtube/cheertoons/pipeline/tests/cpu_imggen/"
t0=time.time()
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32)
pipe.to("cpu")
print("load_s", round(time.time()-t0,1), flush=True)
prompts = {
 "egg_forest": "cinematic dark fantasy illustration, a glowing blue dragon egg cracked open in a misty moonlit forest clearing, volumetric light, deep teal and ember orange, painterly, highly detailed, dramatic",
 "hooded_girl": "cinematic dark fantasy painting, a hooded young woman holding a lantern at the edge of a dark village at night, glowing eyes in the fog behind her, moody teal and amber light, painterly, dramatic",
 "frozen_creature": "cinematic fantasy concept art, a giant creature frozen inside a glacier cave, blue ice glowing, a lone explorer with torch, eerie atmosphere, painterly, highly detailed",
}
for name,p in prompts.items():
    for (w,h) in [(512,512),(768,432)]:
        t=time.time()
        img = pipe(prompt=p, num_inference_steps=4, guidance_scale=0.0, width=w, height=h, generator=torch.Generator().manual_seed(7)).images[0]
        img.save(f"{out}{name}_{w}x{h}.png")
        print(name, w, h, "sec", round(time.time()-t,1), flush=True)
