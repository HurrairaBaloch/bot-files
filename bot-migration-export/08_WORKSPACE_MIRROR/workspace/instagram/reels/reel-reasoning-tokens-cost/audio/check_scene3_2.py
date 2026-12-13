# usage object example from the OpenAI reasoning guide (developers.openai.com/api/docs/guides/reasoning), checked 2026-10-12
usage = {"input_tokens": 75, "output_tokens": 1186,
         "output_tokens_details": {"reasoning_tokens": 1024}, "total_tokens": 1261}

out = usage["output_tokens"]
u = usage["output_tokens_details"]
hid = u["reasoning_tokens"]
print(out, hid, out - hid)
