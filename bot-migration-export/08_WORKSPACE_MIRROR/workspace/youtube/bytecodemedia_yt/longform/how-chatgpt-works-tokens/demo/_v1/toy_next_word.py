# TOY next-word model: word bigram counts. NOT a transformer.
import math, random
from collections import Counter, defaultdict

text = """the cat sat on the mat . the cat ate the fish .
the dog sat on the rug . the dog ate the bone .
the cat sat on the rug . the cat chased the dog ."""
words = text.split()
counts = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    counts[a][b] += 1  # how often word b follows word a

def probs(word, temperature=1.0):
    c = counts[word]
    logits = {w: math.log(n) for w, n in c.items()}
    exps = {w: math.exp(l / temperature) for w, l in logits.items()}
    total = sum(exps.values())
    return {w: e / total for w, e in exps.items()}

def generate(start, n, temperature, seed=0):
    rng = random.Random(seed)
    out = [start]
    for _ in range(n):
        p = probs(out[-1], temperature)
        out.append(rng.choices(list(p), weights=list(p.values()))[0])
    return " ".join(out)

for t in [0.2, 1.0, 2.0]:
    p = probs("the", t)
    top = sorted(p.items(), key=lambda kv: -kv[1])
    print(f"T={t}  after 'the':", ", ".join(f"{w} {v:.2f}" for w, v in top))
    print(f"T={t}  generate:", generate("the", 8, t))
