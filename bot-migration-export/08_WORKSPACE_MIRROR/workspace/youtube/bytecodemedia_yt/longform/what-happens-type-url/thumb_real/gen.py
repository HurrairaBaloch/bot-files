import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(4)
neg=""
P={"A":"cinematic photo, close-up of a hand pressing the Enter key on a laptop keyboard, glowing blue browser address bar on screen, bright light trail of data shooting out into a dark futuristic city of glowing server racks, high contrast, teal and orange, dramatic lighting, shallow depth of field, 8k, no text",
"B":"cinematic photo of a dark data center corridor, glowing orange envelope of light racing through bundles of blue fiber optic cables, teal and orange lighting, volumetric light, high contrast, photorealistic, 8k",
"C":"cinematic photo of an open laptop in a dark room, glowing holographic earth globe above the screen with light beams connecting to servers around the world, shallow depth of field, teal and orange, photorealistic, 8k"}
for k in sys.argv[1:]:
  for s in range(3):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
