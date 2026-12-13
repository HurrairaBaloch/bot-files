import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(3)
P={"A":"cinematic photo of a glowing red server rack in a dark data center, red warning lights, smoke, dramatic lighting, high contrast, photorealistic, shallow depth of field, 8k, no text, no people",
"B":"cinematic photo of a stopwatch on a desk in front of a dark computer monitor glowing with green code, dramatic rim light, high contrast, photorealistic, shallow depth of field, 8k, no text, no people"}
for k in sys.argv[1:]:
  for s in range(2):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
