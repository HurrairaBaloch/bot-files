
def bucket(xs):
    return {k: [x for x in xs if x[0] == k]
            for k in {x[0] for x in xs}}

# AI: "groups strings by first letter,
#      and crashes on an empty string"
try:
    bucket(["api", "app", ""])
except IndexError as e:
    print("IndexError:", e)
