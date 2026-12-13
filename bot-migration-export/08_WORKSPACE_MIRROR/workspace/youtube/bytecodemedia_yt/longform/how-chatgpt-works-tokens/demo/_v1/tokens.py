# tokens.py - count real tokens with tiktoken (no LLM is called)
import tiktoken

texts = {
    "English": "How are you?",
    "Long word": "unbelievable",
    "Strawberry": "strawberry",
    "Emoji": "I love pizza 🍕",
    "Urdu": "آپ کیسے ہیں؟",
}
for name in ["cl100k_base", "o200k_base"]:
    enc = tiktoken.get_encoding(name)
    print(f"== {name}  (vocab size {enc.n_vocab})")
    for label, text in texts.items():
        ids = enc.encode(text)
        parts = [enc.decode_single_token_bytes(i) for i in ids]
        print(f"{label:10} {len(ids):2} tokens  {ids}")
        print(f"{'':10} pieces: {parts}")
