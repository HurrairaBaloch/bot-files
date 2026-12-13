# prompt_tokens.py - the running example, tokenized with tiktoken (no LLM is called)
import tiktoken

prompt = "Write a birthday message for my mom"
for name in ["cl100k_base", "o200k_base"]:
    enc = tiktoken.get_encoding(name)
    ids = enc.encode(prompt)
    print(f"== {name}: {len(ids)} tokens")
    for i in ids:
        print(f"{i:>7}  {enc.decode([i])!r}")
