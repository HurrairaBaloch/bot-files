def add(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items

print("call1=", add(1))
print("call2=", add(2))
print("defaults=", add.__defaults__)
