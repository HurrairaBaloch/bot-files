"""Frame geometry for vertical (1080x1920) and horizontal (1920x1080).

Horizontal longform: bottom 18% is the caption band. All scene content must
lay out inside `box` (above the band). Captions draw only in cap_top..cap_bottom.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Layout:
    W: int
    H: int
    logo: tuple          # x, y, size
    head: tuple          # x0, y0, x1, max_h
    box: tuple           # content x0, y0, x1, y1  (MUST stay above caption band)
    mascot: tuple        # cx, top, scale
    cap_y: int           # caption centre y
    cap_words: int
    cap_size: int
    head_size: int
    safe: dict           # text limits
    horizontal: bool = False
    content_bottom: int = 0  # hard ceiling for non-caption drawing


# Caption band = bottom 18% of 1080 → starts at y=886
# Content box ends at 870; captions centred ~965 inside 886..1060
VERTICAL = Layout(W=1080, H=1920, logo=(64, 232, 60), head=(80, 312, 1000, 130), box=(80, 440, 990, 1140),
                  mascot=(540, 1160, 1.0), cap_y=1455, cap_words=3, cap_size=80, head_size=70,
                  safe={"top": 220, "bottom": 1540, "side": 60, "right_lower_x": 965, "right_lower_y": 960,
                        "cap_top": 1340, "cap_bottom": 1560}, content_bottom=1540)
HORIZONTAL = Layout(
    W=1920, H=1080,
    logo=(60, 28, 48),
    head=(100, 70, 1480, 72),
    box=(100, 160, 1480, 860),          # above caption band (886)
    mascot=(1720, 380, 0.85),           # raised so feet stay out of captions
    cap_y=965, cap_words=3, cap_size=58, head_size=52,
    safe={"top": 24, "bottom": 860, "side": 50, "right_lower_x": 9999, "right_lower_y": 9999,
          "cap_top": 886, "cap_bottom": 1060},
    horizontal=True, content_bottom=860,
)
