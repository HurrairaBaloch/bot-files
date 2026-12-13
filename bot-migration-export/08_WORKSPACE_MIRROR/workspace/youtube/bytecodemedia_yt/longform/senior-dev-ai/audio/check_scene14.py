
import re

KEY = r"sk_live_\w+"
EMAIL = r"[\w.+-]+@[\w-]+\.\w+"

def redact(text):
    text = re.sub(KEY, "[API_KEY]", text)
    return re.sub(EMAIL, "[EMAIL]", text)

log = "charge failed sk_live_9f2Kx ana@shop.io"
print(redact(log))
