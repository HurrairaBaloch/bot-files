"""Reusable visual style paragraph injected into every clip prompt."""

STYLE_BLOCK = """
MANDATORY VISUAL STYLE (Mark AI Guy / RicksClips-inspired hybrid):
A hybrid scene combining FLAT 2D illustrated characters with a fully dimensional stylized 3D environment.

Every person must look like a flat hand-drawn animation cel composited into the scene:
— Solid white circular face with a thick, consistent dark outline.
— Flat black oval eyes, separate graphic eyebrows, simple drawn mouth.
— Flat solid-color hair and clothing, with no gradients or modeled volume.
— A small narrow torso and extremely thin black line arms and legs.
— Simple rounded flat hands and minimal feet.
— No visible character thickness, sculpted cheeks, rounded skull, cylindrical limbs, fabric volume, skin texture, or realistic anatomy.
— No highlights, ambient shading, or realistic lighting across faces and clothing.

Characters may cast shadows onto the 3D ground, but their artwork remains flat and unshaded.
Animate them like expressive 2D puppets using joint rotations, small body bounces, head tilts, and replacement facial expressions.

Only scenery, architecture, vehicles, furniture, and props are shaded 3D objects with perspective, material textures, directional light, and contact shadows.
Keep flat characters visually distinct from shaded 3D objects.

Silent picture (no burned-in captions, logos, speech bubbles, or on-screen text). Sound is mixed later.
""".strip()


def style_for_prompt() -> str:
    return STYLE_BLOCK
