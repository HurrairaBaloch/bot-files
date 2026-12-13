import torch
from diffusers import AutoPipelineForText2Image
p=AutoPipelineForText2Image.from_pretrained("stabilityai/sd-turbo",torch_dtype=torch.float32)
img=p(prompt="cinematic close-up photo of a laptop screen in a dark room, web browser window open, glowing address bar, shallow depth of field, moody blue light, bokeh, realistic, 35mm photo",num_inference_steps=2,guidance_scale=0.0,width=512,height=896,generator=torch.Generator().manual_seed(7)).images[0]
img.save('cover_bg.png')
