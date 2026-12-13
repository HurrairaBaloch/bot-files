import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(3)
P={"A":"cinematic product photo of a single black power plug with glowing amber light on the prongs, on a clean dark slate desk, calm dark teal background, soft light, photorealistic, shallow depth of field, no text",
"B":"cinematic photo of one small black mini server box with a single teal status light on a clean wooden desk, calm dark minimal room, soft window light, photorealistic, no text, no people",
"C":"cinematic photo of an open laptop on a calm dark desk at night, blank dark screen, warm desk lamp glow, minimal dark background, photorealistic, shallow depth of field, no text, no people"}
for k in P:
  for s in range(2):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
