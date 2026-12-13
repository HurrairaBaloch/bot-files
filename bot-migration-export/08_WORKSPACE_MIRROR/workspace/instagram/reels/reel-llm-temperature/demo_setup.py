import math


def show(words, logits, t):
    scaled = [x / t for x in logits]
    top = max(scaled)
    exps = [math.exp(x - top) for x in scaled]
    total = sum(exps)
    parts = [f"{w} {e / total:.0%}" for w, e in zip(words, exps)]
    print(f"T={t}: " + " ".join(parts))
