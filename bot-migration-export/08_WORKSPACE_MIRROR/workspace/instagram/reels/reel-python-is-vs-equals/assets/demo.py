# Python `is` vs `==` demo (run on build day by build.py code_checks; every line shown on screen is in this file)
# --- card 1: two empty lists ---
a = []
b = []
print(a == b)
print(a is b)
assert (a == b) is True and (a is b) is False
print("a == b ->", a == b, "| a is b ->", a is b)

# --- card 2: same object, two names ---
c = a
print(a is c)
assert (a is c) is True
print("a is c ->", a is c)

# --- card 3: the bug, `is` with a fresh list ---
x = []
print(x is [])
print(x == [])
assert (x is []) is False and (x == []) is True
print("x is [] ->", x is [], "| x == [] ->", x == [])

# --- card 4: the idiom, `is` for None ---
x = None
if x is None:
    print("no value")
assert (x is None) is True
print("x is None ->", x is None)

# --- loop card ---
print("[] == [] ->", [] == [], "| [] is [] ->", [] is [])
assert ([] == []) is True and ([] is []) is False
