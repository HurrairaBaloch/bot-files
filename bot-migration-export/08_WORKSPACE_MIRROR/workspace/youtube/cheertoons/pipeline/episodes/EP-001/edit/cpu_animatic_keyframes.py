# CPU placeholder keyframes (SD-Turbo, 4 steps) for the cold-open animatic test. NOT final art.
import torch, time
from diffusers import AutoPipelineForText2Image
torch.set_num_threads(8)
S="cinematic dark fantasy animated film still, painterly illustration, soft volumetric light, teal and ember color grade, highly detailed, "
shots={
 "S001":S+"extreme close-up of a mittened hand pressed flat on thick dark frozen lake ice, fine cracks, faint golden glow deep below the ice, night",
 "S002":S+"wide shot of a vast frozen lake at night ringed by black pine forest, a tiny lone figure in a crimson cloak kneeling in the middle, snow drifting, huge cloudy sky",
 "S003":S+"underwater view looking up at ice from beneath, an enormous glowing golden dragon eye with vertical pupil in dark water, bubbles",
}
pipe=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo", torch_dtype=torch.float32).to("cpu")
for k,p in shots.items():
    best=None
    for seed in (11,12):
        t=time.time(); im=pipe(prompt=p,num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(seed)).images[0]
        im.save(f"keyframes/EP001_{k}_seed{seed}_cpu.png"); print(k,seed,round(time.time()-t,1),flush=True)
