# Full demo = setup + the exact lines shown on the code card. Asserts the numbers used in the Reel.
exec(open(__file__.replace("demo.py", "ring_setup.py")).read())
m = sum(h(k)%4 != h(k)%5 for k in K)
print(f"mod N: {m/1000:.0f}% moved")
print(f"ring:  {rm()/1000:.0f}% moved")
assert round(m/1000) == 80
assert 15 <= round(rm()/1000) <= 25
