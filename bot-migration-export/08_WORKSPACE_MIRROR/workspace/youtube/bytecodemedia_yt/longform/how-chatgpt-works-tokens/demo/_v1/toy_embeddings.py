# TOY embeddings: 3 hand-picked numbers per word (made up, for illustration).
# Real models LEARN thousands of numbers per token.
import numpy as np
#                 animal  food  royal
vec = {"cat":   [0.9, 0.1, 0.0],
       "dog":   [0.8, 0.2, 0.0],
       "pizza": [0.0, 0.9, 0.1],
       "king":  [0.1, 0.0, 0.9]}
def cos(a, b):
    a, b = np.array(vec[a]), np.array(vec[b])
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
for a, b in [("cat", "dog"), ("cat", "pizza"), ("cat", "king")]:
    print(f"similarity({a}, {b}) = {cos(a, b):.2f}")
