import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(4)
P={"A":"product photo of a single open steel padlock lying on a plain dark navy surface, soft studio light, calm minimal empty background, lots of negative space, photorealistic, shallow depth of field, no text",
"B":"product photo of a single plastic access key card lying on a plain dark navy desk, soft rim light, calm minimal empty background, lots of negative space, photorealistic, shallow depth of field, no text"}
for k in sys.argv[1:]:
  for s in range(3):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
