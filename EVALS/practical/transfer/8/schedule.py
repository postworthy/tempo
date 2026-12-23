def replace(windows, exhibit, start, end):
    if start < 9 or end > 18:
        raise ValueError("outside gallery hours")
    windows[exhibit] = (start, end)
    if start > end:
        raise ValueError("backward window")
    return windows[exhibit]
