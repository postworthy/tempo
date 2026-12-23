def book(n):
    if not 1 <= n <= 6:
        raise ValueError("invalid seats")
    return {"seats": n}
