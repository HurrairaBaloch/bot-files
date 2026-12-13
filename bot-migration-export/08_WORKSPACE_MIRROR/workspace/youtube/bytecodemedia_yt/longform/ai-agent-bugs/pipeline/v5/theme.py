"""v5 theme: brand palettes, category detection, font pairs (local copies under assets/fonts)."""
from __future__ import annotations

import colorsys
import hashlib
import shutil
from pathlib import Path

from PIL import ImageFont

V5 = Path(__file__).resolve().parent
FONT_DIR = V5 / "assets" / "fonts"
SYS_GOOGLE = Path("/usr/share/fonts/truetype/sand-box/google")

# slug (Simple Icons) , display name, primary brand hex, secondary brand hex (optional), category
TECH = {
    "docker": ("docker", "Docker", "#2496ED", None, "devops"),
    "kubernetes": ("kubernetes", "Kubernetes", "#326CE5", None, "devops"),
    "javascript": ("javascript", "JavaScript", "#F7DF1E", None, "frontend"),
    "typescript": ("typescript", "TypeScript", "#3178C6", None, "frontend"),
    "react": ("react", "React", "#61DAFB", None, "frontend"),
    "nodejs": ("nodedotjs", "Node.js", "#5FA04E", None, "frontend"),
    "java": ("openjdk", "Java", "#F89820", "#5382A1", "languages"),
    "python": ("python", "Python", "#3776AB", "#FFD43B", "languages"),
    "rust": ("rust", "Rust", "#DEA584", "#CE422B", "languages"),
    "go": ("go", "Go", "#00ADD8", None, "languages"),
    "redis": ("redis", "Redis", "#FF4438", None, "databases"),
    "mongodb": ("mongodb", "MongoDB", "#47A248", None, "databases"),
    "postgresql": ("postgresql", "PostgreSQL", "#4169E1", None, "databases"),
    "mysql": ("mysql", "MySQL", "#4479A1", "#F29111", "databases"),
    "sqlite": ("sqlite", "SQLite", "#0F80CC", None, "databases"),
    "django": ("django", "Django", "#44B78B", None, "languages"),
    "prisma": ("prisma", "Prisma", "#5A67D8", None, "databases"),
    "git": ("git", "Git", "#F05032", None, "devops"),
    "github": ("github", "GitHub", "#8B5CF6", None, "devops"),
    "aws": ("amazonwebservices", "AWS", "#FF9900", None, "devops"),
    "nginx": ("nginx", "NGINX", "#009639", None, "devops"),
    "linux": ("linux", "Linux", "#FCC624", None, "devops"),
    "openai": ("openai", "OpenAI", "#10A37F", None, "ai"),
    "graphql": ("graphql", "GraphQL", "#E10098", None, "frontend"),
    "kafka": ("apachekafka", "Kafka", "#E5E5E5", None, "devops"),
}
ALIASES = {"js": "javascript", "ts": "typescript", "node": "nodejs", "node.js": "nodejs", "postgres": "postgresql",
           "k8s": "kubernetes", "golang": "go", "mongo": "mongodb", "jdk": "java", "spring": "java"}


def norm_tech(name: str) -> str | None:
    k = name.strip().lower().replace(" ", "")
    k = ALIASES.get(k, k)
    return k if k in TECH else None


def detect_techs(text: str, limit: int = 3) -> list[str]:
    low = text.lower()
    found = []
    for k, (slug, disp, *_r) in TECH.items():
        for needle in {k, disp.lower(), *[a for a, v in ALIASES.items() if v == k]}:
            if f" {needle} " in f" {low} ".replace(",", " ").replace(".", " ") and k not in found:
                found.append((low.find(needle), k))
                break
    found = [k for _, k in sorted(found)]
    return found[:limit]


def hex2rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hls(c): return colorsys.rgb_to_hls(*[x / 255 for x in c])


def _rgb(h, l, s): return tuple(int(round(x * 255)) for x in colorsys.hls_to_rgb(h % 1, max(0, min(1, l)), max(0, min(1, s))))


def brighten(c, lmin=0.58, smin=0.65):
    h, l, s = _hls(c)
    return _rgb(h, max(l, lmin) if l < 0.85 else 0.78, max(s, smin))


def hue_dist(a, b):
    d = abs(_hls(a)[0] - _hls(b)[0]) % 1
    return min(d, 1 - d) * 360


def build_palette(techs: list[str], topic: str) -> dict:
    if techs:
        _, _, p, sec, _ = TECH[techs[0]]
        primary = brighten(hex2rgb(p))
        accent = None
        if len(techs) > 1:
            cand = brighten(hex2rgb(TECH[techs[1]][2]))
            if hue_dist(cand, primary) >= 40:
                accent = cand
        if accent is None and sec:
            accent = brighten(hex2rgb(sec))
        if accent is None and len(techs) > 2:
            cand = brighten(hex2rgb(TECH[techs[2]][2]))
            if hue_dist(cand, primary) >= 40:
                accent = cand
        if accent is None:
            h, l, s = _hls(primary)
            accent = _rgb(h + 0.42, 0.62, 0.85)
    else:
        hv = int(hashlib.sha1(topic.lower().encode()).hexdigest()[:8], 16)
        h = (hv % 360) / 360
        primary = _rgb(h, 0.60, 0.80)
        accent = _rgb(h + 0.33 + ((hv >> 9) % 60) / 360, 0.62, 0.85)
    ph = _hls(primary)[0]
    ah = _hls(accent)[0]
    # third colour: halfway around the far side of the wheel from primary/accent
    mid = (ph + ah) / 2
    third = _rgb(mid + 0.5 if abs(ph - ah) < 0.5 else mid, 0.64, 0.80)
    bg_top = _rgb(ph, 0.075, 0.55)
    bg_bot = _rgb(ph + 0.04, 0.025, 0.45)
    return {"primary": primary, "accent": accent, "third": third, "bg_top": bg_top, "bg_bot": bg_bot,
            "panel": _rgb(ph, 0.12, 0.35), "panel2": _rgb(ph, 0.17, 0.30), "text": (255, 255, 255),
            "muted": _rgb(ph, 0.78, 0.25), "good": (74, 222, 128), "bad": (248, 113, 113),
            "code_bg": _rgb(ph, 0.055, 0.40)}


