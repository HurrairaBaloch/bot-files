# Every code line shown in the Reel, run for real.
print(">>> round(2.5)"); print(round(2.5))
print("round(3.5) =", round(3.5), "| round(4.5) =", round(4.5))
vals=[0.5,1.5,2.5,3.5]
print("ties to even:", [round(v) for v in vals], "sum =", sum(round(v) for v in vals))
from decimal import *
half_up=[int(Decimal(str(v)).quantize(Decimal('1'), rounding=ROUND_HALF_UP)) for v in vals]
print("always half up:", half_up, "sum =", sum(half_up))
print(Decimal('2.5').quantize(
  Decimal('1'),
  rounding=ROUND_HALF_UP))  # 3
import sys; print("Python", sys.version.split()[0])
