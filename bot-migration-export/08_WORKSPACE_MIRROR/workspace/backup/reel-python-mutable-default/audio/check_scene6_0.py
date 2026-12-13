
def add(x, items=None):
    if items is None: items = []
    items.append(x)
    return items
print(add(1))
print(add(2))