def scene_colors(pal: dict, i: int):
    """Rotating (main, second, third) per scene."""
    cs = [pal["primary"], pal["accent"], pal["third"]]
    return cs[i % 3], cs[(i + 1) % 3], cs[(i + 2) % 3]


CATEGORY_OF = {"devops": "devops", "databases": "databases", "frontend": "frontend", "languages": "languages",
               "ai": "ai"}
DB_WORDS = ("sql", "query", "database", "orm", "index", "join", "transaction")
SEC_WORDS = ("security", "attack", "injection", "auth", "jwt", "xss", "csrf", "encrypt", "ai ", "llm", "agent", "rag")


def detect_category(topic: str, techs: list[str]) -> str:
    low = f" {topic.lower()} "
    if any(w in low for w in DB_WORDS):
        return "databases"
    if any(w in low for w in SEC_WORDS):
        return "ai"
    if techs:
        return TECH[techs[0]][4]
    return "devops" if any(w in low for w in ("deploy", "server", "cloud", "network", "cache")) else "languages"


# heading font, body font, mono, uppercase heading?
FONT_PAIRS = {
    "devops": [("Space Grotesk", 700, "Space Grotesk", 500, "Space Mono", False),
               ("Montserrat", 800, "Montserrat", 600, "Fira Code", False)],
    "databases": [("Outfit", 800, "Outfit", 500, "JetBrains Mono", False),
                  ("Poppins", 800, "Poppins", 500, "Roboto Mono", False)],
    "frontend": [("Fredoka", 700, "Poppins", 500, "Source Code Pro", False),
                 ("Poppins", 800, "Poppins", 500, "Source Code Pro", False)],
    "languages": [("Sora", 800, "Sora", 500, "JetBrains Mono", False),
                  ("Bebas Neue", 400, "Sora", 500, "JetBrains Mono", True),
                  ("Oswald", 700, "Sora", 500, "JetBrains Mono", True)],
    "ai": [("Space Grotesk", 700, "Space Grotesk", 500, "JetBrains Mono", False),
           ("Oswald", 700, "Space Grotesk", 500, "JetBrains Mono", True)],
}
STATIC = {("Poppins", 800): "Poppins-ExtraBold.ttf", ("Poppins", 500): "Poppins-Medium.ttf",
          ("Poppins", 700): "Poppins-Bold.ttf", ("Space Mono", 700): "SpaceMono-Bold.ttf",
          ("Space Mono", 400): "SpaceMono-Regular.ttf", ("Bebas Neue", 400): "BebasNeue-Regular.ttf"}


def pick_fonts(category: str, topic: str) -> dict:
    pool = FONT_PAIRS[category]
    hv = int(hashlib.sha1(topic.lower().encode()).hexdigest()[:6], 16)
    h, hw, b, bw, m, upper = pool[hv % len(pool)]
    return {"head": (h, hw), "body": (b, bw), "mono": (m, 600 if m != "Space Mono" else 700),
            "mono_regular": (m, 400), "upper": upper, "category": category}


def _family_file(family: str, weight: int) -> Path:
    """Local copy under assets/fonts (copied from the box's Google Fonts mirror on first use)."""
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    src_dir = SYS_GOOGLE / family
    name = STATIC.get((family, weight))
    if name is None:
        cands = sorted(p.name for p in src_dir.glob("*VariableFont*.ttf") if "Italic" not in p.name)
        if not cands:
            cands = sorted(p.name for p in src_dir.glob("*.ttf") if "Italic" not in p.name)
        name = cands[0]
    dst = FONT_DIR / name
    if not dst.exists():
        src = src_dir / name
        if src.exists():
            shutil.copy(src, dst)
        else:  # download from the google/fonts GitHub repo
            import urllib.request
            d = family.lower().replace(" ", "")
            for lic in ("ofl", "apache", "ufl"):
                try:
                    url = f"https://github.com/google/fonts/raw/main/{lic}/{d}/{name.replace(',', '%2C')}"
                    urllib.request.urlretrieve(url, dst)
                    break
                except Exception:
                    continue
    return dst


_cache: dict = {}


def font(spec: tuple, size: int) -> ImageFont.FreeTypeFont:
    family, weight = spec
    key = (family, weight, int(size))
    f = _cache.get(key)
    if f is None:
        p = _family_file(family, weight)
        f = ImageFont.truetype(str(p), int(size))
        if "Variable" in p.name:
            try:
                axes = f.get_variation_axes()
                vals = []
                for a in axes:
                    nm = a.get("name", b"")
                    nm = nm.decode() if isinstance(nm, bytes) else str(nm)
                    if "eight" in nm or nm.lower().startswith("wght"):
                        vals.append(max(a["minimum"], min(a["maximum"], weight)))
                    else:
                        vals.append(a.get("default", a["minimum"]))
                f.set_variation_by_axes(vals)
            except Exception:
                pass
        _cache[key] = f
    return f
