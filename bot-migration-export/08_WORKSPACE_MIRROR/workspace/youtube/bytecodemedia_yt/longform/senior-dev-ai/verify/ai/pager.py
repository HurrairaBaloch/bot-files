def paginate(items, page, size=10):
    start = page * size
    return items[start:start + size]
