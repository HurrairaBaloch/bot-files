def paginate(items, page, size=10):
    if page < 1:
        raise ValueError("page starts at 1")
    start = (page - 1) * size
    return items[start:start + size]
