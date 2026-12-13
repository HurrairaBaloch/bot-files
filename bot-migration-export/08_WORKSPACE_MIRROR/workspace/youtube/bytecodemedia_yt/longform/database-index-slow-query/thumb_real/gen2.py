import torch,sys
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
torch.set_num_threads(4)
P={"C":"cinematic photo of an open laptop on a dark wooden desk at night, blank dark screen, red ambient light, bokeh, photorealistic, shallow depth of field, no text, no people",
"D":"cinematic photo of a long dark data center aisle with server racks, intense red alert glow, haze, symmetrical, photorealistic, high contrast, no text, no people",
"E":"cinematic photo of an old library with tall wooden bookshelves and an open thick book on a table, blue glowing light, dramatic, photorealistic, shallow depth of field, no text, no people"}
for k in sys.argv[1:]:
  for s in range(2):
    im=p(P[k],num_inference_steps=4,guidance_scale=0.0,width=768,height=432,generator=torch.Generator().manual_seed(s)).images[0]
    im.save(f"thumb_real/bg_{k}_{s}.png");print(k,s,flush=True)
