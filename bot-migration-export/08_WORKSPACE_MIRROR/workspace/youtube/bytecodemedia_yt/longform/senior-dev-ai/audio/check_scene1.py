
# AI draft: "paginate the users list"
def paginate(items, page, size=10):
    start = page * size
    return items[start:start + size]

users = list(range(1, 26))  # ids 1..25
first = paginate(users, page=1)
print("page 1 starts at id:", first[0])
