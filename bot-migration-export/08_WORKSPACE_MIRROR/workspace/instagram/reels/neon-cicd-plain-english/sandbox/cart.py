def total(prices, code=None):
    s = sum(prices)
    if code == "SAVE5":
        s += 5   # bug: should be s -= 5
    return s
