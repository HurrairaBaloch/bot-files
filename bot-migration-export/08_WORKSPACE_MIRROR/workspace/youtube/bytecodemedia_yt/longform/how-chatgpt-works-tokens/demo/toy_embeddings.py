# TOY embeddings: 3 hand-picked numbers per word (made up, for illustration).
# Real models LEARN thousands of numbers per token.
import numpy as np
#                  family  food  event
vec = {"mom":     [0.9, 0.0, 0.1],
       "mother":  [0.9, 0.1, 0.0],
       "cake":    [0.1, 0.8, 0.5],
       "birthday":[0.2, 0.3, 0.9]}
def cos(a, b):
    a, b = np.array(vec[a]), np.array(vec[b])
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
for a, b in [("mom", "mother"), ("mom", "cake"), ("cake", "birthday")]:
    print(f"similarity({a}, {b}) = {cos(a, b):.2f}")
