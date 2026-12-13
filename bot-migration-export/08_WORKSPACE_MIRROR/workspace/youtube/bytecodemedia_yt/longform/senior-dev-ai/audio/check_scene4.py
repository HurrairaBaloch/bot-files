
def paginate(items, page, size=10):
    if page < 1:
        raise ValueError("page starts at 1")
    start = (page - 1) * size
    return items[start:start + size]

users = list(range(1, 26))
p1 = paginate(users, 1)
print("page 1:", p1[0], "to", p1[-1])
print("page 3:", paginate(users, 3))
