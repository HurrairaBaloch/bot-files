import math


def show(words, logits, t):
    scaled = [x / t for x in logits]
    top = max(scaled)
    exps = [math.exp(x - top) for x in scaled]
    total = sum(exps)
    parts = [f"{w} {e / total:.0%}" for w, e in zip(words, exps)]
    print(f"T={t}: " + " ".join(parts))

words = ["blue", "green", "red"]
logits = [3.0, 2.0, 1.0]
for t in (0.2, 1.0, 1.5):
    show(words, logits, t)
