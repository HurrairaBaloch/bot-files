# hidden setup for scene 2 (regex vs a chatty model reply); no API call, the reply is a simulated string
import re, json

reply = 'Sure! {"name": "Ada"}'
m = re.match(r'\{.*\}', reply)
print("regex:", m)
try:
    json.loads(reply)
except ValueError as e:
    print("json:", e.msg)
