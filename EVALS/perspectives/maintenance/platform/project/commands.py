"""Build argv lists for the atlas renderer. Nothing is executed."""

def preview(source):
    return ["atlas", "preview", source, "--small"]


def publish(source, target):
    return ["atlas", "publish", source, "--out", target]


def inspect_map(source):
    return ["atlas", "inspect", source, "--json"]


def kiosk(source):
    return ["atlas", "preview", source, "--small"]
