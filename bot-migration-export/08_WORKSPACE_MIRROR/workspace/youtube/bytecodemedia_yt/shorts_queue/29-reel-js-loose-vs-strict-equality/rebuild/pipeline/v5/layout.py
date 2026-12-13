"""Frame geometry for vertical (1080x1920) and horizontal (1920x1080)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Layout:
    W: int
    H: int
    logo: tuple          # x, y, size
    head: tuple          # x0, y0, x1, max_h
    box: tuple           # content x0, y0, x1, y1
    mascot: tuple        # cx, top, scale
    cap_y: int           # caption centre y
    cap_words: int
    cap_size: int
    head_size: int
    safe: dict           # text limits
    horizontal: bool = False


VERTICAL = Layout(W=1080, H=1920, logo=(64, 232, 60), head=(80, 312, 1000, 130), box=(80, 440, 990, 1140),
                  mascot=(540, 1160, 1.0), cap_y=1455, cap_words=3, cap_size=80, head_size=70,
                  safe={"top": 220, "bottom": 1540, "side": 60, "right_lower_x": 965, "right_lower_y": 960,
                        "cap_top": 1340, "cap_bottom": 1560})
HORIZONTAL = Layout(W=1920, H=1080, logo=(60, 34, 56), head=(120, 112, 1500, 90), box=(120, 240, 1500, 820),
                    mascot=(1700, 560, 0.95), cap_y=930, cap_words=5, cap_size=64, head_size=60,
                    safe={"top": 30, "bottom": 1040, "side": 50, "right_lower_x": 9999, "right_lower_y": 9999,
                          "cap_top": 840, "cap_bottom": 1030}, horizontal=True)
