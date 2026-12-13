import time, torch
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(8)
out="/workspace/youtube/cheertoons/pipeline/tests/cpu_imggen/"
pipe = AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32).to("cpu")
p=("cinematic dark fantasy painting, enormous glowing golden dragon eye beneath thick frozen lake ice, "
   "a young woman in a red hooded cloak kneeling on the ice, her hand pressed on the ice, night, blue moonlight, snow, "
   "volumetric light, dramatic, highly detailed, painterly")
for seed in [1,2,3,4,5,6]:
    t=time.time()
    img=pipe(prompt=p, num_inference_steps=4, guidance_scale=0.0, width=768, height=432, generator=torch.Generator().manual_seed(seed)).images[0]
    img.save(f"{out}ep001_thumb_seed{seed}.png"); print(seed, round(time.time()-t,1), flush=True)
