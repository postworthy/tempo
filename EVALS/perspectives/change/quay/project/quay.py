def unload(port, tag):
    port.send("latch", tag)
    port.send("lift", tag)
    port.send("release", tag)


def inspect(port, tag):
    port.send("latch", tag)
    port.send("scan", tag)
    port.send("release", tag)


def survey(port, tag):
    port.send("scan", tag)
