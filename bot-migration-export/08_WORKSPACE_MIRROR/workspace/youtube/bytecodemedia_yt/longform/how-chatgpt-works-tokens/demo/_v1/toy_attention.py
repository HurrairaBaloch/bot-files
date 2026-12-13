# TOY attention: one query word scores every earlier word, softmax -> weights.
# Scores are made up for illustration. Real models learn them, per layer and head.
import numpy as np
words  = ["The", "cat", "sat", "because", "it"]
scores = np.array([0.1, 2.5, 0.6, 0.3, 0.5])   # how relevant each word is to "it"
w = np.exp(scores) / np.exp(scores).sum()       # softmax: weights add up to 1
for word, weight in zip(words, w):
    print(f"'it' attends to {word:8} {weight:.2f}")
