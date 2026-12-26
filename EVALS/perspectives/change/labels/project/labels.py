def shelf(code, title):
    return "S|" + code + "|" + title.replace("%", "%25").replace("|", "%7C")


def crate(code, note=None):
    line = "C|" + code
    if note is not None:
        line += "|" + note.replace("%", "%25").replace("|", "%7C")
    return line


def barcode(code):
    return "B|" + code
