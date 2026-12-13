import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(4)
P={"F":"cinematic photo of an open laptop on a clean dark desk, front view, blank black screen, soft teal rim light, dark minimal background, photorealistic, shallow depth of field, no text, no people",
"G":"cinematic photo of a smooth dark navy studio backdrop with soft purple gradient light, minimal, empty, photorealistic, no text",
"H":"cinematic photo of a dark charcoal concrete wall, soft warm spotlight in center, minimal, empty, photorealistic, no text"}
for k in sys.argv[1:]:
  for s in range(2):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
