# TOY attention: the newest position scores every earlier token, softmax -> weights.
# Scores are made up for illustration. Real models learn them, per layer and head.
import numpy as np
tokens = ["Write", " a", " birthday", " message", " for", " my", " mom"]
scores = np.array([1.2, 0.1, 2.0, 1.0, 0.2, 0.6, 1.9])  # relevance to the next word
w = np.exp(scores) / np.exp(scores).sum()                # softmax: adds up to 1
for tok, weight in zip(tokens, w):
    print(f"{tok!r:12} {weight:.2f}")
