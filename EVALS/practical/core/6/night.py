def load(row):
    n = int(row["seats"])
    if not 1 <= n <= 8:
        raise ValueError("invalid seats")
    return {"seats": n}
