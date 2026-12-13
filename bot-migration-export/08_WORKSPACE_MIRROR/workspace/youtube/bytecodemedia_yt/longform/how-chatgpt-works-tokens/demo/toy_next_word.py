# TOY next-word model: word bigram counts on 6 made-up lines. NOT a transformer.
import math, random
from collections import Counter, defaultdict

text = """happy birthday mom ! love you so much .
happy birthday to the best mom ever !
happy birthday mom ! have a wonderful day .
happy birthday to you mom !
wishing you a happy day mom .
love you mom ! have a great day ."""
words = text.split()
counts = defaultdict(Counter)
for a, b in zip(words, words[1:]):
    counts[a][b] += 1          # how often word b follows word a

def probs(word, temperature=1.0):
    c = counts[word]
    exps = {w: math.exp(math.log(n) / temperature) for w, n in c.items()}
    total = sum(exps.values())
    return {w: e / total for w, e in exps.items()}   # adds up to 1

def generate(start, n, temperature, seed=1):
    rng = random.Random(seed)
    out = [start]
    for _ in range(n):
        p = probs(out[-1], temperature)
        out.append(rng.choices(list(p), weights=list(p.values()))[0])
    return " ".join(out)

for w in ["happy", "birthday"]:
    print(f"after {w!r}:", probs(w))
for t in [0.2, 1.0, 2.0]:
    top = sorted(probs("mom", t).items(), key=lambda kv: -kv[1])
    print(f"T={t}  after 'mom':", ", ".join(f"{w} {v:.2f}" for w, v in top))
    print(f"T={t}  generate:", generate("happy", 8, t))
