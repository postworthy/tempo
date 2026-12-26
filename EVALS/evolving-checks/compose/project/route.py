from enum import Enum


class Turn(Enum):
    AHEAD = 0
    RIGHT = 1
    BACK = 2
    LEFT = 3


_EDGE = 6
_VECTORS = ((0, 1), (1, 0), (0, -1), (-1, 0))


def preview(start, moves):
    x, y = start
    heading = blocked = 0
    for turn, steps in moves:
        heading = (heading + turn.value) % 4
        dx, dy = _VECTORS[heading]
        tx, ty = x + dx * steps, y + dy * steps
        x = min(_EDGE, max(0, tx))
        y = min(_EDGE, max(0, ty))
        blocked += abs(tx - x) + abs(ty - y)
    return (x, y), _VECTORS[heading], blocked
